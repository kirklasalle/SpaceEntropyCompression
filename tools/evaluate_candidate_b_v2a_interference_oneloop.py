"""Candidate B v2-A: preregistered 2D (m_X, Gamma_X) + one-loop + interference comparison.

Strictly verifies the SHA-256 freeze of
`knowledgebase/candidate_b_v2a_interference_oneloop_preregistration.json` BEFORE reading any
dependent_variables from Limits_2D_ggH.yaml or Limits_2D_VBFH.yaml.

Bounds only — mu4 = 0 is the Standard Model limit, so this test can NEVER confirm Candidate B.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from types import ModuleType
from typing import Any

import numpy as np
import yaml  # type: ignore[import-untyped]

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.candidate_b_interference_and_loops import (  # noqa: E402
    gg_zz_interference_profile,
    sm_like_one_loop_widths,
)


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, module)
    spec.loader.exec_module(module)
    return module


prep = _load("prepare_candidate_b_test")
contour = _load("evaluate_candidate_b_atlas_contour")
rate = _load("evaluate_candidate_b_higgs_rate_likelihood")

PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2a_interference_oneloop_preregistration.json"
FROZEN_PREREG_SHA256 = "de76803f38d67374c22dac1b72b3983715995871a4179289826cb25d78315383"
CMS_ZIP = ROOT / "data" / "external" / "candidate_b" / "raw" / "hepdata_ins3161000_v1_original.zip"
CMS_ZIP_SHA256 = "9a3f9a6d59dcb35ced2fcc29dd5b5f5dc76784ca5cc11776631de3a0fbd471c6"
THEORY_INPUTS = ROOT / "knowledgebase" / "candidate_b_theory_inputs.json"
THEORY_INPUTS_SHA256 = "bc2ec81ca932d9d1364c9d8f23324bf46f00f51b8e0f5ea39dab64e01f5c7833"
V1_CMS_RESULT = ROOT / "results" / "candidate_b_cms_resonance_test.json"
OUTPUT = ROOT / "results" / "candidate_b_v2a_interference_oneloop_test_2026-12-25.json"

MASS_MIN_GEV, MASS_MAX_GEV = 130.0, 3000.0
WIDTH_MIN_GEV, WIDTH_MAX_GEV = 0.0, 900.0
SCAN_KAPPA = 0.90
SCAN_STEPS = 100
BISECTION_STEPS = 30


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _parse_2d_table(archive: zipfile.ZipFile, filename: str, expected_prod: str) -> dict[str, Any]:
    """Parse one 2D (m_X, Gamma_X) limit table defensively per preregistration rules."""
    parsed = yaml.safe_load(archive.read(filename).decode("utf-8"))
    ind = parsed.get("independent_variables", [])
    dep = parsed.get("dependent_variables", [])
    if len(ind) != 2:
        raise ValueError(f"{filename}: expected 2 independent variables (m_X, Gamma_X), got {len(ind)}")
    masses = np.array([float(v["value"]) for v in ind[0]["values"]], dtype=np.float64)
    widths = np.array([float(v["value"]) for v in ind[1]["values"]], dtype=np.float64)
    if len(masses) != len(widths) or len(masses) == 0:
        raise ValueError(f"{filename}: malformed 2D independent axes")

    columns: dict[str, np.ndarray] = {}
    for d in dep:
        quals = {q["name"]: q["value"] for q in d.get("qualifiers", [])}
        if quals.get("Production") != expected_prod:
            continue
        name = str(d["header"]["name"])
        units = str(d["header"].get("units", ""))
        if name in ("Observed", "Expected median"):
            if units != "pb":
                raise ValueError(f"{filename}: unexpected units {units!r} for {name}")
            vals = np.array([float(v["value"]) for v in d["values"]], dtype=np.float64)
            if len(vals) != len(masses) or not np.all(np.isfinite(vals)) or np.any(vals <= 0.0):
                raise ValueError(f"{filename}: invalid or non-positive values in {name}")
            columns[name] = vals

    if set(columns) != {"Observed", "Expected median"}:
        raise ValueError(f"{filename}: expected Observed & Expected median columns, got {sorted(columns)}")

    by_mass: dict[float, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    for m_val in sorted(set(masses.tolist())):
        idx = np.flatnonzero(masses == m_val)
        order = np.argsort(widths[idx])
        w_s = widths[idx][order]
        obs_s = columns["Observed"][idx][order]
        exp_s = columns["Expected median"][idx][order]
        # Collapse duplicate widths at same mass defensively by taking conservative max
        uniq_w, inv = np.unique(w_s, return_inverse=True)
        obs_u = np.array([float(np.max(obs_s[inv == k])) for k in range(len(uniq_w))])
        exp_u = np.array([float(np.max(exp_s[inv == k])) for k in range(len(uniq_w))])
        by_mass[m_val] = (uniq_w, obs_u, exp_u)

    return {
        "filename": filename,
        "production": expected_prod,
        "n_rows": int(len(masses)),
        "unique_masses": np.array(sorted(by_mass.keys()), dtype=np.float64),
        "by_mass": by_mass,
    }


def _bracket_width_at_mass(
    table: dict[str, Any],
    mass_key: float,
    gamma: float,
    col_idx: int,
) -> tuple[float, float, float, float] | None:
    """Return (w_lo, lim_lo, w_hi, lim_hi) at exact mass_key, or None if gamma > max width."""
    ws, obs_arr, exp_arr = table["by_mass"][mass_key]
    arr = obs_arr if col_idx == 1 else exp_arr
    if gamma > float(ws[-1]):
        return None
    if gamma <= float(ws[0]):
        return (float(ws[0]), float(arr[0]), float(ws[0]), float(arr[0]))
    hi_i = int(np.searchsorted(ws, gamma, side="left"))
    if float(ws[hi_i]) == gamma:
        return (float(ws[hi_i]), float(arr[hi_i]), float(ws[hi_i]), float(arr[hi_i]))
    lo_i = hi_i - 1
    return (float(ws[lo_i]), float(arr[lo_i]), float(ws[hi_i]), float(arr[hi_i]))


def lookup_2d_limit(
    table: dict[str, Any],
    mass: float,
    gamma: float,
    *,
    column: str = "Observed",
    rule: str = "envelope",
) -> float | None:
    """Apply pre-frozen conservative local-box envelope or log-bilinear interpolation."""
    um = table["unique_masses"]
    if mass < float(um[0]) or mass > float(um[-1]) or gamma < WIDTH_MIN_GEV or gamma > WIDTH_MAX_GEV:
        return None
    col_idx = 1 if column == "Observed" else 2
    hi_m_i = int(np.searchsorted(um, mass, side="left"))
    if float(um[hi_m_i]) == mass:
        m_lo = m_hi = float(um[hi_m_i])
    else:
        m_lo = float(um[hi_m_i - 1])
        m_hi = float(um[hi_m_i])

    b_lo = _bracket_width_at_mass(table, m_lo, gamma, col_idx)
    b_hi = _bracket_width_at_mass(table, m_hi, gamma, col_idx)
    if b_lo is None or b_hi is None:
        return None

    if rule == "envelope":
        return float(max(b_lo[1], b_lo[3], b_hi[1], b_hi[3]))
    if rule == "log_bilinear":
        def _interp_w(br: tuple[float, float, float, float]) -> float:
            w0, l0, w1, l1 = br
            if w1 == w0:
                return math.log(l0)
            t = (gamma - w0) / (w1 - w0)
            return math.log(l0) + t * (math.log(l1) - math.log(l0))

        ly_lo = _interp_w(b_lo)
        ly_hi = _interp_w(b_hi)
        if m_hi == m_lo:
            return float(math.exp(ly_lo))
        tm = (mass - m_lo) / (m_hi - m_lo)
        return float(math.exp(ly_lo + tm * (ly_hi - ly_lo)))
    raise ValueError(f"Unknown 2D limit rule: {rule}")


def _interp_log_xsec(masses: np.ndarray, values: np.ndarray, m: float) -> float:
    idx = int(np.searchsorted(masses, m, side="left"))
    if idx <= 0:
        return float(values[0])
    if idx >= len(masses):
        return float(values[-1])
    if float(masses[idx]) == m:
        return float(values[idx])
    m0, m1 = float(masses[idx - 1]), float(masses[idx])
    t = (m - m0) / (m1 - m0)
    return float(math.exp(math.log(values[idx - 1]) + t * (math.log(values[idx]) - math.log(values[idx - 1]))))


_KINEMATICS_CACHE: dict[tuple[float, float, float, float], dict[str, Any]] = {}


def _compute_state_kinematics(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Any,
) -> dict[str, Any]:
    """Cache spectrum, one-loop widths, and interference proxy per (mu4, R, m5, Lambda)."""
    key = (round(mu4, 13), radius, m5, cutoff)
    cached = _KINEMATICS_CACHE.get(key)
    if cached is not None:
        return cached
    spec = prep.diagonalize(mu4, radius, m5, cutoff, constants)
    masses, vectors = spec["masses"], spec["vectors"]
    states_info = []
    heavy_for_proxy = []
    for a in range(1, len(masses)):
        ma = float(masses[a])
        ua = float(vectors[0, a])
        ua_sq = ua**2
        if ma < MASS_MIN_GEV or ma > MASS_MAX_GEV:
            states_info.append({"state_index": a, "mass_GeV": ma, "in_mass_box": False})
            continue
        sm_w = sm_like_one_loop_widths(ma, constants)
        coup = prep.cubic_tensor_slice(a, vectors, spec["mu"], spec["mh0_sq"], constants.vev)
        g_sc = prep.two_scalar_width(a, masses, coup)
        g_tot = ua_sq * sm_w["total"] + g_sc
        br_zz = (ua_sq * sm_w["ZZ"] / g_tot) if g_tot > 0 else 0.0
        states_info.append({
            "state_index": a, "mass_GeV": ma, "u_a_sq": ua_sq, "in_mass_box": True,
            "gamma_total_1loop_GeV": g_tot, "br_ZZ": br_zz,
        })
        heavy_for_proxy.append({"mass_GeV": ma, "gamma_total_1loop_GeV": g_tot, "u_a_sq": ua_sq})
    proxy_spec = {
        "h0_mass_GeV": float(masses[0]),
        "h0_u0_sq": float(vectors[0, 0] ** 2),
        "states": heavy_for_proxy,
    }
    prof = gg_zz_interference_profile(proxy_spec, constants) if heavy_for_proxy else {"has_heavy_states": False}
    interf_scale = max(0.0, 1.0 + float(prof["delta_total_interference_fraction"])) if prof.get("has_heavy_states") else 1.0
    out = {"states": states_info, "interf_scale": interf_scale}
    _KINEMATICS_CACHE[key] = out
    return out


def evaluate_point_ratio(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Any,
    xsec_table: dict[str, Any],
    ggh_table: dict[str, Any],
    vbf_table: dict[str, Any],
    *,
    column: str = "Observed",
    rule: str = "envelope",
    sigma_mode: str = "nominal",
    apply_interference_proxy: bool = False,
) -> tuple[float, int, int, dict[str, Any] | None]:
    """Return (max_ratio, n_covered, n_uncovered, dominant_state_info)."""
    if mu4 == 0.0:
        return 0.0, 0, 0, None
    kin = _compute_state_kinematics(mu4, radius, m5, cutoff, constants)
    gg_masses = np.asarray(xsec_table["ggF"]["mass_GeV"], dtype=np.float64)
    vbf_masses = np.asarray(xsec_table["VBF"]["mass_GeV"], dtype=np.float64)
    gg_vals = np.asarray(
        xsec_table["ggF"]["sigma_low_pb" if sigma_mode == "low" else "sigma_pb"], dtype=np.float64
    )
    vbf_vals = np.asarray(
        xsec_table["VBF"]["sigma_low_pb" if sigma_mode == "low" else "sigma_pb"], dtype=np.float64
    )
    interf_scale = kin["interf_scale"] if apply_interference_proxy else 1.0

    max_r = 0.0
    n_cov = 0
    n_uncov = 0
    dom: dict[str, Any] | None = None
    for st in kin["states"]:
        if not st["in_mass_box"]:
            n_uncov += 1
            continue
        ma = st["mass_GeV"]
        ua_sq = st["u_a_sq"]
        g_tot = st["gamma_total_1loop_GeV"]
        br_zz = st["br_ZZ"]

        lim_gg = lookup_2d_limit(ggh_table, ma, g_tot, column=column, rule=rule)
        lim_vbf = lookup_2d_limit(vbf_table, ma, g_tot, column=column, rule=rule)
        if lim_gg is None or lim_vbf is None:
            n_uncov += 1
            continue
        n_cov += 1
        sig_gg = ua_sq * _interp_log_xsec(gg_masses, gg_vals, ma) * br_zz * interf_scale
        sig_vbf = ua_sq * _interp_log_xsec(vbf_masses, vbf_vals, ma) * br_zz
        r_gg = sig_gg / lim_gg
        r_vbf = sig_vbf / lim_vbf
        r_a = max(r_gg, r_vbf)
        if r_a > max_r:
            max_r = r_a
            dom = {
                "state_index": st["state_index"],
                "mass_GeV": ma,
                "gamma_1loop_GeV": g_tot,
                "br_ZZ": br_zz,
                "mode": "ggF" if r_gg >= r_vbf else "VBF",
                "ratio": r_a,
                "limit_pb": lim_gg if r_gg >= r_vbf else lim_vbf,
            }
    return max_r, n_cov, n_uncov, dom


def _scan_mu4_excl(
    mu4_top: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Any,
    xsec_table: dict[str, Any],
    ggh_table: dict[str, Any],
    vbf_table: dict[str, Any],
    **kwargs: Any,
) -> dict[str, Any]:
    last_ok = 0.0
    first_excl: float | None = None
    cov_any = False
    dom_at_excl: dict[str, Any] | None = None
    for k in range(1, SCAN_STEPS + 1):
        mu4 = mu4_top * (k / SCAN_STEPS)
        r_val, n_cov, n_uncov, dom = evaluate_point_ratio(
            mu4, radius, m5, cutoff, constants, xsec_table, ggh_table, vbf_table, **kwargs
        )
        if n_cov > 0:
            cov_any = True
        if r_val > 1.0:
            first_excl = mu4
            dom_at_excl = dom
            break
        last_ok = mu4
    if not cov_any:
        return {"status": "not_covered", "mu4_excl_min_GeV": None}
    if first_excl is None:
        return {"status": "no_exclusion_in_scan", "mu4_excl_min_GeV": None}
    lo, hi = last_ok, first_excl
    for _ in range(BISECTION_STEPS):
        mid = 0.5 * (lo + hi)
        r_mid, _, _, dom_mid = evaluate_point_ratio(
            mid, radius, m5, cutoff, constants, xsec_table, ggh_table, vbf_table, **kwargs
        )
        if r_mid > 1.0:
            hi = mid
            dom_at_excl = dom_mid
        else:
            lo = mid
    return {
        "status": "excluded_in_scan",
        "mu4_excl_min_GeV": float(hi),
        "dominant_state": dom_at_excl,
    }


def main() -> int:
    # Verify ALL frozen SHA-256 hashes BEFORE reading any 2D limit value.
    if sha256_file(PREREG_PATH) != FROZEN_PREREG_SHA256:
        raise ValueError("Candidate B v2-A preregistration SHA-256 mismatch!")
    if sha256_file(CMS_ZIP) != CMS_ZIP_SHA256:
        raise ValueError("CMS-HIG-24-002 zip SHA-256 mismatch!")
    if sha256_file(THEORY_INPUTS) != THEORY_INPUTS_SHA256:
        raise ValueError("HXSWG theory inputs SHA-256 mismatch!")

    prereg = json.loads(PREREG_PATH.read_text(encoding="utf-8"))
    parent_prereg = json.loads((ROOT / "knowledgebase" / "candidate_b_restricted_test_preregistration.json").read_text(encoding="utf-8"))
    constants = prep.constants_from_preregistration(parent_prereg)
    theory_raw = json.loads(THEORY_INPUTS.read_text(encoding="utf-8"))
    # Parse exact HXSWG theory_inputs list-of-rows schema.
    xsec_table = {}
    for prod_key in ("ggF", "VBF"):
        rows = theory_raw[prod_key]
        masses = [float(r[0]) for r in rows]
        sigmas = [float(r[1]) for r in rows]
        lows = []
        for r in rows:
            sig = float(r[1])
            scale_dn = float(r[3]) / 100.0
            pdf_as = float(r[4]) / 100.0
            ew = min(1.0, float(r[5])) if (prod_key == "ggF" and r[5] is not None) else 1.0
            lows.append(max(sig * (1.0 - math.hypot(scale_dn, pdf_as)) * ew, 1e-30))
        xsec_table[prod_key] = {"mass_GeV": masses, "sigma_pb": sigmas, "sigma_low_pb": lows}

    with zipfile.ZipFile(CMS_ZIP) as zf:
        ggh_table = _parse_2d_table(zf, "Limits_2D_ggH.yaml", "ggF")
        vbf_table = _parse_2d_table(zf, "Limits_2D_VBFH.yaml", "VBF")

    # Load previous v1 bounds for side-by-side comparison.
    v1_cms = json.loads(V1_CMS_RESULT.read_text(encoding="utf-8"))
    v1_by_key = {
        (float(r["inverse_radius_GeV"]), float(r["m5_GeV"])): r
        for r in v1_cms.get("grid", [])
    }

    grid = prereg["model"]["parameter_grid"]
    cutoff = float(grid["cutoff_GeV"])
    variants = (
        ("primary", {"column": "Observed", "rule": "envelope", "sigma_mode": "nominal", "apply_interference_proxy": False}),
        ("expected_median", {"column": "Expected median", "rule": "envelope", "sigma_mode": "nominal", "apply_interference_proxy": False}),
        ("log_bilinear_interp", {"column": "Observed", "rule": "log_bilinear", "sigma_mode": "nominal", "apply_interference_proxy": False}),
        ("interference_proxy_shifted", {"column": "Observed", "rule": "envelope", "sigma_mode": "nominal", "apply_interference_proxy": True}),
        ("theory_low", {"column": "Observed", "rule": "envelope", "sigma_mode": "low", "apply_interference_proxy": False}),
    )

    grid_results = []
    stronger_count = 0
    for inv_r in grid["inverse_radius_GeV"]:
        radius = 1.0 / float(inv_r)
        for m5 in grid["m5_GeV"]:
            m5 = float(m5)
            levels, _, _ = prep.tower(radius, m5, cutoff)
            if levels < 1:
                continue
            mu4_top = prep.mu4_for_kappa(SCAN_KAPPA, radius, m5, cutoff, constants)
            v1_row = v1_by_key.get((float(inv_r), m5), {})
            rate_max = v1_row.get("rate_mu4_max_smaller_GeV")
            v1_excl = (v1_row.get("variants", {}).get("primary", {}) or {}).get("first_excluded_scan_mu4_GeV")

            var_out = {}
            for vname, vkwargs in variants:
                var_out[vname] = _scan_mu4_excl(
                    mu4_top, radius, m5, cutoff, constants, xsec_table, ggh_table, vbf_table, **vkwargs
                )
            prim = var_out["primary"]
            prim_excl = prim["mu4_excl_min_GeV"]
            if prim_excl is not None and rate_max is not None and prim_excl < rate_max:
                outcome = "exclusion_within_rate_allowed_region"
                stronger_count += 1
            elif prim_excl is not None:
                outcome = "exclusion_above_rate_bounds"
            else:
                outcome = prim["status"]

            print(f"Done R^-1={float(inv_r):.0f} m5={m5:.0f} (N={levels}): {outcome}, v2a={prim_excl}", flush=True)
            grid_results.append(
                {
                    "inverse_radius_GeV": float(inv_r),
                    "m5_GeV": m5,
                    "tower_levels": int(levels),
                    "mu4_scan_top_GeV": float(mu4_top),
                    "v1_rate_mu4_max_GeV": rate_max,
                    "v1_cms_excl_min_GeV": v1_excl,
                    "v2a_outcome": outcome,
                    "variants": var_out,
                }
            )

    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "preregistered_2d_oneloop_limit_comparison_bound_not_confirmation",
        "preregistration_id": prereg["preregistration_id"],
        "preregistration_sha256": FROZEN_PREREG_SHA256,
        "cms_zip_sha256": CMS_ZIP_SHA256,
        "theory_inputs_sha256": THEORY_INPUTS_SHA256,
        "sealed_file_opened": False,
        "sm_limit_note": "mu4 = 0 is the exact SM limit with zero heavy-scalar signal; bounds only, never confirmation.",
        "table_summary": {
            "ggH": {"rows": ggh_table["n_rows"], "unique_masses": int(len(ggh_table["unique_masses"])), "mass_range": [float(ggh_table["unique_masses"][0]), float(ggh_table["unique_masses"][-1])]},
            "VBFH": {"rows": vbf_table["n_rows"], "unique_masses": int(len(vbf_table["unique_masses"])), "mass_range": [float(vbf_table["unique_masses"][0]), float(vbf_table["unique_masses"][-1])]},
        },
        "summary": {
            "total_grid_points": len(grid_results),
            "v2a_stronger_than_rate_bounds": stronger_count,
            "v2a_not_covered": sum(1 for r in grid_results if r["v2a_outcome"] == "not_covered"),
            "v2a_no_exclusion_in_scan": sum(1 for r in grid_results if r["v2a_outcome"] == "no_exclusion_in_scan"),
        },
        "grid_points": grid_results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} (sha256={sha256_file(OUTPUT)})")
    print(json.dumps(payload["summary"], indent=2))
    for r in grid_results:
        print(
            f"R^-1={r['inverse_radius_GeV']:6.0f} m5={r['m5_GeV']:6.0f} | "
            f"v1_rate={r['v1_rate_mu4_max_GeV']} v1_cms={r['v1_cms_excl_min_GeV']} | "
            f"v2a={r['variants']['primary']['mu4_excl_min_GeV']} ({r['v2a_outcome']})"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
