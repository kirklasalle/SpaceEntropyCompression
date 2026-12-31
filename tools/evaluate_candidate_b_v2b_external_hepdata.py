"""Candidate B Action 3B (v2-B): blinded external HEPData profile-likelihood evaluator.

Enforces the frozen blinded preregistration
`knowledgebase/candidate_b_v2b_external_hepdata_preregistration.json`:
- Never accesses or bypasses Cloudflare-gated `hepdata.net` over the network.
- Never decodes or opens `SEALED_candidate_b_outcome_values_2026-12-25.md` (verifies binary SHA-256 only).
- Implements a self-contained HistFactory / pyhf-compatible binned Poisson x auxiliary-constraint
  profile-likelihood evaluator q(mu4) = -2 [ln L(mu4, theta_hat_hat) - ln L(mu4_hat, theta_hat)]
  supporting signed constructive/destructive signal-background interference, plus Tier-2 tabulated
  -2 Delta ln L interpolation and Tier-3 conservative 2D local-box envelope fallback.
- Executes the mandatory synthetic HistFactory verification gate (`--synthetic-self-test`, enabled by
  default), classifies all 5 manually downloaded external HEPData archives in
  `data/external/candidate_b/raw/`, and evaluates each record individually across the frozen
  12-point `(R^-1, m5)` Candidate B grid without combining separate experiment likelihoods.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import zipfile
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import yaml  # type: ignore[import-untyped]
from scipy.optimize import brentq, minimize
from scipy.special import gammaln

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.candidate_b_interference_and_loops import (
    DEFAULT_CONSTANTS,
    candidate_b_one_loop_spectrum,
    sm_like_one_loop_widths,
)
from tools.candidate_b_quark_box_amplitudes import (
    gg_zz_exact_box_interference_profile,
)
from tools.evaluate_candidate_b_v2a_interference_oneloop import (
    THEORY_INPUTS,
    THEORY_INPUTS_SHA256,
    _interp_log_xsec,
)
from tools.prepare_candidate_b_test import (
    PREREGISTRATION as V1_PREREG_PATH,
)
from tools.prepare_candidate_b_test import (
    Constants,
    constants_from_preregistration,
    cubic_tensor_slice,
    diagonalize,
    matched_kappa,
    mu4_for_kappa,
    tower,
    two_scalar_width,
)

YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2b_external_hepdata_preregistration.json"
FROZEN_PREREG_SHA256 = "9082c073d3ef6a546fd44ad930c98af85f4f913e010ef2d6e862c1fe90698402"
V1_PREREG_SHA256 = "69458ad7edd1c1e7362e04b553f318d5942922a5cc109d4bc524253eb7167f6d"
V2A_PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2a_interference_oneloop_preregistration.json"
V2A_PREREG_SHA256 = "de76803f38d67374c22dac1b72b3983715995871a4179289826cb25d78315383"
CMS_V1_ORIGINAL_ZIP_SHA256 = "9a3f9a6d59dcb35ced2fcc29dd5b5f5dc76784ca5cc11776631de3a0fbd471c6"

SEALED_PATH = (
    ROOT / "knowledgebase" / "library" / "new_findings" / "SEALED_candidate_b_outcome_values_2026-12-25.md"
)
SEALED_SHA256 = "e8939fcd50607849374e46fa6793551edc298ba1fe65a323d22bb6979651dff3"
DEFAULT_RAW_DIR = ROOT / "data" / "external" / "candidate_b" / "raw"
DEFAULT_OUTPUT = ROOT / "results" / "candidate_b_v2b_external_hepdata_test_2026-12-31.json"
V1_CMS_RESULT_PATH = ROOT / "results" / "candidate_b_cms_resonance_test.json"
V2A_BOX_RESULT_PATH = ROOT / "results" / "candidate_b_v2a_exact_box_test_2026-12-25.json"

CHI2_95CL_1DOF = 3.841458820694124


def sha256_file_stream(path: Path) -> str:
    """Compute binary SHA-256 digest without decoding text contents."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _yaml_load_bytes(raw_bytes: bytes) -> Any:
    return yaml.load(raw_bytes.decode("utf-8"), Loader=YAML_LOADER)


class HistFactoryWorkspaceModel:
    """Self-contained HistFactory JSON workspace binned Poisson + Gaussian-constraint likelihood."""

    def __init__(self, spec: dict[str, Any]) -> None:
        self.spec = spec
        obs_by_chan = {
            str(o["name"]): np.asarray(o["data"], dtype=np.float64)
            for o in spec.get("observations", [])
        }
        self.channels: list[dict[str, Any]] = []
        nuis_names: list[str] = []

        for ch in spec.get("channels", []):
            cname = str(ch["name"])
            if cname not in obs_by_chan:
                raise ValueError(f"Workspace missing observation for channel {cname!r}")
            obs = obs_by_chan[cname]
            samples = []
            for smp in ch.get("samples", []):
                base = np.asarray(smp["data"], dtype=np.float64)
                if len(base) != len(obs):
                    raise ValueError(f"Channel {cname!r} sample {smp.get('name')!r} bin length mismatch")
                mods = smp.get("modifiers", [])
                for m in mods:
                    mtype = str(m["type"])
                    mname = str(m["name"])
                    if mtype in ("normsys", "histosys") and mname not in nuis_names:
                        nuis_names.append(mname)
                samples.append(
                    {
                        "name": str(smp["name"]),
                        "role": str(smp.get("candidate_b_role", smp["name"])),
                        "data": base,
                        "modifiers": mods,
                    }
                )
            self.channels.append({"name": cname, "obs": obs, "samples": samples})

        self.nuisance_names = nuis_names
        self.nuisance_index = {n: i for i, n in enumerate(nuis_names)}

    def expected_yields(
        self,
        signal_scale: float,
        interf_scale: float,
        alpha_vec: np.ndarray,
    ) -> list[np.ndarray]:
        """Compute expected bin counts per channel given (signal_scale, interf_scale, alpha_vec)."""
        out: list[np.ndarray] = []
        for ch in self.channels:
            nu = np.zeros_like(ch["obs"], dtype=np.float64)
            for smp in ch["samples"]:
                role = smp["role"]
                if role == "signal":
                    role_mult = signal_scale
                elif role == "interference":
                    role_mult = interf_scale
                else:
                    role_mult = 1.0

                sample_bins = smp["data"].copy()
                norm_mult = 1.0
                for mod in smp["modifiers"]:
                    mtype = str(mod["type"])
                    mname = str(mod["name"])
                    if mtype == "normsys":
                        a = float(alpha_vec[self.nuisance_index[mname]])
                        hi = float(mod["data"]["hi"])
                        lo = float(mod["data"]["lo"])
                        norm_mult *= (hi**a) if a >= 0.0 else (lo ** (-a))
                    elif mtype == "histosys":
                        a = float(alpha_vec[self.nuisance_index[mname]])
                        hi_arr = np.asarray(mod["data"]["hi_data"], dtype=np.float64)
                        lo_arr = np.asarray(mod["data"]["lo_data"], dtype=np.float64)
                        delta = (hi_arr - smp["data"]) if a >= 0.0 else (smp["data"] - lo_arr)
                        sample_bins = sample_bins + a * delta
                nu = nu + (role_mult * norm_mult) * sample_bins
            out.append(np.maximum(nu, 1e-12))
        return out

    def nll(
        self,
        signal_scale: float,
        interf_scale: float,
        alpha_vec: np.ndarray,
    ) -> float:
        """Exact negative log-likelihood -ln L(signal_scale, interf_scale, alpha_vec)."""
        exp_list = self.expected_yields(signal_scale, interf_scale, alpha_vec)
        total_nll = 0.5 * float(np.dot(alpha_vec, alpha_vec))
        for ch, nu in zip(self.channels, exp_list, strict=True):
            n = ch["obs"]
            total_nll += float(np.sum(nu - n * np.log(nu) + gammaln(n + 1.0)))
        return total_nll

    def profile_nll_for_scales(self, signal_scale: float, interf_scale: float) -> tuple[float, np.ndarray]:
        """Minimize NLL over constrained nuisance parameters alpha_vec at fixed physical scales."""
        n_nuis = len(self.nuisance_names)
        if n_nuis == 0:
            z = np.zeros(0, dtype=np.float64)
            return self.nll(signal_scale, interf_scale, z), z
        x0 = np.zeros(n_nuis, dtype=np.float64)
        bounds = [(-5.0, 5.0)] * n_nuis
        res = minimize(
            lambda a: self.nll(signal_scale, interf_scale, a),
            x0,
            method="L-BFGS-B",
            bounds=bounds,
            options={"ftol": 1e-13, "gtol": 1e-10, "maxiter": 300},
        )
        return float(res.fun), np.asarray(res.x, dtype=np.float64)


