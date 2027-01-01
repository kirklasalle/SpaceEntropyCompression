# Emergent Matter Research Framework (EMRF)

![EMRF Space-Entropy Compression hero banner: an artistic illustration of a knotted structure in a curved spacetime grid](docs/assets/emrf_hero_banner.jpg)

<sub>Artistic illustration only; not data, a simulation output or a depiction of a confirmed result.</sub>

**A research toolkit for geometric descriptions of matter, reproducible astronomical baselines, and critical tests of space-entropy hypotheses.**

[![Status: Research, not a validated theory](https://img.shields.io/badge/status-research%20not%20validated-orange)](MODEL_CARD.md)
[![Candidates: A and B, run concurrently](https://img.shields.io/badge/candidates-A%20%2B%20B%20concurrent-blue)](docs/EMRF_DUAL_CANDIDATE_PROGRAM.md)
[![Continuous integration](https://github.com/kirklasalle/SpaceEntropyCompression/actions/workflows/ci.yml/badge.svg)](https://github.com/kirklasalle/SpaceEntropyCompression/actions/workflows/ci.yml)
[![Security](https://github.com/kirklasalle/SpaceEntropyCompression/actions/workflows/security.yml/badge.svg)](https://github.com/kirklasalle/SpaceEntropyCompression/actions/workflows/security.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/kirklasalle/SpaceEntropyCompression/badge)](https://scorecard.dev/viewer/?uri=github.com/kirklasalle/SpaceEntropyCompression)
[![Python 3.10.1+](https://img.shields.io/badge/Python-3.10.1%2B-blue)](emergent_matter_model/pyproject.toml)
[![Release](https://img.shields.io/github/v/release/kirklasalle/SpaceEntropyCompression?display_name=tag)](https://github.com/kirklasalle/SpaceEntropyCompression/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](emergent_matter_model/LICENSE)
[![EMRF 1.0.0 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23304395.svg)](https://doi.org/10.5281/zenodo.23304395)

**Author and principal investigator: Kirk LaSalle.** Current documentation: December 31, 2026.
The CI badge and version-specific archive certify software and release provenance,
not physical confirmation of the EMRF hypotheses.

> *"Let every line of mathematics be weighed in truth. Let every line of code execute without deceit. Let every discovery serve the protection and elevation of life upon our shared Earth—for humanity, for the creatures of land, sea, and sky, and for the generations yet unborn. These works shall indeed be good works."*
> — **Kirk LaSalle, Principal Investigator**

## Read this first

The [engineering and documentation audit](docs/site/development/project-audit-2026-11-03.md)
records the current validation results, documentation findings, and next
research gates.

EMRF contains useful software, real-data re-analyses and proposed mathematical
descriptions. **It does not currently establish a new theory of gravity, an
origin-of-matter theorem, a solution to entropy, or confirmation across ten regimes.**

Earlier releases used synthetic tables labelled as observations and circular
tests with answers built into the implementation. Their headline empirical
results and self-awarded audit certifications are withdrawn. See the
[correction audit](docs/SHOW_YOUR_WORK.md) and
[historical source archive](docs/archive/antigravity_recovery/README.md).
Old documents, figures, release assets and audio can still contain those claims;
their presence is historical evidence, not an endorsement.

## What's new

### December 25–31, 2026 — Dual-candidate real-data program, 256-entry 2025–2026 catalogue & live evaluations

Across all December 2026 real-data executions, **neither Candidate A nor Candidate B is empirically confirmed** (`candidate_confirmed: false` in every artifact; all seven provenance-locked scripts, frozen preregistrations, `SEALED_candidate_b_outcome_values_2026-12-25.md`, and the SPARC manuscript PDF remain byte-identical). Full ledger: [2026 year-end dual-candidate synthesis](docs/EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md).

- **256-entry 2025–2026 reference catalogue & 65-holding content-addressed data library:** Compiled [`knowledgebase/library/new_findings/`](knowledgebase/library/new_findings/EMRF_RELEVANCE_DIGEST_2026-12-25.md) (**256** primary cited 2025–2026 findings across 8 domains, **50** image-bearing entries, **26** blinded Candidate B entries, `0` QA warnings, `0` redirect URLs, `0` blinding leaks). Synchronized curated and packaged [`data_catalog.json`](knowledgebase/library/data_catalog.json) across **34 datasets** (**21 `existing_holding`**, **13 `planned`**), verified **65/65** SHA-256 managed holdings in `ContentAddressedStore`, and passed cryptographic restore drill [`restore-2026-12-31.json`](knowledgebase/library/drills/restore-2026-12-31.json).
- **Candidate A Option-3 Amendments 2–3 & first CUDA `float64` observational SPARC fit (rejected):** Kirk-approved [Amendment 2](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json) (`5d86a74d…b0f5`) and [Amendment 3](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json) (`b3d0223c…026c`) cleared all model-only gates (`V1 = 6.004e-4`, `V3 = 1.212e-3`, `V3b = 1.050e-15`, `V5 = 12/12`; [artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json)). Under frozen [fit authorization](knowledgebase/candidate_a_option3_fit_authorization_2026-12-25.json) (`ce9ffb82…010b`), the fused Pascal CUDA `float64` analytical-Jacobian LM solver + exact SciPy TRF polish ([artifact](results/candidate_a_option3_sparc_fit_2026-12-25.json), `1aaa2ac3…2fe6`, `7,149 s`, pre-velocity `V3b = 5.33e-14`, `max |Q_cheb - Q_exact| = 9.73e-11`) quantitatively **rejects** this fixed power-law Option-3 operationalization on both the 10-galaxy primary sample (`267` pts, `ΔQ_cons = 263.53–307.78` vs `45.31`) and the independent 6-galaxy CO sample (`162` pts, `254.65–345.78` vs `32.91`). Also added a non-negative NNLS Multi-Gaussian Expansion (`MGE`) prototype ([artifact](results/candidate_a_option3_v2_mge_prototype_2026-12-25.json)) for future `v2` 2026 sources (`GAL-001/002/004/007`).
- **Live ESA Gaia DR4 wide-binary mixture test & `P > 20 yr` hierarchical-triple / Cassini consistency:** Under frozen [DR4 preregistration](research/preregistrations/gaia_wide_binary_dr4_v1.json) (`e8857868…cdba`), cross-matched `39,432` sources (`19,114` DR4 pairs) live against ESA Gaia DR4 (`2026-12-02`), vetoing **`6,826` (`35.7%`)** directly detected DR4 NSS inner multiples ([artifact](results/real_data_followup/gaia_dr4_wide_binary_mixture_test_2026-12-25.json), `24d41f21…7556`): internal high-`g_N` control passed (`0.9752 ± 0.0097`), `mid_transition` recovered `0.9973 ± 0.0107`, and `low_test` gave `γ_hat = 1.0982 ± 0.0211` (`ΔBIC = +16.80` vs `1.1997` naive median). Forward-modeling Mardling–Aarseth `P > 20 yr` inner triples + DR4 PM noise ([artifact](results/real_data_followup/gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json), `7ea58b5b…1f5`) explains **`59.3%`** of the post-NSS boost under Newtonian gravity at joint best-fit `f_star = 0.125` (`146%` at Tokovinin `f_star = 0.28`), whereas smooth unscreened EFE without triples stands in **`4.20σ` tension** with the 2026 Cassini/DE440 `≤ 2%` quadrupole bound. Added a real Gaia DR4 `EPOCH_ASTROMETRY` Thiele–Innes loader to `fit_astrometry.py` (`3.55e-15 rad` residual across 79 AGIS transits).
- **Bullet Cluster 146-image JWST strong-lensing centroid test:** Under frozen [JWST SL protocol](knowledgebase/bullet_cluster_jwst_strong_lensing_protocol_2026-12-31.json) (`53b88644…2d8c`) on Cha et al. (2025) (`55` conjugate families, `146` multiple images; `34` Western Subcluster images offset by `47.7"` from the Chandra X-ray Mach cone; [artifact](results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json)), collisionless BCG centroids (`RMS = 2.16"`, `sub = 1.36"`, `BIC = 715.0`) decisively reject local 85:15 baryon-proportionate (`ΔBIC = +4,230.1`) and pure X-ray gas (`ΔBIC = +4,671.2`) centroids (`M4` exploratory gas/BCG weight `0.000` vs `5.667` visible baryons).
- **Candidate B exact 6-flavor quark-box `v2-A-box`, live 5-archive `v2-B` external HEPData bounds & blinded `v3` resonant `HH/HY` readiness (bounds only, never confirmation):**
  - **`v2-A-box`** ([prereg](knowledgebase/candidate_b_v2a_exact_box_preregistration.json) `792f812e…2807` + [Amendment 1](knowledgebase/candidate_b_v2a_exact_box_preregistration_amendment_1_bw_quadrature.json) `b29aceb8…7d21`; [artifact](results/candidate_b_v2a_exact_box_test_2026-12-25.json)): exact Passarino–Veltman 6-flavor `gg -> ZZ` quark-box continuum tightens `μ4` bounds beyond ATLAS global-`μ` at `2/12` core (`3/12` wide) points (`4.45 GeV`, `4.37 GeV` at `m5 = 150 GeV`) and reveals net destructive interference across `6/12` points.
  - **Live `v2-B`** ([prereg](knowledgebase/candidate_b_v2b_external_hepdata_preregistration.json) `9082c073…8402`; [artifact](results/candidate_b_v2b_external_hepdata_test_2026-12-31.json) `d5822a5c…c16e`; [report](docs/engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md)): evaluated 5 manually downloaded HEPData archives (`ins3161000` confirmed `v1`; joint ATLAS+CMS Run-2 `HH` `ins3124422` `κ_lo = 0.86712` across `12/12` points via exact `g_000/g_SM = κ^3`; CMS Dec 2026 off-shell `ZZ+WW` `ins3183548` `κ_lo = 0.80076`; ATLAS NSBI `156805` `κ_lo = 0.68886`; CMS heavy `H -> ttbar` `ins2942928` `357.00 / 374.95 GeV` at `(1000, 300)`).
  - **`v3` resonant `HH/HY` readiness** ([prereg](knowledgebase/candidate_b_v3_resonant_hh_cascade_preregistration.json) `3a321031…4271`; [artifact](results/candidate_b_v3_resonant_hh_readiness_2026-12-31.json) `24550531…711e`; [report](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md)): verifies the scalar partial-width sum rule to `8.32e-15`, passes NWA-gated (`Γ_tot/M_a ≤ 2%`) synthetic Tier-2/Tier-3 checks, and maps single-peak (`148.12 fb` `H1@306.1 GeV` at `(1000, 300)`, `55.86 fb` `H2@318.7 GeV` at `(100, 300)`) vs. dense-tower (`6.62 fb` max peak / `129.27 fb` inclusive at `(10, 300)`) cascades across 8 INSPIRE-verified HEPData records.
- **4-Section EMRF Research Architecture ([charter](docs/EMRF_SECTIONED_RESEARCH_CHARTER.md)):** Organizes EMRF into **Section I** (Candidate A, 4-D GR/astrophysics), **Section II** (Candidate B, extra-D $S^1$/colliders), **Section III** (Candidate-A/B-agnostic cosmology testbed, Frontier 1 `v1`–`v4`), and **Section IV** ([Conceptual & Pre-Mathematical Origin Sandbox](docs/research/SECTION_IV_CONCEPTUAL_ORIGIN_SANDBOX.md), strictly `pre_mathematical_intuition_not_empirical_claim`).
- **Candidate-A/B-agnostic Frontier 1 `v1`–`v4` ("Champagne" void-vs-pressure, viscous dark fluid, exchange, linear-perturbation & wave-DM `FDM` gauntlet):** Strictly independent of Candidates A and B (`candidate_a_b_agnostic: true`, `candidate_confirmed: false`). **`v1`** (`3f0fa19`, [report](docs/research/FRONTIER1_CHAMPAGNE_COSMOLOGY_V1_REPORT_2026-12-31.md)) falsified `M2` Timescape (`ΔBIC = +75.021`, `+5.79σ` `D_H/r_d` at `z = 0.934`) and `M3A_zero_const` (`+245.084`). **`v2` Stage 2** (`d0ce602`, [report](docs/research/FRONTIER1_V2_STAGE2_CMB_VISCOUS_EXCHANGE_REPORT_2026-12-31.md)) added `Planck PR4` CMB (`CAMB 1.6.0` `< 7e-6`), falsified `M3B` (`DM -> DE`, `+13.115`), snapped `M3A` to `δ = 1.00047` (`+5.135`), and reached `competitive_parity` for zero-`Λ` bulk-viscous `M4` (`α = -0.4966`, `+5.738`). **`v3` Stage 3** ([prereg](research/preregistrations/frontier1_v3_stage3_perturbations_growth.json) `e8722973…f947`, [artifact](results/real_data_followup/frontier1_v3_stage3_perturbations_growth_2026-12-31.json), [report](docs/research/FRONTIER1_V3_STAGE3_PERTURBATIONS_GROWTH_REPORT_2026-12-31.md)) tested linear perturbations (`eBOSS fσ8`, `SPT-3G/ACT/Planck` lensing, `KiDS-Legacy`, `DES Y6`, `DESI FS`, `ACT DR6` void lensing; `CAMB 1.6.0` `0.35%`): **falsified adiabatic viscous `M4a`** (`R_P(0.10) = 0.0049`, `Δχ² = +11,529.2`, exact bound `c_eff² ≤ 1.0e-6`) and **`DE -> DM` `M5`** (`+12.451`), flagged causal silent `M4b` in tension (`+4.843`), and left `M3A` surviving (`+0.173`/`+2.887`) within `0.047%` of GR+`Λ`. **`v4` Stage 4** ([prereg](research/preregistrations/frontier1_v4_fdm_wave_dark_matter.json) `06a45156…4276`, [artifact](results/real_data_followup/frontier1_v4_fdm_wave_dark_matter_2026-12-31.json) `cccc5c32…51e6`, [report](docs/research/FRONTIER1_V4_FDM_WAVE_DARK_MATTER_REPORT_2026-12-31.md)) confirms pure-FDM's **Catch-22** (`0/23` masses solve both `0.5–2.0 kpc` dwarf cores and Lyman-`α`/UFD bounds; LSS gives `m_ψ ≥ 3.16e-26 eV`, mixed `f_ψ ≤ 0.01–0.10` below `10^-26 eV`) and audits Bianconi's `GfE` (`arXiv:2408.14391`, `2510.22545`, `2610.34496`) honestly as `deferred_theoretical_closure_not_fabricated`.
- **2026 cosmology/GW/lensing baselines & CLI expansion:** Added full-covariance flat-ΛCDM baselines ([artifact](results/real_data_followup/regime_baseline_upgrades_2026-12-25.json)) for `DESI DR2` (`Ωm = 0.2975`, `χ²/dof = 10.27/11`), `DES-Dovekie` (`1,820` SNe, `Ωm = 0.3287`), `Union3` (`Ωm = 0.3559`), plus pinned `GWTC-6.0` (`492` GWOSC event keys) and `Euclid DR1 ECLIPSE` (`15,072` strong lenses); expanded `emrf_registry.py` to **82 registered CLI commands** with **716+ passing non-golden software tests**.

### November 24, 2026 — Engineering due-diligence remediation & security hardening

The November 24, 2026 engineering due-diligence remediation hardened API security,
concurrency, numerical robustness, supply-chain configuration, and repository
tooling (software, security, and reproducibility improvements only—not empirical
confirmation of EMRF physics hypotheses):

- **API, IO, and acquisition security:** Switched `gunicorn.conf.py` to default loopback binding (`127.0.0.1:5000`, `150`s timeout) and hardened [Flask REST v1](emergent_matter_model/server.py) (deprecated for removal no earlier than `2.0`, opt-in `EMRF_CORS_ORIGINS`, `1 MiB` request body cap, bounded sliding-window rate limiting, deprecation/security headers, `120`s timeout cap, bounded simulation validation, and bearer/loopback mutation gating via `EMRF_API_V1_TOKEN`/`EMRF_API_V2_TOKEN`). Hardened canonical [FastAPI REST v2](emergent_matter_model/src/emrf/interfaces/api_v2.py) (`1 MiB` body cap, rate limiting, security headers, expanded bearer auth on `/api/v2/runs*`, `/api/v2/jobs*`, `/api/v2/datasets/verify`, `/api/v2/verification/*`, and `/api/v2/doctor` path redaction when unauthenticated), added HTTP IO path confinement and CLI argument validation, stripped secret environment variables from subprocess execution, and enforced HTTPS, public-IP/redirect safety, and streamed byte caps in observational acquisition.
- **Concurrency, recovery, and Windows reliability:** Added cross-process `ProcessFileLock` and Win32-safe `process_alive` checks across the content-addressed data store, SQLite run/job registry, knowledge graph, backups, read-only immutable SQLite recovery paths, and atomic exclusive preregistration writes.
- **Repository-owned `.mcp/` decoupling:** Removed the external `.mcp` submodule and ImpressionCore directive files (preserving historical recovery archives under `docs/archive/antigravity_recovery/`), replacing [`.mcp/`](.mcp/) with repository-owned, read-only `emrf_workspace` and `science_data` MCP servers and unit tests.
- **Numerical stability, evidence labels, and Candidate A Option-3 prep:** Upgraded `fit_astrometry.py`'s Kepler solver to bracketed Halley/Newton–bisection up to `e = 0.99999` and tagged reports `evidence_class="synthetic_benchmark_not_real_epochs"`; tagged legacy toy stress tests `illustrative_tautology`; preserved the frozen Gaia wide-binary constant alongside exact `PM_DISTANCE_TO_KM_S_IAU`; drafted non-fit-authorizing Amendment 2 ([proposed source regularization protocol](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json), `fit_authorized: false`, awaiting physicist review) with opt-in PAVA bulge regularization and bounded GPU kernel caching; and moved heavy JavaFX matrix work off the UI thread.
- **Supply chain, typing, and runtime baseline:** Raised `requires-python` to `>=3.10.1` (addressing CPython `3.10.0` `bpo-45662`, with a runtime warning in `emrf doctor`), bumped `gunicorn>=23.0.0,<24` and `org.json:json` `20260814`, SHA-pinned pre-commit hooks, expanded Dependabot (pip + maven), and added `mypy -p emrf` and isolated wheel smoke checks to CI. All seven SHA-256 provenance- and recovery-locked scripts remain byte-identical to `HEAD`.

## Dual-candidate program: A and B run concurrently

EMRF now runs two research programs side by side. Both are active; neither is
paused, and **neither is confirmed**. The
[dual-candidate program](docs/EMRF_DUAL_CANDIDATE_PROGRAM.md) states what each
claims, what has been done for each, where the work is uneven, and the rules
that apply to both.

| | Candidate A | Candidate B |
|---|---|---|
| Idea | C re-describes existing geometry and energy organization, inside GR; no new force or reservoir | A separately budgeted energy-exchange sector; tested as a restricted extra-dimension Higgs portal |
| Origin | Kirk's recovered intention | AI-proposed ansatz; extra dimensions specified by Kirk; benchmark assistant-proposed and Kirk-approved |
| Done so far | Kirk authorized testing options 1, 2 and 3. GR consistency sweep; preregistered option-2 SPARC test (`153` galaxies); full-density option-3 Amendments 1–3 model-only validation (`V1/V2/V3/V3b/V5` passed) and CUDA `float64` SPARC fit (`10` primary + `6` CO galaxies); live ESA Gaia DR4 wide-binary mixture test (`19,114` pairs) + `P > 20 yr` triple/Cassini audit; preregistered Bullet Cluster 146-image JWST strong-lensing test | Six preregistered stages on the restricted `S^1` Higgs portal: ATLAS contour (`v1`), ATLAS global-`mu` rate likelihood + tree-width CMS `ZZ` (`v1` ext), 1-loop CMS 2D (`v2-A`), exact 6-flavor Passarino–Veltman `gg -> ZZ` quark-box (`v2-A-box`), live 5-archive external HEPData evaluation (`v2-B`), and blinded `v3` resonant `HH/HY` cascade readiness |
| Outcome | Option 1 passes conditional GR checks, not independent confirmation. Option 2 (`153` galaxies) and fixed-power-law Option 3 (`10` primary + `6` CO Leroy/SPARC galaxies, `ΔQ_cons = 263.5–345.8`) are both **rejected**. Bullet Cluster JWST SL (`146` images) rejects local 85:15 baryon (`ΔBIC = +4,230.1`) and pure X-ray gas (`+4,671.2`) centroids relative to collisionless BCG peaks. Live Gaia DR4 vetoes `6,826` NSS triples (`γ_low = 1.098 ± 0.021`), `59.3%` explained by `P > 20 yr` triples at `f_star = 0.125` (`4.20σ` smooth-EFE vs Cassini tension) | Compatible with upper bounds on `μ4` (**never** confirmation of B): ATLAS contour `κ_lo = 0.97591`, global-`mu` `0.97059`; `v2-A-box` tighter at `2/12` core (`3/12` wide) points; `v2-B` joint `HH` (`ins3124422`) `κ_lo = 0.86712` (`12/12` pts), CMS off-shell `0.80076`, ATLAS NSBI `0.68886`, CMS `H -> ttbar` `(1000, 300)` `357.00 / 374.95 GeV` |
| Next gate | Option-3 `v2` Multi-Gaussian Expansion (`MGE`) awaiting public tabular 2026 deep-HI / `α_CO(r)` profiles (`GAL-001`, `GAL-002`, `GAL-004`, `GAL-007`), plus an a-priori thermodynamic or non-4D field closure for cluster lensing (`T_X, n_e` predicted prior to lensing fits) | Restricted STXS remains closed as redundant with global-`mu`; optional live `v3` resonant `X -> HH / HY` execution awaits manual browser `.zip` download of any of the 8 INSPIRE-verified HEPData archives ([readiness report](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md)) |

Kirk selected A on October 8, 2026, added B on October 16 (initially worked one
at a time, B first) and later that day made both concurrent. Both now have
preregistered public-data tests, but of different kinds. B's restricted model
contains the Standard Model limit, so its tests can only bound the new coupling.
A's option 2 had no free physics parameters and could be falsified, and it was.
Option 2 was originally chosen by the assistant while Kirk was unavailable;
he subsequently authorized investigation of **all three options**, choosing
the full-density route for option 3. This is not selection or confirmation of
one final theory. The [all-option results](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md#12-all-three-options-authorized-full-density-gates)
include an explicit data-reconstruction blocker, not three completed
observational tests. None of this is a finding about which idea is stronger. A and B
make different commitments; a result for one is not evidence for or against the
other.

Files frozen during the earlier one-at-a-time phase still say "B active". They
are left unchanged because editing them would break their SHA-256 freezes.

### Candidate A reference

The recorded matter mapping is

$$M(X,t)=k\left[\frac{C(X,t)}{C_0}\right]^\alpha.$$

Its interpretation depends on what C and M mean. The
[functional comparison](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md) distinguishes
local energy-equivalent density, vacuum tidal curvature and regional mass.
For the **recommended, not yet author-selected** GR reference

$$C_m=(G_{\mu\nu}+\Lambda g_{\mu\nu})n^\mu n^\nu,\qquad
\rho_{E,(n)}=\frac{c^2}{8\pi G}C_m,$$

with unit timelike observer n and Einstein's equation assumed, the mapping
reproduces this scalar identity for alpha=1 and k=c²C0/(8πG).
This is not an independent derivation of matter or a proof of full dynamical
equivalence. A scalar cannot by itself replace the entire metric/stress tensor.

**Thermodynamics:** the recovered intent places macroscopic thermodynamics
downstream of matter and interactions, while allowing a distinct candidate
geometric/information entropy. These quantities must not be silently conflated.
The collision illustration does not evolve gravitational wells or generate entropy.

## Start here

| Resource | Purpose |
|---|---|
| [2026 year-end dual-candidate synthesis](docs/EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md) | Complete executive ledger of all frozen 2026 Candidate A, Candidate B, Gaia DR4, JWST Bullet Cluster, and cosmology baseline results & SHA-256 hashes |
| [2025–2026 256-entry reference catalogue](knowledgebase/library/new_findings/EMRF_RELEVANCE_DIGEST_2026-12-25.md) | 256 cited 2025–2026 findings across 8 domains (`50` image entries, `26` blinded Candidate B entries) |
| [Dual-candidate program](docs/EMRF_DUAL_CANDIDATE_PROGRAM.md) | A and B side by side: claims, work done, uneven maturity and shared integrity rules |
| [Candidate A functional comparison](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md) | Definitions, units, conditional identity, counterexamples, recommendation and the option-2 SPARC test (section 11) |
| [Candidate B model contract](docs/engineering/CANDIDATE_B_MODEL_CONTRACT_DRAFT_2026-10-13.md) / [`v2-B` live results](docs/engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md) / [`v3` readiness](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md) | Restricted Higgs-portal model, frozen preregistrations, exact 6-flavor quark-box & external HEPData bounds |
| [Collision specification](docs/EMRF_COLLISION_CANDIDATE_SPECIFICATION.md) | Standard energy/entropy budget and the A/B candidate definitions |
| [Top-down theory/toolkit audit](docs/EMRF_TOP_DOWN_AUDIT_2026-10-08.md) | Theory-to-code gaps and case-by-case data requirements |
| [SPARC paper: PDF](paper/sparc_horizon_test.pdf) / [readable text](docs/SPARC_HORIZON_TEST_PAPER.md) | Six-page research draft; not submitted or peer reviewed |
| [Fresh SPARC results](docs/SPARC_FRESH_RESULTS.md) | Executed fits, sensitivity and numerical checks |
| [Regime evidence report](docs/REAL_DATA_REGIME_AUDIT.md) | All ten regimes and three horizons, including explicit blockers |
| [Archive recovery audit](docs/ANTIGRAVITY_RECOVERY_AUDIT.md) | Recovered meanings, historical artifacts, provenance and coverage limits |
| [Reproducibility guide](docs/REAL_DATA_REPRODUCIBILITY.md) | Commands, software assumptions and publication boundaries |
| [Model card](MODEL_CARD.md) / [status](STATUS.md) / [roadmap](ROADMAP.md) | Intended use, current results and remaining decisions |
| [Supported documentation site](https://kirklasalle.github.io/SpaceEntropyCompression/) ([source](docs/site/index.md)) | Tutorials, how-to guides, generated reference, explanations and support |
| [Support](SUPPORT.md) / [security](SECURITY.md) / [contributing](CONTRIBUTING.md) | User and developer help, private vulnerability reporting and contribution workflow |

## What has actually been computed

| Analysis | Result | Interpretation |
|---|---|---|
| SPARC conventional fixed-stellar RAR reference | a₀ = 1.2216 × 10⁻¹⁰ m/s² | Reproduction of a known acceleration scale, not a new discovery |
| SPARC nuisance profiles | 153 galaxies, 3,168 points; four interpolation laws | Penalized profiling, **not Bayesian marginalization** |
| Deep-bulge influence check | Removing UGC 06787 shifts the grid optimum from 1.60 to 0.90 × 10⁻¹⁰ m/s² | Independently refitted sensitivity; not grounds to discard that galaxy or declare new physics |
| DESI BAO flat-ΛCDM baseline | 12 means, full covariance; χ² = 12.7405 for 10 nominal degrees of freedom | A baseline fit, not EMRF cosmology |
| Pantheon+ flat-ΛCDM baseline | 1,590 rows, full STAT+SYS covariance; Ωm = 0.33158, χ² = 1402.919 for 1588 nominal degrees of freedom | Uncalibrated magnitude offset; **does not measure H₀** |
| Candidate A definition checks | Radiation/vacuum counterexamples and specified regional-energy identities | Exact-background mathematical checks, **not observations** |
| Candidate A option-2 SPARC test | Rejected: Delta_Q_cons = 98,216 (T1) and 100,067 (T2) against a threshold of 388.2; 124 and 111 of 153 galaxies individually need unseen mass | Preregistered, **not blind**; originally assistant-proposed, now authorized for investigation; rejects option 2 only |
| Candidate A all-option gates & Option-3 CUDA SPARC fit | 81 GR identity checks pass; Option-3 Amendments 2–3 clear all model-only gates (`V1 = 6.00e-4`, `V3 = 1.21e-3`, `V3b = 1.05e-15`); CUDA `float64` + TRF SPARC fit **rejected** (`ΔQ_cons = 263.53–307.78` vs `45.31` across 10 primary galaxies; `254.65–345.78` vs `32.91` across 6 CO galaxies) | Preregistered, non-blind test under frozen fit authorization `ce9ffb82…010b`; falsifies only this fixed power-law Option-3 operationalization and 2008 Leroy/SPARC source family |
| Live ESA Gaia DR4 wide binaries & `P > 20 yr` triples / Cassini | `19,114` DR4-matched pairs, `6,826` (`35.7%`) NSS inner multiples vetoed → `9,227` clean; high-`g_N` control `0.9752 ± 0.0097`, `low_test` `γ_hat = 1.0982 ± 0.0211` (`ΔBIC = +16.80`); `P > 20 yr` triples explain `59.3%` at `f_star = 0.125` (`4.20σ` smooth-EFE vs Cassini tension) | Observational DR4 reanalysis and Solar System consistency audit, **not** confirmation of Candidate A |
| Bullet Cluster 146-image JWST strong-lensing test | `55` conjugate families / `146` images (`34` Western Subcluster, `47.7"` BCG–X-ray offset): collisionless BCG centroids (`RMS = 2.16"`, `BIC = 715.0`) reject 85:15 baryon (`ΔBIC = +4,230.1`) & pure X-ray gas (`+4,671.2`); `M4` gas/BCG weight `0.000` | Preregistered strong-lensing centroid comparison (`53b88644…2d8c`); rejects purely local visible-baryon-proportionate lensing in 1E 0657-56 |
| 2026 cosmology, GW & strong-lensing baselines | `DESI DR2` (`Ωm = 0.2975`, `χ² = 10.27/11`), `DES-Dovekie` (`1,820` SNe, `Ωm = 0.3287`), `Union3` (`Ωm = 0.3559`), `GWTC-6.0` (`492` keys), `Euclid ECLIPSE` (`15,072` lenses) | Full-covariance standard ΛCDM / GR baselines (`baseline_only_not_EMRF`) |
| Candidate B ATLAS contour & global-`mu` rate likelihood | `κ_lo = 0.97591` (joint contour); `mu_hat = 1.054`, `κ_lo = 0.97059` (1D global-`mu` profile likelihood) | Preregistered upper bounds on `μ4`, not support for B |
| Candidate B CMS heavy-scalar, `v2-A-box`, `v2-B` & `v3` readiness | Tree-width CMS stronger at `3/12` pts; exact 6-flavor quark-box `v2-A-box` tighter at `2/12` core (`3/12` wide) pts (`6/12` destructive dip); live 5-archive `v2-B` gives `ins3124422` `HH` `κ_lo = 0.86712` (`12/12` pts), `ins3183548` `0.80076`, `156805` `0.68886`, `ins2942928` `H -> ttbar` `357.00 / 374.95 GeV` at `(1000, 300)`; `v3` cascade unitarity `8.32e-15` (`148.12 fb` `H1` peak at `(1000, 300)`) | Preregistered 95% CL upper bounds across separate experiments (never combined without official joint workspace; `candidate_confirmed: false`) |

SPARC grid intervals and objective differences remain conditional on the
likelihood, nuisance constraints and selection. Unknown correlated errors and
poor fit quality prevent promoting them to calibrated discovery significance.
Historical “5.4σ” and galaxy ΔBIC headlines are not current certified conclusions.
The main profile's forward/reverse numerical discrepancy was reduced to about
4.74 × 10⁻⁹ by explicitly searching the signed-gas floor branches.

The horizon hypothesis a₀=cH₀/(2π) remains a phenomenological question, not a
derived consequence or confirmed universal law. For the selected Candidate A,
a fit of an independently assumed MOND-like law does not validate the entire
compression framework.

## Ten regimes and three horizons: no artificial passes

| Case | Current scope |
|---|---|
| Sgr A* S-stars | Original multi-trajectory design preserved; authentic joint likelihood and specified C mapping remain missing |
| Solar System | Analytic high-acceleration behavior checked; 2026 Cassini/DE440 `≤ 2%` quadrupole limit enforced in joint wide-binary consistency tests (`4.20σ` tension for smooth unscreened EFE) |
| SPARC rotation curves | Authentic observations; conditional four-law comparisons, influence checks, and preregistered Option-2 (`153` galaxies) & 3-D Option-3 (`10` primary + `6` CO galaxies) rejections |
| SLACS & Euclid ECLIPSE lensing | Standard GR baseline utilities + `15,072` Euclid DR1 ECLIPSE strong-lens holdings pinned; covariant non-`α=1` slip prediction still required |
| Bullet Cluster | Legacy synthetic illustration remains labeled **NOT TESTED**; separately, preregistered 146-image JWST strong-lensing test (`53b88644…2d8c`) rejects 85:15 baryon (`ΔBIC = +4,230.1`) and pure X-ray gas (`+4,671.2`) centroids against collisionless BCG centroids |
| High-redshift disks | 2025–2026 JWST `z ~ 4–6.5` disk kinematics catalogued (`HIZ-015/016`); forward beam-smearing EMRF prediction still required |
| GW170817 & GWTC-6.0 | Luminal speed constraint + `492` GWTC-6.0 GWOSC event keys and `GW250114` Hawking area-law baseline catalogued; assigning `c` in code is not an independent EMRF derivation |
| Gaia DR4 wide binaries | Live ESA Gaia DR4 `/tap/async` cross-match executed (`19,114` pairs, `6,826` NSS inner multiples vetoed, 3-component mixture MLE `γ_low = 1.0982 ± 0.0211`) + `P > 20 yr` hierarchical-triple forward model (`59.3%` explained at `f_star = 0.125`) |
| Late-time expansion | Full-covariance flat-ΛCDM baselines across `Pantheon+`, `DESI DR1/DR2`, `DES-Dovekie` (`1,820` SNe), and `Union3`; no new EMRF expansion dynamics demonstrated |
| CMB | Template checks are not a physical perturbation-spectrum calculation |
| Quantum matter | Input-mass normalization is an identity, not independent particle-mass emergence |
| Black-hole entropy | Assumed quarter-area coefficient is not newly derived |
| Cosmic dawn | A prescribed collapse time does not predict a measured galaxy population |

“Not yet testable” identifies a missing equation, observable or data likelihood.
It means neither confirmation nor universal falsification. See the
[detailed top-down audit](docs/EMRF_TOP_DOWN_AUDIT_2026-10-08.md).

## Install and run

Run from the repository root in PowerShell. Use your existing environment if
already configured; otherwise:

```powershell
git clone https://github.com/kirklasalle/SpaceEntropyCompression.git
Set-Location SpaceEntropyCompression
python -m venv emergent_matter_model\.venv
& .\emergent_matter_model\.venv\Scripts\python.exe -m pip install -e ".\emergent_matter_model[dev]"
& .\emergent_matter_model\.venv\Scripts\python.exe -m pytest emergent_matter_model -q
```

**Software validation:** the cross-platform CI matrix runs supported software,
interface, knowledge, scientific-regression, and documentation checks. Some
tests exercise synthetic fixtures or document structure; passing tests do not
measure empirical support. Optional observed-data artifact checks may skip when
their inputs have not been downloaded.

### Real-data workflows

```powershell
# Download and authenticate SPARC; fail if cached/extracted bytes have changed
& .\emergent_matter_model\.venv\Scripts\python.exe emergent_matter_model\fetch_real_data.py --sparc

# Fresh four-law profiles and deterministic sensitivity diagnostics
& .\emergent_matter_model\.venv\Scripts\python.exe tools\run_sparc_profile_validation.py --step 0.05
& .\emergent_matter_model\.venv\Scripts\python.exe tools\check_sparc_influence.py

# Public-source gauntlet, DESI covariance baseline and explicit blockers
& .\emergent_matter_model\.venv\Scripts\python.exe tools\run_real_data_gauntlet.py

# Requires the manually downloaded Pantheon+ files described below
& .\emergent_matter_model\.venv\Scripts\python.exe tools\fit_pantheon_real_covariance.py
```

Raw observations live in the git-ignored `data\external` directory and are
not bundled into the source repository. The Pantheon+ command expects
`Pantheon+SH0ES.dat.txt` and `Pantheon+SH0ES_STAT+SYS.cov.txt` there, preserves
their original bytes, and verifies them against the pinned official release.
Download them from the [collaboration's distances/covariance directory](https://github.com/PantheonPlusSH0ES/DataRelease/tree/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR).
The extra `.txt` suffixes match the manually ingested files; retain the exact names
for this entry point. Covariance rows must stay aligned with the measurement table.

### Mathematical and evidence checks

```powershell
# No observational evidence is generated by these algebra checks
& .\emergent_matter_model\.venv\Scripts\python.exe tools\check_candidate_a_definitions.py
# Preregistered, not-blind falsification test of Candidate A option 2 on pinned SPARC data
& .\emergent_matter_model\.venv\Scripts\python.exe tools\evaluate_candidate_a_sparc_baryonic.py
# Selected Candidate B benchmark algebra; stipulated probes, no likelihood
& .\emergent_matter_model\.venv\Scripts\python.exe tools\check_candidate_b_definitions.py
& .\emergent_matter_model\.venv\Scripts\python.exe tools\prepare_candidate_b_test.py
# Preregistered conditional compatibility check; needs the pinned HEPData files
& .\emergent_matter_model\.venv\Scripts\python.exe tools\evaluate_candidate_b_atlas_contour.py
# Extended B tests: ATLAS global-mu likelihood bound and CMS-HIG-24-002 comparison
& .\emergent_matter_model\.venv\Scripts\python.exe tools\evaluate_candidate_b_higgs_rate_likelihood.py
& .\emergent_matter_model\.venv\Scripts\python.exe tools\evaluate_candidate_b_cms_resonance.py
& .\emergent_matter_model\.venv\Scripts\python.exe tools\check_compression_claims.py

# Verify preserved archive copies and graph references without private IDE access
& .\emergent_matter_model\.venv\Scripts\python.exe tools\verify_antigravity_recovery.py

# December 2026 unified CLI runners (78 registered commands; verify with `emrf doctor`)
& .\emergent_matter_model\.venv\Scripts\emrf.exe doctor
& .\emergent_matter_model\.venv\Scripts\emrf.exe run validate-candidate-a-option3-amendment3
& .\emergent_matter_model\.venv\Scripts\emrf.exe run evaluate-candidate-a-option3-sparc
& .\emergent_matter_model\.venv\Scripts\emrf.exe run analyze-gaia-dr4-wide-binaries
& .\emergent_matter_model\.venv\Scripts\emrf.exe run evaluate-gaia-dr4-triples-cassini
& .\emergent_matter_model\.venv\Scripts\emrf.exe run evaluate-bullet-cluster-jwst-lensing
& .\emergent_matter_model\.venv\Scripts\emrf.exe run evaluate-candidate-b-v2a-exact-box
& .\emergent_matter_model\.venv\Scripts\emrf.exe run evaluate-candidate-b-v2b
& .\emergent_matter_model\.venv\Scripts\emrf.exe run evaluate-candidate-b-v3-hh
```

Publication generation and local LaTeX build instructions are in the
[reproducibility guide](docs/REAL_DATA_REPRODUCIBILITY.md). No IBM Quantum
account access or quota is required. Read legacy scripts' evidence warnings
before interpreting their output.

## Repository map

| Location | Contents |
|---|---|
| [emergent_matter_model](emergent_matter_model/) | Physics utilities, phenomenological models, API/demo code and software tests |
| [tools](tools/) | Real-data runners, evidence checks, document/build and recovery tools |
| [results](results/) | Versioned derived outputs, convergence diagnostics and provenance |
| [paper](paper/) | Current SPARC manuscript plus clearly distinguished historical drafts |
| [docs](docs/) | Audits, candidate specifications, correction history and reproducibility |
| [knowledgebase](knowledgebase/) | Qualified graph, source-linked claims and historical references |
| [.mcp](.mcp/) | Repository-owned, read-only local MCP servers (`emrf_workspace`, `science_data`) and unit tests |
| [data/synthetic](data/synthetic/) | Quarantined software fixtures, **not observations** |
| [recovered archive](docs/archive/antigravity_recovery/) | Historical drafts/code/logs/images, with hash manifest and warnings |

Archived scripts are not executed during recovery. Old task/status counts,
audio praise, synthetic screenshots and historical “validated” graph entries
are not independent scientific evidence. The
[recovery audit](docs/ANTIGRAVITY_RECOVERY_AUDIT.md) states what was searched and
what could not be established from the incomplete IDE archive.

## Next scientific decisions

**Candidate A:** Kirk authorized investigation of all three `C_m` options, not
selection of a single final theory. Option 1 is a conditional GR identity;
Option 2 (`153` SPARC galaxies) and the fixed power-law Option-3 operationalization
on the 2008 Leroy/SPARC 3-D parametric family (`10` primary + `6` CO galaxies,
[fit artifact](results/candidate_a_option3_sparc_fit_2026-12-25.json) `1aaa2ac3…2fe6`
under [Amendment 3](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json)
and [fit authorization](knowledgebase/candidate_a_option3_fit_authorization_2026-12-25.json))
are both quantitatively **rejected**, and the 146-image JWST Bullet Cluster
strong-lensing test ([artifact](results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json))
rejects local visible-baryon-proportionate lensing centroids (`ΔBIC = +4,230.1`).
Next open Candidate A milestones:
1. **Option-3 `v2` Multi-Gaussian Expansion (`MGE`):** Ingest public tabular 2026
   deep-HI (`MHONGOOSE` / `FEASTS`, `GAL-001/002`) and spatially resolved
   `α_CO(r)` (`Metal-THINGS`, `GAL-004`) profiles using the non-negative NNLS
   MGE deprojection prototype ([artifact](results/candidate_a_option3_v2_mge_prototype_2026-12-25.json)).
2. **Covariant lensing & thermodynamic closure:** Derive a covariant metric slip
   and an *a priori* thermodynamic state suppression law predicted from measured
   X-ray `T_X, n_e` before fitting cluster strong lensing.

**Candidate B:** Six preregistered stages (`v1` contour, `v1` global-`mu` +
tree-width CMS `ZZ`, `v2-A` 1-loop, `v2-A-box` exact 6-flavor quark-box, live
5-archive `v2-B` external HEPData profile likelihoods, and blinded `v3` resonant
`X -> HH / HY` cascade readiness) are complete (`bounds only, never confirmation`).
Restricted STXS remains closed as redundant with global-`mu`. Next open
Candidate B steps:
1. **Optional live `v3` resonant `X -> HH / HY` ingestion:** Download any of the
   8 INSPIRE-verified spin-0 resonant `HH/HY` HEPData `.zip` archives listed in
   [CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md)
   via a standard browser into `data/external/candidate_b/raw/` and run
   `emrf run evaluate-candidate-b-v3-hh` (testing the `148.12 fb` single narrow
   `H1@306.1 GeV` peak at `(1000, 300)` and `55.86 fb` `H2@318.7 GeV` peak at
   `(100, 300)`).
2. **Broader geometric connection:** Connect the restricted `S^1` Higgs-portal
   benchmark back to the macroscopic collision energy/entropy exchange ledger.

## Contributing and research integrity

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[validation protocol](docs/REAL_DATA_VALIDATION_PROTOCOL.md).
Contributions should separate recovered author intent, standard physics, new
assumptions, software tests and observational findings. Report failures, missing
data, optimizer instability and non-identifiability explicitly.
Independent domain-expert review remains necessary before submission.

The [community ethics charter](docs/COMMUNITY_ETHICS.md) records Kirk's values.
Ethical commitments and careful software engineering are valuable; neither
constitutes physical evidence.

## Citation, versions and historical releases

Use [CITATION.cff](CITATION.cff) for version 1.0.0 citation metadata and include
the **commit you actually used**. A software release certifies the documented
engineering and verification gates; it is not peer review or proof of every
physics hypothesis. Earlier release bundles refer to historical snapshots.

```bibtex
@software{lasalle_emrf_1_0_0,
  author = {LaSalle, Kirk},
  title = {Emergent Matter Research Framework (EMRF)},
  version = {1.0.0},
  doi = {10.5281/zenodo.23304395},
  url = {https://github.com/kirklasalle/SpaceEntropyCompression/tree/v1.0.0},
  note = {Research software; release certification is not physical confirmation}
}
```

The [1.0.0 Zenodo archive](https://doi.org/10.5281/zenodo.23304395) is the
version-specific citable record. The historical DOI
`10.5281/zenodo.23197308` and old GitHub releases predate important
corrections and do not identify 1.0.0. Historical release notes receive
correction notices where access permits; original tags/assets are preserved.

## Selected references

- [Lelli, McGaugh & Schombert (2016): SPARC](https://arxiv.org/abs/1606.09251).
- [McGaugh, Lelli & Schombert (2016): radial acceleration relation](https://arxiv.org/abs/1609.05917).
- [Li et al. (2018): individual SPARC fits](https://arxiv.org/abs/1803.00022).
- [Brown & York: quasi-local energy](https://arxiv.org/abs/gr-qc/9209012).
- [Hayward: gravitational energy in spherical symmetry](https://arxiv.org/abs/gr-qc/9408002).
- [Jacobson (1995): thermodynamics of spacetime](https://arxiv.org/abs/gr-qc/9504004).
- [Markevitch & Vikhlinin: cluster shocks and cold fronts](https://arxiv.org/abs/astro-ph/0701821).

These are precedents and data/method references, not endorsements of EMRF.
Full context and source-verification limits are recorded in the linked audits.

## License and authorship

[MIT License](emergent_matter_model/LICENSE). Copyright (c) 2026 Kirk LaSalle.
Kirk LaSalle is the principal investigator and author of the research hypothesis.
AI assistance has contributed to implementation, documentation and audits;
AI-generated claims require the same scrutiny as any other scientific claim.
