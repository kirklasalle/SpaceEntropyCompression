from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_candidate_b_blinded_readiness_audit_preserves_blinding() -> None:
    path = ROOT / "results" / "candidate_b_blinded_data_readiness_2026-12-25.json"
    assert path.is_file()
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload["evidence_class"] == "blinded_metadata_readiness_audit"
    assert payload["blinding_preserved"] is True
    assert payload["outcome_values_read"] is False
    assert payload["sealed_file_opened"] is False
    cms = payload["local_cms_hig_24_002_zip_audit"]
    assert cms["present"] is True
    for grid in cms["grids_2d_independent_axes_only"].values():
        assert grid["dependent_variables_read"] is False
    assert len(payload["datacite_metadata"]) >= 4
    assert len(payload["inspire_metadata"]) >= 6


def test_draft_preregistrations_are_not_fit_authorized() -> None:
    for rel in (
        "knowledgebase/candidate_b_v2_interference_and_likelihood_preregistration_draft.json",
        "research/preregistrations/gaia_wide_binary_dr4_v1_draft.json",
    ):
        payload = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        assert payload["fit_authorized"] is False
        assert "draft" in payload["status"]


def test_regime_baseline_upgrades_are_baseline_only_and_finite() -> None:
    path = ROOT / "results" / "real_data_followup" / "regime_baseline_upgrades_2026-12-25.json"
    assert path.is_file()
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload["evidence_grade"] == "baseline_only_not_EMRF"
    for key in ("desi_dr2_bao", "des_dovekie_sn5yr", "union3_unity"):
        fit = payload[key]
        assert fit["evidence_grade"] == "baseline_only_not_EMRF"
        assert fit["covariance_used"] is True
        assert math.isfinite(fit["omega_m"]) and 0.1 < fit["omega_m"] < 0.6
        assert math.isfinite(fit["chi2"]) and fit["chi2"] > 0.0
    gw = payload["catalog_summaries"]["gwosc_gwtc_cumulative"]
    assert gw["total_event_keys"] >= 490
    assert any("250114" in k for k in gw["gw250114_keys"])
    assert payload["catalog_summaries"]["bullet_cluster_jwst_sl_2025"]["multiple_image_rows"] == 146
    assert payload["catalog_summaries"]["euclid_dr1_eclipse_lenses"]["candidate_rows"] >= 15000
