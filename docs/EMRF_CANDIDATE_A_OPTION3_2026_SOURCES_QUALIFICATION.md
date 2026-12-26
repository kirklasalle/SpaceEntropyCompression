# Candidate A Option 3: 2025–2026 Source Qualification & Draft Amendment 2 Check

**Date:** 2026-12-25  
**Status:** Preparation and model-only validation only. **No observational fit is authorized (`fit_authorized: false`).**  
**Evidence class:** `literature_qualification_and_model_only_check` (not an empirical verdict on Candidate A).

---

## 1. Purpose

Candidate A Option 3 (`knowledgebase/candidate_a_option3_reconstruction_protocol.json`, SHA-256 `cd9687dd…16270518`) remains blocked by four source-reconstruction issues identified in the November 4–5, 2026 audits:

- **(a)** Incomplete stellar + HI + H2 surface-density profiles across the 11 Leroy (2008) / SPARC primary overlaps (0/11 complete; 265 missing H2 rows, 13 missing HI rows; `NGC 7793` excluded for lacking CO).
- **(b)** Non-decaying outer HI/stellar log-slopes causing 11/20 `outer_exponential_tails` sensitivity failures under frozen v1.
- **(c)** Negative Abel-inverted 3-D spherical bulge densities in 8 galaxies (`IC2574`, `NGC2403`, `NGC2841`, `NGC2976`, `NGC3198`, `NGC3521`, `NGC5055`, `NGC6946`).
- **(d)** Reliance on fixed MW gas thicknesses (Marasco et al. 2017) and Bershady (2010) flattening without 2025–2026 DM-halo-free external checks.

This note qualifies the highest-impact 2025–2026 sources from [`NEW_FINDINGS_CATALOG_2026-12-25.md`](../knowledgebase/library/new_findings/NEW_FINDINGS_CATALOG_2026-12-25.md) against all 11 Leroy/SPARC galaxies and records the model-only Draft Amendment 2 verification.

---

## 2. Overlap Matrix: 11 Leroy/SPARC Galaxies vs. 2025–2026 Releases

| Galaxy | Leroy/SPARC status | `GAL-001` MHONGOOSE (deep HI) | `GAL-002` FEASTS+MHONGOOSE (HI CDDF) | `GAL-004` Metal-THINGS (`alpha_CO(r)`) | `GAL-005` PHANGS (mass/gas height) | Raw v1 bulge fails? |
|---|---|---|---|---|---|---|
| `DDO154` | Primary (H2 global limit) | Listed in Flynn v1.3 context | — | — | — | No |
| `IC2574` | Primary (H2 global limit) | **Unconfirmed** | **Unconfirmed** | — | — | **Yes** |
| `NGC2403` | Primary (no CO map) | — | — | **Confirmed** (`250–550 pc` `alpha_CO(r)`) | — | **Yes** |
| `NGC2841` | Primary (CO profile) | — | **Confirmed** | — | — | **Yes** |
| `NGC2976` | Primary (no CO map) | — | — | **Confirmed** (`250–550 pc` `alpha_CO(r)`) | — | **Yes** |
| `NGC3198` | Primary (CO profile) | — | **Confirmed** | — | — | **Yes** |
| `NGC3521` | Primary (CO profile) | — | **Confirmed** | — | **Confirmed** *(uses DM halo!)* | **Yes** |
| `NGC5055` | Primary (CO profile) | — | **Confirmed** | — | — | **Yes** |
| `NGC6946` | Primary (CO profile) | **Unconfirmed** | **Unconfirmed** | — | — | **Yes** |
| `NGC7331` | Primary (CO profile) | — | **Confirmed** | — | — | No |
| `NGC7793` | Excluded (no CO info) | **Confirmed** (vs THINGS) | — | — | — | N/A |

**Remaining gaps:**
- `NGC6946` and `IC2574` remain unconfirmed in 2025–2026 deep HI releases.
- `BIG-SPARC` (~4,000 galaxies) is **not** confirmed publicly released as of 2026-12-25.
- Public tabular profile downloads for `GAL-001`, `GAL-002`, `GAL-004`, and `GAL-005` are pending journal machine-readable table releases (currently accessible via arXiv PDF/HTML).

---

## 3. Cross-Cutting Architectural & Vertical-Prior Sources

| Catalogue ID | Source | Blocker addressed | Circularity / usage note |
|---|---|---|---|
| `GAL-006` | ALMA NGC 4565 vertical CO (`arXiv:2604.14136`, HWHM `79.1 ± 1.6 pc`) | **(d)** H2 scale height | **DM-halo-free** geometric measurement; tested as Check C in the Draft Amendment 2 validator. |
| `GAL-007` | MaNGA DynPop DR17 v2 (Zenodo `17518315`, `15742825`, MGE Paper VII) | **(c)** 3-D bulge density | Multi-Gaussian Expansion (MGE) guarantees **strictly positive 3-D stellar densities** without Abel inversion; blueprint for a future non-Abel Option-3 source protocol. |
| `GAL-008` | S4G 46 edge-on scale heights (`arXiv:2410.09762`) | **(d)** Stellar `h_z` | **DM-halo-free** 3.6 μm geometric prior. |
| `GAL-009` | S4G 133 edge-on flattening `c/a` (`arXiv:2409.06768`) | **(d)** Stellar flattening `q` | **DM-halo-free** cross-check against Bershady et al. (2010). |
| `GAL-005` | PHANGS 17-galaxy mass models (`arXiv:2506.22381`) | **(a), (d)** | Quantifies 30–40% `H_gas` sensitivity to 3× changes in `H_*`, **but fits a DM halo in the vertical potential** — cannot be used directly as a DM-free Option-3 prior. |

---

## 4. Draft Amendment 2 Model-Only Validation (`2026-12-25`)

Executed via `tools/validate_candidate_a_option3_amendment2_draft.py` (no observed SPARC velocities parsed; opt-in flags default `False` so frozen v1 and Amendment 1 behavior is unchanged). Output persisted to `results/candidate_a_option3_amendment2_draft_check_2026-12-25.json`.

- **Check A — Outer-tail half-ring truncation (`truncate_nondecaying_outer_tails=True`):** Confirms the exact **11/20** strict v1 failures and verifies **20/20** construct cleanly and pass V1 projection (`< 1e-3`). Empirical rationale: `GAL-001` (MHONGOOSE) finds no unambiguous sharp outer HI truncation in stacked late-type profiles, supporting explicit finite-support truncation over unnormalizable positive-slope exponential extrapolation.
- **Check B — PAVA spherical-bulge regularization (`regularize_bulge=True`):** Confirms all **8** previously negative galaxies under raw Abel inversion and verifies **20/20** regularized sources satisfy `min(rho_bulge) >= 0`, monotonic non-increasing `Sigma_bulge(r)`, and closed-form spherical projection V1 (`< 1e-3`).
- **Check C — DM-free `GAL-006` CO scale-height sensitivity (`HWHM = 79.1 pc` vs. `64.0 pc`):** Model-only V1 projection passes **20/20** and quantifies the midplane baryonic density shift for future physicist review.

---

## 5. Required Decision Before Any Fit

1. PI review and formal sign-off (or rejection) of Draft Amendment 2 (`knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json`) — or a new v2 protocol adopting MGE (`GAL-007`).
2. Pin machine-readable tables for `GAL-001`, `GAL-002`, `GAL-004` once published by the respective journals.
3. Keep `fit_authorized: false` until a signed protocol freezes the regularized source rules and full V1–V5 + GPU/CPU gates pass on the approved version.
