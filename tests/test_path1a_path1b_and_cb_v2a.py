from __future__ import annotations

import hashlib
import json
from pathlib import Path

from tools import candidate_a_option3_reconstruction as reconstruction
from tools.evaluate_candidate_b_v2a_interference_oneloop import (
    CMS_ZIP,
    FROZEN_PREREG_SHA256,
    PREREG_PATH,
    THEORY_INPUTS,
    evaluate_point_ratio,
)
from tools.validate_candidate_a_option3 import cpu_v2, model_radii, relative_error

ROOT = Path(__file__).resolve().parents[1]
AMENDMENT_2_PATH = (
    ROOT
    / "knowledgebase"
    / "candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json"
)
AMENDMENT_2_SHA256 = "5d86a74d1b403c07d4ab2f65aa78e3a5bfbff3df7b5ff5ebd1de41ccbb79b0f5"
AMENDMENT_2_RESULT = ROOT / "results" / "candidate_a_option3_amendment2_full_validation_2026-12-25.json"
AMENDMENT_3_PATH = (
    ROOT
    / "knowledgebase"
    / "candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json"
)
AMENDMENT_3_SHA256 = "b3d0223cf42f2974b0c7d7b7df7646c20fe48e10f9d3a1164314aae4ecc2026c"
AMENDMENT_3_RESULT = ROOT / "results" / "candidate_a_option3_amendment3_full_validation_2026-12-25.json"
AMENDMENT_3_RESULT_SHA256 = "062a02bbb3599403601c6a91c2e0afbffb6c76f9d9546931c714992b8642adc6"
MGE_RESULT = ROOT / "results" / "candidate_a_option3_v2_mge_prototype_2026-12-25.json"
CB_V2A_RESULT = ROOT / "results" / "candidate_b_v2a_interference_oneloop_test_2026-12-25.json"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_path1a_amendment2_frozen_and_honest_v3_result() -> None:
    assert _sha256(AMENDMENT_2_PATH) == AMENDMENT_2_SHA256
    am2 = json.loads(AMENDMENT_2_PATH.read_text(encoding="utf-8"))
    assert am2["status"] == "approved_and_frozen_for_model_only_validation"
    assert am2["fit_authorized"] is False
    assert am2["observed_velocities_parsed"] is False

    res = json.loads(AMENDMENT_2_RESULT.read_text(encoding="utf-8"))
    assert res["fit_authorized"] is False
    assert res["observed_velocities_parsed"] is False
    assert res["provenance"]["amendment_2_sha256"] == AMENDMENT_2_SHA256
    gates = res["gates"]
    assert gates["V1_projection"]["pass"] is True
    assert gates["V1_projection"]["combined_sources_valid"] == 240
    assert gates["V2_helium"]["pass"] is True
    assert gates["V3b_gpu_vs_cpu_float64"]["pass"] is True
    assert gates["V3b_gpu_vs_cpu_float64"]["max_rel_err"] < 1e-10
    assert gates["V4_descriptive_model_only"]["status"] == "reported_model_only"
    assert gates["V5_repaired_variants_180_cases"]["pass"] is True

    # Honest V3 outcome: PAVA bulge passes 60/60; outer_exponential_tails flags 6/60 DDO154 cases.
    bulge_errs = [c["rel_err"] for c in res["v3_cases"] if c["variant"] == "spherical_inner_bulge"]
    tail_bad = [
        c for c in res["v3_cases"]
        if c["variant"] == "outer_exponential_tails" and c["rel_err"] >= 0.005
    ]
    assert max(bulge_errs) < 0.005
    assert len(tail_bad) == 6
    assert all(c["galaxy"] == "DDO154" for c in tail_bad)
    assert res["all_model_only_gates_passed"] is False


def test_path1b_mge_prototype_nonnegative_and_exact_projection() -> None:
    res = json.loads(MGE_RESULT.read_text(encoding="utf-8"))
    assert res["evidence_class"] == "model_only_mge_prototype_not_fit"
    assert res["fit_authorized"] is False
    assert res["observed_velocities_parsed"] is False
    summary = res["summary"]
    assert summary["galaxies_evaluated"] == 10
    assert summary["all_strictly_nonnegative"] is True
    assert summary["previously_failing_abel_galaxies_resolved"] == 8
    assert summary["max_numeric_projection_rel_err"] < 1e-10


