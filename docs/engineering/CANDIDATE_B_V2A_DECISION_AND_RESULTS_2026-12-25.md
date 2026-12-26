# Candidate B v2-A: Engineering Decision, SHA-256 Freeze & Results (2026-12-25)

**Decision authority:** Kirk LaSalle delegated the Candidate B v2 dataset/scope decision on 2026-12-25 (*"analyze, review, and I will accept your decision"*).  
**Evidence class:** `preregistered_2d_oneloop_limit_comparison_bound_not_confirmation`  
**Blinding preserved:** `knowledgebase/library/new_findings/SEALED_candidate_b_outcome_values_2026-12-25.md` was **never opened**. No `dependent_variables` from `Limits_2D_ggH.yaml` or `Limits_2D_VBFH.yaml` were read before freezing the preregistration SHA-256 below.

---

## 1. Engineering Decision: Split into v2-A (executed now) and v2-B (deferred)

- **v2-A (frozen & executed):** Uses already-pinned, SHA-256-verified local holdings (`hepdata_ins3161000_v1_original.zip`, DataCite `10.17182/hepdata.172455` v1), unlocking the **previously unused 809-point 2D `(m_X, Gamma_X)` observed & expected tables** (`Limits_2D_ggH.yaml`, `Limits_2D_VBFH.yaml`, `130–3000 GeV`, `Gamma_X: 0–900 GeV`), paired with smooth **one-loop SM-like partial widths** (`tools/candidate_b_interference_and_loops.py`; `Gamma_SM(125.25 GeV) = 4.303 MeV`, no ad-hoc `>1 TeV` continuity stitching) and an explicit **coherent `gg -> ZZ -> 4l` interference proxy sensitivity variant**.
- **v2-B (explicitly deferred — no Cloudflare bypass, no fabricated likelihoods):**
  - `ins3183548` (`PART-007`), `ins2942928` (`PART-021`), `ins3124422` (`PART-011`), `156805` (`PART-004`) await human browser verification/download of any `pyhf`/HistFactory likelihood workspaces.
  - ATLAS `HIGP-2025-16` (`PART-001`) and `HIGP-2025-20` (`PART-008`) await HEPData posting (checked 2026-12-25: no HEPData links posted yet).

---

## 2. Provenance & SHA-256 Freeze

| Artifact | SHA-256 |
|---|---|
| `knowledgebase/candidate_b_v2a_interference_oneloop_preregistration.json` | `de76803f38d67374c22dac1b72b3983715995871a4179289826cb25d78315383` |
| `data/external/candidate_b/raw/hepdata_ins3161000_v1_original.zip` | `9a3f9a6d59dcb35ced2fcc29dd5b5f5dc76784ca5cc11776631de3a0fbd471c6` |
| `knowledgebase/candidate_b_theory_inputs.json` | `bc2ec81ca932d9d1364c9d8f23324bf46f00f51b8e0f5ea39dab64e01f5c7833` |
| `results/candidate_b_interference_and_loops_theory_benchmark_2026-12-25.json` | `264cfb9a8bfafd48d9dd6e664365fb1ba4ac2b0cd273ef04bd3bea777084eb0a` |
| `results/candidate_b_v2a_interference_oneloop_test_2026-12-25.json` | `2c3dd1a29893e251fdf53669b76268ccf204df7b31f18b8d1ad190ec799f4608` |

---

## 3. Results Across All 12 Grid Points (`mu4_excl_min` in GeV)

`v2a_not_covered = 0` (full `[130, 3000] × [0, 900]` GeV coverage). `v2a_stronger_than_rate_bounds = 2` (down from `3` in v1 because `R^-1 = 1000, m5 = 600` softens once smooth 1-loop widths and 2D local-box envelopes replace fixed-width extrapolations).

| `R^-1` (GeV) | `m5` (GeV) | `N` | v1 Rate `mu4_max` | v1 CMS `excl` | **v2-A Primary** | Expected | Log-bilinear | Interf. proxy | Theory low | Outcome |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 10 | 150 | 299 | 1.725 | — | — | — | 3.024 | — | — | `no_exclusion_in_scan` |
| 10 | 300 | 298 | 10.316 | — | — | — | — | — | — | `no_exclusion_in_scan` |
| 10 | 600 | 293 | 32.617 | — | — | — | — | — | — | `no_exclusion_in_scan` |
| 10 | 1200 | 274 | 95.815 | — | — | — | — | — | — | `no_exclusion_in_scan` |
| 100 | 150 | 29 | 5.277 | 5.030 | **4.445** | 5.016 | 3.968 | 9.589 | 4.653 | `exclusion_within_rate_allowed_region` |
| 100 | 300 | 29 | 32.623 | 45.942 | **39.737** | 47.519 | 38.339 | 38.059 | 42.674 | `exclusion_above_rate_bounds` |
| 100 | 600 | 29 | 103.141 | — | — | — | — | — | — | `no_exclusion_in_scan` |
| 100 | 1200 | 27 | 302.971 | — | — | — | — | — | — | `no_exclusion_in_scan` |
| 1000 | 150 | 2 | 6.221 | 4.987 | **4.372** | 4.911 | 3.911 | 9.201 | 4.570 | `exclusion_within_rate_allowed_region` |
| 1000 | 300 | 2 | 67.163 | 69.845 | **90.836** | 59.444 | 90.836 | 90.836 | 90.836 | `exclusion_above_rate_bounds` |
| 1000 | 600 | 2 | 292.331 | 285.006 | **538.578** | 538.578 | 538.578 | 538.578 | 538.578 | `exclusion_above_rate_bounds` |
| 1000 | 1200 | 2 | 956.409 | — | — | — | — | — | — | `no_exclusion_in_scan` |

---

## 4. Scientific Interpretation & Limits

1. **Bounds only, never confirmation:** `mu4 = 0` is the exact Standard Model limit with zero heavy-scalar signal. Neither compatibility nor exclusion of specific couplings confirms or refutes Candidate B in general.
2. **Interference matters materially at low `m5 = 150 GeV`:** Applying the theory-proxy coherent `gg -> ZZ` interference shift moves `mu4_excl_min` from `~4.4 GeV` to `~9.2–9.6 GeV` (above the ATLAS rate bound), confirming that **full MCFM/MadGraph continuum interference matrix elements** (and published CMS/ATLAS likelihood workspaces in v2-B) are required before quoting any interference-corrected limit as authoritative.
3. **Why `R^-1 = 1000, m5 = 600` jumped from `285.0 GeV` to `538.6 GeV`:** Moving from v1's fixed-width tables + `>1 TeV` continuity stitching to the smooth 1-loop widths and 2D `(m_X, Gamma_X)` local-box envelope shifts the resonance bound above the ATLAS rate bound (`292.3 GeV`). This is why the combined constraint remains `min(ATLAS rate bound, CMS direct 2D bound)` — not a joint likelihood.
