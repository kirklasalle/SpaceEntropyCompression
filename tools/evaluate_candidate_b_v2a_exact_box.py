"""Candidate B Action 3A (v2-A-box): preregistered 2D comparison with exact LO 6-flavor quark-box interference.

Verifies the SHA-256 freeze of
`knowledgebase/candidate_b_v2a_exact_box_preregistration.json` BEFORE reading any
dependent_variables from `Limits_2D_ggH.yaml` or `Limits_2D_VBFH.yaml`, and keeps
`knowledgebase/library/new_findings/SEALED_candidate_b_outcome_values_2026-12-25.md`
strictly unopened.

Bounds only — mu4 = 0 is the exact Standard Model limit, so this test can NEVER confirm Candidate B.
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import importlib.util
import json
import math
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from types import ModuleType
from typing import Any

import numpy as np
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import tools.evaluate_candidate_b_v2a_interference_oneloop as v2a_mod  # noqa: E402
from tools.candidate_b_interference_and_loops import (  # noqa: E402
    gg_zz_interference_profile,
    sm_like_one_loop_widths,
)
from tools.candidate_b_quark_box_amplitudes import (  # noqa: E402
    interp_swave_quark_box,
    scalar_triangle_sum_6flavor,
)
from tools.evaluate_candidate_b_v2a_interference_oneloop import (  # noqa: E402
    BISECTION_STEPS,
    CMS_ZIP,
    CMS_ZIP_SHA256,
    MASS_MAX_GEV,
    MASS_MIN_GEV,
    SCAN_KAPPA,
    SCAN_STEPS,
    THEORY_INPUTS,
    THEORY_INPUTS_SHA256,
    V1_CMS_RESULT,
    _interp_log_xsec,
    _parse_2d_table,
    lookup_2d_limit,
)

V2A_PREREG_PATH = v2a_mod.PREREG_PATH
V2A_PREREG_SHA256 = v2a_mod.FROZEN_PREREG_SHA256


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, module)
    spec.loader.exec_module(module)
    return module


prep = _load("prepare_candidate_b_test")

PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2a_exact_box_preregistration.json"
FROZEN_PREREG_SHA256 = "792f812e89663cb3eaccf63baf99e38d5b151c0c5d3a295a665616b9fd5b2807"
AMENDMENT_1_PATH = (
    ROOT
    / "knowledgebase"
    / "candidate_b_v2a_exact_box_preregistration_amendment_1_bw_quadrature.json"
)
AMENDMENT_1_SHA256 = "b29aceb8ffc8106564f56f6518af0c64c3593294a4d7c61c53ef7d72cc2b7d21"
BENCHMARK_PATH = ROOT / "results" / "candidate_b_exact_quark_box_theory_benchmark_2026-12-25.json"
BENCHMARK_SHA256 = "e203e2d9baca846110803a825d5b165d1d04f7c4ce7c4f4a846cc7bf655e8e15"
SEALED_PATH = (
    ROOT / "knowledgebase" / "library" / "new_findings" / "SEALED_candidate_b_outcome_values_2026-12-25.md"
)
SEALED_SHA256 = "e8939fcd50607849374e46fa6793551edc298ba1fe65a323d22bb6979651dff3"
DEFAULT_OUTPUT = ROOT / "results" / "candidate_b_v2a_exact_box_test_2026-12-25.json"

_GL24_T, _GL24_W = leggauss(24)
_U24 = 0.5 * (_GL24_T + 1.0)
_W24 = 0.5 * _GL24_W


def sha256_file_stream(path: Path) -> str:
    """Compute binary SHA-256 digest without decoding text contents."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


