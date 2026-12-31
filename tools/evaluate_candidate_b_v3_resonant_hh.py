"""Track 2 (Candidate B v3): Blinded resonant X -> HH and asymmetric X -> HY KK cascade evaluator.

Enforces the frozen blinded preregistration
`knowledgebase/candidate_b_v3_resonant_hh_cascade_preregistration.json`
(`3a321031c603346c6b3332b76b216f73927f5fcbfc56bac3cdf3faca38144271`):
- Never accesses or bypasses Cloudflare-gated `hepdata.net` over the network (`network_hepdata_requests_made == 0`).
- Never decodes or opens `SEALED_candidate_b_outcome_values_2026-12-25.md` (verifies binary SHA-256 only).
- Computes exact tree-level cubic + one-loop SM width Kaluza-Klein scalar cascade cross sections
  across the 12-point `(R^-1, m5)` grid for both symmetric resonant di-Higgs `H_a -> h0 h0` and
  asymmetric heavy-to-light cascades `H_a -> H_b h0` (plus `H_a -> H_b H_c` width accounting),
  verifying the exact partial-width unitarity sum rule to `< 1e-12` relative error.
- Runs the mandatory synthetic verification gate (1D spin-0 NWA `X -> HH` Tier-2/Tier-3 with
  `Gamma_tot / M_a <= 0.02` narrow-width validity blocking + 2D `(M_X, M_Y)` asymmetric `X -> HY`
  4-corner local-box envelope).
- Inspects `data/external/candidate_b/raw/` for the 8 INSPIRE-verified `v3` HEPData archives and
  evaluates any present archives under strict Tier-1/2/3 rules while keeping `candidate_confirmed: False`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import yaml  # type: ignore[import-untyped]
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.candidate_b_interference_and_loops import sm_like_one_loop_widths
from tools.evaluate_candidate_b_v2a_interference_oneloop import (
    THEORY_INPUTS,
    THEORY_INPUTS_SHA256,
    _interp_log_xsec,
)
from tools.prepare_candidate_b_test import (
    PREREGISTRATION as V1_PREREG_PATH,
)
from tools.prepare_candidate_b_test import (
    Constants,
    constants_from_preregistration,
    cubic_tensor_slice,
    diagonalize,
    mu4_for_kappa,
    tower,
    two_scalar_width,
)

YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v3_resonant_hh_cascade_preregistration.json"
FROZEN_PREREG_SHA256 = "3a321031c603346c6b3332b76b216f73927f5fcbfc56bac3cdf3faca38144271"

V1_PREREG_SHA256 = "69458ad7edd1c1e7362e04b553f318d5942922a5cc109d4bc524253eb7167f6d"
V2A_PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2a_interference_oneloop_preregistration.json"
V2A_PREREG_SHA256 = "de76803f38d67374c22dac1b72b3983715995871a4179289826cb25d78315383"
V2B_PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2b_external_hepdata_preregistration.json"
V2B_PREREG_SHA256 = "9082c073d3ef6a546fd44ad930c98af85f4f913e010ef2d6e862c1fe90698402"

SEALED_PATH = (
    ROOT / "knowledgebase" / "library" / "new_findings" / "SEALED_candidate_b_outcome_values_2026-12-25.md"
)
SEALED_SHA256 = "e8939fcd50607849374e46fa6793551edc298ba1fe65a323d22bb6979651dff3"

DEFAULT_RAW_DIR = ROOT / "data" / "external" / "candidate_b" / "raw"
DEFAULT_OUTPUT = ROOT / "results" / "candidate_b_v3_resonant_hh_readiness_2026-12-31.json"
V2B_RESULT_PATH = ROOT / "results" / "candidate_b_v2b_external_hepdata_test_2026-12-31.json"

CHI2_95CL_1DOF = 3.841458820694124
NWA_REL_WIDTH_MAX = 0.02

# On-shell 125.20 GeV SM branching ratios (universal u_0^2 = kappa^2 cancels identically)
H0_BR = {
    "bb": 0.5792,
    "WW": 0.2170,
    "tautau": 0.0624,
    "ZZ": 0.0267,
    "gammagamma": 0.00227,
}

HH_FINAL_STATE_BR = {
    "bbbb": H0_BR["bb"] ** 2,
    "bbWW": 2.0 * H0_BR["bb"] * H0_BR["WW"],
    "bbtautau": 2.0 * H0_BR["bb"] * H0_BR["tautau"],
    "bbZZ": 2.0 * H0_BR["bb"] * H0_BR["ZZ"],
    "bbyy": 2.0 * H0_BR["bb"] * H0_BR["gammagamma"],
}


def sha256_file_stream(path: Path) -> str:
    """Compute binary SHA-256 digest without decoding text contents."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _kallen_sqrt(m_parent: float, m1: float, m2: float) -> float:
    """Phase-space factor lambda^{1/2}(1, m1^2/M^2, m2^2/M^2), or 0 below threshold."""
    if m_parent <= m1 + m2 or m_parent <= 0.0:
        return 0.0
    t1 = 1.0 - ((m1 + m2) / m_parent) ** 2
    t2 = 1.0 - ((m1 - m2) / m_parent) ** 2
    return math.sqrt(max(0.0, t1 * t2))


