"""Fused CUDA float64 batched Chebyshev + damped box-projected LM solver for Option 3.

Runs all 25 x 18 (= 450) multistart points of an entire (galaxy, alpha) row in parallel on
the GPU in float64 using a fused analytical-Jacobian RawKernel (value + d/dlfs, d/ddq, d/dfd
in a single pass over the Chebyshev coefficient tensor). Each winning per-rho0 optimum is
subsequently certified by the protocol-specified scipy.optimize.least_squares(method='trf',
jac='3-point', ftol=1e-10, xtol=1e-10, gtol=1e-9) polish.
"""

from __future__ import annotations

import math
from typing import Any

import numpy as np

CUDA_CHEB_JAC_SRC = r"""
extern "C" __global__
void eval_cheb_val_jac_batch_f64(
    const double* __restrict__ c,       // (M, nf, nz, nd)
    const double* __restrict__ x3,      // (B, 3): [lfs, dq, fd]
    const double* __restrict__ scales,  // (B,) r0^(1-1/alpha)
    double* __restrict__ vc2_out,       // (B, M)
    double* __restrict__ d_lfs_out,     // (B, M)
    double* __restrict__ d_dq_out,      // (B, M)
    double* __restrict__ d_fd_out,      // (B, M)
    const int B, const int M, const int nf, const int nz, const int nd,
    const double lfs_mid, const double lfs_half,
    const double lz0_mid, const double lz0_half,
    const double lfd_mid, const double lfd_half
) {
    extern __shared__ double smem[];
    double* tf  = smem;
    double* dtf = tf + nf;
    double* tz  = dtf + nf;
    double* dtz = tz + nz;
    double* td  = dtz + nz;
    double* dtd = td + nd;

    int b = blockIdx.x;
    if (b >= B) return;

    const double lfs = x3[b * 3 + 0];
    const double dq  = x3[b * 3 + 1];
    const double fd  = x3[b * 3 + 2];
    const double lfd = log10(fd);
    const double lz0 = lfd - dq;
    const double inv_ln10 = 0.4342944819032518;
    const double scale = scales[b];

    if (threadIdx.x == 0) {
        double uf = (lfs - lfs_mid) / lfs_half;
        double duf = 1.0 / lfs_half;
        tf[0] = 1.0; dtf[0] = 0.0;
        if (nf > 1) { tf[1] = uf; dtf[1] = duf; }
        for (int i = 2; i < nf; ++i) {
            tf[i]  = 2.0 * uf * tf[i-1] - tf[i-2];
            dtf[i] = 2.0 * duf * tf[i-1] + 2.0 * uf * dtf[i-1] - dtf[i-2];
        }

        double uz = (lz0 - lz0_mid) / lz0_half;
        double duz = 1.0 / lz0_half;
        tz[0] = 1.0; dtz[0] = 0.0;
        if (nz > 1) { tz[1] = uz; dtz[1] = duz; }
        for (int j = 2; j < nz; ++j) {
            tz[j]  = 2.0 * uz * tz[j-1] - tz[j-2];
            dtz[j] = 2.0 * duz * tz[j-1] + 2.0 * uz * dtz[j-1] - dtz[j-2];
        }

        double ud = (lfd - lfd_mid) / lfd_half;
        double dud = 1.0 / lfd_half;
        td[0] = 1.0; dtd[0] = 0.0;
        if (nd > 1) { td[1] = ud; dtd[1] = dud; }
        for (int k = 2; k < nd; ++k) {
            td[k]  = 2.0 * ud * td[k-1] - td[k-2];
            dtd[k] = 2.0 * dud * td[k-1] + 2.0 * ud * dtd[k-1] - dtd[k-2];
        }
    }
    __syncthreads();

    double dlfd_dfd = inv_ln10 / fd;
    for (int m = threadIdx.x; m < M; m += blockDim.x) {
        const double* cm = c + (long long)m * nf * nz * nd;
        double v_i = 0.0, df_i = 0.0, dz_i = 0.0, dd_i = 0.0;
        for (int i = 0; i < nf; ++i) {
            const double* ci = cm + i * nz * nd;
            double v_j = 0.0, dz_j = 0.0, dd_j = 0.0;
            for (int j = 0; j < nz; ++j) {
                const double* cij = ci + j * nd;
                double v_k = 0.0, dd_k = 0.0;
                for (int k = 0; k < nd; ++k) {
                    double cv = cij[k];
                    v_k  += cv * td[k];
                    dd_k += cv * dtd[k];
                }
                double tzj = tz[j];
                double dtzj = dtz[j];
                v_j  += v_k * tzj;
                dz_j += v_k * dtzj;
                dd_j += dd_k * tzj;
            }
            double tfi = tf[i];
            double dtfi = dtf[i];
            v_i  += v_j * tfi;
            df_i += v_j * dtfi;
            dz_i += dz_j * tfi;
            dd_i += dd_j * tfi;
        }
        long long out_i = (long long)b * M + m;
        vc2_out[out_i]   = scale * v_i;
        d_lfs_out[out_i] = scale * df_i;
        d_dq_out[out_i]  = -scale * dz_i;
        d_fd_out[out_i]  = scale * (dz_i + dd_i) * dlfd_dfd;
    }
}
"""

