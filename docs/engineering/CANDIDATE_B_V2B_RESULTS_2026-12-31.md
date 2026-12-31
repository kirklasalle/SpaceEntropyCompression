# Candidate B Action 3B (`v2-B`) — Live External HEPData Profile-Likelihood & Interference Evaluation (2026-12-31)

**Epistemic Boundary (`candidate_confirmed: false`):** At portal coupling $\mu_4 = 0$, Candidate B reduces identically to the Standard Model ($u_0 = 1$, $u_{a\ge 1} = 0$). Consistency with LHC likelihood scans and upper-limit tables therefore yields **95% CL upper bounds on $\mu_4$, never empirical confirmation of Candidate B**.

## 1. Provenance, Anti-Bot Compliance & Blinding Verification

All five target HEPData records specified in the SHA-256-frozen preregistration
[candidate_b_v2b_external_hepdata_preregistration.json](../../knowledgebase/candidate_b_v2b_external_hepdata_preregistration.json)
(`9082c073d3ef6a546fd44ad930c98af85f4f913e010ef2d6e862c1fe90698402`) were downloaded manually by PI Kirk LaSalle in a standard visible desktop browser on December 31, 2026 (`network_hepdata_requests_made: 0`, zero Cloudflare/Turnstile automation or mirror scraping).

| Preregistered Target | Catalogue ID | Archive Filename | Bytes | SHA-256 Digest | Detected Tier & Contents |
|---|---|---|---:|---|---|
| `ins3161000_v2plus` | `PART-014` | `HEPData-ins3161000-v1.zip` | `1,142,425` | `9a3f9a6d59dcb35ced2fcc29dd5b5f5dc76784ca5cc11776631de3a0fbd471c6` | **Confirmed still `v1` on HEPData** (byte-identical to `hepdata_ins3161000_v1_original.zip`; Tier 3 2D limit tables already evaluated in `v2-A-box`) |
| `ins3183548` | `PART-007` | `HEPData-ins3183548-v1.zip` | `48,429` | `48715a8722c2d38c2af64fc0b484f439460db3f1dd29795d5af454bb8bfdad60` | **Tier 2** (`36` tabulated `2deltaNLL` profile-likelihood scans; `0` HistFactory JSON workspaces) |
| `hepdata_156805` (`ins2854934`) | `PART-004` | `HEPData-156805-ins2854934-v1.zip` | `1,788,497` | `b5654cdcf2022dfc7a0c187f54cbb1ffaeafee90f82992d2bf61f540989cae9e` | **Tier 2** (`13` ATLAS NSBI `-2 Delta ln L` profile-likelihood scans; `0` HistFactory JSON workspaces) |
| `ins2942928` | `PART-021` | `HEPData-ins2942928-v2.zip` | `13,187,577` | `3498e1334b653654443617776d7f09ba2fb32c50f417ac2dc6bc2c5a859c85a6` | **Tier 2 + Tier 3** (`1,764` 2D `-2dNLL` scans over $(g_{At\bar{t}}, g_{Ht\bar{t}})$ + `30` CP-even $H \to t\bar{t}$ 95% CL limit tables across 15 widths `[0.5%, 25%]`) |
| `ins3124422` | `PART-011` | `HEPData-ins3124422-v1.zip` | `2,048,279` | `7382f08cec4d586bbb7d921f75bbd1ad4a69598a70ed14cf6ed603c4cc10fcf3` | **Tier 2** (`24` official joint ATLAS+CMS `-2 ln Lambda` 1D/2D profile-likelihood scans + `8` 95% CL contour/limit tables) |

- **Output Artifact:** [candidate_b_v2b_external_hepdata_test_2026-12-31.json](../../results/candidate_b_v2b_external_hepdata_test_2026-12-31.json) (`SHA-256: d5822a5cd8b9f81c24578283211cd260a9da7856559d4e2dc9e12acde670c16e`).
- **Pre-Ingestion Readiness Artifact (preserved untouched):** [candidate_b_v2b_readiness_and_synthetic_verification_2026-12-25.json](../../results/candidate_b_v2b_readiness_and_synthetic_verification_2026-12-25.json) (`SHA-256: a488abf9cc898c178177f10f2c0b5ba5dcd0f629c5aad6dabb6103bf1e0018c4`).
- **Sealed Outcomes Ledger:** `knowledgebase/library/new_findings/SEALED_candidate_b_outcome_values_2026-12-25.md` (`SHA-256: e8939fcd50607849374e46fa6793551edc298ba1fe65a323d22bb6979651dff3`) is never opened or decoded by `tools/evaluate_candidate_b_v2b_external_hepdata.py` (`sealed_file_opened: false`). Post-ingestion inspection confirmed exact agreement between the ingested HEPData tables and the published summary values (`PART-004`, `PART-007`, `PART-011`, `PART-014`, `PART-021`).

