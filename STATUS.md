# EMRF current status

Research selection updated October 16, 2026; engineering audit updated November 3, 2026; Candidate A option-3 model-only sensitivity validation updated November 5, 2026; engineering hardening updated November 24, 2026; **2025–2026 256-entry catalogue, Candidate A Option-3 CUDA SPARC fit (`Action 1B`), live ESA Gaia DR4 wide-binary NSS mixture test (`Action 2`) + long-period triples/Cassini consistency (`Track 3A`), Bullet Cluster 146-image JWST strong-lensing test (`Track 3B`), Candidate B exact 6-flavor quark-box `v2-A-box` (`Action 3A`), live 5-archive `v2-B` external HEPData evaluation (`Action 3B`), and blinded `v3` resonant `X -> HH / HY` cascade readiness (`Track 2`) updated December 25–31, 2026.** A and B run concurrently. This replaces the old all-green dashboard; historical
versions remain in Git history and the [correction archive](docs/archive/antigravity_recovery/README.md).

| Area | Current state |
|---|---|
| Research direction | Organized as **4 strictly separated [research sections (I–IV)](docs/EMRF_SECTIONED_RESEARCH_CHARTER.md)** (I: Candidate A, II: Candidate B, III: Agnostic Cosmology Testbed, IV: [Conceptual Origin Sandbox](docs/research/SECTION_IV_CONCEPTUAL_ORIGIN_SANDBOX.md)); neither A nor B is paused or confirmed |
| Candidate A | Kirk authorized testing all three C_m options, choosing the full-density route for option 3; not selection of one final theory |
| Candidate A option 1 | 81 fluid/observer/normalization checks plus vacuum checks pass; conditional GR consistency, not independent empirical confirmation |
| Candidate A SPARC test | Frozen option-2 test remains **rejected**: Delta_Q_cons = 98,216 (T1) and 100,067 (T2) against 388.2 in 153 galaxies. All 6,621 result fields reproduced within frozen tolerances. Original assistant-proposed provenance preserved; testing is now author-authorized. Not blind; option 2 only |
| Candidate A option 3 | Frozen [v1 protocol](knowledgebase/candidate_a_option3_reconstruction_protocol.json) (`CD9687DD…16270518`, V3 `2.27% > 0.5%`) and Kirk-approved [amendment 1](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_1_segmented_quadrature.json), [amendment 2](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json) (`5d86a74d…b0f5`), and [amendment 3](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json) (`b3d0223c…026c`) passed all model-only gates (`all_model_only_gates_passed: true`, V1 `6.004e-4`, V3 `1.212e-3`, V3b `1.050e-15`; [amendment 3 artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json)). Under frozen [fit authorization](knowledgebase/candidate_a_option3_fit_authorization_2026-12-25.json) (`ce9ffb82…10b`), the CUDA `float64` + exact TRF SPARC fit ([fit artifact](results/candidate_a_option3_sparc_fit_2026-12-25.json), `1aaa2ac3…2fe6`, pre-velocity V3b `5.327e-14`) is **rejected**: primary 10-galaxy sample (`267` pts) `ΔQ_cons = 307.78 / 300.13` (low T1/T2) and `266.84 / 263.53` (high T1/T2) vs `45.31` (`ΔQ_nested = 4,338–4,630`); independent 6-galaxy CO sample (`162` pts) **rejected** (`254.65–345.78` vs `32.91`). Rejection applies only to this fixed power-law Option-3 operationalization and 2008 Leroy/SPARC source family |
| GPU resource | GTX 1050 Ti, 4 GiB dedicated VRAM, float64 CuPy/CUDA-12 path verified; optional `gpu` extra and [runbook](docs/site/development/gpu-compute.md). Fused CUDA `float64` analytical-Jacobian LM solver ([option3_cuda_batch_lm.py](tools/option3_cuda_batch_lm.py)) + exact `scipy` TRF polish completed the full Action 1B Stage 2–3 SPARC fit in `7,149.0 s` (`1h 59m 09s`) with `max |Q_cheb - Q_exact| = 9.73e-11` |
| Candidate B first test | Restricted quadratic bulk-scalar Higgs portal with exact mass matching and lower-bound widths; preregistered ATLAS joint-contour check gives conditional compatibility and mu4 bounds |
| Candidate B extended tests | `v1` extended: ATLAS global-mu likelihood gives `kappa_lo = 0.97059`; tree-width CMS-HIG-24-002 stronger at `3/12` points. `v2-A-box` ([prereg](knowledgebase/candidate_b_v2a_exact_box_preregistration.json) `792f812e…2807` + [amendment 1](knowledgebase/candidate_b_v2a_exact_box_preregistration_amendment_1_bw_quadrature.json) `b29aceb8…7d21`, exact 6-flavor Passarino–Veltman `gg -> ZZ` quark-box continuum; [artifact](results/candidate_b_v2a_exact_box_test_2026-12-25.json) `21d0d80e…1ac70`): `2/12` core (`3/12` wide) tighter than ATLAS rate bounds; `6/12` show net destructive interference. `v2-B` ([prereg](knowledgebase/candidate_b_v2b_external_hepdata_preregistration.json) `9082c073…8402`; [live Dec 31 artifact](results/candidate_b_v2b_external_hepdata_test_2026-12-31.json) `d5822a5c…c16e`; [report](docs/engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md)): evaluated 5 manually downloaded HEPData archives (`ins3161000` confirmed `v1`; joint ATLAS+CMS `HH` `ins3124422` `κ_lo = 0.86712` across `12/12` points; CMS Dec 2026 off-shell `ZZ+WW` `ins3183548` `κ_lo = 0.80076`; ATLAS NSBI `156805` `κ_lo = 0.68886`; CMS heavy `H -> ttbar` `ins2942928` `357.00 / 374.95 GeV` at `(1000, 300)`). All are bounds, never confirmation of B |
| Candidate B data gate | All 9 Candidate B local archives (`130266`, `ins2104706`, `ins3161000` v1, HXSWG `r30`/`r16`, `ins3183548`, `156805`/`ins2854934`, `ins2942928` v2, `ins3124422`) are SHA-256 pinned in [data_catalog.json](knowledgebase/library/data_catalog.json) and verified in `ContentAddressedStore`. Restricted-model 36-bin STXS remains closed as redundant with global-`mu`. `SEALED_candidate_b_outcome_values_2026-12-25.md` (`e8939fcd…1dff3`) remains byte-identical (`sealed_file_opened: false` in automated evaluators). `v3` resonant `X -> HH / HY` cascade protocol ([prereg](knowledgebase/candidate_b_v3_resonant_hh_cascade_preregistration.json) `3a321031…4271`; [readiness artifact](results/candidate_b_v3_resonant_hh_readiness_2026-12-31.json) `24550531…711e`; [report](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md)) is frozen with exact unitarity (`8.32e-15`) and synthetic NWA-gated verification passing (`148.12 fb` single `H1` peak at `(1000, 300)`, `55.86 fb` `H2` peak at `(100, 300)`), awaiting optional manual browser download of 8 INSPIRE-verified HEPData archives |
| Exact C definition | Observer Einstein-curvature projection authorized for investigation under all three options; no unique final law selected |
| Matter/thermodynamics theorem | Not established; conditional GR identities are not origin-of-matter proofs |
| Real-data analyses | SPARC four-law profiling/influence checks; live ESA Gaia DR4 wide-binary 3-component mixture test ([artifact](results/real_data_followup/gaia_dr4_wide_binary_mixture_test_2026-12-25.json), `24d41f21…7556`: `6,826` NSS inner multiples vetoed, high-`g_N` control `0.9752 ± 0.0097`, low-`g_N` `1.0982 ± 0.0211`, `ΔBIC = +16.80`) + long-period (`P > 20 yr`) hierarchical-triple & 2026 Cassini/DE440 consistency test ([artifact](results/real_data_followup/gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json), `7ea58b5b…1f5`: best-fit `f_star = 0.125` explains `59.3%` of post-NSS boost under Newtonian gravity; smooth EFE without triples in `4.20σ` tension with Cassini); full-covariance `Pantheon+`, `DESI DR1/DR2`, `DES-Dovekie`, `Union3`, `GWTC-6.0`, `Bullet Cluster JWST SL`, and `Euclid DR1 ECLIPSE` baselines executed (`34` catalog datasets, `21 existing_holding`, `65` store-verified holdings; [drill](knowledgebase/library/drills/restore-2026-12-31.json)) |
| Ten regimes / three horizons | Evidence matrix completed; missing predictions/data likelihoods remain not yet testable |
| Collision module | Legacy synthetic illustration remains labeled `NOT TESTED` (no moving-well/entropy evolution); separately, preregistered 146-image JWST Bullet Cluster strong-lensing test ([protocol](knowledgebase/bullet_cluster_jwst_strong_lensing_protocol_2026-12-31.json) `53b88644…2d8c`, [artifact](results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json)) rejects 85:15 baryon-proportionate (`ΔBIC = +4230.1`) and pure X-ray gas (`ΔBIC = +4671.2`) centroids against collisionless BCG centroids (`RMS = 2.16"`, `M4` gas/BCG weight `0.000`) |
| Recovered history | 47 copy/reference/extract records hash-verified; qualified graph (`124` nodes, `148` edges) and original meanings preserved |
| Frontier 1 (`v1`–`v4`, Section III, agnostic) | Strictly independent of A and B (`candidate_a_b_agnostic: true`, `candidate_confirmed: false`). **`v1`** (`3f0fa19`) falsified `M2` Timescape (`+75.021`) & `M3A_zero_const` (`+245.084`). **`v2`** (`d0ce602`) added `Planck PR4` CMB (`CAMB 1.6.0` `< 7e-6`), falsified `M3B` (`DM -> DE`, `+13.115`), snapped `M3A` to `δ = 1.00047` (`+5.135`). **`v3`** ([report](docs/research/FRONTIER1_V3_STAGE3_PERTURBATIONS_GROWTH_REPORT_2026-12-31.md)) **falsified `M4a`** (`c_eff² ≤ 1.0e-6` bound) & **`M5`** (`+12.451`), flagged `M4b` in tension (`+4.843`), left `M3A` surviving (`+0.173`/`+2.887`). **`v4`** ([artifact](results/real_data_followup/frontier1_v4_fdm_wave_dark_matter_2026-12-31.json), [report](docs/research/FRONTIER1_V4_FDM_WAVE_DARK_MATTER_REPORT_2026-12-31.md)) quantifies pure-FDM's **Catch-22** (`0/23` masses solve both dwarf cores and Ly-`α`/UFD bounds; mixed `f_ψ ≤ 0.01–0.10` below `10^-26 eV`) and logs Bianconi `GfE` honestly as `deferred_theoretical_closure_not_fabricated` |
| Software tests | **716+ passed, 2 skipped** (`-m "not golden"`) as of December 31, 2026 (`82` registered CLI commands, `65` verified `ContentAddressedStore` holdings, **6/6** `.mcp` unit tests, **5/5** JavaFX Maven tests). Software checks, not physical confirmation |
| Engineering checks | Focused Ruff rules, `mypy -p emrf` (`42` source files clean), strict MkDocs build, generated-reference check, JavaFX tests, isolated wheel smoke test, release metadata, knowledge graph, CLI doctor, and `pip check` passed (November 24, 2026). The full default Ruff profile still reports pre-existing legacy style/import debt; see the [audit](docs/site/development/project-audit-2026-11-03.md) |
| Paper | [Six-page SPARC PDF](paper/sparc_horizon_test.pdf), compiled research draft; no submission |
| Publication | Current `main` documentation; no new tag or Zenodo deposit implied |

