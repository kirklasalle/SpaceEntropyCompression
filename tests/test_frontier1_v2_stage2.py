"""Regression tests for Candidate-A/B-agnostic EMRF Frontier 1 v2 (Stage 2)."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from emergent_matter_model.emrf_registry import get_command, run_command
from tools.evaluate_frontier1_v2_stage2 import (
    MODEL_ORDER,
    evaluate_model_state,
    verify_synthetic_stage2,
)

ROOT = Path(__file__).resolve().parents[1]
PREREG_V2 = ROOT / "research" / "preregistrations" / "frontier1_champagne_cosmology_v2_stage2.json"
RESULT_V2 = (
    ROOT
    / "results"
    / "real_data_followup"
    / "frontier1_v2_stage2_cmb_viscous_exchange_2026-12-31.json"
)
PREREG_V2_SHA256 = "161bb6a3224f31a83c443c28811a0e66080597835d03a7d418cf14ce4713e1d0"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def test_stage2_preregistration_lock_and_agnostic_scope() -> None:
    assert PREREG_V2.is_file()
    assert _sha256(PREREG_V2) == PREREG_V2_SHA256
    doc = json.loads(PREREG_V2.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False
    assert doc["blinded_at_freeze"] is False
    assert set(doc["models"].keys()) == set(MODEL_ORDER)


def test_stage2_synthetic_and_camb_calibration_gate() -> None:
    syn = verify_synthetic_stage2()
    assert syn["all_passed"] is True
    assert syn["candidate_a_b_agnostic"] is True
    assert syn["candidate_confirmed"] is False
    chk = syn["checks"]
    if chk["camb_available"]:
        assert chk["camb_max_rel_err_rstar"] < 5e-4
        assert chk["camb_max_rel_err_rdrag"] < 5e-4
        assert chk["camb_max_diff_100thetastar_sigma"] < 0.15


def test_stage2_nested_limits_and_viscous_fluid_behavior() -> None:
    z = np.array([0.2, 0.7, 1.5, 2.33], dtype=np.float64)
    st0 = evaluate_model_state("M0_flat_lcdm", (67.44, 0.02223, 0.1192), z, [z], high_acc=True)
    st3a = evaluate_model_state(
        "M3A_horizon_entropy_equipartition", (67.44, 0.02223, 0.1192, 1.0), z, [z], high_acc=True
    )
    st5 = evaluate_model_state(
        "M5_bidirectional_dark_exchange", (67.44, 0.02223, 0.1192, 0.0), z, [z], high_acc=True
    )
    assert st0 is not None and st3a is not None and st5 is not None
    assert float(np.max(np.abs(st3a["dm_bao"] - st0["dm_bao"]))) < 1e-10
    assert float(np.max(np.abs(st5["dm_bao"] - st0["dm_bao"]))) < 1e-10
    assert abs(st5["r_drag_Mpc"] - st0["r_drag_Mpc"]) < 1e-10

    st4 = evaluate_model_state(
        "M4_bulk_viscous_dark_fluid", (67.5, 0.02223, 0.69, -0.55), z, [z], high_acc=True
    )
    assert st4 is not None
    assert st4["extra"]["derived_w_eff_0"] < -0.5
    assert abs(st4["extra"]["derived_w_eff_z1090"]) < 0.05
    assert st4["extra"]["derived_positive_entropy_rate"] is True


def test_stage2_live_result_artifact() -> None:
    assert RESULT_V2.is_file()
    doc = json.loads(RESULT_V2.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False
    assert doc["blinded_at_freeze"] is False
    assert doc["provenance"]["preregistration_sha256"] == PREREG_V2_SHA256
    assert doc["synthetic_verification"]["all_passed"] is True

    primary = doc["primary_joint_fit_desi_pantheon_cmb"]
    assert primary["n_total"] == 1606
    assert set(primary["models"].keys()) == set(MODEL_ORDER)
    m0 = primary["models"]["M0_flat_lcdm"]
    assert 66.0 < m0["params"]["H0"] < 70.5
    assert 0.021 < m0["params"]["omb"] < 0.024
    assert 0.114 < m0["params"]["omc"] < 0.124
    assert m0["chi2_cmb"] < 10.0

    for mid in MODEL_ORDER:
        m = primary["models"][mid]
        assert math.isfinite(m["chi2_total"])
        assert len(m["cmb_pulls"]) == 3
        assert len(doc["desi_dr2_bin_residuals"][mid]) == 13
        assert "des_dovekie" in m["zero_shot_holdouts"]
        assert "union3_unity" in m["zero_shot_holdouts"]

    sec = doc["secondary_sensitivity_diagnostics"]
    for label in ("desi_plus_dovekie_plus_cmb", "desi_plus_union3_plus_cmb"):
        assert set(sec[label].keys()) == set(MODEL_ORDER)


def test_stage2_cli_registered_and_help_executes() -> None:
    cmd = get_command("evaluate-frontier1-v2-stage2")
    assert cmd.available is True
    res = run_command("evaluate-frontier1-v2-stage2", ["--help"], timeout=30, capture=True)
    assert res["returncode"] == 0
