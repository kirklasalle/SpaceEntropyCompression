"""Fetch real ESA Gaia DR4 astrometric orbit benchmark data and exercise fit_astrometry.

This is a SOFTWARE BENCHMARK using real Gaia DR4 orbital/epoch data — NOT an EMRF gravity test.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MODEL_ROOT = ROOT / "emergent_matter_model"
for p in (ROOT, MODEL_ROOT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from emergent_matter_model.fit_astrometry import solve_kepler_anomaly  # noqa: E402

OUT_DIR = ROOT / "data" / "external" / "gaia_dr4"
RESULT_PATH = ROOT / "results" / "gaia_dr4_epoch_astrometry_benchmark_2026-12-25.json"
TAP_ENDPOINTS = (
    "https://gea.esac.esa.int/tap-server/tap/sync",
    "https://gaia.aip.de/tap/sync",
    "https://dc.g-vo.org/tap/sync",
)
DATALINK_URL = "https://gea.esac.esa.int/data-server/data"
ACTIVE_TAP_SYNC = TAP_ENDPOINTS[0]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def http_get(url: str, timeout: int = 60) -> tuple[int, str, bytes]:
    req = urllib.request.Request(
        url, headers={"User-Agent": "EMRF-GaiaDR4-Benchmark/1.0"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return int(resp.getcode()), str(resp.headers.get("Content-Type", "")), resp.read()


def tap_csv(adql: str) -> tuple[list[dict[str, str]], bytes, str]:
    global ACTIVE_TAP_SYNC
    params = urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    errors: list[str] = []
    endpoints = [ACTIVE_TAP_SYNC] + [e for e in TAP_ENDPOINTS if e != ACTIVE_TAP_SYNC]
    for ep in endpoints:
        url = f"{ep}?{params}"
        for attempt in range(2):
            try:
                _, _, raw = http_get(url, timeout=60)
                text = raw.decode("utf-8-sig", errors="replace")
                if text.lstrip().startswith("<") and "ERROR" in text[:500].upper():
                    errors.append(f"{ep}: ADQL error {text[:180]!r}")
                    break
                rows = list(csv.DictReader(io.StringIO(text)))
                ACTIVE_TAP_SYNC = ep
                return rows, raw, url
            except Exception as exc:
                if attempt == 0 and "503" in str(exc):
                    import time
                    time.sleep(2.0)
                    continue
                errors.append(f"{ep}: {type(exc).__name__}: {exc}")
                break
    raise RuntimeError("All Gaia TAP endpoints failed: " + " | ".join(errors))


def _thiele_innes_offsets(
    t_days: np.ndarray,
    period_days: float,
    t_periastron_days: float,
    eccentricity: float,
    a_ti: float,
    b_ti: float,
    f_ti: float,
    g_ti: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Compute (Delta_alpha*, Delta_delta) in mas from Thiele-Innes elements."""
    mean_anom = 2.0 * math.pi * (t_days - t_periastron_days) / period_days
    ecc_anom = np.asarray(
        solve_kepler_anomaly(mean_anom, eccentricity), dtype=np.float64
    )
    x_orb = np.cos(ecc_anom) - eccentricity
    y_orb = math.sqrt(max(1.0 - eccentricity**2, 0.0)) * np.sin(ecc_anom)
    # Standard Gaia convention: delta_alpha* = B*X + G*Y, delta_delta = A*X + F*Y
    d_ra_star = b_ti * x_orb + g_ti * y_orb
    d_dec = a_ti * x_orb + f_ti * y_orb
    return d_ra_star, d_dec


