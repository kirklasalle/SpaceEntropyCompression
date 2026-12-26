"""Full model-only validation of Candidate A Option-3 Amendment 3 (V1-V5 + V3/V3b GPU/CPU).

Pins frozen v1, Amendment 1, Amendment 2, and Amendment 3 SHA-256 hashes.
Under Amendment 3, `outer_exponential_tails` sets `split_tail_at_cutoff=True` so any
truncated-component step discontinuity at `source.cutoff_pc` sits on an exact radial panel
boundary before the semi-infinite rational-map tail panel begins.

Never parses observed SPARC velocities and never runs or authorizes an observational fit.
"""

from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import candidate_a_option3_reconstruction as reconstruction  # noqa: E402
from tools.candidate_a_option3_gpu import (  # noqa: E402
    DeviceSegmentedQuadrature,
    device_info,
    require_gpu,
)
from tools.evaluate_candidate_a_all_options import sha256  # noqa: E402
from tools.validate_candidate_a_option3 import (  # noqa: E402
    cpu_v2,
    model_radii,
    projection_error,
    relative_error,
    run_v4,
    v5_summary,
)

AMENDMENT_1 = (
    ROOT
    / "knowledgebase"
    / "candidate_a_option3_reconstruction_protocol_v1_amendment_1_segmented_quadrature.json"
)
AMENDMENT_1_SHA256 = "d71702204520526730b78f2df0298db272cd1b210572f83e5a6d02aac2898c3c"
AMENDMENT_2 = (
    ROOT
    / "knowledgebase"
    / "candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json"
)
AMENDMENT_2_SHA256 = "5d86a74d1b403c07d4ab2f65aa78e3a5bfbff3df7b5ff5ebd1de41ccbb79b0f5"
AMENDMENT_3 = (
    ROOT
    / "knowledgebase"
    / "candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json"
)
AMENDMENT_3_SHA256 = "b3d0223cf42f2974b0c7d7b7df7646c20fe48e10f9d3a1164314aae4ecc2026c"
AMENDMENT_1_SENSITIVITY_ARTIFACT = (
    ROOT / "results" / "candidate_a_option3_sensitivity_validation_2026-11-04.json"
)
AMENDMENT_1_SENSITIVITY_SHA256 = (
    "b3d502f5b9be54260979e990b82a6dc398a4bc2b1800370eb4a99b4cf3be4654"
)
AMENDMENT_2_FULL_ARTIFACT = (
    ROOT / "results" / "candidate_a_option3_amendment2_full_validation_2026-12-25.json"
)
AMENDMENT_2_FULL_SHA256 = (
    "c9a04b77b41748eedb74d21986e3dc08d116d4f9675614ff528e466526641d2f"
)
OUTPUT = ROOT / "results" / "candidate_a_option3_amendment3_full_validation_2026-12-25.json"

V1_TOL = 1e-3
V3_TOL = 0.005
V3B_TOL = 1e-10


def amendment3_variants() -> tuple[reconstruction.SensitivityVariant, ...]:
    result = []
    for v in reconstruction.sensitivity_variants():
        if v.name == "outer_exponential_tails":
            result.append(
                reconstruction.SensitivityVariant(
                    v.name,
                    outer_exponential_tails=True,
                    truncate_nondecaying_outer_tails=True,
                    split_tail_at_cutoff=True,
                )
            )
        elif v.name == "spherical_inner_bulge":
            result.append(
                reconstruction.SensitivityVariant(
                    v.name,
                    spherical_inner_bulge=True,
                    regularize_bulge=True,
                )
            )
        else:
            result.append(v)
    return tuple(result)


