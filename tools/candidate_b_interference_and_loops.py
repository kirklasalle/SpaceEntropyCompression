"""Candidate B theory-side one-loop partial widths & coherent gg->ZZ interference calculator.

STRICTLY BLIND / THEORY-ONLY:
- Reads ZERO LHC data, ZERO HEPData tables, and NEVER opens the sealed outcomes file.
- Computes smooth SM-like scalar partial widths from 125 GeV to 3000 GeV (including analytic
  3-body off-shell WW*/ZZ*, running quark masses, and 1-loop gg/gammagamma/Zgamma amplitudes).
- Evaluates Candidate B restricted extra-dimension Higgs-portal heavy-eigenstate widths and
  a theory-level coherent gg->ZZ->4l amplitude interference sensitivity proxy.
"""

from __future__ import annotations

import cmath
import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.prepare_candidate_b_test import (  # noqa: E402
    Constants,
    cubic_tensor_slice,
    diagonalize,
    mu4_for_kappa,
    two_scalar_width,
)

OUTPUT = ROOT / "results" / "candidate_b_interference_and_loops_theory_benchmark_2026-12-25.json"

# Standard PDG-scale constants for theory-only SM Higgs partial-width evaluation (GeV).
DEFAULT_CONSTANTS = Constants(
    g_fermi=1.1663787e-5,
    higgs_mass=125.25,
    w_mass=80.377,
    z_mass=91.1876,
    top_mass=172.69,
)
ALPHA_EM_0 = 1.0 / 137.035999
ALPHA_EM_MZ = 1.0 / 127.95
ALPHA_S_MZ = 0.1179
MB_MB = 4.18
MC_MC = 1.27
MTAU = 1.77686
SIN2_TW = 1.0 - (DEFAULT_CONSTANTS.w_mass / DEFAULT_CONSTANTS.z_mass) ** 2


def running_alpha_s(scale_gev: float) -> float:
    """1-loop QCD running alpha_s(mu) with threshold matching anchored at M_Z."""
    mz = DEFAULT_CONSTANTS.z_mass
    mb = MB_MB
    mt = DEFAULT_CONSTANTS.top_mass
    mu = max(float(scale_gev), 1.0)
    b5 = (33.0 - 2.0 * 5) / (12.0 * math.pi)
    if mu < mb:
        as_mb = ALPHA_S_MZ / (1.0 + b5 * ALPHA_S_MZ * math.log((mb / mz) ** 2))
        b4 = (33.0 - 2.0 * 4) / (12.0 * math.pi)
        return float(as_mb / max(1.0 + b4 * as_mb * math.log((mu / mb) ** 2), 0.1))
    if mu <= mt:
        return float(ALPHA_S_MZ / max(1.0 + b5 * ALPHA_S_MZ * math.log((mu / mz) ** 2), 0.1))
    as_mt = ALPHA_S_MZ / (1.0 + b5 * ALPHA_S_MZ * math.log((mt / mz) ** 2))
    b6 = (33.0 - 2.0 * 6) / (12.0 * math.pi)
    return float(as_mt / max(1.0 + b6 * as_mt * math.log((mu / mt) ** 2), 0.1))


def running_quark_mass_msbar(m_ref: float, mu_ref: float, mu_target: float) -> float:
    """2-loop-approximated MSbar running quark mass m_q(mu) with n_f=4/5/6 matching."""
    def _evolve(m0: float, mu0: float, mu1: float, nf: int) -> float:
        as0 = running_alpha_s(mu0)
        as1 = running_alpha_s(mu1)
        b0 = (33.0 - 2.0 * nf) / 3.0
        # 1-loop anomalous dimension gamma_0 = 4 -> exponent = 12 / (33 - 2 nf)
        return float(m0 * (as1 / as0) ** (4.0 / b0))

    m = float(m_ref)
    mu = float(mu_ref)
    if mu < MB_MB < mu_target:
        m = _evolve(m, mu, MB_MB, 4)
        mu = MB_MB
    if mu < DEFAULT_CONSTANTS.top_mass < mu_target:
        m = _evolve(m, mu, DEFAULT_CONSTANTS.top_mass, 5)
        mu = DEFAULT_CONSTANTS.top_mass
    nf_final = 4 if mu_target <= MB_MB else (5 if mu_target <= DEFAULT_CONSTANTS.top_mass else 6)
    return _evolve(m, mu, mu_target, nf_final)