_KERNEL_CACHE: dict[int, Any] = {}


def _get_kernel(cp: Any) -> Any:
    dev_id = int(cp.cuda.runtime.getDevice())
    k = _KERNEL_CACHE.get(dev_id)
    if k is None:
        k = cp.RawKernel(CUDA_CHEB_JAC_SRC, "eval_cheb_val_jac_batch_f64")
        _KERNEL_CACHE[dev_id] = k
    return k


def _eval_residuals_and_jac_gpu(
    cp: Any,
    kern: Any,
    dc_alpha: Any,
    x4: np.ndarray,
    scales: np.ndarray,
    v_obs_gpu: Any,
    inv_verr_gpu: Any,
    meta: dict[str, float],
    treatment: str,
    lfs_prior_centre: float,
    fixed_dq: float | None,
    bounds_meta: tuple[float, float, float, float, float, float],
    vb2_floor: float,
    fstar_prior: float,
    dq_prior: float,
    *,
    need_jac: bool = True,
) -> tuple[Any, Any | None]:
    """Evaluate residual vector r (B, M+P) and exact analytical Jacobian J (B, M+P, D) on GPU."""
    B = int(x4.shape[0])
    M, nf, nz, nd = dc_alpha.shape
    lfs_mid, lfs_half, lz0_mid, lz0_half, lfd_mid, lfd_half = bounds_meta

    x3_d = cp.asarray(np.ascontiguousarray(x4[:, :3], dtype=np.float64))
    sc_d = cp.asarray(np.ascontiguousarray(scales, dtype=np.float64))
    vc2_d = cp.empty((B, M), dtype=np.float64)
    df_d = cp.empty((B, M), dtype=np.float64)
    dz_d = cp.empty((B, M), dtype=np.float64)
    dd_d = cp.empty((B, M), dtype=np.float64)
    smem = 2 * (nf + nz + nd) * 8
    threads = 64 if M >= 32 else 32
    kern(
        (B,),
        (threads,),
        (
            dc_alpha, x3_d, sc_d, vc2_d, df_d, dz_d, dd_d,
            B, M, nf, nz, nd,
            lfs_mid, lfs_half, lz0_mid, lz0_half, lfd_mid, lfd_half,
        ),
        shared_mem=smem,
    )

    inc_rad = cp.asarray(np.radians(x4[:, 3]), dtype=np.float64)
    sin_i = cp.sin(inc_rad)
    cos_i = cp.cos(inc_rad)
    proj = sin_i / meta["sin_i0"]
    dproj_dinc = (cos_i * (math.pi / 180.0)) / meta["sin_i0"]

    above = vc2_d > vb2_floor
    v_bar = cp.sqrt(cp.where(above, vc2_d, vb2_floor))
    v_pred = v_bar * proj[:, None]
    r_data = (v_obs_gpu[None, :] - v_pred) * inv_verr_gpu[None, :]

    x_d = cp.asarray(x4, dtype=np.float64)
    sig_fd = meta["sig_fd"]
    sig_i = meta["sig_i"]
    i0 = meta["i0"]

    p_cols = []
    if treatment == "T1":
        p_cols.append(((x_d[:, 0] - lfs_prior_centre) / fstar_prior)[:, None])
    if fixed_dq is None:
        p_cols.append((x_d[:, 1] / dq_prior)[:, None])
    p_cols.append(((x_d[:, 2] - 1.0) / sig_fd)[:, None])
    p_cols.append(((x_d[:, 3] - i0) / sig_i)[:, None])
    r_all = cp.concatenate([r_data, *p_cols], axis=1)

    if not need_jac:
        return r_all, None

    # dr_data / d(vc2) = -0.5 * proj / v_bar * inv_verr (0 if vc2 <= vb2_floor)
    dv_factor = cp.where(
        above,
        (-0.5 * proj[:, None] / v_bar) * inv_verr_gpu[None, :],
        0.0,
    )
    j_lfs = dv_factor * df_d
    j_dq = dv_factor * dz_d
    j_fd = dv_factor * dd_d
    j_inc = (-v_bar * dproj_dinc[:, None]) * inv_verr_gpu[None, :]

    j_data = cp.stack([j_lfs, j_dq, j_fd, j_inc], axis=2)  # (B, M, 4)
    n_p = len(p_cols)
    j_prior = cp.zeros((B, n_p, 4), dtype=np.float64)
    row = 0
    if treatment == "T1":
        j_prior[:, row, 0] = 1.0 / fstar_prior
        row += 1
    if fixed_dq is None:
        j_prior[:, row, 1] = 1.0 / dq_prior
        row += 1
    j_prior[:, row, 2] = 1.0 / sig_fd
    row += 1
    j_prior[:, row, 3] = 1.0 / sig_i

    j_all = cp.concatenate([j_data, j_prior], axis=1)
    return r_all, j_all


