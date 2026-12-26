"""Path 1B prototype: strictly non-negative Multi-Gaussian Expansion (MGE) deprojection.

Model-only prototype inspired by MaNGA DynPop DR17 v2 (GAL-007, Paper VII).
Guarantees rho_*(R, z) >= 0 everywhere mathematically without Abel inversion.
Does NOT parse observed SPARC velocities and does NOT authorize any observational fit.
"""

from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy.integrate import quad
from scipy.optimize import nnls

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import candidate_a_option3_reconstruction as reconstruction  # noqa: E402
from tools.evaluate_candidate_a_all_options import sha256  # noqa: E402

FloatArray = NDArray[np.float64]
DEFAULT_OUTPUT = ROOT / "results" / "candidate_a_option3_v2_mge_prototype_2026-12-25.json"
RAW_NEGATIVE_ABEL_GALAXIES = (
    "IC2574", "NGC2403", "NGC2841", "NGC2976",
    "NGC3198", "NGC3521", "NGC5055", "NGC6946",
)


def fit_mge_surface_density(
    radii_pc: FloatArray,
    sigma_msun_pc2: FloatArray,
    *,
    n_gauss: int = 14,
) -> tuple[FloatArray, FloatArray]:
    """Fit a strictly non-negative sum of face-on Gaussians via NNLS.

    Model: Sigma(R) = sum_j I_j * exp(-R^2 / (2 * s_j^2)) with I_j >= 0.
    """
    r = np.asarray(radii_pc, dtype=np.float64)
    y = np.asarray(sigma_msun_pc2, dtype=np.float64)
    if r.ndim != 1 or y.shape != r.shape or len(r) < 3:
        raise ValueError("MGE fit requires aligned 1D arrays with at least 3 rings")
    if np.any(r <= 0) or np.any(y < 0) or not np.all(np.isfinite(r)) or not np.all(np.isfinite(y)):
        raise ValueError("MGE fit requires finite positive radii and nonnegative surface density")

    s_min = 0.5 * float(np.min(r))
    s_max = 1.5 * float(np.max(r))
    sigmas = np.geomspace(s_min, s_max, n_gauss, dtype=np.float64)
    design = np.exp(-0.5 * (r[:, None] / sigmas[None, :]) ** 2)

    # Mild relative weighting prevents outer low-Sigma rings from being ignored while keeping inner bulge accurate.
    scale = np.maximum(y, 1e-2 * float(np.max(y)) if float(np.max(y)) > 0 else 1.0)
    weights_nnls, _ = nnls(design / scale[:, None], y / scale)
    return np.asarray(weights_nnls, dtype=np.float64), sigmas


def mge_projected_surface(
    r_pc: FloatArray | float,
    weights: FloatArray,
    sigmas_pc: FloatArray,
) -> FloatArray:
    """Exact analytic face-on projected surface density Sigma(R) >= 0."""
    r = np.atleast_1d(np.asarray(r_pc, dtype=np.float64))
    return np.sum(
        weights[None, :] * np.exp(-0.5 * (r[:, None] / sigmas_pc[None, :]) ** 2),
        axis=1,
    )


def mge_density_3d(
    r_pc: FloatArray | float,
    z_pc: FloatArray | float,
    weights: FloatArray,
    sigmas_pc: FloatArray,
    q_axis: float,
) -> FloatArray:
    """Exact analytic axisymmetric oblate MGE 3-D volume density rho(R, z) >= 0.

    For intrinsic flattening q_axis = c/a in (0, 1], face-on projection satisfies:
      int_{-inf}^{+inf} rho(R, z) dz = sum_j I_j * exp(-R^2 / (2 s_j^2)).
    """
    if not math.isfinite(q_axis) or not 0.0 < q_axis <= 1.0:
        raise ValueError(f"q_axis must satisfy 0 < q <= 1, got {q_axis!r}")
    r, z = np.broadcast_arrays(np.asarray(r_pc, dtype=np.float64), np.asarray(z_pc, dtype=np.float64))
    sz = q_axis * sigmas_pc
    norm = weights / (np.sqrt(2.0 * math.pi) * sz)
    arg = -0.5 * ((r[..., None] / sigmas_pc) ** 2 + (z[..., None] / sz) ** 2)
    return np.asarray(np.sum(norm * np.exp(arg), axis=-1), dtype=np.float64)


