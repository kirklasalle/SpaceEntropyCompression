"""Regression tests for Candidate-A/B-agnostic EMRF Frontier 1 v3 (Stage 3)."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from emergent_matter_model.emrf_registry import get_command, run_command
from tools.evaluate_frontier1_v3_stage3 import CLOSURES, verify_synthetic_stage3

ROOT = Path(__file__).resolve().parents[1]
PREREG_V3 = ROOT / "research" / "preregistrations" / "frontier1_v3_stage3_perturbations_growth.json"
RESULT_V3 = (
    ROOT
    / "results"
    / "real_data_followup"
    / "frontier1_v3_stage3_perturbations_growth_2026-12-31.json"
)
PREREG_V3_SHA256 = "e872297375a299f32f51d49a388eb63ef10fa0f346b4f5fec5e1f852b6a8f947"
STAGE2_SHA256 = "0e46d02d29d0d6a3326dacf67ecb3bb55a51efaba1e642c06cecf9b1cd5329c1"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def test_stage3_preregistration_lock_and_agnostic_scope() -> None:
    assert PREREG_V3.is_file()
    assert _sha256(PREREG_V3) == PREREG_V3_SHA256
    doc = json.loads(PREREG_V3.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False
    assert doc["blinded_at_freeze"] is False
    assert doc["frozen_stage2_background_source"]["sha256"] == STAGE2_SHA256


def test_stage3_synthetic_and_camb_growth_gate() -> None:
    syn = verify_synthetic_stage3()
    assert syn["all_passed"] is True
    assert syn["candidate_a_b_agnostic"] is True
    assert syn["candidate_confirmed"] is False
    if syn["checks"]["camb_available"]:
        assert syn["checks"]["camb_fsigma8_max_rel_err"] < 0.005


def test_stage3_live_result_artifact() -> None:
    assert RESULT_V3.is_file()
    doc = json.loads(RESULT_V3.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False
    assert doc["blinded_at_freeze"] is False
    assert doc["provenance"]["preregistration_sha256"] == PREREG_V3_SHA256
    assert doc["provenance"]["stage2_background_sha256"] == STAGE2_SHA256
    assert doc["synthetic_verification"]["all_passed"] is True

    closures = doc["closures"]
    assert set(closures.keys()) == set(CLOSURES)
    for cid in CLOSURES:
        m = closures[cid]
        assert math.isfinite(m["chi2_growth_total"])
        assert len(m["eboss_dr16_fsigma8"]) == 5
        assert len(m["lensing_and_fs_anchors"]) == 4

    assert len(doc["m4_adiabatic_scale_dependent_table"]) == 4
    c2_vals = [r["c_eff2"] for r in doc["m4_effective_sound_speed_scan"]["rows"]]
    assert c2_vals == sorted(c2_vals)


def test_stage3_cli_registered_and_help_executes() -> None:
    cmd = get_command("evaluate-frontier1-v3-stage3")
    assert cmd.available is True
    res = run_command("evaluate-frontier1-v3-stage3", ["--help"], timeout=30, capture=True)
    assert res["returncode"] == 0