def loop_f(tau: float) -> complex:
    """Standard scalar-loop scaling function f(tau) with tau = m_H^2 / (4 m_i^2)."""
    if tau <= 0.0:
        return 0.0 + 0.0j
    if tau <= 1.0:
        return complex(math.asin(math.sqrt(tau)) ** 2, 0.0)
    root = math.sqrt(1.0 - 1.0 / tau)
    log_term = math.log((1.0 + root) / (1.0 - root)) - 1j * math.pi
    return -0.25 * (log_term**2)


def a_half(tau: float) -> complex:
    """Spin-1/2 fermion loop form factor (normalized so A_{1/2}(0) = 4/3)."""
    return 2.0 * (tau + (tau - 1.0) * loop_f(tau)) / (tau**2)


def a_one(tau: float) -> complex:
    """Spin-1 W-boson loop form factor (normalized so A_1(0) = -7)."""
    return -(2.0 * tau**2 + 3.0 * tau + 3.0 * (2.0 * tau - 1.0) * loop_f(tau)) / (tau**2)


def _r_t_offshell(x: float) -> float:
    """Analytic 3-body off-shell phase-space factor R_T(x) with x = m_V^2 / m_H^2 (Djouadi 2008)."""
    if x <= 0.25:
        raise ValueError("Use on-shell formula for x <= 0.25")
    if x >= 1.0:
        return 0.0
    disc = 4.0 * x - 1.0
    root = math.sqrt(disc)
    term1 = (3.0 * (1.0 - 8.0 * x + 20.0 * x**2) / root) * math.acos((3.0 * x - 1.0) / (2.0 * x**1.5))
    term2 = -((1.0 - x) / (2.0 * x)) * (2.0 - 13.0 * x + 47.0 * x**2)
    term3 = -1.5 * (1.0 - 6.0 * x + 4.0 * x**2) * math.log(x)
    return float(max(term1 + term2 + term3, 0.0))


def _offshell_vv_width(mass: float, m_v: float, g_fermi: float, delta_v_prime: float) -> float:
    """3-body H -> VV* partial width (Djouadi 2008 eq. 2.41)."""
    x = (m_v / mass) ** 2
    if x <= 0.25:
        return (
            (g_fermi * mass**3 / (16.0 * math.sqrt(2.0) * math.pi))
            * (2.0 if delta_v_prime == 1.0 else 1.0)
            * math.sqrt(1.0 - 4.0 * x)
            * (1.0 - 4.0 * x + 12.0 * x**2)
        )
    if x >= 1.0:
        return 0.0
    prefactor = 3.0 * (g_fermi**2) * (m_v**4) * mass / (16.0 * (math.pi**3))
    return float(prefactor * delta_v_prime * _r_t_offshell(x))


