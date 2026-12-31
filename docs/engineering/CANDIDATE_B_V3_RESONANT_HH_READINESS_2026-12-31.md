# Candidate B `v3` Resonant Di-Higgs (`X -> HH`) & Asymmetric Cascade (`X -> HY`) Readiness Report (2026-12-31)

**Principal Investigator:** Kirk LaSalle  
**Frozen Preregistration:** `knowledgebase/candidate_b_v3_resonant_hh_cascade_preregistration.json` (`SHA-256: 3a321031c603346c6b3332b76b216f73927f5fcbfc56bac3cdf3faca38144271`)  
**Evaluator & CLI Command:** `tools/evaluate_candidate_b_v3_resonant_hh.py` (`emrf run evaluate-candidate-b-v3-hh`)  
**Readiness & Theory Artifact:** `results/candidate_b_v3_resonant_hh_readiness_2026-12-31.json` (`SHA-256: 245505311d8e24476f1c0ac99d0709c4faa0de681a80d909250909742e30711e`)  
**Epistemic Status:** `preregistered_blinded_v3_resonant_hh_hy_theory_and_synthetic_readiness` (`candidate_confirmed: false`, `sealed_file_opened: false`, `network_hepdata_requests_made: 0`)

---

## 1. Scientific Motivation & `ins3124422` Blinded Table Audit

In `v2-B` (`results/candidate_b_v2b_external_hepdata_test_2026-12-31.json`), evaluating the joint ATLAS+CMS Run-2 di-Higgs combination (`HEPData-ins3124422-v1.zip`, `PART-011`) established a universal non-resonant coupling bound $\kappa_{\text{lo}} = 0.86712$ via the exact tree-level trilinear theorem $g_{000}/g_{hhh}^{\text{SM}} = \kappa^3$ (`2.55e-15` numerical residual), while diagnostic evaluation of the on-shell resonant cascade $\sum_a \sigma(gg\text{F} \to H_a)\text{BR}(H_a \to h_0 h_0)$ at $m_5 = 300\text{ GeV}$ yielded `129–148 fb` at the tightest surviving prior $\mu_4$ ceiling (`153.9–177.1 fb` at uniform $\kappa = 0.97059$).

A blinded `submission.yaml` inspection of `HEPData-ins3124422-v1.zip` confirmed that all 32 tables in `ins3124422` cover **non-resonant** $HH$ production ($\mu_{HH}, \kappa_\lambda, \kappa_{2V}$). Dedicated spin-0 **resonant** $X \to HH$ and asymmetric $X \to HY / SH$ tables reside in 8 INSPIRE-verified external HEPData records frozen in `v3`.

---

## 2. Exact Scalar-Cascade Unitarity & 12-Point Theory Predictions

Across all 12 `(R^-1, m5)` grid points and up to $N_\Lambda = 299$ Kaluza–Klein states ($\Lambda = 3000\text{ GeV}$):

- **Scalar Partial-Width Sum Rule:** $\Gamma(H_a \to h_0 h_0) + \sum_{b=1}^{a-1}\Gamma(H_a \to H_b h_0) + \sum_{1 \le b \le c < a}\Gamma(H_a \to H_b H_c) = \Gamma_{\text{scalar}}(H_a)$ verified to **`8.323e-15` maximum relative error**.
- **Synthetic Verification Gate:** Passed (`SM limit = 0` exact; 1D NWA `X -> HH` Tier-3 root `41.775 GeV` with `< 1e-10` residual; explicit NWA width-blocking verification `True`; 2D `(M_X, M_Y)` asymmetric `X -> Y H` 4-corner local-box root `43.144 GeV`).
- **Single-Peak vs. Dense-Tower Cascade Hierarchy at Surviving $\mu_4$ Ceilings:**

