"""Blinded metadata & structural readiness audit for Candidate B (2025-2026 targets).

STRICT BLINDING:
- Never reads knowledgebase/library/new_findings/SEALED_candidate_b_outcome_values_2026-12-25.md
- Never reads dependent_variables from any HEPData YAML table (limits/values/yields)
- Never attempts to bypass Cloudflare/anti-bot checks on hepdata.net
Uses only structural headers of the already-pinned local CMS-HIG-24-002 zip and open
DataCite / INSPIRE-HEP metadata REST APIs.
"""

from __future__ import annotations

import hashlib
import json
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
LOCAL_CMS_ZIP = (
    ROOT / "data" / "external" / "candidate_b" / "raw" / "hepdata_ins3161000_v1_original.zip"
)
OUTPUT = ROOT / "results" / "candidate_b_blinded_data_readiness_2026-12-25.json"

DATACITE_DOIS = [
    ("PART-014", "CMS-HIG-24-002 heavy scalar X->ZZ->4l", "10.17182/hepdata.172455"),
    ("PART-007", "CMS off-shell Higgs ZZ+WW width & compositeness", "10.17182/hepdata.181167"),
    ("PART-011_CMS", "CMS Run 2 HH combination", "10.17182/hepdata.165282"),
    ("PART-004", "ATLAS off-shell H*->ZZ->4l (NSBI)", "10.17182/hepdata.156805"),
]

INSPIRE_QUERIES = [
    ("PART-014", "CMS-HIG-24-002", "arxiv:2605.26462"),
    ("PART-007", "CMS off-shell ZZ+WW (HIG-25-003)", "arxiv:2607.23352"),
    ("PART-001", "ATLAS full Run 2 Higgs combo (HIGP-2025-16)", "arxiv:2608.07332"),
    ("PART-011", "ATLAS+CMS Run 2 HH combo (HIGP-2025-18)", "arxiv:2602.23991"),
    ("PART-008", "ATLAS Run 2+3 H->mumu (HIGP-2025-20)", "arxiv:2612.11444"),
    ("PART-021", "CMS heavy scalar->ttbar (HIG-22-013)", "arxiv:2507.05119"),
]