def main() -> int:
    t0 = time.perf_counter()
    protocol = reconstruction.verify_inputs(ROOT)
    for path, expected, label in (
        (AMENDMENT_1, AMENDMENT_1_SHA256, "Amendment 1"),
        (AMENDMENT_2, AMENDMENT_2_SHA256, "Amendment 2"),
        (AMENDMENT_3, AMENDMENT_3_SHA256, "Amendment 3"),
        (AMENDMENT_1_SENSITIVITY_ARTIFACT, AMENDMENT_1_SENSITIVITY_SHA256, "Amendment-1 sensitivity artifact"),
        (AMENDMENT_2_FULL_ARTIFACT, AMENDMENT_2_FULL_SHA256, "Amendment-2 full artifact"),
    ):
        actual = sha256(path)
        if actual != expected:
            raise ValueError(f"{label} SHA-256 mismatch: {actual} != {expected}")

    cp = require_gpu()
    gpu_meta = device_info(cp)

    primary = list(protocol["population"]["primary"])
    name_set = set(primary)
    profiles = reconstruction.load_profiles(ROOT, name_set)
    geometries = reconstruction.load_geometry(ROOT, name_set)
    variants = amendment3_variants()
    repaired_names = ("outer_exponential_tails", "spherical_inner_bulge")
    live_v1_names = {"primary", *repaired_names}

    sources: dict[tuple[str, str, str], reconstruction.Source] = {}
    v1_worst = 0.0
    v1_failures: list[dict[str, Any]] = []
    v1_live_count = 0
    unchanged_built = 0
    for variant in variants:
        for name in primary:
            for env in ("low", "high"):
                try:
                    src = reconstruction.build_source(
                        profiles[name], geometries[name], env, variant=variant
                    )
                    if src.bulge_density is not None and float(np.min(src.bulge_density)) < 0.0:
                        raise ValueError("Negative spherical bulge density")
                    sources[(variant.name, name, env)] = src
                    if variant.name in live_v1_names:
                        err = projection_error(src)
                        v1_worst = max(v1_worst, err)
                        if err >= V1_TOL:
                            raise ValueError(f"Projection error {err} >= {V1_TOL}")
                        v1_live_count += 1
                    else:
                        unchanged_built += 1
                except Exception as exc:
                    v1_failures.append(
                        {"variant": variant.name, "galaxy": name, "envelope": env, "error": str(exc)}
                    )
    print(
        f"V1 done in {time.perf_counter()-t0:.1f}s: live={v1_live_count}/60, "
        f"unchanged_built={unchanged_built}/180, worst={v1_worst:.3e}",
        flush=True,
    )

    v2_pass = all(
        np.allclose(
            sources[("primary", name, "low")].sigma[1],
            np.array([r.hi if r.hi is not None else 0.0 for r in profiles[name].rings])
            * (
                np.cos(np.radians(geometries[name].inclination_deg))
                / np.cos(np.radians(profiles[name].geometry.inclination_deg))
            ),
            rtol=1e-12,
            atol=1e-12,
        )
        for name in primary
    )

    full_grid = [(alpha, log_rho0) for alpha in (0.5, 1.0, 2.0) for log_rho0 in (-4.0, -1.0, 2.0)]
    rep_v3_set = {(0.5, -1.0), (1.0, -1.0), (2.0, 2.0)}
    v3_worst = 0.0
    v3b_worst = 0.0
    v3_cases: list[dict[str, Any]] = []
    v3b_cases: list[dict[str, Any]] = []
    v5_buckets: dict[str, list[dict[str, Any]]] = {vn: [] for vn in repaired_names}

    for name in primary:
        cols = reconstruction.load_model_columns(ROOT, name)
        for env in ("low", "high"):
            t_ge = time.perf_counter()
            p_src = sources[("primary", name, env)]
            p_rad = model_radii(cols, p_src)
            gp64 = DeviceSegmentedQuadrature(
                cp, order=64, r_scale=p_src.scale_pc, z_scale=300.0, gravitational_constant=reconstruction.G
            )
            p_v2_by_pt: dict[tuple[float, float], np.ndarray] = {}
            for alpha, log_rho0 in full_grid:
                p_v2_by_pt[(alpha, log_rho0)] = gp64.evaluate(p_src, p_rad, alpha, 10.0**log_rho0)
            if env == "low":
                cpu_ref = cpu_v2(p_src, p_rad, 1.0, 0.1, 64, "segmented")
                err_b = relative_error(p_v2_by_pt[(1.0, -1.0)], cpu_ref)
                v3b_worst = max(v3b_worst, err_b)
                v3b_cases.append({
                    "variant": "primary", "galaxy": name, "envelope": env,
                    "alpha": 1.0, "log10_rho0": -1.0, "rel_err": err_b,
                })

            for vname in repaired_names:
                v_src = sources[(vname, name, env)]
                v_rad = model_radii(cols, v_src)
                gv64 = DeviceSegmentedQuadrature(
                    cp, order=64, r_scale=v_src.scale_pc, z_scale=300.0, gravitational_constant=reconstruction.G
                )
                gv128 = DeviceSegmentedQuadrature(
                    cp, order=128, r_scale=v_src.scale_pc, z_scale=300.0, gravitational_constant=reconstruction.G
                )
                for alpha, log_rho0 in full_grid:
                    rho0 = 10.0**log_rho0
                    v64 = gv64.evaluate(v_src, v_rad, alpha, rho0)
                    stats = v5_summary(v64, p_v2_by_pt[(alpha, log_rho0)])
                    v5_buckets[vname].append({
                        "galaxy": name, "envelope": env, "alpha": alpha, "log10_rho0": log_rho0, **stats,
                    })
                    if (alpha, log_rho0) in rep_v3_set:
                        v128 = gv128.evaluate(v_src, v_rad, alpha, rho0)
                        err_3 = relative_error(v64, v128)
                        v3_worst = max(v3_worst, err_3)
                        v3_cases.append({
                            "variant": vname, "galaxy": name, "envelope": env,
                            "alpha": alpha, "log10_rho0": log_rho0, "rel_err": err_3,
                        })
                        if (alpha, log_rho0) == (1.0, -1.0):
                            c64 = cpu_v2(v_src, v_rad, alpha, rho0, 64, "segmented")
                            err_b2 = relative_error(v64, c64)
                            v3b_worst = max(v3b_worst, err_b2)
                            v3b_cases.append({
                                "variant": vname, "galaxy": name, "envelope": env,
                                "alpha": alpha, "log10_rho0": log_rho0, "rel_err": err_b2,
                            })
            print(
                f"Completed {name} ({env}) in {time.perf_counter()-t_ge:.1f}s | "
                f"V3_worst={v3_worst:.3e} V3b_worst={v3b_worst:.3e}",
                flush=True,
            )

    v5_repaired = [
        {
            "variant": vn,
            "completed_cases": len(v5_buckets[vn]),
            "expected_cases": 180,
            "max_absolute_delta_vc_kms": float(max(c["max_absolute_delta_vc_kms"] for c in v5_buckets[vn])),
            "max_relative_delta_vc": float(max(c["max_relative_delta_vc"] for c in v5_buckets[vn])),
            "cases": v5_buckets[vn],
        }
        for vn in repaired_names
    ]

    v4_report = run_v4(primary, sources, ROOT, "segmented")
    elapsed = time.perf_counter() - t0
    all_passed = bool(
        v1_live_count == 60
        and unchanged_built == 180
        and not v1_failures
        and v1_worst < V1_TOL
        and v2_pass
        and v3_worst < V3_TOL
        and v3b_worst < V3B_TOL
        and v4_report["status"] == "reported_model_only"
        and all(r["completed_cases"] == 180 for r in v5_repaired)
    )

    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": elapsed,
        "evidence_class": "model_only_amendment3_full_validation_not_fit",
        "fit_authorized": False,
        "observed_velocities_parsed": False,
        "all_model_only_gates_passed": all_passed,
        "fit_ready_for_pi_execution_order": all_passed,
        "provenance": {
            "frozen_protocol_v1_sha256": reconstruction.PROTOCOL_SHA256,
            "amendment_1_sha256": AMENDMENT_1_SHA256,
            "amendment_2_sha256": AMENDMENT_2_SHA256,
            "amendment_3_sha256": AMENDMENT_3_SHA256,
            "amendment_1_prior_sensitivity_sha256": AMENDMENT_1_SENSITIVITY_SHA256,
            "amendment_2_full_artifact_sha256": AMENDMENT_2_FULL_SHA256,
            "reconstruction_module_sha256": sha256(ROOT / "tools" / "candidate_a_option3_reconstruction.py"),
            "gpu_module_sha256": sha256(ROOT / "tools" / "candidate_a_option3_gpu.py"),
            "validator_script_sha256": sha256(Path(__file__)),
        },
        "gpu": gpu_meta,
        "gates": {
            "V1_projection": {
                "live_sources_verified": v1_live_count,
                "live_sources_expected": 60,
                "unchanged_variants_built": unchanged_built,
                "combined_sources_valid": v1_live_count + unchanged_built,
                "expected_sources": 240,
                "max_rel_err": float(v1_worst),
                "threshold": V1_TOL,
                "failures": v1_failures,
                "pass": bool(v1_live_count == 60 and unchanged_built == 180 and not v1_failures and v1_worst < V1_TOL),
            },
            "V2_helium": {"pass": bool(v2_pass)},
            "V3_quadrature_64_vs_128": {
                "cases": len(v3_cases),
                "max_rel_err": float(v3_worst),
                "threshold": V3_TOL,
                "pass": bool(v3_worst < V3_TOL),
                "worst_case": max(v3_cases, key=lambda c: c["rel_err"]),
            },
            "V3b_gpu_vs_cpu_float64": {
                "cases": len(v3b_cases),
                "max_rel_err": float(v3b_worst),
                "threshold": V3B_TOL,
                "pass": bool(v3b_worst < V3B_TOL),
                "worst_case": max(v3b_cases, key=lambda c: c["rel_err"]),
            },
            "V4_descriptive_model_only": {
                "status": v4_report["status"],
                "cases": len(v4_report["cases"]),
                "failures": len(v4_report["failures"]),
            },
            "V5_repaired_variants_180_cases": {
                "combined_variants_complete": "12/12 (10 from Amendment 1 + 2 repaired under Amendments 2-3)",
                "variants": [{k: v for k, v in r.items() if k != "cases"} for r in v5_repaired],
                "pass": all(r["completed_cases"] == 180 for r in v5_repaired),
            },
        },
        "v3_cases": v3_cases,
        "v3b_cases": v3b_cases,
        "v5_repaired_details": v5_repaired,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} (sha256={sha256(OUTPUT)}) in {elapsed:.1f}s", flush=True)
    print(
        json.dumps(
            {
                "all_model_only_gates_passed": all_passed,
                "V1": payload["gates"]["V1_projection"]["max_rel_err"],
                "V2": payload["gates"]["V2_helium"]["pass"],
                "V3": payload["gates"]["V3_quadrature_64_vs_128"]["max_rel_err"],
                "V3b": payload["gates"]["V3b_gpu_vs_cpu_float64"]["max_rel_err"],
                "V4": payload["gates"]["V4_descriptive_model_only"],
                "V5": payload["gates"]["V5_repaired_variants_180_cases"]["variants"],
            },
            indent=2,
        ),
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
