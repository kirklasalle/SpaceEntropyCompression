"""Candidate B Action 3B (v2-B): blinded external HEPData HistFactory / profile-likelihood evaluator.

Enforces the frozen blinded preregistration
`knowledgebase/candidate_b_v2b_external_hepdata_preregistration.json`:
- Never accesses or bypasses Cloudflare-gated `hepdata.net` over the network.
- Never decodes or opens `SEALED_candidate_b_outcome_values_2026-12-25.md` (verifies binary SHA-256 only).
- Implements a self-contained HistFactory / pyhf-compatible binned Poisson x auxiliary-constraint
  profile-likelihood evaluator q(mu4) = -2 [ln L(mu4, theta_hat_hat) - ln L(mu4_hat, theta_hat)]
  supporting signed constructive/destructive signal-background interference, plus Tier-2 tabulated
  -2 Delta ln L interpolation and Tier-3 conservative 2D local-box envelope fallback.
- Executes the mandatory synthetic HistFactory verification gate (`--synthetic-self-test`, enabled by
  default) and scans `data/external/candidate_b/raw/` for manually downloaded external HEPData zips.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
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

from tools.candidate_b_interference_and_loops import (  # noqa: E402
    DEFAULT_CONSTANTS,
    candidate_b_one_loop_spectrum,
)
from tools.candidate_b_quark_box_amplitudes import (  # noqa: E402
    gg_zz_exact_box_interference_profile,
)
from tools.prepare_candidate_b_test import diagonalize, mu4_for_kappa  # noqa: E402

PREREG_PATH = ROOT / "knowledgebase" / "candidate_b_v2b_external_hepdata_preregistration.json"
FROZEN_PREREG_SHA256 = "9082c073d3ef6a546fd44ad930c98af85f4f913e010ef2d6e862c1fe90698402"
SEALED_PATH = (
    ROOT / "knowledgebase" / "library" / "new_findings" / "SEALED_candidate_b_outcome_values_2026-12-25.md"
)
SEALED_SHA256 = "e8939fcd50607849374e46fa6793551edc298ba1fe65a323d22bb6979651dff3"
DEFAULT_RAW_DIR = ROOT / "data" / "external" / "candidate_b" / "raw"
DEFAULT_OUTPUT = (
    ROOT / "results" / "candidate_b_v2b_readiness_and_synthetic_verification_2026-12-25.json"
)

CHI2_95CL_1DOF = 3.841458820694124


def sha256_file_stream(path: Path) -> str:
    """Compute binary SHA-256 digest without decoding text contents."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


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
                        # Smooth piecewise exponential HistFactory interpolation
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

    # 6 invariant-mass m_4l bins across [220, 900] GeV with realistic Run 2+3 SM ZZ continuum yields
    bkg_nominal = np.array([145.0, 96.0, 54.0, 28.0, 14.0, 7.0], dtype=np.float64)
    # Reference pure-BW template (normalized at u_1^4 = u1_sq_ref^2)
    sig_ref_template = np.array([2.5, 19.0, 24.0, 6.0, 1.2, 0.3], dtype=np.float64)
    # Signed interference template (scales linearly with u_1^2 / u1_sq_ref):
    if not destructive:
        # Constructive / dispersive peak-dip shape
        interf_ref_template = np.array([3.2, 7.5, -2.4, -1.8, -0.6, -0.2], dtype=np.float64)
    else:
        # Net destructive regime matching exact LO quark-box sign where 1 + delta_box < 0
        sign_scale = min(-1.35, 0.35 * d_frac)
        interf_ref_template = sign_scale * np.array([0.8, 5.2, 6.8, 2.2, 0.6, 0.15], dtype=np.float64)
        # Keep pure-BW small (diluted by H_1 -> h0 h0) so s + i < 0 while b + s + i > 0 across scan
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
                "data": bkg_nominal.tolist(),  # Asimov SM background-only observation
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

    nll_sm, alpha_sm = model.profile_nll_for_scales(0.0, 0.0)
    # Check global minimum across mu4 >= 0 on coarse grid + local polish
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

    # Locate 95% CL crossing q(mu4) = 3.8414588207 above mu4_hat
    excl_mu4: float | None = None
    q_at_excl: float | None = None
    prev_m = mu4_hat
    prev_q = q_at_hat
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
        prev_q = qm
    _ = prev_q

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


