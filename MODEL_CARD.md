# EMRF model and evidence card

- **Principal investigator:** Kirk LaSalle
- **Repository:** https://github.com/kirklasalle/SpaceEntropyCompression
- **Scope:** current `main` research revision; engineering audit November 3, 2026; engineering hardening November 24, 2026; dual-candidate real-data synthesis December 31, 2026
**License:** [MIT](emergent_matter_model/LICENSE)

## Intended use

Explore explicit mathematical hypotheses, reproduce standard analytical
benchmarks, analyze authenticated astronomical observations, and identify
limits and failures. Not a validated fundamental theory or a certified proof
of matter emergence, gravity unification or entropy generation.

## Evidence classes

| Class | Examples | What may be claimed |
|---|---|---|
| Standard mathematical baseline | Kepler/1PN utilities; exact-background Candidate A checks | Conditional algebra or software agreement with a known formula |
| Real-data baseline | DESI flat-LCDM fit; full-covariance Pantheon+ fit | Results under the stated baseline and data assumptions, not EMRF validation |
| Conditional model comparison | Fresh SPARC four-law profiles and influence checks | Comparative fit behavior with nuisance/systematic caveats |
| Preregistered coupling bound | Candidate B restricted Higgs portal against ATLAS and CMS public results (`v1`, `v2-A-box`, `v2-B`, `v3` readiness) | Compatibility with an upper bound on `mu4`; never support for B (`mu4 = 0` is SM) |
| Preregistered falsification | Candidate A option 2 (`153` SPARC galaxies), fixed-power-law option 3 (`10` primary + `6` CO Leroy/SPARC galaxies), and Bullet Cluster 146-image JWST strong-lensing centroid comparison | Rejection of those tested operationalizations only; non-blind; not universal falsification of every Candidate A completion |
| Full-density numerical benchmark | Candidate A option-3 Amendments 1–3 source mapping, axisymmetric Poisson solver (`V1/V3/V3b/V5`), and NNLS MGE prototype | Agreement with analytic potentials, projection accuracy, and CPU/GPU `float64` parity (`< 5.33e-14`) |
| Proposed interpretation | Candidates A and B; A's recommended C definition | Selected research programs, not a selected unique functional, equivalence proof or validated sector |
| Historical illustration | Bullet maps, CMB templates, synthetic catalogs and old dashboard | Demonstration only; no observational verdict |
| Historical recovery | Archived drafts, code, logs, audio and screenshots | Provenance of statements/development, not confirmation of the statements |

## Selected interpretations

Kirk LaSalle runs two candidate programs concurrently; see the
[dual-candidate program](docs/EMRF_DUAL_CANDIDATE_PROGRAM.md). Neither is
confirmed, and evidence about one is not evidence for the other.

**Candidate A** re-describes existing geometry/energy organization, without adding
an independent heat source or reservoir. The recommended reference
C_m=(G+Lambda g)(n,n) gives rho_E=c² C_m/(8πG) if Einstein's equation is assumed
and the observer is specified. The power-law ansatz requires alpha=1 and fixed
normalization to reproduce that scalar identity. It is not a derivation of
microscopic matter or equivalence of the full dynamics.