| $R^{-1}$ [GeV] | $m_5$ [GeV] | Surviving $\mu_{4,\text{ceil}}$ [GeV] | Dominant Single KK Peak | $\Gamma_{\text{tot}} / M_a$ (`NWA <= 2%`) | Single-Peak $\sigma_{\text{ggF}}\text{BR}(H_a\to h_0h_0)$ [fb] | Inclusive Tower $HH$ [fb] | Inclusive Asymmetric $HY$ [fb] |
|---:|---:|---:|---|---:|---:|---:|---:|
| 10 | 150 | 1.73 | `H22` (`258.1 GeV`) | `0.00%` (`True`) | `0.39` | `3.20` | `0.14` |
| **10** | **300** | **10.32** | **`H8` (`308.3 GeV`)** | **`0.01%` (`True`)** | **`6.62`** | **`129.27`** | **`0.28`** |
| 10 | 600 | 32.62 | `H14` (`614.2 GeV`) | `0.03%` (`True`) | `0.40` | `11.37` | `0.03` |
| 10 | 1200 | 95.82 | `H26` (`1226.1 GeV`) | `0.05%` (`True`) | `< 0.01` | `0.20` | `< 0.01` |
| 100 | 150 | 4.45 | `H4` (`335.4 GeV`) | `0.00%` (`True`) | `0.78` | `1.01` | `0.06` |
| **100** | **300** | **32.62** | **`H2` (`318.7 GeV`)** | **`0.09%` (`True`)** | **`55.86`** | **`130.04`** | **`0.23`** |
| 100 | 600 | 103.14 | `H2` (`611.1 GeV`) | `0.22%` (`True`) | `3.54` | `11.37` | `0.03` |
| 100 | 1200 | 302.97 | `H4` (`1240.0 GeV`) | `0.50%` (`True`) | `0.04` | `0.20` | `< 0.01` |
| 1000 | 150 | 4.37 | `H2` (`1011.2 GeV`) | `0.00%` (`True`) | `< 0.01` | `< 0.01` | `0.00` |
| **1000** | **300** | **67.16** | **`H1` (`306.1 GeV`)** | **`0.21%` (`True`)** | **`148.12`** | **`148.13`** | **`0.00`** |
| 1000 | 600 | 292.33 | `H1` (`612.3 GeV`) | `1.08%` (`True`) | `17.02` | `17.08` | `0.01` |
| 1000 | 1200 | 956.41 | `H1` (`1215.3 GeV`) | `2.38%` (**`False`**) | `0.20` | `0.23` | `< 0.01` |

> **Key Physical Insight:** At `(1000, 300)`, `99.99%` of the cascade (`148.12 fb`) sits in a single narrow resonance `H1` at `306.1 GeV` (`Γ/M = 0.21%`), and at `(100, 300)` the `n=1` cosine harmonic `H2` (`318.7 GeV`, portal weight $w_1 = 2 > w_0 = 1$) carries `55.86 fb` as a single narrow peak. Conversely, at `(10, 300)` the `129.27 fb` inclusive rate fragments across `~30` narrow modes (`max single peak = 6.62 fb` at `H8`), showing why single-peak NWA limits directly probe $R^{-1} \in \{100, 1000\}\text{ GeV}$ while dense $R^{-1} = 10\text{ GeV}$ towers require binned signal-injection workspaces.

---

## 3. Optional Browser Download Table for Live `v3` HEPData Ingestion

Because `hepdata.net` enforces Cloudflare anti-bot protection, no automated download is attempted. To execute live `v3` ingestion later, download any of the 8 INSPIRE-verified `.zip` archives below in a regular browser into `data/external/candidate_b/raw/` and run `emrf run evaluate-candidate-b-v3-hh`:

| HEPData Record | Catalogue Ref | arXiv / DOI | Search Channel | Direct Browser `.zip` URL |
|---|---|---|---|---|
| `ins2726938` | `PART-011-RES-ATLAS` | `arXiv:2311.15956` (`10.1103/PhysRevLett.132.231801`) | ATLAS Run-2 spin-0 resonant $X \to HH$ combination | `https://www.hepdata.net/download/submission/ins2726938/1/zip` |
| `ins2943676` | `PART-012` | `arXiv:2507.03495` (`10.1016/j.physletb.2026.140280`) | ATLAS Run 2+3 (`308 fb^-1`) $HH \to b\bar{b}\gamma\gamma$ | `https://www.hepdata.net/download/submission/ins2943676/1/zip` |
| `ins3139023` | `PART-012-CMS` | `arXiv:2604.02127` (`10.1007/JHEP08(2026)019`) | CMS Run 3 (`13.6 TeV`) $HH \to b\bar{b}WW$ | `https://www.hepdata.net/download/submission/ins3139023/1/zip` |
| `ins3122096` | `PART-016` | `arXiv:2602.18223` (`10.1103/1b65-rblz`) | CMS $X \to HY / HH \to b\bar{b}ZZ$ | `https://www.hepdata.net/download/submission/ins3122096/1/zip` |
| `ins2961026` | `PART-019` | `arXiv:2508.11494` (`10.1007/JHEP12(2025)178`) | CMS asymmetric $X \to YH \to b\bar{b}\gamma\gamma$ | `https://www.hepdata.net/download/submission/ins2961026/1/zip` |
| `ins3062988` | `PART-019-ATLAS` | `arXiv:2510.02857` (`10.1016/j.physletb.2026.140425`) | ATLAS Run 2+3 $X \to SH \to b\bar{b}\gamma\gamma$ | `https://www.hepdata.net/download/submission/ins3062988/1/zip` |
| `ins3151125` | `PART-020` | `arXiv:2605.02848` | CMS asymmetric $X \to YH \to b\bar{b}b\bar{b}$ | `https://www.hepdata.net/download/submission/ins3151125/1/zip` |
| `ins3113709` | `PART-015` | `arXiv:2602.00273` (`10.1007/JHEP08(2026)050`) | CMS boosted $X \to HY \to b\bar{b}4q$ (`1–3 TeV`) | `https://www.hepdata.net/download/submission/ins3113709/1/zip` |