def _candidate_b_u1_sq(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
) -> float:
    """Map mu4 >= 0 to mixing weight u_1^2 of first heavy KK mode (exact 0 at mu4 = 0)."""
    if mu4 <= 0.0:
        return 0.0
    spec = diagonalize(mu4, radius, m5, cutoff, DEFAULT_CONSTANTS)
    vectors = spec["vectors"]
    if vectors.shape[1] < 2:
        return 0.0
    return float(vectors[0, 1] ** 2)


def build_synthetic_histfactory_workspace(
    *,
    destructive: bool = False,
) -> tuple[dict[str, Any], dict[str, float]]:
    """Build a realistic 6-bin gg -> ZZ -> 4l HistFactory JSON workspace grounded in Candidate B amplitudes."""
    inv_r, m5, cutoff = 100.0, 300.0, 3000.0
    ref_kap = 0.96
    spec_ref = candidate_b_one_loop_spectrum(ref_kap, 1.0 / inv_r, m5, cutoff, DEFAULT_CONSTANTS)
    box_prof = gg_zz_exact_box_interference_profile(spec_ref, DEFAULT_CONSTANTS)
    u1_sq_ref = float(spec_ref["states"][0]["u_a_sq"])
    d_frac = float(box_prof["delta_total_interference_fraction"])

    bkg_nominal = np.array([145.0, 96.0, 54.0, 28.0, 14.0, 7.0], dtype=np.float64)
    sig_ref_template = np.array([2.5, 19.0, 24.0, 6.0, 1.2, 0.3], dtype=np.float64)
    if not destructive:
        interf_ref_template = np.array([3.2, 7.5, -2.4, -1.8, -0.6, -0.2], dtype=np.float64)
    else:
        sign_scale = min(-1.35, 0.35 * d_frac)
        interf_ref_template = sign_scale * np.array([0.8, 5.2, 6.8, 2.2, 0.6, 0.15], dtype=np.float64)
        sig_ref_template = 0.22 * sig_ref_template

    workspace = {
        "channels": [
            {
                "name": "ggZZ_4l_offshell_and_resonance",
                "samples": [
                    {
                        "name": "sm_zz_continuum",
                        "candidate_b_role": "background",
                        "data": bkg_nominal.tolist(),
                        "modifiers": [
                            {"name": "lumi_run2_run3", "type": "normsys", "data": {"hi": 1.025, "lo": 0.975}},
                            {
                                "name": "qcd_scale_ggzz",
                                "type": "histosys",
                                "data": {
                                    "hi_data": (1.08 * bkg_nominal).tolist(),
                                    "lo_data": (0.92 * bkg_nominal).tolist(),
                                },
                            },
                        ],
                    },
                    {
                        "name": "candidate_b_bw_signal",
                        "candidate_b_role": "signal",
                        "data": sig_ref_template.tolist(),
                        "modifiers": [
                            {"name": "lumi_run2_run3", "type": "normsys", "data": {"hi": 1.025, "lo": 0.975}},
                        ],
                    },
                    {
                        "name": "candidate_b_signed_interference",
                        "candidate_b_role": "interference",
                        "data": interf_ref_template.tolist(),
                        "modifiers": [
                            {"name": "lumi_run2_run3", "type": "normsys", "data": {"hi": 1.025, "lo": 0.975}},
                        ],
                    },
                ],
            }
        ],
        "observations": [
            {
                "name": "ggZZ_4l_offshell_and_resonance",
                "data": bkg_nominal.tolist(),
            }
        ],
    }
    meta = {
        "inverse_radius_GeV": inv_r,
        "m5_GeV": m5,
        "cutoff_GeV": cutoff,
        "ref_kappa": ref_kap,
        "u1_sq_ref": u1_sq_ref,
        "exact_box_delta_fraction_at_ref": d_frac,
    }
    return workspace, meta


def evaluate_mu4_profile_on_workspace(
    model: HistFactoryWorkspaceModel,
    meta: dict[str, float],
) -> dict[str, Any]:
    """Evaluate q(mu4) = -2 Delta ln L(mu4) and locate 95% CL upper limit mu4_excl."""
    radius = 1.0 / meta["inverse_radius_GeV"]
    m5 = meta["m5_GeV"]
    cutoff = meta["cutoff_GeV"]
    u1_ref = meta["u1_sq_ref"]
    mu4_max = mu4_for_kappa(0.90, radius, m5, cutoff, DEFAULT_CONSTANTS)

    def _scales(mu4: float) -> tuple[float, float]:
        u1_sq = _candidate_b_u1_sq(mu4, radius, m5, cutoff)
        ratio_u = u1_sq / u1_ref
        return ratio_u * ratio_u, ratio_u

    _, alpha_sm = model.profile_nll_for_scales(0.0, 0.0)
    grid_mu4 = np.linspace(0.0, mu4_max, 41)
    nlls = []
    for m4 in grid_mu4:
        sc_s, sc_i = _scales(float(m4))
        v, _ = model.profile_nll_for_scales(sc_s, sc_i)
        nlls.append(v)
    best_i = int(np.argmin(nlls))
    mu4_hat = float(grid_mu4[best_i])
    nll_min = float(nlls[best_i])

    def q_stat(mu4: float) -> float:
        sc_s, sc_i = _scales(mu4)
        val, _ = model.profile_nll_for_scales(sc_s, sc_i)
        return max(0.0, 2.0 * (val - nll_min))

    q_at_sm = q_stat(0.0)
    q_at_hat = q_stat(mu4_hat)

    excl_mu4: float | None = None
    q_at_excl: float | None = None
    prev_m = mu4_hat
    for m4 in np.linspace(max(mu4_hat, 1.0), mu4_max, 60):
        qm = q_stat(float(m4))
        if qm >= CHI2_95CL_1DOF:
            root = float(
                brentq(lambda x: q_stat(float(x)) - CHI2_95CL_1DOF, prev_m, float(m4), xtol=1e-6)
            )
            excl_mu4 = root
            q_at_excl = q_stat(root)
            break
        prev_m = float(m4)

    sc_s_ex, sc_i_ex = _scales(excl_mu4) if excl_mu4 is not None else (0.0, 0.0)
    exp_ex = (
        model.expected_yields(sc_s_ex, sc_i_ex, np.zeros(len(model.nuisance_names)))[0]
        if excl_mu4 is not None
        else model.channels[0]["obs"]
    )
    bkg_ex = model.channels[0]["samples"][0]["data"]
    net_signal_plus_interf_sum = float(np.sum(exp_ex - bkg_ex))

    return {
        "mu4_hat_GeV": mu4_hat,
        "q_at_mu4_hat": q_at_hat,
        "q_at_sm_mu4_zero": q_at_sm,
        "sm_nuisance_pull_max_abs": float(np.max(np.abs(alpha_sm))) if len(alpha_sm) else 0.0,
        "mu4_excl_95cl_GeV": excl_mu4,
        "q_at_mu4_excl": q_at_excl,
        "threshold_abs_err": abs(q_at_excl - CHI2_95CL_1DOF) if q_at_excl is not None else None,
        "net_signal_plus_interference_events_at_excl": net_signal_plus_interf_sum,
    }