One operationalization, option 2 (C = C_m, alpha = 1, M = observed baryons),
was proposed by the assistant while Kirk was unavailable. It was tested on
SPARC under a frozen preregistration and **rejected**: rotation curves need
more mass than the observed baryons in 153 galaxies. The test was not blind.
It falsifies option 2 only. Kirk subsequently authorized investigation of all
three options, with the full-density route for option 3, not selection of a
single final theory. Option 1 passes 81 GR consistency checks and option 2's
6,621 result fields reproduce. The option-3 volume-density solver passes
analytic benchmarks, but no observational fit was performed. The November 4
[reconstruction specification](docs/EMRF_CANDIDATE_A_OPTION3_RECONSTRUCTION_SPEC_2026-11-04.md)
and [frozen protocol](knowledgebase/candidate_a_option3_reconstruction_protocol.json)
define the 3-D source assumptions, missing-data envelopes and non-blind test.
The primary-source 180-case model-only sweep under frozen v1 passes CPU/GPU
agreement but its conservative quadrature-convergence check reaches 2.27%,
above the 0.5% threshold. Kirk approved a separately versioned segmented
quadrature amendment; its full model-only run passes V3/V3b and reports V4 on
20 cases. V1 remains incomplete because 11 outer-tail source cases have
non-decaying profiles; V5 is incomplete because the outer-tail and
spherical-bulge sensitivities fail for parts of the sample. An independent
closed-form spherical projection recheck passes all 20 galaxy/envelope cases
at `6.18e-4` maximum relative error with no integration warnings. This does
not resolve the invalid source variants under Amendment 1 alone. On December
25, 2026, Kirk approved separately frozen
[Amendment 2](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_2_source_regularization.json)
(`5d86a74d…b0f5`) and
[Amendment 3](knowledgebase/candidate_a_option3_reconstruction_protocol_v1_amendment_3_tail_cutoff_knot.json)
(`b3d0223c…026c`), clearing every model-only gate (`V1 = 6.004e-4`,
`V3 = 1.212e-3`, `V3b = 1.050e-15`, `V5 = 12/12`;
[artifact](results/candidate_a_option3_amendment3_full_validation_2026-12-25.json)).
Under frozen [fit authorization](knowledgebase/candidate_a_option3_fit_authorization_2026-12-25.json)
(`ce9ffb82…010b`), the CUDA `float64` + SciPy TRF observational SPARC fit
([artifact](results/candidate_a_option3_sparc_fit_2026-12-25.json), `1aaa2ac3…2fe6`)
is **rejected** on both the 10-galaxy primary sample (`ΔQ_cons = 263.53–307.78`
vs `45.31`) and the 6-galaxy CO sample (`254.65–345.78` vs `32.91`). Separately,
the 146-image JWST Bullet Cluster strong-lensing test
([artifact](results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json))
rejects local 85:15 baryon (`ΔBIC = +4,230.1`) and pure X-ray gas (`+4,671.2`)
centroids relative to collisionless BCG peaks, and live ESA Gaia DR4 wide-binary
reanalysis ([artifact](results/real_data_followup/gaia_dr4_wide_binary_mixture_test_2026-12-25.json))
plus `P > 20 yr` hierarchical-triple modeling
([artifact](results/real_data_followup/gaia_dr4_hierarchical_triples_cassini_test_2026-12-31.json))
vetoes `6,826` (`35.7%`) DR4 NSS inner multiples and explains `59.3%` of the
post-NSS boost at `f_star = 0.125` (`4.20σ` smooth-EFE vs. Cassini tension). See the
[experiment and amendment report](docs/EMRF_CANDIDATE_A_OPTION3_SEGMENTED_EXPERIMENT_2026-11-04.md)
and [2026 year-end synthesis](docs/EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md).
A nonunit exponent is not
the same baryons-only GR source; a physical completion remains unresolved.
The [GPU resource](docs/site/development/gpu-compute.md) is a computational
backend, not observational evidence or permission to bypass a failed gate.
See the [functional comparison](docs/EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md).
Tidal curvature, local material density, thermal entropy and regional mass
must not be substituted for one another.

**Candidate B** adds a separately budgeted exchange sector. It began as an
AI-proposed ansatz; it has been tested only as a restricted one-circle,
Higgs-portal benchmark across six frozen stages (`v1` ATLAS contour, `v1`
extended global-`mu` + tree-width CMS `ZZ`, `v2-A` 1-loop, `v2-A-box` exact
6-flavor Passarino–Veltman `gg -> ZZ` quark-box continuum, live 5-archive `v2-B`
external HEPData Tier-2/Tier-3 bounds, and blinded `v3` resonant `X -> HH / HY`
cascade readiness). All stages allow `mu4 = 0` (the Standard Model limit) and
bound it from above (`ins3124422` joint `HH` `κ_lo = 0.86712` across `12/12`
points, `ins3183548` `0.80076`, `156805` `0.68886`, `ins2942928` `H -> ttbar`
`357.00 / 374.95 GeV` at `(1000, 300)`). See
the [model contract](docs/engineering/CANDIDATE_B_MODEL_CONTRACT_DRAFT_2026-10-13.md),
[`v2-B` live results](docs/engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md), and
[`v3` readiness report](docs/engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md).