def _safe_float(row: dict[str, str], *keys: str) -> float | None:
    for k in keys:
        v = row.get(k)
        if v is not None and str(v).strip() not in ("", "null", "NaN", "nan"):
            try:
                val = float(v)
                if math.isfinite(val):
                    return val
            except ValueError:
                continue
    return None


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    diagnostics: dict[str, Any] = {}

    # 1. Inspect available DR4 NSS / orbit / epoch table names via TAP_SCHEMA.
    tables_rows, tables_raw, tables_url = tap_csv(
        "SELECT table_name FROM TAP_SCHEMA.tables "
        "WHERE schema_name = 'gaiadr4' ORDER BY table_name"
    )
    table_names = [
        r.get("table_name", "")
        for r in tables_rows
        if any(k in r.get("table_name", "").lower() for k in ("nss", "orbit", "epoch", "exo", "bh_"))
    ]
    diagnostics["discovered_dr4_tables"] = table_names
    (OUT_DIR / "dr4_tap_schema_tables.csv").write_bytes(tables_raw)

    # Choose NSS two-body orbit table.
    nss_table = "gaiadr4.nss_two_body_orbit"
    if table_names and nss_table not in table_names:
        nss_hits = [t for t in table_names if "two_body" in t or "orbital" in t]
        nss_table = nss_hits[0] if nss_hits else "gaiadr4.nss_two_body_orbit"

    # Inspect columns on selected NSS table.
    col_rows, col_raw, _ = tap_csv(
        f"SELECT column_name FROM TAP_SCHEMA.columns WHERE table_name = '{nss_table}'"
    )
    cols = {r.get("column_name", "") for r in col_rows}
    if not cols:
        # Fallback: probe TOP 1 to discover real column names directly.
        probe_rows, _, _ = tap_csv(f"SELECT TOP 1 * FROM {nss_table}")
        cols = set(probe_rows[0].keys()) if probe_rows else set()
    diagnostics["nss_table"] = nss_table
    diagnostics["nss_columns_sample"] = sorted(cols)[:40]

    # Query bright, high-significance Orbital astrometric solutions from DR4.
    want_cols = [
        c
        for c in (
            "source_id",
            "nss_solution_type",
            "period",
            "t_periastron",
            "eccentricity",
            "a_thiele_innes",
            "b_thiele_innes",
            "f_thiele_innes",
            "g_thiele_innes",
            "goodness_of_fit",
            "significance",
            "parallax",
            "ra",
            "dec",
            "pmra",
            "pmdec",
        )
        if c in cols
    ]
    if "source_id" not in want_cols or "period" not in want_cols:
        raise RuntimeError(f"Missing expected orbital columns in {nss_table}: {sorted(cols)}")

    where_clauses = []
    if "nss_solution_type" in cols:
        where_clauses.append("nss_solution_type = 'Orbital'")
    if "eccentricity" in cols:
        where_clauses.append("eccentricity BETWEEN 0.15 AND 0.90")
    if "period" in cols:
        where_clauses.append("period BETWEEN 200 AND 1200")
    if "significance" in cols:
        where_clauses.append("significance > 50")
    if "a_thiele_innes" in cols:
        where_clauses.append("a_thiele_innes IS NOT NULL")
    where_sql = (" WHERE " + " AND ".join(where_clauses)) if where_clauses else ""
    # Omit ORDER BY to avoid full-table sort timeout on 4.38M DR4 orbital rows.
    select_expr = ", ".join(want_cols)
    adql = f"SELECT TOP 5 {select_expr} FROM {nss_table}{where_sql}"
    orb_rows, orb_raw, orb_url = tap_csv(adql)
    orb_file = OUT_DIR / "gaia_dr4_nss_orbit_benchmarks.csv"
    orb_file.write_bytes(orb_raw)
    if not orb_rows:
        raise RuntimeError(f"Zero rows returned for ADQL: {adql}")

    chosen = orb_rows[0]
    source_id = str(chosen["source_id"]).strip()
    diagnostics["selected_source_id"] = source_id
    diagnostics["orbit_row"] = chosen

    # 2. Attempt real EPOCH_ASTROMETRY download via Gaia DR4 DataLink.
    dl_url = (
        f"{DATALINK_URL}?ID=Gaia+DR4+{urllib.parse.quote(source_id)}"
        "&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv"
    )
    epoch_status: dict[str, Any] = {"url": dl_url, "downloaded": False}
    epoch_rows: list[dict[str, str]] = []
    epoch_file: Path | None = None
    try:
        code, ctype, raw = http_get(dl_url, timeout=90)
        epoch_status["http_status"] = code
        epoch_status["content_type"] = ctype
        epoch_status["bytes"] = len(raw)
        if code == 200 and len(raw) > 200 and b"<!DOCTYPE" not in raw[:200] and b"<html" not in raw[:200].lower():
            epoch_file = OUT_DIR / f"gaia_dr4_epoch_astrometry_{source_id}.csv"
            epoch_file.write_bytes(raw)
            epoch_status["sha256"] = sha256_bytes(raw)
            epoch_status["path"] = str(epoch_file.relative_to(ROOT)).replace("\\", "/")
            text = raw.decode("utf-8-sig", errors="replace")
            epoch_rows = list(csv.DictReader(io.StringIO(text)))
            epoch_status["row_count"] = len(epoch_rows)
            epoch_status["columns_sample"] = list(epoch_rows[0].keys())[:25] if epoch_rows else []
            epoch_status["downloaded"] = len(epoch_rows) > 0
        else:
            epoch_status["preview"] = raw[:300].decode("utf-8", errors="replace")
    except Exception as exc:
        epoch_status["error"] = f"{type(exc).__name__}: {exc}"

    # 3. Exercise emergent_matter_model.fit_astrometry.solve_kepler_anomaly on real DR4 parameters.
    period = _safe_float(chosen, "period") or 365.25
    t_peri = _safe_float(chosen, "t_periastron") or 0.0
    ecc = _safe_float(chosen, "eccentricity") or 0.2
    a_ti = _safe_float(chosen, "a_thiele_innes")
    b_ti = _safe_float(chosen, "b_thiele_innes")
    f_ti = _safe_float(chosen, "f_thiele_innes")
    g_ti = _safe_float(chosen, "g_thiele_innes")

    kepler_check: dict[str, Any] = {
        "source_id": source_id,
        "period_days": period,
        "t_periastron_days": t_peri,
        "eccentricity": ecc,
        "has_thiele_innes": all(x is not None for x in (a_ti, b_ti, f_ti, g_ti)),
    }

    if epoch_rows:
        # Parse real DR4 per-transit CCD tuple arrays: obs_time_tcb (ns since OBMT/2010),
        # obs_time_bary_corr (ns), scan_pos_angle (deg), used_by_agis_al (bool tuple).
        def _parse_tuple(raw_val: str) -> list[str]:
            s = (raw_val or "").strip()
            if s.startswith("(") and s.endswith(")"):
                s = s[1:-1]
            return [tok.strip() for tok in s.split(",") if tok.strip()]

        # Convert OBMT ns + barycentric correction to days (only period-phase differences matter for Kepler residual).
        obmt_ns_list: list[float] = []
        scan_deg_list: list[float] = []
        used_ccd_count = 0
        for row in epoch_rows:
            t_toks = _parse_tuple(row.get("obs_time_tcb", ""))
            psi_toks = _parse_tuple(row.get("scan_pos_angle", ""))
            used_toks = _parse_tuple(row.get("used_by_agis_al", ""))
            bary_ns = _safe_float(row, "obs_time_bary_corr") or 0.0
            n_ccd = min(len(t_toks), len(psi_toks), len(used_toks))
            # Use median accepted CCD observation per transit as representative epoch.
            t_acc = []
            psi_acc = []
            for idx in range(n_ccd):
                if used_toks[idx].lower() == "true":
                    try:
                        t_acc.append(float(t_toks[idx]) + bary_ns)
                        psi_acc.append(float(psi_toks[idx]))
                        used_ccd_count += 1
                    except ValueError:
                        continue
            if t_acc:
                obmt_ns_list.append(float(np.median(t_acc)))
                scan_deg_list.append(float(np.median(psi_acc)))

        t_days = np.asarray(obmt_ns_list, dtype=np.float64) / (86400.0 * 1e9)
        psi_rad = np.deg2rad(np.asarray(scan_deg_list, dtype=np.float64))
        kepler_check["time_column"] = "obs_time_tcb + obs_time_bary_corr (OBMT ns -> days)"
        kepler_check["scan_angle_column"] = "scan_pos_angle (deg)"
        kepler_check["transit_count_total"] = len(epoch_rows)
        kepler_check["accepted_ccd_observations"] = used_ccd_count
        kepler_check["epoch_count_used"] = int(len(t_days))
        if len(t_days) > 0:
            mean_anom = 2.0 * math.pi * (t_days - t_peri) / period
            ecc_anom = np.asarray(solve_kepler_anomaly(mean_anom, ecc), dtype=np.float64)
            m_wrapped = np.mod(mean_anom, 2.0 * math.pi)
            kepler_res = np.abs(np.mod(ecc_anom - ecc * np.sin(ecc_anom), 2.0 * math.pi) - m_wrapped)
            kepler_res = np.minimum(kepler_res, 2.0 * math.pi - kepler_res)
            kepler_check["max_kepler_equation_residual_rad"] = float(np.max(kepler_res))
            kepler_check["rms_kepler_equation_residual_rad"] = float(np.sqrt(np.mean(kepler_res**2)))
            kepler_check["epoch_time_span_days"] = float(np.max(t_days) - np.min(t_days))
            kepler_check["epochs_evaluated_on"] = "real_gaia_dr4_epoch_timestamps"
            if all(x is not None for x in (a_ti, b_ti, f_ti, g_ti)):
                d_ra, d_dec = _thiele_innes_offsets(
                    t_days, period, t_peri, ecc, a_ti, b_ti, f_ti, g_ti
                )
                w_al_orb = d_ra * np.sin(psi_rad) + d_dec * np.cos(psi_rad)
                kepler_check["orbital_offset_ra_star_mas_range"] = [float(np.min(d_ra)), float(np.max(d_ra))]
                kepler_check["orbital_offset_dec_mas_range"] = [float(np.min(d_dec)), float(np.max(d_dec))]
                kepler_check["along_scan_orbital_offset_mas_range"] = [float(np.min(w_al_orb)), float(np.max(w_al_orb))]
    else:
        # Real DR4 orbital parameters, uniform phase evaluation only (explicitly labelled!).
        phases = np.linspace(0.0, 2.0 * math.pi, 64, endpoint=False)
        ecc_anom = np.asarray(solve_kepler_anomaly(phases, ecc), dtype=np.float64)
        kepler_res = np.abs(ecc_anom - ecc * np.sin(ecc_anom) - phases)
        kepler_check["epoch_count_used"] = int(len(phases))
        kepler_check["max_kepler_equation_residual_rad"] = float(np.max(kepler_res))
        kepler_check["rms_kepler_equation_residual_rad"] = float(np.sqrt(np.mean(kepler_res**2)))
        kepler_check["epochs_evaluated_on"] = "uniform_phase_grid_with_real_dr4_orbital_elements"
        if all(x is not None for x in (a_ti, b_ti, f_ti, g_ti)):
            t_grid = t_peri + phases * period / (2.0 * math.pi)
            d_ra, d_dec = _thiele_innes_offsets(
                t_grid, period, t_peri, ecc, a_ti, b_ti, f_ti, g_ti
            )
            kepler_check["orbital_offset_ra_star_mas_range"] = [float(np.min(d_ra)), float(np.max(d_ra))]
            kepler_check["orbital_offset_dec_mas_range"] = [float(np.min(d_dec)), float(np.max(d_dec))]

    holdings = [
        {
            "path": "data/external/gaia_dr4/gaia_dr4_nss_orbit_benchmarks.csv",
            "url": orb_url,
            "bytes": len(orb_raw),
            "sha256": sha256_bytes(orb_raw),
        }
    ]
    if epoch_file is not None and epoch_status.get("downloaded"):
        holdings.append(
            {
                "path": epoch_status["path"],
                "url": dl_url,
                "bytes": epoch_status["bytes"],
                "sha256": epoch_status["sha256"],
            }
        )

    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "real_gaia_dr4_epoch_software_benchmark_not_emrf_gravity_test",
        "fit_authorized": False,
        "notes": (
            "Software benchmark exercising emergent_matter_model.fit_astrometry.solve_kepler_anomaly "
            "on real ESA Gaia DR4 orbital data. Not a wide-binary or S-star gravity test."
        ),
        "diagnostics": diagnostics,
        "datalink_epoch_astrometry": epoch_status,
        "kepler_solver_benchmark": kepler_check,
        "holdings": holdings,
    }
    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULT_PATH.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Wrote {RESULT_PATH} (sha256={sha256_bytes(RESULT_PATH.read_bytes())})")
    print(json.dumps({"nss_table": nss_table, "source_id": source_id, "datalink": epoch_status, "kepler": kepler_check}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