def test_candidate_b_v2a_frozen_sm_limit_and_results() -> None:
    assert _sha256(PREREG_PATH) == FROZEN_PREREG_SHA256
    assert CMS_ZIP.is_file() and THEORY_INPUTS.is_file()

    # Exact SM limit: mu4 = 0 gives zero heavy-scalar ratio without inspecting tables.
    r_val, n_cov, n_uncov, dom = evaluate_point_ratio(
        0.0, 0.01, 150.0, 3000.0, None, {}, {}, {}
    )
    assert (r_val, n_cov, n_uncov, dom) == (0.0, 0, 0, None)

    res = json.loads(CB_V2A_RESULT.read_text(encoding="utf-8"))
    assert res["preregistration_sha256"] == FROZEN_PREREG_SHA256
    assert res["sealed_file_opened"] is False
    assert res["summary"]["total_grid_points"] == 12
    assert res["summary"]["v2a_not_covered"] == 0
    assert res["summary"]["v2a_stronger_than_rate_bounds"] == 2


def test_path1a_amendment3_frozen_and_all_gates_green() -> None:
    assert _sha256(AMENDMENT_3_PATH) == AMENDMENT_3_SHA256
    am3 = json.loads(AMENDMENT_3_PATH.read_text(encoding="utf-8"))
    assert am3["status"] == "approved_and_frozen_for_model_only_validation"
    assert am3["fit_authorized"] is False
    assert am3["observed_velocities_parsed"] is False

    assert _sha256(AMENDMENT_3_RESULT) == AMENDMENT_3_RESULT_SHA256
    res = json.loads(AMENDMENT_3_RESULT.read_text(encoding="utf-8"))
    assert res["fit_authorized"] is False
    assert res["observed_velocities_parsed"] is False
    assert res["all_model_only_gates_passed"] is True
    assert res["fit_ready_for_pi_execution_order"] is True
    assert res["provenance"]["amendment_2_sha256"] == AMENDMENT_2_SHA256
    assert res["provenance"]["amendment_3_sha256"] == AMENDMENT_3_SHA256

    gates = res["gates"]
    assert gates["V1_projection"]["pass"] is True
    assert gates["V1_projection"]["combined_sources_valid"] == 240
    assert gates["V1_projection"]["max_rel_err"] < 1e-3
    assert gates["V2_helium"]["pass"] is True
    assert gates["V3_quadrature_64_vs_128"]["pass"] is True
    assert gates["V3_quadrature_64_vs_128"]["cases"] == 120
    assert gates["V3_quadrature_64_vs_128"]["max_rel_err"] < 0.005
    assert gates["V3b_gpu_vs_cpu_float64"]["pass"] is True
    assert gates["V3b_gpu_vs_cpu_float64"]["cases"] == 50
    assert gates["V3b_gpu_vs_cpu_float64"]["max_rel_err"] < 1e-10
    assert gates["V4_descriptive_model_only"]["status"] == "reported_model_only"
    assert gates["V4_descriptive_model_only"]["failures"] == 0
    assert gates["V5_repaired_variants_180_cases"]["pass"] is True

    ddo_tail = [
        c["rel_err"]
        for c in res["v3_cases"]
        if c["galaxy"] == "DDO154" and c["variant"] == "outer_exponential_tails"
    ]
    assert len(ddo_tail) == 6
    assert max(ddo_tail) < 2e-4
    assert all(c["rel_err"] < 0.005 for c in res["v3_cases"])

    # Live CPU check on DDO154 confirming opt-in split_tail_at_cutoff resolves step panel boundary.
    profiles = reconstruction.load_profiles(ROOT, {"DDO154"})
    geometries = reconstruction.load_geometry(ROOT, {"DDO154"})
    cols = reconstruction.load_model_columns(ROOT, "DDO154")
    var_am3 = reconstruction.SensitivityVariant(
        "outer_exponential_tails",
        outer_exponential_tails=True,
        truncate_nondecaying_outer_tails=True,
        split_tail_at_cutoff=True,
    )
    src = reconstruction.build_source(profiles["DDO154"], geometries["DDO154"], "high", variant=var_am3)
    assert src.split_tail_at_cutoff is True
    rad = model_radii(cols, src)
    v64 = cpu_v2(src, rad, 2.0, 100.0, 64, "segmented")
    v128 = cpu_v2(src, rad, 2.0, 100.0, 128, "segmented")
    assert relative_error(v64, v128) < 2e-4
