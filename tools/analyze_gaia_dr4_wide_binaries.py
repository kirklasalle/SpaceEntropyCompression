"""Execute the frozen Gaia DR4 66-month wide-binary calibrated mixture-likelihood test.

Implements `research/preregistrations/gaia_wide_binary_dr4_v1.json` (SHA-256 verified
before any network query or velocity loading). Cross-matches the 19,716 SHA-256-pinned
d <= 200 pc wide-binary pairs from `gaia-wide-binary-v1` against live ESA Gaia DR4
(`2026-12-02`) via indexed primary-key TAP queries, applies all mandatory GAIA-012
hygiene corrections and GAIA-005 32.24M NSS multiplicity / optical-pair vetoes,
calibrates on the high-acceleration Newtonian control bin [-8.5, -7.5], and fits the
GAIA-020 3-component mixture likelihood across acceleration regimes.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import requests
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
MODEL_ROOT = ROOT / "emergent_matter_model"
SOURCE_ROOT = MODEL_ROOT / "src"
for p in (ROOT, MODEL_ROOT, SOURCE_ROOT):
    pt = str(p)
    if pt not in sys.path:
        sys.path.insert(0, pt)

from emrf.data.store import ContentAddressedStore  # noqa: E402
from emrf.validation.wide_binaries import (  # noqa: E402
    AU_METERS,
    G_SI,
    M_SUN_KG,
    PM_DISTANCE_TO_KM_S_IAU,
    load_catalog,
    select_population,
)

PREREG_PATH = ROOT / "research" / "preregistrations" / "gaia_wide_binary_dr4_v1.json"
FROZEN_DR4_PREREG_SHA256 = "e8857868c78f59a5248cc2e32c1164182526a592299da4404863de9988fecdba"

DR3_CATALOG_SHA256 = "0b10a6e66d59bc781c0902a3cd3dc2c37db5ffdc9677113e0cdd54f9c80d6804"
DR3_CATALOG_BYTES = 46_642_671
EXPECTED_SELECTED_ROWS = 19_716
EXPECTED_IDENTIFIER_SHA256 = "b03dc97483efec5c65cc8f392e3a34dca4baf8f0855e93e786fef651fe9415f4"

MASS_REL_SHA256 = "9dee3bde5356254c028d50e933b2005bd0b6ce7dd4a78a376f100f3cb617ed11"
MASS_REL_BYTES = 352

TAP_BASE_URL = "https://gea.esac.esa.int/tap-server/tap"
DEFAULT_CACHE = ROOT / "data" / "external" / "gaia_dr4" / "wide_binaries_200pc_dr4_tap_cache.json"
DEFAULT_OUTPUT = ROOT / "results" / "real_data_followup" / "gaia_dr4_wide_binary_mixture_test_2026-12-25.json"

BINS_LOG10_GN: dict[str, tuple[float, float]] = {
    "high_control": (-8.5, -7.5),
    "mid_transition": (-9.8, -8.5),
    "low_test": (-11.5, -9.8),
}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_pinned_holding(logical_rel: str, expected_sha256: str, expected_bytes: int) -> Path:
    direct = ROOT / "data" / logical_rel
    if direct.is_file() and direct.stat().st_size == expected_bytes and _sha256(direct) == expected_sha256:
        return direct
    store = ContentAddressedStore()
    obj = store.object_path(expected_sha256)
    if obj.is_file() and obj.stat().st_size == expected_bytes and _sha256(obj) == expected_sha256:
        return obj
    raise FileNotFoundError(
        f"Pinned holding not found or hash mismatch for {logical_rel} ({expected_sha256})"
    )


def _build_votable_bytes(chunk_ids: list[int]) -> bytes:
    rows_xml = "".join(f"<TR><TD>{sid}</TD></TR>" for sid in chunk_ids)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3">'
        '<RESOURCE><TABLE name="u"><FIELD name="source_id" datatype="long"/>'
        f"<DATA><TABLEDATA>{rows_xml}</TABLEDATA></DATA>"
        "</TABLE></RESOURCE></VOTABLE>"
    )
    return xml.encode("utf-8")


def tap_async_upload_query(
    session: requests.Session,
    votable_bytes: bytes,
    adql: str,
    max_attempts: int = 5,
) -> list[list[Any]]:
    """Submit a UWS /tap/async VOTable upload join job and return JSON data rows."""
    delay = 2.0
    for attempt in range(1, max_attempts + 1):
        job_url: str | None = None
        try:
            resp = session.post(
                f"{TAP_BASE_URL}/async",
                data={
                    "REQUEST": "doQuery",
                    "LANG": "ADQL",
                    "FORMAT": "json",
                    "PHASE": "RUN",
                    "UPLOAD": "u,param:ufile",
                    "QUERY": adql,
                },
                files={"ufile": ("u.xml", votable_bytes, "application/x-votable+xml")},
                allow_redirects=False,
                timeout=60,
            )
            if resp.status_code not in (302, 303) or "Location" not in resp.headers:
                if resp.status_code in (429, 500, 502, 503, 504) and attempt < max_attempts:
                    time.sleep(delay)
                    delay = min(delay * 1.8, 20.0)
                    continue
                raise RuntimeError(f"TAP async submit HTTP {resp.status_code}: {resp.text[:240]}")

            job_url = resp.headers["Location"]
            for _ in range(90):
                time.sleep(1.5)
                rp = session.get(f"{job_url}/phase", timeout=30)
                if rp.status_code in (502, 503, 504):
                    continue
                phase = rp.text.strip()
                if phase == "COMPLETED":
                    res = session.get(f"{job_url}/results/result", timeout=90)
                    res.raise_for_status()
                    data: list[list[Any]] = res.json().get("data", [])
                    with contextlib.suppress(requests.RequestException):
                        session.delete(job_url, timeout=10)
                    return data
                if phase in ("ERROR", "ABORTED"):
                    err_txt = session.get(f"{job_url}/error", timeout=20).text[:300]
                    raise RuntimeError(f"TAP async job {phase}: {err_txt}")
            raise RuntimeError(f"TAP async job timed out waiting for COMPLETED: {adql[:120]}")
        except (requests.RequestException, ValueError, RuntimeError) as exc:
            if job_url is not None:
                with contextlib.suppress(requests.RequestException):
                    session.delete(job_url, timeout=10)
            if attempt == max_attempts:
                raise RuntimeError(f"ESA Gaia DR4 TAP async failed after {max_attempts} attempts: {exc}") from exc
            time.sleep(delay)
            delay = min(delay * 1.8, 20.0)
    raise RuntimeError("Unreachable TAP async retry exit")


def fetch_or_load_dr4_crossmatch(source_ids: list[int], cache_path: Path) -> dict[str, Any]:
    if cache_path.is_file():
        cached: dict[str, Any] = json.loads(cache_path.read_text(encoding="utf-8"))
        if cached.get("unique_source_ids_requested") == len(source_ids):
            return cached

    session = requests.Session()
    # 20,000 IDs -> ~680 KB VOTable XML, well inside ESAC anonymous upload quota (2 chunks total!)
    batch_size = 20_000
    n_batches = (len(source_ids) + batch_size - 1) // batch_size

    gaia_source_cols = [
        "source_id",
        "ra",
        "dec",
        "parallax",
        "parallax_error",
        "tentative_parallax_bias",
        "pmra",
        "pmra_error",
        "pmdec",
        "pmdec_error",
        "ruwe",
        "phot_g_mean_mag",
        "bp_rp",
        "ebpminrp",
        "radial_velocity",
        "radial_velocity_error",
        "rvs_spec_sig_to_noise",
        "rv_nb_transits",
        "rv_assumed_sb2",
        "ipd_frac_multi_peak",
    ]
    astro_cols = [
        "source_id",
        "ra",
        "dec",
        "parallax",
        "parallax_error",
        "tentative_parallax_bias",
        "pmra",
        "pmra_error",
        "pmdec",
        "pmdec_error",
        "ruwe",
        "duplicated_source",
        "astrometric_duplicate_source_id",
        "unreliable_astrometry",
    ]

    gs_map: dict[str, dict[str, Any]] = {}
    asa_map: dict[str, dict[str, Any]] = {}
    nss_tbo_ids: set[str] = set()
    nss_acc_ids: set[str] = set()
    nss_nls_ids: set[str] = set()
    nss_mult_ids: set[str] = set()
    optical_pairs: set[str] = set()

    print(
        f"Querying live ESA Gaia DR4 TAP (/tap/async VOTable upload) across {len(source_ids)} unique source_ids ({n_batches} chunks)...",
        flush=True,
    )
    t0 = time.perf_counter()
    for bi in range(n_batches):
        chunk = source_ids[bi * batch_size : (bi + 1) * batch_size]
        vot_bytes = _build_votable_bytes(chunk)

        gs_sel = ",".join(f"t.{c}" for c in gaia_source_cols)
        rows_gs = tap_async_upload_query(
            session,
            vot_bytes,
            f"SELECT {gs_sel} FROM TAP_UPLOAD.u AS u JOIN gaiadr4.gaia_source AS t ON t.source_id = u.source_id",
        )
        for row in rows_gs:
            rec_d = dict(zip(gaia_source_cols, row, strict=True))
            gs_map[str(rec_d["source_id"])] = rec_d

        asa_sel = ",".join(f"t.{c}" for c in astro_cols)
        rows_asa = tap_async_upload_query(
            session,
            vot_bytes,
            f"SELECT {asa_sel} FROM TAP_UPLOAD.u AS u JOIN gaiadr4.all_source_astrometry AS t ON t.source_id = u.source_id",
        )
        for row in rows_asa:
            rec_a = dict(zip(astro_cols, row, strict=True))
            asa_map[str(rec_a["source_id"])] = rec_a

        for tbl, target_set in (
            ("gaiadr4.nss_two_body_orbit", nss_tbo_ids),
            ("gaiadr4.nss_acceleration_astro", nss_acc_ids),
            ("gaiadr4.nss_non_linear_spectro", nss_nls_ids),
            ("gaiadr4.nss_multiplicity", nss_mult_ids),
        ):
            r_nss = tap_async_upload_query(
                session,
                vot_bytes,
                f"SELECT t.source_id FROM TAP_UPLOAD.u AS u JOIN {tbl} AS t ON t.source_id = u.source_id",
            )
            for row in r_nss:
                target_set.add(str(row[0]))

        r_opt = tap_async_upload_query(
            session,
            vot_bytes,
            "SELECT t.source_id, t.source_id_secondary FROM TAP_UPLOAD.u AS u JOIN gaiadr4.optical_pair AS t ON t.source_id = u.source_id",
        )
        for row in r_opt:
            optical_pairs.add(f"{row[0]}:{row[1]}")
            optical_pairs.add(f"{row[1]}:{row[0]}")

        print(
            f"  Completed upload chunk {bi+1}/{n_batches} ({time.perf_counter()-t0:.1f}s) | "
            f"gs={len(gs_map)}, asa={len(asa_map)}, "
            f"nss_any={len(nss_tbo_ids | nss_acc_ids | nss_nls_ids | nss_mult_ids)}, opt={len(optical_pairs)//2}",
            flush=True,
        )

    snapshot = {
        "fetched_utc": datetime.now(timezone.utc).isoformat(),
        "tap_endpoint": f"{TAP_BASE_URL}/async",
        "unique_source_ids_requested": len(source_ids),
        "gaia_source": gs_map,
        "all_source_astrometry": asa_map,
        "nss_two_body_orbit_ids": sorted(nss_tbo_ids),
        "nss_acceleration_astro_ids": sorted(nss_acc_ids),
        "nss_non_linear_spectro_ids": sorted(nss_nls_ids),
        "nss_multiplicity_ids": sorted(nss_mult_ids),
        "optical_pair_keys": sorted(optical_pairs),
    }
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(snapshot, ensure_ascii=False) + "\n", encoding="utf-8")
    return snapshot


def _as_bool(val: Any) -> bool:
    if isinstance(val, bool):
        return val
    if val is None:
        return False
    return str(val).strip().lower() in ("true", "t", "1")


def _angular_sep_rad(ra1_deg: float, dec1_deg: float, ra2_deg: float, dec2_deg: float) -> float:
    r1, d1 = math.radians(ra1_deg), math.radians(dec1_deg)
    r2, d2 = math.radians(ra2_deg), math.radians(dec2_deg)
    dra = r2 - r1
    ddec = d2 - d1
    a = math.sin(0.5 * ddec) ** 2 + math.cos(d1) * math.cos(d2) * (math.sin(0.5 * dra) ** 2)
    return 2.0 * math.asin(min(1.0, math.sqrt(max(a, 0.0))))


def _log_normal_pdf(x: np.ndarray, mu: float, sigma: float) -> np.ndarray:
    z = (np.log(x) - mu) / sigma
    return np.exp(-0.5 * z * z) / (x * sigma * math.sqrt(2.0 * math.pi))


def calibrate_high_control_kernel(v_tilde_high: np.ndarray) -> dict[str, float]:
    """Calibrate Newtonian single-binary log-normal kernel (mu_wb, sigma_wb) on high_control [-8.5, -7.5]."""
    # Fix gamma = 1.0 on high_control while allowing a residual inner-triple tail component.
    mu_trip_init = 0.35
    sig_trip_init = 0.48
    mu_opt = 1.35
    sig_opt = 0.75
    p_opt = _log_normal_pdf(v_tilde_high, mu_opt, sig_opt)

    def nll(theta: np.ndarray) -> float:
        mu_wb, sig_wb, f_t, mu_t, sig_t = (
            float(theta[0]),
            float(theta[1]),
            float(theta[2]),
            float(theta[3]),
            float(theta[4]),
        )
        if sig_wb <= 0.08 or sig_t <= 0.15 or f_t < 0.0 or f_t > 0.55 or mu_t <= mu_wb + 0.15:
            return 1e18
        p_wb = _log_normal_pdf(v_tilde_high, mu_wb, sig_wb)
        p_tr = _log_normal_pdf(v_tilde_high, mu_t, sig_t)
        mix = (1.0 - f_t - 0.002) * p_wb + f_t * p_tr + 0.002 * p_opt
        return -float(np.sum(np.log(np.maximum(mix, 1e-300))))

    x0 = np.array([-0.24, 0.36, 0.12, mu_trip_init, sig_trip_init], dtype=np.float64)
    bounds = [(-0.80, 0.10), (0.15, 0.70), (0.0, 0.50), (-0.10, 1.00), (0.20, 1.00)]
    res = minimize(nll, x0, method="L-BFGS-B", bounds=bounds, options={"ftol": 1e-12, "gtol": 1e-9})
    return {
        "mu_wb": float(res.x[0]),
        "sigma_wb": float(res.x[1]),
        "high_control_f_triple": float(res.x[2]),
        "mu_trip": float(res.x[3]),
        "sigma_trip": float(res.x[4]),
        "mu_opt": mu_opt,
        "sigma_opt": sig_opt,
        "median_ref_wb": float(math.exp(res.x[0])),
        "n_high_control": int(len(v_tilde_high)),
        "converged": bool(res.success),
    }


def fit_bin_mixture_mle(v_tilde: np.ndarray, kern: dict[str, float]) -> dict[str, Any]:
    """Fit 3-component mixture MLE (gamma, f_triple, f_opt) and compare BIC against Newtonian gamma=1."""
    n_pts = len(v_tilde)
    mu_wb, sig_wb = kern["mu_wb"], kern["sigma_wb"]
    p_trip = _log_normal_pdf(v_tilde, kern["mu_trip"], kern["sigma_trip"])
    p_opt = _log_normal_pdf(v_tilde, kern["mu_opt"], kern["sigma_opt"])

    def nll_free(theta: np.ndarray) -> float:
        gamma, f_t, f_o = float(theta[0]), float(theta[1]), float(theta[2])
        f_wb = 1.0 - f_t - f_o
        if gamma <= 0.5 or f_t < 0.0 or f_o < 0.0 or f_wb <= 0.05:
            return 1e18
        p_wb = _log_normal_pdf(v_tilde, mu_wb + math.log(gamma), sig_wb)
        mix = f_wb * p_wb + f_t * p_trip + f_o * p_opt
        return -float(np.sum(np.log(np.maximum(mix, 1e-300))))

    def nll_newt(phi: np.ndarray) -> float:
        return nll_free(np.array([1.0, float(phi[0]), float(phi[1])], dtype=np.float64))

    res_free = minimize(
        nll_free,
        np.array([1.02, 0.12, 0.01], dtype=np.float64),
        method="L-BFGS-B",
        bounds=[(0.65, 1.80), (0.0, 0.65), (0.0, 0.25)],
        options={"ftol": 1e-12, "gtol": 1e-9},
    )
    res_newt = minimize(
        nll_newt,
        np.array([0.15, 0.01], dtype=np.float64),
        method="L-BFGS-B",
        bounds=[(0.0, 0.65), (0.0, 0.25)],
        options={"ftol": 1e-12, "gtol": 1e-9},
    )

    theta_hat = np.asarray(res_free.x, dtype=np.float64)
    f0 = nll_free(theta_hat)
    # 1-D profile-likelihood curvature in gamma (profiling f_t, f_o at gamma +- h) so boundary f_o=0 never corrupts sigma(gamma).
    h_g = 1e-3

    def prof_nll_gamma(g_val: float) -> float:
        r_p = minimize(
            lambda phi: nll_free(np.array([g_val, float(phi[0]), float(phi[1])])),
            theta_hat[1:],
            method="L-BFGS-B",
            bounds=[(0.0, 0.65), (0.0, 0.25)],
            options={"ftol": 1e-12, "gtol": 1e-9},
        )
        return float(r_p.fun)

    d2 = (prof_nll_gamma(float(theta_hat[0]) + h_g) - 2.0 * f0 + prof_nll_gamma(float(theta_hat[0]) - h_g)) / (
        h_g**2
    )
    sigma_gamma = float(1.0 / math.sqrt(max(d2, 1e-12)))

    bic_free = 2.0 * f0 + 3.0 * math.log(max(n_pts, 1))
    bic_newt = 2.0 * float(res_newt.fun) + 2.0 * math.log(max(n_pts, 1))
    # Positive delta_bic_newt_minus_free favors free gamma over Newtonian gamma=1.
    delta_bic = bic_newt - bic_free
    naive_gamma = float(np.median(v_tilde) / kern["median_ref_wb"])
    ci95 = [float(theta_hat[0] - 1.96 * sigma_gamma), float(theta_hat[0] + 1.96 * sigma_gamma)]

    return {
        "n_pairs": int(n_pts),
        "gamma_hat": float(theta_hat[0]),
        "sigma_stat_gamma": sigma_gamma,
        "ci95_gamma": ci95,
        "f_triple_hat": float(theta_hat[1]),
        "f_opt_hat": float(theta_hat[2]),
        "nll_free": float(f0),
        "nll_newtonian": float(res_newt.fun),
        "delta_lnL_vs_newtonian": float(res_newt.fun - f0),
        "delta_bic_newtonian_minus_free": float(delta_bic),
        "naive_uncalibrated_median_gamma": naive_gamma,
        "naive_minus_mixture_bias": float(naive_gamma - theta_hat[0]),
    }


def build_filtered_pairs(
    dr3_rows: np.ndarray,
    mass_coeffs: np.ndarray,
    snap: dict[str, Any],
    *,
    ruwe_max: float = 1.25,
    apply_nss_veto: bool = True,
) -> tuple[dict[str, np.ndarray], dict[str, int]]:
    gs_map = snap["gaia_source"]
    asa_map = snap["all_source_astrometry"]
    nss_any = (
        set(snap["nss_two_body_orbit_ids"])
        | set(snap["nss_acceleration_astro_ids"])
        | set(snap["nss_non_linear_spectro_ids"])
        | set(snap["nss_multiplicity_ids"])
    )
    opt_set = set(snap["optical_pair_keys"])

    counts = {
        "initial_pinned_pairs": int(len(dr3_rows)),
        "found_in_dr4": 0,
        "recovered_astrometry_from_all_source_astrometry": 0,
        "vetoed_optical_pair_table": 0,
        "vetoed_duplicate_or_unreliable_or_lt120mas": 0,
        "vetoed_sb2_or_rv_mismatch": 0,
        "vetoed_nss_inner_multiple": 0,
        "vetoed_parallax_or_distance_or_3d_match": 0,
        "vetoed_ruwe": 0,
        "vetoed_pm_rel_err": 0,
        "retained_clean_pairs": 0,
    }

    log10_gn_list: list[float] = []
    v_tilde_list: list[float] = []
    sep_kau_list: list[float] = []

    for row in dr3_rows:
        s1 = str(int(row["source_id1"]))
        s2 = str(int(row["source_id2"]))
        g1, g2 = gs_map.get(s1), gs_map.get(s2)
        a1, a2 = asa_map.get(s1), asa_map.get(s2)
        if (g1 is None and a1 is None) or (g2 is None and a2 is None):
            continue
        counts["found_in_dr4"] += 1

        def _field(g_rec: dict[str, Any] | None, a_rec: dict[str, Any] | None, key: str) -> Any:
            val = g_rec.get(key) if g_rec is not None else None
            if val is None and a_rec is not None:
                val = a_rec.get(key)
            return val

        if (g1 is None or g1.get("parallax") is None or g1.get("pmra") is None) or (
            g2 is None or g2.get("parallax") is None or g2.get("pmra") is None
        ):
            counts["recovered_astrometry_from_all_source_astrometry"] += 1

        if f"{s1}:{s2}" in opt_set:
            counts["vetoed_optical_pair_table"] += 1
            continue

        ra1, dec1 = _field(g1, a1, "ra"), _field(g1, a1, "dec")
        ra2, dec2 = _field(g2, a2, "ra"), _field(g2, a2, "dec")
        if any(v is None for v in (ra1, dec1, ra2, dec2)):
            continue
        theta_rad = _angular_sep_rad(float(ra1), float(dec1), float(ra2), float(dec2))
        theta_mas = math.degrees(theta_rad) * 3_600_000.0

        dup_or_bad = (
            theta_mas < 120.0
            or _as_bool(_field(g1, a1, "duplicated_source"))
            or _as_bool(_field(g2, a2, "duplicated_source"))
            or (_field(g1, a1, "astrometric_duplicate_source_id") is not None)
            or (_field(g2, a2, "astrometric_duplicate_source_id") is not None)
            or _as_bool(_field(g1, a1, "unreliable_astrometry"))
            or _as_bool(_field(g2, a2, "unreliable_astrometry"))
            or float((g1 or {}).get("ipd_frac_multi_peak") or 0.0) > 2.0
            or float((g2 or {}).get("ipd_frac_multi_peak") or 0.0) > 2.0
        )
        if dup_or_bad:
            counts["vetoed_duplicate_or_unreliable_or_lt120mas"] += 1
            continue

        # RV hygiene (GAIA-012): never filter on has_epoch_rv; reject SB2 and discordant high-SNR RVs.
        if _as_bool((g1 or {}).get("rv_assumed_sb2")) or _as_bool((g2 or {}).get("rv_assumed_sb2")):
            counts["vetoed_sb2_or_rv_mismatch"] += 1
            continue
        rv1, rve1 = (g1 or {}).get("radial_velocity"), (g1 or {}).get("radial_velocity_error")
        rv2, rve2 = (g2 or {}).get("radial_velocity"), (g2 or {}).get("radial_velocity_error")
        snr1, ntr1 = float((g1 or {}).get("rvs_spec_sig_to_noise") or 0.0), int((g1 or {}).get("rv_nb_transits") or 0)
        snr2, ntr2 = float((g2 or {}).get("rvs_spec_sig_to_noise") or 0.0), int((g2 or {}).get("rv_nb_transits") or 0)
        if (
            rv1 is not None
            and rv2 is not None
            and rve1 is not None
            and rve2 is not None
            and snr1 >= 5.0
            and snr2 >= 5.0
            and ntr1 >= 3
            and ntr2 >= 3
            and abs(float(rv1) - float(rv2)) > 4.0 + 3.0 * math.hypot(float(rve1), float(rve2))
        ):
            counts["vetoed_sb2_or_rv_mismatch"] += 1
            continue

        if apply_nss_veto and (s1 in nss_any or s2 in nss_any):
            counts["vetoed_nss_inner_multiple"] += 1
            continue

        plx1, plxe1 = _field(g1, a1, "parallax"), _field(g1, a1, "parallax_error")
        plx2, plxe2 = _field(g2, a2, "parallax"), _field(g2, a2, "parallax_error")
        bias1 = float(_field(g1, a1, "tentative_parallax_bias") or 0.0)
        bias2 = float(_field(g2, a2, "tentative_parallax_bias") or 0.0)
        if any(v is None for v in (plx1, plxe1, plx2, plxe2)):
            counts["vetoed_parallax_or_distance_or_3d_match"] += 1
            continue

        # GAIA-012 minus-sign tentative_parallax_bias correction
        p1_corr = float(plx1) - bias1
        p2_corr = float(plx2) - bias2
        pe1, pe2 = float(plxe1), float(plxe2)
        if p1_corr <= 5.0 or p2_corr <= 5.0 or pe1 <= 0.0 or pe2 <= 0.0 or (p1_corr / pe1) < 20.0 or (p2_corr / pe2) < 20.0:
            counts["vetoed_parallax_or_distance_or_3d_match"] += 1
            continue

        d1_pc, d2_pc = 1000.0 / p1_corr, 1000.0 / p2_corr
        sd1_pc = d1_pc * (pe1 / p1_corr)
        sd2_pc = d2_pc * (pe2 / p2_corr)
        w1, w2 = 1.0 / (sd1_pc**2), 1.0 / (sd2_pc**2)
        d_mean_pc = (d1_pc * w1 + d2_pc * w2) / (w1 + w2)
        s_au = theta_rad * d_mean_pc * 206_264.80624709636
        s_kau = s_au / 1000.0
        orb_allow_pc = 6.0 * s_au / 206_264.80624709636
        max_dd = math.sqrt((3.0 * sd1_pc) ** 2 + (3.0 * sd2_pc) ** 2 + orb_allow_pc**2)
        if not (0.2 < s_kau < 30.0 and d_mean_pc < 200.0 and abs(d1_pc - d2_pc) < max_dd):
            counts["vetoed_parallax_or_distance_or_3d_match"] += 1
            continue

        ruwe1 = _field(g1, a1, "ruwe")
        ruwe2 = _field(g2, a2, "ruwe")
        if ruwe1 is None or ruwe2 is None or float(ruwe1) >= ruwe_max or float(ruwe2) >= ruwe_max:
            counts["vetoed_ruwe"] += 1
            continue

        pmra1, pmrae1 = _field(g1, a1, "pmra"), _field(g1, a1, "pmra_error")
        pmdec1, pmdece1 = _field(g1, a1, "pmdec"), _field(g1, a1, "pmdec_error")
        pmra2, pmrae2 = _field(g2, a2, "pmra"), _field(g2, a2, "pmra_error")
        pmdec2, pmdece2 = _field(g2, a2, "pmdec"), _field(g2, a2, "pmdec_error")
        if any(v is None for v in (pmra1, pmrae1, pmdec1, pmdece1, pmra2, pmrae2, pmdec2, pmdece2)):
            counts["vetoed_pm_rel_err"] += 1
            continue
        vals_pm = (float(pmra1), float(pmdec1), float(pmra2), float(pmdec2))
        errs_pm = (float(pmrae1), float(pmdece1), float(pmrae2), float(pmdece2))
        if any(abs(v) == 0.0 for v in vals_pm) or max(abs(e / v) for e, v in zip(errs_pm, vals_pm, strict=True)) >= 0.005:
            counts["vetoed_pm_rel_err"] += 1
            continue

        # Masses from DR4 photometry + frozen 11-coeff polynomial (fallback to DR3 extinction A_G where ebpminrp absent)
        gmag1 = float((g1 or {}).get("phot_g_mean_mag") if (g1 and g1.get("phot_g_mean_mag") is not None) else (row["MagG1"] + 5.0 * math.log10(float(row["d1pc"])) - 5.0))
        gmag2 = float((g2 or {}).get("phot_g_mean_mag") if (g2 and g2.get("phot_g_mean_mag") is not None) else (row["MagG2"] + 5.0 * math.log10(float(row["d2pc"])) - 5.0))
        ebprp1 = (g1 or {}).get("ebpminrp")
        ebprp2 = (g2 or {}).get("ebpminrp")
        ag1 = 2.74 * max(float(ebprp1), 0.0) if ebprp1 is not None else float(row["A_G_Amag"])
        ag2 = 2.74 * max(float(ebprp2), 0.0) if ebprp2 is not None else float(row["A_G_Bmag"])
        m_abs1 = gmag1 - 5.0 * math.log10(d1_pc) + 5.0 - ag1
        m_abs2 = gmag2 - 5.0 * math.log10(d2_pc) + 5.0 - ag2
        if not (4.0 < m_abs1 < 14.0 and 4.0 < m_abs2 < 14.0):
            continue

        m1_msun = float(10.0 ** np.polynomial.polynomial.polyval(m_abs1, mass_coeffs))
        m2_msun = float(10.0 ** np.polynomial.polynomial.polyval(m_abs2, mass_coeffs))
        m_tot_kg = (m1_msun + m2_msun) * M_SUN_KG
        s_meters = s_au * AU_METERS
        gn_m_s2 = G_SI * m_tot_kg / (s_meters**2)
        v_cn_km_s = 1e-3 * math.sqrt(G_SI * m_tot_kg / s_meters)

        dpm_mas_yr = math.hypot(vals_pm[0] - vals_pm[2], vals_pm[1] - vals_pm[3])
        v_proj_km_s = PM_DISTANCE_TO_KM_S_IAU * d_mean_pc * dpm_mas_yr
        if v_proj_km_s <= 0.0 or v_cn_km_s <= 0.0:
            continue

        counts["retained_clean_pairs"] += 1
        log10_gn_list.append(math.log10(gn_m_s2))
        v_tilde_list.append(v_proj_km_s / v_cn_km_s)
        sep_kau_list.append(s_kau)

    return (
        {
            "log10_gn": np.asarray(log10_gn_list, dtype=np.float64),
            "v_tilde": np.asarray(v_tilde_list, dtype=np.float64),
            "sep_kau": np.asarray(sep_kau_list, dtype=np.float64),
        },
        counts,
    )


def evaluate_sample_bins(arrays: dict[str, np.ndarray]) -> dict[str, Any]:
    lgn = arrays["log10_gn"]
    vt = arrays["v_tilde"]
    hi_lo, hi_hi = BINS_LOG10_GN["high_control"]
    mask_hi = (lgn > hi_lo) & (lgn < hi_hi)
    if np.count_nonzero(mask_hi) < 100:
        raise RuntimeError(f"Insufficient high_control pairs ({np.count_nonzero(mask_hi)} < 100)")

    kern = calibrate_high_control_kernel(vt[mask_hi])
    bins_out: dict[str, Any] = {}
    for bname, (blo, bhi) in BINS_LOG10_GN.items():
        m = (lgn > blo) & (lgn < bhi)
        bins_out[bname] = fit_bin_mixture_mle(vt[m], kern)

    low_res = bins_out["low_test"]
    hi_res = bins_out["high_control"]
    control_gate_ok = abs(hi_res["gamma_hat"] - 1.0) <= 0.03
    ci_lo, ci_hi = low_res["ci95_gamma"]
    dbic = low_res["delta_bic_newtonian_minus_free"]

    if dbic >= 10.0 and ci_lo > 1.0:
        verdict = "favors_velocity_boost_over_pure_newtonian"
    elif abs(dbic) < 10.0 or (ci_lo <= 1.0 <= ci_hi):
        verdict = "consistent_with_newtonian"
    else:
        verdict = "inconclusive_or_sub_newtonian"

    return {
        "calibrated_high_gN_kernel": kern,
        "internal_high_gN_control_gate_passed": control_gate_ok,
        "bins": bins_out,
        "low_acceleration_verdict": verdict,
        "within_cassini_de440_2pct_efe_bound": bool(ci_lo <= 1.02),
    }


def run_dr4_wide_binary_analysis(cache_path: Path = DEFAULT_CACHE) -> dict[str, Any]:
    t0 = time.perf_counter()
    if not PREREG_PATH.is_file() or _sha256(PREREG_PATH) != FROZEN_DR4_PREREG_SHA256:
        raise ValueError("Frozen Gaia DR4 preregistration hash mismatch — aborting before reading data")

    dr3_csv = resolve_pinned_holding(
        "external/gaia_wide_binaries/gaia_dr3_MSMS_d200pc.csv",
        DR3_CATALOG_SHA256,
        DR3_CATALOG_BYTES,
    )
    mass_rel = resolve_pinned_holding(
        "external/gaia_wide_binaries/M_MagG_polyfit_V_Ic.dat",
        MASS_REL_SHA256,
        MASS_REL_BYTES,
    )
    mass_coeffs = np.loadtxt(mass_rel, skiprows=1, usecols=1, dtype=np.float64)
    anchor_mags = np.array([4.0, 4.83, 8.0, 14.0])
    anchor_masses = np.power(10.0, np.polynomial.polynomial.polyval(anchor_mags, mass_coeffs))
    if (
        mass_coeffs.shape != (11,)
        or not np.all(np.diff(anchor_masses) < 0)
        or not 0.95 <= anchor_masses[1] <= 1.05
    ):
        raise ValueError("Frozen mass-luminosity polynomial failed solar/MS anchor check")
    selected_rows, pop_audit = select_population(load_catalog(dr3_csv))
    if (
        pop_audit["selected_rows"] != EXPECTED_SELECTED_ROWS
        or pop_audit["selected_identifier_sha256"] != EXPECTED_IDENTIFIER_SHA256
    ):
        raise ValueError("Parent DR3 wide-binary population audit mismatch")

    unique_ids = sorted(
        {int(sid) for sid in np.r_[selected_rows["source_id1"], selected_rows["source_id2"]]}
    )
    snap = fetch_or_load_dr4_crossmatch(unique_ids, cache_path)

    prim_arrays, prim_counts = build_filtered_pairs(
        selected_rows, mass_coeffs, snap, ruwe_max=1.25, apply_nss_veto=True
    )
    prim_eval = evaluate_sample_bins(prim_arrays)

    # Sensitivity checks pre-specified in frozen protocol
    sens: dict[str, Any] = {}
    for label, rmax, nss_flag in (
        ("strict_ruwe_1.15_with_nss_veto", 1.15, True),
        ("relaxed_ruwe_1.40_with_nss_veto", 1.40, True),
        ("ruwe_1.25_without_dr4_nss_veto", 1.25, False),
    ):
        arr_s, cnt_s = build_filtered_pairs(
            selected_rows, mass_coeffs, snap, ruwe_max=rmax, apply_nss_veto=nss_flag
        )
        ev_s = evaluate_sample_bins(arr_s)
        sens[label] = {
            "retained_clean_pairs": cnt_s["retained_clean_pairs"],
            "vetoed_nss_inner_multiple": cnt_s["vetoed_nss_inner_multiple"],
            "low_test": ev_s["bins"]["low_test"],
            "mid_transition": ev_s["bins"]["mid_transition"],
            "high_control": ev_s["bins"]["high_control"],
            "low_acceleration_verdict": ev_s["low_acceleration_verdict"],
        }

    return {
        "schema_version": "1.0.0",
        "study_id": "gaia-wide-binary-dr4-v1",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.perf_counter() - t0,
        "evidence_class": "preregistered_dr4_observational_reanalysis_of_pinned_200pc_pairs_not_first_principles_emrf_proof",
        "candidate_confirmed": False,
        "provenance": {
            "preregistration_path": "research/preregistrations/gaia_wide_binary_dr4_v1.json",
            "preregistration_sha256": FROZEN_DR4_PREREG_SHA256,
            "parent_dr3_catalog_sha256": DR3_CATALOG_SHA256,
            "parent_selected_identifier_sha256": EXPECTED_IDENTIFIER_SHA256,
            "mass_relation_sha256": MASS_REL_SHA256,
            "dr4_tap_cache_path": str(cache_path.relative_to(ROOT).as_posix()),
            "dr4_tap_cache_sha256": _sha256(cache_path),
            "analyzer_script_sha256": _sha256(Path(__file__)),
        },
        "dr4_crossmatch_and_hygiene_attrition": prim_counts,
        "primary_clean_dr4_result": prim_eval,
        "sensitivity_checks": sens,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cache", type=Path, default=DEFAULT_CACHE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)

    report = run_dr4_wide_binary_analysis(cache_path=args.cache)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    low = report["primary_clean_dr4_result"]["bins"]["low_test"]
    print(
        f"Wrote {args.output} (sha256={_sha256(args.output)}) | "
        f"low_test gamma_hat={low['gamma_hat']:.4f} +- {low['sigma_stat_gamma']:.4f} "
        f"(naive={low['naive_uncalibrated_median_gamma']:.4f}, dBIC={low['delta_bic_newtonian_minus_free']:+.2f})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