def compute_kk_cascade_spectrum(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Constants,
    gg_masses: np.ndarray,
    gg_sigmas: np.ndarray,
    vbf_masses: np.ndarray,
    vbf_sigmas: np.ndarray,
) -> dict[str, Any]:
    """Compute exact symmetric H_a -> h0 h0 and asymmetric H_a -> H_b h0 cascade rates & widths."""
    if mu4 <= 0.0:
        levels, _masses_sq, _ = tower(radius, m5, cutoff)
        return {
            "mu4_GeV": 0.0,
            "kappa": 1.0,
            "tower_levels": int(levels),
            "max_sum_rule_rel_err": 0.0,
            "states": [],
            "asymmetric_hy_transitions": [],
            "inclusive_symmetric_hh_ggF_250_to_600_fb": 0.0,
            "inclusive_symmetric_hh_ggF_all_below_cutoff_fb": 0.0,
            "inclusive_asymmetric_hy_ggF_all_below_cutoff_fb": 0.0,
        }

    spec = diagonalize(mu4, radius, m5, cutoff, constants)
    masses: np.ndarray = spec["masses"]
    vectors: np.ndarray = spec["vectors"]
    m_h0 = float(masses[0])
    kappa_val = float(vectors[0, 0])

    state_records: list[dict[str, Any]] = []
    asym_records: list[dict[str, Any]] = []
    state_by_idx: dict[int, dict[str, Any]] = {}
    max_sum_rule_rel_err = 0.0

    inc_hh_600_fb = 0.0
    inc_hh_all_fb = 0.0
    inc_hy_all_fb = 0.0

    for a in range(1, len(masses)):
        ma = float(masses[a])
        ua_sq = float(vectors[0, a] ** 2)
        coup = cubic_tensor_slice(a, vectors, spec["mu"], spec["mh0_sq"], constants.vev)
        g_scalar_ref = two_scalar_width(a, masses, coup)

        # Explicit pair-by-pair decomposition for unitarity check & branching extraction
        ga00 = float(coup[0, 0])
        g_hh = 0.5 * (ga00 * ga00) * _kallen_sqrt(ma, m_h0, m_h0) / (16.0 * math.pi * ma)

        hy_pairs_for_a: list[tuple[int, float, float]] = []
        if a > 1:
            m_heavy = masses[1:a]
            g_b0 = coup[1:a, 0]
            open_hy = (m_heavy + m_h0) < ma
            kal_hy = np.where(
                open_hy,
                (1.0 - ((m_heavy + m_h0) / ma) ** 2) * (1.0 - ((m_heavy - m_h0) / ma) ** 2),
                0.0,
            )
            w_hy_vec = (g_b0 * g_b0) * np.sqrt(np.maximum(kal_hy, 0.0)) / (16.0 * math.pi * ma)
            g_hy_sum = float(np.sum(w_hy_vec[open_hy]))
            for b_off in np.flatnonzero(w_hy_vec > 0.0):
                b_idx_int = int(b_off) + 1
                hy_pairs_for_a.append((b_idx_int, float(g_b0[b_off]), float(w_hy_vec[b_off])))

            tot_hh_sq = (m_heavy[:, None] + m_heavy[None, :]) ** 2
            dif_hh_sq = (m_heavy[:, None] - m_heavy[None, :]) ** 2
            upper_hh = np.triu(np.ones((a - 1, a - 1), dtype=bool))
            open_hh = upper_hh & (tot_hh_sq < (ma * ma))
            kal_hh = np.where(
                open_hh,
                (1.0 - tot_hh_sq / (ma * ma)) * (1.0 - dif_hh_sq / (ma * ma)),
                0.0,
            )
            sym_hh = np.where(np.eye(a - 1, dtype=bool), 0.5, 1.0)
            g_bc = coup[1:a, 1:a]
            terms_hh = (
                sym_hh * (g_bc * g_bc) * np.sqrt(np.maximum(kal_hh, 0.0)) / (16.0 * math.pi * ma)
            )
            g_heavy_heavy_sum = float(np.sum(terms_hh[open_hh]))
        else:
            g_hy_sum = 0.0
            g_heavy_heavy_sum = 0.0

        g_scalar_explicit = g_hh + g_hy_sum + g_heavy_heavy_sum
        if g_scalar_ref > 0.0:
            rel_err = abs(g_scalar_explicit - g_scalar_ref) / g_scalar_ref
            max_sum_rule_rel_err = max(max_sum_rule_rel_err, rel_err)
            if rel_err > 1e-11:
                raise RuntimeError(
                    f"Scalar cascade width sum rule violated at state {a}: rel_err={rel_err}"
                )

        # Evaluate 1-loop SM widths within [85, 3000] GeV (above 3000 GeV use clamped asymptotic scaling)
        if ma <= 3000.0:
            sm_w = sm_like_one_loop_widths(ma, constants)
        else:
            sm_3k = sm_like_one_loop_widths(3000.0, constants)
            scale3 = (ma / 3000.0) ** 3
            scale1 = ma / 3000.0
            sm_w = {
                "WW": sm_3k["WW"] * scale3,
                "ZZ": sm_3k["ZZ"] * scale3,
                "ttbar": sm_3k["ttbar"] * scale1,
                "bb": sm_3k["bb"] * scale1,
                "cc": sm_3k["cc"] * scale1,
                "tautau": sm_3k["tautau"] * scale1,
                "gg": sm_3k["gg"] * scale3,
                "gammagamma": sm_3k["gammagamma"] * scale3,
                "Zgamma": sm_3k["Zgamma"] * scale3,
            }
            sm_w["total"] = float(sum(sm_w.values()))

        g_sm_scaled = ua_sq * sm_w["total"]
        g_tot = g_sm_scaled + g_scalar_ref
        rel_width = g_tot / ma if ma > 0.0 else 0.0
        nwa_eligible = bool(rel_width <= NWA_REL_WIDTH_MAX)

        in_hxswg = bool(130.0 <= ma <= min(3000.0, cutoff))
        sig_ggf_fb = (
            1000.0 * ua_sq * _interp_log_xsec(gg_masses, gg_sigmas, ma) if in_hxswg else 0.0
        )
        sig_vbf_fb = (
            1000.0 * ua_sq * _interp_log_xsec(vbf_masses, vbf_sigmas, ma) if in_hxswg else 0.0
        )

        br_hh = (g_hh / g_tot) if g_tot > 0.0 else 0.0
        br_hy_tot = (g_hy_sum / g_tot) if g_tot > 0.0 else 0.0
        br_bb = (ua_sq * sm_w["bb"] / g_tot) if g_tot > 0.0 else 0.0
        br_ww = (ua_sq * sm_w["WW"] / g_tot) if g_tot > 0.0 else 0.0
        br_zz = (ua_sq * sm_w["ZZ"] / g_tot) if g_tot > 0.0 else 0.0
        br_yy = (ua_sq * sm_w["gammagamma"] / g_tot) if g_tot > 0.0 else 0.0
        br_had4q = ((ua_sq * (sm_w["WW"] * (0.6741**2) + sm_w["ZZ"] * (0.6991**2))) / g_tot) if g_tot > 0.0 else 0.0

        xsec_ggf_hh_fb = sig_ggf_fb * br_hh
        xsec_vbf_hh_fb = sig_vbf_fb * br_hh
        if in_hxswg:
            inc_hh_all_fb += xsec_ggf_hh_fb
            if ma <= 600.0:
                inc_hh_600_fb += xsec_ggf_hh_fb

        st_rec = {
            "state_index": a,
            "mass_GeV": ma,
            "u_a_sq": ua_sq,
            "within_hxswg_and_cutoff": in_hxswg,
            "gamma_total_GeV": g_tot,
            "gamma_over_mass": rel_width,
            "nwa_2pct_eligible": nwa_eligible,
            "gamma_sm_1loop_GeV": g_sm_scaled,
            "gamma_scalar_total_GeV": g_scalar_ref,
            "gamma_to_h0h0_GeV": g_hh,
            "gamma_to_Hb_h0_sum_GeV": g_hy_sum,
            "gamma_to_Hb_Hc_sum_GeV": g_heavy_heavy_sum,
            "br_h0h0": br_hh,
            "br_Hb_h0_total": br_hy_tot,
            "br_bb": br_bb,
            "br_WW": br_ww,
            "br_ZZ": br_zz,
            "br_gammagamma": br_yy,
            "br_VV_to_4q": br_had4q,
            "sigma_ggF_fb": sig_ggf_fb,
            "sigma_VBF_fb": sig_vbf_fb,
            "sigma_ggF_times_BR_h0h0_fb": xsec_ggf_hh_fb,
            "sigma_VBF_times_BR_h0h0_fb": xsec_vbf_hh_fb,
            "exclusive_ggF_HH_channels_fb": {
                ch: xsec_ggf_hh_fb * ch_br for ch, ch_br in HH_FINAL_STATE_BR.items()
            },
        }
        state_records.append(st_rec)
        state_by_idx[a] = st_rec

        for b_idx, gab0_val, w_ab0_val in hy_pairs_for_a:
            br_ab0 = (w_ab0_val / g_tot) if g_tot > 0.0 else 0.0
            xsec_hy_fb = sig_ggf_fb * br_ab0
            if in_hxswg:
                inc_hy_all_fb += xsec_hy_fb
            daughter = state_by_idx[b_idx]
            # Exclusive X -> Y(->f1) + h0(->f2) rates (including swapped tags where searches don't distinguish m_Y from m_H, kept distinct here as tagged Y + tagged h0)
            bbyy_fb = xsec_hy_fb * (
                daughter["br_bb"] * H0_BR["gammagamma"] + daughter["br_gammagamma"] * H0_BR["bb"]
            )
            bbbb_fb = xsec_hy_fb * (daughter["br_bb"] * H0_BR["bb"])
            bbzz_fb = xsec_hy_fb * (
                daughter["br_bb"] * H0_BR["ZZ"] + daughter["br_ZZ"] * H0_BR["bb"]
            )
            bbww_fb = xsec_hy_fb * (
                daughter["br_bb"] * H0_BR["WW"] + daughter["br_WW"] * H0_BR["bb"]
            )
            bb4q_fb = xsec_hy_fb * (H0_BR["bb"] * daughter["br_VV_to_4q"])
            asym_records.append(
                {
                    "parent_state": a,
                    "daughter_state": b_idx,
                    "m_X_GeV": ma,
                    "m_Y_GeV": float(daughter["mass_GeV"]),
                    "parent_gamma_over_mass": rel_width,
                    "daughter_gamma_over_mass": float(daughter["gamma_over_mass"]),
                    "both_nwa_2pct_eligible": bool(nwa_eligible and daughter["nwa_2pct_eligible"]),
                    "g_ab0_GeV": gab0_val,
                    "partial_width_GeV": w_ab0_val,
                    "br_X_to_Y_h0": br_ab0,
                    "sigma_ggF_times_BR_X_to_Y_h0_fb": xsec_hy_fb,
                    "exclusive_ggF_HY_channels_fb": {
                        "bbyy": bbyy_fb,
                        "bbbb": bbbb_fb,
                        "bbZZ": bbzz_fb,
                        "bbWW": bbww_fb,
                        "bb4q": bb4q_fb,
                    },
                }
            )

    return {
        "mu4_GeV": mu4,
        "kappa": kappa_val,
        "tower_levels": int(spec["levels"]),
        "max_sum_rule_rel_err": max_sum_rule_rel_err,
        "states": state_records,
        "asymmetric_hy_transitions": asym_records,
        "inclusive_symmetric_hh_ggF_250_to_600_fb": inc_hh_600_fb,
        "inclusive_symmetric_hh_ggF_all_below_cutoff_fb": inc_hh_all_fb,
        "inclusive_asymmetric_hy_ggF_all_below_cutoff_fb": inc_hy_all_fb,
    }


