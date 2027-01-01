"""Tests for Candidate-A/B-agnostic EMRF Frontier 1 v4 (FDM & Bianconi GfE audit)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.evaluate_frontier1_champagne_cosmology import sha256_file  # noqa: E402
from tools.evaluate_frontier1_v4_fdm import (  # noqa: E402
    DEFAULT_OUTPUT,
    DEFAULT_PREREG,
    soliton_core_radius_kpc,
    verify_synthetic_v4,
)


def test_preregistration_invariants_and_pinned_hashes() -> None:
    prereg = json.loads(DEFAULT_PREREG.read_text(encoding="utf-8"))
    assert prereg["candidate_a_b_agnostic"] is True
    assert prereg["candidate_confirmed"] is False
    assert prereg["blinded_at_freeze"] is False
    assert (
        prereg["bianconi_gfe_theoretical_readiness_audit"]["status"]
        == "deferred_theoretical_closure_not_fabricated"
    )
    for key in ("frozen_stage2_background_source", "frozen_stage3_perturbation_source"):
        cfg = prereg[key]
        fp = ROOT / cfg["logical_path"]
        assert fp.exists(), f"Missing frozen source: {fp}"
        assert sha256_file(fp) == cfg["sha256"]


def test_synthetic_fdm_verification_gates_pass() -> None:
    syn = verify_synthetic_v4()
    assert syn["all_passed"] is True
    assert syn["candidate_a_b_agnostic"] is True
    assert syn["candidate_confirmed"] is False
    chk = syn["checks"]
    assert chk["cdm_limit_f0_rel_err"] < 1.0e-9
    assert chk["cdm_limit_m1e10_rel_err"] < 1.0e-9
    assert 65.0 < chk["k_jeans_m1e22_z0_Mpc_inv"] < 75.0
    assert chk["hbg_half_mode_rel_err_vs_4p5"] < 0.05
    assert chk["wkb_continuity_ok"] is True
    assert chk["monotonic_in_mass_ok"] is True
    assert chk["monotonic_in_cold_fraction_ok"] is True


def test_live_v4_artifact_provenance_and_catch22() -> None:
    assert DEFAULT_OUTPUT.exists(), "Run emrf run evaluate-frontier1-v4-fdm first"
    doc = json.loads(DEFAULT_OUTPUT.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False

    prov = doc["provenance"]
    assert prov["preregistration_sha256"] == sha256_file(DEFAULT_PREREG)
    assert prov["evaluator_sha256"] == sha256_file(ROOT / prov["evaluator_path"])
    assert prov["stage2_background_sha256"] == sha256_file(ROOT / prov["stage2_background_path"])
    assert prov["stage3_perturbation_sha256"] == sha256_file(ROOT / prov["stage3_perturbation_path"])

    summ = doc["pure_fdm_summary"]
    assert summ["n_masses_tested"] == 23
    assert summ["n_pure_fdm_solving_cores_and_passing_all_bounds"] == 0
    assert summ["n_pure_fdm_solving_cores_and_lss_and_lya"] == 0
    assert summ["fdm_catch_22_confirmed"] is True

    # At Lyman-alpha and UFD lower bounds, soliton core is far below dwarf core scale (0.5 kpc)
    assert soliton_core_radius_kpc(2.0e-20, 1.0e9) < 0.05
    assert soliton_core_radius_kpc(3.0e-19, 1.0e9) < 0.01

    # Mixed dark matter allows small wave fractions where pure FDM (f_psi=1.0) is falsified
    rows_27 = {r["f_psi"]: r for r in doc["mixed_fdm_grid"]["rows"] if abs(r["log10_m_psi_eV"] + 27.0) < 1e-6}
    assert rows_27[1.0]["passes_stage3_lss_gate"] is False
    assert rows_27[0.01]["passes_stage3_lss_gate"] is True

    assert (
        doc["bianconi_gfe_theoretical_readiness_audit"]["status"]
        == "deferred_theoretical_closure_not_fabricated"
    )


def test_v4_cli_dry_run_and_verify_synthetic_exit_zero() -> None:
    for flag in ("--dry-run", "--verify-synthetic"):
        cp = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "evaluate_frontier1_v4_fdm.py"), flag],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        assert cp.returncode == 0, f"{flag} failed: {cp.stderr or cp.stdout}"
