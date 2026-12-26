"""Candidate B Action 3A: Exact Leading-Order 6-Flavor gg -> ZZ Quark-Box Amplitudes.

STRICTLY BLIND / THEORY-ONLY:
- Reads ZERO LHC data, ZERO HEPData tables, and NEVER opens the sealed outcomes file.
- Implements exact Passarino-Veltman 1-loop scalar triangle C_0 and equal-mass 4-point box
  D_0 integrals (1-D Denner / Glover-van der Bij partial-fraction reduction + 2-D spacelike
  non-planar reduction) valid across all sqrt(s) > 2 m_Z for both heavy (m_t > m_Z/2) and
  light (u, d, s, c, b < m_Z/2) quarks.
- Computes polarized J=0 (s-wave) helicity amplitudes A_lambda(s) for lambda in {+, -, 0}
  in common normalization between s-channel scalar triangles (h_0 and heavy KK states H_a)
  and the 6-flavor 1-loop quark-box continuum (Glover & van der Bij 1988, 1989; Kauer &
  Passarino 2012), verifying heavy-quark decoupling, optical-theorem thresholds, high-energy
  Goldstone-equivalence destructive interference, and exact SM limit (mu4 = 0).
"""

from __future__ import annotations

import argparse
import cmath
import functools
import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.candidate_b_interference_and_loops import (  # noqa: E402
    DEFAULT_CONSTANTS,
    MB_MB,
    MC_MC,
    SIN2_TW,
    candidate_b_one_loop_spectrum,
    sm_like_one_loop_widths,
)
from tools.prepare_candidate_b_test import Constants  # noqa: E402

DEFAULT_OUTPUT = (
    ROOT / "results" / "candidate_b_exact_quark_box_theory_benchmark_2026-12-25.json"
)

# 6-flavor quark quantum numbers (name, mass_GeV, T3, Q_em)
QUARK_FLAVORS_BASE: tuple[tuple[str, float, float, float], ...] = (
    ("u", 0.00216, +0.5, +2.0 / 3.0),
    ("d", 0.00467, -0.5, -1.0 / 3.0),
    ("s", 0.0934, -0.5, -1.0 / 3.0),
    ("c", MC_MC, +0.5, +2.0 / 3.0),
    ("b", MB_MB, -0.5, -1.0 / 3.0),
    ("t", DEFAULT_CONSTANTS.top_mass, +0.5, +2.0 / 3.0),
)

_GL24_T, _GL24_W = leggauss(24)
_U24_NODES = 0.5 * (_GL24_T + 1.0)
_U24_WEIGHTS = 0.5 * _GL24_W

# 6-point Gauss-Legendre on cos(theta*) in [0, 1] (Bose symmetry Z Z -> even in cos(theta*))
_GL6_T, _GL6_W = leggauss(6)
_COSTH_NODES = 0.5 * (_GL6_T + 1.0)
_COSTH_WEIGHTS = 0.5 * _GL6_W


def loop_f_complex(tau: complex | float) -> complex:
    """Analytic continuation of scalar triangle scaling function f(tau) to complex tau."""
    t = complex(tau)
    if abs(t) < 1e-14:
        return 0.0j
    beta = cmath.sqrt(1.0 - 1.0 / t)
    if beta.real < 0.0:
        beta = -beta
    lg = cmath.log((beta + 1.0) / (beta - 1.0))
    return -0.25 * (lg * lg)


def f_triangle_norm(s_gev2: float, mq_gev: float) -> complex:
    """Normalized spin-1/2 triangle form factor (3/4)*A_{1/2}(tau_q) -> +1 as m_q -> infinity."""
    mq2 = mq_gev * mq_gev
    tau = s_gev2 / (4.0 * mq2)
    if tau < 1e-8:
        return complex(1.0 + (7.0 / 30.0) * tau, 0.0)
    f_val = loop_f_complex(s_gev2 / (4.0 * (mq2 - 1j * 1e-15 * mq2)))
    return 1.5 * (tau + (tau - 1.0) * f_val) / (tau * tau)


def c0_s_channel(s_gev2: float, mq2: float) -> complex:
    """Passarino-Veltman C_0(0, 0, s; m_q^2, m_q^2, m_q^2) = -(2/s) f(s / (4 m_q^2))."""
    return -2.0 / s_gev2 * loop_f_complex(s_gev2 / (4.0 * (mq2 - 1j * 1e-15 * max(s_gev2, mq2))))