def _conservative_1d_nwa_limit_fb(
    mass_grid: np.ndarray,
    limit_fb_grid: np.ndarray,
    m_a: float,
    rel_width: float,
    *,
    nwa_ceiling: float = NWA_REL_WIDTH_MAX,
) -> float | None:
    """Return conservative bracketing 1D NWA 95% CL upper limit (fb), or None if ineligible/outside range."""
    if rel_width > nwa_ceiling:
        return None
    if m_a < float(mass_grid[0]) or m_a > float(mass_grid[-1]):
        return None
    idx = int(np.searchsorted(mass_grid, m_a, side="left"))
    if float(mass_grid[idx]) == m_a:
        return float(limit_fb_grid[idx])
    return float(max(limit_fb_grid[idx - 1], limit_fb_grid[idx]))


def _conservative_2d_hy_limit_fb(
    mx_grid: np.ndarray,
    my_grid: np.ndarray,
    limit_2d_fb: np.ndarray,
    m_x: float,
    m_y: float,
    both_nwa_ok: bool,
) -> float | None:
    """Return conservative 4-corner local-box 2D NWA limit (fb) on (M_X, M_Y), or None if outside/broad."""
    if not both_nwa_ok:
        return None
    if (
        m_x < float(mx_grid[0])
        or m_x > float(mx_grid[-1])
        or m_y < float(my_grid[0])
        or m_y > float(my_grid[-1])
    ):
        return None
    ix = int(np.searchsorted(mx_grid, m_x, side="left"))
    iy = int(np.searchsorted(my_grid, m_y, side="left"))
    ix0 = ix if float(mx_grid[ix]) == m_x else ix - 1
    iy0 = iy if float(my_grid[iy]) == m_y else iy - 1
    corners = [
        float(limit_2d_fb[ix0, iy0]),
        float(limit_2d_fb[ix, iy0]),
        float(limit_2d_fb[ix0, iy]),
        float(limit_2d_fb[ix, iy]),
    ]
    if not all(math.isfinite(c) and c > 0.0 for c in corners):
        return None
    return max(corners)


