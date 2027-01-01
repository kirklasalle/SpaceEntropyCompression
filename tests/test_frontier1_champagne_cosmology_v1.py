"""Regression tests for Candidate-A/B-agnostic EMRF Frontier 1 v1 cosmology evaluation."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from emergent_matter_model.emrf_registry import get_command, run_command
from tools.evaluate_frontier1_champagne_cosmology import (
    MODEL_ORDER,
    horizon_entropy_distances,
    horizon_entropy_zero_const_distances,
    lcdm_distances,
    madau_dickinson_psi,
    solve_sfrd_conversion_ode,
    timescape_F_analytic,
    timescape_F_diff_integral,
    timescape_distances,
    verify_synthetic_models,
)

ROOT = Path(__file__).resolve().parents[1]
PREREG_PATH = ROOT / "research" / "preregistrations" / "frontier1_champagne_cosmology_v1.json"
RESULT_PATH = (
    ROOT / "results" / "real_data_followup" / "frontier1_champagne_cosmology_v1_2026-12-31.json"
)
PREREG_SHA256 = "96166b64d2d1498a8668460e998c63a632bd450ddc67012a0bbb98482e5a0912"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def test_frontier1_preregistration_lock_and_agnostic_scope() -> None:
    assert PREREG_PATH.is_file()
    assert _sha256(PREREG_PATH) == PREREG_SHA256
    doc = json.loads(PREREG_PATH.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False
    assert doc["blinded_at_freeze"] is False
    assert set(doc["models"].keys()) == set(MODEL_ORDER)


def test_timescape_identities_and_eds_limit() -> None:
    for fv0 in (0.1, 0.5, 0.76, 0.9):
        u_vals = np.array([0.05, 0.25, 0.6, 0.95], dtype=np.float64)
        q_vals = timescape_F_diff_integral(u_vals, fv0)
        a_vals = np.array(
            [
                timescape_F_analytic(1.0, fv0) - timescape_F_analytic(float(u) ** (1.0 / 3.0), fv0)
                for u in u_vals
            ],
            dtype=np.float64,
        )
        assert float(np.max(np.abs(q_vals - a_vals))) < 1e-12

    z = np.array([0.2, 0.8, 1.5, 2.3], dtype=np.float64)
    dm_ts, dh_ts = timescape_distances(z, 1e-6, exact_root=True)
    dm_eds = 2.0 * (1.0 - (1.0 + z) ** (-0.5))
    dh_eds = (1.0 + z) ** (-1.5)
    assert float(np.max(np.abs(dm_ts - dm_eds))) < 1e-5
    assert float(np.max(np.abs(dh_ts - dh_eds))) < 1e-5

    dm_low, _ = timescape_distances(np.array([1e-5]), 0.76, exact_root=True)
    assert abs(float((1.0 + 1e-5) * dm_low[0] / 1e-5) - 1.0) < 1e-5


def test_horizon_entropy_nested_limits() -> None:
    z = np.array([0.1, 0.5, 1.2, 2.33], dtype=np.float64)
    dm0, dh0 = lcdm_distances(z, 0.30)
    res_3a = horizon_entropy_distances(z, 0.30, 1.0)
    assert res_3a is not None
    assert float(np.max(np.abs(res_3a[0] - dm0))) < 1e-13
    assert float(np.max(np.abs(res_3a[1] - dh0))) < 1e-13

    res_zc = horizon_entropy_zero_const_distances(z, 1.0)
    assert res_zc is not None
    assert float(np.max(np.abs(res_zc[1] - (1.0 + z) ** (-1.5)))) < 1e-14


def test_sfrd_conversion_ode_shooting_positivity_and_conservation() -> None:
    xi, sol, bc_resid = solve_sfrd_conversion_ode(0.30, z_max=20.0)
    assert xi > 0.0
    assert abs(bc_resid) < 1e-10
    z_grid = np.linspace(0.0, 20.0, 100)
    ym_c, yde = sol.sol(z_grid)
    assert np.all(ym_c > 0.0)
    assert np.all(yde >= -1e-9)
    # y_de monotonically decreases with increasing z (grows with cosmic time)
    assert np.all(np.diff(yde) <= 1e-10)
    for zi in (0.1, 0.5, 1.5, 3.0):
        ym_i, yde_i = sol.sol(zi)
        ez_i = math.sqrt(max(float(ym_i) * (1.0 + zi) ** 3 + float(yde_i), 1e-12))
        psi_i = float(madau_dickinson_psi(zi))
        dym = xi * psi_i / ((1.0 + zi) * ez_i)
        dyde = -xi * ((1.0 + zi) ** 2) * psi_i / ez_i
        assert abs((1.0 + zi) ** 3 * dym + dyde) < 1e-12


def test_synthetic_verification_gate() -> None:
    syn = verify_synthetic_models()
    assert syn["all_passed"] is True
    assert syn["candidate_a_b_agnostic"] is True
    assert syn["candidate_confirmed"] is False


def test_live_frontier1_v1_result_artifact() -> None:
    assert RESULT_PATH.is_file()
    doc = json.loads(RESULT_PATH.read_text(encoding="utf-8"))
    assert doc["candidate_a_b_agnostic"] is True
    assert doc["candidate_confirmed"] is False
    assert doc["blinded_at_freeze"] is False
    assert doc["provenance"]["preregistration_sha256"] == PREREG_SHA256
    assert doc["synthetic_verification"]["all_passed"] is True
    assert doc["baseline_parity_checks"]["all_passed"] is True

    primary = doc["primary_joint_fit_desi_dr2_plus_pantheon"]
    assert primary["n_total"] == 1603
    assert set(primary["models"].keys()) == set(MODEL_ORDER)
    for mid in MODEL_ORDER:
        m = primary["models"][mid]
        assert math.isfinite(m["chi2_total"])
        assert "des_dovekie" in m["zero_shot_holdouts"]
        assert "union3_unity" in m["zero_shot_holdouts"]
        assert len(doc["desi_dr2_bin_residuals"][mid]) == 13

    sec = doc["secondary_sensitivity_diagnostics"]
    for label in (
        "desi_dr2_only",
        "pantheon_plus_only",
        "des_dovekie_only",
        "union3_only",
        "desi_plus_dovekie",
        "desi_plus_union3",
    ):
        assert set(sec[label].keys()) == set(MODEL_ORDER)


def test_cli_command_registered_and_help_executes() -> None:
    cmd = get_command("evaluate-frontier1-champagne")
    assert cmd.available is True
    res = run_command("evaluate-frontier1-champagne", ["--help"], timeout=30, capture=True)
    assert res["returncode"] == 0
