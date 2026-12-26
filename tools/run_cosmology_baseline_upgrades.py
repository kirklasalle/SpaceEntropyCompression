"""Full-covariance flat-LCDM baseline upgrades and public-catalog summaries (2026-12-25).

All outputs are strictly labelled baseline_only_not_EMRF — they are standard-cosmology
baselines and pinned catalog inventories, NOT evidence for Candidate A or Candidate B.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT / "data" / "external"
OUT = ROOT / "results" / "real_data_followup" / "regime_baseline_upgrades_2026-12-25.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _flat_lcdm_ez_inv(z: float, omega_m: float) -> float:
    return 1.0 / math.sqrt(omega_m * (1.0 + z) ** 3 + (1.0 - omega_m))


def _flat_lcdm_mu_offset_free(z_arr: np.ndarray, omega_m: float) -> np.ndarray:
    """5 * log10((1+z) * int_0^z dz'/E(z')) with H0/c absorbed into free M."""
    order = np.argsort(z_arr)
    z_sorted = z_arr[order]
    integ = np.empty_like(z_sorted)
    prev_z = 0.0
    acc = 0.0
    for i, zi in enumerate(z_sorted):
        if zi > prev_z:
            seg, _ = quad(_flat_lcdm_ez_inv, prev_z, zi, args=(omega_m,), epsabs=1e-10, epsrel=1e-10)
            acc += seg
            prev_z = float(zi)
        integ[i] = acc
    out = np.empty_like(z_sorted)
    out[order] = 5.0 * np.log10((1.0 + z_sorted) * integ)
    return out


def _read_simple_fits_2d_float64(path: Path) -> np.ndarray:
    """Read a primary-HDU BIG-ENDIAN FLOAT64 2D FITS image without optional astropy."""
    data = path.read_bytes()
    pos = 0
    hdr: dict[str, Any] = {}
    while pos < len(data):
        block = data[pos : pos + 2880]
        pos += 2880
        ended = False
        for i in range(0, 2880, 80):
            card = block[i : i + 80].decode("ascii", errors="ignore")
            if card.startswith("END"):
                ended = True
                break
            if "=" in card[:10]:
                k, rest = card.split("=", 1)
                val = rest.split("/", 1)[0].strip()
                hdr[k.strip()] = val
        if ended:
            break
    bitpix = int(hdr["BITPIX"])
    naxis = int(hdr["NAXIS"])
    if naxis != 2:
        raise ValueError(f"Expected 2D FITS image, got NAXIS={naxis}")
    n1, n2 = int(hdr["NAXIS1"]), int(hdr["NAXIS2"])
    dtype_map = {-64: ">f8", -32: ">f4"}
    if bitpix not in dtype_map:
        raise ValueError(f"Unsupported FITS BITPIX={bitpix}")
    n_bytes = n1 * n2 * (abs(bitpix) // 8)
    arr = np.frombuffer(data[pos : pos + n_bytes], dtype=dtype_map[bitpix]).astype(np.float64)
    return arr.reshape((n2, n1))


def fit_desi_dr2_bao() -> dict[str, Any]:
    mean_path = EXT / "desi_dr2_bao" / "desi_gaussian_bao_ALL_GCcomb_mean.txt"
    cov_path = EXT / "desi_dr2_bao" / "desi_gaussian_bao_ALL_GCcomb_cov.txt"
    means = np.genfromtxt(mean_path, dtype=None, encoding="utf-8")
    cov = np.loadtxt(cov_path, dtype=np.float64)
    if cov.shape != (len(means), len(means)) or not np.allclose(cov, cov.T, rtol=1e-12, atol=1e-12):
        raise ValueError("Invalid DESI DR2 covariance matrix")
    chol = np.linalg.cholesky(cov)
    observed = np.array([row[1] for row in means], dtype=np.float64)
    whitened = np.linalg.solve(chol, observed)

    def evaluate(omega_m: float) -> tuple[float, float]:
        pred = []
        for z, _, obs in means:
            dm, _ = quad(_flat_lcdm_ez_inv, 0.0, float(z), args=(omega_m,), epsabs=1e-10)
            dh = _flat_lcdm_ez_inv(float(z), omega_m)
            table = {
                "DM_over_rs": dm,
                "DH_over_rs": dh,
                "DV_over_rs": (float(z) * dm**2 * dh) ** (1.0 / 3.0),
            }
            pred.append(table[str(obs)])
        vec = np.linalg.solve(chol, np.asarray(pred, dtype=np.float64))
        scale = float((vec @ whitened) / (vec @ vec))
        resid = whitened - scale * vec
        return float(resid @ resid), scale

    fit = minimize_scalar(lambda om: evaluate(om)[0], bounds=(0.05, 0.6), method="bounded", options={"xatol": 1e-10})
    if not fit.success:
        raise RuntimeError("DESI DR2 optimizer failed")
    chi2, scale = evaluate(float(fit.x))
    n = len(means)
    minus2log_l = chi2 + 2.0 * float(np.sum(np.log(np.diag(chol)))) + n * math.log(2.0 * math.pi)
    return {
        "dataset": "desi-dr2-bao",
        "evidence_grade": "baseline_only_not_EMRF",
        "model": "flat LCDM with free c/(H0 rd)",
        "omega_m": float(fit.x),
        "c_over_H0_rd": scale,
        "chi2": chi2,
        "n": n,
        "k": 2,
        "degrees_of_freedom": n - 2,
        "covariance_used": True,
        "minus2log_likelihood": minus2log_l,
        "BIC": minus2log_l + 2.0 * math.log(n),
        "holdings": [
            {"path": str(mean_path.relative_to(ROOT)).replace("\\", "/"), "bytes": mean_path.stat().st_size, "sha256": sha256_file(mean_path)},
            {"path": str(cov_path.relative_to(ROOT)).replace("\\", "/"), "bytes": cov_path.stat().st_size, "sha256": sha256_file(cov_path)},
        ],
    }


def _marg_chi2(delta: np.ndarray, inv_cov_or_chol: np.ndarray, *, is_chol: bool) -> float:
    if is_chol:
        ones = np.ones_like(delta)
        w_d = np.linalg.solve(inv_cov_or_chol, delta)
        w_1 = np.linalg.solve(inv_cov_or_chol, ones)
        a = float(w_d @ w_d)
        b = float(w_d @ w_1)
        c = float(w_1 @ w_1)
    else:
        ic = inv_cov_or_chol
        a = float(delta @ ic @ delta)
        b = float(np.sum(ic @ delta))
        c = float(np.sum(ic))
    return a - (b * b) / c


def fit_des_dovekie() -> dict[str, Any]:
    hd_path = EXT / "des_dovekie" / "DES-Dovekie_HD.csv"
    cov_path = EXT / "des_dovekie" / "STAT+SYS.npz"
    varnames: list[str] = []
    z_list, mu_list = [], []
    for raw_line in hd_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("VARNAMES:"):
            varnames = line.split()[1:]
            continue
        if line.startswith("SN:"):
            fields = line.split()[1:]
            row = dict(zip(varnames, fields, strict=False))
            z_hd = float(row["zHD"])
            if z_hd > 0.0:
                z_list.append(z_hd)
                mu_list.append(float(row["MU"]))
    z_arr = np.asarray(z_list, dtype=np.float64)
    mu_obs = np.asarray(mu_list, dtype=np.float64)
    n = len(z_arr)

    # Per DES-Dovekie-SN_Likelihood.py, STAT+SYS.npz stores upper-triangular INVERSE covariance.
    npz = np.load(cov_path)
    nsn = int(np.asarray(npz["nsn"]).ravel()[0])
    if nsn != n:
        raise ValueError(f"DES-Dovekie HD ({n}) and STAT+SYS ({nsn}) size mismatch")
    packed = np.asarray(npz["cov"], dtype=np.float64)
    inv_cov = np.zeros((n, n), dtype=np.float64)
    iu = np.triu_indices(n)
    inv_cov[iu] = packed
    i_lower = np.tril_indices(n, -1)
    inv_cov[i_lower] = inv_cov.T[i_lower]

    def eval_chi2(omega_m: float) -> float:
        delta = _flat_lcdm_mu_offset_free(z_arr, omega_m) - mu_obs
        return _marg_chi2(delta, inv_cov, is_chol=False)

    fit = minimize_scalar(eval_chi2, bounds=(0.05, 0.7), method="bounded", options={"xatol": 1e-6})
    if not fit.success:
        raise RuntimeError("DES-Dovekie optimizer failed")
    om = float(fit.x)
    chi2 = float(fit.fun)
    return {
        "dataset": "des-dovekie-sn5yr",
        "evidence_grade": "baseline_only_not_EMRF",
        "model": "flat LCDM, absolute offset M marginalized analytically (does not measure H0)",
        "omega_m": om,
        "chi2": chi2,
        "n": n,
        "k": 1,
        "degrees_of_freedom": n - 1,
        "chi2_per_dof": chi2 / (n - 1),
        "covariance_used": True,
        "matrix_convention": "upper_triangular_inverse_covariance_per_DES-Dovekie-SN_Likelihood.py",
        "holdings": [
            {"path": str(hd_path.relative_to(ROOT)).replace("\\", "/"), "bytes": hd_path.stat().st_size, "sha256": sha256_file(hd_path)},
            {"path": str(cov_path.relative_to(ROOT)).replace("\\", "/"), "bytes": cov_path.stat().st_size, "sha256": sha256_file(cov_path)},
        ],
    }


def fit_union3() -> dict[str, Any]:
    fits_path = EXT / "union3" / "mu_mat_union3_cosmo=2_mu.fits"
    mat = _read_simple_fits_2d_float64(fits_path)
    # Standard Rubin mu_mat layout: row 0 cols 1.. = z, col 0 rows 1.. = mu, block [1:,1:] = inv_cov (with 0,0 sentinel).
    z_arr = mat[0, 1:]
    mu_obs = mat[1:, 0]
    inv_cov = mat[1:, 1:]
    n = len(z_arr)
    if not np.allclose(inv_cov, inv_cov.T, rtol=1e-6, atol=1e-6):
        raise ValueError("Union3 inverse covariance matrix is not symmetric")

    def eval_chi2(omega_m: float) -> float:
        delta = _flat_lcdm_mu_offset_free(z_arr, omega_m) - mu_obs
        return _marg_chi2(delta, inv_cov, is_chol=False)

    fit = minimize_scalar(eval_chi2, bounds=(0.05, 0.7), method="bounded", options={"xatol": 1e-8})
    if not fit.success:
        raise RuntimeError("Union3 optimizer failed")
    om = float(fit.x)
    chi2 = float(fit.fun)
    return {
        "dataset": "union3-unity",
        "evidence_grade": "baseline_only_not_EMRF",
        "model": "flat LCDM on binned Union3/UNITY1.5 (22 spline nodes), M marginalized analytically",
        "omega_m": om,
        "chi2": chi2,
        "n": n,
        "k": 1,
        "degrees_of_freedom": n - 1,
        "chi2_per_dof": chi2 / (n - 1),
        "covariance_used": True,
        "matrix_shape": list(mat.shape),
        "holdings": [
            {"path": str(fits_path.relative_to(ROOT)).replace("\\", "/"), "bytes": fits_path.stat().st_size, "sha256": sha256_file(fits_path)},
        ],
    }


def summarize_catalogs() -> dict[str, Any]:
    # GWOSC
    gw_path = EXT / "gwosc" / "gwtc_all.json"
    gw = json.loads(gw_path.read_text(encoding="utf-8"))
    evs = gw.get("events", {})
    by_cat = dict(sorted(Counter(v.get("catalog.shortName", "?") for v in evs.values()).items()))
    gw25_keys = sorted(k for k in evs if "250114" in k)

    # Bullet Cluster SL
    bc_path = EXT / "bullet_cluster" / "SL_multiple_image_catalog.txt"
    bc_rows = [
        line
        for line in bc_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]

    # Euclid DR1-Foundation ECLIPSE
    ec_path = EXT / "euclid_dr1_eclipse" / "ECLIPSE_object_catalogue.zip"
    with zipfile.ZipFile(ec_path) as zf:
        csv_name = next(n for n in zf.namelist() if n.lower().endswith(".csv"))
        with zf.open(csv_name) as fh:
            reader = csv.reader(io.TextIOWrapper(fh, encoding="utf-8-sig"))
            ec_header = next(reader, [])
            ec_count = sum(1 for _ in reader)

    return {
        "gwosc_gwtc_cumulative": {
            "total_event_keys": len(evs),
            "by_catalog": by_cat,
            "gw250114_keys": gw25_keys,
            "path": str(gw_path.relative_to(ROOT)).replace("\\", "/"),
            "bytes": gw_path.stat().st_size,
            "sha256": sha256_file(gw_path),
        },
        "bullet_cluster_jwst_sl_2025": {
            "multiple_image_rows": len(bc_rows),
            "path": str(bc_path.relative_to(ROOT)).replace("\\", "/"),
            "bytes": bc_path.stat().st_size,
            "sha256": sha256_file(bc_path),
            "note": "Strong-lensing image catalog only; 2D convergence FITS map not in Zenodo 15208501.",
        },
        "euclid_dr1_eclipse_lenses": {
            "csv_member": csv_name,
            "candidate_rows": ec_count,
            "columns_count": len(ec_header),
            "columns_sample": ec_header[:15],
            "path": str(ec_path.relative_to(ROOT)).replace("\\", "/"),
            "bytes": ec_path.stat().st_size,
            "sha256": sha256_file(ec_path),
        },
    }


def main() -> int:
    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_grade": "baseline_only_not_EMRF",
        "notes": "Standard flat-LCDM baseline fits and pinned catalog summaries. Not tests of Candidate A or B.",
        "desi_dr2_bao": fit_desi_dr2_bao(),
        "des_dovekie_sn5yr": fit_des_dovekie(),
        "union3_unity": fit_union3(),
        "catalog_summaries": summarize_catalogs(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} (sha256={sha256_file(OUT)})")
    print(json.dumps({
        "desi_dr2": {k: payload["desi_dr2_bao"][k] for k in ("omega_m", "c_over_H0_rd", "chi2", "degrees_of_freedom")},
        "des_dovekie": {k: payload["des_dovekie_sn5yr"][k] for k in ("omega_m", "chi2", "n", "degrees_of_freedom", "matrix_convention")},
        "union3": {k: payload["union3_unity"][k] for k in ("omega_m", "chi2", "n", "degrees_of_freedom")},
        "gwosc_total": payload["catalog_summaries"]["gwosc_gwtc_cumulative"]["total_event_keys"],
        "bullet_sl_rows": payload["catalog_summaries"]["bullet_cluster_jwst_sl_2025"]["multiple_image_rows"],
        "eclipse_rows": payload["catalog_summaries"]["euclid_dr1_eclipse_lenses"]["candidate_rows"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