## 2. Exact Candidate B Algebraic Couplings & Universal Tier-2 $\kappa$ Floors

In Candidate B's matched tree-level potential $V = \frac{m_{h_0}^2}{2 v^2}(H^\dagger H - v^2/2)^2 + \frac{1}{2}\sum_n m_n^2 \phi_n^2 - \sum_n \mu_n \phi_n (v h + h^2/2)$, the eigenvalue relation for the lightest eigenstate $y_0 = h_0(125.09\text{ GeV})$ ($w_0 \equiv \sum_n \mu_n U_{n,0} = \frac{M_H^2 - m_{h_0}^2}{v} u_0$) yields an exact low-energy trilinear self-coupling theorem:
$$\kappa_\lambda(\mu_4) \equiv \frac{g_{000}}{3 M_H^2 / v} = \frac{(3 m_{h_0}^2 / v) u_0^3 + 3 u_0^2 w_0}{3 M_H^2 / v} = u_0^3 = \kappa(\mu_4)^3, \qquad \kappa_{2V}(\mu_4) = u_0^2 = \kappa(\mu_4)^2$$
verified numerically across the 12-point grid to $|g_{000}/g_{hhh}^{\text{SM}} - \kappa^3| = 2.55 \times 10^{-15}$.

Evaluating each Tier-2 profile-likelihood scan individually via bounded-domain test statistic $q_{\text{CB}}(\mu_4) = (-2\Delta\ln L)(\mu_4) - \min_{\mu_4' \ge 0}(-2\Delta\ln L)(\mu_4') \le 3.8414588207$ (`combine_across_separate_experiments_performed: false`):

| Record & Scan Table | Observable Mapping | $\hat{\kappa}_{\text{CB}}$ | $\kappa_{\text{lo}}^{95\%\text{ CL}}$ ($q_{\text{CB}}$) | $\kappa_{\text{lo}}^{95\%\text{ CL}}$ (raw) |
|---|---|---:|---:|---:|
| **`ins3124422` (`PART-011`)** `likelihood_kl_k2v_obs_combined.yaml` | Joint ATLAS+CMS 2D $(\kappa_\lambda = \kappa^3, \kappa_{2V} = \kappa^2)$ | `1.0000` | **`0.86712`** | `0.87274` |
| **`ins3124422` (`PART-011`)** `likelihood_k2v_allall.yaml` | Joint ATLAS+CMS 1D $\kappa_{2V} = \kappa^2$ | `1.0000` | `0.85612` | `0.85637` |
| **`ins3183548` (`PART-007`)** `figure_14-b_all.yaml` | CMS Dec 2026 off-shell $ZZ+WW$ $\mu^{\text{off}} = \kappa^4$ | `1.0000` | **`0.80076`** | `0.81056` |
| **`ins3183548` (`PART-007`)** `figure_14-b_zz.yaml` | CMS Dec 2026 off-shell $ZZ$-only $\mu^{\text{off}} = \kappa^4$ | `0.9575` | `0.64123` | `0.64128` |
| **`156805` (`PART-004`)** `$\mu_{\text{off-shell}}$_nsbi_stat+syst` | ATLAS NSBI off-shell $ZZ \to 4\ell+2\ell 2\nu$ $\mu_{\text{off}} = \kappa^4$ | `1.0000` | **`0.68886`** | `0.68957` |
| **`156805` (`PART-004`)** `$\kappa_H$_nsbi_stat+syst` | ATLAS NSBI width ratio $\kappa_H = \Gamma_{h_0}/\Gamma_H^{\text{SM}} = \kappa^2$ | `1.0000` | `0.46177` | `0.46240` |

## 3. Complete 12-Point Grid 95% CL Upper Bounds on $\mu_4$ [GeV] ($\Lambda = 3000\text{ GeV}$)