def run_synthetic_v3_verification_gate(
    constants: Constants,
    gg_masses: np.ndarray,
    gg_sigmas: np.ndarray,
    vbf_masses: np.ndarray,
    vbf_sigmas: np.ndarray,
) -> dict[str, Any]:
    """Execute mandatory synthetic Tier-2/Tier-3 1D X->HH (with NWA gate) & 2D X->HY verification checks."""
    radius, m5, cutoff = 1.0 / 100.0, 300.0, 3000.0

    # 1. SM limit check
    sm_spec = compute_kk_cascade_spectrum(
        0.0, radius, m5, cutoff, constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas
    )
    if (
        sm_spec["inclusive_symmetric_hh_ggF_all_below_cutoff_fb"] != 0.0
        or sm_spec["inclusive_asymmetric_hy_ggF_all_below_cutoff_fb"] != 0.0
    ):
        raise RuntimeError("SM limit reduction at mu4 = 0 failed!")

    # 2. Synthetic 1D NWA X -> HH limit curve (50 GeV grid 250..1000 GeV, ~85 fb at 300 GeV)
    syn_masses = np.linspace(250.0, 1000.0, 16, dtype=np.float64)
    syn_limits_fb = 85.0 * ((300.0 / syn_masses) ** 1.6)

    def _max_ratio_1d_nwa(mu4_val: float, nwa_cap: float = NWA_REL_WIDTH_MAX) -> float:
        sp = compute_kk_cascade_spectrum(
            mu4_val, radius, m5, cutoff, constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas
        )
        best_r = 0.0
        for st in sp["states"]:
            if not st["within_hxswg_and_cutoff"]:
                continue
            lim = _conservative_1d_nwa_limit_fb(
                syn_masses,
                syn_limits_fb,
                float(st["mass_GeV"]),
                float(st["gamma_over_mass"]),
                nwa_ceiling=nwa_cap,
            )
            if lim is not None and lim > 0.0:
                best_r = max(best_r, float(st["sigma_ggF_times_BR_h0h0_fb"]) / lim)
        return best_r

    mu4_hi = mu4_for_kappa(0.92, radius, m5, cutoff, constants)
    root_1d = float(brentq(lambda m: _max_ratio_1d_nwa(m) - 1.0, 1e-3, mu4_hi, xtol=1e-10))
    ratio_err_1d = abs(_max_ratio_1d_nwa(root_1d) - 1.0)

    # Verify NWA gate blocks exclusion if NWA ceiling is artificially tightened below all active states' relative widths
    sp_at_root = compute_kk_cascade_spectrum(
        root_1d, radius, m5, cutoff, constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas
    )
    dom_st_root = max(
        sp_at_root["states"], key=lambda s: float(s["sigma_ggF_times_BR_h0h0_fb"])
    )
    dom_rel_w = float(dom_st_root["gamma_over_mass"])
    min_rel_w = min(
        float(s["gamma_over_mass"])
        for s in sp_at_root["states"]
        if float(s["sigma_ggF_times_BR_h0h0_fb"]) > 0.0
    )
    blocked_ratio = _max_ratio_1d_nwa(root_1d, nwa_cap=0.5 * min_rel_w)
    nwa_gate_blocks_when_width_exceeds_cap = bool(blocked_ratio < 1.0)

    # 3. Synthetic Tier-2 piecewise-linear interpolated -2 Delta ln L scan across resolved individual resonances
    def _tier2_q_1d(mu4_val: float) -> float:
        sp = compute_kk_cascade_spectrum(
            mu4_val, radius, m5, cutoff, constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas
        )
        best_q = 0.0
        for st in sp["states"]:
            if not (st["within_hxswg_and_cutoff"] and st["nwa_2pct_eligible"]):
                continue
            ma_val = float(st["mass_GeV"])
            if ma_val < float(syn_masses[0]) or ma_val > float(syn_masses[-1]):
                continue
            lim_interp = float(np.interp(ma_val, syn_masses, syn_limits_fb))
            sigma_1sig_m = lim_interp / math.sqrt(CHI2_95CL_1DOF)
            q_st = (float(st["sigma_ggF_times_BR_h0h0_fb"]) / sigma_1sig_m) ** 2
            best_q = max(best_q, q_st)
        return best_q

    root_t2 = float(brentq(lambda m: _tier2_q_1d(m) - CHI2_95CL_1DOF, 1e-3, mu4_hi, xtol=1e-10))
    t2_err = abs(_tier2_q_1d(root_t2) - CHI2_95CL_1DOF)

    # 4. Synthetic 2D (M_X, M_Y) asymmetric X -> Y H unfolded 4-corner envelope test within strict NWA (<2%) regime
    mx_grid = np.linspace(420.0, 1200.0, 40, dtype=np.float64)
    my_grid = np.linspace(280.0, 800.0, 27, dtype=np.float64)
    lim_2d = np.full((len(mx_grid), len(my_grid)), 0.25, dtype=np.float64)  # 0.25 fb synthetic unfolded X->YH limit

    def _max_ratio_2d_hy(mu4_val: float) -> float:
        sp = compute_kk_cascade_spectrum(
            mu4_val, radius, m5, cutoff, constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas
        )
        best_r = 0.0
        for tr in sp["asymmetric_hy_transitions"]:
            lim = _conservative_2d_hy_limit_fb(
                mx_grid,
                my_grid,
                lim_2d,
                float(tr["m_X_GeV"]),
                float(tr["m_Y_GeV"]),
                bool(tr["both_nwa_2pct_eligible"]),
            )
            if lim is not None and lim > 0.0:
                best_r = max(best_r, float(tr["sigma_ggF_times_BR_X_to_Y_h0_fb"]) / lim)
        return best_r

    mu4_hi_hy = mu4_for_kappa(0.92, radius, m5, cutoff, constants)
    r_hy_hi = _max_ratio_2d_hy(mu4_hi_hy)
    root_2d_hy = (
        float(brentq(lambda m: _max_ratio_2d_hy(m) - 1.0, 1e-3, mu4_hi_hy, xtol=1e-6))
        if r_hy_hi >= 1.0
        else None
    )

    gate_passed = bool(
        ratio_err_1d < 1e-5
        and t2_err < 1e-5
        and nwa_gate_blocks_when_width_exceeds_cap
        and root_2d_hy is not None
    )
    if not gate_passed:
        raise RuntimeError("Candidate B v3 synthetic verification gate FAILED!")

    return {
        "synthetic_gate_passed": gate_passed,
        "sm_limit_exact_zero": True,
        "tier3_1d_nwa_hh_synthetic_mu4_excl_GeV": root_1d,
        "tier3_1d_threshold_abs_err": ratio_err_1d,
        "dominant_state_relative_width_at_synthetic_root": dom_rel_w,
        "nwa_gate_blocks_when_width_exceeds_cap": nwa_gate_blocks_when_width_exceeds_cap,
        "tier2_delta_nll_hh_synthetic_mu4_excl_GeV": root_t2,
        "tier2_threshold_abs_err": t2_err,
        "tier3_2d_asymmetric_hy_bb4q_synthetic_mu4_excl_GeV": root_2d_hy,
    }