def _classify_yaml_member_fast(member_name: str, zf: zipfile.ZipFile) -> bool:
    """Fast check for tabulated -2 Delta ln L / test-statistic scans without parsing 1,800+ YAMLs."""
    low = member_name.lower()
    if low.endswith("_2dnll.yaml") or low.startswith("likelihood_"):
        return True
    if low.startswith("limit_"):
        return False
    raw_txt = zf.read(member_name).decode("utf-8", errors="replace").lower()
    tokens = ("2deltanll", "delta nll", "-2\\delta", "deltachi2", "-2ln", "obs nsbi")
    return any(tok in raw_txt for tok in tokens)


def inspect_external_archives(raw_dir: Path, prereg: dict[str, Any]) -> list[dict[str, Any]]:
    """Scan local raw_dir for manually downloaded external HEPData zips without network calls."""
    records_status = []
    ext_root = raw_dir.parent.parent if raw_dir.name == "raw" else raw_dir
    for rec in prereg["target_external_records"]:
        rec_id = str(rec["record_id"])
        pattern = str(rec["expected_local_glob"])
        matches = sorted(raw_dir.glob(pattern)) if raw_dir.exists() else []
        matches = [m for m in matches if m.name != "hepdata_ins3161000_v1_original.zip"]
        if not matches:
            entry: dict[str, Any] = {
                "record_id": rec_id,
                "catalog_ref": rec["catalog_ref"],
                "expected_local_glob": pattern,
                "present_locally": False,
                "detected_tier": None,
                "status": "awaiting_manual_browser_download",
            }
            if rec_id == "ins3161000_v2plus":
                v1_ext = ext_root / "HEPData-ins3161000-v1.zip"
                v1_raw = raw_dir / "hepdata_ins3161000_v1_original.zip"
                if v1_ext.is_file() and v1_raw.is_file():
                    s_ext = sha256_file_stream(v1_ext)
                    s_raw = sha256_file_stream(v1_raw)
                    if s_ext == s_raw == CMS_V1_ORIGINAL_ZIP_SHA256:
                        entry["status"] = "confirmed_still_v1_on_hepdata_identical_to_v1_original"
                        entry["verified_v1_download_name"] = v1_ext.name
                        entry["verified_v1_sha256"] = s_ext
                        entry["detected_tier"] = "tier_3_2d_limit_table_only_evaluated_in_v2a_box"
            records_status.append(entry)
            continue

        archive_path = matches[0]
        tier = "tier_3_2d_limit_table_only"
        json_workspaces: list[str] = []
        nll_tables: list[str] = []
        limit_tables: list[str] = []
        with zipfile.ZipFile(archive_path) as zf:
            for member in sorted(zf.namelist()):
                low = member.lower()
                if low.endswith(".json"):
                    try:
                        doc = json.loads(zf.read(member).decode("utf-8"))
                        if isinstance(doc, dict) and "channels" in doc and "observations" in doc:
                            tier = "tier_1_histfactory_pyhf_json_workspace"
                            json_workspaces.append(member)
                    except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError):
                        continue
                elif low.endswith((".yaml", ".yml")) and low != "submission.yaml":
                    if _classify_yaml_member_fast(member, zf):
                        if tier != "tier_1_histfactory_pyhf_json_workspace":
                            tier = "tier_2_tabulated_1d_or_2d_delta_nll_scan"
                        nll_tables.append(member)
                    else:
                        limit_tables.append(member)

        records_status.append(
            {
                "record_id": rec_id,
                "catalog_ref": rec["catalog_ref"],
                "archive_name": archive_path.name,
                "archive_bytes": int(archive_path.stat().st_size),
                "archive_sha256": sha256_file_stream(archive_path),
                "present_locally": True,
                "detected_tier": tier,
                "histfactory_json_count": len(json_workspaces),
                "histfactory_json_members": json_workspaces,
                "delta_nll_table_count": len(nll_tables),
                "delta_nll_table_sample": nll_tables[:12],
                "limit_or_auxiliary_yaml_count": len(limit_tables),
                "status": "archive_ingested_and_evaluated",
            }
        )
    return records_status


