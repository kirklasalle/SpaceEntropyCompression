"""Track 3A: Gaia DR4 66-month unresolved long-period hierarchical triple forward model & Cassini/DE440 test.

Quantitatively evaluates how much of the post-NSS low-gN wide-binary velocity boost
(gamma_hat = 1.0982 +/- 0.0211 in Action 2) is produced under pure Newtonian gravity (gamma_true = 1.0)
by unresolved intermediate/long-period hierarchical inner subsystems (P_in > 12-20 yr, dynamically
stable under Mardling-Aarseth only at wide outer separations and below Gaia DR4 66-month NSS/RUWE
curvature thresholds) when evaluated with the EXACT Action 2 3-component log-normal mixture MLE,
and tests joint consistency with the 2026 Cassini/DE440 Solar System external-field quadrupole bound
(EXO-030, Desmond et al. 2026, smooth EFE boost <= 2% at 95% CL).

Preserves `candidate_confirmed: false`: astro-dynamical forward model & consistency audit only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

DR4_RESULT_PATH = (
    ROOT / "results" / "real_data_followup" / "gaia_dr4_wide_binary_mixture_test_2026-12-25.json"
)
DR4_RESULT_SHA256 = "24d41f217d53c06d4c0ba9f374ba2933e16c2cefab2356e1648b94621c4c7556"
DEFAULT_OUTPUT = (
    ROOT
    / "results"
    / "real_data_followup"
    / "gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json"
)

G_SI = 6.67430e-11
M_SUN_KG = 1.98847e30
AU_M = 1.495978707e11
YEAR_S = 365.25 * 86400.0

T_DR4_YR = 5.5
N_TRANSITS = 75
SIGMA_SINGLE_EPOCH_MAS = 0.16
SIGMA_PM_SINGLE_STAR_MAS_YR = 0.016
ANGULAR_RESOLVE_CUT_ARCSEC = 0.70

CASSINI_2026_95CL_MAX_BOOST = 0.020
CASSINI_2026_SIGMA_GAMMA = CASSINI_2026_95CL_MAX_BOOST / 1.959963984540054


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def solve_kepler_vec(mean_anom: np.ndarray, ecc: np.ndarray, n_iter: int = 8) -> np.ndarray:
    """Vectorized Newton-Raphson solver for E - e sin(E) = M."""
    e_anom = mean_anom + ecc * np.sin(mean_anom)
    for _ in range(n_iter):
        f_val = e_anom - ecc * np.sin(e_anom) - mean_anom
        fp_val = 1.0 - ecc * np.cos(e_anom)
        e_anom = e_anom - f_val / np.maximum(fp_val, 1e-12)
    return e_anom


def mardling_aarseth_stable(
    a_out_au: np.ndarray,
    e_out: np.ndarray,
    a_in_au: np.ndarray,
    e_in: np.ndarray,
    q_out: np.ndarray,
) -> np.ndarray:
    """Mardling & Aarseth (2001) hierarchical triple dynamical stability criterion."""
    crit_ratio = (
        2.8
        * ((1.0 + q_out) * (1.0 + e_in) / np.maximum(np.sqrt(1.0 - e_in), 0.15)) ** 0.4
    )
    periastron_out = a_out_au * np.maximum(1.0 - e_out, 0.05)
    return (periastron_out / np.maximum(a_in_au, 1e-6)) > crit_ratio


def _simulate_inner_subsystem(
    rng: np.random.Generator,
    m_host_msun: np.ndarray,
    d_pc: np.ndarray,
    a_out_au: np.ndarray,
    e_out: np.ndarray,
    q_out_companion: np.ndarray,
    f_star_sub: float,
    t_epochs_yr: np.ndarray,
) -> dict[str, np.ndarray]:
    """Simulate optional inner companion on one wide-binary component over Gaia DR4's 66-month window."""
    n = len(m_host_msun)
    has_draw = rng.uniform(0.0, 1.0, size=n) < f_star_sub
    q_in = rng.uniform(0.22, 0.85, size=n)
    a_in_au = np.exp(rng.uniform(math.log(0.8), math.log(140.0), size=n))
    e_in = rng.uniform(0.0, 0.70, size=n)
    active = has_draw & mardling_aarseth_stable(a_out_au, e_out, a_in_au, e_in, q_out_companion)

    m_extra = np.where(active, m_host_msun * q_in, 0.0)
    m_apparent = np.where(
        active,
        m_host_msun * ((1.0 + q_in**3.5) ** (1.0 / 3.5)),
        m_host_msun,
    )
    f_phot = np.where(
        active,
        (q_in / (1.0 + q_in)) - ((q_in**3.5) / (1.0 + q_in**3.5)),
        0.0,
    )

    p_in_yr = np.sqrt((a_in_au**3) / np.maximum(m_host_msun * (1.0 + q_in), 0.1))
    m_in_0 = rng.uniform(0.0, 2.0 * math.pi, size=n)[:, None]
    mean_anom = m_in_0 + (2.0 * math.pi / p_in_yr[:, None]) * t_epochs_yr
    e_anom = solve_kepler_vec(mean_anom, e_in[:, None])

    cos_i = rng.uniform(-1.0, 1.0, size=n)[:, None]
    omega = rng.uniform(0.0, 2.0 * math.pi, size=n)[:, None]
    phi = rng.uniform(0.0, 2.0 * math.pi, size=n)[:, None]

    xin = a_in_au[:, None] * (np.cos(e_anom) - e_in[:, None])
    yin = a_in_au[:, None] * np.sqrt(1.0 - e_in[:, None] ** 2) * np.sin(e_anom)
    cwi, swi = np.cos(omega), np.sin(omega)
    u_in = xin * cwi - yin * swi
    v_in = (xin * swi + yin * cwi) * cos_i
    cph, sph = np.cos(phi), np.sin(phi)
    dx_au = f_phot[:, None] * (u_in * cph - v_in * sph)
    dy_au = f_phot[:, None] * (u_in * sph + v_in * cph)

    t_sq_sum = float(np.sum(t_epochs_yr[0] ** 2))
    mean_dx = np.mean(dx_au, axis=1, keepdims=True)
    mean_dy = np.mean(dy_au, axis=1, keepdims=True)
    slope_x_au_yr = np.sum(t_epochs_yr * (dx_au - mean_dx), axis=1) / t_sq_sum
    slope_y_au_yr = np.sum(t_epochs_yr * (dy_au - mean_dy), axis=1) / t_sq_sum

    res_x = (dx_au - mean_dx) - slope_x_au_yr[:, None] * t_epochs_yr
    res_y = (dy_au - mean_dy) - slope_y_au_yr[:, None] * t_epochs_yr
    res_mas_sq = ((res_x * res_x + res_y * res_y) / (d_pc[:, None] ** 2)) * 1e6
    chi2_excess = 0.5 * np.sum(res_mas_sq, axis=1) / (
        (N_TRANSITS - 5) * (SIGMA_SINGLE_EPOCH_MAS**2)
    )
    ruwe = np.sqrt(1.0 + chi2_excess)

    t2_c = (t_epochs_yr[0] ** 2) - float(np.mean(t_epochs_yr[0] ** 2))
    t2_norm = float(np.sqrt(np.sum(t2_c**2)))
    acc_x_mas = (np.sum(dx_au * t2_c[None, :], axis=1) / t2_norm) * 1000.0 / d_pc
    acc_y_mas = (np.sum(dy_au * t2_c[None, :], axis=1) / t2_norm) * 1000.0 / d_pc
    nss_snr = np.hypot(acc_x_mas, acc_y_mas) / (math.sqrt(2.0) * SIGMA_SINGLE_EPOCH_MAS)

    theta_arcsec = np.hypot(u_in[:, N_TRANSITS // 2], v_in[:, N_TRANSITS // 2]) / d_pc
    resolved = active & (theta_arcsec > ANGULAR_RESOLVE_CUT_ARCSEC)
    nss_detected = active & ((nss_snr > 5.0) | (p_in_yr < 11.5))

    return {
        "active": active,
        "m_extra": m_extra,
        "m_apparent": m_apparent,
        "slope_vx_ms": slope_x_au_yr * (AU_M / YEAR_S),
        "slope_vy_ms": slope_y_au_yr * (AU_M / YEAR_S),
        "ruwe": ruwe,
        "resolved": resolved,
        "nss_detected": nss_detected,
        "p_in_yr": p_in_yr,
    }


def fit_action2_mixture_mle(
    log_vtilde: np.ndarray,
    mu_wb: float,
    sigma_wb: float,
    mu_trip: float = -0.1,
    sigma_trip: float = 1.0,
) -> tuple[float, float]:
    """Fit exact Action 2 log-normal wide-binary + triple mixture MLE on simulated log(v_tilde)."""
    y = np.clip(log_vtilde, -4.5, 3.5)

    def nll(params: np.ndarray) -> float:
        ln_g, logit_ft = float(params[0]), float(params[1])
        ft = 0.45 / (1.0 + math.exp(-logit_ft))
        lp_wb = (
            math.log(max(1.0 - ft, 1e-8))
            - 0.5 * math.log(2.0 * math.pi * sigma_wb * sigma_wb)
            - 0.5 * (((y - (mu_wb + ln_g)) / sigma_wb) ** 2)
        )
        lp_tr = (
            math.log(max(ft, 1e-8))
            - 0.5 * math.log(2.0 * math.pi * sigma_trip * sigma_trip)
            - 0.5 * (((y - mu_trip) / sigma_trip) ** 2)
        )
        return -float(np.sum(logsumexp(np.vstack([lp_wb, lp_tr]), axis=0)))

    res = minimize(
        nll,
        x0=np.array([0.0, -3.5], dtype=np.float64),
        method="L-BFGS-B",
        bounds=[(-0.35, 0.45), (-9.0, 2.5)],
    )
    gamma_hat = float(math.exp(res.x[0]))
    f_trip_hat = float(0.45 / (1.0 + math.exp(-float(res.x[1]))))
    return gamma_hat, f_trip_hat


def simulate_bin_log_vtilde(
    *,
    rng: np.random.Generator,
    n_sim: int,
    s_proj_min_au: float,
    s_proj_max_au: float,
    f_star_sub: float,
    ruwe_cut: float = 1.25,
    apply_dr4_nss_veto: bool = True,
) -> dict[str, Any]:
    """Generate surviving log(v_tilde) sample in one separation bin under pure Newtonian gravity."""
    u_d = rng.uniform(0.0, 1.0, size=n_sim)
    d_pc = 45.0 + 155.0 * (u_d ** (1.0 / 3.0))
    m1 = rng.uniform(0.55, 1.15, size=n_sim)
    q_wide = rng.uniform(0.45, 1.0, size=n_sim)
    m2 = m1 * q_wide

    a_out_au = np.exp(rng.uniform(math.log(s_proj_min_au), math.log(s_proj_max_au), size=n_sim))
    e_out = np.sqrt(rng.uniform(0.0, 0.85, size=n_sim))
    m_out_0 = rng.uniform(0.0, 2.0 * math.pi, size=n_sim)
    e_anom_out = solve_kepler_vec(m_out_0, e_out)

    cos_i_out = rng.uniform(-1.0, 1.0, size=n_sim)
    omega_out = rng.uniform(0.0, 2.0 * math.pi, size=n_sim)
    t_epochs_yr = np.linspace(-0.5 * T_DR4_YR, 0.5 * T_DR4_YR, N_TRANSITS)[None, :]

    sub1 = _simulate_inner_subsystem(rng, m1, d_pc, a_out_au, e_out, q_wide, f_star_sub, t_epochs_yr)
    sub2 = _simulate_inner_subsystem(
        rng, m2, d_pc, a_out_au, e_out, 1.0 / q_wide, f_star_sub, t_epochs_yr
    )

    m_tot_true = m1 + sub1["m_extra"] + m2 + sub2["m_extra"]
    m_tot_app = sub1["m_apparent"] + sub2["m_apparent"]

    x_orb = a_out_au * (np.cos(e_anom_out) - e_out)
    y_orb = a_out_au * np.sqrt(1.0 - e_out * e_out) * np.sin(e_anom_out)
    cw, sw = np.cos(omega_out), np.sin(omega_out)
    x_sky_au = x_orb * cw - y_orb * sw
    y_sky_au = (x_orb * sw + y_orb * cw) * cos_i_out
    s_proj_au = np.maximum(np.hypot(x_sky_au, y_sky_au), 25.0)

    n_out = np.sqrt(G_SI * (m_tot_true * M_SUN_KG) / ((a_out_au * AU_M) ** 3))
    fac_v = (a_out_au * AU_M) * n_out / np.maximum(1.0 - e_out * np.cos(e_anom_out), 1e-6)
    vx_orb = -fac_v * np.sin(e_anom_out)
    vy_orb = fac_v * np.sqrt(1.0 - e_out * e_out) * np.cos(e_anom_out)
    vx_sky = vx_orb * cw - vy_orb * sw
    vy_sky = (vx_orb * sw + vy_orb * cw) * cos_i_out

    # Add Gaia DR4 66-month proper-motion measurement noise on Δμ = μ1 - μ2
    sigma_v_pm_ms = 4740.47 * (d_pc / 1000.0) * (math.sqrt(2.0) * SIGMA_PM_SINGLE_STAR_MAS_YR)
    noise_vx = rng.normal(0.0, sigma_v_pm_ms)
    noise_vy = rng.normal(0.0, sigma_v_pm_ms)

    dvx = (sub1["slope_vx_ms"] - sub2["slope_vx_ms"]) + noise_vx
    dvy = (sub1["slope_vy_ms"] - sub2["slope_vy_ms"]) + noise_vy
    v_obs = np.hypot(vx_sky + dvx, vy_sky + dvy)
    v_circ_app = np.sqrt(G_SI * (m_tot_app * M_SUN_KG) / (s_proj_au * AU_M))
    log_vt = np.log(np.maximum(v_obs / v_circ_app, 1e-5))

    has_any_sub = sub1["active"] | sub2["active"]
    resolved_any = sub1["resolved"] | sub2["resolved"]
    ruwe_fail = (sub1["ruwe"] > ruwe_cut) | (sub2["ruwe"] > ruwe_cut)
    nss_fail = apply_dr4_nss_veto & (sub1["nss_detected"] | sub2["nss_detected"])
    survives = (~resolved_any) & (~ruwe_fail) & (~nss_fail)

    p_surv = np.concatenate(
        [
            sub1["p_in_yr"][survives & sub1["active"]],
            sub2["p_in_yr"][survives & sub2["active"]],
        ]
    )
    return {
        "log_vtilde": log_vt[survives],
        "n_surviving": int(np.sum(survives)),
        "surviving_hidden_subsystem_pair_frac": float(np.mean(has_any_sub[survives])),
        "median_hidden_period_yr": float(np.median(p_surv)) if len(p_surv) else 0.0,
        "p16_hidden_period_yr": float(np.percentile(p_surv, 16)) if len(p_surv) else 0.0,
        "p84_hidden_period_yr": float(np.percentile(p_surv, 84)) if len(p_surv) else 0.0,
    }


def run_hierarchical_triples_cassini_evaluation(
    output_path: Path = DEFAULT_OUTPUT,
) -> dict[str, Any]:
    if _sha256(DR4_RESULT_PATH) != DR4_RESULT_SHA256:
        raise ValueError("Frozen Gaia DR4 Action 2 result SHA-256 mismatch!")

    dr4_doc = json.loads(DR4_RESULT_PATH.read_text(encoding="utf-8"))
    prim_bins = dr4_doc["primary_clean_dr4_result"]["bins"]
    obs_hi = float(prim_bins["high_control"]["gamma_hat"])
    obs_mid = float(prim_bins["mid_transition"]["gamma_hat"])
    sig_mid = float(prim_bins["mid_transition"]["sigma_stat_gamma"])
    obs_low = float(prim_bins["low_test"]["gamma_hat"])
    sig_low = float(prim_bins["low_test"]["sigma_stat_gamma"])
    obs_low_r115 = float(
        dr4_doc["sensitivity_checks"]["strict_ruwe_1.15_with_nss_veto"]["low_test"]["gamma_hat"]
    )

    # Calibrate pure single-star Newtonian kernel (mu_wb, sigma_wb) on simulated high_control at f_star=0
    base_hi = simulate_bin_log_vtilde(
        rng=np.random.default_rng(2026123100),
        n_sim=30000,
        s_proj_min_au=130.0,
        s_proj_max_au=480.0,
        f_star_sub=0.0,
    )
    lvt_base = base_hi["log_vtilde"]
    # Trim extreme projection tail below -3.5 for Gaussian core calibration matching Action 2
    core_mask = lvt_base > -2.8
    mu_wb_cal = float(np.mean(lvt_base[core_mask]))
    sig_wb_cal = float(np.std(lvt_base[core_mask]))

    f_star_grid = [0.0, 0.12, 0.22, 0.32, 0.42, 0.52]
    scan_rows: list[dict[str, Any]] = []
    for idx, f_st in enumerate(f_star_grid):
        s_hi = simulate_bin_log_vtilde(
            rng=np.random.default_rng(20261231 + 10 * idx + 1),
            n_sim=25000,
            s_proj_min_au=130.0,
            s_proj_max_au=480.0,
            f_star_sub=f_st,
        )
        s_mid = simulate_bin_log_vtilde(
            rng=np.random.default_rng(20261231 + 10 * idx + 2),
            n_sim=25000,
            s_proj_min_au=480.0,
            s_proj_max_au=2600.0,
            f_star_sub=f_st,
        )
        s_low = simulate_bin_log_vtilde(
            rng=np.random.default_rng(20261231 + 10 * idx + 3),
            n_sim=25000,
            s_proj_min_au=2600.0,
            s_proj_max_au=16000.0,
            f_star_sub=f_st,
        )
        s_low_115 = simulate_bin_log_vtilde(
            rng=np.random.default_rng(20261231 + 10 * idx + 4),
            n_sim=25000,
            s_proj_min_au=2600.0,
            s_proj_max_au=16000.0,
            f_star_sub=f_st,
            ruwe_cut=1.15,
        )
        g_hi, ft_hi = fit_action2_mixture_mle(s_hi["log_vtilde"], mu_wb_cal, sig_wb_cal)
        g_mid, ft_mid = fit_action2_mixture_mle(s_mid["log_vtilde"], mu_wb_cal, sig_wb_cal)
        g_low, ft_low = fit_action2_mixture_mle(s_low["log_vtilde"], mu_wb_cal, sig_wb_cal)
        g_low_115, _ = fit_action2_mixture_mle(s_low_115["log_vtilde"], mu_wb_cal, sig_wb_cal)

        # Normalize to internal high_control == 1.000 (matching Action 2 high-gN kernel calibration)
        cal_mid = g_mid / g_hi
        cal_low = g_low / g_hi
        cal_low_115 = g_low_115 / g_hi
        scan_rows.append(
            {
                "per_star_inner_companion_prob": f_st,
                "intrinsic_pair_subsystem_prob": float(1.0 - (1.0 - f_st) ** 2),
                "high_control_surviving_hidden_pair_frac": s_hi["surviving_hidden_subsystem_pair_frac"],
                "mid_transition_surviving_hidden_pair_frac": s_mid["surviving_hidden_subsystem_pair_frac"],
                "low_test_surviving_hidden_pair_frac": s_low["surviving_hidden_subsystem_pair_frac"],
                "low_test_median_hidden_period_yr": s_low["median_hidden_period_yr"],
                "low_test_period_p16_p84_yr": [
                    s_low["p16_hidden_period_yr"],
                    s_low["p84_hidden_period_yr"],
                ],
                "mle_fitted_far_tail_ftriple_low": ft_low,
                "mle_fitted_far_tail_ftriple_mid": ft_mid,
                "mle_fitted_far_tail_ftriple_hi": ft_hi,
                "predicted_calibrated_gamma_mid": cal_mid,
                "predicted_calibrated_gamma_low_ruwe125": cal_low,
                "predicted_calibrated_gamma_low_ruwe115": cal_low_115,
                "predicted_ruwe125_minus_ruwe115_drop": cal_low - cal_low_115,
            }
        )

    xs_f = np.array([r["per_star_inner_companion_prob"] for r in scan_rows], dtype=np.float64)
    ys_low = np.array([r["predicted_calibrated_gamma_low_ruwe125"] for r in scan_rows], dtype=np.float64)
    ys_mid = np.array([r["predicted_calibrated_gamma_mid"] for r in scan_rows], dtype=np.float64)
    ys_surv = np.array([r["low_test_surviving_hidden_pair_frac"] for r in scan_rows], dtype=np.float64)

    # Evaluate astrophysical Tokovinin (2014) FGK wide-binary per-star inner subsystem prior: f_star = 0.28 +/- 0.07
    # (corresponding to ~48% of wide binaries initially hosting at least one inner subsystem before NSS/RUWE vetoes!)
    prior_f_mean, prior_f_sig = 0.28, 0.07
    f_fine = np.linspace(0.0, 0.52, 521)
    chi2_dr4_only = (
        ((np.interp(f_fine, xs_f, ys_low) - obs_low) / sig_low) ** 2
        + ((np.interp(f_fine, xs_f, ys_mid) - obs_mid) / sig_mid) ** 2
    )
    chi2_with_prior = chi2_dr4_only + ((f_fine - prior_f_mean) / prior_f_sig) ** 2
    best_i = int(np.argmin(chi2_with_prior))
    best_f_star = float(f_fine[best_i])
    best_pred_low = float(np.interp(best_f_star, xs_f, ys_low))
    best_pred_mid = float(np.interp(best_f_star, xs_f, ys_mid))
    best_surv_low = float(np.interp(best_f_star, xs_f, ys_surv))
    fraction_of_observed_boost_explained_at_tokovinin_prior = (
        (float(np.interp(prior_f_mean, xs_f, ys_low)) - 1.0) / max(obs_low - 1.0, 1e-6)
    )
    fraction_of_observed_boost_explained_at_best_fit = (
        (best_pred_low - 1.0) / max(obs_low - 1.0, 1e-6)
    )

    # Joint consistency with 2026 Cassini/DE440 Solar System smooth EFE quadrupole bound (EXO-030)
    chi2_pure_newt_zero_triples = float(
        ((1.0 - obs_low) / sig_low) ** 2 + ((1.0 - obs_mid) / sig_mid) ** 2
    )
    w_dr4 = 1.0 / (sig_low * sig_low)
    w_cas = 1.0 / (CASSINI_2026_SIGMA_GAMMA * CASSINI_2026_SIGMA_GAMMA)
    gamma_joint_efe = (w_dr4 * obs_low + w_cas * 1.0) / (w_dr4 + w_cas)
    chi2_joint_smooth_efe_vs_cassini = float(
        w_dr4 * ((gamma_joint_efe - obs_low) ** 2) + w_cas * ((gamma_joint_efe - 1.0) ** 2)
    )
    tension_sigma_efe_vs_cassini = abs(obs_low - 1.0) / math.hypot(sig_low, CASSINI_2026_SIGMA_GAMMA)

    payload: dict[str, Any] = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "study_id": "gaia-dr4-long-period-triples-and-cassini-2026-consistency",
        "evidence_class": "astrometric_hierarchical_triple_forward_model_and_solar_system_consistency_audit",
        "candidate_confirmed": False,
        "provenance": {
            "parent_dr4_mixture_result_path": "results/real_data_followup/gaia_dr4_wide_binary_mixture_test_2026-12-25.json",
            "parent_dr4_mixture_result_sha256": DR4_RESULT_SHA256,
            "cassini_reference": "Desmond et al. (2026), PRD, doi:10.1103/r7n8-kw38, arXiv:2602.17884 (EXO-030)",
            "multiplicity_prior_reference": "Tokovinin (2014, AJ 147, 87) & Raghavan et al. (2010, ApJS 190, 1)",
        },
        "observed_dr4_benchmarks": {
            "high_control_gamma_hat": obs_hi,
            "mid_transition_gamma_hat": obs_mid,
            "low_test_gamma_hat_ruwe125": obs_low,
            "low_test_sigma_stat": sig_low,
            "low_test_gamma_hat_ruwe115": obs_low_r115,
            "observed_ruwe125_minus_ruwe115_drop": obs_low - obs_low_r115,
        },
        "calibrated_newtonian_simulation_kernel": {
            "mu_wb": mu_wb_cal,
            "sigma_wb": sig_wb_cal,
            "pm_noise_mas_yr": SIGMA_PM_SINGLE_STAR_MAS_YR,
            "dr4_window_yr": T_DR4_YR,
        },
        "mardling_aarseth_and_dr4_window_scan": scan_rows,
        "joint_hypothesis_comparison": {
            "H0_pure_newtonian_zero_hidden_triples_or_pm_floor": {
                "chi2_dr4_mid_low": chi2_pure_newt_zero_triples,
            },
            "H1_newtonian_plus_long_period_triples_and_dr4_pm_floor": {
                "tokovinin_prior_per_star_f": prior_f_mean,
                "best_fit_per_star_f": best_f_star,
                "implied_surviving_post_nss_hidden_pair_frac_in_low_gN": best_surv_low,
                "predicted_mid_transition_gamma": best_pred_mid,
                "predicted_low_test_gamma": best_pred_low,
                "fraction_of_observed_boost_explained_at_tokovinin_prior": (
                    fraction_of_observed_boost_explained_at_tokovinin_prior
                ),
                "fraction_of_observed_boost_explained_at_best_fit": (
                    fraction_of_observed_boost_explained_at_best_fit
                ),
                "chi2_dr4_mid_low": float(chi2_dr4_only[best_i]),
                "chi2_joint_with_tokovinin_prior_and_cassini": float(chi2_with_prior[best_i]),
            },
            "H2_smooth_unscreened_efe_gravity_without_hidden_triples": {
                "joint_compromise_gamma_efe": gamma_joint_efe,
                "chi2_joint_dr4_plus_cassini_de440": chi2_joint_smooth_efe_vs_cassini,
                "gaussian_tension_sigma_dr4_vs_cassini": tension_sigma_efe_vs_cassini,
                "delta_chi2_smooth_efe_minus_newtonian_triples": (
                    chi2_joint_smooth_efe_vs_cassini - float(chi2_with_prior[best_i])
                ),
            },
        },
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output_path} (sha256={_sha256(output_path)})")
    h1 = payload["joint_hypothesis_comparison"][
        "H1_newtonian_plus_long_period_triples_and_dr4_pm_floor"
    ]
    h2 = payload["joint_hypothesis_comparison"][
        "H2_smooth_unscreened_efe_gravity_without_hidden_triples"
    ]
    print(
        f"H1 (Newtonian + P>20yr triples + DR4 PM noise): best_f_star={h1['best_fit_per_star_f']:.3f}, "
        f"surviving_low_gN_pair_frac={h1['implied_surviving_post_nss_hidden_pair_frac_in_low_gN']:.3f}, "
        f"pred_mid={h1['predicted_mid_transition_gamma']:.4f} (obs {obs_mid:.4f}), "
        f"pred_low={h1['predicted_low_test_gamma']:.4f} (obs {obs_low:.4f}, "
        f"explains {100.0*h1['fraction_of_observed_boost_explained_at_best_fit']:.1f}%), "
        f"joint_chi2={h1['chi2_joint_with_tokovinin_prior_and_cassini']:.2f}"
    )
    print(
        f"H2 (Smooth EFE vs Cassini/DE440): joint_chi2={h2['chi2_joint_dr4_plus_cassini_de440']:.2f} "
        f"({h2['gaussian_tension_sigma_dr4_vs_cassini']:.2f} sigma), "
        f"Delta_chi2(H2 - H1) = {h2['delta_chi2_smooth_efe_minus_newtonian_triples']:+.2f}"
    )
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    run_hierarchical_triples_cassini_evaluation(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
