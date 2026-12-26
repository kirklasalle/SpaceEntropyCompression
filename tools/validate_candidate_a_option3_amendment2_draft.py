"""Model-only validation of Candidate A Option-3 Draft Amendment 2 rules.

Does NOT parse observed SPARC velocities and does NOT run or authorize any fit.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import candidate_a_option3_reconstruction as reconstruction  # noqa: E402
from tools.evaluate_candidate_a_all_options import sha256  # noqa: E402
from tools.validate_candidate_a_option3 import projection_error  # noqa: E402

DRAFT_AMENDMENT_2 = (
    ROOT
    / "knowledgebase"
    / "candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json"
)
DEFAULT_OUTPUT = (
    ROOT / "results" / "candidate_a_option3_amendment2_draft_check_2026-12-25.json"
)
GAL_006_H2_HWHM_PC = 79.1  # Kramer et al. (2026) NGC 4565 ALMA CO scale height (DM-free)
PROJECTION_TOL = 1e-3


def run_checks(root: Path = ROOT) -> dict[str, Any]:
    protocol = reconstruction.verify_inputs(root)
    primary_names = list(protocol["population"]["primary"])
    name_set = set(primary_names)
    profiles = reconstruction.load_profiles(root, name_set)
    geometries = reconstruction.load_geometry(root, name_set)

    # Check A: Outer-tail truncation fallback (Draft Amendment 2) vs frozen v1 failure count.
    outer_draft_variant = reconstruction.SensitivityVariant(
        "outer_exponential_tails_truncated_draft",
        outer_exponential_tails=True,
        truncate_nondecaying_outer_tails=True,
    )
    outer_strict_variant = reconstruction.SensitivityVariant(
        "outer_exponential_tails_strict_v1",
        outer_exponential_tails=True,
        truncate_nondecaying_outer_tails=False,
    )
    outer_cases: list[dict[str, Any]] = []
    strict_failures = 0
    outer_max_proj = 0.0
    for name in primary_names:
        for env in ("low", "high"):
            strict_error: str | None = None
            try:
                reconstruction.build_source(
                    profiles[name], geometries[name], env, variant=outer_strict_variant
                )
            except ValueError as exc:
                strict_failures += 1
                strict_error = str(exc)

            src = reconstruction.build_source(
                profiles[name], geometries[name], env, variant=outer_draft_variant
            )
            rel_err = projection_error(src)
            outer_max_proj = max(outer_max_proj, rel_err)
            outer_cases.append(
                {
                    "galaxy": name,
                    "envelope": env,
                    "strict_v1_failed": strict_error is not None,
                    "strict_v1_error": strict_error,
                    "truncated_components": list(src.outer_tail_truncated_components),
                    "outer_log_slopes": [
                        None if s is None else float(s) for s in src.outer_log_slopes
                    ],
                    "projection_max_rel_err": float(rel_err),
                    "projection_pass": bool(rel_err < PROJECTION_TOL),
                }
            )

    # Check B: PAVA spherical-bulge regularization (Draft Amendment 2) vs raw Abel inversion.
    bulge_raw_variant = reconstruction.SensitivityVariant(
        "spherical_inner_bulge_raw_v1",
        spherical_inner_bulge=True,
        regularize_bulge=False,
    )
    bulge_pava_variant = reconstruction.SensitivityVariant(
        "spherical_inner_bulge_pava_draft",
        spherical_inner_bulge=True,
        regularize_bulge=True,
    )
    bulge_cases: list[dict[str, Any]] = []
    raw_negative_galaxies: set[str] = set()
    pava_max_proj = 0.0
    for name in primary_names:
        for env in ("low", "high"):
            raw_src = reconstruction.build_source(
                profiles[name], geometries[name], env, variant=bulge_raw_variant
            )
            raw_min = float(np.min(raw_src.bulge_density))
            if raw_min < 0.0:
                raw_negative_galaxies.add(name)

            pava_src = reconstruction.build_source(
                profiles[name], geometries[name], env, variant=bulge_pava_variant
            )
            pava_min = float(np.min(pava_src.bulge_density))
            nonincreasing_ok = bool(
                np.all(np.diff(pava_src.bulge_surface_sigma) <= 1e-15)
            )
            rel_err = projection_error(pava_src)
            pava_max_proj = max(pava_max_proj, rel_err)
            bulge_cases.append(
                {
                    "galaxy": name,
                    "envelope": env,
                    "raw_min_bulge_density": raw_min,
                    "raw_has_negative": raw_min < 0.0,
                    "pava_min_bulge_density": pava_min,
                    "pava_nonnegative": bool(pava_min >= 0.0),
                    "pava_surface_nonincreasing": nonincreasing_ok,
                    "projection_max_rel_err": float(rel_err),
                    "projection_pass": bool(rel_err < PROJECTION_TOL),
                }
            )

    # Check C: 2026 DM-free vertical H2 prior sensitivity (GAL-006 NGC 4565 ALMA CO HWHM = 79.1 pc).
    primary_variant = reconstruction.SensitivityVariant("primary_marasco2017_h2_64pc")
    gal006_variant = reconstruction.SensitivityVariant(
        "gal006_ngc4565_alma_co_79p1pc", h2_hwhm_pc=GAL_006_H2_HWHM_PC
    )
    h2_cases: list[dict[str, Any]] = []
    h2_max_proj = 0.0
    for name in primary_names:
        for env in ("low", "high"):
            base_src = reconstruction.build_source(
                profiles[name], geometries[name], env, variant=primary_variant
            )
            alt_src = reconstruction.build_source(
                profiles[name], geometries[name], env, variant=gal006_variant
            )
            rel_err = projection_error(alt_src)
            h2_max_proj = max(h2_max_proj, rel_err)
            z0 = np.zeros_like(base_src.radii_pc)
            base_rho = np.asarray(base_src.density(base_src.radii_pc, z0), dtype=np.float64)
            alt_rho = np.asarray(alt_src.density(alt_src.radii_pc, z0), dtype=np.float64)
            mask = base_rho > 0
            ratios = alt_rho[mask] / base_rho[mask]
            h2_cases.append(
                {
                    "galaxy": name,
                    "envelope": env,
                    "projection_max_rel_err": float(rel_err),
                    "projection_pass": bool(rel_err < PROJECTION_TOL),
                    "midplane_density_ratio_min": float(np.min(ratios)) if len(ratios) else 1.0,
                    "midplane_density_ratio_max": float(np.max(ratios)) if len(ratios) else 1.0,
                }
            )

    return {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "model_only_amendment2_draft_check",
        "fit_authorized": False,
        "observed_velocities_parsed": False,
        "provenance": {
            "frozen_protocol_v1_sha256": reconstruction.PROTOCOL_SHA256,
            "draft_amendment_2_path": str(DRAFT_AMENDMENT_2.relative_to(root)).replace("\\", "/"),
            "draft_amendment_2_sha256": sha256(root / DRAFT_AMENDMENT_2.relative_to(root)),
            "reconstruction_module_sha256": sha256(root / "tools" / "candidate_a_option3_reconstruction.py"),
            "validator_script_sha256": sha256(Path(__file__)),
        },
        "summary": {
            "total_galaxy_envelope_cases": len(outer_cases),
            "check_a_outer_tail_truncation": {
                "strict_v1_failures": strict_failures,
                "draft_constructed_valid": len(outer_cases),
                "draft_projection_passes": sum(1 for c in outer_cases if c["projection_pass"]),
                "max_projection_rel_err": float(outer_max_proj),
                "all_pass": bool(
                    len(outer_cases) == 20
                    and all(c["projection_pass"] for c in outer_cases)
                ),
            },
            "check_b_pava_spherical_bulge": {
                "raw_negative_galaxies_count": len(raw_negative_galaxies),
                "raw_negative_galaxies": sorted(raw_negative_galaxies),
                "pava_nonnegative_cases": sum(1 for c in bulge_cases if c["pava_nonnegative"]),
                "pava_nonincreasing_cases": sum(1 for c in bulge_cases if c["pava_surface_nonincreasing"]),
                "pava_projection_passes": sum(1 for c in bulge_cases if c["projection_pass"]),
                "max_projection_rel_err": float(pava_max_proj),
                "all_pass": bool(
                    len(bulge_cases) == 20
                    and all(
                        c["pava_nonnegative"]
                        and c["pava_surface_nonincreasing"]
                        and c["projection_pass"]
                        for c in bulge_cases
                    )
                ),
            },
            "check_c_gal006_dm_free_co_scale_height": {
                "reference_h2_hwhm_pc": 64.0,
                "gal006_h2_hwhm_pc": GAL_006_H2_HWHM_PC,
                "source_citation": "GAL-006 (arXiv:2604.14136): ALMA NGC 4565 CO scale height, DM-free",
                "projection_passes": sum(1 for c in h2_cases if c["projection_pass"]),
                "max_projection_rel_err": float(h2_max_proj),
                "min_midplane_density_ratio": float(
                    min(c["midplane_density_ratio_min"] for c in h2_cases)
                ),
                "max_midplane_density_ratio": float(
                    max(c["midplane_density_ratio_max"] for c in h2_cases)
                ),
                "all_pass": bool(
                    len(h2_cases) == 20 and all(c["projection_pass"] for c in h2_cases)
                ),
            },
        },
        "check_a_cases": outer_cases,
        "check_b_cases": bulge_cases,
        "check_c_cases": h2_cases,
    }


def main() -> int:
    payload = run_checks(ROOT)
    DEFAULT_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    DEFAULT_OUTPUT.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Wrote {DEFAULT_OUTPUT} (sha256={sha256(DEFAULT_OUTPUT)})")
    print(json.dumps(payload["summary"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