## Read current evidence

- [Dual-candidate program (A and B)](docs/EMRF_DUAL_CANDIDATE_PROGRAM.md)
- [Candidate A comparison](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md)
- [Candidate A option-2 SPARC test](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md#11-preregistered-sparc-test-of-option-2)
- [Candidate A all-option gates](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md#12-all-three-options-authorized-full-density-gates)
- [Selected Candidate B test contract](docs/engineering/CANDIDATE_B_MODEL_CONTRACT_DRAFT_2026-10-13.md#16-selected-research-program-and-first-test)
- [Candidate B extended tests](docs/engineering/CANDIDATE_B_MODEL_CONTRACT_DRAFT_2026-10-13.md#17-extended-tests-higgs-rate-likelihood-and-cms-direct-resonance-comparison)
- [Candidate A option-3 source audit](docs/EMRF_CANDIDATE_A_OPTION3_SOURCE_AUDIT_2026-11-04.md)
- [Candidate B STXS feasibility draft](docs/engineering/CANDIDATE_B_STXS_FEASIBILITY_DRAFT_2026-11-04.md)
- [Candidate A option-3 reconstruction specification](docs/EMRF_CANDIDATE_A_OPTION3_RECONSTRUCTION_SPEC_2026-11-04.md) and [frozen protocol](knowledgebase/candidate_a_option3_reconstruction_protocol.json)
- [Top-down audit](docs/EMRF_TOP_DOWN_AUDIT_2026-10-08.md)
- [Fresh SPARC results](docs/SPARC_FRESH_RESULTS.md)
- [Pantheon+ output](results/real_data_followup/pantheon_baseline.json)
- [Regime assessment](docs/REAL_DATA_REGIME_AUDIT.md)
- [Reproducibility](docs/REAL_DATA_REPRODUCIBILITY.md)
- [Engineering and documentation audit](docs/site/development/project-audit-2026-11-03.md)
- [GPU resource, reproducibility and validation limits](docs/site/development/gpu-compute.md)

## Known limits

The SPARC inference is penalized profiling, not Bayesian marginalization.
Profile widths are not calibrated discovery significances. Removing UGC 06787
strongly changes the deep-bulge subset result. Legacy classification APIs,
templates and figures may still overstate their scientific interpretation;
use the current reports and [model card](MODEL_CARD.md), not old verdict strings.

The current test run does not claim strict whole-repository lint/type coverage,
independent peer review, or completion of every scientific test. No private IDE
archive or raw observational cache is required to read the public reports.

## November 5 publication verification

The focused reconstruction, GPU, knowledge and report tests passed **53 tests**.
Strict MkDocs, focused Ruff and projection-validator mypy checks passed.
The [projection recheck](results/candidate_a_option3_projection_recheck_2026-11-05_r2.json)
has SHA-256 `951448be4cb1dd819f0c4f072f87f997433e30cbb577fe4364ad59c3ee6f2d41`;
the frozen source protocol and amendment hashes remain unchanged. These are
software and model-only checks, not physical confirmation or fit authorization.

The publication PR's full CI identified a missing CLI/API registry entry for
the new model-only validator. The entry and a help-execution regression test
were added without modifying the validator, frozen protocols, or artifacts.
After that integration fix, **81** CLI/API, reconstruction/GPU, and knowledge
tests passed; strict MkDocs, generated-reference freshness, focused lint, and
whitespace checks also passed. The CUDA-path-detection warning remains explicit.
Direct publication to `main` is restricted to pull requests with linear history
and all required checks; [PR #49](https://github.com/kirklasalle/SpaceEntropyCompression/pull/49)
tracks this publication.

## November 24 engineering hardening verification

Following the Principal-Engineer due-diligence remediation across Waves 1–3,
post-final-edit software verification passed cleanly (all checks remain
engineering and software-correctness verification, not empirical confirmation):

- **Python `3.12.10` non-golden suite (`pytest -m "not golden"`):** **672 passed, 2 skipped, 1 deselected** (`190.70s`, CI-constrained dependencies including Hypothesis `6.168.5`). Skipped: Windows symlink privilege test (`tests/test_data_store.py`) and optional GPU check (`EMRF_TEST_GPU!=1`); deselected: golden suite (`tests/golden/test_golden_results.py::test_real_data_pipelines_match_golden_results`).
- **Python `3.10.0` local suite:** **658 passed, 2 skipped, 2 deselected** when excluding the 3 Hypothesis/Schemathesis items affected by CPython `3.10.0` `bpo-45662`; `emrf doctor --json` emits the explicit `bpo-45662` runtime warning.
- **Static typing, lint, docs & packaging:** `mypy --config-file pyproject.toml -p emrf` clean (`42` source files), focused `ruff` checks clean, `tools/generate_docs_reference.py --check` clean, `tools/validate_release_metadata.py` clean (`1.0.0`), `mkdocs build --strict` clean, isolated `emergent_matter_model-1.0.0-py3-none-any.whl` build + `emrf doctor` (`60` commands, `HEALTHY`) + `emrf kb validate` (`96` nodes, `113` edges) clean.
- **JavaFX & MCP:** `5/5` Maven JUnit tests pass in `emergent_matter_model/javafx_client` (`BUILD SUCCESS`); `6/6` `.mcp/tests/test_emrf_mcp.py` unit tests pass after decoupling the external `.mcp` submodule and ImpressionCore directive files (`docs/archive/antigravity_recovery/**` preserved).
- **Provenance preservation:** All seven SHA-256 provenance- and recovery-locked files (`black_hole_horizon_entropy.py`, `pantheon_inference.py`, `sparc_real_analysis.py`, `sparc_marginalized_a0.py`, `fetch_real_data.py`, `evaluate_candidate_a_all_options.py`, `evaluate_candidate_b_cms_resonance.py`) remain byte-identical to `HEAD`; `verify_antigravity_recovery.verify()` verified all `47` preserved records and `2` derived extracts.

## December 25, 2026 new-findings catalogue & readiness checkpoint

Software, literature-catalogue, model-only, theory-only, blinded-metadata, and
standard-cosmology baseline outputs only — **not empirical confirmation of
Candidate A or Candidate B**, and **no fit authorized**:

- **Reference catalogue (`knowledgebase/library/new_findings/`):** **256** cited
  entries across 8 domains (January 2025 – December 25, 2026), **50** image-bearing
  entries, **26** blinded Candidate B entries (`SEALED_candidate_b_outcome_values_2026-12-25.md`),
  `0` QA warnings, `0` redirect URLs, `0` blinding leaks. Companion synthesis:
  [EMRF_RELEVANCE_DIGEST_2026-12-25.md](knowledgebase/library/new_findings/EMRF_RELEVANCE_DIGEST_2026-12-25.md).
- **Candidate A Option-3 Draft Amendment 2 (`fit_authorized: false`):** Strictly
  opt-in `truncate_nondecaying_outer_tails` added to `tools/candidate_a_option3_reconstruction.py`
  (defaults preserve frozen-v1/Amendment-1 behavior). Model-only checks
  ([artifact](results/candidate_a_option3_amendment2_draft_check_2026-12-25.json))
  reproduce all `11/20` strict v1 outer-tail failures and `8` negative raw Abel
  bulges, then pass `20/20` truncated outer-tail (`1.02e-8`), `20/20` PAVA
  non-negative spherical-bulge (`6.00e-4`), and `20/20` `GAL-006` DM-free CO
  scale-height (`79.1 pc` vs `64.0 pc`) cases without parsing observed velocities.
  Source matrix: [EMRF_CANDIDATE_A_OPTION3_2026_SOURCES_QUALIFICATION.md](docs/EMRF_CANDIDATE_A_OPTION3_2026_SOURCES_QUALIFICATION.md).
- **Candidate A Gaia DR4 & astrometry (`synthetic` vs `real_epoch` benchmark):**
  Added real-schema Gaia DR4 `EPOCH_ASTROMETRY` loader and Thiele–Innes along-scan
  predictor to `emergent_matter_model/fit_astrometry.py`. Evaluated on real 79
  AGIS-accepted transits (`697` CCDs, source `33951441597212928`;
  [benchmark](results/gaia_dr4_epoch_astrometry_benchmark_2026-12-25.json), max
  Kepler residual `3.55e-15 rad`). Draft DR4 wide-binary protocol
  ([gaia_wide_binary_dr4_v1_draft.json](research/preregistrations/gaia_wide_binary_dr4_v1_draft.json))
  remains `blinded: true, fit_authorized: false`; synthetic 3-component
  mixture-likelihood recovery benchmark
  ([artifact](results/gaia_dr4_mixture_likelihood_synthetic_benchmark_2026-12-25.json))
  passes (`naive_bias = +0.1583` vs `mle_bias = +0.0046 ± 0.00396` on Newtonian
  with 25% triples).
- **Candidate B blinded readiness & theory-only upgrades (`outcome_values_read: false`):**
  Blinded metadata audit ([artifact](results/candidate_b_blinded_data_readiness_2026-12-25.json))
  confirms DataCite `4/4`, INSPIRE `6/6`, no `pyhf` workspaces in local pinned
  CMS-HIG-24-002 v1 zip, and no HEPData links yet posted on `HIGP-2025-16` /
  `HIGP-2025-20`. Five `hepdata.net` records remain pending manual browser check
  (Chrome remote debugging unavailable; never bypassing Cloudflare). Draft v2
  protocol ([candidate_b_v2_interference_and_likelihood_preregistration_draft.json](knowledgebase/candidate_b_v2_interference_and_likelihood_preregistration_draft.json))
  awaits PI review. Theory-only one-loop partial-width & coherent `gg -> ZZ`
  interference calculator (`tools/candidate_b_interference_and_loops.py`;
  [artifact](results/candidate_b_interference_and_loops_theory_benchmark_2026-12-25.json))
  reproduces `Gamma_SM(125.25 GeV) = 4.303 MeV` smoothly through `3000 GeV` and
  estimates ~`+14.5%` to `+15.3%` fractional interference shift on the benchmark
  resonance window (proxy continuum amplitude).
- **Data catalog & baseline upgrades (`baseline_only_not_EMRF`):** Curated and
  packaged `data_catalog.json` updated to **30 datasets** (**17 `existing_holding`**,
  **13 `planned`**), byte-identical parity, with newly pinned holdings imported
  into `ContentAddressedStore` and verified via recovery drill
  (`knowledgebase/library/drills/restore-2026-12-25.json`). Full-covariance
  flat-ΛCDM baselines ([artifact](results/real_data_followup/regime_baseline_upgrades_2026-12-25.json)):
  **DESI DR2 BAO** `Omega_m = 0.2975` (`chi2 = 10.271 / 11`), **DES-Dovekie**
  `Omega_m = 0.3287` (`chi2 = 1631.77 / 1819`), **Union3** `Omega_m = 0.3559`
  (`chi2 = 23.958 / 21`), **GWOSC GWTC-6.0** `492` event keys (incl. `GW250114`),
  **Bullet Cluster** `146` JWST SL rows, **Euclid DR1 ECLIPSE** `26,662` rows.

## December 25, 2026 — Path 1A, Path 1B & Candidate B v2-A execution

- **Candidate A Option 3 — Path 1A (Amendment 2 frozen, `fit_authorized: false`):**
  Kirk approved freezing [Amendment 2](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json)
  (SHA-256 `5d86a74d1b403c07d4ab2f65aa78e3a5bfbff3df7b5ff5ebd1de41ccbb79b0f5`).
  Full model-only validation ([artifact](results/candidate_a_option3_amendment2_full_validation_2026-12-25.json),
  SHA-256 `c9a04b77…1d2f`, `693.9s` on GTX 1050 Ti float64 + CPU):
  - **V1 PASS:** `60/60` live + `180/180` unchanged built (`240/240` valid), worst error `6.004e-4 < 1e-3`.
  - **V2 PASS** (no second helium factor).
  - **V3b PASS:** GPU vs CPU float64 `1.167e-15 < 1e-10` across `50` cases.
  - **V4 PASS:** `reported_model_only` (`20/20`, `0` failures; `Vobs`/`errV` never parsed).
  - **V5 COMPLETE (`12/12` variants):** both repaired variants report all `180/180` cases.
  - **V3 PARTIAL FAIL under Amendment 2 (`all_model_only_gates_passed: false`):** PAVA `spherical_inner_bulge` passes **`60/60`** (max `1.212e-3 < 0.005`), whereas `outer_exponential_tails` exceeded `0.005` on **`6/60` `DDO154` cases** (max **`8.171e-3`**) because omitting `source.cutoff_pc` (`1456.28 pc`) from radial breakpoints integrated a single infinite-tail panel across truncated HI's step drop beyond `radii[-1]` (`1315.35 pc`).
- **Candidate A Option 3 — Action 1A (Amendment 3 frozen, all model-only gates green, `fit_authorized: false`):**
  Kirk approved freezing [Amendment 3](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json)
  (SHA-256 `b3d0223cf42f2974b0c7d7b7df7646c20fe48e10f9d3a1164314aae4ecc2026c`), activating opt-in `split_tail_at_cutoff=True` under `outer_exponential_tails` while keeping frozen v1, Amendment 1, and Amendment 2 byte-identical. Full GTX 1050 Ti + CPU validation ([artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json), SHA-256 `062a02bbb3599403601c6a91c2e0afbffb6c76f9d9546931c714992b8642adc6`, `657.6s`): **`all_model_only_gates_passed: true`** (`fit_ready_for_pi_execution_order: true`, `fit_authorized: false`, `observed_velocities_parsed: false`), with **`DDO154` V3 reduced ~`78x` to `1.046e-4`**, global V3 **`120/120` pass** (`max 1.212e-3 < 0.005`), V1 `240/240` (`6.004e-4`), V2 `true`, V3b `50/50` (`1.050e-15`), V4 `20/20` (`reported_model_only`), and V5 `12/12` variants (`180/180` on both repaired variants). Ready for explicit PI decision on Action 1B (first observational SPARC fit).
- **Candidate A Option 3 — Path 1B (MGE prototype & v2 draft):**
  Implemented strictly non-negative NNLS Multi-Gaussian Expansion ([candidate_a_option3_mge.py](tools/candidate_a_option3_mge.py) →
  [prototype artifact](results/candidate_a_option3_v2_mge_prototype_2026-12-25.json), `8af80a28…ed94`): **`10/10`** primary galaxies strictly non-negative, **`8/8`** previously failing Abel galaxies resolved, analytic vertical projection verified to **`3.64e-16`**. Draft v2 protocol: [candidate_a_option3_v2_mge_and_2026_sources_protocol_draft.json](knowledgebase/candidate_a_option3_v2_mge_and_2026_sources_protocol_draft.json).
- **Candidate B — v2-A (frozen & executed; bounds only, never confirmation):**
  Delegated scope split into **v2-A** (local pinned CMS-HIG-24-002 809-point 2D `(m_X, Gamma_X)` tables + smooth 1-loop widths + interference proxy sensitivity) and **v2-B** (deferred pending browser HEPData download / posting). Preregistration [candidate_b_v2a_interference_oneloop_preregistration.json](knowledgebase/candidate_b_v2a_interference_oneloop_preregistration.json) frozen at SHA-256 `de76803f38d67374c22dac1b72b3983715995871a4179289826cb25d78315383` *before* reading any `Limits_2D_*.yaml` `dependent_variables`. Result ([artifact](results/candidate_b_v2a_interference_oneloop_test_2026-12-25.json), `2c3dd1a2…f4608`; [report](docs/engineering/CANDIDATE_B_V2A_DECISION_AND_RESULTS_2026-12-25.md)): **`0` uncovered points**, **`2/12` stronger than ATLAS rate bounds** (`R^-1 = 100, m5 = 150`: `4.445 GeV`; `R^-1 = 1000, m5 = 150`: `4.372 GeV`), while `R^-1 = 1000, m5 = 600` softened from `285.0` (v1) to `538.6 GeV`. `SEALED_candidate_b_outcome_values_2026-12-25.md` remained unopened.

## December 25–31, 2026 — Actions 1B, 2, 3A & 3B complete execution

All results below preserve `candidate_confirmed: false`. Rejections falsify only the specific operationalization/source family tested; bounds and compatibility never confirm Candidate A or Candidate B.

- **Action 1B — Candidate A Option 3 Observational SPARC Fit (CUDA GPU + exact TRF, `outcome: rejected`):**
  Executed under frozen [Fit Authorization](knowledgebase/candidate_a_option3_fit_authorization_2026-12-25.json) (`ce9ffb829b33d10c556ae7b8ae92efa09aae8568bfd130391b8dea1cc73b010b`) with pre-velocity `Gate V3b = 5.327e-14 < 1e-10` across all 20 primary operators and exact GPU segmented-quadrature optimum verification (`max |Q_cheb - Q_exact| = 9.73e-11`). Fused CUDA `float64` batched analytical-Jacobian LM ([option3_cuda_batch_lm.py](tools/option3_cuda_batch_lm.py)) + protocol `scipy` TRF polish completed all of Stage 2 & Stage 3 in `7,149.0 s` (`1h 59m 09s`, [artifact](results/candidate_a_option3_sparc_fit_2026-12-25.json), SHA-256 `1aaa2ac315a0ff661b56c565966406278c2d3887825c256bdfd2b197c6a22fe6`):
  - **Primary 10-galaxy sample (`267` retained SPARC points, threshold `45.31`):** `low/T1 ΔQ_cons = 307.78`, `low/T2 = 300.13`, `high/T1 = 266.84`, `high/T2 = 263.53` (all at `α = 1.15`, `log10(ρ0) = +2.0` grid boundary; `ΔQ_nested = 4,338–4,630` vs `α = 1`). **`outcome: rejected`.**
  - **Independent 6-galaxy CO-profile secondary sample (`162` pts, threshold `32.91`):** `low/T1 = 345.78`, `low/T2 = 331.80`, `high/T1 = 261.91`, `high/T2 = 254.65` (`α = 1.10`, `log10(ρ0) = +2.0` boundary). **`secondary_co_profiles_outcome: rejected`.**
  - **Full-refit sensitivities (`sensitivity_never_the_result`):** All 4 separable refits also exceed `45.31` (`T1 Υ_K=0.4`: `310.65 / 266.69`; `T1 Υ_K=0.6`: `306.03 / 267.82`; `δ_q=-0.19`: `346.36–337.88 / 271.82–266.64`; `δ_q=+0.19`: `213.30–208.28 / 195.39–192.15`). *Diagnostic note:* the 7 non-separable direct-GPU perturbation diagnostics evaluated `REF` at A3's shifted nuisances rather than re-optimizing `REF`'s own nuisances (`λ ≈ 167–189`) and should not be read as standalone comparator tests.
- **Action 2 — Frozen Live ESA Gaia DR4 Wide-Binary Test (observational reanalysis, `candidate_confirmed: false`):**
  Preregistration [gaia_wide_binary_dr4_v1.json](research/preregistrations/gaia_wide_binary_dr4_v1.json) (`e8857868c78f59a5248cc2e32c1164182526a592299da4404863de9988fecdba`) frozen before querying live ESA Gaia DR4 (`2026-12-02`) via IVOA `/tap/async` VOTable joins across 39,432 unique `source_id`s ([artifact](results/real_data_followup/gaia_dr4_wide_binary_mixture_test_2026-12-25.json), SHA-256 `24d41f217d53c06d4c0ba9f374ba2933e16c2cefab2356e1648b94621c4c7556`): `19,114` pairs matched (`+1,349` recovered via `all_source_astrometry`), **`6,826` unresolved inner multiples vetoed** by DR4's 32.24M NSS tables, `9,227` clean pairs retained. High-$g_N$ Newtonian control gate passed (`γ_hat = 0.9752 ± 0.0097`), `mid_transition = 0.9973 ± 0.0107`, and `low_test = 1.0982 ± 0.0211` (`ΔBIC = +16.80` vs naive median `1.1997`; `1.0878 ± 0.0210` at strict `RUWE < 1.15`; exceeds the 2026 Cassini/DE440 `≤ 2%` smooth-EFE bound).
- **Action 3A — Candidate B Exact 6-Flavor `gg -> ZZ` Quark-Box `v2-A-box` (bounds only, never confirmation):**
  Implemented exact Passarino–Veltman `C_0, D_0` polarized `J=0` (`++, --, 00`) continuum amplitudes ([candidate_b_quark_box_amplitudes.py](tools/candidate_b_quark_box_amplitudes.py), `D_0(0)·6m_t^4 - 1 = 1.68e-14`, SM `1500 GeV` destructive cancellation ratio `0.8445 < 1.0`). Frozen [v2-A-box preregistration](knowledgebase/candidate_b_v2a_exact_box_preregistration.json) (`792f812e…2807`) + [Amendment 1](knowledgebase/candidate_b_v2a_exact_box_preregistration_amendment_1_bw_quadrature.json) (`b29aceb8…7d21`, split-arctangent Breit–Wigner quadrature) evaluated across all 12 `(R^-1, m5)` points ([artifact](results/candidate_b_v2a_exact_box_test_2026-12-25.json), SHA-256 `21d0d80eca91c4fa685f05bb6a8d7356d081dc6e44aaf32c97285086c6b1ac70`): `2/12` core and `3/12` wide points tighter than ATLAS Higgs-rate bounds; `5/12` core and `6/12` wide points show net destructive `gg -> ZZ` continuum interference where `H_a -> h_0 h_0` dilutes the Breit–Wigner peak.
- **Action 3B — Candidate B Live `v2-B` External HEPData Profile-Likelihood Evaluation (completed `2026-12-31`, bounds only, never confirmation):**
  Frozen [v2-B preregistration](knowledgebase/candidate_b_v2b_external_hepdata_preregistration.json) (`9082c073…8402`) and [evaluator](tools/evaluate_candidate_b_v2b_external_hepdata.py) first passed synthetic constructive & destructive-dip HistFactory verification (`q(μ4_excl) = 3.841459` to `<1e-10`, [readiness artifact](results/candidate_b_v2b_readiness_and_synthetic_verification_2026-12-25.json), `a488abf9…18c4`), and on `2026-12-31` evaluated all 5 manually browser-downloaded HEPData archives (`network_hepdata_requests_made: 0`, zero Cloudflare bypasses; [live result artifact](results/candidate_b_v2b_external_hepdata_test_2026-12-31.json), SHA-256 `d5822a5cd8b9f81c24578283211cd260a9da7856559d4e2dc9e12acde670c16e`; [report](docs/engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md)):
  - `ins3161000` (`PART-014`) confirmed still at `v1` on HEPData (`9a3f9a6d…71c6`, already evaluated in `v2-A-box`); zero Tier-1 `pyhf` JSON workspaces exist in any of the 5 zips, while all 4 new archives provide Tier-2 tabulated `-2 Delta ln L` profile-likelihood scans (`combine_across_separate_experiments_performed: false`).
  - Exact tree-level trilinear theorem `g_000 / g_SM == κ^3` verified to `2.55e-15`; joint ATLAS+CMS Run 2 `HH` 2D `(κ_λ=κ^3, κ_2V=κ^2)` profile likelihood (`ins3124422`, `7382f08c…fcf3`) sets `κ_lo = 0.86712` (`4.43–2,457.64 GeV` across all `12/12` grid points), CMS Dec 2026 off-shell `ZZ+WW` (`ins3183548`, `48715a87…ad60`) sets `κ_lo = 0.80076` (`5.77–3,200.25 GeV`), ATLAS NSBI off-shell `ZZ` (`156805`/`ins2854934`, `b5654cdc…ae9e`) sets `κ_lo = 0.68886` (`8.12–4,502.10 GeV`), and CMS heavy `H -> t tbar` signed interference (`ins2942928`, `3498e133…85a6`) sets direct Tier-2 (`g_Att=0`) / Tier-3 (`withetat`) bounds of `357.00 / 374.95 GeV` at `(R^-1=1000, m5=300)`. Diagnostic `ggF -> H_a -> h_0 h_0` cascades at `m5=300 GeV` predict `153.9–177.1 fb` even at `κ = 0.97059` (vs `72.64 fb` non-resonant `HH` limit; kinematic acceptance unmodeled, motivating mass-resolved resonant `X -> HH` tables next). `SEALED_candidate_b_outcome_values_2026-12-25.md` (`e8939fcd…1dff3`) remained untouched and unopened by the evaluator (`sealed_file_opened: false`).
- **Public Observatory Portal (`D:\Projects\Websites\spaceentropycompresion.com`):** Built and QA-audited 6-page interactive scientific monograph (`270` cited entries, `105/105` verified inline citations, 4 interactive 3D/2D labs, 4-tier Layman-to-PhD Depth Lens, 5 bespoke observatory artworks) hydrated with the live Action 1B Option-3 verdict.
