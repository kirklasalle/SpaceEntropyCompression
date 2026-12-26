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
   (`b3d0223c…026c`) executed on GTX 1050 Ti + CPU
   ([artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json),
   `062a02bb…adc6`): **`all_model_only_gates_passed: true`** (V1 `240/240` at
   `6.004e-4`, V2 `true`, V3 `120/120` at `1.212e-3` with `DDO154` at `1.046e-4`,
   V3b `50/50` at `1.050e-15`, V4 `20/20` model-only, V5 `12/12` variants complete;
   `observed_velocities_parsed: false`). Ready for explicit PI decision on
   **Action 1B** (first frozen observational SPARC Option-3 fit; currently
   `fit_authorized: false`). **Path 1B** MGE prototype (`10/10` non-negative,
   `3.64e-16` projection) and v2 draft await 2026 tabular releases (`GAL-001`,
   `GAL-002`, `GAL-004`).
2. **Candidate B:** **v2-A** (`de76803f…5383`) is complete (`0` uncovered,
   `2/12` tighter than ATLAS rate bounds; bounds only, never confirmation).
   **v2-B** awaits manual browser download of the 5 `hepdata.net` records
   (`ins3161000`, `ins3183548`, `ins2942928`, `ins3124422`, `156805`) and
   HEPData posting for `HIGP-2025-16` / `HIGP-2025-20` before opening
   `SEALED_candidate_b_outcome_values_2026-12-25.md`.
3. **Candidate A Gaia DR4 wide binaries:** Confirm distance/RUWE/NSS cuts and
   mass–luminosity relation to freeze
   `research/preregistrations/gaia_wide_binary_dr4_v1_draft.json` prior to
   querying real DR4 wide-binary kinematics.