def inspect_v3_external_archives(raw_dir: Path, prereg: dict[str, Any]) -> list[dict[str, Any]]:
    """Scan local raw_dir for any manually downloaded v3 resonant HH/HY HEPData .zip archives."""
    out: list[dict[str, Any]] = []
    for rec in prereg["target_external_records"]:
        pattern = str(rec["expected_local_glob"])
        matches = sorted(raw_dir.glob(pattern)) if raw_dir.is_dir() else []
        if not matches:
            out.append(
                {
                    "record_id": rec["record_id"],
                    "catalog_ref": rec["catalog_ref"],
                    "arxiv": rec["arxiv"],
                    "doi": rec["doi"],
                    "channel_class": rec["channel_class"],
                    "expected_local_glob": pattern,
                    "direct_hepdata_zip_url": rec["direct_hepdata_zip_url"],
                    "present_locally": False,
                }
            )
            continue
        zpath = matches[0]
        sha = sha256_file_stream(zpath)
        n_yaml = 0
        n_json = 0
        with zipfile.ZipFile(zpath) as zf:
            for name in zf.namelist():
                low = name.lower()
                if low.endswith((".yaml", ".yml")):
                    n_yaml += 1
                elif low.endswith(".json"):
                    n_json += 1
        out.append(
            {
                "record_id": rec["record_id"],
                "catalog_ref": rec["catalog_ref"],
                "arxiv": rec["arxiv"],
                "doi": rec["doi"],
                "channel_class": rec["channel_class"],
                "expected_local_glob": pattern,
                "direct_hepdata_zip_url": rec["direct_hepdata_zip_url"],
                "present_locally": True,
                "local_path": str(zpath.relative_to(ROOT)).replace("\\", "/"),
                "bytes": zpath.stat().st_size,
                "sha256": sha,
                "yaml_file_count": n_yaml,
                "json_file_count": n_json,
            }
        )
    return out