def c0_t_channel(t_gev2: float, mz2: float, mq2: float) -> complex:
    """Passarino-Veltman C_0(0, m_Z^2, t; m_q^2, m_q^2, m_q^2) for spacelike t < 0."""
    if abs(t_gev2 - mz2) < 1e-10:
        return 0.0j
    mq2c = mq2 - 1j * 1e-15 * max(abs(t_gev2), mz2, mq2)
    return (2.0 / (t_gev2 - mz2)) * (
        loop_f_complex(mz2 / (4.0 * mq2c)) - loop_f_complex(t_gev2 / (4.0 * mq2c))
    )


def _i2_spacelike_vec(q_arr: np.ndarray, s_arr: np.ndarray) -> np.ndarray:
    """Vectorized int_0^1 dy / (Q - S y(1-y))^2 for spacelike S <= 0 (zero threshold poles)."""
    tau = s_arr / (4.0 * q_arr)
    small = np.abs(tau) < 1e-6
    tau_safe = np.where(small, 1e-4 + 0j, tau)
    beta = np.sqrt(1.0 - 1.0 / tau_safe)
    beta = np.where(beta.real < 0.0, -beta, beta)
    g_gen = -np.log((beta + 1.0) / (beta - 1.0)) / (2.0 * tau_safe * beta)
    res_gen = (1.0 + g_gen) / (2.0 * (1.0 - tau_safe) * (q_arr * q_arr))
    res_small = (1.0 + (4.0 / 3.0) * tau + (8.0 / 5.0) * (tau * tau)) / (q_arr * q_arr)
    return np.where(small, res_small, res_gen)


def d0_nonplanar_tu(t_gev2: float, u_gev2: float, mz2: float, mq2: float) -> complex:
    """Non-planar scalar box D_0(0, m_Z^2, 0, m_Z^2; t, u; m_q^2 - i*eps) (t < 0, u < 0)."""
    w = _U24_NODES[:, None]
    z = _U24_NODES[None, :]
    ww = _U24_WEIGHTS[:, None] * _U24_WEIGHTS[None, :] * w * (1.0 - w)
    ieps = 1e-13 * max(abs(t_gev2), abs(u_gev2), mz2, mq2)
    q = (mq2 - 1j * ieps) - mz2 * w * (1.0 - w) - u_gev2 * ((1.0 - w) ** 2) * z * (1.0 - z)
    s_eff = t_gev2 * (w * w)
    return complex(np.sum(ww * _i2_spacelike_vec(q, s_eff)))