def run_prototype(root: Path = ROOT) -> dict[str, Any]:
    protocol = reconstruction.verify_inputs(root)
    primary_names = list(protocol["population"]["primary"])
    name_set = set(primary_names)
    profiles = reconstruction.load_profiles(root, name_set)
    geometries = reconstruction.load_geometry(root, name_set)

    rows: list[dict[str, Any]] = []
    max_quad_proj_err = 0.0
    for name in primary_names:
        src = reconstruction.build_source(profiles[name], geometries[name], "low")
        radii = src.radii_pc
        stars_sigma = src.sigma[0]
        # Representative oblate stellar disk flattening from source z0 / h_R (bounded in (0.05, 1.0]).
        q_est = float(np.clip(src.z0_pc / max(src.scale_pc, 1.0), 0.05, 1.0))
        weights, sigmas = fit_mge_surface_density(radii, stars_sigma, n_gauss=14)
        pred_surf = mge_projected_surface(radii, weights, sigmas)
        fit_rms_rel = float(
            np.sqrt(np.mean(((pred_surf - stars_sigma) / np.maximum(stars_sigma, 1e-6)) ** 2))
        )

        # Verify analytic deprojection via numeric vertical quadrature int_{-inf}^{+inf} rho dz.
        worst_q_err = 0.0
        sample_radii = [float(radii[0]), float(radii[len(radii) // 2]), float(radii[-1])]
        for rr in sample_radii:
            target = float(mge_projected_surface(rr, weights, sigmas)[0])
            if target <= 0.0:
                continue
            z_max = 12.0 * q_est * float(np.max(sigmas))
            val, _ = quad(
                lambda z, rr=rr, w=weights, s=sigmas, q=q_est: float(
                    mge_density_3d(rr, z, w, s, q)
                ),
                0.0,
                z_max,
                epsabs=1e-12,
                epsrel=1e-12,
                limit=200,
            )
            rel_err = abs(2.0 * val - target) / target
            worst_q_err = max(worst_q_err, rel_err)
        max_quad_proj_err = max(max_quad_proj_err, worst_q_err)

        # Sample dense (R, z) grid to assert strict non-negativity.
        r_grid, z_grid = np.meshgrid(np.linspace(0.0, float(radii[-1]), 32), np.linspace(0.0, float(src.z0_pc) * 4.0, 16))
        rho_grid = mge_density_3d(r_grid, z_grid, weights, sigmas, q_est)
        rho_min = float(np.min(rho_grid))

        rows.append(
            {
                "galaxy": name,
                "previously_failed_raw_abel_bulge": name in RAW_NEGATIVE_ABEL_GALAXIES,
                "n_rings": int(len(radii)),
                "n_active_gaussians": int(np.count_nonzero(weights > 0)),
                "q_axis_used": q_est,
                "fit_rms_rel_error": fit_rms_rel,
                "min_3d_density_msun_pc3": rho_min,
                "strictly_nonnegative": bool(rho_min >= 0.0 and np.all(weights >= 0.0)),
                "numeric_projection_max_rel_err": float(worst_q_err),
            }
        )

    return {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "model_only_mge_prototype_not_fit",
        "fit_authorized": False,
        "observed_velocities_parsed": False,
        "summary": {
            "galaxies_evaluated": len(rows),
            "all_strictly_nonnegative": bool(all(r["strictly_nonnegative"] for r in rows)),
            "previously_failing_abel_galaxies_resolved": sum(
                1 for r in rows if r["previously_failed_raw_abel_bulge"] and r["strictly_nonnegative"]
            ),
            "max_numeric_projection_rel_err": float(max_quad_proj_err),
            "median_fit_rms_rel_error": float(np.median([r["fit_rms_rel_error"] for r in rows])),
        },
        "galaxies": rows,
        "provenance": {
            "mge_module_sha256": sha256(Path(__file__)),
            "frozen_protocol_v1_sha256": reconstruction.PROTOCOL_SHA256,
        },
    }


def main() -> int:
    payload = run_prototype(ROOT)
    DEFAULT_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    DEFAULT_OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {DEFAULT_OUTPUT} (sha256={sha256(DEFAULT_OUTPUT)})")
    print(json.dumps(payload["summary"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
