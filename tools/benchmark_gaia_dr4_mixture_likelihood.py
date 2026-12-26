"""Synthetic Gaia DR4 wide-binary 3-component mixture-likelihood recovery benchmark.

Pure synthetic simulation — NO real Gaia DR4 wide-binary velocities are queried or read.
Demonstrates why a raw uncalibrated full-median estimator suffers a spurious Newtonian boost
under residual triple contamination (GAIA-020, Boufourou 2026) and verifies that a joint
3-component mixture MLE recovers gamma_true with sigma_stat(gamma) < 0.005 at N = 20,000.
"""

from __future__ import annotations

import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "gaia_dr4_mixture_likelihood_synthetic_benchmark_2026-12-25.json"

# Calibrated synthetic log(v_tilde) kernel parameters (pure dimensionless benchmark units).
WB_BASE_MU = -0.35
WB_SIGMA_INTRINSIC = 0.36
DR4_SIGMA_MEAS = 0.02
WB_SIGMA_EFF = math.hypot(WB_SIGMA_INTRINSIC, DR4_SIGMA_MEAS)
TRIP_MU = 0.38
TRIP_SIGMA = 0.45
OPT_MU = 1.30
OPT_SIGMA = 0.70

MEDIAN_REF_WB = math.exp(WB_BASE_MU)


def _log_normal_pdf(x: np.ndarray, mu: float, sigma: float) -> np.ndarray:
    """Log-normal PDF for positive projected velocity ratio v_tilde."""
    z = (np.log(x) - mu) / sigma
    return np.exp(-0.5 * z * z) / (x * sigma * math.sqrt(2.0 * math.pi))


def simulate_sample(
    rng: np.random.Generator,
    n_pairs: int,
    gamma_true: float,
    f_triple: float,
    f_opt: float,
) -> np.ndarray:
    """Simulate a 3-component synthetic DR4 low-acceleration wide-binary sample."""
    if not (0.0 <= f_triple < 1.0 and 0.0 <= f_opt < 1.0 and f_triple + f_opt < 1.0):
        raise ValueError("Mixture fractions must be nonnegative and sum to < 1")
    u = rng.random(n_pairs)
    log_v = np.empty(n_pairs, dtype=np.float64)
    wb_mask = u < (1.0 - f_triple - f_opt)
    trip_mask = (~wb_mask) & (u < 1.0 - f_opt)
    opt_mask = ~(wb_mask | trip_mask)

    log_v[wb_mask] = rng.normal(WB_BASE_MU + math.log(gamma_true), WB_SIGMA_EFF, int(np.sum(wb_mask)))
    log_v[trip_mask] = rng.normal(TRIP_MU, TRIP_SIGMA, int(np.sum(trip_mask)))
    log_v[opt_mask] = rng.normal(OPT_MU, OPT_SIGMA, int(np.sum(opt_mask)))
    return np.exp(log_v)


def fit_naive_median(v_tilde: np.ndarray) -> float:
    return float(np.median(v_tilde) / MEDIAN_REF_WB)


def fit_mixture_mle(v_tilde: np.ndarray) -> dict[str, Any]:
    """Jointly estimate (gamma, f_triple, f_opt) by 3-component mixture MLE."""
    p_trip = _log_normal_pdf(v_tilde, TRIP_MU, TRIP_SIGMA)
    p_opt = _log_normal_pdf(v_tilde, OPT_MU, OPT_SIGMA)

    def nll(theta: np.ndarray) -> float:
        gamma, f_t, f_o = float(theta[0]), float(theta[1]), float(theta[2])
        f_wb = 1.0 - f_t - f_o
        if gamma <= 0.5 or f_t < 0.0 or f_o < 0.0 or f_wb <= 0.01:
            return 1e18
        p_wb = _log_normal_pdf(v_tilde, WB_BASE_MU + math.log(gamma), WB_SIGMA_EFF)
        mix = f_wb * p_wb + f_t * p_trip + f_o * p_opt
        return -float(np.sum(np.log(np.maximum(mix, 1e-300))))

    bounds = [(0.70, 2.00), (0.0, 0.60), (0.0, 0.30)]
    x0 = np.array([1.05, 0.15, 0.02], dtype=np.float64)
    res = minimize(nll, x0, method="L-BFGS-B", bounds=bounds, options={"ftol": 1e-12, "gtol": 1e-9})
    if not res.success:
        raise RuntimeError(f"Mixture MLE failed to converge: {res.message}")

    theta_hat = np.asarray(res.x, dtype=np.float64)
    # Central finite-difference Hessian for asymptotic standard error of gamma.
    h = np.array([1e-4, 1e-4, 1e-4], dtype=np.float64)
    f0 = nll(theta_hat)
    hess = np.zeros((3, 3), dtype=np.float64)
    for i in range(3):
        ei = np.zeros(3)
        ei[i] = h[i]
        hess[i, i] = (nll(theta_hat + ei) - 2.0 * f0 + nll(theta_hat - ei)) / (h[i] ** 2)
        for j in range(i + 1, 3):
            ej = np.zeros(3)
            ej[j] = h[j]
            val = (
                nll(theta_hat + ei + ej)
                - nll(theta_hat + ei - ej)
                - nll(theta_hat - ei + ej)
                + nll(theta_hat - ei - ej)
            ) / (4.0 * h[i] * h[j])
            hess[i, j] = hess[j, i] = val
    cov = np.linalg.inv(hess)
    sigma_gamma = float(math.sqrt(max(cov[0, 0], 0.0)))
    return {
        "gamma_hat": float(theta_hat[0]),
        "sigma_stat_gamma": sigma_gamma,
        "f_triple_hat": float(theta_hat[1]),
        "f_opt_hat": float(theta_hat[2]),
        "nll": float(f0),
        "converged": bool(res.success),
    }