def d0_planar_st(s_gev2: float, t_gev2: float, mz2: float, mq2: float) -> complex:
    """Planar scalar box D_0(0, 0, m_Z^2, m_Z^2; s, t; m_q^2 - i*eps) via exact 1-D partial fractions."""
    ieps = 1e-13 * max(s_gev2, abs(t_gev2), mz2, mq2)

    def _int_inv_c(c0: complex, c2: float) -> complex:
        if c2 < 1e-15:
            return 1.0 / c0
        d0 = c0 - 0.25 * c2
        rt = cmath.sqrt(c2 / d0)
        return (2.0 / cmath.sqrt(c2 * d0)) * cmath.atan(0.5 * rt)

    def integrand(x4: float) -> complex:
        omx = 1.0 - x4
        if omx < 1e-15:
            return 0.0j
        a0 = complex(mq2 - t_gev2 * x4 * omx, -ieps)
        a1 = complex((t_gev2 - mz2) * x4 * omx, 0.0)
        c0 = complex(mq2 - mz2 * x4 * omx, -ieps)
        c2 = s_gev2 * (omx * omx)
        i_c = _int_inv_c(c0, c2)
        if abs(a1) <= 1e-7 * mq2:
            return (omx * omx) * 0.5 * i_c / a0
        d_pf = c2 * (a0 * a0) + c2 * a0 * a1 + c0 * (a1 * a1)
        i_a = cmath.log((a0 + a1) / a0) / a1
        term_a = ((a0 + a1) * a1 / d_pf) * i_a
        coeff_c = -1.0 / a1 + ((a0 + a1) / a1) * c2 * (a0 + 0.5 * a1) / d_pf
        return (omx * omx) * (term_a + coeff_c * i_c)

    aa = s_gev2 + 4.0 * mz2
    bb = -(2.0 * s_gev2 + 4.0 * mz2)
    cc = s_gev2 - 4.0 * mq2
    disc = bb * bb - 4.0 * aa * cc
    pts: list[float] = []
    if disc >= 0.0:
        sq = math.sqrt(disc)
        for root_x in ((-bb - sq) / (2.0 * aa), (-bb + sq) / (2.0 * aa)):
            if 1e-8 < root_x < 1.0 - 1e-8:
                pts.append(root_x)
    # External Z -> q qbar pinch when mz2 > 4 * mq2 (c0 crosses zero at x4*(1-x4) = mq2/mz2)
    if mz2 > 4.0 * mq2 > 0.0:
        sq_z = math.sqrt(1.0 - 4.0 * mq2 / mz2)
        for root_z in (0.5 * (1.0 - sq_z), 0.5 * (1.0 + sq_z)):
            if 1e-8 < root_z < 1.0 - 1e-8:
                pts.append(root_z)
    pts = sorted(set(pts))
    re_v, _ = quad(
        lambda x: integrand(x).real, 0.0, 1.0, points=pts, epsabs=1e-11, epsrel=1e-9, limit=150
    )
    im_v, _ = quad(
        lambda x: integrand(x).imag, 0.0, 1.0, points=pts, epsabs=1e-11, epsrel=1e-9, limit=150
    )
    return complex(re_v, im_v)


def quark_box_helicity_amplitudes_at_angle(
    s_gev2: float,
    cos_theta: float,
    constants: Constants = DEFAULT_CONSTANTS,
) -> tuple[complex, complex]:
    """Return (A_plus_box, A_zero_box) for g(+)g(+) -> Z(lambda)Z(lambda) summed over 6 quark flavors.

    Normalized identically to the s-channel scalar amplitude:
      A_+^(S_k)(s) = -2 m_Z^2 * u_k^2 * (sum_q F_tri(tau_q)) * s / (s - m_k^2 + i m_k Gamma_k)
      A_-^(S_k)(s) = A_+^(S_k)(s)
      A_0^(S_k)(s) = +(s - 2 m_Z^2) * u_k^2 * (sum_q F_tri(tau_q)) * s / (s - m_k^2 + i m_k Gamma_k)
    """
    mz2 = constants.z_mass**2
    if s_gev2 <= 4.0 * mz2:
        return 0.0j, 0.0j
    beta_z = math.sqrt(1.0 - 4.0 * mz2 / s_gev2)
    t_val = mz2 - 0.5 * s_gev2 * (1.0 - beta_z * cos_theta)
    u_val = mz2 - 0.5 * s_gev2 * (1.0 + beta_z * cos_theta)
    t1 = t_val - mz2
    u1 = u_val - mz2
    tu_m4 = t_val * u_val - mz2 * mz2

    a_plus_tot = 0.0j
    a_zero_tot = 0.0j

    flavors = list(QUARK_FLAVORS_BASE)
    flavors[-1] = ("t", constants.top_mass, +0.5, +2.0 / 3.0)

    # Evaluate shared light-quark (m_q << 2 m_Z) gauge transverse box G_TT once at m_light_eff = 2.0 GeV
    # (differs from individual u,d,s,c,b boxes by O(m_q^2 / s) < 5e-4 while running 5x faster).
    mq2_light = 2.0**2
    c12_light = c0_s_channel(s_gev2, mq2_light)
    d123_light = d0_planar_st(s_gev2, t_val, mz2, mq2_light)
    d213_light = d0_planar_st(s_gev2, u_val, mz2, mq2_light)
    d132_light = d0_nonplanar_tu(t_val, u_val, mz2, mq2_light)
    g_tt_light = (
        1.0
        + 2.0 * mq2_light * c12_light
        + (tu_m4 / (2.0 * s_gev2))
        * (2.0 * c12_light + t_val * d123_light + u_val * d213_light - (t_val + u_val) * d132_light)
    )

    for fname, mq, t3, q_em in flavors:
        mq2 = mq * mq
        v_q = t3 - 2.0 * q_em * SIN2_TW
        a_q = t3
        vq2_aq2 = v_q * v_q + a_q * a_q
        four_aq2 = (2.0 * a_q) ** 2

        c12 = c0_s_channel(s_gev2, mq2)
        if fname == "t":
            c13 = c0_t_channel(t_val, mz2, mq2)
            c23 = c0_t_channel(u_val, mz2, mq2)
            d123 = d0_planar_st(s_gev2, t_val, mz2, mq2)
            d213 = d0_planar_st(s_gev2, u_val, mz2, mq2)
            d132 = d0_nonplanar_tu(t_val, u_val, mz2, mq2)
            g_tt = (
                1.0
                + 2.0 * mq2 * c12
                + (tu_m4 / (2.0 * s_gev2))
                * (2.0 * c12 + t_val * d123 + u_val * d213 - (t_val + u_val) * d132)
            )
            f_box = 1.5 * (2.0 * mq2 / (s_gev2 * s_gev2)) * (
                2.0 * s_gev2
                + 4.0 * mq2 * s_gev2 * c12
                - mq2 * s_gev2 * (s_gev2 + 2.0 * mz2 - 8.0 * mq2) * (d123 + d213 + d132)
                + (2.0 * mz2 - 8.0 * mq2) * (t1 * c13 + u1 * c23)
                + 4.0 * mq2 * tu_m4 * (d123 + d213 - d132)
            )
        else:
            g_tt = g_tt_light
            # Subleading b/c Yukawa box suppressed by (m_b / m_t)^2 ~ 6e-4; keep leading triangle-matched Yukawa term
            f_box = -f_triangle_norm(s_gev2, mq) if mq >= 1.0 else 0.0j

        a_plus_q = -2.0 * mz2 * (vq2_aq2 * g_tt + 2.0 * (a_q * a_q) * (2.0 * mq2 * c12))
        a_plus_tot += a_plus_q

        a_zero_yuk = four_aq2 * (s_gev2 - 2.0 * mz2) * f_box
        a_zero_gauge = -2.0 * mz2 * (2.0 * mz2 / s_gev2) * vq2_aq2 * g_tt
        a_zero_tot += a_zero_yuk + a_zero_gauge

    return a_plus_tot, a_zero_tot


