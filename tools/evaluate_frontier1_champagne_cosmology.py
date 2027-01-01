"""EMRF Frontier 1 v1: Candidate-A/B-agnostic full-covariance cosmology evaluator.

Tests void-vs-pressure and emergent-expansion cosmological models directly against
SHA-256-pinned full-covariance real datasets under frozen preregistration
`research/preregistrations/frontier1_champagne_cosmology_v1.json`:

  - M0_flat_lcdm                    : Flat LCDM null baseline (k_shape=1)
  - M1_cpl_reference                : Phenomenological CPL w0-wa reference (k_shape=3)
  - M2_timescape_tracker            : Wiltshire exact Timescape tracker, zero Lambda (k_shape=1)
  - M3A_horizon_entropy_equipartition: Generalized Tsallis/Padmanabhan equipartition (k_shape=2)
  - M3A_zero_const_diagnostic       : Zero-constant horizon-entropy power law (k_shape=1)
  - M3B_sfrd_matter_conversion      : Madau-Dickinson SFRD matter->DE conversion, zero Lambda (k_shape=1)

Explicit epistemic scope:
  candidate_a_b_agnostic = True
  candidate_confirmed    = False
  No outcome in this module confirms or falsifies EMRF Candidate A or Candidate B.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import brentq, minimize, minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from emergent_matter_model.pantheon_inference import read_covariance  # noqa: E402

DEFAULT_PREREG = ROOT / "research" / "preregistrations" / "frontier1_champagne_cosmology_v1.json"
DEFAULT_OUTPUT = (
    ROOT / "results" / "real_data_followup" / "frontier1_champagne_cosmology_v1_2026-12-31.json"
)
DEFAULT_BASELINES_PATH = (
    ROOT / "results" / "real_data_followup" / "regime_baseline_upgrades_2026-12-25.json"
)
DEFAULT_PANTHEON_BASELINE_PATH = (
    ROOT / "results" / "real_data_followup" / "pantheon_baseline.json"
)

_GL_X64, _GL_W64 = np.polynomial.legendre.leggauss(64)
_GL_UNIT_X = 0.5 * (_GL_X64 + 1.0)
_GL_UNIT_W = 0.5 * _GL_W64
_Z_POS_GRID = np.linspace(0.0, 2.5, 251)

MODEL_ORDER = (
    "M0_flat_lcdm",
    "M1_cpl_reference",
    "M2_timescape_tracker",
    "M3A_horizon_entropy_equipartition",
    "M3A_zero_const_diagnostic",
    "M3B_sfrd_matter_conversion",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_pinned_inputs(prereg: dict[str, Any]) -> list[dict[str, Any]]:
    checks: list[dict[str, Any]] = []
    for ds_name, ds_cfg in prereg["pinned_local_inputs"].items():
        for key, entry in ds_cfg.items():
            if not isinstance(entry, dict) or "logical_path" not in entry:
                continue
            full_path = ROOT / entry["logical_path"]
            if not full_path.is_file():
                raise FileNotFoundError(f"Pinned input missing for {ds_name}.{key}: {full_path}")
            actual_bytes = full_path.stat().st_size
            actual_sha = sha256_file(full_path)
            if actual_bytes != entry["bytes"] or actual_sha != entry["sha256"]:
                raise ValueError(
                    f"SHA-256 or byte mismatch for {ds_name}.{key}: "
                    f"expected {entry['sha256']} ({entry['bytes']}), "
                    f"got {actual_sha} ({actual_bytes})"
                )
            checks.append(
                {
                    "dataset": ds_name,
                    "role_key": key,
                    "logical_path": entry["logical_path"],
                    "bytes": actual_bytes,
                    "sha256": actual_sha,
                    "verified": True,
                }
            )
    return checks


# ---------------------------------------------------------------------------
# Cosmological models: exact dimensionless (D_M, D_H, D_V) in units of c / H0
# ---------------------------------------------------------------------------


def _gl_comoving_integral(
    z_arr: np.ndarray,
    inv_ez_fn: Callable[[np.ndarray], np.ndarray],
) -> np.ndarray:
    z = np.asarray(z_arr, dtype=np.float64)
    z_nodes = z[:, None] * _GL_UNIT_X[None, :]
    vals = inv_ez_fn(z_nodes)
    return z * (vals @ _GL_UNIT_W)


def lcdm_distances(z_arr: np.ndarray, omega_m: float) -> tuple[np.ndarray, np.ndarray]:
    if not (0.0 < omega_m < 1.0):
        raise ValueError("omega_m must lie in (0, 1)")
    z = np.asarray(z_arr, dtype=np.float64)

    def inv_ez(zp: np.ndarray) -> np.ndarray:
        return 1.0 / np.sqrt(omega_m * (1.0 + zp) ** 3 + (1.0 - omega_m))

    dm = _gl_comoving_integral(z, inv_ez)
    dh = inv_ez(z)
    return dm, dh


def cpl_e2(z: np.ndarray, omega_m: float, w0: float, wa: float) -> np.ndarray:
    zp1 = 1.0 + z
    exp_arg = np.clip(-3.0 * wa * (z / zp1), -700.0, 700.0)
    de = (1.0 - omega_m) * (zp1 ** (3.0 * (1.0 + w0 + wa))) * np.exp(exp_arg)
    return omega_m * (zp1 ** 3) + de


def cpl_distances(
    z_arr: np.ndarray,
    omega_m: float,
    w0: float,
    wa: float,
) -> tuple[np.ndarray, np.ndarray] | None:
    if not (0.0 < omega_m < 1.0):
        return None
    if np.any(cpl_e2(_Z_POS_GRID, omega_m, w0, wa) <= 1e-12):
        return None
    z = np.asarray(z_arr, dtype=np.float64)
    if np.any(cpl_e2(z, omega_m, w0, wa) <= 1e-12):
        return None

    def inv_ez(zp: np.ndarray) -> np.ndarray:
        e2 = cpl_e2(zp, omega_m, w0, wa)
        if np.any(e2 <= 1e-12) or not np.all(np.isfinite(e2)):
            return np.full_like(zp, np.nan)
        return 1.0 / np.sqrt(e2)

    dm = _gl_comoving_integral(z, inv_ez)
    dh = inv_ez(z)
    if not (np.all(np.isfinite(dm)) and np.all(np.isfinite(dh))):
        return None
    return dm, dh


# --- M2: Wiltshire exact Timescape tracker (arXiv:0909.0749, arXiv:1706.07236) ---


def timescape_fv_of_u(u: np.ndarray | float, fv0: float) -> np.ndarray | float:
    return (fv0 * u) / (1.0 - fv0 + fv0 * u)


def timescape_one_plus_z(u: float, fv0: float) -> float:
    fv = (fv0 * u) / (1.0 - fv0 + fv0 * u)
    return ((2.0 + fv) / (2.0 + fv0)) * (u ** (-2.0 / 3.0)) * ((1.0 - fv0 + fv0 * u) ** (-1.0 / 3.0))


def timescape_F_analytic(y: float, fv0: float) -> float:
    """Closed-form Wiltshire F(y) primitive (valid for fv0 > 0)."""
    if fv0 <= 0.0:
        return 2.0 * y
    b_hat = 2.0 * (1.0 - fv0) / (3.0 * fv0)
    c = b_hat ** (1.0 / 3.0)
    log_term = (c / 6.0) * math.log(((y + c) ** 2) / (y * y - c * y + c * c))
    atan_term = (c / math.sqrt(3.0)) * math.atan((2.0 * y - c) / (math.sqrt(3.0) * c))
    return 2.0 * y + log_term + atan_term


def timescape_F_diff_integral(u_arr: np.ndarray, fv0: float) -> np.ndarray:
    """Singularity-free exact Gauss-Legendre integral for F(1) - F(u^(1/3))."""
    y0 = np.asarray(u_arr, dtype=np.float64) ** (1.0 / 3.0)
    y_nodes = y0[:, None] + (1.0 - y0)[:, None] * _GL_UNIT_X[None, :]
    y3 = y_nodes ** 3
    om_fv0 = 1.0 - fv0
    integrand = 6.0 * (om_fv0 + fv0 * y3) / (2.0 * om_fv0 + 3.0 * fv0 * y3)
    return (1.0 - y0) * (integrand @ _GL_UNIT_W)


def _timescape_invert_z_exact(z_scalar: float, fv0: float) -> float:
    if z_scalar <= 0.0:
        return 1.0
    target = 1.0 + z_scalar
    lo = 1e-12
    while timescape_one_plus_z(lo, fv0) <= target:
        lo *= 1e-3
    return float(brentq(lambda u: timescape_one_plus_z(u, fv0) - target, lo, 1.0, xtol=1e-14, rtol=1e-13))


def timescape_distances(
    z_arr: np.ndarray,
    fv0: float,
    *,
    exact_root: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    if not (0.0 < fv0 < 1.0):
        raise ValueError("fv0 must lie in (0, 1)")
    z = np.asarray(z_arr, dtype=np.float64)
    if exact_root or z.size <= 32:
        u = np.array([_timescape_invert_z_exact(float(zi), fv0) for zi in z], dtype=np.float64)
    else:
        z_max = float(np.max(z)) * 1.02 + 1e-4
        u_lo = _timescape_invert_z_exact(z_max, fv0) * 0.8
        u_grid = np.geomspace(max(u_lo, 1e-12), 1.0, 256)
        log1pz_grid = np.log1p(
            np.array([timescape_one_plus_z(float(ug), fv0) - 1.0 for ug in u_grid], dtype=np.float64)
        )
        # u increases => z decreases; reverse for strictly increasing spline x
        cs = CubicSpline(log1pz_grid[::-1], np.log(u_grid[::-1]), bc_type="natural")
        u = np.exp(cs(np.log1p(z)))
        u = np.clip(u, 1e-12, 1.0)

    fv = timescape_fv_of_u(u, fv0)
    h0_t0 = (4.0 + fv0 + 4.0 * fv0 * fv0) / 6.0
    f_diff = timescape_F_diff_integral(u, fv0)
    dm = h0_t0 * (1.0 + z) * (u ** (2.0 / 3.0)) * f_diff
    dh = u * (4.0 + fv0 + 4.0 * fv0 * fv0) / (4.0 + fv + 4.0 * fv * fv)
    return dm, dh


# --- M3A: Generalized Tsallis/Padmanabhan horizon-entropy equipartition ---


def horizon_entropy_distances(
    z_arr: np.ndarray,
    omega_m: float,
    delta: float,
) -> tuple[np.ndarray, np.ndarray] | None:
    if not (0.0 < omega_m < 1.0) or abs(2.0 - delta) < 1e-6 or delta >= 2.0:
        return None
    exponent = 1.0 / (2.0 * (2.0 - delta))
    z = np.asarray(z_arr, dtype=np.float64)

    def inv_ez(zp: np.ndarray) -> np.ndarray:
        base = omega_m * (1.0 + zp) ** 3 + (1.0 - omega_m)
        return base ** (-exponent)

    dm = _gl_comoving_integral(z, inv_ez)
    dh = inv_ez(z)
    if not (np.all(np.isfinite(dm)) and np.all(np.isfinite(dh))):
        return None
    return dm, dh


def horizon_entropy_zero_const_distances(
    z_arr: np.ndarray,
    delta: float,
) -> tuple[np.ndarray, np.ndarray] | None:
    if delta >= 2.0 or abs(2.0 - delta) < 1e-6:
        return None
    alpha = 3.0 / (2.0 * (2.0 - delta))
    z = np.asarray(z_arr, dtype=np.float64)
    zp1 = 1.0 + z
    if abs(1.0 - alpha) < 1e-9:
        dm = np.log(zp1)
    else:
        dm = (zp1 ** (1.0 - alpha) - 1.0) / (1.0 - alpha)
    dh = zp1 ** (-alpha)
    if not (np.all(np.isfinite(dm)) and np.all(np.isfinite(dh))):
        return None
    return dm, dh


# --- M3B: Madau-Dickinson SFRD matter-to-DE conversion (zero primordial Lambda) ---


def madau_dickinson_psi(z: float | np.ndarray) -> float | np.ndarray:
    zp1 = 1.0 + z
    return 0.015 * (zp1 ** 2.7) / (1.0 + (zp1 / 2.9) ** 5.6)


def solve_sfrd_conversion_ode(
    omega_m0: float,
    z_max: float = 20.0,
) -> tuple[float, Any, float]:
    """Solve coupled matter->DE conversion ODE with shooting BC y_de(z_max) = 0."""
    if not (0.0 < omega_m0 < 1.0):
        raise ValueError("omega_m0 must lie in (0, 1)")

    def integrate_for_xi(xi: float) -> Any:
        def rhs(z: float, y: np.ndarray) -> list[float]:
            ym_com, yde = float(y[0]), float(y[1])
            e2 = max(ym_com * (1.0 + z) ** 3 + yde, 1e-12)
            ez = math.sqrt(e2)
            psi = float(madau_dickinson_psi(z))
            return [
                xi * psi / ((1.0 + z) * ez),
                -xi * ((1.0 + z) ** 2) * psi / ez,
            ]

        return solve_ivp(
            rhs,
            (0.0, z_max),
            [omega_m0, 1.0 - omega_m0],
            method="DOP853",
            rtol=1e-10,
            atol=1e-12,
            dense_output=True,
        )

    def terminal_yde(xi: float) -> float:
        sol = integrate_for_xi(xi)
        return float(sol.y[1, -1])

    xi_lo = 1e-5
    xi_hi = 0.5
    f_lo = terminal_yde(xi_lo)
    f_hi = terminal_yde(xi_hi)
    while f_lo <= 0.0 and xi_lo > 1e-12:
        xi_lo *= 0.1
        f_lo = terminal_yde(xi_lo)
    while f_hi >= 0.0 and xi_hi < 1e4:
        xi_hi *= 2.5
        f_hi = terminal_yde(xi_hi)
    if f_lo <= 0.0 or f_hi >= 0.0:
        raise RuntimeError(f"Failed to bracket SFRD shooting xi for omega_m0={omega_m0}")

    xi_star = float(brentq(terminal_yde, xi_lo, xi_hi, xtol=1e-12, rtol=1e-11))
    sol_star = integrate_for_xi(xi_star)
    bc_resid = float(sol_star.y[1, -1])
    return xi_star, sol_star, bc_resid


def sfrd_conversion_distances(
    z_arr: np.ndarray,
    omega_m0: float,
    z_max: float = 20.0,
) -> tuple[np.ndarray, np.ndarray, float, float]:
    xi_star, sol, bc_resid = solve_sfrd_conversion_ode(omega_m0, z_max=z_max)
    z = np.asarray(z_arr, dtype=np.float64)

    def inv_ez(zp: np.ndarray) -> np.ndarray:
        shape = zp.shape
        vals = sol.sol(zp.ravel())
        ym_com = vals[0]
        yde = np.maximum(vals[1], 0.0)
        e2 = np.maximum(ym_com * (1.0 + zp.ravel()) ** 3 + yde, 1e-12)
        return (1.0 / np.sqrt(e2)).reshape(shape)

    dm = _gl_comoving_integral(z, inv_ez)
    dh = inv_ez(z)
    return dm, dh, xi_star, bc_resid


def _dispatch_distances(
    model_id: str,
    params: tuple[float, ...],
    z_arr: np.ndarray,
    *,
    exact_ts: bool = False,
) -> tuple[np.ndarray, np.ndarray] | None:
    if model_id == "M0_flat_lcdm":
        return lcdm_distances(z_arr, params[0])
    if model_id == "M1_cpl_reference":
        return cpl_distances(z_arr, params[0], params[1], params[2])
    if model_id == "M2_timescape_tracker":
        return timescape_distances(z_arr, params[0], exact_root=exact_ts)
    if model_id == "M3A_horizon_entropy_equipartition":
        return horizon_entropy_distances(z_arr, params[0], params[1])
    if model_id == "M3A_zero_const_diagnostic":
        return horizon_entropy_zero_const_distances(z_arr, params[0])
    if model_id == "M3B_sfrd_matter_conversion":
        dm, dh, _, _ = sfrd_conversion_distances(z_arr, params[0])
        return dm, dh
    raise ValueError(f"Unknown model_id: {model_id}")


# ---------------------------------------------------------------------------
# Full-covariance real-data likelihood loaders
# ---------------------------------------------------------------------------


def load_desi_dr2_bao(prereg: dict[str, Any]) -> dict[str, Any]:
    cfg = prereg["pinned_local_inputs"]["desi_dr2_bao"]
    mean_path = ROOT / cfg["mean_file"]["logical_path"]
    cov_path = ROOT / cfg["cov_file"]["logical_path"]
    rows = np.genfromtxt(mean_path, dtype=None, encoding="utf-8")
    cov = np.loadtxt(cov_path, dtype=np.float64)
    if cov.shape != (len(rows), len(rows)) or not np.allclose(cov, cov.T, rtol=1e-12, atol=1e-12):
        raise ValueError("Invalid DESI DR2 covariance matrix")
    chol = cholesky(cov, lower=True, check_finite=True)
    z = np.array([float(r[0]) for r in rows], dtype=np.float64)
    obs_val = np.array([float(r[1]) for r in rows], dtype=np.float64)
    obs_kind = [str(r[2]) for r in rows]
    whitened_obs = solve_triangular(chol, obs_val, lower=True, check_finite=True)
    return {
        "name": "desi_dr2_bao",
        "n": len(z),
        "z": z,
        "obs_val": obs_val,
        "obs_kind": obs_kind,
        "chol": chol,
        "whitened_obs": whitened_obs,
        "diag_sigma": np.sqrt(np.diag(cov)),
    }


def eval_desi_dr2(
    data: dict[str, Any],
    dm: np.ndarray,
    dh: np.ndarray,
) -> tuple[float, float, np.ndarray]:
    z = data["z"]
    pred = np.empty(data["n"], dtype=np.float64)
    for i, kind in enumerate(data["obs_kind"]):
        if kind == "DM_over_rs":
            pred[i] = dm[i]
        elif kind == "DH_over_rs":
            pred[i] = dh[i]
        elif kind == "DV_over_rs":
            pred[i] = (z[i] * (dm[i] ** 2) * dh[i]) ** (1.0 / 3.0)
        else:
            raise ValueError(f"Unknown DESI observable: {kind}")
    if not np.all(np.isfinite(pred)) or np.any(pred <= 0.0):
        return float("inf"), float("nan"), np.full_like(pred, np.nan)
    w_pred = solve_triangular(data["chol"], pred, lower=True, check_finite=True)
    scale = float((w_pred @ data["whitened_obs"]) / (w_pred @ w_pred))
    resid_w = data["whitened_obs"] - scale * w_pred
    return float(resid_w @ resid_w), scale, scale * pred


def load_pantheon_plus(prereg: dict[str, Any]) -> dict[str, Any]:
    cfg = prereg["pinned_local_inputs"]["pantheon_plus"]
    dat_path = ROOT / cfg["data_file"]["logical_path"]
    cov_path = ROOT / cfg["cov_file"]["logical_path"]
    table = np.genfromtxt(dat_path, names=True, dtype=None, encoding="utf-8")
    cov_full, asym = read_covariance(cov_path, len(table))
    mask = table["zHD"] > 0.01
    sample = table[mask]
    cov = cov_full[np.ix_(mask, mask)]
    chol = cholesky(cov, lower=True, check_finite=True)
    obs = np.asarray(sample["m_b_corr"], dtype=np.float64)
    w_obs = solve_triangular(chol, obs, lower=True, check_finite=True)
    w_one = solve_triangular(chol, np.ones(len(obs), dtype=np.float64), lower=True, check_finite=True)
    return {
        "name": "pantheon_plus",
        "n": len(obs),
        "z_hd": np.asarray(sample["zHD"], dtype=np.float64),
        "z_hel": np.asarray(sample["zHEL"], dtype=np.float64),
        "obs": obs,
        "chol": chol,
        "w_obs": w_obs,
        "w_one": w_one,
        "c_norm": float(w_one @ w_one),
        "cov_asymmetry_max": asym,
    }


def eval_sn_chol(
    data: dict[str, Any],
    dm: np.ndarray,
    *,
    use_zhel: bool = True,
) -> tuple[float, float]:
    z_fac = data["z_hel"] if use_zhel else data["z_hd"]
    arg = (1.0 + z_fac) * dm
    if not np.all(np.isfinite(arg)) or np.any(arg <= 0.0):
        return float("inf"), float("nan")
    pred = 5.0 * np.log10(arg)
    w_pred = solve_triangular(data["chol"], pred, lower=True, check_finite=True)
    w_res = data["w_obs"] - w_pred
    offset = float((data["w_one"] @ w_res) / data["c_norm"])
    adj = w_res - offset * data["w_one"]
    return float(adj @ adj), offset


def load_des_dovekie(prereg: dict[str, Any]) -> dict[str, Any]:
    cfg = prereg["pinned_local_inputs"]["des_dovekie"]
    hd_path = ROOT / cfg["data_file"]["logical_path"]
    cov_path = ROOT / cfg["inv_cov_file"]["logical_path"]
    varnames: list[str] = []
    z_hd_l, z_hel_l, mu_l = [], [], []
    for raw_line in hd_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("VARNAMES:"):
            varnames = line.split()[1:]
            continue
        if line.startswith("SN:"):
            row = dict(zip(varnames, line.split()[1:], strict=False))
            z_hd = float(row["zHD"])
            if z_hd > 0.0:
                z_hd_l.append(z_hd)
                z_hel_l.append(float(row["zHEL"]))
                mu_l.append(float(row["MU"]))
    z_hd_arr = np.asarray(z_hd_l, dtype=np.float64)
    z_hel_arr = np.asarray(z_hel_l, dtype=np.float64)
    mu_obs = np.asarray(mu_l, dtype=np.float64)
    n = len(z_hd_arr)
    npz = np.load(cov_path)
    nsn = int(np.asarray(npz["nsn"]).ravel()[0])
    if nsn != n:
        raise ValueError(f"DES-Dovekie HD ({n}) and STAT+SYS ({nsn}) mismatch")
    inv_cov = np.zeros((n, n), dtype=np.float64)
    inv_cov[np.triu_indices(n)] = np.asarray(npz["cov"], dtype=np.float64)
    i_lo = np.tril_indices(n, -1)
    inv_cov[i_lo] = inv_cov.T[i_lo]
    ic_ones = inv_cov @ np.ones(n, dtype=np.float64)
    return {
        "name": "des_dovekie",
        "n": n,
        "z_hd": z_hd_arr,
        "z_hel": z_hel_arr,
        "obs": mu_obs,
        "inv_cov": inv_cov,
        "ic_ones": ic_ones,
        "c_norm": float(np.sum(ic_ones)),
    }


def _read_simple_fits_2d_float64(path: Path) -> np.ndarray:
    raw = path.read_bytes()
    pos = 0
    hdr: dict[str, str] = {}
    while pos < len(raw):
        block = raw[pos : pos + 2880]
        pos += 2880
        ended = False
        for i in range(0, 2880, 80):
            card = block[i : i + 80].decode("ascii", errors="ignore")
            if card.startswith("END"):
                ended = True
                break
            if "=" in card[:10]:
                k, rest = card.split("=", 1)
                hdr[k.strip()] = rest.split("/", 1)[0].strip()
        if ended:
            break
    bitpix = int(hdr["BITPIX"])
    n1, n2 = int(hdr["NAXIS1"]), int(hdr["NAXIS2"])
    dtype_map = {-64: ">f8", -32: ">f4"}
    n_bytes = n1 * n2 * (abs(bitpix) // 8)
    return np.frombuffer(raw[pos : pos + n_bytes], dtype=dtype_map[bitpix]).astype(np.float64).reshape((n2, n1))


def load_union3(prereg: dict[str, Any]) -> dict[str, Any]:
    cfg = prereg["pinned_local_inputs"]["union3_unity"]
    fits_path = ROOT / cfg["fits_file"]["logical_path"]
    mat = _read_simple_fits_2d_float64(fits_path)
    z = mat[0, 1:].astype(np.float64)
    mu = mat[1:, 0].astype(np.float64)
    inv_cov = mat[1:, 1:].astype(np.float64)
    if not np.allclose(inv_cov, inv_cov.T, rtol=1e-6, atol=1e-6):
        raise ValueError("Union3 inverse covariance matrix is not symmetric")
    ic_ones = inv_cov @ np.ones(len(z), dtype=np.float64)
    return {
        "name": "union3_unity",
        "n": len(z),
        "z_hd": z,
        "z_hel": z,
        "obs": mu,
        "inv_cov": inv_cov,
        "ic_ones": ic_ones,
        "c_norm": float(np.sum(ic_ones)),
    }


def eval_sn_invcov(
    data: dict[str, Any],
    dm: np.ndarray,
    *,
    use_zhel: bool = True,
) -> tuple[float, float]:
    z_fac = data["z_hel"] if use_zhel else data["z_hd"]
    arg = (1.0 + z_fac) * dm
    if not np.all(np.isfinite(arg)) or np.any(arg <= 0.0):
        return float("inf"), float("nan")
    delta = 5.0 * np.log10(arg) - data["obs"]
    ic_d = data["inv_cov"] @ delta
    a = float(delta @ ic_d)
    b = float(data["ic_ones"] @ delta)
    c = data["c_norm"]
    chi2 = a - (b * b) / c
    offset = -b / c
    return float(chi2), float(offset)


# ---------------------------------------------------------------------------
# Optimization & decision logic
# ---------------------------------------------------------------------------


def _eval_model_on_bundle(
    model_id: str,
    params: tuple[float, ...],
    bao: dict[str, Any] | None,
    sn_chol: dict[str, Any] | None,
    sn_inv: dict[str, Any] | None,
    *,
    exact_ts: bool = False,
) -> tuple[float, dict[str, Any]]:
    chi2_total = 0.0
    details: dict[str, Any] = {}
    if bao is not None:
        dist_b = _dispatch_distances(model_id, params, bao["z"], exact_ts=exact_ts)
        if dist_b is None:
            return float("inf"), {}
        c_bao, s_bao, pred_bao = eval_desi_dr2(bao, dist_b[0], dist_b[1])
        if not math.isfinite(c_bao):
            return float("inf"), {}
        chi2_total += c_bao
        details["chi2_bao"] = c_bao
        details["c_over_H0_rd"] = s_bao
        details["pred_bao"] = pred_bao
    if sn_chol is not None:
        dist_p = _dispatch_distances(model_id, params, sn_chol["z_hd"], exact_ts=exact_ts)
        if dist_p is None:
            return float("inf"), {}
        c_sn, off_sn = eval_sn_chol(sn_chol, dist_p[0], use_zhel=True)
        if not math.isfinite(c_sn):
            return float("inf"), {}
        chi2_total += c_sn
        details["chi2_sn"] = c_sn
        details["offset_sn"] = off_sn
    if sn_inv is not None:
        dist_i = _dispatch_distances(model_id, params, sn_inv["z_hd"], exact_ts=exact_ts)
        if dist_i is None:
            return float("inf"), {}
        c_sn, off_sn = eval_sn_invcov(sn_inv, dist_i[0], use_zhel=True)
        if not math.isfinite(c_sn):
            return float("inf"), {}
        chi2_total += c_sn
        details["chi2_sn"] = c_sn
        details["offset_sn"] = off_sn
    return chi2_total, details


def fit_model(
    model_id: str,
    *,
    bao: dict[str, Any] | None = None,
    sn_chol: dict[str, Any] | None = None,
    sn_inv: dict[str, Any] | None = None,
) -> dict[str, Any]:
    def obj(x: tuple[float, ...]) -> float:
        val, _ = _eval_model_on_bundle(model_id, x, bao, sn_chol, sn_inv, exact_ts=False)
        return val

    if model_id in ("M0_flat_lcdm", "M2_timescape_tracker", "M3A_zero_const_diagnostic", "M3B_sfrd_matter_conversion"):
        bounds = {
            "M0_flat_lcdm": (0.05, 0.70),
            "M2_timescape_tracker": (0.01, 0.98),
            "M3A_zero_const_diagnostic": (0.05, 1.80),
            "M3B_sfrd_matter_conversion": (0.05, 0.70),
        }[model_id]
        param_name = {
            "M0_flat_lcdm": "omega_m",
            "M2_timescape_tracker": "fv0",
            "M3A_zero_const_diagnostic": "delta",
            "M3B_sfrd_matter_conversion": "omega_m0",
        }[model_id]
        grid = np.linspace(bounds[0], bounds[1], 25 if model_id != "M3B_sfrd_matter_conversion" else 17)
        vals = [obj((float(g),)) for g in grid]
        best_idx = int(np.argmin(vals))
        lo = float(grid[max(0, best_idx - 2)])
        hi = float(grid[min(len(grid) - 1, best_idx + 2)])
        opt = minimize_scalar(
            lambda t: obj((float(t),)),
            bounds=(lo, hi),
            method="bounded",
            options={"xatol": 1e-7 if model_id != "M3B_sfrd_matter_conversion" else 1e-5},
        )
        best_params = (float(opt.x),)
        param_dict = {param_name: best_params[0]}
    elif model_id == "M3A_horizon_entropy_equipartition":
        bnds = [(0.05, 0.70), (0.30, 1.80)]
        om_grid = np.linspace(0.10, 0.55, 6)
        dl_grid = np.linspace(0.55, 1.45, 7)
        starts = []
        for om in om_grid:
            for dl in dl_grid:
                starts.append((obj((float(om), float(dl))), (float(om), float(dl))))
        starts.sort(key=lambda t: t[0])
        best_val, best_x = float("inf"), starts[0][1]
        for _, x0 in starts[:3]:
            res1 = minimize(
                lambda x: obj((float(x[0]), float(x[1])))
                if bnds[0][0] <= x[0] <= bnds[0][1] and bnds[1][0] <= x[1] <= bnds[1][1]
                else 1e18,
                x0=np.array(x0),
                method="Nelder-Mead",
                options={"xatol": 1e-6, "fatol": 1e-9, "maxiter": 600},
            )
            res2 = minimize(
                lambda x: obj((float(x[0]), float(x[1]))),
                x0=np.clip(res1.x, [b[0] for b in bnds], [b[1] for b in bnds]),
                method="L-BFGS-B",
                bounds=bnds,
                options={"ftol": 1e-12},
            )
            if float(res2.fun) < best_val:
                best_val = float(res2.fun)
                best_x = (float(res2.x[0]), float(res2.x[1]))
        best_params = best_x
        param_dict = {"omega_m": best_x[0], "delta": best_x[1]}
    elif model_id == "M1_cpl_reference":
        bnds = [(0.05, 0.70), (-2.0, 0.0), (-3.0, 2.0)]
        om_grid = [0.26, 0.30, 0.34, 0.38]
        w0_grid = [-1.2, -0.95, -0.7, -0.45]
        wa_grid = [-1.8, -0.8, 0.0, 0.6]
        starts = []
        for om in om_grid:
            for w0 in w0_grid:
                for wa in wa_grid:
                    v = obj((om, w0, wa))
                    if math.isfinite(v):
                        starts.append((v, (om, w0, wa)))
        starts.sort(key=lambda t: t[0])
        best_val, best_x = float("inf"), starts[0][1]
        for _, x0 in starts[:5]:
            res1 = minimize(
                lambda x: obj((float(x[0]), float(x[1]), float(x[2])))
                if all(bnds[i][0] <= x[i] <= bnds[i][1] for i in range(3))
                else 1e18,
                x0=np.array(x0),
                method="Nelder-Mead",
                options={"xatol": 1e-5, "fatol": 1e-8, "maxiter": 900},
            )
            if float(res1.fun) < best_val:
                best_val = float(res1.fun)
                best_x = tuple(float(v) for v in res1.x)
            res2 = minimize(
                lambda x: obj((float(x[0]), float(x[1]), float(x[2]))),
                x0=np.clip(res1.x, [b[0] for b in bnds], [b[1] for b in bnds]),
                method="L-BFGS-B",
                bounds=bnds,
                options={"ftol": 1e-12},
            )
            if math.isfinite(res2.fun) and float(res2.fun) < best_val:
                best_val = float(res2.fun)
                best_x = tuple(float(v) for v in res2.x)
        best_params = best_x
        param_dict = {"omega_m": best_x[0], "w0": best_x[1], "wa": best_x[2]}
    else:
        raise ValueError(f"Unsupported model_id: {model_id}")

    # Re-evaluate at optimum with exact Timescape root-finding
    chi2_exact, details = _eval_model_on_bundle(model_id, best_params, bao, sn_chol, sn_inv, exact_ts=True)
    out: dict[str, Any] = {
        "model_id": model_id,
        "params": param_dict,
        "chi2_total": float(chi2_exact),
    }
    if "chi2_bao" in details:
        out["chi2_bao"] = float(details["chi2_bao"])
        out["c_over_H0_rd"] = float(details["c_over_H0_rd"])
    if "chi2_sn" in details:
        out["chi2_sn"] = float(details["chi2_sn"])
        out["offset_sn"] = float(details["offset_sn"])
    if model_id == "M3B_sfrd_matter_conversion":
        _, _, xi_star, bc_resid = sfrd_conversion_distances(np.array([0.5]), best_params[0])
        out["derived_xi_tilde"] = float(xi_star)
        out["ode_bc_yde_z20"] = float(bc_resid)
    if model_id == "M2_timescape_tracker":
        fv0 = best_params[0]
        out["derived_gamma_bar_0"] = float(1.0 + 0.5 * fv0)
        out["derived_Omega_M_dressed_0"] = float(0.5 * (1.0 - fv0) * (2.0 + fv0))
        out["derived_H0_t0"] = float((4.0 + fv0 + 4.0 * fv0 * fv0) / 6.0)
    if model_id == "M1_cpl_reference":
        w0, wa = best_params[1], best_params[2]
        if wa != 0.0:
            frac = (-1.0 - w0) / wa
            out["phantom_crossing_z"] = float(frac / (1.0 - frac)) if 0.0 < frac < 1.0 else None
        else:
            out["phantom_crossing_z"] = None
    if bao is not None and "pred_bao" in details:
        out["pred_bao_vector"] = [float(v) for v in details["pred_bao"]]
    return out


def classify_verdict(
    delta_bic_vs_m0: float,
    delta_bic_vs_m1: float,
    dovekie_dchi2: float,
    union3_dchi2: float,
) -> str:
    if delta_bic_vs_m0 > 10.0 or (dovekie_dchi2 > 9.0 and union3_dchi2 > 9.0):
        return "falsified_primary"
    if (
        delta_bic_vs_m0 < -10.0
        and delta_bic_vs_m1 <= 0.0
        and dovekie_dchi2 <= 4.0
        and union3_dchi2 <= 4.0
    ):
        return "strong_escalation_to_stage2"
    if delta_bic_vs_m0 > 6.0 or dovekie_dchi2 > 9.0 or union3_dchi2 > 9.0:
        return "moderate_disfavor"
    return "competitive_parity"


# ---------------------------------------------------------------------------
# Synthetic verification gate (zero real data touched)
# ---------------------------------------------------------------------------


def verify_synthetic_models() -> dict[str, Any]:
    checks: dict[str, Any] = {}

    # 1. M2 Timescape: quadrature vs closed-form F(y)
    max_ts_err = 0.0
    for fv0 in (0.1, 0.5, 0.76, 0.9):
        u_test = np.array([0.05, 0.25, 0.6, 0.95])
        q_vals = timescape_F_diff_integral(u_test, fv0)
        a_vals = np.array(
            [timescape_F_analytic(1.0, fv0) - timescape_F_analytic(float(u) ** (1.0 / 3.0), fv0) for u in u_test]
        )
        max_ts_err = max(max_ts_err, float(np.max(np.abs(q_vals - a_vals))))
    # EdS limit as fv0 -> 0
    z_eds = np.array([0.2, 0.8, 1.5, 2.3])
    dm_ts_eds, dh_ts_eds = timescape_distances(z_eds, 1e-6, exact_root=True)
    dm_eds = 2.0 * (1.0 - (1.0 + z_eds) ** (-0.5))
    dh_eds = (1.0 + z_eds) ** (-1.5)
    eds_err = float(max(np.max(np.abs(dm_ts_eds - dm_eds)), np.max(np.abs(dh_ts_eds - dh_eds))))
    # Low-z Hubble slope
    dm_low, _ = timescape_distances(np.array([1e-5]), 0.76, exact_root=True)
    slope_err = abs(float((1.0 + 1e-5) * dm_low[0] / 1e-5) - 1.0)
    checks["M2_timescape_analytic_vs_quad_max_err"] = max_ts_err
    checks["M2_timescape_eds_limit_max_err"] = eds_err
    checks["M2_timescape_lowz_slope_err"] = slope_err

    # 2. M3A delta=1 vs M0 exact parity
    dm0, dh0 = lcdm_distances(z_eds, 0.31)
    res_3a = horizon_entropy_distances(z_eds, 0.31, 1.0)
    assert res_3a is not None
    m3a_err = float(max(np.max(np.abs(res_3a[0] - dm0)), np.max(np.abs(res_3a[1] - dh0))))
    checks["M3A_delta1_vs_lcdm_max_err"] = m3a_err

    # 3. M3B ODE shooting BC & local conservation check
    xi, sol, bc_resid = solve_sfrd_conversion_ode(0.30, z_max=20.0)
    z_chk = np.linspace(0.0, 10.0, 50)
    ym_c, yde = sol.sol(z_chk)
    cons_resid = 0.0
    for zi in (0.1, 0.5, 1.5, 3.0):
        ym_i, yde_i = sol.sol(zi)
        ez_i = math.sqrt(max(float(ym_i) * (1.0 + zi) ** 3 + float(yde_i), 1e-12))
        psi_i = float(madau_dickinson_psi(zi))
        dym = xi * psi_i / ((1.0 + zi) * ez_i)
        dyde = -xi * ((1.0 + zi) ** 2) * psi_i / ez_i
        # Exact covariant continuity: (1+z)^3 * d(ym_com)/dz + d(yde)/dz == 0
        cons_resid = max(cons_resid, abs((1.0 + zi) ** 3 * dym + dyde))
    checks["M3B_ode_xi_tilde_om030"] = xi
    checks["M3B_ode_bc_yde_z20"] = abs(bc_resid)
    checks["M3B_ode_positivity_ok"] = bool(np.all(ym_c > 0.0) and np.all(yde >= -1e-10))
    checks["M3B_ode_conservation_resid"] = cons_resid

    # 4. Noiseless synthetic parameter recovery
    z_syn = np.linspace(0.05, 2.2, 25)
    dm_syn_ts, _ = timescape_distances(z_syn, 0.72, exact_root=True)
    mu_syn_ts = 5.0 * np.log10((1.0 + z_syn) * dm_syn_ts) + 23.5
    syn_data = {
        "n": len(z_syn),
        "z_hd": z_syn,
        "z_hel": z_syn,
        "obs": mu_syn_ts,
        "inv_cov": np.eye(len(z_syn)) * 10000.0,
        "ic_ones": np.ones(len(z_syn)) * 10000.0,
        "c_norm": float(len(z_syn) * 10000.0),
    }
    rec_ts = fit_model("M2_timescape_tracker", sn_inv=syn_data)
    ts_rec_err = abs(rec_ts["params"]["fv0"] - 0.72)
    checks["M2_synthetic_recovery_err"] = ts_rec_err

    all_passed = bool(
        max_ts_err < 1e-12
        and eds_err < 1e-5
        and slope_err < 1e-4
        and m3a_err < 1e-13
        and abs(bc_resid) < 1e-10
        and checks["M3B_ode_positivity_ok"]
        and cons_resid < 1e-12
        and ts_rec_err < 1e-4
    )
    return {
        "all_passed": all_passed,
        "checks": checks,
        "candidate_a_b_agnostic": True,
        "candidate_confirmed": False,
    }


def _baseline_parity_checks(
    bao: dict[str, Any],
    pantheon: dict[str, Any],
    dovekie: dict[str, Any],
    union3: dict[str, Any],
) -> dict[str, Any]:
    out: dict[str, Any] = {}
    pinned_up = json.loads(DEFAULT_BASELINES_PATH.read_text(encoding="utf-8"))
    pinned_p = json.loads(DEFAULT_PANTHEON_BASELINE_PATH.read_text(encoding="utf-8"))

    # DESI DR2
    f_bao = fit_model("M0_flat_lcdm", bao=bao)
    ref_b = pinned_up["desi_dr2_bao"]
    out["desi_dr2_bao"] = {
        "omega_m": f_bao["params"]["omega_m"],
        "ref_omega_m": ref_b["omega_m"],
        "chi2": f_bao["chi2_total"],
        "ref_chi2": ref_b["chi2"],
        "delta_omega_m": abs(f_bao["params"]["omega_m"] - ref_b["omega_m"]),
        "delta_chi2": abs(f_bao["chi2_total"] - ref_b["chi2"]),
        "passed": abs(f_bao["params"]["omega_m"] - ref_b["omega_m"]) < 1e-4
        and abs(f_bao["chi2_total"] - ref_b["chi2"]) < 1e-4,
    }

    # Pantheon+
    f_pan = fit_model("M0_flat_lcdm", sn_chol=pantheon)
    out["pantheon_plus"] = {
        "omega_m": f_pan["params"]["omega_m"],
        "ref_omega_m": pinned_p["omega_m"],
        "chi2": f_pan["chi2_total"],
        "ref_chi2": pinned_p["chi2"],
        "delta_omega_m": abs(f_pan["params"]["omega_m"] - pinned_p["omega_m"]),
        "delta_chi2": abs(f_pan["chi2_total"] - pinned_p["chi2"]),
        "passed": abs(f_pan["params"]["omega_m"] - pinned_p["omega_m"]) < 1e-4
        and abs(f_pan["chi2_total"] - pinned_p["chi2"]) < 1e-3,
    }

    # DES-Dovekie (exact zHD-only parity check against regime_baseline_upgrades_2026-12-25.json)
    opt_dov_zhd = minimize_scalar(
        lambda om: eval_sn_invcov(dovekie, lcdm_distances(dovekie["z_hd"], float(om))[0], use_zhel=False)[0],
        bounds=(0.05, 0.70),
        method="bounded",
        options={"xatol": 1e-7},
    )
    ref_d = pinned_up["des_dovekie_sn5yr"]
    out["des_dovekie_zhd_parity"] = {
        "omega_m": float(opt_dov_zhd.x),
        "ref_omega_m": ref_d["omega_m"],
        "chi2": float(opt_dov_zhd.fun),
        "ref_chi2": ref_d["chi2"],
        "delta_omega_m": abs(float(opt_dov_zhd.x) - ref_d["omega_m"]),
        "delta_chi2": abs(float(opt_dov_zhd.fun) - ref_d["chi2"]),
        "passed": abs(float(opt_dov_zhd.x) - ref_d["omega_m"]) < 1e-4
        and abs(float(opt_dov_zhd.fun) - ref_d["chi2"]) < 1e-3,
    }

    # Union3
    f_u3 = fit_model("M0_flat_lcdm", sn_inv=union3)
    ref_u = pinned_up["union3_unity"]
    out["union3_unity"] = {
        "omega_m": f_u3["params"]["omega_m"],
        "ref_omega_m": ref_u["omega_m"],
        "chi2": f_u3["chi2_total"],
        "ref_chi2": ref_u["chi2"],
        "delta_omega_m": abs(f_u3["params"]["omega_m"] - ref_u["omega_m"]),
        "delta_chi2": abs(f_u3["chi2_total"] - ref_u["chi2"]),
        "passed": abs(f_u3["params"]["omega_m"] - ref_u["omega_m"]) < 1e-4
        and abs(f_u3["chi2_total"] - ref_u["chi2"]) < 1e-3,
    }

    out["all_passed"] = all(out[k]["passed"] for k in ("desi_dr2_bao", "pantheon_plus", "des_dovekie_zhd_parity", "union3_unity"))
    return out


def run_evaluation(prereg_path: Path, output_path: Path) -> dict[str, Any]:
    t0 = time.perf_counter()
    prereg = json.loads(prereg_path.read_text(encoding="utf-8"))
    prereg_sha = sha256_file(prereg_path)
    input_checks = verify_pinned_inputs(prereg)
    syn = verify_synthetic_models()
    if not syn["all_passed"]:
        raise RuntimeError(f"Synthetic verification gate failed: {syn}")

    bao = load_desi_dr2_bao(prereg)
    pantheon = load_pantheon_plus(prereg)
    dovekie = load_des_dovekie(prereg)
    union3 = load_union3(prereg)

    parity = _baseline_parity_checks(bao, pantheon, dovekie, union3)
    if not parity["all_passed"]:
        raise RuntimeError(f"Baseline parity check failed: {parity}")

    n_joint = bao["n"] + pantheon["n"]
    ln_n = math.log(n_joint)

    # Primary joint fit: DESI DR2 + Pantheon+
    primary: dict[str, Any] = {}
    desi_bin_residuals: dict[str, list[dict[str, Any]]] = {}
    for mid in MODEL_ORDER:
        print(f"[Primary] Fitting {mid} on DESI DR2 (13) + Pantheon+ (1590)...", flush=True)
        res = fit_model(mid, bao=bao, sn_chol=pantheon)
        k_shape = int(prereg["models"][mid]["k_shape"])
        k_joint = k_shape + 2
        res["k_shape"] = k_shape
        res["k_joint"] = k_joint
        res["n_total"] = n_joint
        res["degrees_of_freedom"] = n_joint - k_joint
        res["aic"] = res["chi2_total"] + 2.0 * k_joint
        res["bic"] = res["chi2_total"] + k_joint * ln_n
        res["zero_lambda"] = bool(prereg["models"][mid]["zero_lambda"])
        res["phenomenological_reference_only"] = bool(
            prereg["models"][mid]["phenomenological_reference_only"]
        )

        # Per-bin DESI DR2 residual table
        pred_vec = np.asarray(res.pop("pred_bao_vector"), dtype=np.float64)
        resid_raw = bao["obs_val"] - pred_vec
        resid_w = solve_triangular(bao["chol"], resid_raw, lower=True, check_finite=True)
        desi_bin_residuals[mid] = [
            {
                "z": float(bao["z"][i]),
                "observable": bao["obs_kind"][i],
                "observed": float(bao["obs_val"][i]),
                "predicted": float(pred_vec[i]),
                "raw_residual": float(resid_raw[i]),
                "diag_sigma": float(bao["diag_sigma"][i]),
                "diag_pull_sigma": float(resid_raw[i] / bao["diag_sigma"][i]),
                "whitened_residual": float(resid_w[i]),
            }
            for i in range(bao["n"])
        ]

        # Zero-shot out-of-sample cross-validation on DES-Dovekie and Union3
        p_tuple = tuple(
            res["params"][k]
            for k in (
                ("omega_m",)
                if mid == "M0_flat_lcdm"
                else ("omega_m", "w0", "wa")
                if mid == "M1_cpl_reference"
                else ("fv0",)
                if mid == "M2_timescape_tracker"
                else ("omega_m", "delta")
                if mid == "M3A_horizon_entropy_equipartition"
                else ("delta",)
                if mid == "M3A_zero_const_diagnostic"
                else ("omega_m0",)
            )
        )
        dov_c2, dov_off = eval_sn_invcov(
            dovekie, _dispatch_distances(mid, p_tuple, dovekie["z_hd"], exact_ts=True)[0], use_zhel=True
        )
        u3_c2, u3_off = eval_sn_invcov(
            union3, _dispatch_distances(mid, p_tuple, union3["z_hd"], exact_ts=True)[0], use_zhel=True
        )
        res["zero_shot_holdouts"] = {
            "des_dovekie": {"n": dovekie["n"], "chi2": float(dov_c2), "offset_sn": float(dov_off)},
            "union3_unity": {"n": union3["n"], "chi2": float(u3_c2), "offset_sn": float(u3_off)},
        }
        primary[mid] = res

    # Relative stats & pre-committed decision verdicts
    m0 = primary["M0_flat_lcdm"]
    m1 = primary["M1_cpl_reference"]
    for mid in MODEL_ORDER:
        r = primary[mid]
        r["delta_chi2_vs_m0"] = float(r["chi2_total"] - m0["chi2_total"])
        r["delta_aic_vs_m0"] = float(r["aic"] - m0["aic"])
        r["delta_bic_vs_m0"] = float(r["bic"] - m0["bic"])
        r["delta_bic_vs_m1"] = float(r["bic"] - m1["bic"])
        d_dchi2 = float(r["zero_shot_holdouts"]["des_dovekie"]["chi2"] - m0["zero_shot_holdouts"]["des_dovekie"]["chi2"])
        u_dchi2 = float(r["zero_shot_holdouts"]["union3_unity"]["chi2"] - m0["zero_shot_holdouts"]["union3_unity"]["chi2"])
        r["zero_shot_holdouts"]["des_dovekie"]["delta_chi2_vs_m0"] = d_dchi2
        r["zero_shot_holdouts"]["union3_unity"]["delta_chi2_vs_m0"] = u_dchi2
        r["verdict"] = (
            "null_baseline"
            if mid == "M0_flat_lcdm"
            else classify_verdict(r["delta_bic_vs_m0"], r["delta_bic_vs_m1"], d_dchi2, u_dchi2)
        )

    # Secondary diagnostic fits: individual datasets + alternative joints
    secondary: dict[str, dict[str, Any]] = {
        "desi_dr2_only": {},
        "pantheon_plus_only": {},
        "des_dovekie_only": {},
        "union3_only": {},
        "desi_plus_dovekie": {},
        "desi_plus_union3": {},
    }
    for mid in MODEL_ORDER:
        print(f"[Secondary] Fitting {mid} on individual & alternative joint sets...", flush=True)
        for label, kw in (
            ("desi_dr2_only", {"bao": bao}),
            ("pantheon_plus_only", {"sn_chol": pantheon}),
            ("des_dovekie_only", {"sn_inv": dovekie}),
            ("union3_only", {"sn_inv": union3}),
            ("desi_plus_dovekie", {"bao": bao, "sn_inv": dovekie}),
            ("desi_plus_union3", {"bao": bao, "sn_inv": union3}),
        ):
            r = fit_model(mid, **kw)
            r.pop("pred_bao_vector", None)
            secondary[label][mid] = r

    for label, n_ds, k_nuis in (
        ("desi_dr2_only", bao["n"], 1),
        ("pantheon_plus_only", pantheon["n"], 1),
        ("des_dovekie_only", dovekie["n"], 1),
        ("union3_only", union3["n"], 1),
        ("desi_plus_dovekie", bao["n"] + dovekie["n"], 2),
        ("desi_plus_union3", bao["n"] + union3["n"], 2),
    ):
        c0 = secondary[label]["M0_flat_lcdm"]["chi2_total"]
        k0 = int(prereg["models"]["M0_flat_lcdm"]["k_shape"]) + k_nuis
        bic0 = c0 + k0 * math.log(n_ds)
        for mid in MODEL_ORDER:
            km = int(prereg["models"][mid]["k_shape"]) + k_nuis
            cm = secondary[label][mid]["chi2_total"]
            bicm = cm + km * math.log(n_ds)
            secondary[label][mid]["n_total"] = n_ds
            secondary[label][mid]["delta_chi2_vs_m0"] = float(cm - c0)
            secondary[label][mid]["delta_bic_vs_m0"] = float(bicm - bic0)

    elapsed = time.perf_counter() - t0
    result = {
        "schema_version": "1.0.0",
        "preregistration_id": prereg["preregistration_id"],
        "evidence_class": prereg["evidence_class"],
        "candidate_a_b_agnostic": True,
        "candidate_confirmed": False,
        "blinded_at_freeze": bool(prereg["blinded_at_freeze"]),
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": round(elapsed, 2),
        "runtime": {"python": platform.python_version(), "numpy": np.__version__},
        "provenance": {
            "preregistration_path": str(prereg_path.relative_to(ROOT)).replace("\\", "/"),
            "preregistration_sha256": prereg_sha,
            "evaluator_path": str(Path(__file__).resolve().relative_to(ROOT)).replace("\\", "/"),
            "evaluator_sha256": sha256_file(Path(__file__).resolve()),
            "pinned_input_checks": input_checks,
        },
        "synthetic_verification": syn,
        "baseline_parity_checks": parity,
        "primary_joint_fit_desi_dr2_plus_pantheon": {
            "datasets": ["desi_dr2_bao", "pantheon_plus"],
            "n_total": n_joint,
            "models": primary,
        },
        "desi_dr2_bin_residuals": desi_bin_residuals,
        "secondary_sensitivity_diagnostics": secondary,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return result


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Candidate-A/B-agnostic EMRF Frontier 1 v1 full-covariance cosmology comparison."
    )
    p.add_argument("--preregistration", type=Path, default=DEFAULT_PREREG)
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    p.add_argument("--verify-synthetic", action="store_true", help="Run noiseless synthetic gate only.")
    p.add_argument("--dry-run", action="store_true", help="Verify preregistration and input hashes only.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.verify_synthetic:
        syn = verify_synthetic_models()
        print(json.dumps(syn, indent=2))
        return 0 if syn["all_passed"] else 1
    if args.dry_run:
        prereg = json.loads(args.preregistration.read_text(encoding="utf-8"))
        checks = verify_pinned_inputs(prereg)
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "preregistration_sha256": sha256_file(args.preregistration),
                    "verified_files": len(checks),
                    "candidate_a_b_agnostic": True,
                    "candidate_confirmed": False,
                },
                indent=2,
            )
        )
        return 0
    res = run_evaluation(args.preregistration, args.output)
    summary = {
        mid: {
            "params": r["params"],
            "chi2_bao": round(r["chi2_bao"], 3),
            "chi2_sn": round(r["chi2_sn"], 3),
            "chi2_total": round(r["chi2_total"], 3),
            "delta_bic_vs_m0": round(r["delta_bic_vs_m0"], 3),
            "dovekie_dchi2": round(r["zero_shot_holdouts"]["des_dovekie"]["delta_chi2_vs_m0"], 3),
            "union3_dchi2": round(r["zero_shot_holdouts"]["union3_unity"]["delta_chi2_vs_m0"], 3),
            "verdict": r["verdict"],
        }
        for mid, r in res["primary_joint_fit_desi_dr2_plus_pantheon"]["models"].items()
    }
    print(json.dumps({"saved": str(args.output), "elapsed_seconds": res["elapsed_seconds"], "summary": summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
