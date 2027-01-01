"""EMRF Frontier 1 v2 (Stage 2): Candidate-A/B-agnostic CMB+BAO+SN evaluation.

Tests v1 survivors plus two new physical models against full-covariance
DESI DR2 BAO (13, exact physical r_d — NO floating scale nuisance!), Pantheon+
(1,590), and the published Planck PR4 early-LCDM CMB anchor (3: theta_*, omb,
omc_early; Lemos & Lewis 2023, arXiv:2302.12911), with zero-shot holdouts on
DES-Dovekie (1,820) and Union3 / UNITY1.5 (22):

  - M0_flat_lcdm                    : Flat LCDM null baseline (k_tot=4)
  - M1_cpl_reference                : Phenomenological CPL w0-wa ref (k_tot=6)
  - M3A_horizon_entropy_equipartition: Generalized Tsallis/Padmanabhan (k_tot=5)
  - M3B_sfrd_matter_conversion      : Madau-Dickinson SFRD DM->DE, zero Lambda (k_tot=4)
  - M4_bulk_viscous_dark_fluid      : Density-dependent bulk viscosity, zero Lambda (k_tot=5)
  - M5_bidirectional_dark_exchange  : BBN-preserving sign-free dark exchange (k_tot=5)

Explicit epistemic scope:
  candidate_a_b_agnostic = True
  candidate_confirmed    = False
  No outcome confirms or falsifies EMRF Candidate A or Candidate B.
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
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import brentq, minimize

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.evaluate_frontier1_champagne_cosmology import (  # noqa: E402
    eval_sn_chol,
    eval_sn_invcov,
    load_des_dovekie,
    load_desi_dr2_bao,
    load_pantheon_plus,
    load_union3,
    madau_dickinson_psi,
    sha256_file,
    verify_pinned_inputs,
)

DEFAULT_PREREG = (
    ROOT / "research" / "preregistrations" / "frontier1_champagne_cosmology_v2_stage2.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "results"
    / "real_data_followup"
    / "frontier1_v2_stage2_cmb_viscous_exchange_2026-12-31.json"
)

C_KMS = 299792.458
OMEGA_GAMMA = 2.47282e-5
N_EFF = 3.044
OMEGA_NU_MASSIVE_0 = 0.06 / 93.14
OMEGA_R_MASSLESS = OMEGA_GAMMA * (1.0 + 0.22710731766 * (N_EFF - 1.01467))
OMEGA_NU1_REL = OMEGA_GAMMA * 0.22710731766 * 1.01467

_GL_X64, _GL_W64 = np.polynomial.legendre.leggauss(64)
_GL_UNIT_X = 0.5 * (_GL_X64 + 1.0)
_GL_UNIT_W = 0.5 * _GL_W64
_Z_POS_GRID = np.linspace(0.0, 2.5, 251)

MODEL_ORDER = (
    "M0_flat_lcdm",
    "M1_cpl_reference",
    "M3A_horizon_entropy_equipartition",
    "M3B_sfrd_matter_conversion",
    "M4_bulk_viscous_dark_fluid",
    "M5_bidirectional_dark_exchange",
)

MODEL_PARAM_NAMES = {
    "M0_flat_lcdm": ("H0", "omb", "omc"),
    "M1_cpl_reference": ("H0", "omb", "omc", "w0", "wa"),
    "M3A_horizon_entropy_equipartition": ("H0", "omb", "omc", "delta"),
    "M3B_sfrd_matter_conversion": ("H0", "omb", "omc0"),
    "M4_bulk_viscous_dark_fluid": ("H0", "omb", "zeta_tilde_0", "alpha"),
    "M5_bidirectional_dark_exchange": ("H0", "omb", "omc0", "beta_ex"),
}

MODEL_BOUNDS = {
    "M0_flat_lcdm": [(55.0, 85.0), (0.018, 0.027), (0.08, 0.17)],
    "M1_cpl_reference": [(55.0, 85.0), (0.018, 0.027), (0.08, 0.17), (-2.0, 0.0), (-3.0, 2.0)],
    "M3A_horizon_entropy_equipartition": [(55.0, 85.0), (0.018, 0.027), (0.08, 0.17), (0.70, 1.30)],
    "M3B_sfrd_matter_conversion": [(55.0, 85.0), (0.018, 0.027), (0.05, 0.17)],
    "M4_bulk_viscous_dark_fluid": [(55.0, 85.0), (0.018, 0.027), (0.05, 0.99), (-2.50, 0.35)],
    "M5_bidirectional_dark_exchange": [(55.0, 85.0), (0.018, 0.027), (0.05, 0.20), (-0.25, 0.25)],
}


# ---------------------------------------------------------------------------
# CAMB-1.6.0-calibrated recombination/drag redshifts & sound horizon integrals
# ---------------------------------------------------------------------------


def z_star_cal(omb: float, omm_early: float) -> float:
    g1 = 0.0783 * (omb ** -0.238) / (1.0 + 39.5 * (omb ** 0.763))
    g2 = 0.560 / (1.0 + 21.1 * (omb ** 1.81))
    z_hs = 1048.0 * (1.0 + 0.00124 * (omb ** -0.738)) * (1.0 + g1 * (omm_early ** g2))
    return z_hs - 4.33864533 + 98.55168015 * omb + 1.14773265 * omm_early


def z_drag_cal(omb: float, omm_early: float) -> float:
    b1 = 0.313 * (omm_early ** -0.419) * (1.0 + 0.607 * (omm_early ** 0.674))
    b2 = 0.238 * (omm_early ** 0.223)
    z_eh = (
        1291.0
        * (omm_early ** 0.251)
        / (1.0 + 0.659 * (omm_early ** 0.828))
        * (1.0 + b1 * (omb ** b2))
    )
    return z_eh + 40.86331144 + 24.02534080 * omb - 15.12228260 * omm_early


def _gl_integral_a(
    a_lo: float,
    a_hi: float,
    fn,
) -> float:
    """Fast log-spaced 64-node Gauss-Legendre integral over scale factor a."""
    ln_lo = math.log(max(a_lo, 1e-10))
    ln_hi = math.log(a_hi)
    ln_a = ln_lo + (ln_hi - ln_lo) * _GL_UNIT_X
    a = np.exp(ln_a)
    vals = fn(a) * a  # da = a * d(ln a)
    return float((ln_hi - ln_lo) * (vals @ _GL_UNIT_W))


def _sound_horizon_and_dm_star(
    omb: float,
    omc_early: float,
    H_of_a,
    *,
    a_min: float = 1e-8,
) -> tuple[float, float, float, float, float]:
    """Compute (z_star, z_drag, r_star_Mpc, r_drag_Mpc, DM_star_Mpc)."""
    omm_early = omb + omc_early + OMEGA_NU_MASSIVE_0
    if omm_early <= 0.02 or omb <= 0.005:
        raise ValueError("Invalid early matter density")
    zs = z_star_cal(omb, omm_early)
    zd = z_drag_cal(omb, omm_early)
    a_s = 1.0 / (1.0 + zs)
    a_d = 1.0 / (1.0 + zd)

    def rs_integrand(a: np.ndarray) -> np.ndarray:
        r_b = 3.0 * omb * a / (4.0 * OMEGA_GAMMA)
        cs = 1.0 / np.sqrt(3.0 * (1.0 + r_b))
        return C_KMS * cs / (a * a * H_of_a(a))

    def dm_integrand(a: np.ndarray) -> np.ndarray:
        return C_KMS / (a * a * H_of_a(a))

    r_star = _gl_integral_a(a_min, a_s, rs_integrand)
    r_drag = _gl_integral_a(a_min, a_d, rs_integrand)
    dm_star = _gl_integral_a(a_s, 1.0, dm_integrand)
    return zs, zd, r_star, r_drag, dm_star


def _omega_nu1_of_a(a: np.ndarray) -> np.ndarray:
    return np.sqrt((OMEGA_NU1_REL / (a ** 4)) ** 2 + (OMEGA_NU_MASSIVE_0 / (a ** 3)) ** 2)


def _gl_comoving_z(z_arr: np.ndarray, H_of_a) -> tuple[np.ndarray, np.ndarray]:
    z = np.asarray(z_arr, dtype=np.float64)
    z_nodes = z[:, None] * _GL_UNIT_X[None, :]
    a_nodes = 1.0 / (1.0 + z_nodes)
    h_nodes = H_of_a(a_nodes)
    dm = C_KMS * z * ((1.0 / h_nodes) @ _GL_UNIT_W)
    dh = C_KMS / H_of_a(1.0 / (1.0 + z))
    return dm, dh


# ---------------------------------------------------------------------------
# Six Stage-2 cosmological models returning full physical Mpc predictions
# ---------------------------------------------------------------------------


def _solve_m3b_ode(
    H0: float,
    omb: float,
    omc0: float,
    *,
    rtol: float = 1e-8,
    atol: float = 1e-10,
) -> tuple[float, float, Any, float] | None:
    h = H0 / 100.0
    h2 = h * h
    om_b0 = omb / h2
    om_c0 = omc0 / h2
    om_r0 = OMEGA_R_MASSLESS / h2
    om_nu0 = OMEGA_NU_MASSIVE_0 / h2
    om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
    if om_de0 <= 0.05 or om_c0 <= 0.02:
        return None
    z_max = 20.0

    def integrate_xi(xi: float) -> Any:
        def rhs(z: float, y: np.ndarray) -> list[float]:
            yc_com, yde = float(y[0]), float(y[1])
            zp1 = 1.0 + z
            a = 1.0 / zp1
            om_nu1 = math.sqrt((OMEGA_NU1_REL / a**4) ** 2 + (OMEGA_NU_MASSIVE_0 / a**3) ** 2) / h2
            e2 = max(om_r0 * zp1**4 + om_b0 * zp1**3 + om_nu1 + yc_com * zp1**3 + yde, 1e-12)
            ez = math.sqrt(e2)
            psi = float(madau_dickinson_psi(z))
            return [
                xi * psi / (zp1 * ez),
                -xi * (zp1 * zp1) * psi / ez,
            ]

        return solve_ivp(
            rhs,
            (0.0, z_max),
            [om_c0, om_de0],
            method="DOP853",
            rtol=rtol,
            atol=atol,
            dense_output=True,
        )

    def end_yde(xi: float) -> float:
        return float(integrate_xi(xi).y[1, -1])

    xi_lo, xi_hi = 1e-5, 0.5
    f_lo, f_hi = end_yde(xi_lo), end_yde(xi_hi)
    while f_lo <= 0.0 and xi_lo > 1e-11:
        xi_lo *= 0.1
        f_lo = end_yde(xi_lo)
    while f_hi >= 0.0 and xi_hi < 1e4:
        xi_hi *= 2.5
        f_hi = end_yde(xi_hi)
    if f_lo <= 0.0 or f_hi >= 0.0:
        return None
    xi_star = float(brentq(end_yde, xi_lo, xi_hi, xtol=1e-10, rtol=1e-9))
    sol = integrate_xi(xi_star)
    omc_early = float(sol.y[0, -1]) * h2
    bc_resid = float(sol.y[1, -1])
    if omc_early <= 0.02 or omc_early >= 0.35:
        return None
    return xi_star, omc_early, sol, bc_resid


def _solve_m4_ode(
    H0: float,
    omb: float,
    zeta_tilde_0: float,
    alpha: float,
    *,
    rtol: float = 1e-8,
    atol: float = 1e-10,
) -> tuple[Any, float, float, float] | None:
    h = H0 / 100.0
    h2 = h * h
    om_b0 = omb / h2
    om_r0 = OMEGA_R_MASSLESS / h2
    om_nu0 = OMEGA_NU_MASSIVE_0 / h2
    yd0 = 1.0 - om_b0 - om_r0 - om_nu0
    if yd0 <= 0.2 or zeta_tilde_0 <= 0.0:
        return None
    x_max = math.log(1200.0)

    def rhs(x: float, y: np.ndarray) -> list[float]:
        yd = float(y[0])
        if yd <= 1e-14 or not math.isfinite(yd):
            return [0.0]
        zp1 = math.exp(x)
        a = 1.0 / zp1
        om_nu1 = math.sqrt((OMEGA_NU1_REL / a**4) ** 2 + (OMEGA_NU_MASSIVE_0 / a**3) ** 2) / h2
        e2 = om_r0 * zp1**4 + om_b0 * zp1**3 + om_nu1 + yd
        if e2 <= 0.0 or not math.isfinite(e2):
            return [0.0]
        ez = math.sqrt(e2)
        term = yd ** alpha
        if not math.isfinite(term):
            return [0.0]
        return [3.0 * (yd - zeta_tilde_0 * ez * term)]

    def hit_zero(_x: float, y: np.ndarray) -> float:
        return float(y[0]) - 1e-8

    hit_zero.terminal = True  # type: ignore[attr-defined]
    hit_zero.direction = -1.0  # type: ignore[attr-defined]

    sol = solve_ivp(
        rhs,
        (0.0, x_max),
        [yd0],
        method="DOP853",
        rtol=rtol,
        atol=atol,
        dense_output=True,
        events=hit_zero,
    )
    if not sol.success or sol.t[-1] < x_max - 1e-6:
        return None
    # Check strictly positive throughout
    if np.any(sol.y[0] <= 1e-8) or not np.all(np.isfinite(sol.y[0])):
        return None

    # Compute w_eff(0) and w_eff(z=1090)
    def w_eff_at(z_val: float) -> float:
        x_val = math.log1p(z_val)
        yd = float(sol.sol(x_val)[0])
        zp1 = 1.0 + z_val
        a = 1.0 / zp1
        om_nu1 = math.sqrt((OMEGA_NU1_REL / a**4) ** 2 + (OMEGA_NU_MASSIVE_0 / a**3) ** 2) / h2
        ez = math.sqrt(max(om_r0 * zp1**4 + om_b0 * zp1**3 + om_nu1 + yd, 1e-12))
        return -zeta_tilde_0 * ez * (yd ** (alpha - 1.0))

    w0_eff = w_eff_at(0.0)
    w_early = w_eff_at(1090.0)
    yd_1090 = float(sol.sol(math.log(1091.0))[0])
    omc_early = (yd_1090 / (1091.0 ** 3)) * h2
    if not (0.02 < omc_early < 0.35) or abs(w_early) > 0.15:
        return None
    return sol, omc_early, w0_eff, w_early


def evaluate_model_state(
    model_id: str,
    params: tuple[float, ...],
    z_bao: np.ndarray,
    z_sn_list: list[np.ndarray],
    *,
    high_acc: bool = False,
) -> dict[str, Any] | None:
    """Return physical Mpc predictions for CMB, BAO, and each SN redshift array."""
    H0, omb = params[0], params[1]
    h = H0 / 100.0
    h2 = h * h
    if h2 <= 0.0 or omb <= 0.005:
        return None
    om_b0 = omb / h2
    om_r0 = OMEGA_R_MASSLESS / h2
    om_nu0 = OMEGA_NU_MASSIVE_0 / h2
    extra: dict[str, Any] = {}

    if model_id == "M0_flat_lcdm":
        omc = params[2]
        om_c0 = omc / h2
        om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
        if om_de0 <= 0.05:
            return None
        omc_early = omc

        def H_of_a(a: np.ndarray) -> np.ndarray:
            om_nu1 = _omega_nu1_of_a(a) / h2
            e2 = om_r0 / a**4 + (om_b0 + om_c0) / a**3 + om_nu1 + om_de0
            return H0 * np.sqrt(e2)

    elif model_id == "M1_cpl_reference":
        omc, w0, wa = params[2], params[3], params[4]
        om_c0 = omc / h2
        om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
        if om_de0 <= 0.05:
            return None
        omc_early = omc
        # Reject negative E^2 at low z
        zp1_g = 1.0 + _Z_POS_GRID
        de_g = om_de0 * (zp1_g ** (3.0 * (1.0 + w0 + wa))) * np.exp(
            np.clip(-3.0 * wa * (_Z_POS_GRID / zp1_g), -700.0, 700.0)
        )
        if np.any(om_r0 * zp1_g**4 + (om_b0 + om_c0) * zp1_g**3 + om_nu0 * zp1_g**3 + de_g <= 1e-12):
            return None

        def H_of_a(a: np.ndarray) -> np.ndarray:
            om_nu1 = _omega_nu1_of_a(a) / h2
            zp1 = 1.0 / a
            exp_arg = np.clip(-3.0 * wa * (1.0 - a), -700.0, 700.0)
            de = om_de0 * (zp1 ** (3.0 * (1.0 + w0 + wa))) * np.exp(exp_arg)
            e2 = np.maximum(om_r0 / a**4 + (om_b0 + om_c0) / a**3 + om_nu1 + de, 1e-30)
            return H0 * np.sqrt(e2)

    elif model_id == "M3A_horizon_entropy_equipartition":
        omc, delta = params[2], params[3]
        if delta < 0.70 or delta > 1.30:
            return None
        om_c0 = omc / h2
        om_const = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
        if om_const <= 0.05:
            return None
        omc_early = omc
        pwr = 1.0 / (2.0 * (2.0 - delta))

        def H_of_a(a: np.ndarray) -> np.ndarray:
            om_nu1 = _omega_nu1_of_a(a) / h2
            base = om_r0 / a**4 + (om_b0 + om_c0) / a**3 + om_nu1 + om_const
            return H0 * (base ** pwr)

    elif model_id == "M3B_sfrd_matter_conversion":
        omc0 = params[2]
        solved = _solve_m3b_ode(
            H0,
            omb,
            omc0,
            rtol=1e-10 if high_acc else 1e-8,
            atol=1e-12 if high_acc else 1e-10,
        )
        if solved is None:
            return None
        xi_star, omc_early, sol, bc_resid = solved
        extra["derived_xi_tilde"] = float(xi_star)
        extra["derived_omc_early"] = float(omc_early)
        extra["ode_bc_yde_z20"] = float(bc_resid)

        def H_of_a(a: np.ndarray) -> np.ndarray:
            arr = np.asarray(a, dtype=np.float64)
            shape = arr.shape
            af = arr.ravel()
            z = 1.0 / af - 1.0
            om_nu1 = _omega_nu1_of_a(af) / h2
            yc_com = np.empty_like(af)
            yde = np.zeros_like(af)
            lo = z <= 20.0
            if np.any(lo):
                vals = sol.sol(np.maximum(z[lo], 0.0))
                yc_com[lo] = vals[0]
                yde[lo] = np.maximum(vals[1], 0.0)
            if np.any(~lo):
                yc_com[~lo] = omc_early / h2
            e2 = np.maximum(om_r0 / af**4 + om_b0 / af**3 + om_nu1 + yc_com / af**3 + yde, 1e-30)
            return (H0 * np.sqrt(e2)).reshape(shape)

    elif model_id == "M4_bulk_viscous_dark_fluid":
        zeta0, alpha = params[2], params[3]
        solved = _solve_m4_ode(
            H0,
            omb,
            zeta0,
            alpha,
            rtol=1e-10 if high_acc else 1e-8,
            atol=1e-12 if high_acc else 1e-10,
        )
        if solved is None:
            return None
        sol, omc_early, w0_eff, w_early = solved
        extra["derived_omc_early"] = float(omc_early)
        extra["derived_w_eff_0"] = float(w0_eff)
        extra["derived_w_eff_z1090"] = float(w_early)
        extra["derived_positive_entropy_rate"] = bool(zeta0 > 0.0)

        def H_of_a(a: np.ndarray) -> np.ndarray:
            arr = np.asarray(a, dtype=np.float64)
            shape = arr.shape
            af = arr.ravel()
            z = 1.0 / af - 1.0
            om_nu1 = _omega_nu1_of_a(af) / h2
            yd = np.empty_like(af)
            lo = z <= 1199.0
            if np.any(lo):
                x = np.log1p(np.maximum(z[lo], 0.0))
                yd[lo] = np.maximum(sol.sol(x)[0], 1e-14)
            if np.any(~lo):
                yd[~lo] = (omc_early / h2) / (af[~lo] ** 3)
            e2 = np.maximum(om_r0 / af**4 + om_b0 / af**3 + om_nu1 + yd, 1e-30)
            return (H0 * np.sqrt(e2)).reshape(shape)

    elif model_id == "M5_bidirectional_dark_exchange":
        omc0, beta = params[2], params[3]
        if abs(beta) >= 0.49:
            return None
        om_c0 = omc0 / h2
        om_de0 = 1.0 - om_b0 - om_c0 - om_r0 - om_nu0
        if om_de0 <= 0.05:
            return None
        coef = (beta / (1.0 - beta)) * om_de0
        om_c_early_dim = om_c0 - coef
        omc_early = om_c_early_dim * h2
        if omc_early <= 0.01 or omc_early >= 0.35:
            return None
        extra["derived_omc_early"] = float(omc_early)
        extra["derived_exchange_direction"] = (
            "DE_to_DM" if beta > 1e-6 else ("DM_to_DE" if beta < -1e-6 else "zero_exchange")
        )

        def H_of_a(a: np.ndarray) -> np.ndarray:
            om_nu1 = _omega_nu1_of_a(a) / h2
            zp1 = 1.0 / a
            # Require strictly non-negative dark-energy density
            e2 = (
                om_r0 / a**4
                + (om_b0 + om_c_early_dim) / a**3
                + om_nu1
                + (1.0 + beta / (1.0 - beta)) * om_de0 * (zp1 ** (3.0 * beta))
            )
            return H0 * np.sqrt(np.maximum(e2, 1e-30))

    else:
        raise ValueError(f"Unknown model_id: {model_id}")

    try:
        zs, zd, r_star, r_drag, dm_star = _sound_horizon_and_dm_star(omb, omc_early, H_of_a)
    except Exception:
        return None
    if not all(math.isfinite(v) and v > 0.0 for v in (zs, zd, r_star, r_drag, dm_star)):
        return None

    thetastar = r_star / dm_star
    dm_bao, dh_bao = _gl_comoving_z(z_bao, H_of_a)
    sn_dm_list = [_gl_comoving_z(zs_arr, H_of_a)[0] for zs_arr in z_sn_list]
    if not (np.all(np.isfinite(dm_bao)) and np.all(np.isfinite(dh_bao))):
        return None
    return {
        "thetastar": float(thetastar),
        "omb": float(omb),
        "omc_early": float(omc_early),
        "z_star": float(zs),
        "z_drag": float(zd),
        "r_star_Mpc": float(r_star),
        "r_drag_Mpc": float(r_drag),
        "DM_star_Mpc": float(dm_star),
        "dm_bao": dm_bao,
        "dh_bao": dh_bao,
        "sn_dm_list": sn_dm_list,
        "extra": extra,
    }


def load_cmb_anchor(prereg: dict[str, Any]) -> dict[str, Any]:
    cfg = prereg["published_cmb_anchor"]
    means = np.asarray(cfg["means"], dtype=np.float64)
    cov = np.asarray(cfg["covariance"], dtype=np.float64)
    chol = cholesky(cov, lower=True, check_finite=True)
    return {
        "name": cfg["name"],
        "vector_names": list(cfg["vector"]),
        "means": means,
        "cov": cov,
        "sigma": np.sqrt(np.diag(cov)),
        "chol": chol,
        "n": len(means),
    }


def eval_cmb_chi2(cmb: dict[str, Any], state: dict[str, Any]) -> float:
    pred = np.array([state["thetastar"], state["omb"], state["omc_early"]], dtype=np.float64)
    w = solve_triangular(cmb["chol"], pred - cmb["means"], lower=True, check_finite=True)
    return float(w @ w)


def eval_desi_physical_chi2(bao: dict[str, Any], state: dict[str, Any]) -> tuple[float, np.ndarray]:
    rd = state["r_drag_Mpc"]
    dm = state["dm_bao"]
    dh = state["dh_bao"]
    z = bao["z"]
    pred = np.empty(bao["n"], dtype=np.float64)
    for i, kind in enumerate(bao["obs_kind"]):
        if kind == "DM_over_rs":
            pred[i] = dm[i] / rd
        elif kind == "DH_over_rs":
            pred[i] = dh[i] / rd
        elif kind == "DV_over_rs":
            pred[i] = ((z[i] * dm[i] ** 2 * dh[i]) ** (1.0 / 3.0)) / rd
        else:
            raise ValueError(kind)
    w = solve_triangular(bao["chol"], bao["obs_val"] - pred, lower=True, check_finite=True)
    return float(w @ w), pred


def _build_starts(model_id: str, m0_x: tuple[float, ...] | None) -> list[tuple[float, ...]]:
    H0_b, omb_b, omc_b = (67.8, 0.02225, 0.1190) if m0_x is None else m0_x
    if model_id == "M0_flat_lcdm":
        return [
            (67.4, 0.02223, 0.1192),
            (68.5, 0.02240, 0.1180),
            (70.0, 0.02210, 0.1200),
        ]
    if model_id == "M1_cpl_reference":
        return [
            (H0_b, omb_b, omc_b, -0.85, -0.55),
            (H0_b, omb_b, omc_b, -0.75, -0.90),
            (H0_b, omb_b, omc_b, -1.00, 0.00),
            (66.5, omb_b, omc_b, -0.60, -1.30),
        ]
    if model_id == "M3A_horizon_entropy_equipartition":
        return [
            (H0_b, omb_b, omc_b, 1.00),
            (H0_b, omb_b, omc_b, 0.98),
            (H0_b, omb_b, omc_b, 1.02),
            (68.5, omb_b, omc_b, 0.96),
            (66.5, omb_b, omc_b, 1.04),
        ]
    if model_id == "M3B_sfrd_matter_conversion":
        return [
            (67.5, 0.02223, 0.110),
            (68.5, 0.02235, 0.115),
            (69.5, 0.02225, 0.105),
        ]
    if model_id == "M4_bulk_viscous_dark_fluid":
        return [
            (67.5, 0.02223, 0.69, -0.55),
            (67.5, 0.02223, 0.69, -0.60),
            (68.0, 0.02225, 0.70, -0.65),
            (67.0, 0.02220, 0.68, -0.50),
            (66.5, 0.02220, 0.69, -0.75),
        ]
    if model_id == "M5_bidirectional_dark_exchange":
        return [
            (H0_b, omb_b, omc_b, 0.0),
            (H0_b, omb_b, omc_b, -0.02),
            (H0_b, omb_b, omc_b, +0.02),
            (66.8, omb_b, 0.125, -0.05),
            (69.0, omb_b, 0.112, +0.04),
        ]
    raise ValueError(model_id)


def fit_stage2_model(
    model_id: str,
    cmb: dict[str, Any],
    bao: dict[str, Any],
    sn_data: dict[str, Any],
    *,
    is_invcov: bool,
    m0_params: tuple[float, ...] | None = None,
) -> dict[str, Any]:
    bnds = MODEL_BOUNDS[model_id]
    pnames = MODEL_PARAM_NAMES[model_id]

    def loss(x: np.ndarray) -> float:
        for i, (lo, hi) in enumerate(bnds):
            if x[i] < lo or x[i] > hi or not math.isfinite(x[i]):
                return 1e18
        st = evaluate_model_state(model_id, tuple(float(v) for v in x), bao["z"], [sn_data["z_hd"]])
        if st is None:
            return 1e18
        c_cmb = eval_cmb_chi2(cmb, st)
        c_bao, _ = eval_desi_physical_chi2(bao, st)
        c_sn, _ = (
            eval_sn_invcov(sn_data, st["sn_dm_list"][0], use_zhel=True)
            if is_invcov
            else eval_sn_chol(sn_data, st["sn_dm_list"][0], use_zhel=True)
        )
        tot = c_cmb + c_bao + c_sn
        return float(tot) if math.isfinite(tot) else 1e18

    starts = _build_starts(model_id, m0_params)
    # Initial ranking of seeds
    ranked = sorted(((loss(np.array(s, dtype=np.float64)), s) for s in starts), key=lambda t: t[0])
    best_val = float("inf")
    best_x = np.array(ranked[0][1], dtype=np.float64)
    n_run = 3 if model_id in ("M1_cpl_reference", "M4_bulk_viscous_dark_fluid", "M5_bidirectional_dark_exchange") else 2
    for _, s in ranked[:n_run]:
        res = minimize(
            loss,
            x0=np.array(s, dtype=np.float64),
            method="Nelder-Mead",
            options={"xatol": 1e-5, "fatol": 1e-5, "maxiter": 600},
        )
        if float(res.fun) < best_val:
            best_val = float(res.fun)
            best_x = np.clip(res.x, [b[0] for b in bnds], [b[1] for b in bnds])

    # Final polish with tight precision
    res_p = minimize(
        loss,
        x0=best_x,
        method="Nelder-Mead",
        options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 400},
    )
    if float(res_p.fun) < best_val:
        best_x = np.clip(res_p.x, [b[0] for b in bnds], [b[1] for b in bnds])

    params_tuple = tuple(float(v) for v in best_x)
    st = evaluate_model_state(model_id, params_tuple, bao["z"], [sn_data["z_hd"]], high_acc=True)
    if st is None:
        raise RuntimeError(f"Final high-acc evaluation failed for {model_id} at {params_tuple}")
    c_cmb = eval_cmb_chi2(cmb, st)
    c_bao, pred_bao = eval_desi_physical_chi2(bao, st)
    c_sn, off_sn = (
        eval_sn_invcov(sn_data, st["sn_dm_list"][0], use_zhel=True)
        if is_invcov
        else eval_sn_chol(sn_data, st["sn_dm_list"][0], use_zhel=True)
    )
    cmb_vec = [st["thetastar"], st["omb"], st["omc_early"]]
    cmb_pulls = [
        {
            "observable": cmb["vector_names"][i],
            "observed": float(cmb["means"][i]),
            "predicted": float(cmb_vec[i]),
            "diag_sigma": float(cmb["sigma"][i]),
            "diag_pull_sigma": float((cmb_vec[i] - cmb["means"][i]) / cmb["sigma"][i]),
        }
        for i in range(3)
    ]
    out: dict[str, Any] = {
        "model_id": model_id,
        "params": dict(zip(pnames, params_tuple, strict=True)),
        "params_tuple": list(params_tuple),
        "chi2_cmb": float(c_cmb),
        "chi2_bao": float(c_bao),
        "chi2_sn": float(c_sn),
        "chi2_total": float(c_cmb + c_bao + c_sn),
        "offset_sn": float(off_sn),
        "z_star": st["z_star"],
        "z_drag": st["z_drag"],
        "r_star_Mpc": st["r_star_Mpc"],
        "r_drag_Mpc": st["r_drag_Mpc"],
        "DM_star_Mpc": st["DM_star_Mpc"],
        "hundred_thetastar": float(100.0 * st["thetastar"]),
        "cmb_pulls": cmb_pulls,
        "pred_bao_vector": [float(v) for v in pred_bao],
    }
    out.update(st["extra"])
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
        return "strong_escalation_to_stage3"
    if delta_bic_vs_m0 > 6.0 or dovekie_dchi2 > 9.0 or union3_dchi2 > 9.0:
        return "moderate_disfavor"
    return "competitive_parity"


# ---------------------------------------------------------------------------
# Synthetic gate including exact CAMB 1.6.0 calibration verification
# ---------------------------------------------------------------------------


def verify_synthetic_stage2() -> dict[str, Any]:
    checks: dict[str, Any] = {}
    z_test = np.array([0.2, 0.7, 1.5, 2.33], dtype=np.float64)

    # 1. Exact CAMB 1.6.0 background parity across 5 cosmologies
    camb_rows = []
    max_drstar = 0.0
    max_drdrag = 0.0
    max_dtheta_sig = 0.0
    try:
        import camb

        for H0, omb, omc in (
            (67.44, 0.02223, 0.1192),
            (67.36, 0.02237, 0.1200),
            (68.50, 0.02250, 0.1180),
            (70.00, 0.02200, 0.1220),
            (65.00, 0.02280, 0.1150),
        ):
            pars = camb.set_params(H0=H0, ombh2=omb, omch2=omc, mnu=0.06, nnu=3.044, omk=0)
            dp = camb.get_background(pars).get_derived_params()
            st = evaluate_model_state("M0_flat_lcdm", (H0, omb, omc), z_test, [z_test], high_acc=True)
            assert st is not None
            drs = abs(st["r_star_Mpc"] - dp["rstar"]) / dp["rstar"]
            drd = abs(st["r_drag_Mpc"] - dp["rdrag"]) / dp["rdrag"]
            dth_sig = abs(100.0 * st["thetastar"] - dp["thetastar"]) / 0.000257
            max_drstar = max(max_drstar, drs)
            max_drdrag = max(max_drdrag, drd)
            max_dtheta_sig = max(max_dtheta_sig, dth_sig)
            camb_rows.append(
                {
                    "H0": H0,
                    "omb": omb,
                    "omc": omc,
                    "rel_err_rstar": float(drs),
                    "rel_err_rdrag": float(drd),
                    "abs_diff_100thetastar_sigma": float(dth_sig),
                }
            )
        checks["camb_available"] = True
        checks["camb_parity_rows"] = camb_rows
        checks["camb_max_rel_err_rstar"] = float(max_drstar)
        checks["camb_max_rel_err_rdrag"] = float(max_drdrag)
        checks["camb_max_diff_100thetastar_sigma"] = float(max_dtheta_sig)
        camb_ok = max_drstar < 5e-4 and max_drdrag < 5e-4 and max_dtheta_sig < 0.15
    except ImportError:
        checks["camb_available"] = False
        camb_ok = True

    # 2. Nested parity: M3A(delta=1) == M0 and M5(beta_ex=0) == M0
    st0 = evaluate_model_state("M0_flat_lcdm", (67.44, 0.02223, 0.1192), z_test, [z_test], high_acc=True)
    st3a = evaluate_model_state("M3A_horizon_entropy_equipartition", (67.44, 0.02223, 0.1192, 1.0), z_test, [z_test], high_acc=True)
    st5 = evaluate_model_state("M5_bidirectional_dark_exchange", (67.44, 0.02223, 0.1192, 0.0), z_test, [z_test], high_acc=True)
    assert st0 is not None and st3a is not None and st5 is not None
    err_3a = float(max(np.max(np.abs(st3a["dm_bao"] - st0["dm_bao"])), abs(st3a["r_drag_Mpc"] - st0["r_drag_Mpc"])))
    err_5 = float(max(np.max(np.abs(st5["dm_bao"] - st0["dm_bao"])), abs(st5["r_drag_Mpc"] - st0["r_drag_Mpc"])))
    checks["M3A_delta1_vs_M0_max_err_Mpc"] = err_3a
    checks["M5_beta0_vs_M0_max_err_Mpc"] = err_5

    # 3. M3B shooting convergence
    st3b = evaluate_model_state("M3B_sfrd_matter_conversion", (68.0, 0.02223, 0.110), z_test, [z_test], high_acc=True)
    assert st3b is not None
    checks["M3B_bc_yde_z20"] = abs(st3b["extra"]["ode_bc_yde_z20"])
    checks["M3B_omc_early"] = st3b["extra"]["derived_omc_early"]

    # 4. M4 supportive-to-subtractive viscous fluid check
    st4 = evaluate_model_state("M4_bulk_viscous_dark_fluid", (67.5, 0.02223, 0.69, -0.55), z_test, [z_test], high_acc=True)
    assert st4 is not None
    checks["M4_omc_early"] = st4["extra"]["derived_omc_early"]
    checks["M4_w_eff_0"] = st4["extra"]["derived_w_eff_0"]
    checks["M4_w_eff_z1090"] = st4["extra"]["derived_w_eff_z1090"]
    checks["M4_positive_entropy_rate"] = st4["extra"]["derived_positive_entropy_rate"]
    m4_ok = (
        st4["extra"]["derived_w_eff_0"] < -0.5
        and abs(st4["extra"]["derived_w_eff_z1090"]) < 0.05
        and st4["extra"]["derived_positive_entropy_rate"] is True
    )

    all_passed = bool(
        camb_ok
        and err_3a < 1e-10
        and err_5 < 1e-10
        and abs(st3b["extra"]["ode_bc_yde_z20"]) < 1e-10
        and m4_ok
    )
    return {
        "all_passed": all_passed,
        "checks": checks,
        "candidate_a_b_agnostic": True,
        "candidate_confirmed": False,
    }


# ---------------------------------------------------------------------------
# Main Stage 2 pipeline
# ---------------------------------------------------------------------------


def run_stage2(prereg_path: Path, output_path: Path) -> dict[str, Any]:
    t0 = time.perf_counter()
    prereg = json.loads(prereg_path.read_text(encoding="utf-8"))
    prereg_sha = sha256_file(prereg_path)
    input_checks = verify_pinned_inputs(prereg)
    syn = verify_synthetic_stage2()
    if not syn["all_passed"]:
        raise RuntimeError(f"Stage 2 synthetic/CAMB gate failed: {syn}")

    cmb = load_cmb_anchor(prereg)
    bao = load_desi_dr2_bao(prereg)
    pantheon = load_pantheon_plus(prereg)
    dovekie = load_des_dovekie(prereg)
    union3 = load_union3(prereg)

    n_joint = cmb["n"] + bao["n"] + pantheon["n"]
    ln_n = math.log(n_joint)

    primary: dict[str, Any] = {}
    desi_bin_residuals: dict[str, list[dict[str, Any]]] = {}
    m0_params_seed: tuple[float, ...] | None = None

    for mid in MODEL_ORDER:
        print(f"[Stage 2 Primary] Fitting {mid} on DESI DR2 + Pantheon+ + Planck PR4 CMB...", flush=True)
        res = fit_stage2_model(
            mid, cmb, bao, pantheon, is_invcov=False, m0_params=m0_params_seed
        )
        if mid == "M0_flat_lcdm":
            m0_params_seed = tuple(res["params_tuple"])
        k_tot = int(prereg["models"][mid]["k_tot"])
        res["k_tot"] = k_tot
        res["n_total"] = n_joint
        res["degrees_of_freedom"] = n_joint - k_tot
        res["aic"] = res["chi2_total"] + 2.0 * k_tot
        res["bic"] = res["chi2_total"] + k_tot * ln_n
        res["zero_lambda"] = bool(prereg["models"][mid]["zero_lambda"])
        res["phenomenological_reference_only"] = bool(
            prereg["models"][mid]["phenomenological_reference_only"]
        )

        # DESI per-bin pulls
        pred_vec = np.asarray(res.pop("pred_bao_vector"), dtype=np.float64)
        raw_res = bao["obs_val"] - pred_vec
        w_res = solve_triangular(bao["chol"], raw_res, lower=True, check_finite=True)
        desi_bin_residuals[mid] = [
            {
                "z": float(bao["z"][i]),
                "observable": bao["obs_kind"][i],
                "observed": float(bao["obs_val"][i]),
                "predicted": float(pred_vec[i]),
                "raw_residual": float(raw_res[i]),
                "diag_sigma": float(bao["diag_sigma"][i]),
                "diag_pull_sigma": float(raw_res[i] / bao["diag_sigma"][i]),
                "whitened_residual": float(w_res[i]),
            }
            for i in range(bao["n"])
        ]

        # Zero-shot out-of-sample holdouts (all params strictly frozen)
        st_h = evaluate_model_state(
            mid,
            tuple(res.pop("params_tuple")),
            bao["z"],
            [dovekie["z_hd"], union3["z_hd"]],
            high_acc=True,
        )
        assert st_h is not None
        dov_c2, dov_off = eval_sn_invcov(dovekie, st_h["sn_dm_list"][0], use_zhel=True)
        u3_c2, u3_off = eval_sn_invcov(union3, st_h["sn_dm_list"][1], use_zhel=True)
        res["zero_shot_holdouts"] = {
            "des_dovekie": {"n": dovekie["n"], "chi2": float(dov_c2), "offset_sn": float(dov_off)},
            "union3_unity": {"n": union3["n"], "chi2": float(u3_c2), "offset_sn": float(u3_off)},
        }
        primary[mid] = res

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

    # Secondary sensitivity joint fits
    secondary: dict[str, dict[str, Any]] = {
        "desi_plus_dovekie_plus_cmb": {},
        "desi_plus_union3_plus_cmb": {},
    }
    for label, sn_obj, n_tot in (
        ("desi_plus_dovekie_plus_cmb", dovekie, cmb["n"] + bao["n"] + dovekie["n"]),
        ("desi_plus_union3_plus_cmb", union3, cmb["n"] + bao["n"] + union3["n"]),
    ):
        seed_m0 = None
        for mid in MODEL_ORDER:
            print(f"[Stage 2 Secondary: {label}] Fitting {mid}...", flush=True)
            r = fit_stage2_model(mid, cmb, bao, sn_obj, is_invcov=True, m0_params=seed_m0)
            if mid == "M0_flat_lcdm":
                seed_m0 = tuple(r["params_tuple"])
            r.pop("params_tuple", None)
            r.pop("pred_bao_vector", None)
            r["n_total"] = n_tot
            r["k_tot"] = int(prereg["models"][mid]["k_tot"])
            r["bic"] = r["chi2_total"] + r["k_tot"] * math.log(n_tot)
            secondary[label][mid] = r
        b0 = secondary[label]["M0_flat_lcdm"]["bic"]
        c0 = secondary[label]["M0_flat_lcdm"]["chi2_total"]
        for mid in MODEL_ORDER:
            secondary[label][mid]["delta_chi2_vs_m0"] = float(secondary[label][mid]["chi2_total"] - c0)
            secondary[label][mid]["delta_bic_vs_m0"] = float(secondary[label][mid]["bic"] - b0)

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
            "cmb_anchor_source": prereg["published_cmb_anchor"]["citation"],
        },
        "synthetic_verification": syn,
        "primary_joint_fit_desi_pantheon_cmb": {
            "datasets": ["desi_dr2_bao", "pantheon_plus", "planck_pr4_early_lcdm_cmb"],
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
        description="Candidate-A/B-agnostic EMRF Frontier 1 v2 (Stage 2) CMB+BAO+SN cosmology comparison."
    )
    p.add_argument("--preregistration", type=Path, default=DEFAULT_PREREG)
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    p.add_argument("--verify-synthetic", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.verify_synthetic:
        syn = verify_synthetic_stage2()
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
    res = run_stage2(args.preregistration, args.output)
    summary = {
        mid: {
            "params": r["params"],
            "chi2_cmb": round(r["chi2_cmb"], 3),
            "chi2_bao": round(r["chi2_bao"], 3),
            "chi2_sn": round(r["chi2_sn"], 3),
            "chi2_total": round(r["chi2_total"], 3),
            "delta_bic_vs_m0": round(r["delta_bic_vs_m0"], 3),
            "dovekie_dchi2": round(r["zero_shot_holdouts"]["des_dovekie"]["delta_chi2_vs_m0"], 3),
            "union3_dchi2": round(r["zero_shot_holdouts"]["union3_unity"]["delta_chi2_vs_m0"], 3),
            "verdict": r["verdict"],
        }
        for mid, r in res["primary_joint_fit_desi_pantheon_cmb"]["models"].items()
    }
    print(json.dumps({"saved": str(args.output), "elapsed_seconds": res["elapsed_seconds"], "summary": summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