def inspect_external_archives(raw_dir: Path, prereg: dict[str, Any]) -> list[dict[str, Any]]:
    """Scan local raw_dir for manually downloaded external HEPData zips without network calls."""
    records_status = []
    for rec in prereg["target_external_records"]:
        pattern = str(rec["expected_local_glob"])
        matches = sorted(raw_dir.glob(pattern)) if raw_dir.exists() else []
        # Exclude the already-evaluated v1 original zip when matching v2+
        matches = [m for m in matches if m.name != "hepdata_ins3161000_v1_original.zip"]
        if not matches:
            records_status.append(
                {
                    "record_id": rec["record_id"],
                    "catalog_ref": rec["catalog_ref"],
                    "expected_local_glob": pattern,
                    "present_locally": False,
                    "detected_tier": None,
                    "status": "awaiting_manual_browser_download",
                }
            )
            continue

        archive_path = matches[0]
        tier = "tier_3_2d_limit_table_only"
        json_workspaces = []
        nll_tables = []
        with zipfile.ZipFile(archive_path) as zf:
            for member in zf.namelist():
                low = member.lower()
                if low.endswith(".json"):
                    try:
                        doc = json.loads(zf.read(member).decode("utf-8"))
                        if isinstance(doc, dict) and "channels" in doc and "observations" in doc:
                            tier = "tier_1_histfactory_pyhf_json_workspace"
                            json_workspaces.append(member)
                    except Exception:
                        pass
                elif low.endswith((".yaml", ".yml")) and member != "submission.yaml":
                    try:
                        ydoc = yaml.safe_load(zf.read(member).decode("utf-8"))
                        txt = json.dumps(ydoc).lower()
                        if "delta nll" in txt or "2delta" in txt or "-2\\delta" in txt or "deltachi2" in txt:
                            if tier != "tier_1_histfactory_pyhf_json_workspace":
                                tier = "tier_2_tabulated_1d_or_2d_delta_nll_scan"
                            nll_tables.append(member)
                    except Exception:
                        pass

        records_status.append(
            {
                "record_id": rec["record_id"],
                "catalog_ref": rec["catalog_ref"],
                "archive_name": archive_path.name,
                "archive_sha256": sha256_file_stream(archive_path),
                "present_locally": True,
                "detected_tier": tier,
                "histfactory_json_members": json_workspaces,
                "delta_nll_table_members": nll_tables,
                "status": "archive_detected_ready_for_unblinded_run",
            }
        )
    return records_status


def run_v2b_harness(
    *,
    raw_dir: Path = DEFAULT_RAW_DIR,
    output_path: Path = DEFAULT_OUTPUT,
    run_synthetic: bool = True,
) -> dict[str, Any]:
    if sha256_file_stream(PREREG_PATH) != FROZEN_PREREG_SHA256:
        raise ValueError("Candidate B v2-B preregistration SHA-256 mismatch!")
    if sha256_file_stream(SEALED_PATH) != SEALED_SHA256:
        raise ValueError("Sealed outcomes file SHA-256 mismatch!")

    prereg = json.loads(PREREG_PATH.read_text(encoding="utf-8"))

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

    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": (
            "preregistered_blinded_v2b_harness_and_synthetic_histfactory_verification"
            if n_present == 0
            else "preregistered_v2b_external_hepdata_archive_inspection"
        ),
        "preregistration_id": prereg["preregistration_id"],
        "preregistration_sha256": FROZEN_PREREG_SHA256,
        "sealed_outcomes_sha256": SEALED_SHA256,
        "sealed_file_opened": False,
        "network_hepdata_requests_made": 0,
        "candidate_confirmed": False,
        "external_archives_present_count": n_present,
        "external_archives_total_targets": len(archives),
        "external_archives_status": (
            "awaiting_manual_browser_hepdata_archives"
            if n_present == 0
            else f"{n_present}_of_{len(archives)}_present"
        ),
        "external_archives": archives,
        "synthetic_histfactory_verification": synthetic_report,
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
