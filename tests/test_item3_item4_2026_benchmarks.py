from __future__ import annotations

import json
import math
from pathlib import Path

from tools.benchmark_gaia_dr4_mixture_likelihood import OUTPUT as DR4_MIX_OUT
from tools.candidate_b_interference_and_loops import (
    OUTPUT as CB_LOOP_OUT,
)
from tools.candidate_b_interference_and_loops import (
    candidate_b_one_loop_spectrum,
    gg_zz_interference_profile,
    sm_like_one_loop_widths,
)

ROOT = Path(__file__).resolve().parents[1]


def test_gaia_dr4_mixture_likelihood_benchmark_artifact() -> None:
    assert DR4_MIX_OUT.is_file()
    payload = json.loads(DR4_MIX_OUT.read_text(encoding="utf-8"))
    assert payload["evidence_class"] == "synthetic_estimator_recovery_benchmark_not_real_dr4_kinematics"
    assert payload["real_dr4_wide_binaries_queried"] is False
    assert payload["fit_authorized"] is False
    assert payload["target_precision_met"] is True
    newt25 = next(r for r in payload["scenarios"] if r["scenario"] == "newtonian_with_25pct_triples")
    assert newt25["naive_median_bias"] >= 0.06
    assert abs(newt25["mixture_mle_bias"]) < 0.015
    assert newt25["mixture_mle"]["sigma_stat_gamma"] < 0.005


def test_candidate_b_sm_width_smoothness_and_sm_limit() -> None:
    w125 = sm_like_one_loop_widths(125.25)
    assert 3.5e-3 <= w125["total"] <= 5.0e-3, f"SM Gamma_tot(125.25) out of range: {w125['total']}"
    w_below = sm_like_one_loop_widths(995.0)["total"]
    w_above = sm_like_one_loop_widths(1005.0)["total"]
    assert math.isfinite(w_below) and math.isfinite(w_above) and w_above > w_below
    assert (w_above - w_below) / w_below < 0.05
    w3000 = sm_like_one_loop_widths(3000.0)["total"]
    assert math.isfinite(w3000) and w3000 > w_above

    # Exact SM limit (kappa = 1.0) -> zero heavy-scalar mixing
    spec_sm = candidate_b_one_loop_spectrum(1.0, 0.005, 400.0, 1200.0)
    assert all(st["u_a_sq"] == 0.0 for st in spec_sm["states"])

    # Non-zero interference exhibits peak-dip sign change across resonance mass
    spec = candidate_b_one_loop_spectrum(0.976, 0.005, 400.0, 1200.0)
    interf = gg_zz_interference_profile(spec)
    assert interf["has_heavy_states"] is True
    assert interf["peak_dip_below_m1_min"] < 0.0 or interf["peak_dip_above_m1_min"] < 0.0
    assert interf["peak_dip_below_m1_max"] > 0.0 or interf["peak_dip_above_m1_max"] > 0.0


def test_candidate_b_theory_benchmark_artifact_is_blinded() -> None:
    assert CB_LOOP_OUT.is_file()
    payload = json.loads(CB_LOOP_OUT.read_text(encoding="utf-8"))
    assert payload["evidence_class"] == "theory_only_blinded_benchmark_no_lhc_data"
    assert payload["outcome_values_read"] is False
    assert payload["sealed_file_opened"] is False