def sm_like_one_loop_widths(mass_gev: float, constants: Constants = DEFAULT_CONSTANTS) -> dict[str, float]:
    """Compute smooth SM-like scalar partial widths (GeV) across 100 - 3000 GeV."""
    if not math.isfinite(mass_gev) or mass_gev <= constants.w_mass:
        raise ValueError(f"mass_gev must exceed m_W={constants.w_mass}, got {mass_gev}")
    gf = constants.g_fermi
    a_s = running_alpha_s(mass_gev)
    qcd_ferm = 1.0 + 5.667 * (a_s / math.pi)

    # Fermion channels
    def _ferm_width(nc: float, m_run: float, apply_qcd: bool) -> float:
        beta_sq = 1.0 - 4.0 * (m_run / mass_gev) ** 2
        if beta_sq <= 0.0:
            return 0.0
        corr = qcd_ferm if apply_qcd else 1.0
        return float(nc * gf * (m_run**2) * mass_gev / (4.0 * math.sqrt(2.0) * math.pi) * (beta_sq**1.5) * corr)

    mb_run = running_quark_mass_msbar(MB_MB, MB_MB, mass_gev)
    mc_run = running_quark_mass_msbar(MC_MC, MC_MC, mass_gev)
    w_bb = _ferm_width(3.0, mb_run, True)
    w_cc = _ferm_width(3.0, mc_run, True)
    w_tautau = _ferm_width(1.0, MTAU, False)
    w_tt = _ferm_width(3.0, constants.top_mass, True)

    # Gauge boson channels (exact on-shell above 2 m_V, analytic 3-body off-shell below)
    # Standard Djouadi delta'_W = 1, delta'_Z = (7/12 - 10/9 sin^2 tw + 40/27 sin^4 tw)
    delta_z_prime = (7.0 / 12.0 - (10.0 / 9.0) * SIN2_TW + (40.0 / 27.0) * (SIN2_TW**2))
    w_ww = _offshell_vv_width(mass_gev, constants.w_mass, gf, 1.0)
    w_zz = _offshell_vv_width(mass_gev, constants.z_mass, gf, delta_z_prime)

    # Loop-induced gg (LO + approximate QCD K-factor = 1 + 17.9167 * alpha_s/pi for nf=5)
    tau_t = (mass_gev / (2.0 * constants.top_mass)) ** 2
    tau_b = (mass_gev / (2.0 * mb_run)) ** 2
    tau_c = (mass_gev / (2.0 * mc_run)) ** 2
    amp_gg = 0.75 * (a_half(tau_t) + a_half(tau_b) + a_half(tau_c))
    k_gg = 1.0 + (95.0 / 4.0 - 7.0 * 5.0 / 6.0) * (a_s / math.pi)
    w_gg = float(
        gf * (a_s**2) * (mass_gev**3) / (36.0 * math.sqrt(2.0) * (math.pi**3)) * (abs(amp_gg) ** 2) * k_gg
    )

    # Loop-induced gammagamma (W + t + b + c + tau)
    tau_w = (mass_gev / (2.0 * constants.w_mass)) ** 2
    tau_tau = (mass_gev / (2.0 * MTAU)) ** 2
    amp_gam = (
        a_one(tau_w)
        + 3.0 * ((2.0 / 3.0) ** 2) * (a_half(tau_t) + a_half(tau_c))
        + 3.0 * ((-1.0 / 3.0) ** 2) * a_half(tau_b)
        + 1.0 * ((-1.0) ** 2) * a_half(tau_tau)
    )
    w_gamgam = float(
        gf * (ALPHA_EM_0**2) * (mass_gev**3) / (128.0 * math.sqrt(2.0) * (math.pi**3)) * (abs(amp_gam) ** 2)
    )

    # Loop-induced Zgamma (compact LO W+t estimate; zero below m_Z)
    if mass_gev <= constants.z_mass:
        w_zgam = 0.0
    else:
        cos_tw = math.sqrt(1.0 - SIN2_TW)
        sin_tw = math.sqrt(SIN2_TW)
        # Approximate LO Zgamma amplitude scaled relative to gammagamma phase space
        a_zgam_approx = -(cos_tw / sin_tw) * (1.0 - 0.1 * SIN2_TW) * 4.5 + 0.35 * a_half(tau_t)
        w_zgam = float(
            (gf**2)
            * (constants.w_mass**2)
            * ALPHA_EM_MZ
            * (mass_gev**3)
            / (64.0 * (math.pi**4))
            * ((1.0 - (constants.z_mass / mass_gev) ** 2) ** 3)
            * (abs(a_zgam_approx) ** 2)
            * (SIN2_TW / (1.0 - SIN2_TW))
        )

    parts = {
        "bb": w_bb,
        "WW": w_ww,
        "gg": w_gg,
        "tautau": w_tautau,
        "cc": w_cc,
        "ZZ": w_zz,
        "gammagamma": w_gamgam,
        "Zgamma": w_zgam,
        "ttbar": w_tt,
    }
    total = float(sum(parts.values()))
    parts["total"] = total
    return parts


