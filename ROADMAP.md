# EMRF research roadmap

Current selection (October 16, 2026); engineering audit (November 3, 2026);
amended model-only validation artifact generated November 5 UTC; engineering
hardening completed November 24, 2026: A and B, as selected by Kirk LaSalle.
**Both run concurrently** as a [dual-candidate program](docs/EMRF_DUAL_CANDIDATE_PROGRAM.md);
each keeps its own ledger entries, preregistrations and artifacts.
This replaces the
historical timeline that treated incomplete physics as completed milestones.
No schedule or guaranteed discovery is implied.

## 1. Test Candidate B

Follow the [restricted Higgs-portal test contract](docs/engineering/CANDIDATE_B_MODEL_CONTRACT_DRAFT_2026-10-13.md#16-selected-research-program-and-first-test).
The tree-level potential, Higgs-mass matching, lower-bound widths, frozen
preregistration and ATLAS joint-contour comparison are done; the outcome is
conditional compatibility with mu4 bounds. The
[extended tests](docs/engineering/CANDIDATE_B_MODEL_CONTRACT_DRAFT_2026-10-13.md#17-extended-tests-higgs-rate-likelihood-and-cms-direct-resonance-comparison)
add the ATLAS global-mu profile likelihood and a width-matched
CMS-HIG-24-002 direct-resonance comparison. CMS is the stronger bound at
3 of 12 grid points. The restricted-model STXS line is now closed without
computation: it duplicates the already-used global-mu likelihood direction.
Next, if pursued: interference and loop widths, or a published resonance statistical model,
each under a new frozen preregistration.
Do not manufacture a likelihood from summary uncertainties or limit curves.
An excluded restricted model is not exclusion of every possible Candidate B.

## 2. Test all three Candidate A options without conflating evidence

Review the [Candidate A functional comparison](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md).
Kirk authorized investigation of options 1, 2 and 3 and chose the full-density
route for option 3. The [all-option gates](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md#12-all-three-options-authorized-full-density-gates)
have run: option 1 passes GR consistency checks, option 2's SPARC rejection
reproduces, and option 3's density mapping and Poisson solver pass numerical
benchmarks. These are not three independent observational tests.

The November 4 [reconstruction specification](docs/EMRF_CANDIDATE_A_OPTION3_RECONSTRUCTION_SPEC_2026-11-04.md)
and [frozen protocol](knowledgebase/candidate_a_option3_reconstruction_protocol.json)
define the operational source and test. The amendment-1 model-only run now
reports V1, V3/V3b, V4 and V5: V3/V3b pass, V4 is reported, but V1 and V5 are
incomplete because some tail and spherical-bulge sources are invalid. The
independent spherical-projection recheck passes all 20 cases; resolve the
invalid source assumptions under an explicitly approved protocol change before
any fit. Preserve missing-data intervals and the physical-completion caveat. The
[GPU runbook](docs/site/development/gpu-compute.md) documents the GTX 1050 Ti,
optional dependencies and resource/accuracy limits.
A failed numerical gate blocks the fit; acceleration does not relax the gate.
Frozen-v1's first primary-source check exceeds its convergence threshold
(2.27% versus 0.5%). Kirk approved separately versioned Amendments 1–3:
[Amendment 1](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_1_segmented_quadrature.json)
(`d7170220…c3c`, segmented radial quadrature),
[Amendment 2](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json)
(`5d86a74d…b0f5`, non-decaying tail truncation + PAVA bulge regularization), and
[Amendment 3](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json)
(`b3d0223c…026c`, exact `cutoff_pc` panel boundary before the infinite tail).
Under Amendment 3 ([validation artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json),
`062a02bb…adc6`), all model-only gates pass (`all_model_only_gates_passed: true`,
`observed_velocities_parsed: false`), while `fit_authorized` remains `false`
pending explicit PI execution order for Action 1B. See the
[experiment report](docs/EMRF_CANDIDATE_A_OPTION3_SEGMENTED_EXPERIMENT_2026-11-04.md).

## 3. Establish what the mapping actually says

Check units, independent scales, domain and circularity. An exact scalar GR
identity can be useful without deriving matter. Full equivalence requires
mapping equations, constraints, boundaries and observables. A BIC non-preference
does not establish equivalence.

## 4. Select one observational question

Preserve the original multi-star common-field design as a viable route.
For collisions, use genuine density/temperature/kinematic constraints and
standard plasma alternatives, not a prescribed entropy map. No bulk data
acquisition should precede a specified observable and uncertainty treatment.

## 5. Improve scientific software boundaries

Keep real-data and illustration outputs separate. Continue replacing misleading
legacy labels and validating likelihoods, numerical stability, provenance and
missing-data behavior. Maintain regression tests without equating them with
empirical confirmations. The November 24, 2026 engineering hardening closed HTTP
exposure, path/acquisition SSRF, cross-process locking, Win32 PID, Kepler
eccentricity (`e <= 0.99999`), static typing (`mypy -p emrf`), `.mcp/`
ownership/ImpressionCore decoupling, and `illustrative_tautology` /
`synthetic_benchmark_not_real_epochs` boundary labeling gaps.

Future development (noted 2026-11-04, not started): design and build an
"EMRF farm" volunteer-compute client, in the spirit of SETI@home, so that
frozen-protocol computations can be distributed across contributed CPUs and
GPUs. This needs its own application design, including work-unit definition,
result validation and redundancy, provenance and protocol-hash pinning,
numerical reproducibility across hardware, and contributor security. Distributed
results must be traceable to the exact frozen protocol and code revision and
are computational outputs, not empirical confirmations.

## 6. Independent review and publication

Seek domain/statistical review of a bounded, reproducible claim. Preserve
negative results and historical corrections. Any release/tag/DOI must identify
the exact revision and avoid inheriting the unsupported claims of old releases.

Current results and blockers: [STATUS.md](STATUS.md), [TASKS.md](TASKS.md),
[regime report](docs/REAL_DATA_REGIME_AUDIT.md), and the
[engineering and documentation audit](docs/site/development/project-audit-2026-11-03.md).

## 7. December 25, 2026 — pending PI sign-offs

The 2025–2026 reference catalogue (`knowledgebase/library/new_findings/`),
Option-3 Draft Amendment 2 model-only check, real Gaia DR4 epoch loader,
synthetic DR4 mixture-likelihood benchmark, Candidate B blinded metadata audit +
theory-only one-loop/interference code, and upgraded full-covariance baselines
(`DESI DR2`, `DES-Dovekie`, `Union3`, `GWTC-6.0`, `Bullet Cluster SL`,
`Euclid DR1 ECLIPSE`) are prepared. Remaining PI gates before any new fit:

1. **Candidate A Option 3:** **Path 1A** Amendments 2 (`5d86a74d…b0f5`) and 3
   (`b3d0223c…026c`) passed all model-only gates
   ([validation artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json),
   `062a02bb…adc6`), and **Action 1B** executed the first frozen observational
   SPARC fit on CUDA `float64` + exact TRF polish
   ([fit artifact](results/candidate_a_option3_sparc_fit_2026-12-25.json),
   `1aaa2ac3…2fe6`): **`outcome: rejected`** (`low T1/T2 ΔQ_cons = 307.78 / 300.13`,
   `high T1/T2 = 266.84 / 263.53` vs `45.31`; secondary 6-CO sample also
   `rejected` at `254.65–345.78` vs `32.91`). Rejection applies only to this
   Option-3 operationalization and literature-constrained 3-D source family.
   **Path 1B** MGE prototype (`10/10` non-negative, `3.64e-16` projection) and
   v2 draft await 2026 tabular releases (`GAL-001`, `GAL-002`, `GAL-004`).
2. **Candidate B:** **v2-A** (`de76803f…5383`), **v2-A-box** (`792f812e…2807`
   + Amendment 1 `b29aceb8…7d21`, exact 6-flavor quark-box amplitudes), and
   **v2-B** (`9082c073…8402`, live external HEPData evaluation completed
   `2026-12-31` in [candidate_b_v2b_external_hepdata_test_2026-12-31.json](results/candidate_b_v2b_external_hepdata_test_2026-12-31.json),
   `d5822a5c…c16e`; [report](docs/engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md))
   are complete (`bounds only, never confirmation`): `ins3161000` confirmed still
   at `v1`, joint ATLAS+CMS `HH` `ins3124422` sets `κ_lo = 0.86712` across all
   `12/12` points, CMS off-shell `ZZ+WW` `ins3183548` sets `κ_lo = 0.80076`,
   ATLAS NSBI `156805` sets `κ_lo = 0.68886`, and CMS heavy `H -> ttbar`
   `ins2942928` excludes `μ4 >= 357.00 GeV` (Tier 2) / `374.95 GeV` (Tier 3) at
   `(R^-1=1000, m5=300)`. **v3** resonant `X -> HH / HY` cascade readiness is now
   frozen ([candidate_b_v3_resonant_hh_cascade_preregistration.json](knowledgebase/candidate_b_v3_resonant_hh_cascade_preregistration.json),
   `3a321031…4271`; [readiness artifact](results/candidate_b_v3_resonant_hh_readiness_2026-12-31.json),
   `24550531…711e`; [report](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md))
   with exact scalar-width unitarity (`8.32e-15`) and NWA-gated synthetic checks
   passing, awaiting optional manual browser download of the 8 INSPIRE-verified
   resonant `HH/HY` HEPData `.zip` archives.
3. **Candidate A Gaia DR4 wide binaries & Bullet Cluster JWST strong lensing:** Frozen protocol
   [gaia_wide_binary_dr4_v1.json](research/preregistrations/gaia_wide_binary_dr4_v1.json)
   (`e8857868…cdba`) executed live across `39,432` sources
   ([artifact](results/real_data_followup/gaia_dr4_wide_binary_mixture_test_2026-12-25.json),
   `24d41f21…7556`), and **Track 3A** forward-modeled Mardling–Aarseth `P > 20 yr`
   hierarchical triples + DR4 proper-motion noise against the 2026 Cassini/DE440
   `≤ 2%` quadrupole bound
   ([gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json](results/real_data_followup/gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json),
   `7ea58b5b…1f5`: best-fit `f_star = 0.125` explains `59.3%` of the post-NSS boost
   under pure Newtonian gravity, while smooth EFE without triples stands in `4.20σ`
   tension with Cassini). **Track 3B** executed the frozen 146-image JWST Bullet
   Cluster strong-lensing test
   ([bullet_cluster_jwst_strong_lensing_protocol_2026-12-31.json](knowledgebase/bullet_cluster_jwst_strong_lensing_protocol_2026-12-31.json),
   `53b88644…2d8c`; [artifact](results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json)),
   rejecting 85:15 baryon-proportionate (`ΔBIC = +4230.1`) and pure X-ray gas
   (`ΔBIC = +4671.2`) centroids relative to collisionless BCG centroids (`RMS = 2.16"`).
