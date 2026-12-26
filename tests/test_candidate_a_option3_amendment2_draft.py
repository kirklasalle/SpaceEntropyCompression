from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from tools import candidate_a_option3_reconstruction as reconstruction

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "results" / "candidate_a_option3_amendment2_draft_check_2026-12-25.json"


def test_outer_log_slope_preserves_default_raise_and_supports_opt_in_truncate() -> None:
    radii = np.array([1000.0, 2000.0, 3000.0], dtype=np.float64)
    rising = np.array([10.0, 8.0, 12.0], dtype=np.float64)
    with pytest.raises(ValueError, match="not decaying"):
        reconstruction.outer_log_slope(radii, rising)
    assert reconstruction.outer_log_slope(radii, rising, allow_truncate=True) is None


def test_pava_nonincreasing_and_spherical_bulge_nonnegative() -> None:
    raw = np.array([10.0, 8.0, 12.0, 6.0, 7.0, 2.0], dtype=np.float64)
    monotone = reconstruction._pava_nonincreasing(raw)
    assert np.all(np.diff(monotone) <= 1e-15)
    assert np.isclose(np.sum(monotone), np.sum(raw))

    radii = np.array([500.0, 1000.0, 1500.0, 2500.0, 4000.0, 6000.0], dtype=np.float64)
    sigma = np.array([250.0, 180.0, 220.0, 90.0, 40.0, 15.0], dtype=np.float64)
    _, bulge_sigma, _, bulge_rho = reconstruction.spherical_bulge_profile(
        radii, sigma, 2000.0, 7000.0, regularize_bulge=True
    )
    assert np.all(np.diff(bulge_sigma) <= 1e-15)
    assert np.all(bulge_rho >= 0.0)


def test_amendment2_draft_artifact_is_model_only_and_passes_checks() -> None:
    assert ARTIFACT.is_file(), "Run tools/validate_candidate_a_option3_amendment2_draft.py first"
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    assert payload["evidence_class"] == "model_only_amendment2_draft_check"
    assert payload["fit_authorized"] is False
    assert payload["observed_velocities_parsed"] is False
    summary = payload["summary"]
    assert summary["check_a_outer_tail_truncation"]["draft_constructed_valid"] == 20
    assert summary["check_a_outer_tail_truncation"]["all_pass"] is True
    assert summary["check_b_pava_spherical_bulge"]["pava_nonnegative_cases"] == 20
    assert summary["check_b_pava_spherical_bulge"]["all_pass"] is True
    assert summary["check_c_gal006_dm_free_co_scale_height"]["all_pass"] is True