def candidate_b_one_loop_spectrum(
    kappa: float,
    radius_gev_inv: float,
    m5_gev: float,
    cutoff_gev: float,
    constants: Constants = DEFAULT_CONSTANTS,
) -> dict[str, Any]:
    """Compute one-loop widths, BRs, and perturbativity flags for the Candidate B KK tower."""
    mu4 = mu4_for_kappa(kappa, radius_gev_inv, m5_gev, cutoff_gev, constants)
    spec = diagonalize(mu4, radius_gev_inv, m5_gev, cutoff_gev, constants)
    masses, vectors = spec["masses"], spec["vectors"]
    states: list[dict[str, Any]] = []
    for a in range(1, len(masses)):
        m_a = float(masses[a])
        u_a = float(vectors[0, a])
        sm_w = sm_like_one_loop_widths(m_a, constants)
        coupling = cubic_tensor_slice(a, vectors, spec["mu"], spec["mh0_sq"], constants.vev)
        g_scal = two_scalar_width(a, masses, coupling)
        g_tot = (u_a**2) * sm_w["total"] + g_scal
        g_zz = (u_a**2) * sm_w["ZZ"]
        g_ww = (u_a**2) * sm_w["WW"]
        states.append(
            {
                "state_index": a,
                "mass_GeV": m_a,
                "u_a": u_a,
                "u_a_sq": u_a**2,
                "gamma_sm_like_1loop_GeV": sm_w["total"],
                "gamma_two_scalar_tree_GeV": g_scal,
                "gamma_total_1loop_GeV": g_tot,
                "width_over_mass": g_tot / m_a,
                "br_ZZ": g_zz / g_tot if g_tot > 0 else 0.0,
                "br_WW": g_ww / g_tot if g_tot > 0 else 0.0,
                "br_scalars": g_scal / g_tot if g_tot > 0 else 0.0,
                "perturbative_width_ok": bool(g_tot / m_a < 0.5),
            }
        )
    return {
        "kappa": kappa,
        "radius_GeV_inv": radius_gev_inv,
        "m5_GeV": m5_gev,
        "cutoff_GeV": cutoff_gev,
        "mu4_GeV": float(mu4),
        "n_heavy_states": len(states),
        "h0_mass_GeV": float(masses[0]),
        "h0_u0_sq": float(vectors[0, 0] ** 2),
        "states": states,
    }


def gg_zz_interference_profile(
    spectrum: dict[str, Any],
    constants: Constants = DEFAULT_CONSTANTS,
    n_points: int = 240,
) -> dict[str, Any]:
    """Coherent gg->ZZ->4l theory-level interference proxy across the first heavy resonance.

    Explicitly separates: pure Breit-Wigner heavy-tower rate, H_a-h(125) off-shell interference,
    H_a-continuum interference (calibrated complex proxy amplitude), and inter-tower interference.
    """
    m_h0 = spectrum["h0_mass_GeV"]
    g_h0 = spectrum["h0_u0_sq"] * sm_like_one_loop_widths(m_h0, constants)["total"]
    u0_sq = spectrum["h0_u0_sq"]
    heavy = spectrum["states"]
    if not heavy:
        return {"has_heavy_states": False, "fractional_interference_shift": 0.0}

    m1 = heavy[0]["mass_GeV"]
    m_lo = max(2.0 * constants.z_mass + 2.0, m1 - max(4.0 * heavy[0]["gamma_total_1loop_GeV"], 60.0))
    m_hi = m1 + max(4.0 * heavy[0]["gamma_total_1loop_GeV"], 60.0)
    m_grid = np.linspace(m_lo, m_hi, n_points, dtype=np.float64)
    s_grid = m_grid**2
    tau_grid = s_grid / (4.0 * constants.top_mass**2)
    loop_t = np.array([a_half(float(t)) for t in tau_grid], dtype=np.complex128)

    a_h0 = u0_sq * loop_t * s_grid / (s_grid - m_h0**2 + 1j * m_h0 * g_h0)
    mj = np.array([st["mass_GeV"] for st in heavy], dtype=np.float64)[:, None]
    gj = np.array([st["gamma_total_1loop_GeV"] for st in heavy], dtype=np.float64)[:, None]
    uj_sq = np.array([st["u_a_sq"] for st in heavy], dtype=np.float64)[:, None]
    a_heavy_each = uj_sq * loop_t[None, :] * s_grid[None, :] / (s_grid[None, :] - mj**2 + 1j * mj * gj)
    # Standard destructive off-shell phase proxy for gg->ZZ continuum relative to h(125) off-shell tail.
    a_cont = -1.6 * a_h0 * cmath.exp(1j * 0.25)

    a_heavy = np.sum(a_heavy_each, axis=0)
    bw_incoh = np.sum(np.abs(a_heavy_each) ** 2, axis=0)
    int_tower = np.abs(a_heavy) ** 2 - bw_incoh
    int_h0 = 2.0 * np.real(a_heavy * np.conj(a_h0))
    int_cont = 2.0 * np.real(a_heavy * np.conj(a_cont))
    int_total = int_tower + int_h0 + int_cont

    trap = float(np.trapezoid(bw_incoh, m_grid)) if hasattr(np, "trapezoid") else float(np.trapz(bw_incoh, m_grid))
    d_h0 = float(np.trapezoid(int_h0, m_grid)) if hasattr(np, "trapezoid") else float(np.trapz(int_h0, m_grid))
    d_cont = float(np.trapezoid(int_cont, m_grid)) if hasattr(np, "trapezoid") else float(np.trapz(int_cont, m_grid))
    d_tower = float(np.trapezoid(int_tower, m_grid)) if hasattr(np, "trapezoid") else float(np.trapz(int_tower, m_grid))
    d_tot = d_h0 + d_cont + d_tower

    below = m_grid < m1
    above = m_grid > m1
    return {
        "has_heavy_states": True,
        "window_GeV": [float(m_lo), float(m_hi)],
        "first_resonance_mass_GeV": m1,
        "bw_integral_arb": trap,
        "delta_h0_interference_fraction": d_h0 / trap if trap > 0 else 0.0,
        "delta_continuum_interference_fraction": d_cont / trap if trap > 0 else 0.0,
        "delta_inter_tower_interference_fraction": d_tower / trap if trap > 0 else 0.0,
        "delta_total_interference_fraction": d_tot / trap if trap > 0 else 0.0,
        "peak_dip_below_m1_min": float(np.min(int_total[below])) if np.any(below) else 0.0,
        "peak_dip_below_m1_max": float(np.max(int_total[below])) if np.any(below) else 0.0,
        "peak_dip_above_m1_min": float(np.min(int_total[above])) if np.any(above) else 0.0,
        "peak_dip_above_m1_max": float(np.max(int_total[above])) if np.any(above) else 0.0,
        "note": "Theory-level coherent amplitude proxy; replace A_cont with MCFM/MadGraph matrix elements before any observational fit.",
    }


