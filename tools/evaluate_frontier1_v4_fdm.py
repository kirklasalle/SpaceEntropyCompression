"""EMRF Frontier 1 v4 (Stage 4): Candidate-A/B-agnostic multi-scale FDM & GfE audit.

Evaluates ultra-light wave / Fuzzy Dark Matter (FDM) quantum-pressure linear
perturbations across both pure (f_psi = 1.0, 23 masses in [1e-28, 1e-18] eV)
and mixed (f_psi in [0.01, 1.00]) dark-matter sectors on the frozen Stage 2
flat-LCDM background, testing against:
  - Stage 3 LSS growth & lensing stack (N = 9; c_eff^2 <= 1.0e-6 at k=0.10 h/Mpc)
  - Lyman-alpha forest lower bound (Rogers & Peiris 2021, arXiv:2007.12705)
  - Ultra-faint dwarf dynamical heating (Dalal & Kravtsov 2022, arXiv:2203.05750)
  - Dwarf soliton core-cusp target window (Schive et al. 2014, arXiv:1407.7762)
  - DESI DR1 EFTofLSS ULA subcomponent reference (Verdiani et al. 2026, arXiv:2607.11876)

Also records the honest theoretical readiness audit for Bianconi's Gravity from
Entropy (GfE / LambdaGfE, arXiv:2408.14391, 2510.22545, 2610.34496) without
fabricating an ad-hoc H(z) closure.

Strictly agnostic of Candidates A and B:
  candidate_a_b_agnostic = True
  candidate_confirmed    = False
"""

from __future__ import annotations

import argparse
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
from tools.evaluate_frontier1_v2_stage2 import C_KMS  # noqa: E402
from tools.evaluate_frontier1_v3_stage3 import (  # noqa: E402
    A_INIT,
    SIGMA8_CMB_SPA,
    X_INIT,
    _extract_growth_metrics,
    _make_m0_bg,
    solve_single_fluid_growth,
)

DEFAULT_PREREG = (
    ROOT / "research" / "preregistrations" / "frontier1_v4_fdm_wave_dark_matter.json"
)
DEFAULT_OUTPUT = (
    ROOT
    / "results"
    / "real_data_followup"
    / "frontier1_v4_fdm_wave_dark_matter_2026-12-31.json"
)

# Exact CODATA / IAU conversion constants
MPC_M = 3.085677581491367e22
HBAR_EV_S = 6.582119569e-16
HBAR_C_EV_MPC = 1.973269804e-7 / MPC_M  # eV * Mpc


def _h0_in_ev(H0_kms_mpc: float) -> float:
    return (H0_kms_mpc * 1.0e3 / MPC_M) * HBAR_EV_S


def fdm_sound_speed_sq(k_phys_Mpc: float, m_ev: float, a: float) -> float:
    """Exact linear quantum-pressure sound speed squared c_{s,FDM}^2(k, a)."""
    kappa = (HBAR_C_EV_MPC * k_phys_Mpc) / (2.0 * m_ev * a)
    k2 = kappa * kappa
    return k2 / (1.0 + k2)


def fdm_jeans_k_h_mpc(m_ev: float, a: float, bg_fn, H0_kms_mpc: float) -> float:
    """Comoving Jeans wavenumber k_J(a) in h/Mpc (Hu, Barkana & Gruzinov 2000; Marsh 2016)."""
    b = bg_fn(math.log(a))
    h = H0_kms_mpc / 100.0
    h_ev = _h0_in_ev(H0_kms_mpc) * b["E"]
    om_m = max(b["Om_m_cluster"], 1e-12)
    k_mpc = ((6.0 * om_m) ** 0.25) * a * math.sqrt(m_ev * h_ev) / HBAR_C_EV_MPC
    return k_mpc / h


def hbg_transfer_raw(k_phys_Mpc: float, m_ev: float) -> float:
    """Hu, Barkana & Gruzinov (2000, astro-ph/0003365, Eqs. 8-9) transfer function."""
    m22 = m_ev / 1.0e-22
    k_j_eq = 9.0 * math.sqrt(m22)  # Mpc^-1
    x_j = 1.61 * (m22 ** (1.0 / 18.0)) * (k_phys_Mpc / k_j_eq)
    if x_j > 10.0:
        return 0.0
    return math.cos(x_j ** 3) / (1.0 + x_j ** 8)