def _get_json(url: str, timeout: int = 30) -> dict[str, Any]:
    req = urllib.request.Request(
        url, headers={"User-Agent": "EMRF-Blinded-Metadata-Audit/1.0"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inspect_local_cms_zip_blinded(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"present": False, "path": str(path)}
    with zipfile.ZipFile(path) as zf:
        names = sorted(zf.namelist())
        workspace_like = [
            n
            for n in names
            if n.lower().endswith((".json", ".tar", ".tgz", ".gz", ".root"))
            or any(tok in n.lower() for tok in ("pyhf", "histfactory", "workspace", "likelihood"))
        ]
        # Read ONLY submission.yaml metadata (names, descriptions, keywords — no numeric limits).
        tables_meta: list[dict[str, Any]] = []
        if "submission.yaml" in names:
            sub_docs = list(yaml.safe_load_all(zf.read("submission.yaml").decode("utf-8")))
            for doc in sub_docs:
                if not isinstance(doc, dict) or "name" not in doc:
                    continue
                tables_meta.append(
                    {
                        "name": doc.get("name"),
                        "data_file": doc.get("data_file"),
                        "description": str(doc.get("description") or "")[:240],
                    }
                )
        # Read ONLY independent_variables of 2D tables; strictly skip dependent_variables.
        grids_2d: dict[str, Any] = {}
        for tbl in ("Limits_2D_ggH.yaml", "Limits_2D_VBFH.yaml"):
            if tbl not in names:
                continue
            parsed = yaml.safe_load(zf.read(tbl).decode("utf-8"))
            ind_vars = parsed.get("independent_variables", []) if isinstance(parsed, dict) else []
            axis_summaries = []
            for var in ind_vars:
                header = var.get("header", {})
                vals = [v.get("value") for v in var.get("values", []) if isinstance(v, dict)]
                uniq = sorted({x for x in vals if isinstance(x, (int, float))})
                axis_summaries.append(
                    {
                        "name": header.get("name"),
                        "units": header.get("units"),
                        "n_rows": len(vals),
                        "n_unique_numeric": len(uniq),
                        "min": uniq[0] if uniq else None,
                        "max": uniq[-1] if uniq else None,
                    }
                )
            grids_2d[tbl] = {
                "dependent_variables_read": False,
                "independent_variables": axis_summaries,
            }
    return {
        "present": True,
        "path": str(path.relative_to(ROOT)).replace("\\", "/"),
        "bytes": path.stat().st_size,
        "sha256": _sha256_file(path),
        "entry_count": len(names),
        "has_pyhf_or_likelihood_workspace": bool(workspace_like),
        "workspace_like_files": workspace_like,
        "tables_metadata": tables_meta,
        "grids_2d_independent_axes_only": grids_2d,
    }


def query_datacite_metadata() -> list[dict[str, Any]]:
    results = []
    for cat_id, label, doi in DATACITE_DOIS:
        url = f"https://api.datacite.org/dois/{urllib.parse.quote(doi, safe='')}"
        entry: dict[str, Any] = {
            "catalogue_id": cat_id,
            "label": label,
            "doi": doi,
            "datacite_url": url,
            "outcome_values_read": False,
        }
        try:
            doc = _get_json(url)
            attrs = doc.get("data", {}).get("attributes", {})
            titles = [t.get("title") for t in attrs.get("titles", []) if isinstance(t, dict)]
            descs = [
                str(d.get("description", ""))[:260]
                for d in attrs.get("descriptions", [])
                if isinstance(d, dict)
            ]
            rights = [r.get("rights") for r in attrs.get("rightsList", []) if isinstance(r, dict)]
            formats = attrs.get("formats", [])
            related = [
                {"relationType": r.get("relationType"), "relatedIdentifier": r.get("relatedIdentifier")}
                for r in attrs.get("relatedIdentifiers", [])
                if isinstance(r, dict)
            ]
            entry["ok"] = True
            entry["publication_year"] = attrs.get("publicationYear")
            entry["version"] = attrs.get("version")
            entry["titles"] = titles
            entry["description_mentions_likelihood"] = any(
                any(tok in d.lower() for tok in ("likelihood", "pyhf", "histfactory", "workspace", "json"))
                for d in descs
            )
            entry["rights"] = rights
            entry["formats"] = formats
            entry["hepdata_landing_url"] = attrs.get("url")
            entry["related_identifiers_count"] = len(related)
        except Exception as exc:
            entry["ok"] = False
            entry["error"] = f"{type(exc).__name__}: {exc}"
        results.append(entry)
    return results


def query_inspire_metadata() -> list[dict[str, Any]]:
    results = []
    for cat_id, label, q in INSPIRE_QUERIES:
        url = (
            "https://inspirehep.net/api/literature?q="
            + urllib.parse.quote(q)
            + "&fields=titles,arxiv_eprints,dois,texkeys,record_creation_date,earliest_date"
        )
        entry: dict[str, Any] = {
            "catalogue_id": cat_id,
            "label": label,
            "query": q,
            "outcome_values_read": False,
        }
        try:
            doc = _get_json(url)
            hits = doc.get("hits", {}).get("hits", [])
            if hits:
                h = hits[0]
                meta = h.get("metadata", {})
                entry["ok"] = True
                entry["inspire_id"] = h.get("id")
                entry["hepdata_record_url"] = f"https://www.hepdata.net/record/ins{h.get('id')}"
                entry["title"] = (meta.get("titles") or [{}])[0].get("title")
                entry["earliest_date"] = meta.get("earliest_date")
                entry["dois"] = [d.get("value") for d in meta.get("dois", []) if isinstance(d, dict)]
                entry["arxiv"] = [a.get("value") for a in meta.get("arxiv_eprints", []) if isinstance(a, dict)]
            else:
                entry["ok"] = False
                entry["error"] = "no hits"
        except Exception as exc:
            entry["ok"] = False
            entry["error"] = f"{type(exc).__name__}: {exc}"
        results.append(entry)
    return results


def main() -> int:
    payload = {
        "schema_version": "1.0.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "blinded_metadata_readiness_audit",
        "blinding_preserved": True,
        "outcome_values_read": False,
        "sealed_file_opened": False,
        "local_cms_hig_24_002_zip_audit": inspect_local_cms_zip_blinded(LOCAL_CMS_ZIP),
        "datacite_metadata": query_datacite_metadata(),
        "inspire_metadata": query_inspire_metadata(),
        "manual_browser_checklist_for_pi": [
            "Open https://www.hepdata.net/record/ins3161000 (PART-014, CMS-HIG-24-002 published JHEP 10 (2026) 006) — check if a v2 submission adds pyhf/HistFactory JSON likelihoods or interference tables beyond v1.",
            "Open https://www.hepdata.net/record/ins3183548 (PART-007, CMS off-shell ZZ+WW width & compositeness) — check 'Additional Resources' for likelihood/workspace JSON without reading limit plots.",
            "Open https://www.hepdata.net/record/ins2942928 (PART-021, CMS heavy scalar -> ttbar) — check for 2D mass-width interference scan tables / workspaces.",
            "Open https://www.hepdata.net/record/ins3124422 (PART-011, ATLAS+CMS Run 2 HH combo) — check for likelihood JSON / contour YAML.",
            "Open https://www.hepdata.net/record/156805 (PART-004, ATLAS off-shell ZZ->4l NSBI, DOI 10.17182/hepdata.156805) — DataCite metadata mentions likelihood; verify file format.",
            "Check https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2025-16/ (PART-001) and HIGP-2025-20 (PART-008) for HEPData posting status.",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} (sha256={_sha256_file(OUTPUT)})")
    print("Local CMS zip workspace files:", payload["local_cms_hig_24_002_zip_audit"].get("workspace_like_files"))
    print("Local CMS zip 2D grids:", json.dumps(payload["local_cms_hig_24_002_zip_audit"].get("grids_2d_independent_axes_only"), indent=2))
    print("DataCite OK:", sum(1 for r in payload["datacite_metadata"] if r.get("ok")), "/", len(payload["datacite_metadata"]))
    print("INSPIRE OK:", sum(1 for r in payload["inspire_metadata"] if r.get("ok")), "/", len(payload["inspire_metadata"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