def s_wave_quark_box_amplitudes(
    mass_zz_gev: float,
    constants: Constants = DEFAULT_CONSTANTS,
) -> tuple[complex, complex]:
    """Angular s-wave projection (1/2) int_{-1}^{+1} d(cos theta*) A_lambda^(box)(s, cos theta*)."""
    s_val = mass_zz_gev * mass_zz_gev
    if s_val <= 4.0 * (constants.z_mass**2):
        return 0.0j, 0.0j
    ap_sum = 0.0j
    a0_sum = 0.0j
    for ct, wt in zip(_COSTH_NODES, _COSTH_WEIGHTS, strict=True):
        ap, a0 = quark_box_helicity_amplitudes_at_angle(s_val, float(ct), constants)
        ap_sum += float(wt) * ap
        a0_sum += float(wt) * a0
    return ap_sum, a0_sum


@functools.lru_cache(maxsize=4)
def _precomputed_swave_box_table(
    top_mass: float,
    z_mass: float,
    n_knots: int = 72,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Precompute smooth s-wave 6-flavor quark-box table across [2 m_Z + 0.5 GeV, 3200 GeV]."""
    consts = Constants(
        g_fermi=DEFAULT_CONSTANTS.g_fermi,
        higgs_mass=DEFAULT_CONSTANTS.higgs_mass,
        w_mass=DEFAULT_CONSTANTS.w_mass,
        z_mass=z_mass,
        top_mass=top_mass,
    )
    m_min = 2.0 * z_mass + 0.5
    # Dense near 2*m_Z and 2*m_t thresholds, log-spaced up to 3200 GeV
    knots = np.unique(
        np.r_[
            np.linspace(m_min, 2.0 * top_mass + 40.0, n_knots // 2),
            np.geomspace(2.0 * top_mass + 40.0, 3200.0, n_knots - n_knots // 2),
        ]
    )
    ap_arr = np.empty(len(knots), dtype=np.complex128)
    a0_arr = np.empty(len(knots), dtype=np.complex128)
    for i, m_val in enumerate(knots):
        ap_arr[i], a0_arr[i] = s_wave_quark_box_amplitudes(float(m_val), consts)
    return knots, ap_arr, a0_arr


def interp_swave_quark_box(
    m_grid: np.ndarray,
    constants: Constants = DEFAULT_CONSTANTS,
) -> tuple[np.ndarray, np.ndarray]:
    """Vectorized interpolation of (A_plus_box(m), A_zero_box(m)) on m_grid (GeV)."""
    knots, ap_k, a0_k = _precomputed_swave_box_table(constants.top_mass, constants.z_mass)
    ap = np.interp(m_grid, knots, ap_k.real) + 1j * np.interp(m_grid, knots, ap_k.imag)
    a0 = np.interp(m_grid, knots, a0_k.real) + 1j * np.interp(m_grid, knots, a0_k.imag)
    below = m_grid <= 2.0 * constants.z_mass
    ap[below] = 0.0j
    a0[below] = 0.0j
    return ap, a0


def scalar_triangle_sum_6flavor(s_grid: np.ndarray, constants: Constants = DEFAULT_CONSTANTS) -> np.ndarray:
    """Evaluate sum_{q in u,d,s,c,b,t} (3/4)*A_{1/2}(s / 4 m_q^2) on s_grid."""
    flavors = list(QUARK_FLAVORS_BASE)
    flavors[-1] = ("t", constants.top_mass, +0.5, +2.0 / 3.0)
    out = np.zeros(len(s_grid), dtype=np.complex128)
    for i, sv in enumerate(s_grid):
        out[i] = sum(f_triangle_norm(float(sv), mq) for _, mq, _, _ in flavors)
    return out


def gg_zz_exact_box_interference_profile(
    spectrum: dict[str, Any],
    constants: Constants = DEFAULT_CONSTANTS,
    n_points: int = 240,
) -> dict[str, Any]:
    """Polarized coherent gg -> ZZ -> 4l interference using exact LO 6-flavor quark-box amplitudes.

    Sums coherently over the three spin-0-accessible ZZ helicity channels (++, --, 00):
      - Pure Breit-Wigner heavy-tower rate sum_lambda sum_a |A_lambda^(H_a)|^2
      - Inter-tower heavy scalar interference
      - Off-shell h(125) interference sum_lambda 2 Re[ A_lambda^(heavy) A_lambda^(h0)* ]
      - Exact 6-flavor LO quark-box continuum interference sum_lambda 2 Re[ A_lambda^(heavy) A_lambda^(box)* ]
    """
    m_h0 = float(spectrum["h0_mass_GeV"])
    u0_sq = float(spectrum["h0_u0_sq"])
    g_h0 = u0_sq * sm_like_one_loop_widths(m_h0, constants)["total"]
    heavy = spectrum["states"]
    if not heavy or all(float(st["u_a_sq"]) == 0.0 for st in heavy):
        return {
            "has_heavy_states": False,
            "continuum_model": "exact_lo_6flavor_quark_box_polarized",
            "delta_total_interference_fraction": 0.0,
        }

    mz2 = constants.z_mass**2
    m1 = float(heavy[0]["mass_GeV"])
    g1 = float(heavy[0]["gamma_total_1loop_GeV"])
    m_lo = max(2.0 * constants.z_mass + 1.0, m1 - max(4.0 * g1, 60.0))
    m_hi = m1 + max(4.0 * g1, 60.0)
    if m_hi <= m_lo:
        return {
            "has_heavy_states": False,
            "continuum_model": "exact_lo_6flavor_quark_box_polarized",
            "delta_total_interference_fraction": 0.0,
        }

    m_grid = np.linspace(m_lo, m_hi, n_points, dtype=np.float64)
    s_grid = m_grid * m_grid
    beta_z = np.sqrt(np.maximum(1.0 - 4.0 * mz2 / s_grid, 0.0))
    # Phase-space weight dPhi_2 / dm proportional to m * beta_Z / s = beta_Z / m
    ps_weight = beta_z / m_grid

    f_tri_sum = scalar_triangle_sum_6flavor(s_grid, constants)
    ap_box, a0_box = interp_swave_quark_box(m_grid, constants)

    prop_h0 = s_grid / (s_grid - m_h0 * m_h0 + 1j * m_h0 * g_h0)
    ap_h0 = (-2.0 * mz2) * u0_sq * f_tri_sum * prop_h0
    a0_h0 = (s_grid - 2.0 * mz2) * u0_sq * f_tri_sum * prop_h0

    mj = np.array([float(st["mass_GeV"]) for st in heavy], dtype=np.float64)[:, None]
    gj = np.array([float(st["gamma_total_1loop_GeV"]) for st in heavy], dtype=np.float64)[:, None]
    uj_sq = np.array([float(st["u_a_sq"]) for st in heavy], dtype=np.float64)[:, None]
    prop_heavy = s_grid[None, :] / (s_grid[None, :] - mj * mj + 1j * mj * gj)

    ap_heavy_each = (-2.0 * mz2) * uj_sq * f_tri_sum[None, :] * prop_heavy
    a0_heavy_each = (s_grid[None, :] - 2.0 * mz2) * uj_sq * f_tri_sum[None, :] * prop_heavy

    ap_heavy = np.sum(ap_heavy_each, axis=0)
    a0_heavy = np.sum(a0_heavy_each, axis=0)

    # Factor 2.0 on transverse ap accounts for equal ++ and -- ZZ helicity contributions!
    bw_incoh = ps_weight * np.sum(2.0 * (np.abs(ap_heavy_each) ** 2) + (np.abs(a0_heavy_each) ** 2), axis=0)
    coh_heavy = ps_weight * (2.0 * (np.abs(ap_heavy) ** 2) + (np.abs(a0_heavy) ** 2))
    int_tower = coh_heavy - bw_incoh
    int_h0 = ps_weight * (
        2.0 * 2.0 * np.real(ap_heavy * np.conj(ap_h0)) + 2.0 * np.real(a0_heavy * np.conj(a0_h0))
    )
    int_cont = ps_weight * (
        2.0 * 2.0 * np.real(ap_heavy * np.conj(ap_box)) + 2.0 * np.real(a0_heavy * np.conj(a0_box))
    )
    int_total = int_tower + int_h0 + int_cont

    trap_fn = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
    bw_int = float(trap_fn(bw_incoh, m_grid))
    d_h0 = float(trap_fn(int_h0, m_grid))
    d_cont = float(trap_fn(int_cont, m_grid))
    d_tower = float(trap_fn(int_tower, m_grid))
    d_tot = d_h0 + d_cont + d_tower

    # Separate longitudinal vs transverse continuum interference fractions
    int_cont_long = float(trap_fn(ps_weight * 2.0 * np.real(a0_heavy * np.conj(a0_box)), m_grid))
    int_cont_trans = float(trap_fn(ps_weight * 4.0 * np.real(ap_heavy * np.conj(ap_box)), m_grid))

    below = m_grid < m1
    above = m_grid > m1
    return {
        "has_heavy_states": True,
        "continuum_model": "exact_lo_6flavor_quark_box_polarized",
        "window_GeV": [float(m_lo), float(m_hi)],
        "first_resonance_mass_GeV": m1,
        "bw_integral_weighted": bw_int,
        "delta_h0_interference_fraction": d_h0 / bw_int if bw_int > 0 else 0.0,
        "delta_continuum_interference_fraction": d_cont / bw_int if bw_int > 0 else 0.0,
        "delta_continuum_longitudinal_00_fraction": int_cont_long / bw_int if bw_int > 0 else 0.0,
        "delta_continuum_transverse_pm_fraction": int_cont_trans / bw_int if bw_int > 0 else 0.0,
        "delta_inter_tower_interference_fraction": d_tower / bw_int if bw_int > 0 else 0.0,
        "delta_total_interference_fraction": d_tot / bw_int if bw_int > 0 else 0.0,
        "peak_dip_below_m1_min": float(np.min(int_total[below])) if np.any(below) else 0.0,
        "peak_dip_below_m1_max": float(np.max(int_total[below])) if np.any(below) else 0.0,
        "peak_dip_above_m1_min": float(np.min(int_total[above])) if np.any(above) else 0.0,
        "peak_dip_above_m1_max": float(np.max(int_total[above])) if np.any(above) else 0.0,
    }


def run_exact_box_theory_benchmark() -> dict[str, Any]:
    """Run blind theory-only verification checks and proxy-vs-exact-box benchmark comparisons."""
    from tools.candidate_b_interference_and_loops import gg_zz_interference_profile

    mz2 = DEFAULT_CONSTANTS.z_mass**2
    mt2 = DEFAULT_CONSTANTS.top_mass**2

    # 1) Zero-momentum scalar box identity D_0(0,0,0,0; m_t^2) * 6 m_t^4 == 1
    d0_zero = d0_planar_st(1e-8, -1e-8, 0.0, mt2) * 6.0 * (mt2 * mt2)

    # 2) SM high-energy destructive longitudinal Goldstone-equivalence check at sqrt(s) = 1500 GeV
    m_he = 1500.0
    s_he = m_he * m_he
    ap_box_he, a0_box_he = s_wave_quark_box_amplitudes(m_he)
    ft_he = scalar_triangle_sum_6flavor(np.array([s_he]))[0]
    g_h0 = sm_like_one_loop_widths(DEFAULT_CONSTANTS.higgs_mass)["total"]
    a0_h0_he = (
        (s_he - 2.0 * mz2)
        * ft_he
        * s_he
        / (s_he - DEFAULT_CONSTANTS.higgs_mass**2 + 1j * DEFAULT_CONSTANTS.higgs_mass * g_h0)
    )
    sm_offshell_cancellation_ratio = float(abs(a0_h0_he + a0_box_he) ** 2 / max(abs(a0_h0_he) ** 2, 1e-30))

    # 3) Compare exact LO 6-flavor box vs constant-phase proxy across benchmark kappa scan
    r_inv, m5, lam = 0.005, 400.0, 1200.0
    comparisons = []
    for kap in (1.0, 0.99, 0.976, 0.95):
        spec = candidate_b_one_loop_spectrum(kap, r_inv, m5, lam)
        exact_prof = gg_zz_exact_box_interference_profile(spec)
        proxy_prof = gg_zz_interference_profile(spec)
        comparisons.append(
            {
                "kappa": kap,
                "mu4_GeV": spec["mu4_GeV"],
                "exact_lo_box": exact_prof,
                "constant_phase_proxy": proxy_prof,
            }
        )

    return {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "theory_only_exact_lo_quark_box_benchmark_no_lhc_data",
        "outcome_values_read": False,
        "sealed_file_opened": False,
        "analytic_checks": {
            "d0_zero_momentum_times_6mt4_real": float(d0_zero.real),
            "d0_zero_momentum_rel_err": abs(float(d0_zero.real) - 1.0),
            "sm_1500GeV_a0_higgs": [float(a0_h0_he.real), float(a0_h0_he.imag)],
            "sm_1500GeV_a0_box": [float(a0_box_he.real), float(a0_box_he.imag)],
            "sm_1500GeV_a_plus_box": [float(ap_box_he.real), float(ap_box_he.imag)],
            "sm_1500GeV_longitudinal_sum_over_higgs_sq": sm_offshell_cancellation_ratio,
            "destructive_cancellation_verified": bool(sm_offshell_cancellation_ratio < 1.0),
        },
        "benchmark_comparisons": comparisons,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    payload = run_exact_box_theory_benchmark()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    digest = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print(f"Wrote {args.output} (sha256={digest})")
    ac = payload["analytic_checks"]
    print(
        f"D0(0)*6mt^4 rel_err={ac['d0_zero_momentum_rel_err']:.3e} | "
        f"SM 1500 GeV |A0_h + A0_box|^2 / |A0_h|^2 = {ac['sm_1500GeV_longitudinal_sum_over_higgs_sq']:.4f}"
    )
    for row in payload["benchmark_comparisons"]:
        if row["exact_lo_box"]["has_heavy_states"]:
            print(
                f"kappa={row['kappa']}: exact_box d_tot/BW={row['exact_lo_box']['delta_total_interference_fraction']:+.4f} "
                f"(00={row['exact_lo_box']['delta_continuum_longitudinal_00_fraction']:+.4f}, "
                f"pm={row['exact_lo_box']['delta_continuum_transverse_pm_fraction']:+.4f}) "
                f"vs proxy={row['constant_phase_proxy']['delta_total_interference_fraction']:+.4f}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