def run_benchmark(n_pairs: int = 20_000, seed: int = 20_261_225) -> dict[str, Any]:
    rng = np.random.default_rng(seed)
    scenarios = [
        ("newtonian_with_25pct_triples", 1.00, 0.25, 0.03),
        ("newtonian_clean_5pct_triples", 1.00, 0.05, 0.01),
        ("modified_gravity_mild_1p15", 1.15, 0.25, 0.03),
        ("modified_gravity_strong_1p40", 1.40, 0.25, 0.03),
    ]
    rows: list[dict[str, Any]] = []
    for name, gamma_true, f_t, f_o in scenarios:
        sample = simulate_sample(rng, n_pairs, gamma_true, f_t, f_o)
        naive_gamma = fit_naive_median(sample)
        mle = fit_mixture_mle(sample)
        rows.append(
            {
                "scenario": name,
                "n_pairs": n_pairs,
                "gamma_true": gamma_true,
                "f_triple_true": f_t,
                "f_opt_true": f_o,
                "naive_median_gamma_hat": naive_gamma,
                "naive_median_bias": naive_gamma - gamma_true,
                "mixture_mle": mle,
                "mixture_mle_bias": mle["gamma_hat"] - gamma_true,
                "mixture_mle_z_score": (mle["gamma_hat"] - gamma_true) / max(mle["sigma_stat_gamma"], 1e-12),
            }
        )

    newt_25 = next(r for r in rows if r["scenario"] == "newtonian_with_25pct_triples")
    gate_ok = bool(
        newt_25["naive_median_bias"] >= 0.06
        and all(abs(r["mixture_mle_bias"]) < 0.015 for r in rows)
        and all(r["mixture_mle"]["sigma_stat_gamma"] < 0.008 for r in rows)
        and newt_25["mixture_mle"]["sigma_stat_gamma"] < 0.005
    )

    return {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "synthetic_estimator_recovery_benchmark_not_real_dr4_kinematics",
        "real_dr4_wide_binaries_queried": False,
        "fit_authorized": False,
        "seed": seed,
        "model_assumptions": {
            "wb_base_mu": WB_BASE_MU,
            "wb_sigma_intrinsic": WB_SIGMA_INTRINSIC,
            "dr4_sigma_meas": DR4_SIGMA_MEAS,
            "triple_kernel": {"mu": TRIP_MU, "sigma": TRIP_SIGMA},
            "optical_pair_kernel": {"mu": OPT_MU, "sigma": OPT_SIGMA},
        },
        "target_precision_met": gate_ok,
        "scenarios": rows,
    }


def main() -> int:
    payload = run_benchmark()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    digest = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    print(f"Wrote {OUTPUT} (sha256={digest})")
    print(json.dumps({
        "target_precision_met": payload["target_precision_met"],
        "scenarios": [
            {
                "scenario": r["scenario"],
                "gamma_true": r["gamma_true"],
                "naive_bias": round(r["naive_median_bias"], 4),
                "mle_gamma": round(r["mixture_mle"]["gamma_hat"], 4),
                "mle_sigma": round(r["mixture_mle"]["sigma_stat_gamma"], 5),
                "mle_bias": round(r["mixture_mle_bias"], 4),
            }
            for r in payload["scenarios"]
        ],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