def _load_1d_curve(zf: zipfile.ZipFile, member: str, dep_index: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Load and sort finite (x, y) pairs from a 1D HEPData YAML table."""
    yd = _yaml_load_bytes(zf.read(member))
    xs_raw = yd["independent_variables"][0]["values"]
    ys_raw = yd["dependent_variables"][dep_index]["values"]
    pts: list[tuple[float, float]] = []
    for xv, yv in zip(xs_raw, ys_raw, strict=True):
        x = xv.get("value")
        y = yv.get("value")
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            fx, fy = float(x), float(y)
            if math.isfinite(fx) and math.isfinite(fy):
                pts.append((fx, fy))
    pts.sort(key=lambda p: p[0])
    dedup_x: list[float] = []
    dedup_y: list[float] = []
    for fx, fy in pts:
        if dedup_x and abs(fx - dedup_x[-1]) < 1e-12:
            dedup_y[-1] = min(dedup_y[-1], fy)
        else:
            dedup_x.append(fx)
            dedup_y.append(fy)
    return np.asarray(dedup_x, dtype=np.float64), np.asarray(dedup_y, dtype=np.float64)


def _load_2d_grid(
    zf: zipfile.ZipFile,
    member: str,
    dep_index: int = 0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Load a rectangular 2D (x1, x2) -> y HEPData YAML scan."""
    yd = _yaml_load_bytes(zf.read(member))
    x1_raw = [v.get("value") for v in yd["independent_variables"][0]["values"]]
    x2_raw = [v.get("value") for v in yd["independent_variables"][1]["values"]]
    y_raw = [v.get("value") for v in yd["dependent_variables"][dep_index]["values"]]
    u1 = np.array(sorted({float(v) for v in x1_raw if isinstance(v, (int, float))}), dtype=np.float64)
    u2 = np.array(sorted({float(v) for v in x2_raw if isinstance(v, (int, float))}), dtype=np.float64)
    grid = np.full((len(u1), len(u2)), np.nan, dtype=np.float64)
    idx1 = {v: i for i, v in enumerate(u1)}
    idx2 = {v: i for i, v in enumerate(u2)}
    for a, b, y in zip(x1_raw, x2_raw, y_raw, strict=True):
        if isinstance(a, (int, float)) and isinstance(b, (int, float)) and isinstance(y, (int, float)):
            fy = float(y)
            if math.isfinite(fy):
                grid[idx1[float(a)], idx2[float(b)]] = fy
    return u1, u2, grid


def _bilinear_interp(
    u1: np.ndarray,
    u2: np.ndarray,
    grid: np.ndarray,
    x1: float,
    x2: float,
) -> float | None:
    """Piecewise bilinear interpolation strictly inside the tabulated convex hull."""
    if x1 < float(u1[0]) or x1 > float(u1[-1]) or x2 < float(u2[0]) or x2 > float(u2[-1]):
        return None
    i = int(np.clip(np.searchsorted(u1, x1, side="right") - 1, 0, len(u1) - 2))
    j = int(np.clip(np.searchsorted(u2, x2, side="right") - 1, 0, len(u2) - 2))
    c00, c10, c01, c11 = grid[i, j], grid[i + 1, j], grid[i, j + 1], grid[i + 1, j + 1]
    if not (
        math.isfinite(float(c00))
        and math.isfinite(float(c10))
        and math.isfinite(float(c01))
        and math.isfinite(float(c11))
    ):
        return None
    t1 = 0.0 if u1[i + 1] == u1[i] else float((x1 - u1[i]) / (u1[i + 1] - u1[i]))
    t2 = 0.0 if u2[j + 1] == u2[j] else float((x2 - u2[j]) / (u2[j + 1] - u2[j]))
    return float(
        (1.0 - t1) * (1.0 - t2) * c00
        + t1 * (1.0 - t2) * c10
        + (1.0 - t1) * t2 * c01
        + t1 * t2 * c11
    )


def _interp_1d_strict(xs: np.ndarray, ys: np.ndarray, x: float) -> float | None:
    """Piecewise linear interpolation strictly inside [xs[0], xs[-1]]."""
    if x < float(xs[0]) or x > float(xs[-1]):
        return None
    return float(np.interp(x, xs, ys))


def _solve_kappa_floor_from_tier2_curve(
    eval_nll_at_kappa: Callable[[float], float | None],
    *,
    kappa_min_domain: float = 0.35,
) -> dict[str, Any]:
    """Locate 95% CL lower floor kappa_lo in (0, 1] where q_CB(kappa) = nll(kappa) - min_{k<=1} nll(k) = 3.8415."""
    k_grid = np.linspace(1.0, kappa_min_domain, 1301)
    valid_pts: list[tuple[float, float]] = []
    for kv in k_grid:
        val = eval_nll_at_kappa(float(kv))
        if val is not None and math.isfinite(val):
            valid_pts.append((float(kv), float(val)))
    if not valid_pts:
        return {"covered": False, "kappa_lo_95cl": None}

    min_pair = min(valid_pts, key=lambda p: p[1])
    k_hat_cb, nll_min_cb = min_pair
    sm_val = valid_pts[0][1] if abs(valid_pts[0][0] - 1.0) < 1e-12 else None

    def q_cb(kv: float) -> float:
        v = eval_nll_at_kappa(kv)
        if v is None:
            raise ValueError("Out of domain during bisection")
        return float(v - nll_min_cb)

    # Scan downward from k_hat_cb toward smaller kappa (larger mu4)
    kappa_lo: float | None = None
    prev_k, prev_q = k_hat_cb, 0.0
    for kv, raw_v in valid_pts:
        if kv >= k_hat_cb:
            continue
        qv = raw_v - nll_min_cb
        if qv >= CHI2_95CL_1DOF and prev_q < CHI2_95CL_1DOF:
            kappa_lo = float(
                brentq(lambda x: q_cb(float(x)) - CHI2_95CL_1DOF, kv, prev_k, xtol=1e-8)
            )
            break
        prev_k, prev_q = kv, qv

    # Also compute raw unsubtracted crossing (where raw -2 Delta ln L == 3.8415 directly)
    kappa_lo_raw: float | None = None
    prev_kr, prev_vr = valid_pts[0]
    for kv, raw_v in valid_pts[1:]:
        if raw_v >= CHI2_95CL_1DOF and prev_vr < CHI2_95CL_1DOF:
            kappa_lo_raw = float(
                brentq(
                    lambda x: float(eval_nll_at_kappa(float(x)) or 0.0) - CHI2_95CL_1DOF,
                    kv,
                    prev_kr,
                    xtol=1e-8,
                )
            )
            break
        prev_kr, prev_vr = kv, raw_v

    return {
        "covered": True,
        "kappa_hat_on_cb_domain": k_hat_cb,
        "raw_2delta_nll_at_cb_hat": nll_min_cb,
        "raw_2delta_nll_at_sm_kappa_1": sm_val,
        "kappa_lo_95cl": kappa_lo,
        "kappa_lo_95cl_raw_unsubtracted": kappa_lo_raw,
        "q_cb_at_kappa_lo": q_cb(kappa_lo) if kappa_lo is not None else None,
    }


def _load_external_hepdata_models(raw_dir: Path) -> dict[str, Any]:
    """Load Tier-2 and Tier-3 tables from the 4 newly ingested external HEPData zips."""
    models: dict[str, Any] = {}

    p_318 = next(iter(sorted(raw_dir.glob("*ins3183548*.zip"))), None)
    if p_318 is not None:
        with zipfile.ZipFile(p_318) as zf:
            models["ins3183548"] = {
                "archive_name": p_318.name,
                "archive_sha256": sha256_file_stream(p_318),
                "mu_off_all": _load_1d_curve(zf, "figure_14-b_all.yaml", 0),
                "mu_off_zz": _load_1d_curve(zf, "figure_14-b_zz.yaml", 0),
                "gamma_h_sm_mev": _load_1d_curve(zf, "figure_13_sm.yaml", 0),
                "gamma_h_fixed_mev": _load_1d_curve(zf, "figure_14-a_all.yaml", 0),
                "kappa_lambda_offshell": _load_1d_curve(zf, "figure_12.yaml", 0),
            }

    p_156 = next(iter(sorted(raw_dir.glob("*156805*.zip"))), None)
    if p_156 is not None:
        with zipfile.ZipFile(p_156) as zf:
            models["hepdata_156805"] = {
                "archive_name": p_156.name,
                "archive_sha256": sha256_file_stream(p_156),
                "mu_off_nsbi": _load_1d_curve(
                    zf, "$/mu_{/mathrm{off-shell}}$_nsbi_stat+syst_vs_stat-only.yaml", 0
                ),
                "mu_off_nsbi_4l": _load_1d_curve(
                    zf, "$/mu_{/mathrm{off-shell}}$_nsbi_stat+syst_vs_stat-only,_4l_only.yaml", 0
                ),
                "kappa_h_nsbi": _load_1d_curve(
                    zf, "$/kappa_{h}$_nsbi_stat+syst_vs_stat-only.yaml", 0
                ),
            }

    p_312 = next(iter(sorted(raw_dir.glob("*ins3124422*.zip"))), None)
    if p_312 is not None:
        with zipfile.ZipFile(p_312) as zf:
            yd_xsec = _yaml_load_bytes(zf.read("limit_xsec.yaml"))
            comb_obs_fb = float(yd_xsec["dependent_variables"][5]["values"][0]["value"])
            yd_mu_lim = _yaml_load_bytes(zf.read("limit_mu.yaml"))
            comb_obs_mu = float(yd_mu_lim["dependent_variables"][5]["values"][0]["value"])
            models["ins3124422"] = {
                "archive_name": p_312.name,
                "archive_sha256": sha256_file_stream(p_312),
                "kl_k2v_2d_obs": _load_2d_grid(zf, "likelihood_kl_k2v_obs_combined.yaml", 0),
                "k2v_1d_obs": _load_1d_curve(zf, "likelihood_k2v_allall.yaml", 5),
                "kl_1d_obs": _load_1d_curve(zf, "likelihood_kl_allall.yaml", 5),
                "mu_hh_1d_obs": _load_1d_curve(zf, "likelihood_mu_allall.yaml", 5),
                "combined_obs_95cl_xsec_fb": comb_obs_fb,
                "combined_obs_95cl_mu_hh": comb_obs_mu,
            }

    p_294 = next(iter(sorted(raw_dir.glob("*ins2942928*.zip"))), None)
    if p_294 is not None:
        width_tags = [
            ("0p5", 0.005),
            ("1p0", 0.010),
            ("1p5", 0.015),
            ("2p0", 0.020),
            ("2p5", 0.025),
            ("3p0", 0.030),
            ("4p0", 0.040),
            ("5p0", 0.050),
            ("8p0", 0.080),
            ("10p0", 0.100),
            ("13p0", 0.130),
            ("15p0", 0.150),
            ("18p0", 0.180),
            ("21p0", 0.210),
            ("25p0", 0.250),
        ]
        nll_masses = [365, 400, 450, 500, 550, 600, 650, 700, 750, 800, 850, 900, 950, 1000]
        nll_wtags = [("2p0", 0.02), ("5p0", 0.05), ("21p0", 0.21)]
        with zipfile.ZipFile(p_294) as zf:
            tt_masses: np.ndarray | None = None
            rows_with: list[np.ndarray] = []
            rows_no: list[np.ndarray] = []
            for tag, _ in width_tags:
                mx, gy_w = _load_1d_curve(zf, f"limit_h_w{tag}_withetat.yaml", 0)
                _, gy_n = _load_1d_curve(zf, f"limit_h_w{tag}_noetat.yaml", 0)
                if tt_masses is None:
                    tt_masses = mx
                rows_with.append(gy_w)
                rows_no.append(gy_n)
            assert tt_masses is not None

            nll_slices: dict[tuple[int, str], tuple[np.ndarray, np.ndarray]] = {}
            for mh_i in nll_masses:
                for wtag, _ in nll_wtags:
                    fn = f"a_m1000_w21p0__h_m{mh_i}_w{wtag}_2dnll.yaml"
                    yd = _yaml_load_bytes(zf.read(fn))
                    ga = [v["value"] for v in yd["independent_variables"][0]["values"]]
                    gh = [v["value"] for v in yd["independent_variables"][1]["values"]]
                    yv = [v["value"] for v in yd["dependent_variables"][0]["values"]]
                    pts = sorted(
                        [(float(h), float(y)) for a, h, y in zip(ga, gh, yv, strict=True) if a == 0.0]
                    )
                    gx = np.array([p[0] for p in pts], dtype=np.float64)
                    gy = np.array([p[1] for p in pts], dtype=np.float64)
                    gy = gy - float(np.min(gy))
                    nll_slices[(mh_i, wtag)] = (gx, gy)

            models["ins2942928"] = {
                "archive_name": p_294.name,
                "archive_sha256": sha256_file_stream(p_294),
                "limit_masses_GeV": tt_masses,
                "limit_rel_widths": np.array([w for _, w in width_tags], dtype=np.float64),
                "limit_grid_withetat": np.vstack(rows_with),
                "limit_grid_noetat": np.vstack(rows_no),
                "nll_masses_GeV": np.array(nll_masses, dtype=np.float64),
                "nll_wtags": nll_wtags,
                "nll_rel_widths": np.array([w for _, w in nll_wtags], dtype=np.float64),
                "nll_g_att_zero_slices": nll_slices,
            }

    return models


def _evaluate_ins2942928_at_mu4(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Constants,
    tt_model: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate Tier-2 (g_Att=0 -2dNLL) and Tier-3 (conservative 2D box envelope) H -> ttbar bounds at mu4."""
    if mu4 <= 0.0:
        return {
            "n_tier3_covered": 0,
            "n_tier2_covered": 0,
            "max_tier3_ratio_withetat": 0.0,
            "max_tier3_ratio_noetat": 0.0,
            "max_tier2_2dnll": 0.0,
            "dominant_state": None,
        }

    spec = diagonalize(mu4, radius, m5, cutoff, constants)
    masses, vectors = spec["masses"], spec["vectors"]
    lim_m = tt_model["limit_masses_GeV"]
    lim_w = tt_model["limit_rel_widths"]
    grid_with = tt_model["limit_grid_withetat"]
    grid_no = tt_model["limit_grid_noetat"]

    nll_m = tt_model["nll_masses_GeV"]
    nll_w = tt_model["nll_rel_widths"]
    nll_wtags = tt_model["nll_wtags"]
    nll_slices = tt_model["nll_g_att_zero_slices"]

    n_t3 = 0
    n_t2 = 0
    max_r_with = 0.0
    max_r_no = 0.0
    max_q_t2 = 0.0
    dom: dict[str, Any] | None = None

    for a in range(1, len(masses)):
        ma = float(masses[a])
        if ma < float(lim_m[0]) or ma > float(lim_m[-1]):
            continue
        ua = abs(float(vectors[0, a]))
        ua_sq = ua * ua
        if ua <= 0.0:
            continue
        sm_w = sm_like_one_loop_widths(ma, constants)
        coup = cubic_tensor_slice(a, vectors, spec["mu"], spec["mh0_sq"], constants.vev)
        g_sc = two_scalar_width(a, masses, coup)
        g_tot = ua_sq * sm_w["total"] + g_sc
        wa = g_tot / ma

        if float(lim_w[0]) <= wa <= float(lim_w[-1]):
            n_t3 += 1
            im = int(np.clip(np.searchsorted(lim_m, ma, side="right") - 1, 0, len(lim_m) - 2))
            iw = int(np.clip(np.searchsorted(lim_w, wa, side="right") - 1, 0, len(lim_w) - 2))
            env_with = float(
                np.max(
                    [
                        grid_with[iw, im],
                        grid_with[iw + 1, im],
                        grid_with[iw, im + 1],
                        grid_with[iw + 1, im + 1],
                    ]
                )
            )
            env_no = float(
                np.max(
                    [
                        grid_no[iw, im],
                        grid_no[iw + 1, im],
                        grid_no[iw, im + 1],
                        grid_no[iw + 1, im + 1],
                    ]
                )
            )
            rw = ua / env_with
            rn = ua / env_no
            if rw > max_r_with:
                max_r_with = rw
                dom = {
                    "state_index": a,
                    "mass_GeV": ma,
                    "rel_width": wa,
                    "g_Htt_pred": ua,
                    "g_Htt_95cl_envelope_withetat": env_with,
                    "g_Htt_95cl_envelope_noetat": env_no,
                    "ratio_withetat": rw,
                    "ratio_noetat": rn,
                }
            max_r_no = max(max_r_no, rn)

        if float(nll_w[0]) <= wa <= float(nll_w[-1]):
            im2 = int(np.clip(np.searchsorted(nll_m, ma, side="right") - 1, 0, len(nll_m) - 2))
            iw2 = int(np.clip(np.searchsorted(nll_w, wa, side="right") - 1, 0, len(nll_w) - 2))
            tm = float((ma - nll_m[im2]) / (nll_m[im2 + 1] - nll_m[im2]))
            tw = float((wa - nll_w[iw2]) / (nll_w[iw2 + 1] - nll_w[iw2]))
            c_vals: list[float] = []
            for dm_i, wm in ((0, 1.0 - tm), (1, tm)):
                for dw_i, ww in ((0, 1.0 - tw), (1, tw)):
                    mh_key = round(float(nll_m[im2 + dm_i]))
                    w_key = str(nll_wtags[iw2 + dw_i][0])
                    gx_s, gy_s = nll_slices[(mh_key, w_key)]
                    if ua <= float(gx_s[-1]):
                        c_vals.append(wm * ww * float(np.interp(ua, gx_s, gy_s)))
            if len(c_vals) == 4:
                n_t2 += 1
                q_val = float(sum(c_vals))
                max_q_t2 = max(max_q_t2, q_val)

    return {
        "n_tier3_covered": n_t3,
        "n_tier2_covered": n_t2,
        "max_tier3_ratio_withetat": max_r_with,
        "max_tier3_ratio_noetat": max_r_no,
        "max_tier2_2dnll": max_q_t2,
        "dominant_state": dom,
    }


def _scan_ins2942928_grid_point(
    radius: float,
    m5: float,
    cutoff: float,
    constants: Constants,
    tt_model: dict[str, Any],
) -> dict[str, Any]:
    """Scan mu4 from 0 up to kappa = 0.50 (within tabulated width domain <= 25%) for ins2942928 H -> ttbar bounds."""
    mu4_scan_max = mu4_for_kappa(0.50, radius, m5, cutoff, constants)
    n_steps = 180
    mu4_grid = np.linspace(0.0, mu4_scan_max, n_steps + 1)

    cov_t2_any = False
    cov_t3_any = False
    excl_t2: float | None = None
    excl_t3_with: float | None = None
    excl_t3_no: float | None = None
    max_q_seen = 0.0
    max_rw_seen = 0.0
    max_rn_seen = 0.0
    dom_best: dict[str, Any] | None = None

    prev_m = 0.0
    prev_q = 0.0
    prev_rw = 0.0
    prev_rn = 0.0

    for k in range(1, n_steps + 1):
        m4 = float(mu4_grid[k])
        ev = _evaluate_ins2942928_at_mu4(m4, radius, m5, cutoff, constants, tt_model)
        if ev["n_tier2_covered"] > 0:
            cov_t2_any = True
        if ev["n_tier3_covered"] > 0:
            cov_t3_any = True
        qv = float(ev["max_tier2_2dnll"])
        rw = float(ev["max_tier3_ratio_withetat"])
        rn = float(ev["max_tier3_ratio_noetat"])
        max_q_seen = max(max_q_seen, qv)
        if rw > max_rw_seen:
            max_rw_seen = rw
            dom_best = ev["dominant_state"]
        max_rn_seen = max(max_rn_seen, rn)

        if excl_t2 is None and qv >= CHI2_95CL_1DOF and prev_q < CHI2_95CL_1DOF:
            lo, hi = prev_m, m4
            for _ in range(32):
                mid = 0.5 * (lo + hi)
                q_mid = float(
                    _evaluate_ins2942928_at_mu4(mid, radius, m5, cutoff, constants, tt_model)[
                        "max_tier2_2dnll"
                    ]
                )
                if q_mid >= CHI2_95CL_1DOF:
                    hi = mid
                else:
                    lo = mid
            excl_t2 = float(hi)

        if excl_t3_with is None and rw >= 1.0 and prev_rw < 1.0:
            lo, hi = prev_m, m4
            for _ in range(32):
                mid = 0.5 * (lo + hi)
                ev_mid = _evaluate_ins2942928_at_mu4(mid, radius, m5, cutoff, constants, tt_model)
                if float(ev_mid["max_tier3_ratio_withetat"]) >= 1.0:
                    hi = mid
                    dom_best = ev_mid["dominant_state"]
                else:
                    lo = mid
            excl_t3_with = float(hi)

        if excl_t3_no is None and rn >= 1.0 and prev_rn < 1.0:
            lo, hi = prev_m, m4
            for _ in range(32):
                mid = 0.5 * (lo + hi)
                r_mid = float(
                    _evaluate_ins2942928_at_mu4(mid, radius, m5, cutoff, constants, tt_model)[
                        "max_tier3_ratio_noetat"
                    ]
                )
                if r_mid >= 1.0:
                    hi = mid
                else:
                    lo = mid
            excl_t3_no = float(hi)

        prev_m, prev_q, prev_rw, prev_rn = m4, qv, rw, rn

    return {
        "scan_top_kappa": 0.50,
        "scan_top_mu4_GeV": float(mu4_scan_max),
        "tier2_g_att_zero_covered": cov_t2_any,
        "tier2_mu4_excl_95cl_GeV": excl_t2,
        "tier2_kappa_at_excl": matched_kappa(excl_t2, radius, m5, cutoff, constants)
        if excl_t2 is not None
        else None,
        "tier2_max_2dnll_in_scan": max_q_seen,
        "tier3_envelope_covered": cov_t3_any,
        "tier3_withetat_mu4_excl_95cl_GeV": excl_t3_with,
        "tier3_noetat_mu4_excl_95cl_GeV": excl_t3_no,
        "tier3_max_ratio_withetat_in_scan": max_rw_seen,
        "tier3_max_ratio_noetat_in_scan": max_rn_seen,
        "dominant_state": dom_best,
    }


def _compute_hh_cascade_diagnostic_fb(
    mu4: float,
    radius: float,
    m5: float,
    cutoff: float,
    constants: Constants,
    gg_masses: np.ndarray,
    gg_sigmas: np.ndarray,
    *,
    m_hh_max_gev: float = 600.0,
) -> float:
    """Compute inclusive ggF -> H_a -> h0 h0 cross section (fb) for 2*M_H < M_a <= m_hh_max_gev."""
    if mu4 <= 0.0:
        return 0.0
    spec = diagonalize(mu4, radius, m5, cutoff, constants)
    masses, vectors = spec["masses"], spec["vectors"]
    m_h0 = float(constants.higgs_mass)
    total_fb = 0.0
    for a in range(1, len(masses)):
        ma = float(masses[a])
        if ma <= 2.0 * m_h0 or ma > min(m_hh_max_gev, cutoff):
            continue
        ua_sq = float(vectors[0, a] ** 2)
        if ua_sq <= 0.0:
            continue
        sm_w = sm_like_one_loop_widths(ma, constants)
        coup = cubic_tensor_slice(a, vectors, spec["mu"], spec["mh0_sq"], constants.vev)
        g_sc = two_scalar_width(a, masses, coup)
        g_tot = ua_sq * sm_w["total"] + g_sc
        if g_tot <= 0.0:
            continue
        ga00 = float(coup[0, 0])
        g_hh = (
            0.5
            * (ga00 * ga00)
            * math.sqrt(max(0.0, 1.0 - 4.0 * m_h0 * m_h0 / (ma * ma)))
            / (16.0 * math.pi * ma)
        )
        br_hh = g_hh / g_tot
        sig_pb = ua_sq * _interp_log_xsec(gg_masses, gg_sigmas, ma)
        total_fb += 1000.0 * sig_pb * br_hh
    return float(total_fb)


def evaluate_live_external_archives(
    raw_dir: Path,
    v1_prereg: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate all ingested external HEPData records across the frozen 12-point Candidate B grid."""
    constants = constants_from_preregistration(v1_prereg)
    models = _load_external_hepdata_models(raw_dir)
    if not models:
        return {"evaluated": False, "reason": "no_new_external_archives_present"}

    if sha256_file_stream(THEORY_INPUTS) != THEORY_INPUTS_SHA256:
        raise ValueError("HXSWG theory inputs SHA-256 mismatch!")
    theory_raw = json.loads(THEORY_INPUTS.read_text(encoding="utf-8"))
    gg_masses = np.array([float(r[0]) for r in theory_raw["ggF"]], dtype=np.float64)
    gg_sigmas = np.array([float(r[1]) for r in theory_raw["ggF"]], dtype=np.float64)

    # Verify algebraic identity g_000 / g_SM == kappa^3 across probe point
    g_sm_hhh = 3.0 * (constants.higgs_mass**2) / constants.vev
    probe_mu4 = mu4_for_kappa(0.94, 0.01, 300.0, 3000.0, constants)
    probe_spec = diagonalize(probe_mu4, 0.01, 300.0, 3000.0, constants)
    probe_g000 = float(
        cubic_tensor_slice(
            0, probe_spec["vectors"], probe_spec["mu"], probe_spec["mh0_sq"], constants.vev
        )[0, 0]
    )
    trilinear_identity_abs_err = abs(probe_g000 / g_sm_hhh - (0.94**3))
    if trilinear_identity_abs_err > 1e-11:
        raise RuntimeError(f"Trilinear identity g_000/g_SM == kappa^3 failed: {trilinear_identity_abs_err}")

    # 1. Compute universal single-h0 kappa_lo floors for each Tier-2 profile likelihood scan
    global_kappa_bounds: dict[str, Any] = {}

    if "ins3183548" in models:
        m318 = models["ins3183548"]
        x_all, y_all = m318["mu_off_all"]
        x_zz, y_zz = m318["mu_off_zz"]
        x_gh, y_gh = m318["gamma_h_sm_mev"]
        # CMS ins3183548 SM Higgs width anchor is 4.14 MeV (minimum of figure_13_sm.yaml)
        global_kappa_bounds["ins3183548_mu_off_zz_ww_combined"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_all, y_all, k**4)
        )
        global_kappa_bounds["ins3183548_mu_off_zz_only"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_zz, y_zz, k**4)
        )
        global_kappa_bounds["ins3183548_gamma_h_profiled"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_gh, y_gh, 4.14 * (k**2))
        )

    if "hepdata_156805" in models:
        m156 = models["hepdata_156805"]
        x_nsbi, y_nsbi = m156["mu_off_nsbi"]
        x_kh, y_kh = m156["kappa_h_nsbi"]
        global_kappa_bounds["hepdata_156805_mu_off_nsbi_combined"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_nsbi, y_nsbi, k**4)
        )
        global_kappa_bounds["hepdata_156805_kappa_h_nsbi_combined"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_kh, y_kh, k**2)
        )

    if "ins3124422" in models:
        m312 = models["ins3124422"]
        u_kl, u_k2v, g_2d = m312["kl_k2v_2d_obs"]
        x_k2v, y_k2v = m312["k2v_1d_obs"]
        x_kl, y_kl = m312["kl_1d_obs"]
        x_muhh, y_muhh = m312["mu_hh_1d_obs"]
        global_kappa_bounds["ins3124422_2d_kl_k2v_combined"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _bilinear_interp(u_kl, u_k2v, g_2d, k**3, k**2)
        )
        global_kappa_bounds["ins3124422_1d_k2v_combined"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_k2v, y_k2v, k**2)
        )
        global_kappa_bounds["ins3124422_1d_kl_combined"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(x_kl, y_kl, k**3)
        )
        global_kappa_bounds["ins3124422_1d_mu_hh_nonresonant"] = _solve_kappa_floor_from_tier2_curve(
            lambda k: _interp_1d_strict(
                x_muhh,
                y_muhh,
                2.203 * (k**4) - 1.477 * (k**6) + 0.274 * (k**8),
            )
        )

    # Load prior v1 rate bounds and v2-A-box direct ZZ bounds for side-by-side comparison
    v1_by_key: dict[tuple[float, float], dict[str, Any]] = {}
    if V1_CMS_RESULT_PATH.is_file():
        v1_doc = json.loads(V1_CMS_RESULT_PATH.read_text(encoding="utf-8"))
        v1_by_key = {
            (float(r["inverse_radius_GeV"]), float(r["m5_GeV"])): r for r in v1_doc.get("grid", [])
        }
    v2abox_by_key: dict[tuple[float, float], dict[str, Any]] = {}
    if V2A_BOX_RESULT_PATH.is_file():
        v2a_doc = json.loads(V2A_BOX_RESULT_PATH.read_text(encoding="utf-8"))
        v2abox_by_key = {
            (float(r["inverse_radius_GeV"]), float(r["m5_GeV"])): r
            for r in v2a_doc.get("grid_points", [])
        }

    grid_cfg = v1_prereg["parameter_grid"]
    cutoff = float(grid_cfg["cutoff_GeV"])
    grid_rows: list[dict[str, Any]] = []
    n_v2b_primary_stronger_than_v1_rate = 0
    n_ttbar_tier2_exclusions = 0
    n_ttbar_tier3_exclusions = 0

    for inv_r_val in grid_cfg["inverse_radius_GeV"]:
        inv_r = float(inv_r_val)
        radius = 1.0 / inv_r
        for m5_val in grid_cfg["m5_GeV"]:
            m5 = float(m5_val)
            levels, _, _ = tower(radius, m5, cutoff)
            if levels < 1:
                continue

            v1_row = v1_by_key.get((inv_r, m5), {})
            v1_rate_mu4 = v1_row.get("rate_mu4_max_smaller_GeV")
            v2a_row = v2abox_by_key.get((inv_r, m5), {})
            v2a_core_mu4 = (
                v2a_row.get("variants", {})
                .get("exact_lo_box_core_window", {})
                .get("mu4_excl_min_GeV")
            )
            v2a_wide_mu4 = (
                v2a_row.get("variants", {})
                .get("exact_lo_box_wide_window", {})
                .get("mu4_excl_min_GeV")
            )

            def _mu4_from_klo(key: str, rad: float = radius, m5_b: float = m5) -> float | None:
                klo = global_kappa_bounds.get(key, {}).get("kappa_lo_95cl")
                if klo is None:
                    return None
                return float(mu4_for_kappa(float(klo), rad, m5_b, cutoff, constants))

            mu4_cms_offshell = _mu4_from_klo("ins3183548_mu_off_zz_ww_combined")
            mu4_atlas_nsbi = _mu4_from_klo("hepdata_156805_mu_off_nsbi_combined")
            mu4_hh_kl_k2v = _mu4_from_klo("ins3124422_2d_kl_k2v_combined")

            ttbar_res: dict[str, Any] | None = None
            if "ins2942928" in models:
                ttbar_res = _scan_ins2942928_grid_point(
                    radius, m5, cutoff, constants, models["ins2942928"]
                )
                if ttbar_res["tier2_mu4_excl_95cl_GeV"] is not None:
                    n_ttbar_tier2_exclusions += 1
                if ttbar_res["tier3_withetat_mu4_excl_95cl_GeV"] is not None:
                    n_ttbar_tier3_exclusions += 1

            # Diagnostic resonant HH cascade cross section in [250.18, 600] GeV (never claimed as primary exclusion)
            hh_diag: dict[str, Any] | None = None
            if "ins3124422" in models:
                xsec_lim_fb = float(models["ins3124422"]["combined_obs_95cl_xsec_fb"])
                mu4_at_k097 = mu4_for_kappa(0.97059, radius, m5, cutoff, constants)
                mu4_at_k090 = mu4_for_kappa(0.90, radius, m5, cutoff, constants)
                casc_k097 = _compute_hh_cascade_diagnostic_fb(
                    mu4_at_k097, radius, m5, cutoff, constants, gg_masses, gg_sigmas
                )
                casc_k090 = _compute_hh_cascade_diagnostic_fb(
                    mu4_at_k090, radius, m5, cutoff, constants, gg_masses, gg_sigmas
                )
                unit_acc_mu4: float | None = None
                if casc_k090 >= xsec_lim_fb:
                    lo_h, hi_h = 0.0, mu4_at_k090
                    for _ in range(32):
                        mid_h = 0.5 * (lo_h + hi_h)
                        c_mid = _compute_hh_cascade_diagnostic_fb(
                            mid_h, radius, m5, cutoff, constants, gg_masses, gg_sigmas
                        )
                        if c_mid >= xsec_lim_fb:
                            hi_h = mid_h
                        else:
                            lo_h = mid_h
                    unit_acc_mu4 = float(hi_h)
                hh_diag = {
                    "kinematic_acceptance_unmodeled_not_primary_exclusion": True,
                    "ins3124422_nonresonant_obs_95cl_limit_fb": xsec_lim_fb,
                    "ggF_cascade_250_to_600GeV_at_kappa_0.97059_fb": casc_k097,
                    "ggF_cascade_250_to_600GeV_at_kappa_0.90_fb": casc_k090,
                    "unit_acceptance_reference_mu4_GeV": unit_acc_mu4,
                }

            v2b_primary_candidates = [
                v
                for v in (
                    mu4_cms_offshell,
                    mu4_atlas_nsbi,
                    mu4_hh_kl_k2v,
                    ttbar_res["tier2_mu4_excl_95cl_GeV"] if ttbar_res else None,
                    ttbar_res["tier3_withetat_mu4_excl_95cl_GeV"] if ttbar_res else None,
                )
                if v is not None
            ]
            tightest_v2b_mu4 = min(v2b_primary_candidates) if v2b_primary_candidates else None
            if (
                tightest_v2b_mu4 is not None
                and v1_rate_mu4 is not None
                and tightest_v2b_mu4 < float(v1_rate_mu4)
            ):
                n_v2b_primary_stronger_than_v1_rate += 1

            all_known_bounds = [
                v
                for v in (v1_rate_mu4, v2a_core_mu4, tightest_v2b_mu4)
                if isinstance(v, (int, float))
            ]
            overall_tightest = min(all_known_bounds) if all_known_bounds else None

            grid_rows.append(
                {
                    "inverse_radius_GeV": inv_r,
                    "m5_GeV": m5,
                    "tower_levels": int(levels),
                    "prior_bounds_GeV": {
                        "v1_atlas_onshell_rate_mu4_max_GeV": v1_rate_mu4,
                        "v2a_box_cms_hig_24_002_core_mu4_excl_GeV": v2a_core_mu4,
                        "v2a_box_cms_hig_24_002_wide_mu4_excl_GeV": v2a_wide_mu4,
                    },
                    "v2b_individual_record_bounds_95cl_GeV": {
                        "ins3183548_cms_offshell_zz_ww_tier2": mu4_cms_offshell,
                        "hepdata_156805_atlas_nsbi_offshell_zz_tier2": mu4_atlas_nsbi,
                        "ins3124422_atlas_cms_hh_kl_k2v_tier2": mu4_hh_kl_k2v,
                        "ins2942928_cms_heavy_ttbar_gAtt0_tier2": (
                            ttbar_res["tier2_mu4_excl_95cl_GeV"] if ttbar_res else None
                        ),
                        "ins2942928_cms_heavy_ttbar_withetat_tier3": (
                            ttbar_res["tier3_withetat_mu4_excl_95cl_GeV"] if ttbar_res else None
                        ),
                        "ins2942928_cms_heavy_ttbar_noetat_tier3_sensitivity": (
                            ttbar_res["tier3_noetat_mu4_excl_95cl_GeV"] if ttbar_res else None
                        ),
                    },
                    "ins2942928_heavy_ttbar_detail": ttbar_res,
                    "resonant_hh_cascade_benchmark_diagnostic": hh_diag,
                    "tightest_v2b_individual_bound_GeV": tightest_v2b_mu4,
                    "overall_tightest_individual_bound_across_v1_v2a_v2b_GeV": overall_tightest,
                }
            )

    return {
        "evaluated": True,
        "trilinear_identity_g000_over_gSM_minus_kappa_cubed_abs_err": trilinear_identity_abs_err,
        "combine_across_separate_experiments_performed": False,
        "per_record_single_h0_kappa_bounds": global_kappa_bounds,
        "summary": {
            "total_grid_points": len(grid_rows),
            "v2b_primary_bounds_stronger_than_v1_onshell_rate": n_v2b_primary_stronger_than_v1_rate,
            "ins2942928_ttbar_tier2_excluded_grid_points_within_kappa_0.50": n_ttbar_tier2_exclusions,
            "ins2942928_ttbar_tier3_excluded_grid_points_within_kappa_0.50": n_ttbar_tier3_exclusions,
        },
        "grid_points": grid_rows,
    }