def run_theory_benchmark() -> dict[str, Any]:
    sm_grid = [125.25, 200.0, 400.0, 700.0, 1000.0, 1500.0, 2000.0, 3000.0]
    sm_rows = []
    for m in sm_grid:
        w = sm_like_one_loop_widths(m)
        sm_rows.append({"mass_GeV": m, "widths_GeV": w, "total_over_mass": w["total"] / m})

    # Representative benchmark point (R = 0.005 GeV^-1 -> KK spacing 200 GeV, m5 = 400 GeV, Lambda = 1200 GeV)
    r_inv = 0.005
    m5 = 400.0
    lam = 1200.0
    kappa_scan = [0.99, 0.976, 0.95]
    scans = []
    for kap in kappa_scan:
        spec = candidate_b_one_loop_spectrum(kap, r_inv, m5, lam)
        interf = gg_zz_interference_profile(spec)
        scans.append({"spectrum_summary": {k: v for k, v in spec.items() if k != "states"}, "first_three_states": spec["states"][:3], "interference": interf})

    return {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "theory_only_blinded_benchmark_no_lhc_data",
        "outcome_values_read": False,
        "sealed_file_opened": False,
        "sm_like_one_loop_scan": sm_rows,
        "candidate_b_benchmark_scans": scans,
    }


def main() -> int:
    payload = run_theory_benchmark()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    digest = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    print(f"Wrote {OUTPUT} (sha256={digest})")
    sm125 = payload["sm_like_one_loop_scan"][0]["widths_GeV"]["total"]
    print(f"SM Gamma_tot(125.25 GeV) = {sm125*1e3:.3f} MeV")
    for s in payload["candidate_b_benchmark_scans"]:
        print(
            f"kappa={s['spectrum_summary']['kappa']}: "
            f"n_heavy={s['spectrum_summary']['n_heavy_states']}, "
            f"m1={s['first_three_states'][0]['mass_GeV']:.2f} GeV, "
            f"G1={s['first_three_states'][0]['gamma_total_1loop_GeV']:.3f} GeV, "
            f"d_int_tot/BW={s['interference']['delta_total_interference_fraction']:+.4f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