@functools.lru_cache(maxsize=4)
def _dense_box_and_triangle_tables(
    top_mass: float,
    z_mass: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Precompute dense 600-knot interpolation tables for 6-flavor triangle and s-wave quark box."""
    consts = prep.Constants(
        g_fermi=1.1663788e-5,
        higgs_mass=125.09,
        w_mass=80.3692,
        z_mass=z_mass,
        top_mass=top_mass,
    )
    m_min = 2.0 * z_mass + 0.5
    knots = np.unique(
        np.r_[
            np.linspace(m_min, 2.0 * top_mass - 5.0, 140),
            np.linspace(2.0 * top_mass - 5.0, 2.0 * top_mass + 15.0, 120),
            np.geomspace(2.0 * top_mass + 15.0, 3650.0, 340),
        ]
    )
    f_tri = scalar_triangle_sum_6flavor(knots * knots, consts)
    ap_box, a0_box = interp_swave_quark_box(knots, consts)
    return knots, f_tri, ap_box, a0_box


def _interp_complex(x: np.ndarray, xp: np.ndarray, fp: np.ndarray) -> np.ndarray:
    flat = x.ravel()
    re = np.interp(flat, xp, fp.real).reshape(x.shape)
    im = np.interp(flat, xp, fp.imag).reshape(x.shape)
    return re + 1j * im


def _compute_per_state_box_multipliers(
    m_h0: float,
    u0_sq: float,
    g_h0: float,
    heavy_states: list[dict[str, Any]],
    constants: Any,
    min_half_width_gev: float,
) -> tuple[list[float], list[float], list[bool]]:
    """Compute (S_eff_a, delta_a, destructive_flag_a) for each heavy state in heavy_states."""
    n_h = len(heavy_states)
    if n_h == 0:
        return [], [], []

    mz = float(constants.z_mass)
    mz2 = mz * mz
    m_thresh = 2.0 * mz + 0.5
    knots, f_tri_k, ap_box_k, a0_box_k = _dense_box_and_triangle_tables(
        float(constants.top_mass), mz
    )

    mj_all = np.array([float(st["mass_GeV"]) for st in heavy_states], dtype=np.float64)
    gj_all = np.array([float(st["gamma_total_1loop_GeV"]) for st in heavy_states], dtype=np.float64)
    uj_sq_all = np.array([float(st["u_a_sq"]) for st in heavy_states], dtype=np.float64)

    s_eff_out = [1.0] * n_h
    delta_out = [0.0] * n_h
    destr_out = [False] * n_h

    active_idx = [
        i for i, st in enumerate(heavy_states) if float(st["mass_GeV"]) > m_thresh and float(st["u_a_sq"]) > 0.0
    ]
    if not active_idx:
        return s_eff_out, delta_out, destr_out

    for start in range(0, len(active_idx), 32):
        blk = active_idx[start : start + 32]
        b_len = len(blk)
        ma = mj_all[blk][:, None]
        ga = gj_all[blk][:, None]
        ua_sq = uj_sq_all[blk][:, None]
        maga = np.maximum(ma * ga, 1e-30)

        hw = np.maximum(4.0 * ga, min_half_width_gev)
        m_lo = np.maximum(m_thresh, ma - hw)
        m_hi = ma + hw
        s_lo = m_lo * m_lo
        s_hi = m_hi * m_hi

        # Split-arctangent Breit-Wigner Gauss-Legendre quadrature (Amendment 1)
        th_lo = np.arctan((s_lo - ma * ma) / maga)
        th_hi = np.arctan((s_hi - ma * ma) / maga)
        th_mid = np.clip(0.0, th_lo, th_hi)
        th_left = th_lo + (th_mid - th_lo) * _U24[None, :]
        dth_left = (th_mid - th_lo) * _W24[None, :]
        th_right = th_mid + (th_hi - th_mid) * _U24[None, :]
        dth_right = (th_hi - th_mid) * _W24[None, :]
        theta = np.concatenate([th_left, th_right], axis=1)  # (B, 48)
        dtheta = np.concatenate([dth_left, dth_right], axis=1)  # (B, 48)

        tan_th = np.tan(theta)
        s_grid = np.clip(ma * ma + maga * tan_th, s_lo, s_hi)
        m_grid = np.sqrt(s_grid)
        beta_z = np.sqrt(np.maximum(1.0 - 4.0 * mz2 / s_grid, 0.0))
        ps_w = beta_z / m_grid

        f_tri = _interp_complex(m_grid, knots, f_tri_k)
        ap_box = _interp_complex(m_grid, knots, ap_box_k)
        a0_box = _interp_complex(m_grid, knots, a0_box_k)

        prop_h0 = s_grid / (s_grid - m_h0 * m_h0 + 1j * m_h0 * g_h0)
        ap_h0 = (-2.0 * mz2) * u0_sq * f_tri * prop_h0
        a0_h0 = (s_grid - 2.0 * mz2) * u0_sq * f_tri * prop_h0

        # Exact sibling KK amplitude sum_{b != a} A^(H_b) without self-pole subtraction
        prop_sib = s_grid[:, :, None] / (
            s_grid[:, :, None]
            - (mj_all * mj_all)[None, None, :]
            + 1j * np.maximum(mj_all * gj_all, 1e-30)[None, None, :]
        )
        prop_sib[np.arange(b_len), :, blk] = 0.0j
        u_prop_sib = np.sum(uj_sq_all[None, None, :] * prop_sib, axis=2)
        ap_sib = (-2.0 * mz2) * f_tri * u_prop_sib
        a0_sib = (s_grid - 2.0 * mz2) * f_tri * u_prop_sib

        ap_ref = ap_box + ap_h0 + 0.5 * ap_sib
        a0_ref = a0_box + a0_h0 + 0.5 * a0_sib

        # Exact analytical Jacobian transformation:
        # |Pi_a(s)|^2 dm = [s^2 / (2 m M_a Gamma_a)] dtheta
        # Pi_a(s) dm = [s (tan(theta) - i) / (2 m)] dtheta
        bw_jac = (s_grid * s_grid) / (2.0 * m_grid * maga)
        hel_sq_factor = 2.0 * (4.0 * mz2 * mz2) + ((s_grid - 2.0 * mz2) ** 2)
        bw_dtheta = ps_w * (ua_sq * ua_sq) * (np.abs(f_tri) ** 2) * hel_sq_factor * bw_jac

        pi_a_dm_dtheta = s_grid * (tan_th - 1j) / (2.0 * m_grid)
        ap_a_dtheta = (-2.0 * mz2) * ua_sq * f_tri * pi_a_dm_dtheta
        a0_a_dtheta = (s_grid - 2.0 * mz2) * ua_sq * f_tri * pi_a_dm_dtheta
        int_dtheta = ps_w * (
            4.0 * np.real(ap_a_dtheta * np.conj(ap_ref))
            + 2.0 * np.real(a0_a_dtheta * np.conj(a0_ref))
        )

        i_bw = np.sum(bw_dtheta * dtheta, axis=1)
        i_int = np.sum(int_dtheta * dtheta, axis=1)

        for k_local, idx_global in enumerate(blk):
            bw_val = float(i_bw[k_local])
            delta_val = float(i_int[k_local] / bw_val) if bw_val > 0.0 else 0.0
            raw_mult = 1.0 + delta_val
            delta_out[idx_global] = delta_val
            s_eff_out[idx_global] = max(0.0, raw_mult)
            destr_out[idx_global] = bool(raw_mult <= 0.0)

    return s_eff_out, delta_out, destr_out


_BOX_KIN_CACHE: dict[tuple[float, float, float, float], dict[str, Any]] = {}


def _compute_box_kinematics(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Any,
) -> dict[str, Any]:
    key = (round(mu4, 13), radius, m5, cutoff)
    cached = _BOX_KIN_CACHE.get(key)
    if cached is not None:
        return cached

    spec = prep.diagonalize(mu4, radius, m5, cutoff, constants)
    masses, vectors = spec["masses"], spec["vectors"]
    m_h0 = float(masses[0])
    u0_sq = float(vectors[0, 0] ** 2)
    g_h0 = u0_sq * sm_like_one_loop_widths(m_h0, constants)["total"]

    states_info: list[dict[str, Any]] = []
    heavy_in_box: list[dict[str, Any]] = []
    in_box_indices: list[int] = []

    for a in range(1, len(masses)):
        ma = float(masses[a])
        ua = float(vectors[0, a])
        ua_sq = ua * ua
        if ma < MASS_MIN_GEV or ma > MASS_MAX_GEV:
            states_info.append({"state_index": a, "mass_GeV": ma, "in_mass_box": False})
            continue
        sm_w = sm_like_one_loop_widths(ma, constants)
        coup = prep.cubic_tensor_slice(a, vectors, spec["mu"], spec["mh0_sq"], constants.vev)
        g_sc = prep.two_scalar_width(a, masses, coup)
        g_tot = ua_sq * sm_w["total"] + g_sc
        br_zz = (ua_sq * sm_w["ZZ"] / g_tot) if g_tot > 0.0 else 0.0
        entry = {
            "state_index": a,
            "mass_GeV": ma,
            "u_a_sq": ua_sq,
            "in_mass_box": True,
            "subthreshold_offshell_zz_star": bool(ma <= 2.0 * float(constants.z_mass) + 0.5),
            "gamma_total_1loop_GeV": g_tot,
            "br_ZZ": br_zz,
        }
        in_box_indices.append(len(states_info))
        states_info.append(entry)
        heavy_in_box.append(entry)

    s_core, d_core, destr_core = _compute_per_state_box_multipliers(
        m_h0, u0_sq, g_h0, heavy_in_box, constants, min_half_width_gev=4.0
    )
    s_wide, d_wide, destr_wide = _compute_per_state_box_multipliers(
        m_h0, u0_sq, g_h0, heavy_in_box, constants, min_half_width_gev=60.0
    )
    for k, s_idx in enumerate(in_box_indices):
        states_info[s_idx]["s_eff_core"] = s_core[k]
        states_info[s_idx]["delta_box_core"] = d_core[k]
        states_info[s_idx]["destructive_core"] = destr_core[k]
        states_info[s_idx]["s_eff_wide"] = s_wide[k]
        states_info[s_idx]["delta_box_wide"] = d_wide[k]
        states_info[s_idx]["destructive_wide"] = destr_wide[k]

    proxy_spec = {"h0_mass_GeV": m_h0, "h0_u0_sq": u0_sq, "states": heavy_in_box}
    prof_proxy = (
        gg_zz_interference_profile(proxy_spec, constants)
        if heavy_in_box
        else {"has_heavy_states": False}
    )
    proxy_scale = (
        max(0.0, 1.0 + float(prof_proxy["delta_total_interference_fraction"]))
        if prof_proxy.get("has_heavy_states")
        else 1.0
    )

    out = {"states": states_info, "proxy_scale": proxy_scale}
    _BOX_KIN_CACHE[key] = out
    return out


def evaluate_point_ratio_box(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Any,
    xsec_table: dict[str, Any],
    ggh_table: dict[str, Any],
    vbf_table: dict[str, Any],
    *,
    interf_mode: str = "none",
) -> tuple[float, int, int, bool, dict[str, Any] | None]:
    """Return (max_ratio, n_covered, n_uncovered, any_destructive_dip, dominant_state_info)."""
    if mu4 == 0.0:
        return 0.0, 0, 0, False, None

    kin = _compute_box_kinematics(mu4, radius, m5, cutoff, constants)
    gg_masses = np.asarray(xsec_table["ggF"]["mass_GeV"], dtype=np.float64)
    vbf_masses = np.asarray(xsec_table["VBF"]["mass_GeV"], dtype=np.float64)
    gg_vals = np.asarray(xsec_table["ggF"]["sigma_pb"], dtype=np.float64)
    vbf_vals = np.asarray(xsec_table["VBF"]["sigma_pb"], dtype=np.float64)

    max_r = 0.0
    n_cov = 0
    n_uncov = 0
    any_destr = False
    dom: dict[str, Any] | None = None

    for st in kin["states"]:
        if not st["in_mass_box"]:
            n_uncov += 1
            continue
        ma = st["mass_GeV"]
        ua_sq = st["u_a_sq"]
        g_tot = st["gamma_total_1loop_GeV"]
        br_zz = st["br_ZZ"]

        lim_gg = lookup_2d_limit(ggh_table, ma, g_tot, column="Observed", rule="envelope")
        lim_vbf = lookup_2d_limit(vbf_table, ma, g_tot, column="Observed", rule="envelope")
        if lim_gg is None or lim_vbf is None:
            n_uncov += 1
            continue
        n_cov += 1

        if interf_mode == "none":
            gg_mult = 1.0
            delta_rep = 0.0
        elif interf_mode == "exact_core":
            gg_mult = float(st["s_eff_core"])
            delta_rep = float(st["delta_box_core"])
            if st["destructive_core"]:
                any_destr = True
        elif interf_mode == "exact_wide":
            gg_mult = float(st["s_eff_wide"])
            delta_rep = float(st["delta_box_wide"])
            if st["destructive_wide"]:
                any_destr = True
        elif interf_mode == "proxy":
            gg_mult = float(kin["proxy_scale"])
            delta_rep = gg_mult - 1.0
        else:
            raise ValueError(f"Unknown interf_mode: {interf_mode}")

        sig_gg = ua_sq * _interp_log_xsec(gg_masses, gg_vals, ma) * br_zz * gg_mult
        sig_vbf = ua_sq * _interp_log_xsec(vbf_masses, vbf_vals, ma) * br_zz
        r_gg = sig_gg / lim_gg
        r_vbf = sig_vbf / lim_vbf
        r_a = max(r_gg, r_vbf)
        if r_a >= max_r and dom is None or r_a > max_r:
            max_r = r_a
            dom = {
                "state_index": st["state_index"],
                "mass_GeV": ma,
                "gamma_1loop_GeV": g_tot,
                "br_ZZ": br_zz,
                "ggF_interference_multiplier": gg_mult,
                "delta_interference_over_bw": delta_rep,
                "subthreshold_offshell_zz_star": st["subthreshold_offshell_zz_star"],
                "mode": "ggF" if r_gg >= r_vbf else "VBF",
                "ratio": r_a,
                "limit_pb": lim_gg if r_gg >= r_vbf else lim_vbf,
            }
    return max_r, n_cov, n_uncov, any_destr, dom


def _scan_mu4_box(
    mu4_top: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Any,
    xsec_table: dict[str, Any],
    ggh_table: dict[str, Any],
    vbf_table: dict[str, Any],
    *,
    interf_mode: str,
) -> dict[str, Any]:
    last_ok = 0.0
    first_excl: float | None = None
    cov_any = False
    any_destr_in_scan = False
    dom_at_excl: dict[str, Any] | None = None
    max_r_seen = 0.0
    dom_at_top: dict[str, Any] | None = None

    for k in range(1, SCAN_STEPS + 1):
        mu4 = mu4_top * (k / SCAN_STEPS)
        r_val, n_cov, _, any_destr, dom = evaluate_point_ratio_box(
            mu4,
            radius,
            m5,
            cutoff,
            constants,
            xsec_table,
            ggh_table,
            vbf_table,
            interf_mode=interf_mode,
        )
        if n_cov > 0:
            cov_any = True
        if any_destr:
            any_destr_in_scan = True
        if r_val > max_r_seen:
            max_r_seen = r_val
        if k == SCAN_STEPS:
            dom_at_top = dom
        if r_val > 1.0 and first_excl is None:
            first_excl = mu4
            dom_at_excl = dom
            break
        last_ok = mu4

    if not cov_any:
        return {
            "status": "not_covered",
            "mu4_excl_min_GeV": None,
            "destructive_dip_requires_signed_likelihood": False,
            "max_ratio_in_scan": 0.0,
        }
    if first_excl is None:
        return {
            "status": "no_exclusion_in_scan",
            "mu4_excl_min_GeV": None,
            "destructive_dip_requires_signed_likelihood": any_destr_in_scan,
            "max_ratio_in_scan": float(max_r_seen),
            "dominant_state_at_scan_top": dom_at_top,
        }

    lo, hi = last_ok, first_excl
    for _ in range(BISECTION_STEPS):
        mid = 0.5 * (lo + hi)
        r_mid, _, _, any_d_mid, dom_mid = evaluate_point_ratio_box(
            mid,
            radius,
            m5,
            cutoff,
            constants,
            xsec_table,
            ggh_table,
            vbf_table,
            interf_mode=interf_mode,
        )
        if any_d_mid:
            any_destr_in_scan = True
        if r_mid > 1.0:
            hi = mid
            dom_at_excl = dom_mid
        else:
            lo = mid

    return {
        "status": "excluded_in_scan",
        "mu4_excl_min_GeV": float(hi),
        "destructive_dip_requires_signed_likelihood": any_destr_in_scan,
        "dominant_state": dom_at_excl,
    }


def run_v2a_exact_box_evaluation(output_path: Path = DEFAULT_OUTPUT) -> dict[str, Any]:
    if sha256_file_stream(PREREG_PATH) != FROZEN_PREREG_SHA256:
        raise ValueError("Candidate B v2-A-box preregistration SHA-256 mismatch!")
    if sha256_file_stream(AMENDMENT_1_PATH) != AMENDMENT_1_SHA256:
        raise ValueError("Candidate B v2-A-box Amendment 1 SHA-256 mismatch!")
    if sha256_file_stream(V2A_PREREG_PATH) != V2A_PREREG_SHA256:
        raise ValueError("Parent Candidate B v2-A preregistration SHA-256 mismatch!")
    if sha256_file_stream(CMS_ZIP) != CMS_ZIP_SHA256:
        raise ValueError("CMS-HIG-24-002 zip SHA-256 mismatch!")
    if sha256_file_stream(THEORY_INPUTS) != THEORY_INPUTS_SHA256:
        raise ValueError("HXSWG theory inputs SHA-256 mismatch!")
    if sha256_file_stream(BENCHMARK_PATH) != BENCHMARK_SHA256:
        raise ValueError("Exact quark-box theory benchmark SHA-256 mismatch!")
    if sha256_file_stream(SEALED_PATH) != SEALED_SHA256:
        raise ValueError("Sealed outcomes file SHA-256 mismatch!")

    prereg = json.loads(PREREG_PATH.read_text(encoding="utf-8"))
    parent_prereg = json.loads(
        (ROOT / "knowledgebase" / "candidate_b_restricted_test_preregistration.json").read_text(
            encoding="utf-8"
        )
    )
    constants = prep.constants_from_preregistration(parent_prereg)
    theory_raw = json.loads(THEORY_INPUTS.read_text(encoding="utf-8"))

    xsec_table: dict[str, dict[str, list[float]]] = {}
    for prod_key in ("ggF", "VBF"):
        rows = theory_raw[prod_key]
        masses = [float(r[0]) for r in rows]
        sigmas = [float(r[1]) for r in rows]
        lows = []
        for r in rows:
            sig = float(r[1])
            scale_dn = float(r[3]) / 100.0
            pdf_as = float(r[4]) / 100.0
            ew = min(1.0, float(r[5])) if (prod_key == "ggF" and r[5] is not None) else 1.0
            lows.append(max(sig * (1.0 - math.hypot(scale_dn, pdf_as)) * ew, 1e-30))
        xsec_table[prod_key] = {"mass_GeV": masses, "sigma_pb": sigmas, "sigma_low_pb": lows}

    with zipfile.ZipFile(CMS_ZIP) as zf:
        ggh_table = _parse_2d_table(zf, "Limits_2D_ggH.yaml", "ggF")
        vbf_table = _parse_2d_table(zf, "Limits_2D_VBFH.yaml", "VBF")

    v1_cms = json.loads(V1_CMS_RESULT.read_text(encoding="utf-8"))
    v1_by_key = {
        (float(r["inverse_radius_GeV"]), float(r["m5_GeV"])): r for r in v1_cms.get("grid", [])
    }

    # Warm up dense 6-flavor quark-box & triangle table once before scanning grid
    _dense_box_and_triangle_tables(float(constants.top_mass), float(constants.z_mass))

    grid = prereg["model"]["parameter_grid"]
    cutoff = float(grid["cutoff_GeV"])
    variants = (
        ("primary_bw_oneloop", "none"),
        ("exact_lo_box_core_window", "exact_core"),
        ("exact_lo_box_wide_window", "exact_wide"),
        ("v2a_constant_phase_proxy", "proxy"),
    )

    grid_results = []
    stronger_primary = 0
    stronger_core = 0
    stronger_wide = 0
    destructive_core_pts = 0
    destructive_wide_pts = 0

    for inv_r in grid["inverse_radius_GeV"]:
        radius = 1.0 / float(inv_r)
        for m5_val in grid["m5_GeV"]:
            m5 = float(m5_val)
            levels, _, _ = prep.tower(radius, m5, cutoff)
            if levels < 1:
                continue
            mu4_top = prep.mu4_for_kappa(SCAN_KAPPA, radius, m5, cutoff, constants)
            v1_row = v1_by_key.get((float(inv_r), m5), {})
            rate_max = v1_row.get("rate_mu4_max_smaller_GeV")

            var_out: dict[str, Any] = {}
            for vname, imode in variants:
                var_out[vname] = _scan_mu4_box(
                    mu4_top,
                    radius,
                    m5,
                    cutoff,
                    constants,
                    xsec_table,
                    ggh_table,
                    vbf_table,
                    interf_mode=imode,
                )

            p_excl = var_out["primary_bw_oneloop"]["mu4_excl_min_GeV"]
            c_excl = var_out["exact_lo_box_core_window"]["mu4_excl_min_GeV"]
            w_excl = var_out["exact_lo_box_wide_window"]["mu4_excl_min_GeV"]
            if p_excl is not None and rate_max is not None and p_excl < rate_max:
                stronger_primary += 1
            if c_excl is not None and rate_max is not None and c_excl < rate_max:
                stronger_core += 1
            if w_excl is not None and rate_max is not None and w_excl < rate_max:
                stronger_wide += 1
            if var_out["exact_lo_box_core_window"]["destructive_dip_requires_signed_likelihood"]:
                destructive_core_pts += 1
            if var_out["exact_lo_box_wide_window"]["destructive_dip_requires_signed_likelihood"]:
                destructive_wide_pts += 1

            print(
                f"R^-1={float(inv_r):5.0f} m5={m5:5.0f} (N={levels:3d}) | "
                f"rate={rate_max} | bw={p_excl} | core={c_excl} | wide={w_excl} "
                f"(destr_wide={var_out['exact_lo_box_wide_window']['destructive_dip_requires_signed_likelihood']})",
                flush=True,
            )
            grid_results.append(
                {
                    "inverse_radius_GeV": float(inv_r),
                    "m5_GeV": m5,
                    "tower_levels": int(levels),
                    "mu4_scan_top_GeV": float(mu4_top),
                    "v1_rate_mu4_max_GeV": rate_max,
                    "variants": var_out,
                }
            )

    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "preregistered_2d_exact_lo_quark_box_interference_comparison_bound_not_confirmation",
        "preregistration_id": prereg["preregistration_id"],
        "preregistration_sha256": FROZEN_PREREG_SHA256,
        "amendment_1_bw_quadrature_sha256": AMENDMENT_1_SHA256,
        "parent_v2a_preregistration_sha256": V2A_PREREG_SHA256,
        "cms_zip_sha256": CMS_ZIP_SHA256,
        "theory_inputs_sha256": THEORY_INPUTS_SHA256,
        "exact_box_benchmark_sha256": BENCHMARK_SHA256,
        "sealed_outcomes_sha256": SEALED_SHA256,
        "sealed_file_opened": False,
        "candidate_confirmed": False,
        "sm_limit_note": "mu4 = 0 is the exact SM limit with zero heavy-scalar signal; bounds only, never confirmation.",
        "summary": {
            "total_grid_points": len(grid_results),
            "primary_bw_stronger_than_rate_bounds": stronger_primary,
            "exact_box_core_stronger_than_rate_bounds": stronger_core,
            "exact_box_wide_stronger_than_rate_bounds": stronger_wide,
            "points_with_destructive_core_net_yield": destructive_core_pts,
            "points_with_destructive_wide_net_yield": destructive_wide_pts,
        },
        "grid_points": grid_results,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output_path} (sha256={sha256_file_stream(output_path)})")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    run_v2a_exact_box_evaluation(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
