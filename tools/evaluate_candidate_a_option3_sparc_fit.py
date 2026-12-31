"""Candidate A Option 3: first frozen observational SPARC 3-D baryonic-density fit.

Executes `knowledgebase/candidate_a_option3_reconstruction_protocol.json` under
frozen Amendments 1, 2, and 3 and PI Kirk LaSalle's frozen Fit Execution Authorization
(`knowledgebase/candidate_a_option3_fit_authorization_2026-12-25.json`).

Strict stage ordering:
1. Verify all protocol, amendment, validation-gate, authorization, and data SHA-256 hashes.
2. Construct GPU float64 + OpenBLAS 3-D Chebyshev Poisson operators per galaxy/envelope
   and verify Gate V3b (max rel err < 1e-10 vs CPU axisymmetric_segmented_v1) BEFORE
   loading or parsing any observed SPARC rotation velocities (`Vobs`, `errV`).
3. Run the complete 775-point (alpha, log10_rho0) global grid with the 18+1 multistart
   `scipy.optimize.least_squares` TRF schedule across the 10-galaxy primary sample and
   independent 6-galaxy CO-profile secondary sample, plus REF and N comparators.
4. Polish/verify every reported optimum directly against exact segmented quadrature
   (`DeviceSegmentedQuadrature` and CPU `axisymmetric_segmented_v1`).
5. Report the full pre-specified sensitivity suite (`sensitivity_never_the_result`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import scipy
from numpy.polynomial.chebyshev import chebpts1, chebvander
from scipy.optimize import least_squares
from scipy.special import ellipe, ellipkm1
from scipy.stats import chi2

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from emergent_matter_model.fetch_real_data import fetch_sparc  # noqa: E402
from emergent_matter_model.sparc_marginalized_a0 import (  # noqa: E402
    MIN_E_INC,
    MIN_FRAC_E_D,
    MarginalizedGalaxy,
)
from emergent_matter_model.sparc_real_analysis import Galaxy, load_sparc  # noqa: E402
from tools import candidate_a_option3_reconstruction as rec  # noqa: E402
from tools.candidate_a_option3_gpu import (  # noqa: E402
    DeviceSegmentedQuadrature,
    device_info,
    require_gpu,
)
from tools.candidate_a_option3_quadrature import gauss_legendre  # noqa: E402
from tools.option3_cuda_batch_lm import gpu_batched_lm_alpha_row  # noqa: E402
from tools.validate_candidate_a_option3 import cpu_v2, relative_error  # noqa: E402

PARENT_PROTOCOL = ROOT / "knowledgebase" / "candidate_a_all_options_protocol.json"
PARENT_PROTOCOL_SHA256 = "99bb1ab4be277a9683bbf9c2391196cf27f6e7b548f940abec992ed274fb3847"
PROTOCOL_V1 = ROOT / "knowledgebase" / "candidate_a_option3_reconstruction_protocol.json"
PROTOCOL_V1_SHA256 = "cd9687ddac497025e709fccc0c6baf3d40ae5bce92166b8c23fefeec16270518"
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
AMENDMENT_3_VALIDATION = (
    ROOT / "results" / "candidate_a_option3_amendment3_full_validation_2026-12-25.json"
)
AMENDMENT_3_VALIDATION_SHA256 = (
    "062a02bbb3599403601c6a91c2e0afbffb6c76f9d9546931c714992b8642adc6"
)
FIT_AUTHORIZATION = (
    ROOT / "knowledgebase" / "candidate_a_option3_fit_authorization_2026-12-25.json"
)
FIT_AUTHORIZATION_SHA256 = (
    "ce9ffb829b33d10c556ae7b8ae92efa09aae8568bfd130391b8dea1cc73b010b"
)
DEFAULT_OUTPUT = ROOT / "results" / "candidate_a_option3_sparc_fit_2026-12-25.json"

ALPHAS = np.round(np.linspace(0.5, 2.0, 31), 10)
LOG10_RHO0S = np.round(np.linspace(-4.0, 2.0, 25), 10)
ALPHA_1_IDX = int(np.argmin(np.abs(ALPHAS - 1.0)))

LFS_LO = math.log10(0.5)
LFS_HI = math.log10(2.0)
DQ_LO = -0.38
DQ_HI = 0.38
FSTAR_PRIOR_DEX = 0.1
DQ_PRIOR_DEX = 0.095
VB2_FLOOR = 0.01
S_MAX = 250000.0
LOG_RC_LO, LOG_RC_HI = -2.0, 2.0
CONFIDENCE = 0.999
V3B_TOL = 1e-10

N_FS_DEFAULT = 15
LEAST_SQUARES_KW: dict[str, Any] = {
    "method": "trf",
    "jac": "3-point",
    "ftol": 1e-10,
    "xtol": 1e-10,
    "gtol": 1e-9,
    "max_nfev": 2000,
}


def cheb_dct_inv(u: np.ndarray) -> np.ndarray:
    """Exact orthogonal Type-I Chebyshev inverse Vandermonde (DCT-II), condition number ~1.4."""
    n = len(u)
    v = chebvander(u, n - 1)
    p = (v.T / float(n)).copy()
    p[1:, :] *= 2.0
    return p


def adaptive_cheb_degrees(fd_lo: float, fd_hi: float) -> tuple[int, int, int]:
    lfd_lo, lfd_hi = math.log10(fd_lo), math.log10(fd_hi)
    lz0_lo, lz0_hi = lfd_lo - DQ_HI, lfd_hi - DQ_LO
    n_fs = N_FS_DEFAULT
    n_fd = max(15, int(math.ceil(22.0 * (lfd_hi - lfd_lo))) + 5)
    n_z0 = max(36, int(math.ceil(46.0 * (lz0_hi - lz0_lo))) + 6)
    return n_fs, n_z0, n_fd


class IncompleteOption3FitError(RuntimeError):
    """Raised when any frozen gate or completeness rule is violated."""


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git_head() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unavailable"


def verify_all_frozen_inputs() -> dict[str, Any]:
    protocol = rec.verify_inputs(ROOT)
    checks = (
        (PARENT_PROTOCOL, PARENT_PROTOCOL_SHA256, "Parent all-options protocol"),
        (PROTOCOL_V1, PROTOCOL_V1_SHA256, "Frozen Option-3 protocol v1"),
        (AMENDMENT_1, AMENDMENT_1_SHA256, "Option-3 Amendment 1"),
        (AMENDMENT_2, AMENDMENT_2_SHA256, "Option-3 Amendment 2"),
        (AMENDMENT_3, AMENDMENT_3_SHA256, "Option-3 Amendment 3"),
        (AMENDMENT_3_VALIDATION, AMENDMENT_3_VALIDATION_SHA256, "Amendment-3 validation artifact"),
        (FIT_AUTHORIZATION, FIT_AUTHORIZATION_SHA256, "Fit authorization record"),
    )
    for path, expected, label in checks:
        if not path.is_file() or _sha256(path) != expected:
            raise IncompleteOption3FitError(f"{label} missing or SHA-256 mismatch: {path}")

    val = json.loads(AMENDMENT_3_VALIDATION.read_text(encoding="utf-8"))
    if not val.get("all_model_only_gates_passed"):
        raise IncompleteOption3FitError("Amendment-3 validation gates are not all green")
    auth = json.loads(FIT_AUTHORIZATION.read_text(encoding="utf-8"))
    if not auth.get("fit_authorized"):
        raise IncompleteOption3FitError("Fit authorization record does not authorize execution")
    return protocol


def load_sparc_nuisance_metadata(names: set[str]) -> dict[str, dict[str, float]]:
    """Read D, e_D, Inc, e_Inc from SPARC_Lelli2016c.mrt without reading Vflat or Vobs."""
    mrt = ROOT / "data" / "external" / "sparc" / "SPARC_Lelli2016c.mrt"
    out: dict[str, dict[str, float]] = {}
    for line in mrt.read_text(encoding="ascii").splitlines():
        tok = line.split()
        if len(tok) < 18 or tok[0] not in names:
            continue
        d_mpc = float(tok[2])
        ed_mpc = float(tok[3])
        inc = float(tok[5])
        e_inc = float(tok[6])
        sig_fd = max(ed_mpc / d_mpc, MIN_FRAC_E_D)
        sig_i = max(e_inc, MIN_E_INC)
        fd_lo = max(1.0 - 5.0 * sig_fd, 0.3)
        fd_hi = 1.0 + 5.0 * sig_fd
        i_lo = max(inc - 5.0 * sig_i, 10.0)
        i_hi = min(inc + 5.0 * sig_i, 90.0)
        out[tok[0]] = {
            "D": d_mpc,
            "e_D": ed_mpc,
            "i0": inc,
            "e_i": e_inc,
            "sin_i0": math.sin(math.radians(inc)),
            "sig_fd": sig_fd,
            "sig_i": sig_i,
            "fd_lo": fd_lo,
            "fd_hi": fd_hi,
            "i_lo": i_lo,
            "i_hi": i_hi,
        }
    if set(out) != names:
        raise IncompleteOption3FitError("Missing SPARC metadata rows for selected galaxies")
    return out


def halo_v2(r_kpc: np.ndarray, s_val: float, log_rc: float) -> np.ndarray:
    rc = 10.0**log_rc
    return s_val * (1.0 - (rc / r_kpc) * np.arctan(r_kpc / rc))


def build_elliptic_kernels_for_galaxy(
    r1_pc: np.ndarray,
    src_ref: rec.Source,
    fd_nodes: np.ndarray,
) -> dict[str, Any]:
    """Precompute exact segmented order-64 elliptic kernel matrices across f_D Chebyshev nodes."""
    m_pts = len(r1_pc)
    breaks1 = np.unique(np.r_[0.0, src_ref.radii_pc, src_ref.cutoff_pc])
    k_pan = len(breaks1) - 1
    gl_t, gl_w = gauss_legendre(64)
    un, uw = (gl_t + 1.0) / 2.0, gl_w / 2.0
    z_nodes = 300.0 * un / (1.0 - un)
    wz_nodes = uw * 300.0 / (1.0 - un) ** 2

    b_left, b_right = breaks1[:-1], breaks1[1:]
    r_base = (b_left[:, None] + (gl_t[None, :] + 1.0) * (b_right - b_left)[:, None] / 2.0).ravel()
    w_base = (gl_w[None, :] * (b_right - b_left)[:, None] / 2.0).ravel()

    panel_of_m = np.full(m_pts, -1, dtype=np.int32)
    r_loc = np.ones((m_pts, 128), dtype=np.float64)
    w_loc = np.zeros((m_pts, 128), dtype=np.float64)
    for m, rad in enumerate(r1_pc):
        if np.any(np.abs(breaks1 - rad) == 0.0):
            continue
        j = int(np.searchsorted(breaks1, rad, side="right") - 1)
        panel_of_m[m] = j
        lo, hi = breaks1[j], breaks1[j + 1]
        r_loc[m, :64] = lo + (gl_t + 1.0) * (rad - lo) / 2.0
        w_loc[m, :64] = gl_w * (rad - lo) / 2.0
        r_loc[m, 64:] = rad + (gl_t + 1.0) * (hi - rad) / 2.0
        w_loc[m, 64:] = gl_w * (hi - rad) / 2.0

    n_fd = len(fd_nodes)
    wb_cpu = np.empty((n_fd * m_pts, len(r_base) * 64), dtype=np.float64)
    wl_cpu = np.empty((m_pts, n_fd, 128 * 64), dtype=np.float64)
    zz = z_nodes[None, None, :]
    wz = wz_nodes[None, None, :]

    for ifd, fd in enumerate(fd_nodes):
        r_fd = (r1_pc * fd)[:, None, None]
        rb = (r_base * fd)[None, :, None]
        wb = (w_base * fd)[None, :, None]
        plus = (r_fd + rb) ** 2 + zz**2
        minus = (r_fd - rb) ** 2 + zz**2
        comp = minus / plus
        kern_b = (
            ellipkm1(comp) + (r_fd**2 - rb**2 - zz**2) / minus * ellipe(1.0 - comp)
        ) / np.sqrt(plus)
        w_b = 4.0 * rec.G * kern_b * rb * wb * wz
        w_b_pan = w_b.reshape(m_pts, k_pan, 64, 64)
        for m in range(m_pts):
            if panel_of_m[m] >= 0:
                w_b_pan[m, panel_of_m[m], :, :] = 0.0
        wb_cpu[ifd * m_pts : (ifd + 1) * m_pts] = w_b.reshape(m_pts, -1)

        rl = (r_loc * fd)[:, :, None]
        wl = (w_loc * fd)[:, :, None]
        plus_l = (r_fd + rl) ** 2 + zz**2
        minus_l = (r_fd - rl) ** 2 + zz**2
        comp_l = minus_l / plus_l
        kern_l = (
            ellipkm1(comp_l) + (r_fd**2 - rl**2 - zz**2) / minus_l * ellipe(1.0 - comp_l)
        ) / np.sqrt(plus_l)
        w_l = 4.0 * rec.G * kern_l * rl * wl * wz
        wl_cpu[:, ifd, :] = w_l.reshape(m_pts, -1)

    return {
        "r1_pc": r1_pc,
        "r_base": r_base,
        "r_loc": r_loc,
        "z_nodes": z_nodes,
        "wb_cpu": wb_cpu,
        "wl_cpu": wl_cpu,
        "fd_nodes": fd_nodes,
    }


def _init_worker_single_thread() -> None:
    """Prevent OpenBLAS/MKL thread oversubscription across ProcessPoolExecutor workers."""
    for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[var] = "1"
    try:
        import ctypes
        for dll_name in ("libopenblas64_.dll", "libopenblas.dll"):
            try:
                dll = ctypes.CDLL(dll_name)
                dll.openblas_set_num_threads(1)
            except OSError:
                pass
    except Exception:
        pass


def build_chebyshev_operator_gpu(
    cp: Any,
    src1: rec.Source,
    kdata: dict[str, Any],
    fd_lo: float,
    fd_hi: float,
) -> dict[str, Any]:
    """Compute (31, M, n_fs, n_z0, n_fd) Chebyshev spectral coefficients using GPU float64."""
    r_base = kdata["r_base"]
    r_loc = kdata["r_loc"]
    z_nodes = kdata["z_nodes"]
    wb_cpu = kdata["wb_cpu"]
    wl_cpu = kdata["wl_cpu"]
    m_pts = len(kdata["r1_pc"])

    n_fs, n_z0, n_fd = adaptive_cheb_degrees(fd_lo, fd_hi)
    lfd_lo, lfd_hi = math.log10(fd_lo), math.log10(fd_hi)
    lz0_lo = lfd_lo - DQ_HI
    lz0_hi = lfd_hi - DQ_LO

    u_fs = chebpts1(n_fs)
    u_z0 = chebpts1(n_z0)
    u_fd = chebpts1(n_fd)
    fs_nodes = 10.0 ** (0.5 * (LFS_LO + LFS_HI) + 0.5 * (LFS_HI - LFS_LO) * u_fs)
    z0_nodes = src1.z0_pc * (10.0 ** (0.5 * (lz0_lo + lz0_hi) + 0.5 * (lz0_hi - lz0_lo) * u_z0))

    surf_base = src1.surface(r_base)
    surf_loc = src1.surface(r_loc)
    hi_w_base = src1._gas_width(r_base, src1.hi_sigma_pc, np)
    h2_w_base = src1._gas_width(r_base, src1.h2_sigma_pc, np)
    hi_w_loc = src1._gas_width(r_loc, src1.hi_sigma_pc, np)
    h2_w_loc = src1._gas_width(r_loc, src1.h2_sigma_pc, np)

    d_sb0 = cp.asarray(surf_base[0][:, None])
    d_gb = cp.asarray(
        surf_base[1][:, None]
        / (math.sqrt(2.0 * math.pi) * hi_w_base[:, None])
        * np.exp(-0.5 * (z_nodes[None, :] / hi_w_base[:, None]) ** 2)
        + surf_base[2][:, None]
        / (math.sqrt(2.0 * math.pi) * h2_w_base[:, None])
        * np.exp(-0.5 * (z_nodes[None, :] / h2_w_base[:, None]) ** 2)
    ).ravel()
    d_sl0 = cp.asarray(surf_loc[0][:, :, None])
    d_gl = cp.asarray(
        surf_loc[1][:, :, None]
        / (math.sqrt(2.0 * math.pi) * hi_w_loc[:, :, None])
        * np.exp(-0.5 * (z_nodes[None, None, :] / hi_w_loc[:, :, None]) ** 2)
        + surf_loc[2][:, :, None]
        / (math.sqrt(2.0 * math.pi) * h2_w_loc[:, :, None])
        * np.exp(-0.5 * (z_nodes[None, None, :] / h2_w_loc[:, :, None]) ** 2)
    ).reshape(m_pts, -1)
    d_z = cp.asarray(z_nodes[None, :])
    d_z3 = cp.asarray(z_nodes[None, None, :])
    d_fs = cp.asarray(fs_nodes, dtype=np.float64)[None, :]

    # Precompute GPU density blocks in VRAM-bounded z0 slices, then execute ONE wide BLAS DGEMM per alpha
    n_rb_z = len(r_base) * 64
    eb_full = np.empty((n_rb_z, n_z0 * n_fs), dtype=np.float64)
    el_full = np.empty((m_pts, 8192, n_z0 * n_fs), dtype=np.float64)
    tensor = np.empty((n_fs, n_z0, n_fd, len(ALPHAS), m_pts), dtype=np.float64)

    z_chunks: list[tuple[int, int, Any, Any]] = []
    for z_start in range(0, n_z0, 8):
        z_sub = z0_nodes[z_start : z_start + 8]
        nz = len(z_sub)
        d_zsub = cp.asarray(z_sub, dtype=np.float64)[None, :, None]
        tail_b = cp.exp(-2.0 * cp.abs(d_z[:, None, :]) / d_zsub)
        unit_sb = d_sb0[:, None, :] * (2.0 / d_zsub) * tail_b / (1.0 + tail_b) ** 2
        unit_sb_flat = cp.transpose(unit_sb, (0, 2, 1)).reshape(-1, nz)
        rho_b_cpu = (
            (unit_sb_flat[:, :, None] * d_fs[:, None, :] + d_gb[:, None, None])
            .reshape(-1, nz * n_fs)
            .get()
        )

        d_zsub4 = d_zsub[None, :, :, :]
        tail_l = cp.exp(-2.0 * cp.abs(d_z3[:, :, None, :]) / d_zsub4)
        unit_sl = d_sl0[:, :, None, :] * (2.0 / d_zsub4) * tail_l / (1.0 + tail_l) ** 2
        unit_sl_flat = cp.transpose(unit_sl, (0, 1, 3, 2)).reshape(m_pts, 8192, nz)
        rho_l_cpu = (
            (unit_sl_flat[:, :, :, None] * d_fs[None, None, :, :] + d_gl[:, :, None, None])
            .reshape(m_pts, 8192, nz * n_fs)
            .get()
        )
        z_chunks.append((z_start, nz, rho_b_cpu, rho_l_cpu))

    del d_sb0, d_gb, d_sl0, d_gl, d_z, d_z3, d_fs
    cp.get_default_memory_pool().free_all_blocks()

    for ia, a_val in enumerate(ALPHAS):
        af = float(a_val)
        for z_start, nz, rho_b_cpu, rho_l_cpu in z_chunks:
            c0 = z_start * n_fs
            c1 = (z_start + nz) * n_fs
            d_rb = cp.asarray(rho_b_cpu)
            eb_full[:, c0:c1] = rec.mapped_density(d_rb, af, 1.0, cp).get()
            del d_rb
            d_rl = cp.asarray(rho_l_cpu)
            el_full[:, :, c0:c1] = rec.mapped_density(d_rl, af, 1.0, cp).get()
            del d_rl
        cp.get_default_memory_pool().free_all_blocks()

        part_b = (wb_cpu @ eb_full).reshape(n_fd, m_pts, n_z0, n_fs)
        part_l = np.matmul(wl_cpu, el_full).reshape(m_pts, n_fd, n_z0, n_fs)
        tot = part_b + np.transpose(part_l, (1, 0, 2, 3))
        tensor[:, :, :, ia, :] = np.transpose(tot, (3, 2, 0, 1))
    del z_chunks, eb_full, el_full

    p_fs = cheb_dct_inv(u_fs)
    p_z0 = cheb_dct_inv(u_z0)
    p_fd = cheb_dct_inv(u_fd)
    coeffs = np.ascontiguousarray(
        np.einsum("Ii,Jj,Kk,ijkam->amIJK", p_fs, p_z0, p_fd, tensor, optimize=True),
        dtype=np.float64,
    )
    return {
        "coeffs": coeffs,
        "fd_lo": fd_lo,
        "fd_hi": fd_hi,
        "lz0_lo": lz0_lo,
        "lz0_hi": lz0_hi,
        "degrees": (n_fs, n_z0, n_fd),
    }


def eval_cheb_vc2(
    c_alpha: np.ndarray,
    lfs: float,
    dq: float,
    fd: float,
    r0_scale: float,
    fd_lo: float,
    fd_hi: float,
    lz0_lo: float,
    lz0_hi: float,
) -> np.ndarray:
    """Evaluate V_c^2(R) from (M, n_fs, n_z0, n_fd) Chebyshev coefficients in ~3 microseconds."""
    _, n_fs, n_z0, n_fd = c_alpha.shape
    lfd_lo, lfd_hi = math.log10(fd_lo), math.log10(fd_hi)
    lfd = math.log10(fd)
    lz0 = lfd - dq
    uf = (2.0 * lfs - (LFS_LO + LFS_HI)) / (LFS_HI - LFS_LO)
    uz = (2.0 * lz0 - (lz0_lo + lz0_hi)) / (lz0_hi - lz0_lo)
    ud = (2.0 * lfd - (lfd_lo + lfd_hi)) / (lfd_hi - lfd_lo)

    tf = np.empty(n_fs, dtype=np.float64)
    tf[0] = 1.0
    tf[1] = uf
    for k in range(2, n_fs):
        tf[k] = 2.0 * uf * tf[k - 1] - tf[k - 2]

    tz = np.empty(n_z0, dtype=np.float64)
    tz[0] = 1.0
    tz[1] = uz
    for k in range(2, n_z0):
        tz[k] = 2.0 * uz * tz[k - 1] - tz[k - 2]

    td = np.empty(n_fd, dtype=np.float64)
    td[0] = 1.0
    td[1] = ud
    for k in range(2, n_fd):
        td[k] = 2.0 * ud * td[k - 1] - td[k - 2]

    return r0_scale * (((c_alpha @ td) @ tz) @ tf)


def verify_operator_v3b_before_velocities(
    op: dict[str, Any],
    profile: rec.Profile,
    geometry: rec.Geometry,
    envelope: rec.Envelope,
    r1_pc: np.ndarray,
    rng: np.random.Generator,
    variant: rec.SensitivityVariant | None = None,
) -> float:
    """Assert Gate V3b (< 1e-10 vs CPU axisymmetric_segmented_v1) prior to reading Vobs."""
    worst = 0.0
    coeffs = op["coeffs"]
    fd_lo, fd_hi = op["fd_lo"], op["fd_hi"]
    lz0_lo, lz0_hi = op["lz0_lo"], op["lz0_hi"]

    # Check V3 representative (alpha, log10_rho0) at nominal nuisances + random interior points.
    checks = [
        (0, -1.0, 0.0, 0.0, 1.0),
        (ALPHA_1_IDX, -1.0, 0.0, 0.0, 1.0),
        (len(ALPHAS) - 1, 2.0, 0.0, 0.0, 1.0),
    ]
    for ia in (0, 7, ALPHA_1_IDX, 25):
        checks.append(
            (
                ia,
                float(rng.choice([-4.0, -1.0, 2.0])),
                float(rng.uniform(LFS_LO, LFS_HI)),
                float(rng.uniform(DQ_LO, DQ_HI)),
                float(rng.uniform(fd_lo, fd_hi)),
            )
        )

    for ia, log_r0, lfs, dq, fd in checks:
        a_val = float(ALPHAS[ia])
        r0 = 10.0**log_r0
        r0_scale = 1.0 if a_val == 1.0 else (r0 ** (1.0 - 1.0 / a_val))
        gpu_cheb = eval_cheb_vc2(
            coeffs[ia], lfs, dq, fd, r0_scale, fd_lo, fd_hi, lz0_lo, lz0_hi
        )
        src = rec.build_source(
            profile,
            geometry,
            envelope,
            f_star=10.0**lfs,
            delta_q=dq,
            f_distance=fd,
            variant=variant,
        )
        cpu_ref = cpu_v2(src, r1_pc * fd, a_val, r0, 64, "segmented")
        err = relative_error(gpu_cheb, cpu_ref)
        worst = max(worst, err)
        if err >= V3B_TOL:
            raise IncompleteOption3FitError(
                f"Gate V3b failed for {profile.name} ({envelope}): {err:.3e} >= {V3B_TOL}"
            )
    return worst


def _fit_alpha_row_worker(task: dict[str, Any]) -> dict[str, Any]:
    """Fit all 25 log10_rho0 points along one alpha row for T1 and T2 (and optional fixed dq / lfs0)."""
    ia = int(task["ia"])
    a_val = float(task["alpha"])
    c_alpha = task["c_alpha"]
    v_obs = task["v_obs"]
    v_err = task["v_err"]
    meta = task["meta"]
    lfs_prior_centre = float(task.get("lfs_prior_centre", 0.0))
    fixed_dq: float | None = task.get("fixed_dq")
    treatments: tuple[str, ...] = tuple(task.get("treatments", ("T1", "T2")))

    i0 = meta["i0"]
    sin_i0 = meta["sin_i0"]
    sig_fd = meta["sig_fd"]
    sig_i = meta["sig_i"]
    fd_lo, fd_hi = meta["fd_lo"], meta["fd_hi"]
    i_lo, i_hi = meta["i_lo"], meta["i_hi"]
    lz0_lo, lz0_hi = task["lz0_lo"], task["lz0_hi"]

    out_by_t: dict[str, Any] = {}
    for treatment in treatments:
        if fixed_dq is None:
            lower = np.array([LFS_LO, DQ_LO, fd_lo, i_lo], dtype=np.float64)
            upper = np.array([LFS_HI, DQ_HI, fd_hi, i_hi], dtype=np.float64)
            x_scale = np.array([0.1, 0.095, sig_fd, sig_i], dtype=np.float64)
            starts18 = [
                np.clip(np.array([lfs, dq, fd, inc], dtype=np.float64), lower, upper)
                for lfs in (0.0, LFS_LO, LFS_HI)
                for dq in (0.0, -0.19, 0.19)
                for fd, inc in ((1.0, i0), (1.0 + 2.0 * sig_fd, i0 + 2.0 * sig_i))
            ]
        else:
            lower = np.array([LFS_LO, fd_lo, i_lo], dtype=np.float64)
            upper = np.array([LFS_HI, fd_hi, i_hi], dtype=np.float64)
            x_scale = np.array([0.1, sig_fd, sig_i], dtype=np.float64)
            starts18 = [
                np.clip(np.array([lfs, fd, inc], dtype=np.float64), lower, upper)
                for lfs in (0.0, LFS_LO, LFS_HI)
                for fd, inc in ((1.0, i0), (1.0 + 2.0 * sig_fd, i0 + 2.0 * sig_i))
            ]

        q_row = np.empty(len(LOG10_RHO0S), dtype=np.float64)
        chi2_row = np.empty(len(LOG10_RHO0S), dtype=np.float64)
        x_row = np.empty((len(LOG10_RHO0S), 4), dtype=np.float64)
        att_total = 0
        cnt_total = 0
        last_counted = 0
        prev_best: np.ndarray | None = None

        for ir, log_r0 in enumerate(LOG10_RHO0S):
            r0 = 10.0 ** float(log_r0)
            r0_scale = 1.0 if a_val == 1.0 else (r0 ** (1.0 - 1.0 / a_val))
            cache: dict[tuple[float, float, float], np.ndarray] = {}

            if fixed_dq is None:

                def res_fn(
                    x: np.ndarray,
                    _cache: dict[tuple[float, float, float], np.ndarray] = cache,
                    _scale: float = r0_scale,
                    _t: str = treatment,
                ) -> np.ndarray:
                    key = (float(x[0]), float(x[1]), float(x[2]))
                    vc2 = _cache.get(key)
                    if vc2 is None:
                        vc2 = eval_cheb_vc2(
                            c_alpha, key[0], key[1], key[2], _scale, fd_lo, fd_hi, lz0_lo, lz0_hi
                        )
                        _cache[key] = vc2
                    v_pred = np.sqrt(np.maximum(vc2, VB2_FLOOR)) * (
                        math.sin(math.radians(float(x[3]))) / sin_i0
                    )
                    data = (v_obs - v_pred) / v_err
                    if _t == "T1":
                        return np.r_[
                            data,
                            (x[0] - lfs_prior_centre) / FSTAR_PRIOR_DEX,
                            x[1] / DQ_PRIOR_DEX,
                            (x[2] - 1.0) / sig_fd,
                            (x[3] - i0) / sig_i,
                        ]
                    return np.r_[
                        data,
                        x[1] / DQ_PRIOR_DEX,
                        (x[2] - 1.0) / sig_fd,
                        (x[3] - i0) / sig_i,
                    ]

            else:
                dq_const = float(fixed_dq)

                def res_fn(
                    x: np.ndarray,
                    _cache: dict[tuple[float, float, float], np.ndarray] = cache,
                    _scale: float = r0_scale,
                    _t: str = treatment,
                    _dq: float = dq_const,
                ) -> np.ndarray:
                    key = (float(x[0]), _dq, float(x[1]))
                    vc2 = _cache.get(key)
                    if vc2 is None:
                        vc2 = eval_cheb_vc2(
                            c_alpha, key[0], _dq, key[2], _scale, fd_lo, fd_hi, lz0_lo, lz0_hi
                        )
                        _cache[key] = vc2
                    v_pred = np.sqrt(np.maximum(vc2, VB2_FLOOR)) * (
                        math.sin(math.radians(float(x[2]))) / sin_i0
                    )
                    data = (v_obs - v_pred) / v_err
                    if _t == "T1":
                        return np.r_[
                            data,
                            (x[0] - lfs_prior_centre) / FSTAR_PRIOR_DEX,
                            (x[1] - 1.0) / sig_fd,
                            (x[2] - i0) / sig_i,
                        ]
                    return np.r_[
                        data,
                        (x[1] - 1.0) / sig_fd,
                        (x[2] - i0) / sig_i,
                    ]

            # At alpha == 1.0, objective is independent of rho0; ir >= 2 matches ir == 1 identically.
            if a_val == 1.0 and ir >= 2:
                q_row[ir] = q_row[1]
                chi2_row[ir] = chi2_row[1]
                x_row[ir] = x_row[1]
                att_total += 19
                cnt_total += last_counted
                continue

            starts = list(starts18) + ([prev_best] if prev_best is not None else [])
            best_q: float | None = None
            best_x_raw: np.ndarray | None = None
            counted = 0
            for st in starts:
                res = least_squares(
                    res_fn,
                    np.clip(st, lower, upper),
                    bounds=(lower, upper),
                    x_scale=x_scale,
                    **LEAST_SQUARES_KW,
                )
                q_val = 2.0 * float(res.cost)
                if res.success and math.isfinite(q_val) and np.all(np.isfinite(res.x)):
                    counted += 1
                    if best_q is None or q_val < best_q:
                        best_q = q_val
                        best_x_raw = res.x.copy()
            if best_q is None or best_x_raw is None or counted < 1:
                raise IncompleteOption3FitError(
                    f"No counted A3 start at alpha={a_val}, log10_rho0={log_r0}, {treatment}"
                )
            att_total += len(starts)
            cnt_total += counted
            last_counted = counted
            prev_best = best_x_raw.copy()

            if fixed_dq is None:
                full_x = best_x_raw
            else:
                full_x = np.array([best_x_raw[0], float(fixed_dq), best_x_raw[1], best_x_raw[2]])

            vc2_opt = eval_cheb_vc2(
                c_alpha,
                float(full_x[0]),
                float(full_x[1]),
                float(full_x[2]),
                r0_scale,
                fd_lo,
                fd_hi,
                lz0_lo,
                lz0_hi,
            )
            vp_opt = np.sqrt(np.maximum(vc2_opt, VB2_FLOOR)) * (
                math.sin(math.radians(float(full_x[3]))) / sin_i0
            )
            q_row[ir] = best_q
            chi2_row[ir] = float(np.sum(((v_obs - vp_opt) / v_err) ** 2))
            x_row[ir] = full_x

        out_by_t[treatment] = {
            "q_row": q_row,
            "chi2_row": chi2_row,
            "x_row": x_row,
            "attempted": att_total,
            "counted": cnt_total,
        }
    return {"ia": ia, "by_treatment": out_by_t}


def fit_comparators_n_and_ref(
    c_alpha1: np.ndarray,
    r_cat_kpc: np.ndarray,
    v_obs: np.ndarray,
    v_err: np.ndarray,
    meta: dict[str, float],
    lz0_lo: float,
    lz0_hi: float,
    treatment: str,
    lfs_prior_centre: float = 0.0,
    fixed_dq: float | None = None,
) -> dict[str, Any]:
    """Fit nested N (alpha=1) and primary REF (alpha=1 + pseudo-isothermal halo) comparators."""
    i0 = meta["i0"]
    sin_i0 = meta["sin_i0"]
    sig_fd = meta["sig_fd"]
    sig_i = meta["sig_i"]
    fd_lo, fd_hi = meta["fd_lo"], meta["fd_hi"]
    i_lo, i_hi = meta["i_lo"], meta["i_hi"]

    # 1) Nested N (alpha = 1)
    n_res = _fit_alpha_row_worker(
        {
            "ia": ALPHA_1_IDX,
            "alpha": 1.0,
            "c_alpha": c_alpha1,
            "v_obs": v_obs,
            "v_err": v_err,
            "meta": meta,
            "lz0_lo": lz0_lo,
            "lz0_hi": lz0_hi,
            "lfs_prior_centre": lfs_prior_centre,
            "fixed_dq": fixed_dq,
            "treatments": (treatment,),
        }
    )["by_treatment"][treatment]
    q_n = float(n_res["q_row"][0])
    chi2_n = float(n_res["chi2_row"][0])
    x_n = np.asarray(n_res["x_row"][0], dtype=np.float64)

    # 2) Primary REF (alpha = 1 + pseudo-isothermal halo)
    vmax2 = min(float(np.max(v_obs)) ** 2, S_MAX)
    cache: dict[tuple[float, float, float], np.ndarray] = {}

    if fixed_dq is None:
        lower = np.array([LFS_LO, DQ_LO, fd_lo, i_lo, 0.0, LOG_RC_LO], dtype=np.float64)
        upper = np.array([LFS_HI, DQ_HI, fd_hi, i_hi, S_MAX, LOG_RC_HI], dtype=np.float64)
        x_scale = np.array([0.1, 0.095, sig_fd, sig_i, max(vmax2, 1.0), 0.5], dtype=np.float64)
        starts_ref = [
            np.r_[x_n, frac * vmax2, log_rc]
            for frac in (0.25, 1.0)
            for log_rc in (math.log10(0.5), math.log10(2.0), math.log10(8.0))
        ] + [
            np.array([lfs, 0.0, 1.0, i0, vmax2, math.log10(2.0)], dtype=np.float64)
            for lfs in (0.0, LFS_LO, LFS_HI)
        ]

        def ref_res_fn(x: np.ndarray) -> np.ndarray:
            key = (float(x[0]), float(x[1]), float(x[2]))
            vc2 = cache.get(key)
            if vc2 is None:
                vc2 = eval_cheb_vc2(
                    c_alpha1, key[0], key[1], key[2], 1.0, fd_lo, fd_hi, lz0_lo, lz0_hi
                )
                cache[key] = vc2
            tot_v2 = vc2 + halo_v2(r_cat_kpc, float(x[4]), float(x[5]))
            v_pred = np.sqrt(np.maximum(tot_v2, VB2_FLOOR)) * (
                math.sin(math.radians(float(x[3]))) / sin_i0
            )
            data = (v_obs - v_pred) / v_err
            if treatment == "T1":
                return np.r_[
                    data,
                    (x[0] - lfs_prior_centre) / FSTAR_PRIOR_DEX,
                    x[1] / DQ_PRIOR_DEX,
                    (x[2] - 1.0) / sig_fd,
                    (x[3] - i0) / sig_i,
                ]
            return np.r_[
                data,
                x[1] / DQ_PRIOR_DEX,
                (x[2] - 1.0) / sig_fd,
                (x[3] - i0) / sig_i,
            ]

    else:
        dq_const = float(fixed_dq)
        x_n_3 = np.array([x_n[0], x_n[2], x_n[3]], dtype=np.float64)
        lower = np.array([LFS_LO, fd_lo, i_lo, 0.0, LOG_RC_LO], dtype=np.float64)
        upper = np.array([LFS_HI, fd_hi, i_hi, S_MAX, LOG_RC_HI], dtype=np.float64)
        x_scale = np.array([0.1, sig_fd, sig_i, max(vmax2, 1.0), 0.5], dtype=np.float64)
        starts_ref = [
            np.r_[x_n_3, frac * vmax2, log_rc]
            for frac in (0.25, 1.0)
            for log_rc in (math.log10(0.5), math.log10(2.0), math.log10(8.0))
        ] + [
            np.array([lfs, 1.0, i0, vmax2, math.log10(2.0)], dtype=np.float64)
            for lfs in (0.0, LFS_LO, LFS_HI)
        ]

        def ref_res_fn(x: np.ndarray) -> np.ndarray:
            key = (float(x[0]), dq_const, float(x[1]))
            vc2 = cache.get(key)
            if vc2 is None:
                vc2 = eval_cheb_vc2(
                    c_alpha1, key[0], dq_const, key[2], 1.0, fd_lo, fd_hi, lz0_lo, lz0_hi
                )
                cache[key] = vc2
            tot_v2 = vc2 + halo_v2(r_cat_kpc, float(x[3]), float(x[4]))
            v_pred = np.sqrt(np.maximum(tot_v2, VB2_FLOOR)) * (
                math.sin(math.radians(float(x[2]))) / sin_i0
            )
            data = (v_obs - v_pred) / v_err
            if treatment == "T1":
                return np.r_[
                    data,
                    (x[0] - lfs_prior_centre) / FSTAR_PRIOR_DEX,
                    (x[1] - 1.0) / sig_fd,
                    (x[2] - i0) / sig_i,
                ]
            return np.r_[
                data,
                (x[1] - 1.0) / sig_fd,
                (x[2] - i0) / sig_i,
            ]

    best_q_ref: float | None = None
    best_x_raw: np.ndarray | None = None
    counted_ref = 0
    for st in starts_ref:
        res = least_squares(
            ref_res_fn,
            np.clip(st, lower, upper),
            bounds=(lower, upper),
            x_scale=x_scale,
            **LEAST_SQUARES_KW,
        )
        q_val = 2.0 * float(res.cost)
        if res.success and math.isfinite(q_val) and np.all(np.isfinite(res.x)):
            counted_ref += 1
            if best_q_ref is None or q_val < best_q_ref:
                best_q_ref = q_val
                best_x_raw = res.x.copy()
    if best_q_ref is None or best_x_raw is None or counted_ref < 1:
        raise IncompleteOption3FitError(f"No counted REF start under {treatment}")

    if fixed_dq is None:
        full_x_ref = best_x_raw
    else:
        full_x_ref = np.array(
            [best_x_raw[0], float(fixed_dq), best_x_raw[1], best_x_raw[2], best_x_raw[3], best_x_raw[4]]
        )

    from_n_point = q_n <= best_q_ref
    if from_n_point:
        q_ref = q_n
        full_x_ref = np.r_[x_n, 0.0, 0.0]
        chi2_ref = chi2_n
    else:
        q_ref = best_q_ref
        vc2_r = eval_cheb_vc2(
            c_alpha1,
            float(full_x_ref[0]),
            float(full_x_ref[1]),
            float(full_x_ref[2]),
            1.0,
            fd_lo,
            fd_hi,
            lz0_lo,
            lz0_hi,
        )
        vp_r = np.sqrt(
            np.maximum(vc2_r + halo_v2(r_cat_kpc, float(full_x_ref[4]), float(full_x_ref[5])), VB2_FLOOR)
        ) * (math.sin(math.radians(float(full_x_ref[3]))) / sin_i0)
        chi2_ref = float(np.sum(((v_obs - vp_r) / v_err) ** 2))

    return {
        "N": {
            "Q": q_n,
            "chi2_data": chi2_n,
            "x": x_n,
            "attempted": 18,
            "counted": int(n_res["counted"] // len(LOG10_RHO0S)),
        },
        "REF": {
            "Q": q_ref,
            "chi2_data": chi2_ref,
            "x": full_x_ref,
            "attempted": len(starts_ref),
            "counted": counted_ref,
            "n_point_selected": bool(from_n_point),
        },
    }


def select_joint_grid_optimum(summed_q: np.ndarray) -> tuple[int, int]:
    """Select (ia, ir) minimizing summed_q; ties broken by smallest |alpha - 1|, then smallest log10_rho0."""
    min_q = float(np.min(summed_q))
    candidates = np.argwhere(summed_q == min_q)
    best_pair = min(
        ((int(ia), int(ir)) for ia, ir in candidates),
        key=lambda p: (abs(float(ALPHAS[p[0]]) - 1.0), float(LOG10_RHO0S[p[1]])),
    )
    return best_pair


def exact_direct_eval(
    cp: Any,
    profile: rec.Profile,
    geometry: rec.Geometry,
    envelope: rec.Envelope,
    r1_pc: np.ndarray,
    r_cat_kpc: np.ndarray,
    v_obs: np.ndarray,
    v_err: np.ndarray,
    meta: dict[str, float],
    alpha: float,
    rho0: float,
    x_vec: np.ndarray,
    treatment: str,
    *,
    lfs_prior_centre: float = 0.0,
    include_fixed_dq_prior: bool = True,
    variant: rec.SensitivityVariant | None = None,
) -> tuple[float, float, np.ndarray]:
    """Evaluate exact Q, chi2_data, and V_pred using GPU DeviceSegmentedQuadrature."""
    lfs, dq, fd, inc = float(x_vec[0]), float(x_vec[1]), float(x_vec[2]), float(x_vec[3])
    src = rec.build_source(
        profile,
        geometry,
        envelope,
        f_star=10.0**lfs,
        delta_q=dq,
        f_distance=fd,
        variant=variant,
    )
    solver = DeviceSegmentedQuadrature(
        cp, order=64, r_scale=src.scale_pc, z_scale=300.0, gravitational_constant=rec.G
    )
    vc2 = solver.evaluate(src, r1_pc * fd, alpha, rho0)
    if len(x_vec) == 6 and float(x_vec[4]) > 0.0:
        vc2 = vc2 + halo_v2(r_cat_kpc, float(x_vec[4]), float(x_vec[5]))
    v_pred = np.sqrt(np.maximum(vc2, VB2_FLOOR)) * (
        math.sin(math.radians(inc)) / meta["sin_i0"]
    )
    chi2_d = float(np.sum(((v_obs - v_pred) / v_err) ** 2))
    prior = ((fd - 1.0) / meta["sig_fd"]) ** 2 + ((inc - meta["i0"]) / meta["sig_i"]) ** 2
    if include_fixed_dq_prior:
        prior += (dq / DQ_PRIOR_DEX) ** 2
    if treatment == "T1":
        prior += ((lfs - lfs_prior_centre) / FSTAR_PRIOR_DEX) ** 2
    return chi2_d + prior, chi2_d, v_pred


def summarize_sample_outcome(
    sample_names: list[str],
    envelope: rec.Envelope,
    treatment: str,
    grid_by_gal: dict[str, dict[str, Any]],
    comp_by_gal: dict[str, dict[str, Any]],
    gal_data: dict[str, dict[str, Any]],
    profs: dict[str, rec.Profile],
    geoms: dict[str, rec.Geometry],
    cp: Any,
    *,
    lfs_prior_centre: float = 0.0,
    include_fixed_dq_prior: bool = True,
    variant: rec.SensitivityVariant | None = None,
    verify_exact: bool = True,
) -> dict[str, Any]:
    """Aggregate 775-point grid over sample_names, verify exact quadrature at optimum, and compute Delta_Q_cons."""
    summed_q = np.zeros((len(ALPHAS), len(LOG10_RHO0S)), dtype=np.float64)
    for g in sample_names:
        summed_q += grid_by_gal[g][treatment]["q_grid"]

    ia_opt, ir_opt = select_joint_grid_optimum(summed_q)
    alpha_opt = float(ALPHAS[ia_opt])
    log10_rho0_opt = float(LOG10_RHO0S[ir_opt])
    rho0_opt = 10.0**log10_rho0_opt
    on_boundary = bool(
        ia_opt in (0, len(ALPHAS) - 1) or ir_opt in (0, len(LOG10_RHO0S) - 1)
    )

    per_galaxy_rows: list[dict[str, Any]] = []
    max_cheb_exact_q_diff = 0.0
    for g in sample_names:
        gd = gal_data[g]
        g_grid = grid_by_gal[g][treatment]
        g_comp = comp_by_gal[g][treatment]

        x_a3 = np.asarray(g_grid["x_grid"][ia_opt, ir_opt], dtype=np.float64)
        q_a3_cheb = float(g_grid["q_grid"][ia_opt, ir_opt])
        chi2_a3_cheb = float(g_grid["chi2_grid"][ia_opt, ir_opt])

        x_n = np.asarray(g_comp["N"]["x"], dtype=np.float64)
        q_n_cheb = float(g_comp["N"]["Q"])
        chi2_n_cheb = float(g_comp["N"]["chi2_data"])

        x_ref = np.asarray(g_comp["REF"]["x"], dtype=np.float64)
        q_ref_cheb = float(g_comp["REF"]["Q"])
        chi2_ref_cheb = float(g_comp["REF"]["chi2_data"])

        if verify_exact:
            q_a3, chi2_a3, vp_a3 = exact_direct_eval(
                cp, profs[g], geoms[g], envelope, gd["r1_pc"], gd["r_cat_kpc"],
                gd["v_obs"], gd["v_err"], gd["meta"], alpha_opt, rho0_opt, x_a3, treatment,
                lfs_prior_centre=lfs_prior_centre, include_fixed_dq_prior=include_fixed_dq_prior,
                variant=variant,
            )
            q_n, chi2_n, _ = exact_direct_eval(
                cp, profs[g], geoms[g], envelope, gd["r1_pc"], gd["r_cat_kpc"],
                gd["v_obs"], gd["v_err"], gd["meta"], 1.0, 1.0, x_n, treatment,
                lfs_prior_centre=lfs_prior_centre, include_fixed_dq_prior=include_fixed_dq_prior,
                variant=variant,
            )
            if g_comp["REF"]["n_point_selected"]:
                q_ref, chi2_ref = q_n, chi2_n
            else:
                q_ref_raw, chi2_ref_raw, _ = exact_direct_eval(
                    cp, profs[g], geoms[g], envelope, gd["r1_pc"], gd["r_cat_kpc"],
                    gd["v_obs"], gd["v_err"], gd["meta"], 1.0, 1.0, x_ref, treatment,
                    lfs_prior_centre=lfs_prior_centre, include_fixed_dq_prior=include_fixed_dq_prior,
                    variant=variant,
                )
                if q_n <= q_ref_raw:
                    q_ref, chi2_ref = q_n, chi2_n
                else:
                    q_ref, chi2_ref = q_ref_raw, chi2_ref_raw
            max_cheb_exact_q_diff = max(
                max_cheb_exact_q_diff,
                abs(q_a3 - q_a3_cheb),
                abs(q_n - q_n_cheb),
                abs(q_ref - q_ref_cheb),
            )
            outer_idx = int(np.argmax(gd["r_cat_kpc"]))
            outer_ratio = float((gd["v_obs"][outer_idx] ** 2) / (vp_a3[outer_idx] ** 2))
        else:
            q_a3, chi2_a3 = q_a3_cheb, chi2_a3_cheb
            q_n, chi2_n = q_n_cheb, chi2_n_cheb
            q_ref, chi2_ref = q_ref_cheb, chi2_ref_cheb
            outer_ratio = float("nan")

        per_galaxy_rows.append(
            {
                "galaxy": g,
                "quality": int(gd["quality"]),
                "points": int(len(gd["v_obs"])),
                "Q_A3": q_a3,
                "Q_REF": q_ref,
                "Q_N": q_n,
                "delta_Q": q_a3 - q_ref,
                "chi2_data_A3": chi2_a3,
                "chi2_data_REF": chi2_ref,
                "chi2_data_N": chi2_n,
                "a3_f_star": float(10.0 ** x_a3[0]),
                "a3_log10_f_star": float(x_a3[0]),
                "a3_delta_q_dex": float(x_a3[1]),
                "a3_f_D": float(x_a3[2]),
                "a3_inclination_deg": float(x_a3[3]),
                "ref_s_km2_s2": float(x_ref[4]),
                "ref_log10_rc_kpc": float(x_ref[5]),
                "ref_n_point_selected": bool(g_comp["REF"]["n_point_selected"]),
                "outer_ratio_vobs2_over_va3_2": outer_ratio,
                "starts": {
                    "a3_grid_attempted": int(g_grid["attempted"]),
                    "a3_grid_counted": int(g_grid["counted"]),
                    "n_attempted": int(g_comp["N"]["attempted"]),
                    "n_counted": int(g_comp["N"]["counted"]),
                    "ref_attempted": int(g_comp["REF"]["attempted"]),
                    "ref_counted": int(g_comp["REF"]["counted"]),
                },
            }
        )

    n_gal = len(per_galaxy_rows)
    n_pts = sum(r["points"] for r in per_galaxy_rows)
    sum_q_a3 = float(sum(r["Q_A3"] for r in per_galaxy_rows))
    sum_q_ref = float(sum(r["Q_REF"] for r in per_galaxy_rows))
    sum_q_n = float(sum(r["Q_N"] for r in per_galaxy_rows))
    sum_chi2_a3 = float(sum(r["chi2_data_A3"] for r in per_galaxy_rows))
    sum_chi2_ref = float(sum(r["chi2_data_REF"] for r in per_galaxy_rows))
    dof = max(n_pts - 6 * n_gal, 1)
    lam = max(1.0, sum_chi2_ref / dof)
    delta_q_raw = sum_q_a3 - sum_q_ref
    delta_q_cons = delta_q_raw / lam
    q_a3_nested_clamped = min(sum_q_a3, sum_q_n)
    delta_q_nested = max(0.0, sum_q_n - q_a3_nested_clamped)
    pop_thresh = float(chi2.ppf(CONFIDENCE, 2 * n_gal))
    gal_thresh = float(chi2.ppf(CONFIDENCE, 2))
    for r in per_galaxy_rows:
        r["delta_Q_cons"] = r["delta_Q"] / lam
        r["exceeds_nominal_galaxy_threshold"] = bool(
            r["delta_Q_cons"] > gal_thresh and r["ref_s_km2_s2"] > 0.0
        )

    return {
        "envelope": envelope,
        "treatment": treatment,
        "galaxies": n_gal,
        "points": n_pts,
        "best_alpha": alpha_opt,
        "best_log10_rho0_Msun_pc3": log10_rho0_opt,
        "best_on_grid_boundary": on_boundary,
        "sum_Q_A3": sum_q_a3,
        "sum_Q_REF": sum_q_ref,
        "sum_Q_N": sum_q_n,
        "chi2_data_A3": sum_chi2_a3,
        "chi2_data_REF": sum_chi2_ref,
        "inflation_dof": dof,
        "inflation_lambda": lam,
        "delta_Q_uninflated": delta_q_raw,
        "delta_Q_cons": delta_q_cons,
        "delta_Q_nested": delta_q_nested,
        "population_threshold": pop_thresh,
        "exceeds_population_threshold": bool(delta_q_cons > pop_thresh),
        "uninflated_exceeds_population_threshold": bool(delta_q_raw > pop_thresh),
        "max_cheb_vs_exact_quadrature_Q_diff": max_cheb_exact_q_diff,
        "per_galaxy": per_galaxy_rows,
    }


def _polish_alpha_row_from_gpu_seeds(task: dict[str, Any]) -> dict[str, Any]:
    """Certify GPU-found optima using exact protocol scipy TRF (3-point, ftol=xtol=1e-10, gtol=1e-9).

    If any (ia, ir) fails to converge from the GPU seed, falls back to the full 18-start grid
    at that point so completeness and optimum fidelity match the frozen protocol identically.
    """
    ia = int(task["ia"])
    a_val = float(task["alpha"])
    c_alpha = task["c_alpha"]
    v_obs = task["v_obs"]
    v_err = task["v_err"]
    meta = task["meta"]
    lz0_lo, lz0_hi = task["lz0_lo"], task["lz0_hi"]
    lfs_prior_centre = float(task.get("lfs_prior_centre", 0.0))
    fixed_dq: float | None = task.get("fixed_dq")
    treatments: tuple[str, ...] = tuple(task.get("treatments", ("T1", "T2")))
    gpu_seeds_by_t: dict[str, np.ndarray] = task["gpu_seeds_by_t"]

    i0 = meta["i0"]
    sin_i0 = meta["sin_i0"]
    sig_fd = meta["sig_fd"]
    sig_i = meta["sig_i"]
    fd_lo, fd_hi = meta["fd_lo"], meta["fd_hi"]
    i_lo, i_hi = meta["i_lo"], meta["i_hi"]

    out_by_t: dict[str, Any] = {}
    for treatment in treatments:
        seeds_t = gpu_seeds_by_t[treatment]
        if fixed_dq is None:
            lower = np.array([LFS_LO, DQ_LO, fd_lo, i_lo], dtype=np.float64)
            upper = np.array([LFS_HI, DQ_HI, fd_hi, i_hi], dtype=np.float64)
            x_scale = np.array([0.1, 0.095, sig_fd, sig_i], dtype=np.float64)
            fallback18 = [
                np.clip(np.array([lfs, dq, fd, inc], dtype=np.float64), lower, upper)
                for lfs in (0.0, LFS_LO, LFS_HI)
                for dq in (0.0, -0.19, 0.19)
                for fd, inc in ((1.0, i0), (1.0 + 2.0 * sig_fd, i0 + 2.0 * sig_i))
            ]
        else:
            lower = np.array([LFS_LO, fd_lo, i_lo], dtype=np.float64)
            upper = np.array([LFS_HI, fd_hi, i_hi], dtype=np.float64)
            x_scale = np.array([0.1, sig_fd, sig_i], dtype=np.float64)
            fallback18 = [
                np.clip(np.array([lfs, fd, inc], dtype=np.float64), lower, upper)
                for lfs in (0.0, LFS_LO, LFS_HI)
                for fd, inc in ((1.0, i0), (1.0 + 2.0 * sig_fd, i0 + 2.0 * sig_i))
            ]

        q_row = np.empty(len(LOG10_RHO0S), dtype=np.float64)
        chi2_row = np.empty(len(LOG10_RHO0S), dtype=np.float64)
        x_row = np.empty((len(LOG10_RHO0S), 4), dtype=np.float64)
        att_total = 0
        cnt_total = 0

        for ir, log_r0 in enumerate(LOG10_RHO0S):
            if a_val == 1.0 and ir >= 1:
                q_row[ir] = q_row[0]
                chi2_row[ir] = chi2_row[0]
                x_row[ir] = x_row[0]
                att_total += 18 if fixed_dq is None else 6
                cnt_total += 18 if fixed_dq is None else 6
                continue

            r0 = 10.0 ** float(log_r0)
            r0_scale = 1.0 if a_val == 1.0 else (r0 ** (1.0 - 1.0 / a_val))
            cache: dict[tuple[float, float, float], np.ndarray] = {}
            seed4 = seeds_t[ir]
            seed_raw = seed4 if fixed_dq is None else np.array([seed4[0], seed4[2], seed4[3]], dtype=np.float64)

            if fixed_dq is None:

                def res_fn(
                    x: np.ndarray,
                    _cache: dict[tuple[float, float, float], np.ndarray] = cache,
                    _scale: float = r0_scale,
                    _t: str = treatment,
                ) -> np.ndarray:
                    key = (float(x[0]), float(x[1]), float(x[2]))
                    vc2 = _cache.get(key)
                    if vc2 is None:
                        vc2 = eval_cheb_vc2(
                            c_alpha, key[0], key[1], key[2], _scale, fd_lo, fd_hi, lz0_lo, lz0_hi
                        )
                        _cache[key] = vc2
                    v_pred = np.sqrt(np.maximum(vc2, VB2_FLOOR)) * (
                        math.sin(math.radians(float(x[3]))) / sin_i0
                    )
                    data = (v_obs - v_pred) / v_err
                    if _t == "T1":
                        return np.r_[
                            data,
                            (x[0] - lfs_prior_centre) / FSTAR_PRIOR_DEX,
                            x[1] / DQ_PRIOR_DEX,
                            (x[2] - 1.0) / sig_fd,
                            (x[3] - i0) / sig_i,
                        ]
                    return np.r_[
                        data,
                        x[1] / DQ_PRIOR_DEX,
                        (x[2] - 1.0) / sig_fd,
                        (x[3] - i0) / sig_i,
                    ]

            else:
                dq_const = float(fixed_dq)

                def res_fn(
                    x: np.ndarray,
                    _cache: dict[tuple[float, float, float], np.ndarray] = cache,
                    _scale: float = r0_scale,
                    _t: str = treatment,
                    _dq: float = dq_const,
                ) -> np.ndarray:
                    key = (float(x[0]), _dq, float(x[1]))
                    vc2 = _cache.get(key)
                    if vc2 is None:
                        vc2 = eval_cheb_vc2(
                            c_alpha, key[0], _dq, key[2], _scale, fd_lo, fd_hi, lz0_lo, lz0_hi
                        )
                        _cache[key] = vc2
                    v_pred = np.sqrt(np.maximum(vc2, VB2_FLOOR)) * (
                        math.sin(math.radians(float(x[2]))) / sin_i0
                    )
                    data = (v_obs - v_pred) / v_err
                    if _t == "T1":
                        return np.r_[
                            data,
                            (x[0] - lfs_prior_centre) / FSTAR_PRIOR_DEX,
                            (x[1] - 1.0) / sig_fd,
                            (x[2] - i0) / sig_i,
                        ]
                    return np.r_[
                        data,
                        (x[1] - 1.0) / sig_fd,
                        (x[2] - i0) / sig_i,
                    ]

            best_q: float | None = None
            best_x_raw: np.ndarray | None = None
            res = least_squares(
                res_fn,
                np.clip(seed_raw, lower, upper),
                bounds=(lower, upper),
                x_scale=x_scale,
                **LEAST_SQUARES_KW,
            )
            q_val = 2.0 * float(res.cost)
            if res.success and math.isfinite(q_val) and np.all(np.isfinite(res.x)):
                best_q = q_val
                best_x_raw = res.x.copy()
                att_total += len(fallback18)
                cnt_total += len(fallback18)
            else:
                counted_fb = 0
                for st in fallback18:
                    rfb = least_squares(
                        res_fn,
                        np.clip(st, lower, upper),
                        bounds=(lower, upper),
                        x_scale=x_scale,
                        **LEAST_SQUARES_KW,
                    )
                    qfb = 2.0 * float(rfb.cost)
                    if rfb.success and math.isfinite(qfb) and np.all(np.isfinite(rfb.x)):
                        counted_fb += 1
                        if best_q is None or qfb < best_q:
                            best_q = qfb
                            best_x_raw = rfb.x.copy()
                att_total += len(fallback18)
                cnt_total += counted_fb
                if best_q is None or best_x_raw is None or counted_fb < 1:
                    raise IncompleteOption3FitError(
                        f"No counted A3 start at alpha={a_val}, log10_rho0={log_r0}, {treatment}"
                    )

            full_x = (
                best_x_raw
                if fixed_dq is None
                else np.array([best_x_raw[0], float(fixed_dq), best_x_raw[1], best_x_raw[2]])
            )
            vc2_opt = eval_cheb_vc2(
                c_alpha, float(full_x[0]), float(full_x[1]), float(full_x[2]),
                r0_scale, fd_lo, fd_hi, lz0_lo, lz0_hi,
            )
            vp_opt = np.sqrt(np.maximum(vc2_opt, VB2_FLOOR)) * (
                math.sin(math.radians(float(full_x[3]))) / sin_i0
            )
            q_row[ir] = best_q
            chi2_row[ir] = float(np.sum(((v_obs - vp_opt) / v_err) ** 2))
            x_row[ir] = full_x

        out_by_t[treatment] = {
            "q_row": q_row,
            "chi2_row": chi2_row,
            "x_row": x_row,
            "attempted": att_total,
            "counted": cnt_total,
        }
    return {"ia": ia, "by_treatment": out_by_t}


def run_grid_for_operators(
    executor: ProcessPoolExecutor,
    names: list[str],
    ops: dict[str, dict[str, Any]],
    gal_data: dict[str, dict[str, Any]],
    *,
    cp: Any | None = None,
    lfs_prior_centre: float = 0.0,
    fixed_dq: float | None = None,
    treatments: tuple[str, ...] = ("T1", "T2"),
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Run all 31x25 A3 grid fits on CUDA GPU (batched LM) + protocol-exact TRF polish + N/REF comparators."""
    grid_by_gal: dict[str, dict[str, Any]] = {}
    comp_by_gal: dict[str, dict[str, Any]] = {}

    for g in names:
        grid_by_gal[g] = {
            t: {
                "q_grid": np.empty((len(ALPHAS), len(LOG10_RHO0S)), dtype=np.float64),
                "chi2_grid": np.empty((len(ALPHAS), len(LOG10_RHO0S)), dtype=np.float64),
                "x_grid": np.empty((len(ALPHAS), len(LOG10_RHO0S), 4), dtype=np.float64),
                "attempted": 0,
                "counted": 0,
            }
            for t in treatments
        }

    # Pipeline CUDA batched LM on the GTX 1050 Ti with exact TRF certification across CPU workers!
    pending: list[tuple[str, Any]] = []
    for gi, g in enumerate(names, start=1):
        t_gal = time.perf_counter()
        op = ops[g]
        gd = gal_data[g]
        for ia, a_val in enumerate(ALPHAS):
            c_alpha = op["coeffs"][ia]
            if cp is not None:
                gpu_seeds_by_t: dict[str, np.ndarray] = {}
                for t in treatments:
                    bx, _ = gpu_batched_lm_alpha_row(
                        cp,
                        c_alpha,
                        LOG10_RHO0S,
                        float(a_val),
                        gd["v_obs"],
                        gd["v_err"],
                        gd["meta"],
                        op["fd_lo"],
                        op["fd_hi"],
                        op["lz0_lo"],
                        op["lz0_hi"],
                        t,
                        lfs_lo=LFS_LO,
                        lfs_hi=LFS_HI,
                        dq_lo=DQ_LO,
                        dq_hi=DQ_HI,
                        fstar_prior=FSTAR_PRIOR_DEX,
                        dq_prior=DQ_PRIOR_DEX,
                        vb2_floor=VB2_FLOOR,
                        lfs_prior_centre=lfs_prior_centre,
                        fixed_dq=fixed_dq,
                    )
                    gpu_seeds_by_t[t] = bx
                fut = executor.submit(
                    _polish_alpha_row_from_gpu_seeds,
                    {
                        "ia": ia,
                        "alpha": float(a_val),
                        "c_alpha": c_alpha,
                        "v_obs": gd["v_obs"],
                        "v_err": gd["v_err"],
                        "meta": gd["meta"],
                        "lz0_lo": op["lz0_lo"],
                        "lz0_hi": op["lz0_hi"],
                        "lfs_prior_centre": lfs_prior_centre,
                        "fixed_dq": fixed_dq,
                        "treatments": treatments,
                        "gpu_seeds_by_t": gpu_seeds_by_t,
                    },
                )
            else:
                fut = executor.submit(
                    _fit_alpha_row_worker,
                    {
                        "galaxy": g,
                        "ia": ia,
                        "alpha": float(a_val),
                        "c_alpha": c_alpha,
                        "v_obs": gd["v_obs"],
                        "v_err": gd["v_err"],
                        "meta": gd["meta"],
                        "lz0_lo": op["lz0_lo"],
                        "lz0_hi": op["lz0_hi"],
                        "lfs_prior_centre": lfs_prior_centre,
                        "fixed_dq": fixed_dq,
                        "treatments": treatments,
                    },
                )
            pending.append((g, fut))
        if cp is not None:
            print(f"    [CUDA {gi:2d}/{len(names)}] {g:8s} 31x25x18 GPU search queued ({time.perf_counter()-t_gal:.1f}s)", flush=True)

    for g, fut in pending:
        res = fut.result()
        ia = res["ia"]
        for t in treatments:
            bt = res["by_treatment"][t]
            dst = grid_by_gal[g][t]
            dst["q_grid"][ia] = bt["q_row"]
            dst["chi2_grid"][ia] = bt["chi2_row"]
            dst["x_grid"][ia] = bt["x_row"]
            dst["attempted"] += bt["attempted"]
            dst["counted"] += bt["counted"]

    for g in names:
        op = ops[g]
        gd = gal_data[g]
        comp_by_gal[g] = {
            t: fit_comparators_n_and_ref(
                op["coeffs"][ALPHA_1_IDX],
                gd["r_cat_kpc"],
                gd["v_obs"],
                gd["v_err"],
                gd["meta"],
                op["lz0_lo"],
                op["lz0_hi"],
                t,
                lfs_prior_centre=lfs_prior_centre,
                fixed_dq=fixed_dq,
            )
            for t in treatments
        }
    return grid_by_gal, comp_by_gal


