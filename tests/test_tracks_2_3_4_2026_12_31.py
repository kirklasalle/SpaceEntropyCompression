"""Regression tests for December 31, 2026 Tracks 1, 2, 3, and 4 deliverables."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from emrf.data import DataLibrary
from emrf_registry import get_command, run_command

ROOT = Path(__file__).resolve().parents[1]


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def test_track1_catalog_store_and_restore_drill_parity() -> None:
    curated = ROOT / "knowledgebase" / "library" / "data_catalog.json"
    packaged = ROOT / "emergent_matter_model" / "src" / "emrf" / "data" / "data_catalog.json"
    assert curated.read_bytes() == packaged.read_bytes()

    cat_doc = json.loads(curated.read_text(encoding="utf-8"))
    assert len(cat_doc["datasets"]) == 34

    drill_path = ROOT / "knowledgebase" / "library" / "drills" / "restore-2026-12-31.json"
    assert drill_path.is_file()
    drill = json.loads(drill_path.read_text(encoding="utf-8"))
    assert drill["status"] == "passed"
    assert drill["objects_verified"] == 65
    assert drill["holdings_verified"] == 65

    # Local content-addressed store lives in git-ignored data/store/; verify full 65 holdings when populated locally
    holdings_index = ROOT / "data" / "store" / "holdings.json"
    if holdings_index.is_file():
        lib = DataLibrary()
        report = lib.verify()
        assert report["healthy"] is True
        assert report["failed_datasets"] == []
        assert report["managed_holdings"] == 65


def test_track3a_gaia_dr4_hierarchical_triples_and_cassini_artifact() -> None:
    art_path = (
        ROOT
        / "results"
        / "real_data_followup"
        / "gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json"
    )
    assert art_path.is_file()
    doc = json.loads(art_path.read_text(encoding="utf-8"))
    assert doc["candidate_confirmed"] is False
    comp = doc["joint_hypothesis_comparison"]
    h1 = comp["H1_newtonian_plus_long_period_triples_and_dr4_pm_floor"]
    h2 = comp["H2_smooth_unscreened_efe_gravity_without_hidden_triples"]
    assert 0.50 < h1["fraction_of_observed_boost_explained_at_best_fit"] < 0.70
    assert h1["fraction_of_observed_boost_explained_at_tokovinin_prior"] > 1.0
    assert h2["gaussian_tension_sigma_dr4_vs_cassini"] > 4.0
    assert h2["delta_chi2_smooth_efe_minus_newtonian_triples"] > 3.0


def test_track3b_bullet_cluster_jwst_strong_lensing_protocol_and_verdict() -> None:
    proto_path = ROOT / "knowledgebase" / "bullet_cluster_jwst_strong_lensing_protocol_2026-12-31.json"
    assert (
        _sha256(proto_path)
        == "53b886442ccf53c9ef52093b57fe75fe9fe591ab6d11f091af74068fd5201d8c"
    )

    art_path = (
        ROOT / "results" / "real_data_followup" / "bullet_cluster_jwst_lensing_test_2026-12-31.json"
    )
    assert art_path.is_file()
    doc = json.loads(art_path.read_text(encoding="utf-8"))
    assert doc["candidate_confirmed"] is False
    assert doc["provenance"]["protocol_sha256"] == _sha256(proto_path)
    samp = doc["sample_summary"]
    assert samp["total_conjugate_families"] == 55
    assert samp["total_multiple_images"] == 146
    assert samp["western_bullet_subcluster_images"] == 34
    assert 46.5 < samp["bullet_subcluster_bcg_to_xray_offset_arcsec"] < 49.0

    verdict = doc["verdict"]
    assert verdict["delta_bic_baryon_85_15_minus_collisionless_bcg"] > 4000.0
    assert verdict["delta_bic_pure_xray_gas_minus_collisionless_bcg"] > 4500.0
    assert verdict["bic_decisively_rejects_baryon_85_15_and_pure_xray_gas"] is True
    m4 = doc["models"]["M4_exploratory_free_gas_star_weights_diagnostic_only"]
    assert m4["exploratory_not_predictive_confirmation"] is True
    assert m4["fitted_effective_gas_to_bcg_deflection_ratio"] < 0.01


def test_track2_candidate_b_v3_resonant_hh_preregistration_and_readiness() -> None:
    prereg_path = ROOT / "knowledgebase" / "candidate_b_v3_resonant_hh_cascade_preregistration.json"
    assert (
        _sha256(prereg_path)
        == "3a321031c603346c6b3332b76b216f73927f5fcbfc56bac3cdf3faca38144271"
    )

    art_path = ROOT / "results" / "candidate_b_v3_resonant_hh_readiness_2026-12-31.json"
    assert art_path.is_file()
    doc = json.loads(art_path.read_text(encoding="utf-8"))
    assert doc["candidate_confirmed"] is False
    assert doc["sealed_file_opened"] is False
    assert doc["network_hepdata_requests_made"] == 0
    assert (
        doc["sealed_outcomes_sha256"]
        == "e8939fcd50607849374e46fa6793551edc298ba1fe65a323d22bb6979651dff3"
    )
    assert doc["scalar_cascade_sum_rule_max_rel_err"] < 1e-12
    assert doc["synthetic_verification"]["synthetic_gate_passed"] is True
    assert doc["external_v3_archives_total_targets"] == 8
    assert len(doc["grid_cascade_predictions"]) == 12

    # Check (R^-1=1000, m5=300) single narrow resonance H1 rate
    row_1000_300 = next(
        r
        for r in doc["grid_cascade_predictions"]
        if r["inverse_radius_GeV"] == 1000.0 and r["m5_GeV"] == 300.0
    )
    dom = row_1000_300["dominant_single_resonance_HH_at_surviving_ceiling"]
    assert dom["state_index"] == 1
    assert dom["nwa_2pct_eligible"] is True
    assert dom["sigma_ggF_times_BR_h0h0_fb"] > 140.0


def test_track4_new_cli_commands_registered_and_help_executes() -> None:
    for cmd_name in (
        "evaluate-gaia-dr4-triples-cassini",
        "evaluate-bullet-cluster-jwst-lensing",
        "evaluate-candidate-b-v3-hh",
    ):
        cmd = get_command(cmd_name)
        assert cmd.available is True
        res = run_command(cmd_name, ["--help"], timeout=30, capture=True)
        assert res["returncode"] == 0