def run_v2b_harness(
    *,
    raw_dir: Path = DEFAULT_RAW_DIR,
    output_path: Path = DEFAULT_OUTPUT,
    run_synthetic: bool = True,
) -> dict[str, Any]:
    if sha256_file_stream(PREREG_PATH) != FROZEN_PREREG_SHA256:
        raise ValueError("Candidate B v2-B preregistration SHA-256 mismatch!")
    if sha256_file_stream(V1_PREREG_PATH) != V1_PREREG_SHA256:
        raise ValueError("Parent Candidate B v1 preregistration SHA-256 mismatch!")
    if sha256_file_stream(V2A_PREREG_PATH) != V2A_PREREG_SHA256:
        raise ValueError("Parent Candidate B v2-A preregistration SHA-256 mismatch!")
    if sha256_file_stream(SEALED_PATH) != SEALED_SHA256:
        raise ValueError("Sealed outcomes file SHA-256 mismatch!")

    prereg = json.loads(PREREG_PATH.read_text(encoding="utf-8"))
    v1_prereg = json.loads(V1_PREREG_PATH.read_text(encoding="utf-8"))

    synthetic_report: dict[str, Any] | None = None
    if run_synthetic:
        ws_pos, meta_pos = build_synthetic_histfactory_workspace(destructive=False)
        res_pos = evaluate_mu4_profile_on_workspace(HistFactoryWorkspaceModel(ws_pos), meta_pos)

        ws_dip, meta_dip = build_synthetic_histfactory_workspace(destructive=True)
        res_dip = evaluate_mu4_profile_on_workspace(HistFactoryWorkspaceModel(ws_dip), meta_dip)

        gate_passed = bool(
            res_pos["q_at_mu4_hat"] < 1e-10
            and res_pos["q_at_sm_mu4_zero"] < 1e-10
            and res_pos["mu4_excl_95cl_GeV"] is not None
            and (res_pos["threshold_abs_err"] or 1.0) < 1e-5
            and res_dip["q_at_mu4_hat"] < 1e-10
            and res_dip["mu4_excl_95cl_GeV"] is not None
            and (res_dip["threshold_abs_err"] or 1.0) < 1e-5
            and res_dip["net_signal_plus_interference_events_at_excl"] < 0.0
        )
        if not gate_passed:
            raise RuntimeError("Candidate B v2-B synthetic HistFactory verification gate FAILED!")

        synthetic_report = {
            "synthetic_gate_passed": gate_passed,
            "constructive_dispersive_case": res_pos,
            "destructive_net_deficit_case": res_dip,
        }

    archives = inspect_external_archives(raw_dir, prereg)
    n_present = sum(1 for a in archives if a["present_locally"])
    live_eval = evaluate_live_external_archives(raw_dir, v1_prereg) if n_present > 0 else None

    payload = {
        "schema_version": "1.1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": (
            "preregistered_blinded_v2b_harness_and_synthetic_histfactory_verification"
            if n_present == 0
            else "preregistered_v2b_external_hepdata_tier2_tier3_bound_not_confirmation"
        ),
        "preregistration_id": prereg["preregistration_id"],
        "preregistration_sha256": FROZEN_PREREG_SHA256,
        "parent_v1_preregistration_sha256": V1_PREREG_SHA256,
        "parent_v2a_preregistration_sha256": V2A_PREREG_SHA256,
        "sealed_outcomes_sha256": SEALED_SHA256,
        "sealed_file_opened": False,
        "network_hepdata_requests_made": 0,
        "candidate_confirmed": False,
        "sm_limit_note": "At mu4 = 0, Candidate B reduces identically to the Standard Model; agreement yields upper bounds on mu4, never confirmation.",
        "external_archives_present_count": n_present,
        "external_archives_total_targets": len(archives),
        "external_archives_status": (
            "awaiting_manual_browser_hepdata_archives"
            if n_present == 0
            else f"{n_present}_new_archives_ingested_plus_ins3161000_confirmed_v1"
        ),
        "external_archives": archives,
        "synthetic_histfactory_verification": synthetic_report,
        "live_external_hepdata_evaluation": live_eval,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output_path} (sha256={sha256_file_stream(output_path)})")
    if synthetic_report is not None:
        print(
            f"Synthetic HistFactory gate PASSED | constructive mu4_excl={synthetic_report['constructive_dispersive_case']['mu4_excl_95cl_GeV']:.3f} GeV | "
            f"destructive-dip mu4_excl={synthetic_report['destructive_net_deficit_case']['mu4_excl_95cl_GeV']:.3f} GeV "
            f"(net events={synthetic_report['destructive_net_deficit_case']['net_signal_plus_interference_events_at_excl']:.2f})"
        )
    print(f"External archives status: {payload['external_archives_status']}")
    if live_eval and live_eval.get("evaluated"):
        kb = live_eval["per_record_single_h0_kappa_bounds"]
        for k_name, k_info in kb.items():
            print(f"  [{k_name}] kappa_lo_95cl = {k_info.get('kappa_lo_95cl')}")
        def _f(val: float | None) -> str:
            return f"{val:.2f}" if isinstance(val, (int, float)) else "—"

        for row in live_eval["grid_points"]:
            b = row["v2b_individual_record_bounds_95cl_GeV"]
            p = row["prior_bounds_GeV"]
            print(
                f"  R^-1={row['inverse_radius_GeV']:5.0f} m5={row['m5_GeV']:5.0f} | "
                f"v1_rate={_f(p['v1_atlas_onshell_rate_mu4_max_GeV'])} | "
                f"v2a_ZZ_core={_f(p['v2a_box_cms_hig_24_002_core_mu4_excl_GeV'])} | "
                f"HH_2d={_f(b['ins3124422_atlas_cms_hh_kl_k2v_tier2'])} | "
                f"CMS_off={_f(b['ins3183548_cms_offshell_zz_ww_tier2'])} | "
                f"ATL_NSBI={_f(b['hepdata_156805_atlas_nsbi_offshell_zz_tier2'])} | "
                f"tt_T2={_f(b['ins2942928_cms_heavy_ttbar_gAtt0_tier2'])} | "
                f"tt_T3={_f(b['ins2942928_cms_heavy_ttbar_withetat_tier3'])}"
            )
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW_DIR)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--synthetic-self-test",
        action="store_true",
        default=True,
        help="Run mandatory synthetic HistFactory Poisson profile-likelihood verification gate.",
    )
    args = parser.parse_args(argv)
    run_v2b_harness(
        raw_dir=args.raw_dir,
        output_path=args.output,
        run_synthetic=bool(args.synthetic_self_test),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