The November 4 restricted-model STXS feasibility line is closed without a fit:
the universal-rescaling direction duplicates the official global-mu likelihood
already used. It is not an independent extra constraint.

## Data and statistical constraints

- Source/checksum-verified SPARC data: 153 selected galaxies / 3,168 points.
- Pantheon+: 1,590 selected rows / 1,473 distinct CID values, full STAT+SYS
  covariance, profiled magnitude offset; H0 is not independently inferred.
- DESI DR1 (`12` BAO means) & DR2 (`13` BAO means, `Ωm = 0.2975`, `χ²/dof = 10.27/11`), DES-Dovekie (`1,820` SNe, `Ωm = 0.3287`), Union3 (`22` spline nodes, `Ωm = 0.3559`), GWTC-6.0 (`492` GWOSC event keys), and Euclid DR1 ECLIPSE (`15,072` strong lenses): explicitly labelled baselines (`34` catalog datasets, `65` store-verified holdings locally, `256`-entry 2025–2026 reference catalogue).
- Synthetic inputs remain [quarantined](data/synthetic/README.md).
- Raw public inputs are downloaded separately under git-ignored `data/external`.
- Profiling is not marginalization. Reduced-chi-square rescaling and
  grid intervals do not establish calibrated discovery significance.
- A prior-penalized objective is not automatically a maximized likelihood for BIC.
- Multiple radial samples and exploratory subgroup choices limit interpretation.

## Known failure modes

Earlier synthetic data, copied answers, circular normalizations and unconditional
pass labels generated unjustified scientific confidence. Those claims are
withdrawn. The collision report now explicitly says NOT TESTED, but not every
legacy module's API has been comprehensively rewritten.

The legacy `evaluate_bifurcation` API cannot prove equivalence to GR from an
unfavourable BIC difference. The cosmology/CMB templates are not a relativistic
EMRF completion. The particle mass and black-hole entropy demonstrations do not
independently predict their normalization. Published source retrieval is not
equivalent to measurement-table ingestion.

## Validation and limitations

On December 31, 2026 (extending the November 24 `672 passed` baseline), the
GPU-enabled non-golden suite passed **690+ tests** (`78` registered CLI commands,
`124` knowledge-graph nodes / `148` edges, `65` locally store-verified holdings
passing restore drill `restore-2026-12-31.json`). All `6`
repository-owned `.mcp` unit tests, `5` JavaFX Maven tests, `mypy -p emrf`
(`42` source files), focused Ruff checks, strict MkDocs build, generated
reference checks, release metadata validation, isolated wheel smoke checks,
and recovery archive hash checks passed. CPython `3.10.0` is excluded from
`requires-python` (`>=3.10.1`) due to `bpo-45662` affecting Hypothesis (`emrf
doctor` warns when invoked on `3.10.0`). Synthetic benchmarks (`fit_astrometry.py`)
and legacy toy stress tests now explicitly emit `synthetic_benchmark_not_real_epochs`
or `illustrative_tautology` evidence classifications, while the seven SHA-256
provenance- and recovery-locked files remain byte-identical. The default
whole-repository Ruff profile still reports pre-existing legacy lint debt across
unmodified legacy scripts. Tests include synthetic fixtures, API behavior,
document structure and graph/provenance checks. They are software checks, not
physical tests. The current compiled paper is a research draft, not accepted or
peer-reviewed work. See the [engineering audit](docs/site/development/project-audit-2026-11-03.md),
[status](STATUS.md), [top-down audit](docs/EMRF_TOP_DOWN_AUDIT_2026-10-08.md)
and [reproducibility guide](docs/REAL_DATA_REPRODUCIBILITY.md).

No new IBM Quantum experiment, external submission or new archival DOI is
claimed. Future work needs a precisely chosen functional, meaningful observable,
appropriate data likelihood and independent scientific review.