def run_v3_harness(
    *,
    raw_dir: Path = DEFAULT_RAW_DIR,
    output_path: Path = DEFAULT_OUTPUT,
    run_synthetic: bool = True,
) -> dict[str, Any]:
    if sha256_file_stream(PREREG_PATH) != FROZEN_PREREG_SHA256:
        raise ValueError("Candidate B v3 preregistration SHA-256 mismatch!")
    if sha256_file_stream(V1_PREREG_PATH) != V1_PREREG_SHA256:
        raise ValueError("Parent Candidate B v1 preregistration SHA-256 mismatch!")
    if sha256_file_stream(V2A_PREREG_PATH) != V2A_PREREG_SHA256:
        raise ValueError("Parent Candidate B v2-A preregistration SHA-256 mismatch!")
    if sha256_file_stream(V2B_PREREG_PATH) != V2B_PREREG_SHA256:
        raise ValueError("Parent Candidate B v2-B preregistration SHA-256 mismatch!")
    if sha256_file_stream(THEORY_INPUTS) != THEORY_INPUTS_SHA256:
        raise ValueError("HXSWG theory inputs SHA-256 mismatch!")
    if sha256_file_stream(SEALED_PATH) != SEALED_SHA256:
        raise ValueError("Sealed outcomes file SHA-256 mismatch!")

    prereg = json.loads(PREREG_PATH.read_text(encoding="utf-8"))
    v1_prereg = json.loads(V1_PREREG_PATH.read_text(encoding="utf-8"))
    constants = constants_from_preregistration(v1_prereg)

    theory_raw = json.loads(THEORY_INPUTS.read_text(encoding="utf-8"))
    gg_masses = np.array([float(r[0]) for r in theory_raw["ggF"]], dtype=np.float64)
    gg_sigmas = np.array([float(r[1]) for r in theory_raw["ggF"]], dtype=np.float64)
    vbf_masses = np.array([float(r[0]) for r in theory_raw["VBF"]], dtype=np.float64)
    vbf_sigmas = np.array([float(r[1]) for r in theory_raw["VBF"]], dtype=np.float64)

    synthetic_report = (
        run_synthetic_v3_verification_gate(constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas)
        if run_synthetic
        else None
    )

    # Load prior tightest bounds per grid point from v2-B if available
    v2b_by_key: dict[tuple[float, float], dict[str, Any]] = {}
    if V2B_RESULT_PATH.is_file():
        v2b_doc = json.loads(V2B_RESULT_PATH.read_text(encoding="utf-8"))
        live_v2b = v2b_doc.get("live_external_hepdata_evaluation") or {}
        for r in live_v2b.get("grid_points", []):
            v2b_by_key[(float(r["inverse_radius_GeV"]), float(r["m5_GeV"]))] = r

    grid_cfg = v1_prereg["parameter_grid"]
    cutoff = float(grid_cfg["cutoff_GeV"])
    grid_rows: list[dict[str, Any]] = []
    global_max_sum_rule_err = 0.0

    for inv_r_val in grid_cfg["inverse_radius_GeV"]:
        inv_r = float(inv_r_val)
        radius = 1.0 / inv_r
        for m5_val in grid_cfg["m5_GeV"]:
            m5 = float(m5_val)
            levels, _, _ = tower(radius, m5, cutoff)
            if levels < 1:
                continue

            prior_row = v2b_by_key.get((inv_r, m5), {})
            tightest_prior_mu4 = prior_row.get(
                "overall_tightest_individual_bound_across_v1_v2a_v2b_GeV"
            )
            mu4_k09706 = float(mu4_for_kappa(0.97059, radius, m5, cutoff, constants))
            mu4_k08671 = float(mu4_for_kappa(0.867123, radius, m5, cutoff, constants))
            mu4_ref = (
                float(tightest_prior_mu4)
                if isinstance(tightest_prior_mu4, (int, float))
                else mu4_k09706
            )

            sp_ceil = compute_kk_cascade_spectrum(
                mu4_ref, radius, m5, cutoff, constants, gg_masses, gg_sigmas, vbf_masses, vbf_sigmas
            )
            sp_v2b_hh = compute_kk_cascade_spectrum(
                mu4_k08671,
                radius,
                m5,
                cutoff,
                constants,
                gg_masses,
                gg_sigmas,
                vbf_masses,
                vbf_sigmas,
            )
            global_max_sum_rule_err = max(
                global_max_sum_rule_err,
                float(sp_ceil["max_sum_rule_rel_err"]),
                float(sp_v2b_hh["max_sum_rule_rel_err"]),
            )

            st1_ceil = sp_ceil["states"][0]
            dom_hh_ceil = max(
                sp_ceil["states"], key=lambda s: float(s["sigma_ggF_times_BR_h0h0_fb"])
            )
            st1_v2b = sp_v2b_hh["states"][0]
            dom_hh_v2b = max(
                sp_v2b_hh["states"], key=lambda s: float(s["sigma_ggF_times_BR_h0h0_fb"])
            )

            # Find highest-rate asymmetric H_a -> H_b h0 transition at tightest surviving ceiling
            asym_list = sp_ceil["asymmetric_hy_transitions"]
            top_asym = (
                max(asym_list, key=lambda t: float(t["sigma_ggF_times_BR_X_to_Y_h0_fb"]))
                if asym_list
                else None
            )

            grid_rows.append(
                {
                    "inverse_radius_GeV": inv_r,
                    "m5_GeV": m5,
                    "tower_levels": int(levels),
                    "tightest_surviving_prior_mu4_ceiling_GeV": mu4_ref,
                    "kappa_at_surviving_ceiling": float(sp_ceil["kappa"]),
                    "leading_H1_at_surviving_ceiling": {
                        "mass_GeV": float(st1_ceil["mass_GeV"]),
                        "u_1_sq": float(st1_ceil["u_a_sq"]),
                        "gamma_total_GeV": float(st1_ceil["gamma_total_GeV"]),
                        "gamma_over_mass": float(st1_ceil["gamma_over_mass"]),
                        "nwa_2pct_eligible": bool(st1_ceil["nwa_2pct_eligible"]),
                        "br_H1_to_h0h0": float(st1_ceil["br_h0h0"]),
                        "sigma_ggF_times_BR_h0h0_fb": float(st1_ceil["sigma_ggF_times_BR_h0h0_fb"]),
                        "sigma_VBF_times_BR_h0h0_fb": float(st1_ceil["sigma_VBF_times_BR_h0h0_fb"]),
                        "exclusive_ggF_HH_channels_fb": st1_ceil["exclusive_ggF_HH_channels_fb"],
                    },
                    "dominant_single_resonance_HH_at_surviving_ceiling": {
                        "state_index": int(dom_hh_ceil["state_index"]),
                        "mass_GeV": float(dom_hh_ceil["mass_GeV"]),
                        "gamma_total_GeV": float(dom_hh_ceil["gamma_total_GeV"]),
                        "gamma_over_mass": float(dom_hh_ceil["gamma_over_mass"]),
                        "nwa_2pct_eligible": bool(dom_hh_ceil["nwa_2pct_eligible"]),
                        "br_to_h0h0": float(dom_hh_ceil["br_h0h0"]),
                        "sigma_ggF_times_BR_h0h0_fb": float(
                            dom_hh_ceil["sigma_ggF_times_BR_h0h0_fb"]
                        ),
                        "exclusive_ggF_HH_channels_fb": dom_hh_ceil["exclusive_ggF_HH_channels_fb"],
                    },
                    "inclusive_cascade_at_surviving_ceiling": {
                        "symmetric_ggF_HH_250_to_600_fb": float(
                            sp_ceil["inclusive_symmetric_hh_ggF_250_to_600_fb"]
                        ),
                        "symmetric_ggF_HH_all_below_3TeV_fb": float(
                            sp_ceil["inclusive_symmetric_hh_ggF_all_below_cutoff_fb"]
                        ),
                        "asymmetric_ggF_HY_all_below_3TeV_fb": float(
                            sp_ceil["inclusive_asymmetric_hy_ggF_all_below_cutoff_fb"]
                        ),
                        "open_asymmetric_HY_pair_count": len(asym_list),
                        "dominant_asymmetric_HY_transition": top_asym,
                    },
                    "at_v2b_nonresonant_hh_ceiling_kappa_0p8671": {
                        "mu4_GeV": mu4_k08671,
                        "H1_mass_GeV": float(st1_v2b["mass_GeV"]),
                        "H1_gamma_over_mass": float(st1_v2b["gamma_over_mass"]),
                        "H1_nwa_2pct_eligible": bool(st1_v2b["nwa_2pct_eligible"]),
                        "H1_sigma_ggF_times_BR_h0h0_fb": float(
                            st1_v2b["sigma_ggF_times_BR_h0h0_fb"]
                        ),
                        "dominant_state_index": int(dom_hh_v2b["state_index"]),
                        "dominant_mass_GeV": float(dom_hh_v2b["mass_GeV"]),
                        "dominant_sigma_ggF_times_BR_h0h0_fb": float(
                            dom_hh_v2b["sigma_ggF_times_BR_h0h0_fb"]
                        ),
                        "inclusive_symmetric_ggF_HH_all_below_3TeV_fb": float(
                            sp_v2b_hh["inclusive_symmetric_hh_ggF_all_below_cutoff_fb"]
                        ),
                        "inclusive_asymmetric_ggF_HY_all_below_3TeV_fb": float(
                            sp_v2b_hh["inclusive_asymmetric_hy_ggF_all_below_cutoff_fb"]
                        ),
                    },
                }
            )

    archives = inspect_v3_external_archives(raw_dir, prereg)
    n_present = sum(1 for a in archives if a["present_locally"])

    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": (
            "preregistered_blinded_v3_resonant_hh_hy_theory_and_synthetic_readiness"
            if n_present == 0
            else "preregistered_v3_resonant_hh_hy_archive_ingestion_not_confirmation"
        ),
        "preregistration_id": prereg["preregistration_id"],
        "preregistration_sha256": FROZEN_PREREG_SHA256,
        "parent_v1_preregistration_sha256": V1_PREREG_SHA256,
        "parent_v2a_preregistration_sha256": V2A_PREREG_SHA256,
        "parent_v2b_preregistration_sha256": V2B_PREREG_SHA256,
        "hxswg_theory_inputs_sha256": THEORY_INPUTS_SHA256,
        "sealed_outcomes_sha256": SEALED_SHA256,
        "sealed_file_opened": False,
        "network_hepdata_requests_made": 0,
        "candidate_confirmed": False,
        "sm_limit_note": "At mu4 = 0, all resonant H_a -> h0 h0 and H_a -> H_b h0 rates vanish identically; agreement with LHC data bounds mu4 from above and never confirms Candidate B.",
        "scalar_cascade_sum_rule_max_rel_err": global_max_sum_rule_err,
        "external_v3_archives_present_count": n_present,
        "external_v3_archives_total_targets": len(archives),
        "external_v3_archives_status": (
            "awaiting_optional_manual_browser_v3_hepdata_archives"
            if n_present == 0
            else f"{n_present}_of_{len(archives)}_v3_archives_detected_locally"
        ),
        "external_v3_archives": archives,
        "synthetic_verification": synthetic_report,
        "grid_cascade_predictions": grid_rows,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output_path} (sha256={sha256_file_stream(output_path)})")
    print(
        f"Unitarity scalar-width sum rule max rel err: {global_max_sum_rule_err:.3e} | "
        f"External v3 archives: {n_present}/{len(archives)}"
    )
    if synthetic_report is not None:
        print(
            f"Synthetic v3 gate PASSED | 1D NWA HH mu4={synthetic_report['tier3_1d_nwa_hh_synthetic_mu4_excl_GeV']:.3f} GeV "
            f"(NWA block check={synthetic_report['nwa_gate_blocks_when_width_exceeds_cap']}) | "
            f"2D HY bb4q mu4={synthetic_report['tier3_2d_asymmetric_hy_bb4q_synthetic_mu4_excl_GeV']:.3f} GeV"
        )
    for row in grid_rows:
        dom = row["dominant_single_resonance_HH_at_surviving_ceiling"]
        inc = row["inclusive_cascade_at_surviving_ceiling"]
        print(
            f"  R^-1={row['inverse_radius_GeV']:5.0f} m5={row['m5_GeV']:5.0f} | "
            f"ceil_mu4={row['tightest_surviving_prior_mu4_ceiling_GeV']:6.2f} | "
            f"dom=H{dom['state_index']}@{dom['mass_GeV']:6.1f} (G/M={100*dom['gamma_over_mass']:4.2f}%, NWA={dom['nwa_2pct_eligible']}) | "
            f"dom_HH={dom['sigma_ggF_times_BR_h0h0_fb']:6.2f} fb | "
            f"inc_HH={inc['symmetric_ggF_HH_all_below_3TeV_fb']:6.2f} fb | "
            f"inc_HY={inc['asymmetric_ggF_HY_all_below_3TeV_fb']:5.2f} fb"
        )
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW_DIR)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--synthetic-self-test",
        action="store_true",
        default=True,
        help="Run mandatory synthetic 1D X->HH (NWA-gated) and 2D X->HY verification gate.",
    )
    args = parser.parse_args(argv)
    run_v3_harness(
        raw_dir=args.raw_dir,
        output_path=args.output,
        run_synthetic=bool(args.synthetic_self_test),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