def hbg_transfer_magnitude(k_phys_Mpc: float, m_ev: float) -> float:
    """Non-negative amplitude envelope |T_HBG(k; m_psi)| preserving exact T_HBG^2."""
    return abs(hbg_transfer_raw(k_phys_Mpc, m_ev))


def soliton_core_radius_kpc(m_ev: float, halo_mass_msun: float) -> float:
    """Schive et al. (2014, arXiv:1407.7762) FDM soliton core radius r_c in kpc."""
    return 1.6 * ((m_ev / 1.0e-22) ** -1.0) * ((halo_mass_msun / 1.0e9) ** (-1.0 / 3.0))


def solve_fdm_mixed_perturbations(
    bg_fn,
    H0: float,
    m_ev: float,
    f_psi: float,
    k_h_Mpc: float,
    *,
    apply_hbg_ic: bool = True,
    force_exact_ode: bool = False,
) -> dict[str, Any]:
    """3-fluid (baryon + cold DM + wave DM) linear perturbation solver on frozen LCDM bg."""
    h = H0 / 100.0
    k_phys = k_h_Mpc * h  # Mpc^-1
    k_over_H0 = k_phys * C_KMS / H0

    b_init = bg_fn(X_INIT)
    cs0 = math.sqrt(fdm_sound_speed_sq(k_phys, m_ev, b_init["a"]))
    om_osc_0 = (k_over_H0 / (b_init["a"] * b_init["E"])) * cs0
    kj_now = fdm_jeans_k_h_mpc(m_ev, 1.0, bg_fn, H0)

    t_ic = hbg_transfer_magnitude(k_phys, m_ev) if (apply_hbg_ic and f_psi > 0.0) else 1.0
    use_wkb = (not force_exact_ode) and (f_psi > 0.0) and (k_h_Mpc > 3.0 * kj_now) and (om_osc_0 > 40.0)

    if use_wkb:
        # Cycle-averaged WKB limit: deeply sub-Jeans wave DM oscillates rapidly around <delta_psi> = 0
        def rhs_wkb(x: float, y: np.ndarray) -> list[float]:
            db, tb, dc, tc = (float(y[i]) for i in range(4))
            b = bg_fn(x)
            Om_b = b["Om_b"]
            Om_c = b["Om_c"]
            Om_nu = max(b["Om_m_cluster"] - Om_b - Om_c, 0.0)
            grav = 1.5 * (Om_b * db + Om_c * (1.0 - f_psi) * dc + Om_nu * (1.0 - f_psi) * dc)
            fric = 2.0 + b["dlnH"]
            return [-tb, -fric * tb - grav, -tc, -fric * tc - grav]

        sol = solve_ivp(
            rhs_wkb,
            (X_INIT, 0.0),
            [A_INIT, -A_INIT, A_INIT, -A_INIT],
            method="DOP853",
            rtol=1e-9,
            atol=1e-11,
            dense_output=True,
        )
        if not sol.success:
            raise RuntimeError(f"FDM WKB ODE failed (m={m_ev}, f={f_psi}, k={k_h_Mpc}): {sol.message}")

        def dm_at_wkb(x: float) -> float:
            db, _, dc, _ = sol.sol(x)
            b = bg_fn(x)
            Om_b = b["Om_b"]
            Om_c = b["Om_c"]
            return float((Om_b * db + Om_c * (1.0 - f_psi) * dc) / max(Om_b + Om_c, 1e-12))

        return {
            "sol": sol,
            "dm_at": dm_at_wkb,
            "dm_0": dm_at_wkb(0.0),
            "solver_branch": "wkb_suppressed",
            "omega_osc_init": float(om_osc_0),
            "k_jeans_z0_h_Mpc": float(kj_now),
            "t_hbg_ic": float(t_ic),
        }

    # Exact 3-fluid DOP853 integration
    def rhs(x: float, y: np.ndarray) -> list[float]:
        db, tb, dc, tc, dp, tp = (float(y[i]) for i in range(6))
        b = bg_fn(x)
        a = b["a"]
        Om_b = b["Om_b"]
        Om_c = b["Om_c"]
        Om_nu = max(b["Om_m_cluster"] - Om_b - Om_c, 0.0)
        Om_cold = Om_c * (1.0 - f_psi)
        Om_psi = Om_c * f_psi
        dm_c_tot = (1.0 - f_psi) * dc + f_psi * dp
        grav = 1.5 * (Om_b * db + Om_cold * dc + Om_psi * dp + Om_nu * dm_c_tot)
        fric = 2.0 + b["dlnH"]
        cs2 = fdm_sound_speed_sq(k_phys, m_ev, a)
        k_term = ((k_over_H0 / (a * b["E"])) ** 2) * cs2 * dp
        return [
            -tb,
            -fric * tb - grav,
            -tc,
            -fric * tc - grav,
            -tp,
            -fric * tp + k_term - grav,
        ]

    # When f_psi == 0.0, keep dp initialized cleanly so it tracks cold DM passively
    dp0 = A_INIT * t_ic if f_psi > 0.0 else A_INIT
    sol = solve_ivp(
        rhs,
        (X_INIT, 0.0),
        [A_INIT, -A_INIT, A_INIT, -A_INIT, dp0, -dp0],
        method="DOP853",
        rtol=1e-9,
        atol=1e-11,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(f"FDM 3-fluid ODE failed (m={m_ev}, f={f_psi}, k={k_h_Mpc}): {sol.message}")

    def dm_at_exact(x: float) -> float:
        db, _, dc, _, dp, _ = sol.sol(x)
        b = bg_fn(x)
        Om_b = b["Om_b"]
        Om_c = b["Om_c"]
        return float((Om_b * db + Om_c * ((1.0 - f_psi) * dc + f_psi * dp)) / max(Om_b + Om_c, 1e-12))

    return {
        "sol": sol,
        "dm_at": dm_at_exact,
        "dm_0": dm_at_exact(0.0),
        "solver_branch": "exact_ode",
        "omega_osc_init": float(om_osc_0),
        "k_jeans_z0_h_Mpc": float(kj_now),
        "t_hbg_ic": float(t_ic),
    }


def _find_hbg_half_mode_mpc(m_ev: float) -> float:
    """Solve canonical HBG power half-mode T_HBG(k_1/2; m_ev)^2 = 0.5 via bisection."""
    target = 1.0 / math.sqrt(2.0)
    lo, hi = 1.0e-4, 5.0e4 * math.sqrt(m_ev / 1.0e-22)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if hbg_transfer_raw(mid, m_ev) > target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def verify_synthetic_v4() -> dict[str, Any]:
    """Synthetic physics & numerical parity gates (zero observational fitting)."""
    H0, omb, omc = 68.28048942413167, 0.022355612540187714, 0.11741620577405432
    h = H0 / 100.0
    bg0 = _make_m0_bg(H0, omb, omc)
    sol0 = solve_single_fluid_growth(bg0)
    d0 = float(sol0.sol(0.0)[0])

    # 1. Pure CDM limits: f_psi = 0 and heavy mass m_psi = 1e-10 eV
    r_f0 = solve_fdm_mixed_perturbations(bg0, H0, 1.0e-22, 0.0, 0.10)
    err_f0 = abs(r_f0["dm_0"] - d0) / d0
    r_heavy = solve_fdm_mixed_perturbations(bg0, H0, 1.0e-10, 1.0, 0.10)
    err_heavy = abs(r_heavy["dm_0"] - d0) / d0

    # 2. Analytic Jeans wavenumber at m = 1e-22 eV (expected ~69 Mpc^-1)
    kj_22_mpc = fdm_jeans_k_h_mpc(1.0e-22, 1.0, bg0, H0) * h
    kj_ok = 65.0 < kj_22_mpc < 75.0

    # 3. HBG half-mode wavenumber at m = 1e-22 eV (expected ~4.5 Mpc^-1)
    k_half_22 = _find_hbg_half_mode_mpc(1.0e-22)
    k_half_rel = abs(k_half_22 - 4.5) / 4.5
    k_half_ok = k_half_rel < 0.05

    # 4. Exact ODE vs WKB continuity at k = 3.0 * k_J(z=0) (no HBG IC to isolate late ODE)
    m_test = 1.0e-27
    kj_test = fdm_jeans_k_h_mpc(m_test, 1.0, bg0, H0)
    k_match = 3.05 * kj_test
    r_exact = solve_fdm_mixed_perturbations(bg0, H0, m_test, 1.0, k_match, apply_hbg_ic=False, force_exact_ode=True)
    r_wkb = solve_fdm_mixed_perturbations(bg0, H0, m_test, 1.0, k_match, apply_hbg_ic=False, force_exact_ode=False)
    rp_exact = (r_exact["dm_0"] / d0) ** 2
    rp_wkb = (r_wkb["dm_0"] / d0) ** 2
    wkb_cont_ok = (rp_exact < 1.0e-3) and (rp_wkb < 1.0e-3)

    # 5. Monotonicity of R_P(0.10) with mass m_psi and with cold fraction (1 - f_psi)
    rp_mass = [
        (solve_fdm_mixed_perturbations(bg0, H0, m, 1.0, 0.10)["dm_0"] / d0) ** 2
        for m in [1.0e-28, 1.0e-27, 1.0e-26, 1.0e-25, 1.0e-22]
    ]
    mono_mass_ok = all(rp_mass[i] <= rp_mass[i + 1] + 1.0e-9 for i in range(len(rp_mass) - 1))

    rp_frac = [
        (solve_fdm_mixed_perturbations(bg0, H0, 1.0e-27, fp, 0.10)["dm_0"] / d0) ** 2
        for fp in [1.0, 0.5, 0.25, 0.10, 0.01, 0.0]
    ]
    mono_frac_ok = all(rp_frac[i] <= rp_frac[i + 1] + 1.0e-9 for i in range(len(rp_frac) - 1))

    all_passed = bool(
        err_f0 < 1.0e-9
        and err_heavy < 1.0e-9
        and kj_ok
        and k_half_ok
        and wkb_cont_ok
        and mono_mass_ok
        and mono_frac_ok
    )
    return {
        "all_passed": all_passed,
        "checks": {
            "cdm_limit_f0_rel_err": float(err_f0),
            "cdm_limit_m1e10_rel_err": float(err_heavy),
            "k_jeans_m1e22_z0_Mpc_inv": float(kj_22_mpc),
            "k_jeans_m1e22_ok": bool(kj_ok),
            "hbg_half_mode_m1e22_Mpc_inv": float(k_half_22),
            "hbg_half_mode_rel_err_vs_4p5": float(k_half_rel),
            "hbg_half_mode_ok": bool(k_half_ok),
            "wkb_continuity_k_h_Mpc": float(k_match),
            "wkb_continuity_rp_exact": float(rp_exact),
            "wkb_continuity_rp_wkb": float(rp_wkb),
            "wkb_continuity_ok": bool(wkb_cont_ok),
            "monotonic_in_mass_rp_010": [float(v) for v in rp_mass],
            "monotonic_in_mass_ok": bool(mono_mass_ok),
            "monotonic_in_cold_fraction_rp_010": [float(v) for v in rp_frac],
            "monotonic_in_cold_fraction_ok": bool(mono_frac_ok),
        },
        "candidate_a_b_agnostic": True,
        "candidate_confirmed": False,
    }


def run_v4(prereg_path: Path, output_path: Path) -> dict[str, Any]:
    t0 = time.perf_counter()
    prereg = json.loads(prereg_path.read_text(encoding="utf-8"))
    prereg_sha = sha256_file(prereg_path)

    s2_cfg = prereg["frozen_stage2_background_source"]
    s2_path = ROOT / s2_cfg["logical_path"]
    s2_sha = sha256_file(s2_path)
    if s2_sha != s2_cfg["sha256"]:
        raise ValueError(f"Stage 2 SHA-256 mismatch: expected {s2_cfg['sha256']}, got {s2_sha}")

    s3_cfg = prereg["frozen_stage3_perturbation_source"]
    s3_path = ROOT / s3_cfg["logical_path"]
    s3_sha = sha256_file(s3_path)
    if s3_sha != s3_cfg["sha256"]:
        raise ValueError(f"Stage 3 SHA-256 mismatch: expected {s3_cfg['sha256']}, got {s3_sha}")

    s2_doc = json.loads(s2_path.read_text(encoding="utf-8"))
    s3_doc = json.loads(s3_path.read_text(encoding="utf-8"))
    p0 = s2_doc["primary_joint_fit_desi_pantheon_cmb"]["models"]["M0_flat_lcdm"]["params"]
    H0, omb, omc = float(p0["H0"]), float(p0["omb"]), float(p0["omc"])
    h = H0 / 100.0
    s3_ceff2_max = float(s3_doc["m4_effective_sound_speed_scan"]["c_eff2_max_passing_k010"])

    syn = verify_synthetic_v4()
    if not syn["all_passed"]:
        raise RuntimeError(f"Frontier 1 v4 synthetic verification failed: {syn}")

    bg0 = _make_m0_bg(H0, omb, omc)
    sol0 = solve_single_fluid_growth(bg0)
    d_m0_0 = float(sol0.sol(0.0)[0])
    d_m0_15 = float(sol0.sol(-math.log1p(1.5))[0])
    om_m_0 = float(bg0(0.0)["Om_m_0"])
    m0_metrics = _extract_growth_metrics(lambda x: float(sol0.sol(x)[0]), d_m0_0, om_m_0, prereg)
    chi2_m0 = float(m0_metrics["chi2_growth_total"])

    k_grid = [float(k) for k in prereg["model_grids"]["k_h_Mpc_grid"]]
    mass_grid = [float(m) for m in prereg["model_grids"]["pure_fdm_mass_grid_eV"]]
    lya_bound = float(prereg["published_growth_and_clustering_benchmarks"]["lyman_alpha_forest_bound"]["m_psi_lower_bound_95_eV"])
    ufd_bound = float(prereg["published_growth_and_clustering_benchmarks"]["ufd_dynamical_heating_bound"]["m_psi_lower_bound_eV"])
    core_cfg = prereg["published_growth_and_clustering_benchmarks"]["dwarf_soliton_core_window"]
    rc_min = float(core_cfg["r_c_min_kpc"])
    rc_max = float(core_cfg["r_c_max_kpc"])
    ref_mh = float(core_cfg["reference_halo_mass_msun"])
    void_cfg = prereg["published_growth_and_clustering_benchmarks"]["void_and_modified_gravity_checks"]["desi_quasar_void_act_dr6_lensing"]

    # 1. Pure 100% FDM multi-scale scan (23 masses)
    pure_rows: list[dict[str, Any]] = []
    for m_ev in mass_grid:
        rp_by_k: dict[str, float] = {}
        rp_late_ode_by_k: dict[str, float] = {}
        branches_by_k: dict[str, str] = {}
        r_010: dict[str, Any] | None = None
        for k in k_grid:
            res_full = solve_fdm_mixed_perturbations(bg0, H0, m_ev, 1.0, k, apply_hbg_ic=True)
            res_late = solve_fdm_mixed_perturbations(bg0, H0, m_ev, 1.0, k, apply_hbg_ic=False)
            key = f"{k:.2f}"
            rp_by_k[key] = float((res_full["dm_0"] / d_m0_0) ** 2)
            rp_late_ode_by_k[key] = float((res_late["dm_0"] / d_m0_0) ** 2)
            branches_by_k[key] = str(res_full["solver_branch"])
            if abs(k - 0.10) < 1e-9:
                r_010 = res_full

        assert r_010 is not None
        met = _extract_growth_metrics(r_010["dm_at"], d_m0_0, om_m_0, prereg)
        dchi2 = float(met["chi2_growth_total"] - chi2_m0)
        void_ratio = float(r_010["dm_at"](-math.log1p(1.5)) / d_m0_15)
        void_pull = float((void_ratio - float(void_cfg["value"])) / float(void_cfg["sigma"]))

        cs2_z0 = float(fdm_sound_speed_sq(0.10 * h, m_ev, 1.0))
        cs2_z99 = float(fdm_sound_speed_sq(0.10 * h, m_ev, A_INIT))
        kj_z0 = float(fdm_jeans_k_h_mpc(m_ev, 1.0, bg0, H0))
        rc_dwarf = float(soliton_core_radius_kpc(m_ev, ref_mh))
        rc_mw = float(soliton_core_radius_kpc(m_ev, 1.0e12))
        rp_010 = rp_by_k["0.10"]

        stage3_lss_pass = bool(dchi2 <= 4.0 and 0.50 <= rp_010 <= 2.00 and cs2_z0 <= s3_ceff2_max)
        stage3_lss_falsified = bool(dchi2 > 9.0 or rp_010 < 0.50)
        lya_pass = bool(m_ev >= lya_bound)
        ufd_pass = bool(m_ev >= ufd_bound)
        core_match = bool(rc_min <= rc_dwarf <= rc_max)

        if stage3_lss_falsified:
            verdict = "falsified_stage3_lss"
        elif not stage3_lss_pass:
            verdict = "tension_stage3_lss"
        elif not lya_pass:
            verdict = "passes_lss_falsified_lyman_alpha"
        elif not ufd_pass:
            verdict = "passes_lss_and_lyman_alpha_tension_ufd"
        else:
            verdict = "passes_all_bounds_cdm_like_no_dwarf_core"

        pure_rows.append(
            {
                "m_psi_eV": m_ev,
                "log10_m_psi_eV": float(math.log10(m_ev)),
                "k_jeans_z0_h_Mpc": kj_z0,
                "c_s2_k010_z0": cs2_z0,
                "c_s2_k010_z99": cs2_z99,
                "t_hbg_k010": float(hbg_transfer_magnitude(0.10 * h, m_ev)),
                "t_hbg_k500": float(hbg_transfer_magnitude(5.00 * h, m_ev)),
                "R_P_by_k_h_Mpc": rp_by_k,
                "R_P_late_ode_no_hbg_by_k_h_Mpc": rp_late_ode_by_k,
                "solver_branch_by_k": branches_by_k,
                "sigma8_0": float(met["sigma8_0"]),
                "S8": float(met["S8"]),
                "sigma8_omegam_025": float(met["sigma8_omegam_025"]),
                "chi2_eboss": float(met["chi2_eboss"]),
                "chi2_lensing_fs": float(met["chi2_lensing_fs"]),
                "chi2_growth_total": float(met["chi2_growth_total"]),
                "delta_chi2_growth_vs_m0": dchi2,
                "void_lensing_ratio_z15": void_ratio,
                "void_lensing_pull_sigma": void_pull,
                "r_c_dwarf_1e9_kpc": rc_dwarf,
                "r_c_mw_1e12_kpc": rc_mw,
                "stage3_lss_pass": stage3_lss_pass,
                "stage3_lss_falsified": stage3_lss_falsified,
                "lyman_alpha_pass": lya_pass,
                "ufd_heating_pass": ufd_pass,
                "soliton_core_window_match": core_match,
                "verdict": verdict,
            }
        )

    # Extract summary bounds for pure FDM
    passing_lss_masses = [r["m_psi_eV"] for r in pure_rows if r["stage3_lss_pass"]]
    m_min_stage3_lss = min(passing_lss_masses) if passing_lss_masses else float("inf")
    n_solve_all = sum(
        1
        for r in pure_rows
        if r["stage3_lss_pass"]
        and r["lyman_alpha_pass"]
        and r["ufd_heating_pass"]
        and r["soliton_core_window_match"]
    )
    n_solve_lss_lya = sum(
        1
        for r in pure_rows
        if r["stage3_lss_pass"]
        and r["lyman_alpha_pass"]
        and r["soliton_core_window_match"]
    )
    core_window_masses = [r["m_psi_eV"] for r in pure_rows if r["soliton_core_window_match"]]
    core_r_c_at_lya = float(soliton_core_radius_kpc(lya_bound, ref_mh))
    core_r_c_at_ufd = float(soliton_core_radius_kpc(ufd_bound, ref_mh))

    # 2. Mixed dark matter (m_psi, f_psi) 2-D grid
    f_vals = [float(v) for v in prereg["model_grids"]["mixed_fdm_grid"]["f_psi_values"]]
    m_mix_vals = [float(v) for v in prereg["model_grids"]["mixed_fdm_grid"]["m_psi_eV_values"]]
    mixed_rows: list[dict[str, Any]] = []
    f_max_by_mass: list[dict[str, Any]] = []
    for m_ev in m_mix_vals:
        f_passing: list[float] = []
        for f_psi in f_vals:
            res = solve_fdm_mixed_perturbations(bg0, H0, m_ev, f_psi, 0.10, apply_hbg_ic=True)
            rp_010 = float((res["dm_0"] / d_m0_0) ** 2)
            met = _extract_growth_metrics(res["dm_at"], d_m0_0, om_m_0, prereg)
            dchi2 = float(met["chi2_growth_total"] - chi2_m0)
            passes = bool(dchi2 <= 4.0 and 0.50 <= rp_010 <= 2.00)
            if passes:
                f_passing.append(f_psi)
            mixed_rows.append(
                {
                    "m_psi_eV": m_ev,
                    "log10_m_psi_eV": float(math.log10(m_ev)),
                    "f_psi": f_psi,
                    "R_P_k010": rp_010,
                    "sigma8_0": float(met["sigma8_0"]),
                    "S8": float(met["S8"]),
                    "delta_chi2_growth_vs_m0": dchi2,
                    "passes_stage3_lss_gate": passes,
                    "solver_branch": str(res["solver_branch"]),
                }
            )
        f_max_by_mass.append(
            {
                "m_psi_eV": m_ev,
                "log10_m_psi_eV": float(math.log10(m_ev)),
                "f_psi_max_passing_stage3_lss": max(f_passing) if f_passing else 0.0,
            }
        )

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
            "stage3_perturbation_path": s3_cfg["logical_path"],
            "stage3_perturbation_sha256": s3_sha,
        },
        "baseline_m0_flat_lcdm": {
            "H0": H0,
            "omb": omb,
            "omc": omc,
            "Omega_m_0": om_m_0,
            "sigma8_0": float(m0_metrics["sigma8_0"]),
            "S8": float(m0_metrics["S8"]),
            "chi2_growth_total": chi2_m0,
            "stage3_c_eff2_max_passing_k010": s3_ceff2_max,
        },
        "synthetic_verification": syn,
        "pure_fdm_summary": {
            "n_masses_tested": len(pure_rows),
            "m_psi_min_passing_stage3_lss_eV": float(m_min_stage3_lss),
            "lyman_alpha_lower_bound_eV": lya_bound,
            "ufd_heating_lower_bound_eV": ufd_bound,
            "dwarf_core_window_matching_masses_eV": core_window_masses,
            "r_c_dwarf_at_lyman_alpha_bound_kpc": core_r_c_at_lya,
            "r_c_dwarf_at_ufd_bound_kpc": core_r_c_at_ufd,
            "n_pure_fdm_solving_cores_and_lss_and_lya": n_solve_lss_lya,
            "n_pure_fdm_solving_cores_and_passing_all_bounds": n_solve_all,
            "fdm_catch_22_confirmed": bool(n_solve_all == 0 and n_solve_lss_lya == 0),
        },
        "pure_fdm_scan": pure_rows,
        "mixed_fdm_grid": {
            "f_psi_max_passing_by_mass": f_max_by_mass,
            "rows": mixed_rows,
            "desi_dr1_eftoflss_ula_reference": prereg["published_growth_and_clustering_benchmarks"]["desi_dr1_eftoflss_ula_reference"],
        },
        "bianconi_gfe_theoretical_readiness_audit": prereg["bianconi_gfe_theoretical_readiness_audit"],
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return result


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Candidate-A/B-agnostic EMRF Frontier 1 v4 (Stage 4) multi-scale FDM & GfE readiness audit."
    )
    p.add_argument("--preregistration", type=Path, default=DEFAULT_PREREG)
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    p.add_argument("--verify-synthetic", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.verify_synthetic:
        syn = verify_synthetic_v4()
        print(json.dumps(syn, indent=2))
        return 0 if syn["all_passed"] else 1
    if args.dry_run:
        prereg = json.loads(args.preregistration.read_text(encoding="utf-8"))
        s2_sha = sha256_file(ROOT / prereg["frozen_stage2_background_source"]["logical_path"])
        s3_sha = sha256_file(ROOT / prereg["frozen_stage3_perturbation_source"]["logical_path"])
        if s2_sha != prereg["frozen_stage2_background_source"]["sha256"]:
            raise ValueError("Stage 2 SHA-256 mismatch")
        if s3_sha != prereg["frozen_stage3_perturbation_source"]["sha256"]:
            raise ValueError("Stage 3 SHA-256 mismatch")
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "preregistration_sha256": sha256_file(args.preregistration),
                    "stage2_sha256_verified": True,
                    "stage3_sha256_verified": True,
                    "candidate_a_b_agnostic": True,
                    "candidate_confirmed": False,
                },
                indent=2,
            )
        )
        return 0
    res = run_v4(args.preregistration, args.output)
    print(
        json.dumps(
            {
                "saved": str(args.output),
                "elapsed_seconds": res["elapsed_seconds"],
                "pure_fdm_summary": res["pure_fdm_summary"],
                "f_psi_max_passing_by_mass": res["mixed_fdm_grid"]["f_psi_max_passing_by_mass"],
                "bianconi_gfe_status": res["bianconi_gfe_theoretical_readiness_audit"]["status"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
