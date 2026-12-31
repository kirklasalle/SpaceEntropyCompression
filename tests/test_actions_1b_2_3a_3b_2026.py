"""Regression tests for December 25, 2026 Actions 1B, 2, 3A, and 3B.

Covers:
- Action 1B: Frozen Candidate A Option-3 Fit Execution Authorization & observational SPARC fit artifact.
- Action 2: Frozen live ESA Gaia DR4 wide-binary preregistration, NSS inner-triple attrition, high-gN control gate, and mixture MLE artifact.
- Action 3A: Candidate B exact LO 6-flavor gg -> ZZ quark-box analytic identities, theory benchmark, and frozen v2-A-box 2D comparison artifact.
- Action 3B: Candidate B blinded v2-B HistFactory profile-likelihood synthetic verification gate and sealed outcomes integrity.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

from tools.candidate_b_interference_and_loops import sm_like_one_loop_widths
from tools.candidate_b_quark_box_amplitudes import (
    DEFAULT_CONSTANTS,
    d0_planar_st,
    s_wave_quark_box_amplitudes,
    scalar_triangle_sum_6flavor,
)
from tools.evaluate_candidate_b_v2a_exact_box import (
    BENCHMARK_PATH as CB_BOX_BENCHMARK_PATH,
)
from tools.evaluate_candidate_b_v2a_exact_box import (
    BENCHMARK_SHA256 as CB_BOX_BENCHMARK_SHA256,
)
from tools.evaluate_candidate_b_v2a_exact_box import (
    DEFAULT_OUTPUT as CB_V2A_BOX_RESULT,
)
from tools.evaluate_candidate_b_v2a_exact_box import (
    FROZEN_PREREG_SHA256 as CB_V2A_BOX_PREREG_SHA256,
)
from tools.evaluate_candidate_b_v2a_exact_box import (
    PREREG_PATH as CB_V2A_BOX_PREREG_PATH,
)
from tools.evaluate_candidate_b_v2a_exact_box import (
    SEALED_PATH,
    SEALED_SHA256,
    evaluate_point_ratio_box,
)
from tools.evaluate_candidate_b_v2b_external_hepdata import (
    CHI2_95CL_1DOF,
    HistFactoryWorkspaceModel,
    build_synthetic_histfactory_workspace,
    evaluate_mu4_profile_on_workspace,
)
from tools.evaluate_candidate_b_v2b_external_hepdata import (
    DEFAULT_OUTPUT as CB_V2B_RESULT,
)
from tools.evaluate_candidate_b_v2b_external_hepdata import (
    FROZEN_PREREG_SHA256 as CB_V2B_PREREG_SHA256,
)
from tools.evaluate_candidate_b_v2b_external_hepdata import (
    PREREG_PATH as CB_V2B_PREREG_PATH,
)

ROOT = Path(__file__).resolve().parents[1]

OPTION3_FIT_AUTH_PATH = ROOT / "knowledgebase" / "candidate_a_option3_fit_authorization_2026-12-25.json"
OPTION3_FIT_AUTH_SHA256 = "ce9ffb829b33d10c556ae7b8ae92efa09aae8568bfd130391b8dea1cc73b010b"
OPTION3_FIT_RESULT_PATH = ROOT / "results" / "candidate_a_option3_sparc_fit_2026-12-25.json"

GAIA_DR4_PREREG_PATH = ROOT / "research" / "preregistrations" / "gaia_wide_binary_dr4_v1.json"
GAIA_DR4_PREREG_SHA256 = "e8857868c78f59a5248cc2e32c1164182526a592299da4404863de9988fecdba"
GAIA_DR4_RESULT_PATH = (
    ROOT / "results" / "real_data_followup" / "gaia_dr4_wide_binary_mixture_test_2026-12-25.json"
)
GAIA_DR4_RESULT_SHA256 = "24d41f217d53c06d4c0ba9f374ba2933e16c2cefab2356e1648b94621c4c7556"


def _sha256_stream(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def test_action_1b_option3_fit_authorization_and_result() -> None:
    assert _sha256_stream(OPTION3_FIT_AUTH_PATH) == OPTION3_FIT_AUTH_SHA256
    auth = json.loads(OPTION3_FIT_AUTH_PATH.read_text(encoding="utf-8"))
    assert auth["fit_authorized"] is True
    assert (
        auth["pinned_protocols_and_gates"]["amendment_3_green_validation_artifact"][
            "all_model_only_gates_passed"
        ]
        is True
    )

    assert OPTION3_FIT_RESULT_PATH.is_file()
    res = json.loads(OPTION3_FIT_RESULT_PATH.read_text(encoding="utf-8"))
    assert res["candidate_confirmed"] is False
    assert res["provenance"]["fit_authorization_sha256"] == OPTION3_FIT_AUTH_SHA256
    assert res["outcome"] in ("rejected", "disfavored", "not_rejected", "not_determinable_censoring")
    assert res["secondary_co_profiles_outcome"] in (
        "rejected",
        "disfavored",
        "not_rejected",
        "not_determinable_censoring",
    )
    assert res["gpu_and_v3b_gate"]["v3b_passed_before_velocities_loaded"] is True
    assert res["gpu_and_v3b_gate"]["pre_velocity_v3b_max_rel_err"] < 1e-10
    for env in ("low", "high"):
        for tr in ("T1", "T2"):
            cell = res["primary_10_galaxy_sample"][env][tr]
            assert cell["galaxies"] == 10
            assert cell["points"] == 267
            assert np.isfinite(cell["delta_Q_cons"])
            assert np.isfinite(cell["delta_Q_nested"])


def test_action_2_gaia_dr4_frozen_prereg_and_live_mixture_result() -> None:
    assert _sha256_stream(GAIA_DR4_PREREG_PATH) == GAIA_DR4_PREREG_SHA256
    assert _sha256_stream(GAIA_DR4_RESULT_PATH) == GAIA_DR4_RESULT_SHA256

    res = json.loads(GAIA_DR4_RESULT_PATH.read_text(encoding="utf-8"))
    assert res["candidate_confirmed"] is False
    assert res["provenance"]["preregistration_sha256"] == GAIA_DR4_PREREG_SHA256

    attr = res["dr4_crossmatch_and_hygiene_attrition"]
    assert attr["initial_pinned_pairs"] == 19716
    assert attr["found_in_dr4"] == 19114
    assert attr["recovered_astrometry_from_all_source_astrometry"] == 1349
    assert attr["vetoed_nss_inner_multiple"] == 6826
    assert attr["retained_clean_pairs"] == 9227

    prim = res["primary_clean_dr4_result"]
    assert prim["internal_high_gN_control_gate_passed"] is True
    hi = prim["bins"]["high_control"]
    mid = prim["bins"]["mid_transition"]
    low = prim["bins"]["low_test"]
    assert abs(hi["gamma_hat"] - 1.0) <= 0.03
    assert abs(mid["gamma_hat"] - 1.0) <= 0.01
    assert low["naive_minus_mixture_bias"] > 0.08
    # Removing DR4 NSS inner multiples reduces low-gN gamma_hat vs no-NSS sensitivity check.
    no_nss_low = res["sensitivity_checks"]["ruwe_1.25_without_dr4_nss_veto"]["low_test"]
    assert low["gamma_hat"] < no_nss_low["gamma_hat"]


def test_action_3a_quark_box_identities_and_v2a_exact_box_result() -> None:
    assert _sha256_stream(CB_V2A_BOX_PREREG_PATH) == CB_V2A_BOX_PREREG_SHA256
    assert _sha256_stream(CB_BOX_BENCHMARK_PATH) == CB_BOX_BENCHMARK_SHA256
    assert _sha256_stream(SEALED_PATH) == SEALED_SHA256

    # 1) Zero-momentum scalar box check: D_0(0,0,0,0; m_t^2) * 6 m_t^4 == 1
    mt2 = DEFAULT_CONSTANTS.top_mass**2
    d0_zero = d0_planar_st(1e-8, -1e-8, 0.0, mt2) * 6.0 * (mt2 * mt2)
    assert abs(d0_zero.real - 1.0) < 1e-11

    # 2) High-energy SM longitudinal destructive cancellation at sqrt(s) = 1500 GeV
    m_he = 1500.0
    s_he = m_he * m_he
    mz2 = DEFAULT_CONSTANTS.z_mass**2
    _, a0_box = s_wave_quark_box_amplitudes(m_he)
    ft_he = scalar_triangle_sum_6flavor(np.array([s_he]))[0]
    g_h0 = sm_like_one_loop_widths(DEFAULT_CONSTANTS.higgs_mass)["total"]
    a0_h0 = (
        (s_he - 2.0 * mz2)
        * ft_he
        * s_he
        / (s_he - DEFAULT_CONSTANTS.higgs_mass**2 + 1j * DEFAULT_CONSTANTS.higgs_mass * g_h0)
    )
    assert abs(a0_h0 + a0_box) ** 2 < abs(a0_h0) ** 2

    # 3) Exact SM limit at mu4 = 0
    assert evaluate_point_ratio_box(0.0, 0.01, 150.0, 3000.0, None, {}, {}, {}) == (
        0.0,
        0,
        0,
        False,
        None,
    )

    assert CB_V2A_BOX_RESULT.is_file()
    res = json.loads(CB_V2A_BOX_RESULT.read_text(encoding="utf-8"))
    assert res["preregistration_sha256"] == CB_V2A_BOX_PREREG_SHA256
    assert (
        res["amendment_1_bw_quadrature_sha256"]
        == "b29aceb8ffc8106564f56f6518af0c64c3593294a4d7c61c53ef7d72cc2b7d21"
    )
    assert res["sealed_file_opened"] is False
    assert res["candidate_confirmed"] is False
    assert res["summary"]["total_grid_points"] == 12


def test_action_3b_v2b_blinded_histfactory_verification_and_sealed_hash() -> None:
    assert _sha256_stream(CB_V2B_PREREG_PATH) == CB_V2B_PREREG_SHA256
    assert _sha256_stream(SEALED_PATH) == SEALED_SHA256

    ws_dip, meta_dip = build_synthetic_histfactory_workspace(destructive=True)
    prof_dip = evaluate_mu4_profile_on_workspace(HistFactoryWorkspaceModel(ws_dip), meta_dip)
    assert prof_dip["q_at_mu4_hat"] < 1e-10
    assert prof_dip["mu4_excl_95cl_GeV"] is not None
    assert abs(prof_dip["q_at_mu4_excl"] - CHI2_95CL_1DOF) < 1e-5
    assert prof_dip["net_signal_plus_interference_events_at_excl"] < 0.0

    assert CB_V2B_RESULT.is_file()
    res = json.loads(CB_V2B_RESULT.read_text(encoding="utf-8"))
    assert res["preregistration_sha256"] == CB_V2B_PREREG_SHA256
    assert res["sealed_outcomes_sha256"] == SEALED_SHA256
    assert res["sealed_file_opened"] is False
    assert res["candidate_confirmed"] is False
    assert res["network_hepdata_requests_made"] == 0
    assert res["synthetic_histfactory_verification"]["synthetic_gate_passed"] is True
    if res["external_archives_present_count"] == 4:
        live = res["live_external_hepdata_evaluation"]
        assert live["evaluated"] is True
        assert live["combine_across_separate_experiments_performed"] is False
        assert live["trilinear_identity_g000_over_gSM_minus_kappa_cubed_abs_err"] < 1e-12
        kb = live["per_record_single_h0_kappa_bounds"]
        assert abs(kb["ins3124422_2d_kl_k2v_combined"]["kappa_lo_95cl"] - 0.86711717) < 1e-5
        assert abs(kb["ins3183548_mu_off_zz_ww_combined"]["kappa_lo_95cl"] - 0.80076399) < 1e-5
        assert abs(kb["hepdata_156805_mu_off_nsbi_combined"]["kappa_lo_95cl"] - 0.68886351) < 1e-5
        assert len(live["grid_points"]) == 12
        pt_1000_300 = next(
            r
            for r in live["grid_points"]
            if r["inverse_radius_GeV"] == 1000.0 and r["m5_GeV"] == 300.0
        )
        b_1000_300 = pt_1000_300["v2b_individual_record_bounds_95cl_GeV"]
        assert abs(b_1000_300["ins2942928_cms_heavy_ttbar_gAtt0_tier2"] - 357.00) < 0.5
        assert abs(b_1000_300["ins2942928_cms_heavy_ttbar_withetat_tier3"] - 374.95) < 0.5
