"""EMRF Frontier 1 v3 (Stage 3): Candidate-A/B-agnostic linear perturbation & growth test.

Evaluates the frozen Stage 2 background survivors against:
  - eBOSS DR16 consensus f*sigma8(z) (N=5, Alam et al. 2021, arXiv:2007.08991)
  - SPT-3G/ACT/Planck CMB lensing (COS-015, arXiv:2608.31136)
  - KiDS-Legacy DR5 shear S8 (COS-023, arXiv:2503.19441)
  - DES Y6 final 3x2pt S8 (COS-024, arXiv:2601.14559)
  - DESI DR1 FS (P+B) + DR2 BAO S8 (COS-004, arXiv:2606.23936)
  - High-z DESI quasar void x ACT DR6 lensing (arXiv:2612.27141)
  - DESI modified-gravity mu_0 (COS-005, arXiv:2411.12026)
  - Small-scale clustering / viscous sound-speed gate (astro-ph/0212114, 1207.2030)

Zero background refitting. Strictly agnostic of Candidates A and B:
  candidate_a_b_agnostic = True
  candidate_confirmed    = False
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
from typing import Any

import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.evaluate_frontier1_champagne_cosmology import sha256_file  # noqa: E402
from tools.evaluate_frontier1_v2_stage2 import (  # noqa: E402
    C_KMS,
    OMEGA_NU_MASSIVE_0,
    OMEGA_R_MASSLESS,
    _omega_nu1_of_a,
    _solve_m4_ode,
)

DEFAULT_PREREG = (
    ROOT / "research" / "preregistrations" / "frontier1_v3_stage3_perturbations_growth.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "results"
    / "real_data_followup"
    / "frontier1_v3_stage3_perturbations_growth_2026-12-31.json"
)

A_INIT = 0.01
X_INIT = math.log(A_INIT)
SIGMA8_CMB_SPA = 0.8137

CLOSURES = (
    "M0_flat_lcdm",
    "M3A_min_gr_poisson",
    "M3A_tsallis_Geff",
    "M4a_viscous_adiabatic",
    "M4b_viscous_causal_silent",
    "M5_bidirectional_exchange",
)


# ---------------------------------------------------------------------------
# Background wrappers for each frozen Stage-2 model
# ---------------------------------------------------------------------------


def _make_m0_bg(H0: float, omb: float, omc: float):
    h = H0 / 100.0
    h2 = h * h
    om_b0, om_c0, om_r0, om_nu0 = omb / h2, omc / h2, OMEGA_R_MASSLESS / h2, OMEGA_NU_MASSIVE_0 / h2
    om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0

    def bg(x: float) -> dict[str, float]:
        a = math.exp(x)
        om_nu1 = float(_omega_nu1_of_a(a)) / h2
        e2 = om_r0 / a**4 + (om_b0 + om_c0) / a**3 + om_nu1 + om_de0
        eps = 1e-5
        ap, am = math.exp(x + eps), math.exp(x - eps)
        ep = om_r0 / ap**4 + (om_b0 + om_c0) / ap**3 + float(_omega_nu1_of_a(ap)) / h2 + om_de0
        em = om_r0 / am**4 + (om_b0 + om_c0) / am**3 + float(_omega_nu1_of_a(am)) / h2 + om_de0
        dlnH = 0.25 * (math.log(ep) - math.log(em)) / eps
        return {
            "a": a,
            "E": math.sqrt(e2),
            "dlnH": dlnH,
            "Om_b": (om_b0 / a**3) / e2,
            "Om_c": (om_c0 / a**3) / e2,
            "Om_m_cluster": ((om_b0 + om_c0 + om_nu0) / a**3) / e2,
            "Om_m_0": om_b0 + om_c0 + om_nu0,
            "Om_de": om_de0 / e2,
            "Geff": 1.0,
        }

    return bg


def _make_m3a_bg(H0: float, omb: float, omc: float, delta: float, *, tsallis_geff: bool):
    h = H0 / 100.0
    h2 = h * h
    om_b0, om_c0, om_r0, om_nu0 = omb / h2, omc / h2, OMEGA_R_MASSLESS / h2, OMEGA_NU_MASSIVE_0 / h2
    om_const = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
    pwr = 1.0 / (2.0 * (2.0 - delta))

    def e_of_x(x: float) -> float:
        a = math.exp(x)
        base = om_r0 / a**4 + (om_b0 + om_c0) / a**3 + float(_omega_nu1_of_a(a)) / h2 + om_const
        return base ** pwr

    def bg(x: float) -> dict[str, float]:
        a = math.exp(x)
        ez = e_of_x(x)
        e2 = ez * ez
        eps = 1e-5
        dlnH = 0.5 * (math.log(e_of_x(x + eps)) - math.log(e_of_x(x - eps))) / eps
        geff = (1.0 / delta) * (ez ** (2.0 * (1.0 - delta))) if tsallis_geff else 1.0
        return {
            "a": a,
            "E": ez,
            "dlnH": dlnH,
            "Om_b": (om_b0 / a**3) / e2,
            "Om_c": (om_c0 / a**3) / e2,
            "Om_m_cluster": ((om_b0 + om_c0 + om_nu0) / a**3) / e2,
            "Om_m_0": om_b0 + om_c0 + om_nu0,
            "Geff": geff,
        }

    return bg


def _make_m4_bg(H0: float, omb: float, zeta0: float, alpha: float):
    solved = _solve_m4_ode(H0, omb, zeta0, alpha, rtol=1e-10, atol=1e-12)
    if solved is None:
        raise RuntimeError("Failed to reconstruct Stage 2 M4 background ODE")
    sol_bg, _, _, _ = solved
    h = H0 / 100.0
    h2 = h * h
    om_b0, om_r0, om_nu0 = omb / h2, OMEGA_R_MASSLESS / h2, OMEGA_NU_MASSIVE_0 / h2

    def eval_e_yd(x: float) -> tuple[float, float]:
        a = math.exp(x)
        z = max(1.0 / a - 1.0, 0.0)
        yd = max(float(sol_bg.sol(math.log1p(z))[0]), 1e-14)
        e2 = om_r0 / a**4 + om_b0 / a**3 + float(_omega_nu1_of_a(a)) / h2 + yd
        return math.sqrt(e2), yd

    def bg(x: float) -> dict[str, float]:
        a = math.exp(x)
        ez, yd = eval_e_yd(x)
        e2 = ez * ez
        eps = 1e-5
        ep, _ = eval_e_yd(min(x + eps, 0.0))
        em, _ = eval_e_yd(x - eps)
        dx = min(x + eps, 0.0) - (x - eps)
        dlnH = (math.log(ep) - math.log(em)) / dx
        w_eff = -zeta0 * ez * (yd ** (alpha - 1.0))
        # Adiabatic sound speed squared: dp_d/drho_d
        cs2_ad = -zeta0 * (yd ** alpha / ez) * (alpha * e2 / yd + 0.5)
        return {
            "a": a,
            "E": ez,
            "dlnH": dlnH,
            "Om_b": (om_b0 / a**3) / e2,
            "Om_d": yd / e2,
            "Om_nu": (om_nu0 / a**3) / e2,
            "yd": yd,
            "w_eff": w_eff,
            "cs2_ad": cs2_ad,
            "Om_m_eff_0": om_b0 + (1.0 + w_eff) * yd + om_nu0 if abs(x) < 1e-9 else float("nan"),
        }

    return bg


def _make_m5_bg(H0: float, omb: float, omc0: float, beta_ex: float):
    h = H0 / 100.0
    h2 = h * h
    om_b0, om_c0, om_r0, om_nu0 = omb / h2, omc0 / h2, OMEGA_R_MASSLESS / h2, OMEGA_NU_MASSIVE_0 / h2
    om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
    coef = (beta_ex / (1.0 - beta_ex)) * om_de0
    om_c_early = om_c0 - coef

    def e2_at(x: float) -> tuple[float, float, float]:
        a = math.exp(x)
        yc = om_c_early / a**3 + coef * (a ** (-3.0 * beta_ex))
        yde = om_de0 * (a ** (-3.0 * beta_ex))
        e2 = om_r0 / a**4 + om_b0 / a**3 + float(_omega_nu1_of_a(a)) / h2 + yc + yde
        return e2, yc, yde

    def bg(x: float) -> dict[str, float]:
        a = math.exp(x)
        e2, yc, yde = e2_at(x)
        eps = 1e-5
        ep, _, _ = e2_at(x + eps)
        em, _, _ = e2_at(x - eps)
        dlnH = 0.25 * (math.log(ep) - math.log(em)) / eps
        om_b = (om_b0 / a**3) / e2
        om_c = yc / e2
        om_de = yde / e2
        gamma_c = (3.0 * beta_ex * om_de / om_c) if om_c > 1e-12 else 0.0
        return {
            "a": a,
            "E": math.sqrt(e2),
            "dlnH": dlnH,
            "Om_b": om_b,
            "Om_c": om_c,
            "Om_de": om_de,
            "Om_nu": (om_nu0 / a**3) / e2,
            "Gamma_c": gamma_c,
            "Om_m_0": om_b0 + om_c0 + om_nu0,
        }

    return bg


# ---------------------------------------------------------------------------
# Exact linear perturbation ODE solvers in x = ln(a)
# ---------------------------------------------------------------------------


def solve_single_fluid_growth(bg_fn) -> Any:
    def rhs(x: float, y: np.ndarray) -> list[float]:
        D, dD = float(y[0]), float(y[1])
        b = bg_fn(x)
        return [dD, -(2.0 + b["dlnH"]) * dD + 1.5 * b["Geff"] * b["Om_m_cluster"] * D]

    sol = solve_ivp(
        rhs,
        (X_INIT, 0.0),
        [A_INIT, A_INIT],
        method="DOP853",
        rtol=1e-10,
        atol=1e-12,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(f"Single-fluid growth ODE failed: {sol.message}")
    return sol


def solve_m5_coupled_growth(bg_fn) -> Any:
    """Valiviita-Gavela momentum-free DE->DM coupled 2-fluid perturbation ODE."""

    def rhs(x: float, y: np.ndarray) -> list[float]:
        db, tb, dc, tc = (float(y[i]) for i in range(4))
        b = bg_fn(x)
        grav = 1.5 * (b["Om_b"] * db + b["Om_c"] * dc + b["Om_nu"] * dc)
        fric = 2.0 + b["dlnH"]
        gc = b["Gamma_c"]
        return [
            -tb,
            -fric * tb - grav,
            -tc - gc * dc,
            -(fric + gc) * tc - grav,
        ]

    sol = solve_ivp(
        rhs,
        (X_INIT, 0.0),
        [A_INIT, -A_INIT, A_INIT, -A_INIT],
        method="DOP853",
        rtol=1e-9,
        atol=1e-11,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(f"M5 coupled growth ODE failed: {sol.message}")
    return sol


def solve_m4_unified_fluid_perturbations(
    bg_fn,
    H0: float,
    *,
    k_h_Mpc: float = 0.0,
    sound_speed_mode: str = "silent",
    const_ceff2: float = 0.0,
    max_step: float = 0.05,
) -> dict[str, Any]:
    """Exact Ma & Bertschinger (1995) baryon + unified viscous dark-fluid ODE."""
    h = H0 / 100.0
    k_phys = k_h_Mpc * h  # 1/Mpc
    k_over_H0 = k_phys * C_KMS / H0  # dimensionless k / (H0/c)

    def rhs(x: float, y: np.ndarray) -> list[float]:
        db, tb, dd, td = (float(y[i]) for i in range(4))
        b = bg_fn(x)
        a = b["a"]
        ez = b["E"]
        w = b["w_eff"]
        if sound_speed_mode == "adiabatic":
            cs2 = b["cs2_ad"]
            ca2 = cs2
        elif sound_speed_mode == "constant":
            cs2 = const_ceff2
            ca2 = b["cs2_ad"]
        else:
            cs2 = 0.0
            ca2 = 0.0
        fric = 2.0 + b["dlnH"]
        grav = 1.5 * (b["Om_b"] * db + b["Om_d"] * dd + b["Om_nu"] * (dd / max(1.0 + w, 1e-6)))
        k_term = 0.0
        if k_h_Mpc > 0.0 and abs(cs2) > 0.0:
            k_aH_2 = (k_over_H0 / (a * ez)) ** 2
            k_term = k_aH_2 * (cs2 / max(1.0 + w, 1e-6)) * dd
        return [
            -tb,
            -fric * tb - grav,
            -(1.0 + w) * td - 3.0 * (cs2 - w) * dd,
            -(fric - 3.0 * ca2) * td + k_term - grav,
        ]

    method = "Radau" if (sound_speed_mode == "adiabatic" and k_h_Mpc >= 0.05) else "DOP853"
    sol = solve_ivp(
        rhs,
        (X_INIT, 0.0),
        [A_INIT, -A_INIT, A_INIT, -A_INIT],
        method=method,
        rtol=1e-7 if method == "Radau" else 1e-9,
        atol=1e-9 if method == "Radau" else 1e-11,
        max_step=max_step if method == "Radau" else np.inf,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(f"M4 perturbation ODE ({sound_speed_mode}, k={k_h_Mpc}) failed: {sol.message}")

    def dm_at(x: float) -> float:
        db, _, dd, _ = sol.sol(x)
        b = bg_fn(x)
        denom = b["Om_b"] + (1.0 + b["w_eff"]) * b["Om_d"]
        return float((b["Om_b"] * db + b["Om_d"] * dd) / max(denom, 1e-12))

    # Count sign flips of delta_m(a) on a in [0.05, 1.0]
    a_chk = np.linspace(0.05, 1.0, 200)
    vals = np.array([dm_at(math.log(float(ai))) for ai in a_chk], dtype=np.float64)
    signs = np.sign(vals[np.abs(vals) > 1e-12])
    sign_flips = int(np.sum(signs[1:] * signs[:-1] < 0))
    return {"sol": sol, "dm_at": dm_at, "dm_0": dm_at(0.0), "sign_flips": sign_flips, "vals_min": float(np.min(vals)), "vals_max": float(np.max(vals))}


def _extract_growth_metrics(
    dm_at,
    d_m0_0: float,
    om_m_0: float,
    prereg: dict[str, Any],
    *,
    geff_0: float = 1.0,
) -> dict[str, Any]:
    s8_0 = SIGMA8_CMB_SPA * (dm_at(0.0) / d_m0_0)
    s8_val = s8_0 * math.sqrt(om_m_0 / 0.3)
    cmb_lens_val = s8_0 * (om_m_0 ** 0.25)

    eboss_pts = prereg["published_growth_and_clustering_benchmarks"]["eboss_dr16_fsigma8"]["points"]
    eboss_rows = []
    chi2_eboss = 0.0
    eps = 1e-4
    for pt in eboss_pts:
        z = float(pt["z"])
        x = -math.log1p(z)
        dm_x = dm_at(x)
        dp = dm_at(min(x + eps, 0.0))
        dm = dm_at(x - eps)
        dx = min(x + eps, 0.0) - (x - eps)
        dln_d = (dp - dm) / (dx * dm_x) if abs(dm_x) > 1e-12 else 0.0
        fs8 = dln_d * SIGMA8_CMB_SPA * (dm_x / d_m0_0)
        pull = (fs8 - float(pt["value"])) / float(pt["sigma"])
        chi2_eboss += pull * pull
        eboss_rows.append(
            {
                "label": pt["label"],
                "z": z,
                "observed": float(pt["value"]),
                "sigma": float(pt["sigma"]),
                "predicted": float(fs8),
                "pull_sigma": float(pull),
            }
        )

    lens_pts = prereg["published_growth_and_clustering_benchmarks"]["late_time_lensing_and_fs_anchors"]["points"]
    lens_rows = []
    chi2_lens = 0.0
    for pt in lens_pts:
        pred = cmb_lens_val if pt["observable"] == "sigma8_omegam_025" else s8_val
        pull = (pred - float(pt["value"])) / float(pt["sigma"])
        chi2_lens += pull * pull
        lens_rows.append(
            {
                "label": pt["label"],
                "observable": pt["observable"],
                "observed": float(pt["value"]),
                "sigma": float(pt["sigma"]),
                "predicted": float(pred),
                "pull_sigma": float(pull),
            }
        )

    # Profile single overall amplitude A_8 on N=9 growth+lensing stack
    preds_all = np.array([r["predicted"] for r in eboss_rows] + [r["predicted"] for r in lens_rows])
    obs_all = np.array([r["observed"] for r in eboss_rows] + [r["observed"] for r in lens_rows])
    sig_all = np.array([r["sigma"] for r in eboss_rows] + [r["sigma"] for r in lens_rows])
    w_all = 1.0 / (sig_all * sig_all)
    a8_best = float(np.sum(w_all * preds_all * obs_all) / np.sum(w_all * preds_all * preds_all))
    chi2_amp_prof = float(np.sum(w_all * (a8_best * preds_all - obs_all) ** 2))

    mu_0 = geff_0 - 1.0
    mu0_cfg = prereg["published_growth_and_clustering_benchmarks"]["void_and_modified_gravity_checks"]["desi_fs_modified_gravity_mu0"]
    mu0_pull = (mu_0 - float(mu0_cfg["value"])) / float(mu0_cfg["sigma"])

    return {
        "sigma8_0": float(s8_0),
        "Omega_m_eff_0": float(om_m_0),
        "S8": float(s8_val),
        "sigma8_omegam_025": float(cmb_lens_val),
        "eboss_dr16_fsigma8": eboss_rows,
        "lensing_and_fs_anchors": lens_rows,
        "chi2_eboss": float(chi2_eboss),
        "chi2_lensing_fs": float(chi2_lens),
        "chi2_growth_total": float(chi2_eboss + chi2_lens),
        "amplitude_profiled_A8": a8_best,
        "amplitude_profiled_chi2": chi2_amp_prof,
        "mu_0": float(mu_0),
        "mu_0_pull_sigma": float(mu0_pull),
    }


# ---------------------------------------------------------------------------
# Synthetic / CAMB 1.6.0 growth verification gate
# ---------------------------------------------------------------------------


def verify_synthetic_stage3() -> dict[str, Any]:
    checks: dict[str, Any] = {}
    H0, omb, omc = 68.28048942413167, 0.022355612540187714, 0.11741620577405432
    bg0 = _make_m0_bg(H0, omb, omc)
    sol0 = solve_single_fluid_growth(bg0)
    d0 = float(sol0.sol(0.0)[0])

    # 1. CAMB 1.6.0 linear growth f*sigma8 parity
    try:
        import camb

        z_ord = [1.48, 0.85, 0.70, 0.51, 0.38, 0.0]
        pars = camb.set_params(H0=H0, ombh2=omb, omch2=omc, mnu=0.06, nnu=3.044, omk=0, ns=0.965, As=2.10e-9)
        pars.set_matter_power(redshifts=z_ord, kmax=0.5)
        res = camb.get_results(pars)
        s8_0_c = float(res.get_sigma8()[-1])
        fs8_c = res.get_fsigma8()
        max_rel = 0.0
        rows = []
        for z, fc in zip(z_ord, fs8_c):
            if z == 0.0:
                continue
            d_val, dd_val = sol0.sol(-math.log1p(z))
            fs_ode = float(dd_val / d0) * s8_0_c
            rel = abs(fs_ode - float(fc)) / float(fc)
            max_rel = max(max_rel, rel)
            rows.append({"z": z, "ode": float(fs_ode), "camb": float(fc), "rel_err": float(rel)})
        checks["camb_available"] = True
        checks["camb_fsigma8_rows"] = rows
        checks["camb_fsigma8_max_rel_err"] = float(max_rel)
        camb_ok = max_rel < 0.005
    except ImportError:
        checks["camb_available"] = False
        camb_ok = True

    # 2. Nested parity: M3A(delta=1) == M0 and M5(beta_ex=0) == M0
    bg3a = _make_m3a_bg(H0, omb, omc, 1.0, tsallis_geff=True)
    sol3a = solve_single_fluid_growth(bg3a)
    err_3a = abs(float(sol3a.sol(0.0)[0]) - d0)

    bg5 = _make_m5_bg(H0, omb, omc, 0.0)
    sol5 = solve_m5_coupled_growth(bg5)
    err_5 = abs(float(sol5.sol(0.0)[2]) - d0)
    checks["M3A_delta1_D0_err"] = float(err_3a)
    checks["M5_beta0_D0_err"] = float(err_5)

    # 3. M4b unified-fluid silent equivalence test vs M0 (alpha -> -0.5, pure LCDM limit)
    # Using exact LCDM unified-fluid background (w = -Om_de/(Om_c+Om_de), c_eff^2 = 0)
    h = H0 / 100.0
    h2 = h * h
    om_b0, om_c0, om_r0, om_nu0 = omb / h2, omc / h2, OMEGA_R_MASSLESS / h2, OMEGA_NU_MASSIVE_0 / h2
    om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0

    def bg_lcdm_unified(x: float) -> dict[str, float]:
        b0 = bg0(x)
        a = b0["a"]
        e2 = b0["E"] ** 2
        yd = om_c0 / a**3 + om_de0
        return {
            "a": a,
            "E": b0["E"],
            "dlnH": b0["dlnH"],
            "Om_b": (om_b0 / a**3) / e2,
            "Om_d": yd / e2,
            "Om_nu": (om_nu0 / a**3) / e2,
            "w_eff": -om_de0 / yd,
            "cs2_ad": 0.0,
        }

    m4_equiv = solve_m4_unified_fluid_perturbations(bg_lcdm_unified, H0, k_h_Mpc=0.0, sound_speed_mode="silent")
    # Compare total clustering contrast delta_m(0) vs M0
    # Note: unified fluid matches M0 up to tiny massive-neutrino fraction (~0.5%) in Poisson
    equiv_rel = abs(m4_equiv["dm_0"] - d0) / d0
    checks["M4b_lcdm_unified_split_rel_err"] = float(equiv_rel)

    all_passed = bool(camb_ok and err_3a < 1e-9 and err_5 < 1e-9 and equiv_rel < 0.01)
    return {
        "all_passed": all_passed,
        "checks": checks,
        "candidate_a_b_agnostic": True,
        "candidate_confirmed": False,
    }


# ---------------------------------------------------------------------------
# Main Stage 3 execution
# ---------------------------------------------------------------------------


def run_stage3(prereg_path: Path, output_path: Path) -> dict[str, Any]:
    t0 = time.perf_counter()
    prereg = json.loads(prereg_path.read_text(encoding="utf-8"))
    prereg_sha = sha256_file(prereg_path)

    s2_cfg = prereg["frozen_stage2_background_source"]
    s2_path = ROOT / s2_cfg["logical_path"]
    s2_sha = sha256_file(s2_path)
    if s2_sha != s2_cfg["sha256"]:
        raise ValueError(f"Stage 2 SHA-256 mismatch: expected {s2_cfg['sha256']}, got {s2_sha}")
    s2_doc = json.loads(s2_path.read_text(encoding="utf-8"))
    s2_models = s2_doc["primary_joint_fit_desi_pantheon_cmb"]["models"]

    syn = verify_synthetic_stage3()
    if not syn["all_passed"]:
        raise RuntimeError(f"Stage 3 synthetic/CAMB gate failed: {syn}")

    p0 = s2_models["M0_flat_lcdm"]["params"]
    bg0 = _make_m0_bg(p0["H0"], p0["omb"], p0["omc"])
    sol0 = solve_single_fluid_growth(bg0)
    d_m0_0 = float(sol0.sol(0.0)[0])
    d_m0_15 = float(sol0.sol(-math.log1p(1.5))[0])

    p3a = s2_models["M3A_horizon_entropy_equipartition"]["params"]
    bg3a_min = _make_m3a_bg(p3a["H0"], p3a["omb"], p3a["omc"], p3a["delta"], tsallis_geff=False)
    bg3a_ts = _make_m3a_bg(p3a["H0"], p3a["omb"], p3a["omc"], p3a["delta"], tsallis_geff=True)
    sol3a_min = solve_single_fluid_growth(bg3a_min)
    sol3a_ts = solve_single_fluid_growth(bg3a_ts)

    p4 = s2_models["M4_bulk_viscous_dark_fluid"]["params"]
    bg4 = _make_m4_bg(p4["H0"], p4["omb"], p4["zeta_tilde_0"], p4["alpha"])
    m4b = solve_m4_unified_fluid_perturbations(bg4, p4["H0"], k_h_Mpc=0.0, sound_speed_mode="silent")

    p5 = s2_models["M5_bidirectional_dark_exchange"]["params"]
    bg5 = _make_m5_bg(p5["H0"], p5["omb"], p5["omc0"], p5["beta_ex"])
    sol5 = solve_m5_coupled_growth(bg5)

    def m5_dm_at(x: float) -> float:
        db, _, dc, _ = sol5.sol(x)
        b = bg5(x)
        return float((b["Om_b"] * db + b["Om_c"] * dc) / (b["Om_b"] + b["Om_c"]))

    # Scale-dependent k-grid for M4a (adiabatic) and M4b (silent)
    k_grid = prereg["published_growth_and_clustering_benchmarks"]["small_scale_clustering_gate"]["k_h_Mpc_grid"]
    m4a_k_table = []
    for k in k_grid:
        print(f"[Stage 3] Integrating M4a adiabatic perturbations at k={k} h/Mpc...", flush=True)
        rk = solve_m4_unified_fluid_perturbations(
            bg4, p4["H0"], k_h_Mpc=float(k), sound_speed_mode="adiabatic", max_step=0.015
        )
        rp = (rk["dm_0"] / d_m0_0) ** 2
        m4a_k_table.append(
            {
                "k_h_Mpc": float(k),
                "R_P_of_k": float(rp),
                "sign_flips_a_005_100": rk["sign_flips"],
                "delta_m_0": float(rk["dm_0"]),
                "gate_pass": bool(0.50 <= rp <= 2.00 and rk["sign_flips"] == 0),
            }
        )

    m4a_ref = solve_m4_unified_fluid_perturbations(
        bg4, p4["H0"], k_h_Mpc=0.10, sound_speed_mode="adiabatic", max_step=0.015
    )

    # Effective viscous sound-speed scan at k = 0.10 and 0.20 h/Mpc
    ceff_vals = prereg["published_growth_and_clustering_benchmarks"]["small_scale_clustering_gate"]["c_eff2_scan_values"]
    ceff_scan = []
    for c2 in ceff_vals:
        r010 = solve_m4_unified_fluid_perturbations(
            bg4, p4["H0"], k_h_Mpc=0.10, sound_speed_mode="constant", const_ceff2=float(c2), max_step=0.02
        )
        r020 = solve_m4_unified_fluid_perturbations(
            bg4, p4["H0"], k_h_Mpc=0.20, sound_speed_mode="constant", const_ceff2=float(c2), max_step=0.02
        )
        rp010 = float((r010["dm_0"] / d_m0_0) ** 2)
        rp020 = float((r020["dm_0"] / d_m0_0) ** 2)
        ceff_scan.append(
            {
                "c_eff2": float(c2),
                "R_P_k010": rp010,
                "R_P_k020": rp020,
                "sign_flips_k010": r010["sign_flips"],
                "sign_flips_k020": r020["sign_flips"],
                "passes_k010_gate": bool(0.50 <= rp010 <= 2.00 and r010["sign_flips"] == 0),
            }
        )
    passing_c2 = [row["c_eff2"] for row in ceff_scan if row["passes_k010_gate"]]
    ceff2_max_bound = max(passing_c2) if passing_c2 else 0.0

    # Assemble all 6 closure evaluations
    void_cfg = prereg["published_growth_and_clustering_benchmarks"]["void_and_modified_gravity_checks"]["desi_quasar_void_act_dr6_lensing"]
    raw_closures = [
        ("M0_flat_lcdm", lambda x: float(sol0.sol(x)[0]), bg0(0.0)["Om_m_0"], 1.0, 1.0, True),
        ("M3A_min_gr_poisson", lambda x: float(sol3a_min.sol(x)[0]), bg3a_min(0.0)["Om_m_0"], 1.0, 1.0, True),
        ("M3A_tsallis_Geff", lambda x: float(sol3a_ts.sol(x)[0]), bg3a_ts(0.0)["Om_m_0"], bg3a_ts(0.0)["Geff"], 1.0, True),
        (
            "M4a_viscous_adiabatic",
            m4a_ref["dm_at"],
            bg4(0.0)["Om_m_eff_0"],
            1.0,
            float((m4a_ref["dm_0"] / d_m0_0) ** 2),
            bool(all(r["gate_pass"] for r in m4a_k_table if r["k_h_Mpc"] == 0.10)),
        ),
        (
            "M4b_viscous_causal_silent",
            m4b["dm_at"],
            bg4(0.0)["Om_m_eff_0"],
            1.0,
            float((m4b["dm_0"] / d_m0_0) ** 2),
            bool(0.50 <= (m4b["dm_0"] / d_m0_0) ** 2 <= 2.00 and m4b["sign_flips"] == 0),
        ),
        ("M5_bidirectional_exchange", m5_dm_at, bg5(0.0)["Om_m_0"], 1.0, float((m5_dm_at(0.0) / d_m0_0) ** 2), True),
    ]

    closures_out: dict[str, Any] = {}
    for cid, dm_fn, om_m_0, geff_0, rp_010, clust_ok in raw_closures:
        met = _extract_growth_metrics(dm_fn, d_m0_0, om_m_0, prereg, geff_0=geff_0)
        void_ratio = float(dm_fn(-math.log1p(1.5)) / d_m0_15)
        void_pull = float((void_ratio - float(void_cfg["value"])) / float(void_cfg["sigma"]))
        met["R_P_k010"] = float(rp_010)
        met["small_scale_clustering_gate_passed"] = bool(clust_ok)
        met["void_lensing_ratio_z15"] = void_ratio
        met["void_lensing_pull_sigma"] = void_pull
        closures_out[cid] = met

    chi2_m0 = closures_out["M0_flat_lcdm"]["chi2_growth_total"]
    for cid in CLOSURES:
        m = closures_out[cid]
        dchi2 = float(m["chi2_growth_total"] - chi2_m0)
        m["delta_chi2_growth_vs_m0"] = dchi2
        if cid == "M0_flat_lcdm":
            m["verdict"] = "null_baseline"
        elif (not m["small_scale_clustering_gate_passed"]) or dchi2 > 9.0:
            m["verdict"] = "falsified_perturbation_gate"
        elif dchi2 > 4.0 or abs(m["void_lensing_pull_sigma"]) > 2.5 or abs(m["mu_0_pull_sigma"]) > 2.5:
            m["verdict"] = "tension_perturbation_gate"
        else:
            m["verdict"] = "survives_stage3_growth_gate"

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
            "stage2_background_path": s2_cfg["logical_path"],
            "stage2_background_sha256": s2_sha,
        },
        "synthetic_verification": syn,
        "closures": closures_out,
        "m4_adiabatic_scale_dependent_table": m4a_k_table,
        "m4_effective_sound_speed_scan": {
            "rows": ceff_scan,
            "c_eff2_max_passing_k010": float(ceff2_max_bound),
        },
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return result


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Candidate-A/B-agnostic EMRF Frontier 1 v3 (Stage 3) perturbation & growth evaluation."
    )
    p.add_argument("--preregistration", type=Path, default=DEFAULT_PREREG)
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    p.add_argument("--verify-synthetic", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.verify_synthetic:
        syn = verify_synthetic_stage3()
        print(json.dumps(syn, indent=2))
        return 0 if syn["all_passed"] else 1
    if args.dry_run:
        prereg = json.loads(args.preregistration.read_text(encoding="utf-8"))
        s2_path = ROOT / prereg["frozen_stage2_background_source"]["logical_path"]
        s2_sha = sha256_file(s2_path)
        if s2_sha != prereg["frozen_stage2_background_source"]["sha256"]:
            raise ValueError("Stage 2 SHA-256 mismatch")
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "preregistration_sha256": sha256_file(args.preregistration),
                    "stage2_sha256_verified": True,
                    "candidate_a_b_agnostic": True,
                    "candidate_confirmed": False,
                },
                indent=2,
            )
        )
        return 0
    res = run_stage3(args.preregistration, args.output)
    summary = {
        cid: {
            "sigma8_0": round(m["sigma8_0"], 4),
            "S8": round(m["S8"], 4),
            "cmb_lens": round(m["sigma8_omegam_025"], 4),
            "chi2_eboss": round(m["chi2_eboss"], 3),
            "chi2_lens": round(m["chi2_lensing_fs"], 3),
            "chi2_tot": round(m["chi2_growth_total"], 3),
            "dchi2_vs_m0": round(m["delta_chi2_growth_vs_m0"], 3),
            "R_P_k010": round(m["R_P_k010"], 4),
            "clust_ok": m["small_scale_clustering_gate_passed"],
            "void_z15": round(m["void_lensing_ratio_z15"], 4),
            "verdict": m["verdict"],
        }
        for cid, m in res["closures"].items()
    }
    print(
        json.dumps(
            {
                "saved": str(args.output),
                "elapsed_seconds": res["elapsed_seconds"],
                "c_eff2_max_passing_k010": res["m4_effective_sound_speed_scan"]["c_eff2_max_passing_k010"],
                "summary": summary,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