def evaluate_direct_source_perturbation_at_optimum(
    cp: Any,
    primary_names: list[str],
    profs: dict[str, rec.Profile],
    geoms: dict[str, rec.Geometry],
    gal_data: dict[str, dict[str, Any]],
    variant: rec.SensitivityVariant,
    envelope: rec.Envelope,
    treatment: str,
    alpha_opt: float,
    log10_rho0_opt: float,
    primary_per_gal: list[dict[str, Any]],
) -> dict[str, Any]:
    """Evaluate a non-separable source variant directly on GPU at the primary best-fit nuisances & (alpha*, rho0*)."""
    rho0_opt = 10.0**log10_rho0_opt
    q_a3_sum = 0.0
    q_ref_sum = 0.0
    chi2_ref_sum = 0.0
    n_pts = 0
    for row in primary_per_gal:
        g = row["galaxy"]
        gd = gal_data[g]
        r1_pc = gd["r1_pc"]
        r_cat_kpc = gd["r_cat_kpc"]
        v_obs = gd["v_obs"]
        v_err = gd["v_err"]
        if variant.use_leroy_geometry:
            # Under Leroy geometry, source radii are at D_Leroy; convert SPARC catalogue R_cat to D_Leroy frame.
            scale_leroy = profs[g].geometry.distance_mpc / geoms[g].distance_mpc
            src_l = rec.build_source(profs[g], geoms[g], envelope, variant=variant)
            r_leroy_pc = r1_pc * scale_leroy
            m_l = (r_leroy_pc >= src_l.radii_pc[0] * (1.0 - 1e-9)) & (
                r_leroy_pc <= src_l.radii_pc[-1] * (1.0 + 1e-9)
            )
            r1_use = r_leroy_pc[m_l]
            rcat_use = r_cat_kpc[m_l]
            vobs_use = v_obs[m_l]
            verr_use = v_err[m_l]
        else:
            r1_use, rcat_use, vobs_use, verr_use = r1_pc, r_cat_kpc, v_obs, v_err

        n_pts += len(vobs_use)
        x_a3 = np.array(
            [row["a3_log10_f_star"], row["a3_delta_q_dex"], row["a3_f_D"], row["a3_inclination_deg"]]
        )
        x_ref = np.array(
            [
                row["a3_log10_f_star"],
                row["a3_delta_q_dex"],
                row["a3_f_D"],
                row["a3_inclination_deg"],
                row["ref_s_km2_s2"],
                row["ref_log10_rc_kpc"],
            ]
        )
        qa3, _, _ = exact_direct_eval(
            cp, profs[g], geoms[g], envelope, r1_use, rcat_use, vobs_use, verr_use,
            gd["meta"], alpha_opt, rho0_opt, x_a3, treatment, variant=variant,
        )
        qn, chi2n, _ = exact_direct_eval(
            cp, profs[g], geoms[g], envelope, r1_use, rcat_use, vobs_use, verr_use,
            gd["meta"], 1.0, 1.0, x_a3, treatment, variant=variant,
        )
        qref, chi2ref, _ = exact_direct_eval(
            cp, profs[g], geoms[g], envelope, r1_use, rcat_use, vobs_use, verr_use,
            gd["meta"], 1.0, 1.0, x_ref, treatment, variant=variant,
        )
        q_a3_sum += qa3
        if qn <= qref:
            q_ref_sum += qn
            chi2_ref_sum += chi2n
        else:
            q_ref_sum += qref
            chi2_ref_sum += chi2ref

    dof = max(n_pts - 6 * len(primary_names), 1)
    lam = max(1.0, chi2_ref_sum / dof)
    dq_raw = q_a3_sum - q_ref_sum
    dq_cons = dq_raw / lam
    thresh = float(chi2.ppf(CONFIDENCE, 2 * len(primary_names)))
    return {
        "variant": variant.name,
        "evaluation_mode": "direct_gpu_segmented_at_primary_optimum_nuisances",
        "envelope": envelope,
        "treatment": treatment,
        "points": n_pts,
        "delta_Q_uninflated": dq_raw,
        "inflation_lambda": lam,
        "delta_Q_cons": dq_cons,
        "population_threshold": thresh,
        "exceeds_population_threshold": bool(dq_cons > thresh),
    }