| $R^{-1}$ [GeV] | $m_5$ [GeV] | $N_\Lambda$ | `v1` ATLAS On-Shell $\mu$ | `v2-A-box` CMS $X\to ZZ$ (Core) | `v2-B` ATLAS+CMS $HH$ $(\kappa_\lambda,\kappa_{2V})$ | `v2-B` CMS Off-Shell $ZZ+WW$ | `v2-B` ATLAS NSBI Off-Shell $ZZ$ | `v2-B` CMS $H\to t\bar{t}$ (`T2` / `T3`) | Resonant $HH$ Cascade Diagnostic ($\kappa=0.971$) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `10` | `150` | `299` | **`1.73`** | `2.35` | `4.43` | `5.77` | `8.12` | — | `3.87 fb` |
| `10` | `300` | `298` | **`10.32`** | — (`18.18` wide) | `26.51` | `34.52` | `48.56` | — | `153.88 fb` *(ref $\mu_4 = 7.51$)* |
| `10` | `600` | `293` | **`32.62`** | — | `83.81` | `109.14` | `153.54` | — | `0.00 fb` |
| `10` | `1200` | `274` | **`95.82`** | — | `246.21` | `320.61` | `451.03` | — | `0.00 fb` |
| `100` | `150` | `29` | `5.28` | **`4.45`** | `13.56` | `17.66` | `24.84` | — | `1.66 fb` |
| `100` | `300` | `29` | **`32.62`** | `68.17` | `83.83` | `109.16` | `153.57` | — (ratio `0.691`) | `154.97 fb` *(ref $\mu_4 = 23.65$)* |
| `100` | `600` | `29` | **`103.14`** | — | `265.04` | `345.12` | `485.51` | — (`-2dNLL = 1.36`) | `0.00 fb` |
| `100` | `1200` | `27` | **`302.97`** | — | `778.53` | `1013.77` | `1426.17` | — | `0.00 fb` |
| `1000` | `150` | `2` | `6.22` | **`4.37`** | `15.99` | `20.82` | `29.28` | — | `0.00 fb` |
| `1000` | `300` | `2` | **`67.16`** | `126.59` (`57.60` wide) | `172.58` | `224.73` | `316.15` | **`357.00` / `374.95`** | `177.10 fb` *(ref $\mu_4 = 45.44$)* |
| `1000` | `600` | `2` | **`292.33`** | `538.58` | `751.19` | `978.17` | `1376.09` | — (`-2dNLL = 1.89`) | `0.00 fb` |
| `1000` | `1200` | `2` | **`956.41`** | — | `2457.64` | `3200.25` | `4502.10` | — | `0.00 fb` |

## 4. Key Physical Conclusions

1. **No Published Tier-1 `pyhf` Workspaces in These 5 Records, Rich Tier-2 Likelihood Coverage:** None of the five HEPData zips contain HistFactory/`pyhf` JSON workspaces, so `v2-B` automatically routed to its preregistered Tier-2 tabulated `-2 Delta ln L` profile-likelihood rules (`ins3183548`, `156805`, `ins3124422`, and `ins2942928` $g_{At\bar{t}}=0$ slices) and Tier-3 conservative 2D box envelope (`ins2942928` `limit_h_w0p5..w25p0`).
2. **Independent Off-Shell & Di-Higgs Likelihoods Close Uncovered High-Mass Holes:** Whereas direct $X \to ZZ$ (`CMS-HIG-24-002`) leaves 7–8 high-mass/dense-tower grid points uncovered within $\kappa \ge 0.90$, the Tier-2 joint ATLAS+CMS $HH$ $(\kappa_\lambda, \kappa_{2V})$ likelihood (`ins3124422`, $\kappa_{\text{lo}} = 0.8671$), CMS Dec 2026 off-shell $ZZ+WW$ likelihood (`ins3183548`, $\kappa_{\text{lo}} = 0.8008$), and ATLAS NSBI off-shell $ZZ$ likelihood (`156805`, $\kappa_{\text{lo}} = 0.6889$) establish finite, model-independent 95% CL upper bounds at **all 12/12 grid points**, complementary to the `v1` ATLAS on-shell global-$\mu$ bound ($\kappa_{\text{lo}} = 0.97059$) and `v2-A-box` sub-$2M_H$ direct resonance bounds (`4.45 GeV` and `4.37 GeV` at $m_5 = 150\text{ GeV}$).
3. **Signed $H \to t\bar{t}$ Continuum Interference (`ins2942928`):** At $(R^{-1}=1000\text{ GeV}, m_5=300\text{ GeV})$, level repulsion lifts $H_1$ above $2m_t$ into $[405, 450]\text{ GeV}$ with $\Gamma_1 / M_1 \approx 4\%–6\%$, producing a direct signed-interference 95% CL upper bound of `357.00 GeV` (Tier-2 $g_{At\bar{t}}=0$ `-2dNLL = 3.8415`) and `374.95 GeV` (Tier-3 `withetat` envelope). At $m_5 = 600\text{ GeV}$, tree-level $H_a \to h_0 h_0$ decays broaden $\Gamma_a / M_a$ simultaneously with $|u_a|$, capping `-2dNLL` at `1.89 < 3.8415`.
4. **High-Priority Target for Future `v3` Preregistration — Mass-Resolved Resonant $X \to HH$:** The diagnostic cascade check shows that at $m_5 = 300\text{ GeV}$, on-shell $ggF \to H_a \to h_0 h_0$ reaches `153.9–177.1 fb` even at the ATLAS on-shell $\kappa = 0.97059$ limit (more than double the `72.64 fb` inclusive non-resonant $HH$ limit in `ins3124422`). Because `ins3124422` includes only non-resonant SM-kinematics BDT likelihoods, mass-resolved resonant $X \to HH$ HEPData tables are the sharpest next collider test for the $250 < m_5 < 600\text{ GeV}$ corridor.