def gpu_batched_lm_alpha_row(
    cp: Any,
    c_alpha: np.ndarray,
    log10_rho0s: np.ndarray,
    alpha_val: float,
    v_obs: np.ndarray,
    v_err: np.ndarray,
    meta: dict[str, float],
    fd_lo: float,
    fd_hi: float,
    lz0_lo: float,
    lz0_hi: float,
    treatment: str,
    *,
    lfs_lo: float,
    lfs_hi: float,
    dq_lo: float,
    dq_hi: float,
    fstar_prior: float = 0.1,
    dq_prior: float = 0.095,
    vb2_floor: float = 0.01,
    lfs_prior_centre: float = 0.0,
    fixed_dq: float | None = None,
    max_iters: int = 45,
    rel_tol: float = 1e-6,
    step_tol: float = 1e-5,
) -> tuple[np.ndarray, np.ndarray]:
    """Run all 25 x 18 (or 25 x 6 if fixed_dq) starts for one (galaxy, alpha) row on CUDA GPU.

    Returns (best_x4, best_q) with shapes (25, 4) and (25,).
    """
    kern = _get_kernel(cp)
    dc_alpha = cp.asarray(np.ascontiguousarray(c_alpha, dtype=np.float64))
    v_obs_gpu = cp.asarray(np.ascontiguousarray(v_obs, dtype=np.float64))
    inv_verr_gpu = cp.asarray(np.ascontiguousarray(1.0 / v_err, dtype=np.float64))

    lfd_lo, lfd_hi = math.log10(fd_lo), math.log10(fd_hi)
    bounds_meta = (
        0.5 * (lfs_lo + lfs_hi),
        0.5 * (lfs_hi - lfs_lo),
        0.5 * (lz0_lo + lz0_hi),
        0.5 * (lz0_hi - lz0_lo),
        0.5 * (lfd_lo + lfd_hi),
        0.5 * (lfd_hi - lfd_lo),
    )

    i0 = meta["i0"]
    sig_fd = meta["sig_fd"]
    sig_i = meta["sig_i"]
    i_lo, i_hi = meta["i_lo"], meta["i_hi"]
    lb = np.array([lfs_lo, dq_lo if fixed_dq is None else fixed_dq, fd_lo, i_lo], dtype=np.float64)
    ub = np.array([lfs_hi, dq_hi if fixed_dq is None else fixed_dq, fd_hi, i_hi], dtype=np.float64)

    if fixed_dq is None:
        base_starts = np.array(
            [
                [lfs, dq, fd, inc]
                for lfs in (0.0, lfs_lo, lfs_hi)
                for dq in (0.0, -0.19, 0.19)
                for fd, inc in ((1.0, i0), (1.0 + 2.0 * sig_fd, i0 + 2.0 * sig_i))
            ],
            dtype=np.float64,
        )
        active_cols = np.array([0, 1, 2, 3], dtype=np.int32)
        d_scale = np.array([0.1, 0.095, sig_fd, sig_i], dtype=np.float64)
    else:
        base_starts = np.array(
            [
                [lfs, float(fixed_dq), fd, inc]
                for lfs in (0.0, lfs_lo, lfs_hi)
                for fd, inc in ((1.0, i0), (1.0 + 2.0 * sig_fd, i0 + 2.0 * sig_i))
            ],
            dtype=np.float64,
        )
        active_cols = np.array([0, 2, 3], dtype=np.int32)
        d_scale = np.array([0.1, sig_fd, sig_i], dtype=np.float64)
    base_starts = np.clip(base_starts, lb, ub)
    n_starts = len(base_starts)
    n_rho = len(log10_rho0s)
    # At alpha == 1.0, objective is strictly independent of rho0; run only 1 slice!
    run_rho = 1 if alpha_val == 1.0 else n_rho

    x_all = np.tile(base_starts, (run_rho, 1)).copy()
    scales_all = np.repeat(
        1.0
        if alpha_val == 1.0
        else (np.power(10.0, log10_rho0s) ** (1.0 - 1.0 / alpha_val)),
        n_starts,
    ).astype(np.float64)
    if alpha_val == 1.0:
        scales_all = np.ones(n_starts, dtype=np.float64)

    B_tot = len(x_all)
    lam = np.full(B_tot, 1e-2, dtype=np.float64)
    d_dim = len(active_cols)
    eye_d = np.eye(d_dim, dtype=np.float64)
    inv_d2 = (1.0 / (d_scale * d_scale))[:, None] * eye_d

    # Active-set compaction: drop converged starts from GPU kernel launches each iteration
    active_idx = np.arange(B_tot, dtype=np.int32)
    r_cur_d, j_cur_d = _eval_residuals_and_jac_gpu(
        cp, kern, dc_alpha, x_all, scales_all, v_obs_gpu, inv_verr_gpu,
        meta, treatment, lfs_prior_centre, fixed_dq, bounds_meta,
        vb2_floor, fstar_prior, dq_prior, need_jac=True,
    )
    q_all = np.sum(r_cur_d.get() ** 2, axis=1)
    r_cur_np = r_cur_d.get()
    j_cur_np = j_cur_d.get()[:, :, active_cols]
    del r_cur_d, j_cur_d

    for _it in range(max_iters):
        if len(active_idx) == 0:
            break
        n_act = len(active_idx)
        xa = x_all[active_idx]
        ra = r_cur_np[active_idx]
        ja = j_cur_np[active_idx]  # (n_act, M+P, D)
        qa = q_all[active_idx]
        lama = lam[active_idx]

        # Batched J^T J and J^T r on CPU (tiny 4x4 matrices, takes <0.3 ms!)
        jtj = np.einsum("bmi,bmj->bij", ja, ja)
        jtr = np.einsum("bmi,bm->bi", ja, ra)
        diag_j = np.maximum(np.diagonal(jtj, axis1=1, axis2=2), 0.0)
        # Scale-aware LM damping combining diagonal curvature and prior scaling
        damp = lama[:, None, None] * (
            diag_j[:, :, None] * eye_d[None, :, :] + 1e-3 * inv_d2[None, :, :]
        )
        lhs = jtj + damp
        try:
            step_d = -np.linalg.solve(lhs, jtr[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError:
            step_d = np.zeros((n_act, d_dim), dtype=np.float64)
            for k in range(n_act):
                step_d[k] = -np.linalg.lstsq(lhs[k], jtr[k], rcond=None)[0]

        x_try = xa.copy()
        x_try[:, active_cols] = np.clip(
            xa[:, active_cols] + step_d, lb[active_cols], ub[active_cols]
        )
        actual_step_norm = np.linalg.norm(
            (x_try[:, active_cols] - xa[:, active_cols]) / d_scale[None, :], axis=1
        )

        # Evaluate ONLY active starts on GPU
        r_try_d, j_try_d = _eval_residuals_and_jac_gpu(
            cp, kern, dc_alpha, x_try, scales_all[active_idx], v_obs_gpu, inv_verr_gpu,
            meta, treatment, lfs_prior_centre, fixed_dq, bounds_meta,
            vb2_floor, fstar_prior, dq_prior, need_jac=True,
        )
        r_try_np = r_try_d.get()
        j_try_np = j_try_d.get()[:, :, active_cols]
        del r_try_d, j_try_d
        q_try = np.sum(r_try_np**2, axis=1)

        improved = np.isfinite(q_try) & (q_try < qa)
        rel_imp = np.where(improved, (qa - q_try) / np.maximum(qa, 1.0), 0.0)

        keep_local = []
        for k in range(n_act):
            gi = active_idx[k]
            if improved[k]:
                x_all[gi] = x_try[k]
                q_all[gi] = q_try[k]
                r_cur_np[gi] = r_try_np[k]
                j_cur_np[gi] = j_try_np[k]
                lam[gi] = max(lam[gi] * 0.3, 1e-12)
                if actual_step_norm[k] > step_tol and rel_imp[k] > rel_tol:
                    keep_local.append(gi)
            else:
                lam[gi] = min(lam[gi] * 5.0, 1e12)
                if actual_step_norm[k] > step_tol and lam[gi] < 1e9:
                    keep_local.append(gi)
        active_idx = np.asarray(keep_local, dtype=np.int32)

    del dc_alpha, v_obs_gpu, inv_verr_gpu

    best_x = np.empty((n_rho, 4), dtype=np.float64)
    best_q = np.empty(n_rho, dtype=np.float64)
    for ir in range(n_rho):
        sl = 0 if alpha_val == 1.0 else ir
        sub_q = q_all[sl * n_starts : (sl + 1) * n_starts]
        idx_b = int(np.argmin(sub_q))
        best_q[ir] = float(sub_q[idx_b])
        best_x[ir] = x_all[sl * n_starts + idx_b]
    return best_x, best_q