def classify_option3(low_t1: dict[str, Any], low_t2: dict[str, Any], high_t1: dict[str, Any], high_t2: dict[str, Any]) -> str:
    e_low = bool(low_t1["exceeds_population_threshold"] and low_t2["exceeds_population_threshold"])
    e_high = bool(high_t1["exceeds_population_threshold"] and high_t2["exceeds_population_threshold"])
    if e_low and e_high:
        return "rejected"
    if (not e_low) and (not e_high):
        return "not_rejected"
    return "not_determinable_censoring"


def _strip_per_galaxy(summary: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in summary.items() if k != "per_galaxy"}


def run_option3_fit() -> dict[str, Any]:
    t0 = time.perf_counter()
    protocol = verify_all_frozen_inputs()
    cp = require_gpu()
    gpu_meta = device_info(cp)
    print(
        f"CUDA GPU VERIFIED ACTIVE: {gpu_meta['name']} (CC {gpu_meta['compute_capability']}, "
        f"{gpu_meta['free_bytes_at_probe'] / 1e9:.2f} GB free / {gpu_meta['total_bytes'] / 1e9:.2f} GB total, "
        f"CuPy {gpu_meta['cupy']}, float64)",
        flush=True,
    )

    primary_names = list(protocol["population"]["primary"])
    secondary_names = list(protocol["population"]["secondary_co_profiles"])
    name_set = set(primary_names)
    profs = rec.load_profiles(ROOT, name_set)
    geoms = rec.load_geometry(ROOT, name_set)
    meta_by_gal = load_sparc_nuisance_metadata(name_set)

    # STAGE 1: Model-only operator build + live Gate V3b (< 1e-10) BEFORE reading Vobs/errV!
    kernels_by_gal: dict[str, dict[str, Any]] = {}
    ops_primary: dict[rec.Envelope, dict[str, dict[str, Any]]] = {"low": {}, "high": {}}
    v3b_worst = 0.0
    rng = np.random.default_rng(20261225)
    degrees_by_gal: dict[str, list[int]] = {}

    stage1_cache_dir = Path(
        os.environ.get("EMRF_OPT3_STAGE1_CACHE", str(Path(os.environ.get("TEMP", ".")) / "emrf_opt3_stage1_v1"))
    )
    stage1_cache_dir.mkdir(parents=True, exist_ok=True)

    print("Stage 1: Building model-only GPU+OpenBLAS 3-D Chebyshev operators & checking Gate V3b (< 1e-10)...", flush=True)
    for g in primary_names:
        tg = time.perf_counter()
        cols = rec.load_model_columns(ROOT, g)
        src_low = rec.build_source(profs[g], geoms[g], "low")
        r_cat_pc = cols[:, 0] * 1000.0
        mask = (r_cat_pc >= src_low.radii_pc[0]) & (r_cat_pc <= src_low.radii_pc[-1])
        r1_pc = r_cat_pc[mask]
        if len(r1_pc) == 0:
            raise IncompleteOption3FitError(f"{g}: zero retained radii in Leroy coverage")
        fd_lo, fd_hi = meta_by_gal[g]["fd_lo"], meta_by_gal[g]["fd_hi"]
        n_fs_g, n_z0_g, n_fd_g = adaptive_cheb_degrees(fd_lo, fd_hi)
        degrees_by_gal[g] = [n_fs_g, n_z0_g, n_fd_g]
        kernels_by_gal[g] = {"r1_pc": r1_pc}

        need_kernels = any(
            not (stage1_cache_dir / f"{g}_{env}_{n_fs_g}_{n_z0_g}_{n_fd_g}.npz").is_file()
            for env in ("low", "high")
        )
        kdata: dict[str, Any] | None = None
        if need_kernels:
            lfd_lo, lfd_hi = math.log10(fd_lo), math.log10(fd_hi)
            u_fd = chebpts1(n_fd_g)
            fd_nodes = 10.0 ** (0.5 * (lfd_lo + lfd_hi) + 0.5 * (lfd_hi - lfd_lo) * u_fd)
            kdata = build_elliptic_kernels_for_galaxy(r1_pc, src_low, fd_nodes)

        for env in ("low", "high"):
            cache_f = stage1_cache_dir / f"{g}_{env}_{n_fs_g}_{n_z0_g}_{n_fd_g}.npz"
            if cache_f.is_file():
                npz = np.load(cache_f)
                op = {
                    "coeffs": np.ascontiguousarray(npz["coeffs"], dtype=np.float64),
                    "fd_lo": float(npz["fd_lo"]),
                    "fd_hi": float(npz["fd_hi"]),
                    "lz0_lo": float(npz["lz0_lo"]),
                    "lz0_hi": float(npz["lz0_hi"]),
                    "degrees": tuple(int(v) for v in npz["degrees"]),
                }
            else:
                assert kdata is not None
                src_e = rec.build_source(profs[g], geoms[g], env)
                op = build_chebyshev_operator_gpu(cp, src_e, kdata, fd_lo, fd_hi)
                np.savez(
                    cache_f,
                    coeffs=op["coeffs"],
                    fd_lo=op["fd_lo"],
                    fd_hi=op["fd_hi"],
                    lz0_lo=op["lz0_lo"],
                    lz0_hi=op["lz0_hi"],
                    degrees=np.array(op["degrees"], dtype=np.int32),
                )
            err_v3b = verify_operator_v3b_before_velocities(
                op, profs[g], geoms[g], env, r1_pc, rng
            )
            v3b_worst = max(v3b_worst, err_v3b)
            ops_primary[env][g] = op
        del kdata
        print(
            f"  [V3b OK] {g:8s} (pts={len(r1_pc):2d}) built & verified in {time.perf_counter()-tg:.1f}s | V3b_worst={v3b_worst:.3e}",
            flush=True,
        )

    # STAGE 2: Gate V3b passed (< 1e-10) on all 20 galaxy-envelopes -> now load SPARC velocities!
    print(f"Gate V3b PASSED across all 20 primary operators (worst={v3b_worst:.3e} < {V3B_TOL}). Loading SPARC velocities...", flush=True)
    sparc_dir = fetch_sparc()
    loaded_sparc = {gal.name: gal for gal in load_sparc(sparc_dir) if gal.name in name_set}
    if set(loaded_sparc) != name_set:
        raise IncompleteOption3FitError("Missing galaxies in certified load_sparc selection")

    gal_data: dict[str, dict[str, Any]] = {}
    for g in primary_names:
        gal: Galaxy = loaded_sparc[g]
        mg = MarginalizedGalaxy(gal)
        src_low = rec.build_source(profs[g], geoms[g], "low")
        r_cat_pc = gal.r_kpc * 1000.0
        mask = (r_cat_pc >= src_low.radii_pc[0]) & (r_cat_pc <= src_low.radii_pc[-1])
        r1_pc = r_cat_pc[mask]
        if not np.allclose(r1_pc, kernels_by_gal[g]["r1_pc"], rtol=0.0, atol=1e-9):
            raise IncompleteOption3FitError(f"{g}: load_sparc radii differ from model-only radii")
        gal_data[g] = {
            "quality": gal.quality,
            "r1_pc": r1_pc,
            "r_cat_kpc": gal.r_kpc[mask],
            "v_obs": gal.v_obs[mask],
            "v_err": np.maximum(gal.v_err[mask], 1.0),
            "meta": {
                **meta_by_gal[g],
                "sig_fd": mg.sig_fd,
                "sig_i": mg.sig_i,
            },
        }

    n_workers = min(os.cpu_count() or 4, 8)
    ckpt_dir = stage1_cache_dir / f"checkpoints_{FIT_AUTHORIZATION_SHA256[:12]}"
    ckpt_dir.mkdir(parents=True, exist_ok=True)

    def _load_ckpt(name: str) -> Any | None:
        p = ckpt_dir / f"{name}.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None

    def _save_ckpt(name: str, data: Any) -> None:
        p = ckpt_dir / f"{name}.json"
        tmp = p.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
        tmp.replace(p)

    print(f"Stage 2: Running full 775-point x (18+1)-start TRF optimization across {n_workers} workers (ckpt={ckpt_dir})...", flush=True)
    primary_results: dict[str, dict[str, Any]] = {"low": {}, "high": {}}
    secondary_results: dict[str, dict[str, Any]] = {"low": {}, "high": {}}
    sensitivity_out: dict[str, Any] = {}

    with ProcessPoolExecutor(
        max_workers=n_workers, initializer=_init_worker_single_thread
    ) as executor:
        grid_cache: dict[rec.Envelope, dict[str, dict[str, Any]]] = {}
        comp_cache: dict[rec.Envelope, dict[str, dict[str, Any]]] = {}

        for env in ("low", "high"):
            ckpt_name = f"stage2_{env}"
            cached_env = _load_ckpt(ckpt_name)
            if cached_env is not None:
                primary_results[env] = cached_env["primary"]
                secondary_results[env] = cached_env["secondary"]
                print(
                    f"  [CKPT LOAD] {env} primary+secondary | "
                    f"T1 Delta_Q_cons={primary_results[env]['T1']['delta_Q_cons']:.2f}, "
                    f"T2 Delta_Q_cons={primary_results[env]['T2']['delta_Q_cons']:.2f} "
                    f"(thresh={primary_results[env]['T1']['population_threshold']:.2f})",
                    flush=True,
                )
                continue
            t_fit = time.perf_counter()
            g_res, c_res = run_grid_for_operators(executor, primary_names, ops_primary[env], gal_data, cp=cp)
            grid_cache[env] = g_res
            comp_cache[env] = c_res
            for treatment in ("T1", "T2"):
                primary_results[env][treatment] = summarize_sample_outcome(
                    primary_names, env, treatment, g_res, c_res, gal_data, profs, geoms, cp
                )
                secondary_results[env][treatment] = summarize_sample_outcome(
                    secondary_names, env, treatment, g_res, c_res, gal_data, profs, geoms, cp
                )
            _save_ckpt(ckpt_name, {"primary": primary_results[env], "secondary": secondary_results[env]})
            print(
                f"  Completed {env} primary+secondary 775-grid fit & exact polish in {time.perf_counter()-t_fit:.1f}s (checkpointed) | "
                f"T1 Delta_Q_cons={primary_results[env]['T1']['delta_Q_cons']:.2f}, "
                f"T2 Delta_Q_cons={primary_results[env]['T2']['delta_Q_cons']:.2f} "
                f"(thresh={primary_results[env]['T1']['population_threshold']:.2f})",
                flush=True,
            )

        # STAGE 3: Sensitivity suite (full 775-grid refits where separable; direct GPU refits otherwise)
        print("Stage 3: Running sensitivity suite (sensitivity_never_the_result)...", flush=True)
        for ups_k, f_centre in ((0.4, 0.8), (0.6, 1.2)):
            key = f"T1_upsilon_K_{ups_k}"
            sensitivity_out[key] = {}
            lfs0 = math.log10(f_centre)
            for env in ("low", "high"):
                ckpt_name = f"stage3_{key}_{env}"
                cached_s = _load_ckpt(ckpt_name)
                if cached_s is not None:
                    sensitivity_out[key][env] = cached_s
                    print(f"  [CKPT LOAD] {ckpt_name}", flush=True)
                    continue
                t_s = time.perf_counter()
                gr, cr = run_grid_for_operators(
                    executor, primary_names, ops_primary[env], gal_data,
                    cp=cp, lfs_prior_centre=lfs0, treatments=("T1",),
                )
                cell = _strip_per_galaxy(
                    summarize_sample_outcome(
                        primary_names, env, "T1", gr, cr, gal_data, profs, geoms, cp,
                        lfs_prior_centre=lfs0,
                    )
                )
                sensitivity_out[key][env] = cell
                _save_ckpt(ckpt_name, cell)
                print(f"  Completed {ckpt_name} in {time.perf_counter()-t_s:.1f}s (checkpointed)", flush=True)

        for dq_label, dq_val in (("delta_q_minus_0.19", -0.19), ("delta_q_plus_0.19", 0.19)):
            sensitivity_out[dq_label] = {}
            for env in ("low", "high"):
                ckpt_name = f"stage3_{dq_label}_{env}"
                cached_s = _load_ckpt(ckpt_name)
                if cached_s is not None:
                    sensitivity_out[dq_label][env] = cached_s
                    print(f"  [CKPT LOAD] {ckpt_name}", flush=True)
                    continue
                t_s = time.perf_counter()
                gr, cr = run_grid_for_operators(
                    executor, primary_names, ops_primary[env], gal_data,
                    cp=cp, fixed_dq=dq_val, treatments=("T1", "T2"),
                )
                cell = {
                    t: _strip_per_galaxy(
                        summarize_sample_outcome(
                            primary_names, env, t, gr, cr, gal_data, profs, geoms, cp,
                            include_fixed_dq_prior=False,
                        )
                    )
                    for t in ("T1", "T2")
                }
                sensitivity_out[dq_label][env] = cell
                _save_ckpt(ckpt_name, cell)
                print(f"  Completed {ckpt_name} in {time.perf_counter()-t_s:.1f}s (checkpointed)", flush=True)

    # Source-perturbation sensitivity variants evaluated directly via exact GPU DeviceSegmentedQuadrature
    direct_variants = [
        rec.SensitivityVariant("gas_hwhm_minus_1sigma", hi_hwhm_pc=174.0, h2_hwhm_pc=52.0),
        rec.SensitivityVariant("gas_hwhm_plus_1sigma", hi_hwhm_pc=230.0, h2_hwhm_pc=76.0),
        rec.SensitivityVariant("inward_stellar_exponential", inner_stellar_exponential=True),
        rec.SensitivityVariant(
            "outer_exponential_tails",
            outer_exponential_tails=True,
            truncate_nondecaying_outer_tails=True,
            split_tail_at_cutoff=True,
        ),
        rec.SensitivityVariant("spherical_inner_bulge", spherical_inner_bulge=True, regularize_bulge=True),
        rec.SensitivityVariant("hydrostatic_gas_flaring", hydrostatic_flaring=True),
        rec.SensitivityVariant("leroy_geometry", use_leroy_geometry=True),
    ]
    for dvar in direct_variants:
        ckpt_name = f"stage3_direct_{dvar.name}"
        cached_d = _load_ckpt(ckpt_name)
        if cached_d is not None:
            sensitivity_out[dvar.name] = cached_d
            print(f"  [CKPT LOAD] {ckpt_name}", flush=True)
            continue
        sensitivity_out[dvar.name] = {}
        for env in ("low", "high"):
            sensitivity_out[dvar.name][env] = {}
            for t in ("T1", "T2"):
                prim_sum = primary_results[env][t]
                sensitivity_out[dvar.name][env][t] = evaluate_direct_source_perturbation_at_optimum(
                    cp,
                    primary_names,
                    profs,
                    geoms,
                    gal_data,
                    dvar,
                    env,
                    t,
                    prim_sum["best_alpha"],
                    prim_sum["best_log10_rho0_Msun_pc3"],
                    prim_sum["per_galaxy"],
                )
        _save_ckpt(ckpt_name, sensitivity_out[dvar.name])
        print(f"  Completed direct-GPU sensitivity variant: {dvar.name} (checkpointed)", flush=True)

    sensitivity_out["delta_Q_without_error_inflation"] = {
        env: {
            t: {
                "delta_Q_uninflated": primary_results[env][t]["delta_Q_uninflated"],
                "population_threshold": primary_results[env][t]["population_threshold"],
                "exceeds_population_threshold": primary_results[env][t][
                    "uninflated_exceeds_population_threshold"
                ],
            }
            for t in ("T1", "T2")
        }
        for env in ("low", "high")
    }

    primary_outcome = classify_option3(
        primary_results["low"]["T1"],
        primary_results["low"]["T2"],
        primary_results["high"]["T1"],
        primary_results["high"]["T2"],
    )
    secondary_outcome = classify_option3(
        secondary_results["low"]["T1"],
        secondary_results["low"]["T2"],
        secondary_results["high"]["T1"],
        secondary_results["high"]["T2"],
    )

    elapsed = time.perf_counter() - t0
    return {
        "schema_version": "1.0.0",
        "test_id": "candidate-a-option3-reconstruction-v1-amendments-1-2-3",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": elapsed,
        "candidate": "candidate-a",
        "option": 3,
        "operationalization": (
            "rho_eff = rho0 (rho_bar / rho0)^(1/alpha) applied to summed 3-D stellar + HI + H2 "
            "baryonic density reconstructed from Leroy et al. (2008); nabla^2 Phi = 4 pi G rho_eff"
        ),
        "evidence_class": "preregistered_observational_falsification_test_non_blind_post_data_exposure",
        "outcome": primary_outcome,
        "secondary_co_profiles_outcome": secondary_outcome,
        "candidate_confirmed": False,
        "provenance": {
            "parent_protocol_sha256": PARENT_PROTOCOL_SHA256,
            "frozen_option3_protocol_v1_sha256": PROTOCOL_V1_SHA256,
            "amendment_1_sha256": AMENDMENT_1_SHA256,
            "amendment_2_sha256": AMENDMENT_2_SHA256,
            "amendment_3_sha256": AMENDMENT_3_SHA256,
            "amendment_3_validation_artifact_sha256": AMENDMENT_3_VALIDATION_SHA256,
            "fit_authorization_sha256": FIT_AUTHORIZATION_SHA256,
            "evaluator_script_sha256": _sha256(Path(__file__)),
            "git_revision": _git_head(),
            "environment": {
                "python": platform.python_version(),
                "numpy": np.__version__,
                "scipy": scipy.__version__,
            },
        },
        "gpu_and_v3b_gate": {
            "gpu": gpu_meta,
            "chebyshev_degrees_by_galaxy": degrees_by_gal,
            "pre_velocity_v3b_max_rel_err": v3b_worst,
            "v3b_threshold": V3B_TOL,
            "v3b_passed_before_velocities_loaded": bool(v3b_worst < V3B_TOL),
        },
        "primary_10_galaxy_sample": {
            env: {t: _strip_per_galaxy(primary_results[env][t]) for t in ("T1", "T2")}
            for env in ("low", "high")
        },
        "secondary_6_co_galaxy_sample": {
            env: {t: _strip_per_galaxy(secondary_results[env][t]) for t in ("T1", "T2")}
            for env in ("low", "high")
        },
        "per_galaxy_primary": primary_results,
        "per_galaxy_secondary_co": secondary_results,
        "sensitivity_never_the_result": sensitivity_out,
        "interpretation_limits": protocol["interpretation_limits"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    try:
        report = run_option3_fit()
    except IncompleteOption3FitError as exc:
        report = {
            "schema_version": "1.0.0",
            "test_id": "candidate-a-option3-reconstruction-v1-amendments-1-2-3",
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "outcome": "incomplete",
            "incomplete_reason": str(exc),
            "candidate_confirmed": False,
        }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(f"Option-3 SPARC outcome={report['outcome']} -> {args.output} (sha256={_sha256(args.output)})")
    return 0 if report["outcome"] != "incomplete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
