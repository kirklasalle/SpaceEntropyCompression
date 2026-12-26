# EMRF new findings reference catalogue (January 2025 – 2026-12-25)

**Compiled:** 2026-12-25 by AI research assistants for Kirk LaSalle (PI). **Entries:** 256 across 8 domains (50 entries with imagery; 26 blinded Candidate B entries). Machine-readable twin: [`new_findings_catalog_2026-12-25.json`](new_findings_catalog_2026-12-25.json). Companion synthesis: [`EMRF_RELEVANCE_DIGEST_2026-12-25.md`](EMRF_RELEVANCE_DIGEST_2026-12-25.md).

> [!IMPORTANT]
> This is a **literature and data catalogue**, not evidence. No entry supports Candidate A or
> Candidate B over standard physics. Relevance tags say where an item *could* feed a gate or
> test; any use still needs pinning (SHA-256), licence checks and, for tests, a frozen
> preregistration first.

> [!WARNING]
> **Blinding:** 26 Candidate B-relevant entries have their numerical outcome values withheld
> here and kept in [`SEALED_candidate_b_outcome_values_2026-12-25.md`](SEALED_candidate_b_outcome_values_2026-12-25.md). Freeze any new B protocol before opening it.

> [!NOTE]
> Facts after the assistants' training cut-off come from live web search, public APIs, and primary pages on
> 2026-12-25. Each citation carries a verification tag: `page-fetched` (primary page or API read),
> `search-result-seen` (seen in search results, page not opened) or `unverified`. Treat anything
> not `page-fetched` as needing confirmation before acquisition or quotation.

## Summary

| Relevance | Count |
|---|---|
| Direct help to Candidate A (can feed a concrete A gate or test) | 26 |
| Direct help to Candidate B (can feed a concrete B test) | 23 |
| Helpful context for Candidate A | 47 |
| Helpful context for Candidate B | 7 |
| Helpful context for both candidates | 8 |
| Upgrades a tracked regime baseline (not a test of A or B) | 70 |
| Catalogue only (no current EMRF use) | 75 |

| Category | Count |
|---|---|
| finding | 105 |
| data_release | 42 |
| constraint | 39 |
| catalogue | 18 |
| image | 17 |
| mission_event | 16 |
| observation | 11 |
| instrument_first_light | 8 |

| Citation verification | Count |
|---|---|
| page-fetched | 432 |
| search-result-seen | 17 |
| unverified | 1 |

## Exoplanets & Planetary Discoveries Snapshot (live TAP API, 2026-12-25)

- **Confirmed exoplanets (`ps`, `default_flag=1`):** **6488** (`pscomppars`: 6488) — queried live from [NASA Exoplanet Archive TAP API](https://exoplanetarchive.ipac.caltech.edu/).

| Discovery year | Confirmed planets (`pscomppars`) |
|---|---|
| 2026 | 399 |
| 2025 | 246 |
| 2024 | 260 |
| 2023 | 323 |
| 2022 | 367 |
| 2021 | 564 |
| 2020 | 234 |

| Discovery method (all years) | Count |
|---|---|
| Transit | 4803 |
| Radial Velocity | 1207 |
| Microlensing | 296 |
| Imaging | 99 |
| Transit Timing Variations | 29 |
| Eclipse Timing Variations | 17 |
| Astrometry | 17 |
| Orbital Brightness Modulation | 9 |
| Pulsar Timing | 8 |
| Pulsation Timing Variations | 2 |

| Top discovery facilities (2025–2026) | Count |
|---|---|
| Transiting Exoplanet Survey Satellite (TESS) | 421 |
| KMTNet | 45 |
| Multiple Observatories | 37 |
| La Silla Observatory | 26 |
| European Space Agency (ESA) Gaia Satellite | 15 |
| Multiple Facilities | 13 |
| Paranal Observatory | 12 |
| Calar Alto Observatory | 9 |
| SuperWASP | 9 |
| Mauna Kea Observatory | 8 |

## Direct help to Candidate A (can feed a concrete A gate or test) — quick index

| ID | Item | Date | Why it matters |
|---|---|---|---|
| [GAL-001](#gal-001) | The ultra-deep HI radial profiles of late-type galaxies from MHONGOOSE | 2026-06-16 | Directly targets EMRF Candidate A Option 3 blocker (b) (11/20 galaxy/envelope cases failed outer-exponential-tail validation due to nonnegative log-slope at the outermost ring) by showing what real HI outer profiles look like two orders of magnitude deeper than THINGS, and includes NGC 7793 from the 11 Leroy/SPARC overlap list. |
| [GAL-002](#gal-002) | FEASTS and MHONGOOSE: z=0 HI Column Density Distribution Down to N_HI = 10^17.8 cm^-2 | 2026-03-03 | Directly informs Candidate A Option 3 blockers (a) and (b): explicitly verified via HTML sample table to include 5 of the 11 Leroy/SPARC overlap galaxies (NGC 2841, NGC 3198, NGC 3521, NGC 5055, NGC 7331) with FEASTS/HALOGAS/THINGS HI extending well into the low-column-density outer-tail regime. |
| [GAL-003](#gal-003) | HI rotation curves and mass-size relation for 568 galaxies from the Apertif Wide-area Extragalactic Survey (AWES DR1) | 2026-10-14 | Published 2026-10-14 (after the repo's 2026-10-12 review) by the BIG-SPARC leadership (Haubner, Lelli, Di Teodoro, McGaugh, Schombert, Hess). Provides the largest homogeneous HI rotation-curve and HI surface-density profile sample to date (3.2x SPARC's 175 galaxies), directly expanding Candidate A's rotation-curve and baryonic-surface-density pool. |
| [GAL-004](#gal-004) | Metal-THINGS: Spatially Resolved Dust-to-Gas and CO-to-H2 Scaling Relations in Five Low-Mass Galaxies | 2026-11-27 | Post-2026-10-12 study directly targeting two Leroy/SPARC overlap galaxies (NGC 2403 and NGC 2976) with spatially resolved alpha_CO(r) profiles — essential for accurately converting CO(2-1) to Sigma_H2(r) in Candidate A Option 3 3D baryonic density models instead of assuming a constant Galactic alpha_CO. |
| [GAL-005](#gal-005) | Modeling the Mass Distribution and Gravitational Potential of 17 PHANGS Disk Galaxies: Vertical Equilibrium Gas Scale Heights | 2025-06-27 | Almost tailor-made for Candidate A Option 3: combines NIR stellar + CO(H2) + HI radial surface-density modeling (explicitly overlapping NGC 3521) with vertical disk scale-height flaring calculations, and quantifies the exact systematic error budget of assuming fixed H_*. |
| [GAL-006](#gal-006) | The Radial and Vertical Structure of Molecular Gas in the Edge-On Galaxy NGC 4565 (ALMA) | 2026-04-15 | Provides a crisp, rotation-curve-independent empirical prior on molecular-disk vertical scale height (FWHM 79.1 ± 1.6 pc, weak flaring) directly addressing Candidate A Option 3 blocker (d) for thin H2 disks in MW-like spirals. |
| [GAL-007](#gal-007) | MaNGA DynPop DR17 Public Data Releases: JAM v2 (Feb 2026), SP/SFH v2 (Jun 2025), and 3D Mass Density / MGE Profiles (Paper VII) | 2026-02-06 | Offers a huge (>10,000-galaxy) strictly-positive 3D stellar density catalogue via Multi-Gaussian Expansion (MGE) plus circular velocity curves — an immediate blueprint (and independent sample!) to bypass Candidate A Option 3's Abel-inversion bulge failure (blocker c) inside ~1.5–2.5 R_e. |
| [GAL-008](#gal-008) | On the Stellar Disk Vertical Scale Height of 46 Edge-on Galaxies from S4G (late-2024 active benchmark) | 2024-10-13 | Slightly predates the 2025-01-01 window (2024-10-13) and remains the active S4G 3.6 um vertical scale-height benchmark directly addressing Candidate A Option 3 blocker (d) in the exact same Spitzer IRAC 3.6 um photometric band used to construct SPARC stellar surface-density profiles. |
| [GAL-009](#gal-009) | The Intrinsic Flattening (c/a) of 133 Edge-on Galaxy Disks from S4G 3.6 um Imaging | 2025-01-08 | Directly provides a clean, preregisterable, rotation-curve-independent intrinsic vertical flattening prior in Spitzer 3.6 um (<c/a> = 0.124 ± 0.033) to break the degeneracy behind Candidate A Option 3 blocker (d). |
| [GAIA-001](#gaia-001) | Gaia Data Release 4 (DR4) — Overall Catalogue, Archive & Release Metadata | 2026-12-02 | Primary upstream data release for EMRF's Gaia wide binaries regime, Milky Way rotation/mass modelling, strong-lensing candidates (SLACS/lensing context), and epoch-astrometry upgrades. Unlike DR3, gaia_source consolidates models across AGIS, NSS, SEAPipe, and crowded fields, so EMRF must use explicit DR3-to-DR4 cross-matches via dr3_neighbourhood (never identical source_id). |
| [GAIA-002](#gaia-002) | Gaia DR4 Epoch Astrometry, Epoch Images & Nearest-Stars Dynamics (fit_astrometry.py Upgrade) | 2026-12-02 | DIRECTLY unblocks upgrading EMRF's Kepler astrometry fitter fit_astrometry.py, currently tagged synthetic_benchmark_not_real_epochs. Real Gaia DR4 along-scan epoch astrometry (with scan-angle geometry and formal covariances) can directly replace synthetic epochs for validation against known binaries, nearest stars, and dormant BHs. |
| [GAIA-005](#gaia-005) | Gaia DR4 Non-Single Stars (NSS) Catalogue — 32.2M Binary & Multiple Solutions | 2026-12-02 | Directly addresses EMRF's stated open blocker on Gaia wide binaries ('pair-level selection/contamination and a justified likelihood'): the 22.8M resolved pairs, 3.37M accelerations, ~940k candidate triples/quadruples, and optical_pair table (10.49M chance alignments) provide an unprecedented catalogue-level triple and contamination veto. |
| [GAIA-012](#gaia-012) | Gaia DR4 Catalogue Validation, Parallax Bias Recipe, Selection Function & Known Issues | 2026-12-02 | Mandatory pre-analysis hygiene checklist before EMRF constructs any Gaia DR4 wide-binary, epoch-astrometry, or Milky Way sample — directly prevents the missing-parallax NSS bug, duplicate-pair contamination, unrenormalized errors, and unmodelled selection function. |
| [GAIA-014](#gaia-014) | Hernandez & Kroupa (2025) — Re-analysis of Cookson (2024) Wide-Binary Anomaly | 2025-01-31 | Part of the live wide-binary dispute directly tracking EMRF's Gaia wide binaries regime; illustrates how mass-normalization assumptions swing results by several sigma. |
| [GAIA-015](#gaia-015) | Chae (2025) — Bayesian 3D Orbit Modelling of 312 Gaia DR3 Wide Binaries | 2025-05-17 | Direct methodological successor to the Zenodo 8270396 sample currently held by EMRF; illustrates Bayesian 3D likelihood framing while remaining vulnerable to the residual-triple and tail-outlier systematics highlighted by competing 2025-2026 studies. |
| [GAIA-016](#gaia-016) | Saglia et al. (2025) — 3D Velocities of Wide Binaries from Gaia DR3 & HARPS | 2025-06-05 | Demonstrates quantitatively why EMRF flags pair-level contamination: even carefully selected pairs suffer a ~27% rejection rate once precision multi-epoch spectroscopy (HARPS) is applied. |
| [GAIA-017](#gaia-017) | Chae et al. (2026) — 36 High-Quality Wide Binaries with Accurate 3D Velocities | 2026-12-09 | Most recent pro-anomaly paper (revised Dec 9, 2026) — and a textbook demonstration of why EMRF insists on outlier-robust likelihoods and preregistered vetting: just 2 of 36 pairs drive most of the reported significance. |
| [GAIA-018](#gaia-018) | Pasquini, Saglia et al. (2026) — ESPRESSO Ultra-Wide Binaries & 64-System Orbital Analysis | 2026-11-28 | Directly constrains both contamination channels affecting EMRF's Gaia wide binaries regime: ~46% unresolved-triple incidence in s > 13 kAU pairs and genuine perturbed/disrupting unbound pairs that mimic high-velocity MOND tails. |
| [GAIA-019](#gaia-019) | Cookson, Banik, El-Badry, Sutherland, Penoyre & Pittordis (2026) — Wide-Binary Quality Framework | 2026-02-27 | Peer-reviewed reference standard for EMRF's pair-level selection and contamination checklist ahead of migrating EMRF's wide-binary test from Gaia DR3 to DR4. |
| [GAIA-020](#gaia-020) | Boufourou (2026) — Wide-Binary Estimator Forensics & Pre-Registered Gaia DR4 Protocol | 2026-08-25 | Almost an exact match for EMRF's methodology and stated wide-binary blocker ('justified likelihood'): directly diagnoses eccentricity-triple coupling in wide-binary estimators and sets a pre-registered Gaia DR4 protocol. Current balance of 2025–2026 literature: Newtonian/GR strongly favoured once triple-robust likelihoods and high-res RVs are applied, though Chae/Hernandez still report anomalies w |
| [GAIA-025](#gaia-025) | Monari (Dec 2026) — Milky Way Circular Velocity Curve from 1,893 Classical Cepheids in Gaia DR4 | 2026-12-18 | First Gaia DR4 Milky Way rotation-curve measurement — directly informs EMRF's Milky Way rotation-curve / RAR / dark-matter halo tests and mitigates tension caused by DR3 giant-star Keplerian-decline claims. |
| [HIZ-006](#hiz-006) | Euclid DR1-Foundation ECLIPSE Strong Lens Catalogue (15,072 High-Confidence Candidates) | 2026-11-12 | Major post-2026-10-12 milestone directly transforming EMRF's SLACS lensing regime (currently GR baseline utilities only). Supplies >15,000 homogeneous space-based lenses with automated mass models and deflector stellar masses/photo-z in compact downloadable archives (~255 MB for catalog + models + properties), enabling statistical Einstein-radius / mass-to-light scaling tests across orders of magn |
| [HIZ-015](#hiz-015) | The Dawn of Disks: First Statistical H-alpha Kinematics Sample of 272 Galaxies at z ~ 3.9-6.5 (geko) | 2025-03-27 | Directly addresses EMRF's high-redshift disks regime (currently 'observational sample, corrections and specified prediction still required'). Replaces anecdote-driven individual cold disks with a 272-galaxy forward-modeled kinematic sample at z ~ 4-6 with PSF/instrumental corrections built into geko. |
| [HIZ-016](#hiz-016) | High Gas and Dark-Matter Fractions in 163 z ~ 4-6 Galaxies Measured with JWST/NIRCam Grism and geko | 2025-10-16 | Directly supplies the baryonic vs dynamical decomposition (M*, M_gas via f_gas, M_dyn, f_DM, r_e, Sigma_bar) needed to specify and test a high-redshift-disk prediction for EMRF Candidate A, including direct comparison to the z~0 RAR/SPARC regime. |
| [IMG-006](#img-006) | Gaia Data Release 4 (DR4): Sky Maps, Crowded Fields & 373 Diffuse-Light Candidate Quick-Looks | 2026-12-02 | Directly advances EMRF's Gaia wide-binaries low-acceleration gravity test, Milky Way rotation-curve constraints, and gives real epoch-level astrometry (~130B epoch records) to move beyond the repository's synthetic-only astrometry fitter. Major post-2026-10-12 release. |
| [IMG-009](#img-009) | JWST + Chandra Bullet Cluster (1E 0657-56) High-Resolution Mass & Dark Matter Map | 2025-06-30 | Directly updates the Bullet Cluster regime tracked by EMRF with the highest-resolution strong+weak lensing mass reconstruction and intracluster-light comparison to hot X-ray gas. |

## Direct help to Candidate B (can feed a concrete B test) — quick index

| ID | Item | Date | Why it matters |
|---|---|---|---|
| [PART-001](#part-001) | ATLAS Full Run 2 Combination of Higgs Boson Measurements and Interpretations | 2026-08-07 | Supersedes the earlier ATLAS Run 2 Higgs combination used as the baseline in Candidate B's kappa_V/kappa_F and global signal-strength tests. Any future test using this combination requires a new frozen preregistration before unblinding sealed_values and verifying whether a public likelihood/correlation matrix is released upon journal publication. |
| [PART-002](#part-002) | CMS Combination and Interpretation of Differential Higgs Boson Production Cross Sections (Run 2) | 2025-04-17 | Complements ATLAS coupling/signal-strength contours with CMS Run 2 combined differential cross sections and kappa/SMEFT constraints across four major decay modes. Must remain blinded until a preregistered CMS cross-check. |
| [PART-004](#part-004) | ATLAS Off-Shell Higgs Production and Total Width in H* -> ZZ -> 4l Using Neural SBI | 2025-05-22 | Directly constrains the Higgs total decay width Gamma_H, a key complementary observable for Candidate B Higgs-portal mixing and invisible/non-SM width budgets (alongside loop-width and interference modeling). |
| [PART-005](#part-005) | ATLAS Off-Shell Higgs Production and Total Width Constraint in WW -> l nu l nu | 2025-11-28 | Independent WW-channel off-shell constraint on Gamma_H complementing ZZ->4l; directly relevant to Candidate B total-width and off-shell interference modeling. |
| [PART-006](#part-006) | CMS Higgs Boson Total Decay Width Measurement in H -> WW -> e nu mu nu | 2026-05-27 | CMS counterpart to ATLAS WW off-shell total-width measurement, providing a major precision upgrade over the previous CMS WW-channel width determination. |
| [PART-007](#part-007) | CMS Off-Shell Higgs Measurements: Yukawa Couplings, Self-Coupling, Compositeness, and Combined ZZ+WW Width | 2026-12-10 | Especially valuable for Candidate B because it explicitly relaxes SM-like loop and coupling assumptions when bounding Gamma_H (accounting for both light and heavy particles in the ggF loop and modified vector couplings) — directly aligned with Candidate B's loop-width next gate. |
| [PART-008](#part-008) | ATLAS Full Run 2 + Full Run 3 Measurement of H -> mu+ mu- (447 fb^-1 Total) | 2026-12-07 | First full Run 3 Higgs decay precision measurement, directly constraining universal Higgs-portal dilution of branching ratios and second-generation Yukawa couplings under a new frozen preregistration. |
| [PART-009](#part-009) | ATLAS Search for Rare Loop-Induced H -> Z gamma Decay (Run 2 + Partial Run 3) | 2026-07-09 | Loop-induced rare Higgs decay sensitive to new charged states in loops and universal Higgs-portal coupling rescaling; directly informs loop-level follow-up checks for Candidate B. |
| [PART-010](#part-010) | CMS Search for Rare Loop-Induced H -> Z gamma Decay (Run 2 + Early Run 3) | 2026-09-03 | CMS counterpart to ATLAS H->Zgamma Run 2+3 update, pairing cleanly with ATLAS HIGP-2024-19 for future loop-sensitive Higgs-portal checks. |
| [PART-011](#part-011) | ATLAS + CMS Joint Run 2 Combination of Higgs Boson Pair (HH) Production Searches | 2026-02-27 | Strongest LHC Run 2 constraints on Higgs trilinear self-coupling and HHVV quartic coupling, which directly constrain scalar-singlet/Higgs-portal potentials and mixing-induced shifts in lambda_3 and kappa_2V. |
| [PART-012](#part-012) | ATLAS HH -> bb gamma gamma and CMS Run 3 HH -> bbWW Di-Higgs Searches (13 + 13.6 TeV) | 2026-04-22 | Extends di-Higgs sensitivity into Run 3 (13.6 TeV), setting single-channel bounds competitive with the entire Run 2 ATLAS+CMS HH combination. |
| [PART-013](#part-013) | ATLAS Run 3 Search for Semi-Visible Higgs Decays to a Photon and Dark Photon (H -> gamma gamma_d) | 2026-06-12 | Closest 2025-2026 Run 3 LHC probe of Higgs decays to hidden/invisible sectors (portal DM link) while full Run 3 pure H->invisible combinations remain pending. |
| [PART-014](#part-014) | CMS-HIG-24-002 Published: Heavy Scalar Resonance X -> ZZ -> 4l with Broad/Narrow Widths & Interference | 2026-10-08 | HIGHEST PRIORITY for Candidate B's exact next gate ('interference, loop widths, or a published resonance statistical model / qualified resonance likelihood'): now peer-reviewed with an official HEPData DOI (10.17182/hepdata.172455) and explicit broad-width interference modeling. |
| [PART-015](#part-015) | CMS First All-Hadronic Heavy Scalar Search X -> HY -> bbVV (bb4q) Boosted Regime | 2026-09-05 | Opens the multi-TeV heavy scalar cascade channel X -> H Y(VV) with HEPData record; complements leptonic X -> ZZ and single-scalar searches for extended-scalar interpretations. |
| [PART-016](#part-016) | CMS Heavy Resonance Search X -> HY / HH in bbZZ Final States | 2026-08-11 | Directly constrains resonant X -> HH and X -> HY in bbZZ with a published HEPData record, complementing X -> ZZ -> 4l and X -> bbWW. |
| [PART-017](#part-017) | CMS First ZZ/ZH -> bb tau tau Study and High-Mass Spin-0 (X -> ZZ) & Spin-1 (Z' -> ZH) Search | 2026-07-02 | Extends heavy spin-0 X -> ZZ coverage all the way to 5 TeV (above CMS-HIG-24-002's 3 TeV ceiling) with a HEPData record; directly relevant to high-mass scalar resonance bounds. |
| [PART-018](#part-018) | ATLAS Heavy Scalar Search X -> S(WW) H(bb) and Non-Resonant HH in bbWW (Single Lepton) | 2026-11-05 | Extends X -> SH -> bbWW heavy-scalar searches to m_X = 3 TeV with explicit 2D (m_X, m_S) mass-plane coverage; directly relevant to multi-scalar/portal extensions. |
| [PART-019](#part-019) | ATLAS (199 fb^-1, 13+13.6 TeV) and CMS (132 fb^-1) Heavy Scalar Searches X -> SH/YH in bb gamma gamma | 2026-05-22 | Complementary sub-TeV heavy scalar + light singlet scalar searches with official HEPData records; probes the low-to-intermediate scalar mass window alongside single-scalar X -> ZZ. |
| [PART-020](#part-020) | CMS Heavy Scalar Resonance Search X -> YH -> bbbb (Run 2) | 2026-05-04 | Highest-branching-fraction cascade channel for extended scalar sectors (NMSSM / two-scalar portals), with published HEPData record. |
| [PART-021](#part-021) | CMS Search for Heavy Scalar/Pseudoscalar Bosons Decaying to ttbar with Interference & Threshold Excess | 2025-12-08 | Critically relevant to Candidate B's interference and width-grid gate: demonstrates both explicit 2D mass-width interference modeling (0.5-25%) in a published heavy-scalar search and the need to control non-perturbative ttbar threshold physics (eta_t). |
| [PART-022](#part-022) | ATLAS Heavy Neutral Higgs Boson Search in tau+ tau- (192 fb^-1, 13 + 13.6 TeV) | 2026-12-04 | First Run 2+3 combined heavy neutral scalar search up to 3 TeV in the fermionic tau+ tau- decay mode; provides a complementary heavy-scalar bound alongside bosonic ZZ/WW modes. |
| [PART-023](#part-023) | Dark Scalar (Higgs-Portal Mixing) Reinterpretation of LHC Higgs-to-LLP Searches Using Public HEPData | 2025-12-23 | Methodological template and direct light-scalar benchmark for Candidate B: shows how public HEPData records from ATLAS/CMS are recast into scalar-mixing-angle exclusion planes across complementary final states. |
| [PART-033](#part-033) | Short-Range ISL Review (2026), Neutron-Star Scalar Fifth-Force / Higgs-Portal Bound (2025), & Yb Isotope Shifts (2025) | 2026-09-08 | Directly connects short-range extra-dimension/Yukawa gravity tests (Eot-Wash baseline) and light-scalar Higgs-portal mixing bounds in the eV-MeV regime to Candidate B's compact extra-dimension bulk-scalar framework. |

### Helpful context for Candidate A — index

[EXO-004](#exo-004) Gaia DR4 Exoplanet Candidate Catalogue (~9,600 candidates; ~8,200 astrometric), [EXO-005](#exo-005) Gaia DR4 astrometric orbits: brown-dwarf desert, Gaia-14 AB b, and PDS 70 e, [EXO-006](#exo-006) Gaia-4 b, Gaia-5 b, and pre-DR4 astrometric companion confirmations (2025–2026), [EXO-030](#exo-030) Cassini/DE440 tightens Solar System MOND external-field quadrupole Q_2 by 40%, [EXO-032](#exo-032) NGLR-1 next-generation lunar retroreflector analysis advances LLR toward 1 mm precision, [GAL-010](#gal-010) BIG-SPARC: Next-Generation ~4,000-Galaxy Successor to SPARC (Status Baseline), [GAL-011](#gal-011) PHANGS-ALMA Cloud-Scale Molecular Gas Surface Densities and Public Tables (67 Galaxies, v2 Errata 2026), [GAL-012](#gal-012) PHANGS-JWST: Largest Extragalactic Molecular Cloud Catalog via 7.7 um PAH Emission (66 Galaxies), [GAL-013](#gal-013) GBT-EDGE / EDGE-CALIFA Survey: CO(1-0) Maps & alpha_CO Prescriptions Across 62 Nearby Galaxies, [GAL-014](#gal-014) WALLABY Pilot Survey Phase 2 Public Data Release (DR2): ~1,760 HI Detections & 126+ Kinematic Models, [GAL-015](#gal-015) Multi-Resolution HI Kinematic Modelling Method Demonstrated on MHONGOOSE Observations, [GAL-016](#gal-016) MIGHTEE-HI: Resolved Mass Models and Dark Matter Properties for 20 Galaxies with Spatially Varying M/L, [GAL-017](#gal-017) MIGHTEE-HI / LADUMA: RAR and bTFR from 130 Resolved HI-Selected Galaxies up to z ~ 0.09, [GAL-018](#gal-018) Unified HI Rotation Curve Corpus (423 Galaxies: SPARC, THINGS, LITTLE THINGS, WALLABY DR2) & Dwarf Corpus v1.3, [GAL-019](#gal-019) Euclid ERO: Bulge-Disc Decomposition of 12,786 Background Galaxies (Perseus Field), [GAL-020](#gal-020) Dark Matter and MOND Successes and Degeneracies: 147 SPARC Galaxies + Weak Lensing to ~1 Mpc, [GAL-021](#gal-021) One Acceleration Scale Under Correlated Rotation-Curve Noise: Hierarchical Inference on 153 SPARC Galaxies, [GAIA-004](#gaia-004) Gaia DR4 Epoch & Mean RVS / BP-RP Spectra, Synthetic Photometry & Apsis Parameters, [GAIA-006](#gaia-006) Gaia DR4 Dormant Stellar-Mass Black Holes — 26 Confirmed Binaries (23 New) + 100 Candidates, [GAIA-008](#gaia-008) Gaia DR4 GravLens Strong Gravitational Lens Catalogue & Lensed-Quasar Time Delays, [GAIA-021](#gaia-021) GRAVITY Collaboration (2026) — Discovery of S301, a Star Sensitive to the Spin of Sgr A*, [GAIA-022](#gaia-022) Piran, Amaro-Seoane et al. / GRAVITY (2026) — Separating Sgr A* Spin from Extended Mass via S301, S2, S55 & S38, [GAIA-024](#gaia-024) Tomaselli & Caputo (2025) — Constraints on Extended Mass & Boson Clouds Around Sgr A* from S2, [GAIA-026](#gaia-026) DESI DR2 (Nov 2026) — Milky Way Total Mass from 10,036 Outer-Halo Stars (RRL + BHB), [GAIA-029](#gaia-029) Dado et al. (2026) — Baryonic Halo Contraction Explains Low Inner-Curve Milky Way Mass Estimates, [COS-022](#cos-022) Reanalysis of the Megamaser Hubble Constant with Manticore-Local Peculiar Velocities, [COS-028](#cos-028) Euclid DR1-Foundation: First Major Release (~1,900 deg^2, >900M Galaxies, ~15,000 Strong Lenses), [GW-008](#gw-008) GW250114: Record-Loud BBH Testing Hawking's Area Law and the Kerr Metric, [GW-009](#gw-009) GW250114 Companion Fundamental-Physics Tests: Spectroscopy, Horizon Signatures & Love Numbers, [GW-014](#gw-014) GWTC-4.0 Tests of General Relativity (Papers I–III): Graviton Mass, Polarization, Remnants & Echoes, [GW-015](#gw-015) GWTC-5.0: Tests of General Relativity Across 168 Confident Multi-Detector Events, [GW-018](#gw-018) 'Lagging Sirens': Constraining GW Speed & H_0 from BNS–sGRB Time Delays Without Host Galaxies, [HIZ-001](#hiz-001) JWST Strong and Weak Lensing Mass Reconstruction of the Bullet Cluster (1E 0657-56), [HIZ-002](#hiz-002) SIDM Cross-Section Limit from Shock-to-Shock Chronometry in 11 Double Radio Relic Mergers, [HIZ-003](#hiz-003) El Gordo Merging Cluster: Single-State SIDM Core Tension and Two-State SIDM Resolution, [HIZ-004](#hiz-004) JEWELS: Public JWST Weak-Lensing Pipeline Applied to Seven UNCOVER and PEARLS Galaxy Clusters, [HIZ-005](#hiz-005) Euclid Quick Data Release (Q1): Strong Lensing Discovery Engine Catalogue (497 Lenses), [HIZ-008](#hiz-008) TDCOSMO 2026: 3% Hubble Constant Measurement from 11 Time-Delay Quasars and Resolved JWST Kinematics, [HIZ-009](#hiz-009) Expansion-History-Independent H0 and Mass-Sheet Calibration from GWTC-5.0, Pantheon+, and TDCOSMO 2025, [HIZ-010](#hiz-010) DESI Strong Lensing Searches: Single-Fiber (4,110), Pairwise DR1 (2,046+318), DR10 ML, and Cluster Lenses, [HIZ-011](#hiz-011) LaStBeRu: Consolidated Pre-Rubin Compilation of >30,000 Strong-Lens Candidates and GR gamma_PPN Test, [HIZ-012](#hiz-012) Million-Solar-Mass Dark Object Detected at z = 0.881 via VLBI Gravitational Imaging, [HIZ-013](#hiz-013) JWST Lensed Quasar Dark Matter Survey V: Hints of Core-Collapsed SIDM in 29 Quads, [IMG-002](#img-002) Vera C. Rubin Observatory Early Data Preview 2 (EDP2) & Full Data Preview 2 (DP2) Imagery, [IMG-003](#img-003) Euclid Image & Discovery of Complete Einstein Ring in NGC 6505, [IMG-004](#img-004) Euclid Quick Data Release 1 (Q1): Deep Field Mosaics, Clusters & Lens Candidates, [IMG-005](#img-005) Euclid DR1-Foundation Release: 1,900 sq deg Survey, M81, NGC 1291 & 15,000 Lens Candidates

### Helpful context for Candidate B — index

[PART-003](#part-003) CMS Early Run 3 (13.6 TeV) Inclusive and Differential Higgs Cross Sections in 4l and Diphoton Channels, [PART-024](#part-024) CMS Low-Mass Diphoton Resonance (10-70 GeV) & ATLAS Exotic H -> 4b/6b and 4tau Scalar Searches, [PART-025](#part-025) CMS Heavy Neutral Higgs A/H -> ZH (ttZ) & ATLAS Dark Higgs -> HH + MET Searches (Run 2), [PART-027](#part-027) 2026 Update of the European Strategy for Particle Physics (ESPP): FCC-ee Preferred Next Flagship, [PART-028](#part-028) LUX-ZEPLIN (LZ) 4.2 Tonne-Year WIMP Search and Low-Energy Electron-Recoil Bounds, [PART-029](#part-029) LZ Extended Nuclear Recoil Window (up to ~270 keV) Observes 248 keV Candidate Event, [PART-030](#part-030) XENONnT (3.1 t-yr), PandaX-4T (259 d), Combined DIAMX Fit (~8.8 t-yr), & DarkSide-20k vTiles Milestone

### Helpful context for both candidates — index

[COS-003](#cos-003) DESI DR2 BAO + DR1 Full-Shape Neutrino Mass Bounds and Oscillation Tension, [COS-005](#cos-005) DESI Full-Shape Modified Gravity (mu-Sigma) and Fifth-Force Range (<18 Mpc) Constraints, [COS-013](#cos-013) ACT DR6 Constraints on Extended Cosmological Models, [COS-021](#cos-021) GWTC-4.0 Official LVK Cosmology & GWTC-5.0 + TDCOSMO Distance-Sum-Rule H0, [COS-026](#cos-026) HSC-Y3 DESI Photo-z Recalibration, 3-Point Shear, Dynamical DE & Unified Stage III Reanalysis, [COS-032](#cos-032) Colloquium: The Cosmic Dipole Anomaly (>5-sigma Tension with CMB Kinematic Frame), [GW-012](#gw-012) GW241011 & GW241110: Asymmetric, Rapidly Spinning Black Holes Pointing to Hierarchical Mergers, [GW-020](#gw-020) LVK Isotropic Stochastic Gravitational-Wave Background Upper Limits (O1–April 2025)

### Upgrades a tracked regime baseline (not a test of A or B) — index

[EXO-001](#exo-001) NASA Exoplanet Archive live confirmed census: 6,488 exoplanets (2025–2026 surge), [EXO-029](#exo-029) BepiColombo achieves Mercury orbit insertion (Nov 21, 2026) and MPO/Mio separation (Dec 9–10, 2026), [EXO-031](#exo-031) Independent LLR equivalence-principle test across EPM21, INPOP21, and DE430 ephemerides, [GAL-023](#gal-023) Mass Models of CLASH Galaxy Clusters from Non-Parametric Weak-Lensing Reconstruction, [GAL-024](#gal-024) MUSE-DARK III: Evolution of the Radial Acceleration Relation at 0.33 < z < 1.44, [GAL-025](#gal-025) The Radial Acceleration Relation at the Low-Mass Dwarf Frontier (10^4 < M_bar < 10^7.5 Msun), [GAL-026](#gal-026) Gaia DR4 Milky Way Circular Velocity Curve: Cepheids & Global Orbit-Superposition Models (Dec 2026), [GAL-027](#gal-027) Self-Consistent Jeans Analysis of the Milky Way Rotation Curve: Declining Outer Slope Persists, [GAL-028](#gal-028) Dark Matter Fraction Derived from the M31 Rotation Curve Including a 2–3 Gyr Major Merger, [GAL-029](#gal-029) NGC 1052-DF9: Third Dark-Matter-Free Galaxy Confirmed Along the Bullet-Dwarf Trail, [GAL-030](#gal-030) A Giant Dark Matter Core Extending Far Beyond the Stars of Dwarf Galaxy UGCA 320 (MHONGOOSE + MUSE), [GAIA-007](#gaia-007) Gaia DR4 All-Sky Microlensing Catalogue — 1,360 Events & 192 Astrometric Lens Masses, [GAIA-009](#gaia-009) Gaia-CRF4 Quasar Frame (2.83M Sources), Solar System Acceleration (~40σ) & Galaxies Catalogue, [GAIA-011](#gaia-011) Gaia DR4 Solar System Objects — 436.5k Bodies, 314 Comets, 718 Binary Candidates & 87 Masses, [GAIA-023](#gaia-023) GRAVITY Collaboration (Dec 2026) — 2PN Inverse Reconstruction of Sgr A*'s 3D Spin Vector from S301, [GAIA-027](#gaia-027) Medina et al. (2025) — Milky Way Outer-Halo Mass from DESI DR1 (50–100 kpc), [GAIA-028](#gaia-028) Wu et al. (2025) — Continuous Milky Way Escape Velocity Curve to ~50 kpc (LAMOST + Gaia DR3), [GAIA-030](#gaia-030) Hypervelocity Stars (2025) — LMC SMBH Origin of Half of Unbound HVSs & VLT/FORS2 Survey, [COS-001](#cos-001) DESI Data Release 1 (DR1) Public Spectroscopic Data Release, [COS-002](#cos-002) DESI DR2 BAO Results I & II and Extended Dark Energy Analysis (w0-wa), [COS-004](#cos-004) DESI DR1 Full-Shape (Power Spectrum + LRG Bispectrum) Combined with DR2 BAO, [COS-006](#cos-006) DESI DR2 Spatial Curvature Alternative, Frequentist Profile Likelihoods, and Redshift-Drift Critiques, [COS-007](#cos-007) Dovekie Open-Source Cross-Calibration & DES-Dovekie Recalibrated SN Ia Cosmology, [COS-008](#cos-008) Supernovae Unite: Merging Pantheon+ and DES-SN5YR (2,884 SNe Ia), [COS-009](#cos-009) Union3 + UNITY1.5: Peer-Reviewed ApJ Release and Public Repositories, [COS-010](#cos-010) Union3.1 Host-Mass Revision & Banana Split (UNITY1.8 Two-Population SN Ia Model), [COS-012](#cos-012) ACT DR6 Power Spectra, Likelihoods, Foreground Validation, and LCDM Parameters, [COS-014](#cos-014) SPT-3G D1: Deepest CMB TT/TE/EE Power Spectra, candl Likelihood, and CMB_SPA, [COS-015](#cos-015) SPT-3G D1 Quadratic-Estimator CMB Lensing Reconstruction and Cosmology, [COS-016](#cos-016) Planck PR4/NPIPE Likelihood Comparison, CamSpec-NPIPE-lite, and Python HiLLiPoP, [COS-018](#cos-018) SH0ES JWST Cycle 1+2 Cepheids: Background-Free NGC 3447 Test and H0 = 73.49 ± 0.93, [COS-019](#cos-019) CCHP JWST + HST Status Report: TRGB H0 = 70.39 and JAGB H0 = 67.80, [COS-020](#cos-020) TDCOSMO 2026 (and 2025): 3% Strong-Lensing Time-Delay H0 = 71.1 +2.4/-2.3, [COS-023](#cos-023) KiDS-Legacy (DR5): Complete 1,347 deg^2 Cosmic Shear Resolves S8 Tension with Planck, [COS-024](#cos-024) DES Year 6 (Y6): Final 3x2pt and Cosmic Shear Cosmological Constraints, [COS-025](#cos-025) Full DES Y6 Multi-Probe Dynamical Dark Energy (SNe Ia + BAO + 3x2pt), [GW-001](#gw-001) GWTC-4.0: O4a Gravitational-Wave Transient Catalog & Open Data Release, [GW-002](#gw-002) GWTC-4.1 (Updated O4a) and GWTC-5.0 (O4b) Transient Catalogs & Open Data, [GW-003](#gw-003) GWTC-6.0: End-of-O4 (O4c) Gravitational-Wave Transient Catalog & Open Data (490 Total Events), [GW-011](#gw-011) GW230814: Loudest GWTC-4.0 Signal (SNR 42.4, Single Detector) & First l=\|m\|=4 Mode, [GW-013](#gw-013) GW240925 & GW250207: First Informative Astrophysical Calibration of GW Detectors (SNR ~69), [GW-016](#gw-016) GWTC-4.0 & GWTC-5.0 Standard-Siren Cosmology and Modified GW Propagation (Xi_0), [GW-017](#gw-017) GWTC-6.0: H_0 & Modified Gravitational-Wave Propagation from 303 Standard Sirens, [GW-026](#gw-026) EHT M87* Multi-Year Polarized Imaging (2017–2021): Polarization Flip & Persistent Ring, [GW-028](#gw-028) Sgr A* Near-Infrared Flare Polarization as a Probe of Exotic Compact Objects, [PART-026](#part-026) LHC Run 3 Conclusion (June 2026), Long Shutdown 3 Start, and HL-LHC Schedule (June 2030), [PART-031](#part-031) Fermilab Muon g-2 Final Result (127 ppb, June 2025) & Theory Initiative 2025 Whitepaper, [PART-032](#part-032) KATRIN Direct Electron-Antineutrino Mass Upper Limit Improved to < 0.45 eV (Science 2025), [PART-034](#part-034) Quantum Free-Fall & CSS Space Atom-Interferometer WEP Tests (2026) + CODATA 2022 Publication & 2026 Deadline, [HIZ-007](#hiz-007) TDCOSMO 2025: Blind Strong-Lensing Time-Delay H0 Measurement Using JWST/Keck/VLT Kinematics, [HIZ-014](#hiz-014) ALMA Long-Baseline Reanalysis of SDP.81: Prior Subhalo Detection Likely Spurious Multipole Degeneracy, [HIZ-017](#hiz-017) Dynamically Cold Disks at 3 <= z <= 5: Comparison Between ALMA [C II] Observations and TNG50, [HIZ-018](#hiz-018) MoM-z14: Highest Spectroscopically Confirmed Galaxy Redshift (z_spec = 14.44, 280 Myr Post-Big Bang), [HIZ-019](#hiz-019) Too Many or Too Bright? Four-Year JWST Meta-Analysis of the UV Luminosity Function at z > 9, [HIZ-020](#hiz-020) What Shapes the Bright End of the UV Luminosity Function? 1,365 JADES Galaxies (3 <= z <= 9), [HIZ-023](#hiz-023) HERA Phase II First 21-cm Power Spectrum Upper Limits Across 5.6 <= z <= 24.4, [HIZ-024](#hiz-024) NenuFAR Deepest Cosmic Dawn 21-cm Power Spectrum Limits at z = 17.0 and z = 20.3, [HIZ-025](#hiz-025) MWA Deepest 21-cm EoR Limits (268 h EoR0) and Gaussian-Component Improvement at z = 6.5-7.0, [HIZ-026](#hiz-026) LOFAR Multi-Redshift EoR Upper Limits (z = 8.3-10.1) and First 3C196 Field Limit (z = 9.16), [HIZ-027](#hiz-027) EDGES Global 21-cm Pipeline Documentation, Open-Source Software, and Raw Data Public Release, [IMG-001](#img-001) Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids), [IMG-007](#img-007) SPHEREx Launch, First Light & First 102-Band All-Sky Infrared Map, [IMG-008](#img-008) SPHEREx Data Release 1 (DR1) Spectral Images & 102-Channel All-Sky Cube, [IMG-014](#img-014) JWST Confirmation & Image of MoM-z14 at z_spec = 14.44 (280 Myr Post-Big Bang), [IMG-022](#img-022) Event Horizon Telescope M87* Multi-Epoch Polarization Flip (2017–2021 Observations), [IMG-025](#img-025) Nancy Grace Roman Space Telescope Launch (Aug 30, 2026) & First Light Images (Dec 7, 2026), [IMG-026](#img-026) ALMA Oxygen Discovery & Visual Release for JADES-GS-z14-0 (eso2507), [IMG-027](#img-027) SKA-Low First Image (Mar 2025) & SKA-Mid First Fringes (Jan 2026) on Path to MeerKAT Integration, [IMG-028](#img-028) Simons Observatory LAT First Light (Feb 22, 2025) & Full Observatory Online (Late 2026), [IMG-032](#img-032) ESA Gaia End of Science Observations (Jan 15, 2025) & Spacecraft Passivation (Mar 27, 2025)

## Images & Visual Observations Index

| ID | Title | Date | Facility | Image / Page Link | Credit & Licence |
|---|---|---|---|---|---|
| [EXO-002](#exo-002) | NASA marks 6,000 confirmed exoplanets milestone | 2025-09-17 | NASA / NExScI | [Artist's concept commemorating 6,000 confirmed exoplanets](https://assets.science.nasa.gov/dynamicimage/assets/science/astro/exo-explore/exoplanet-artists-concepts/e1-6000-exoplanets-artists-concept-web.jpg?w=1024&fit=clip) | NASA/JPL-Caltech (NASA public domain media guidelines) |
| [EXO-009](#exo-009) | JWST NIRSpec/PRISM places strict limits on secondary atmospheres for TRAPPIST-1 d | 2025-08-13 | JWST NIRSpec/PRISM (Piaulet-Ghorayeb et al.) | [ESA/Webb illustration and spectrum graphic for TRAPPIST-1 d](http://cdn.esawebb.org/archives/images/screen/weic2516a.jpg) | ESA/Webb, NASA, CSA, J. Olmsted (STScI) (ESA/Webb CC BY 4.0) |
| [EXO-013](#exo-013) | TWA 7 b: JWST's first directly imaged exoplanet discovery and lightest imaged planet | 2025-06-25 | JWST MIRI Coronagraphy (Lagrange et al.) | [JWST/MIRI coronagraphic image revealing candidate planet TWA 7 b in the debris disk gap](http://cdn.esawebb.org/archives/images/screen/weic2512.jpg) | ESA/Webb, NASA, CSA, A.-M. Lagrange (CNRS/UGA) (ESA/Webb CC BY 4.0) |
| [EXO-016](#exo-016) | Newborn multi-planet imaging: WISPIT 1 b/c, WISPIT 2 b/c, and HD 135344 A b | 2026-04 | VLT/Paranal, MagAO-X, LBT, VLTI (ESO) | [VLT/ERIS image of a newborn planet candidate sculpting the disk around HD 135344B/A](https://cdn.eso.org/images/screen/eso2513a.jpg) | ESO/F. Maio et al./T. Stolker et al./ALMA (ESO/NAOJ/NRAO)/N. van der Marel et al. (ESO CC BY 4.0) |
| [EXO-022](#exo-022) | Nancy Grace Roman Space Telescope launches (Aug 30, 2026) and releases first light (Dec 7, 2026) | 2026-12-07 | NASA / STScI Nancy Grace Roman Space Telescope | [Nancy Grace Roman Space Telescope first-light release featured image](https://www.nasa.gov/wp-content/uploads/2026/12/roman-first-7.jpg) | NASA/STScI (NASA public domain media guidelines) |
| [EXO-026](#exo-026) | Vera C. Rubin Observatory early Solar System flood: 2025 MN45, 11,000+ asteroids, and ~380 TNOs | 2026-04 | NSF–DOE Vera C. Rubin Observatory / NOIRLab | [Illustration of record-breaking ultra-fast-rotating asteroid 2025 MN45 observed by Rubin Observatory](http://storage.noirlab.edu/media/archives/images/screen/noirlab2601a.jpg) | NSF–DOE Vera C. Rubin Observatory/NOIRLab/SLAC/AURA/P. Marenfeld (NOIRLab CC BY 4.0) |
| [GAIA-001](#gaia-001) | Gaia Data Release 4 (DR4) — Overall Catalogue, Archive & Release Metadata | 2026-12-02 | ESA / Gaia / DPAC | [Gaia DR4 all-sky stellar density map from gaia_source (2 billion sources, logarithmic grey scale).](https://www.cosmos.esa.int/documents/29201/25822744/gaia_dr4_nsrc_cartesian_2000x1000.png/463e34ab-7a7c-efbd-e0b9-9531561514ac?t=1795953706176) | ESA/Gaia/DPAC (Sandro Moreira, Andre Moitinho, LIP) (CC BY-SA 3.0) |
| [GAIA-001](#gaia-001) | Gaia Data Release 4 (DR4) — Overall Catalogue, Archive & Release Metadata | 2026-12-02 | ESA / Gaia / DPAC | [Gaia DR4 all-sky RGB colour flux map (G_RP, G, G_BP) from gaia_source.](https://www.cosmos.esa.int/documents/29201/25822741/gaia_dr4_rgb_hammer_small.png/545e5ccd-c7f0-cffd-bfa2-574260a26047?t=1796135141418) | ESA/Gaia/DPAC (Sandro Moreira, Andre Moitinho, LIP) (CC BY-SA 3.0) |
| [GAIA-002](#gaia-002) | Gaia DR4 Epoch Astrometry, Epoch Images & Nearest-Stars Dynamics (fit_astrometry.py Upgrade) | 2026-12-02 | ESA / Gaia / DPAC | [Observation count sky map comparing Gaia DR1, DR2, DR3, and DR4 over 66 months.](https://www.cosmos.esa.int/documents/29201/25823118/gdr4_epoch_counts_small.png/aedd0676-8cce-ae12-5b74-10a1d4bc1483?t=1794951535806) | ESA/Gaia/DPAC (Mark Taylor, Tineke Roegiers) (CC BY-SA 3.0 IGO) |
| [GAIA-005](#gaia-005) | Gaia DR4 Non-Single Stars (NSS) Catalogue — 32.2M Binary & Multiple Solutions | 2026-12-02 | ESA / Gaia / DPAC (CU4/NSS) | [Orbital period distribution across Gaia DR4 unresolved NSS categories (eclipsing, spectroscopic, AstroSpectro, astrometric, multiple orbits).](https://www.cosmos.esa.int/documents/29201/25823095/Period_Hist.png/f3ca907f-46e9-c164-4267-f95511dcfcf3?t=1795884622718) | ESA/Gaia/DPAC (CU4/NSS, Sébastien Faes) (CC BY-SA 3.0 IGO) |
| [GAIA-006](#gaia-006) | Gaia DR4 Dormant Stellar-Mass Black Holes — 26 Confirmed Binaries (23 New) + 100 Candidates | 2026-12-02 | ESA / Gaia / DPAC | [Infographic of Gaia DR4 dormant black hole discoveries (23 new BHs, BH21, BH15, BH4).](https://www.cosmos.esa.int/documents/29201/25822735/Infographic_BlackHoles_smaller.png/46ca32a9-c8d5-0732-86b9-cf05584563b2?t=1794952240377) | ESA/Gaia/DPAC (Valentin Reichel, Tineke Roegiers) (CC BY-SA 3.0 IGO) |
| [GAIA-006](#gaia-006) | Gaia DR4 Dormant Stellar-Mass Black Holes — 26 Confirmed Binaries (23 New) + 100 Candidates | 2026-12-02 | ESA / Gaia / DPAC | [Face-on Milky Way map of all 26 Gaia stellar-mass BHs (BH1-BH3 yellow, 23 new white).](https://www.cosmos.esa.int/documents/29201/25822735/BHFaceOnFull_WithLegend-2026-11-05_small.jpeg/6618ef2f-5fc9-22a6-7277-0a11ef746b72?t=1794953846236) | ESA/Gaia/DPAC (S. Faes, P. Panuzzo, J. Sahlmann) (CC BY-SA 3.0 IGO) |
| [GAIA-009](#gaia-009) | Gaia-CRF4 Quasar Frame (2.83M Sources), Solar System Acceleration (~40σ) & Galaxies Catalogue | 2026-12-03 | ESA / Gaia / DPAC | [Error ellipse of Solar System acceleration direction in Galactic coordinates showing offset toward the LMC/SMC.](https://www.cosmos.esa.int/documents/29201/25823089/SolarSystemAccelerationDirection.png/cbbae6ec-fa2e-5957-348a-411ab99f8934?t=1796159985966) | ESA/Gaia/DPAC (Sergei Klioner, arXiv:2612.06165) (CC BY-SA 3.0 IGO) |
| [GAIA-010](#gaia-010) | Gaia DR4 Crowded-Field 2D SIF Images (9 Regions, 19.7M Sources) & Local Group Kinematics | 2026-12-02 | ESA / Gaia / DPAC | [Comparison of Sagittarius I cutout between Gaia DR4 SIF crowded-field image and Euclid Q2 image.](https://www.cosmos.esa.int/documents/29201/25822744/SIFCrowdedFields_Comparison_Gaiasif_cutout_200.png/f9471d84-e979-d1d8-7fa6-60e1d601126c?t=1795905222683) | ESA/Gaia/DPAC & ESA/Euclid/Euclid Consortium/NASA/Q2-2026 (A. Mints) (CC BY-SA 3.0) |
| [GAIA-010](#gaia-010) | Gaia DR4 Crowded-Field 2D SIF Images (9 Regions, 19.7M Sources) & Local Group Kinematics | 2026-12-02 | ESA / Gaia / DPAC | [Rotation of Andromeda (M31) and Triangulum (M33) mapped from Gaia DR4 proper motions.](https://www.cosmos.esa.int/documents/29201/25823086/m31-size0.png/83850eed-3608-e65b-4c6f-2d7df028f7ce?t=1795894092334) | ESA/Gaia/DPAC (Mark Taylor, Tineke Roegiers) (CC BY-SA 3.0 IGO) |
| [GAIA-011](#gaia-011) | Gaia DR4 Solar System Objects — 436.5k Bodies, 314 Comets, 718 Binary Candidates & 87 Masses | 2026-12-02 | ESA / Gaia / DPAC | [Asteroid family proper elements coloured by Gaia DR4 reflectance spectral classes.](https://www.cosmos.esa.int/documents/29201/25757515/AsteroidFamilies_proper_realistic_white_high_small.png/3dfac513-8653-c613-657d-49b63c05d4c0?t=1795865478824) | ESA/Gaia/DPAC (Paolo Tanga) (CC BY-SA 3.0 IGO) |
| [GW-027](#gw-027) | EHT 2026 M87* Time-Lapse Monitoring Campaign & April 3, 2026 'First-Look' Image | 2026-04-03 | Event Horizon Telescope (EHT) / IRAM (NOEMA & 30m) | [EHT 2026 M87* first-look single-scan (April 3, 2026) reconstruction (announced by IRAM/EHT partner institutes; direct image URL not retrieved due to HTTP 403 on eventhorizontelescope.org)](https://www.iram-institute.org/) | EHT Collaboration / IRAM (See institute release page) |
| [HIZ-001](#hiz-001) | JWST Strong and Weak Lensing Mass Reconstruction of the Bullet Cluster (1E 0657-56) | 2025-03-27 | JWST (GO-4598) / Cha, Jee et al. | [JWST/NIRCam + Chandra X-ray + dark-matter lensing map composite of the Bullet Cluster (released 2025-06-30, News Release 2025-128)](https://assets.science.nasa.gov/dynamicimage/assets/science/missions/webb/science/2025/06/STScI-01JXZNMPVWMHQN2BSTCBA3YFAQ.png?w=1024&h=430&fit=clip) | NASA, ESA, CSA, STScI, CXC, M. Bradac, S. Cha, M. J. Jee (NASA/STScI public release image (STScI-01JXZNMPVWMHQN2BSTCBA3YFAQ)) |
| [HIZ-006](#hiz-006) | Euclid DR1-Foundation ECLIPSE Strong Lens Catalogue (15,072 High-Confidence Candidates) | 2026-11-12 | ESA / Euclid Collaboration (Lines et al.) | [ECLIPSE strong lensing collage and Grade A+B mosaic (hosted in Zenodo record 19654904)](https://zenodo.org/records/19654904) | ESA / Euclid Consortium (ECLIPSE) (See Zenodo record 19654904 (contains strong_lensing_collage.png 6.55 MB and ECLIPSE_grade_AB_mosaic.jpg 121 MB)) |
| [HIZ-031](#hiz-031) | Direct High-Definition Imaging of a Cosmic Web Filament Connecting a Quasar Pair at z ~ 3.22 (MUDF) | 2025-01-29 | VLT/MUSE (MUDF) / Tornotti, Fumagalli, Fossati et al. | [source](https://arxiv.org/abs/2406.17035) | See entry |
| [IMG-001](#img-001) | Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids) | 2025-06-23 | NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC | [The Cosmic Treasure Chest (Virgo Cluster wide-field excerpt, noirlab2521a)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521a.jpg) | NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA (CC BY 4.0 (NSF NOIRLab standard media license)) |
| [IMG-001](#img-001) | Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids) | 2025-06-23 | NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC | [Trifid and Lagoon Nebulae (M20 and M8 mosaic, noirlab2521b)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521b.jpg) | NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA (CC BY 4.0 (NSF NOIRLab standard media license)) |
| [IMG-001](#img-001) | Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids) | 2025-06-23 | NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC | [Excerpts from Virgo Cluster (noirlab2521c)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521c.jpg) | NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA (CC BY 4.0 (NSF NOIRLab standard media license)) |
| [IMG-001](#img-001) | Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids) | 2025-06-23 | NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC | [Trifid and Lagoon Nebulae Excerpt: NGC 6544 (noirlab2521aj)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521aj.jpg) | NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA (CC BY 4.0 (NSF NOIRLab standard media license)) |
| [IMG-002](#img-002) | Vera C. Rubin Observatory Early Data Preview 2 (EDP2) & Full Data Preview 2 (DP2) Imagery | 2026-12-15 | NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC | [Rubin Observatory Data Preview 2 (DP2) documentation & release overview portal](https://dp2.lsst.io/) | NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC (CC BY 4.0 (public outreach/documentation imagery; raw DP2 FITS restricted to Rubin data-rights holders)) |
| [IMG-003](#img-003) | Euclid Image & Discovery of Complete Einstein Ring in NGC 6505 | 2025-02-10 | ESA / Euclid Collaboration | [Euclid wide-field image of the bright Einstein ring around galaxy NGC 6505](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_image_of_a_bright_Einstein_ring_around_galaxy_NGC_6505) | ESA/Euclid/Euclid Consortium/NASA, image processing by J.-C. Cuillandre, G. Anselmi, T. Li (CC BY-SA 3.0 IGO (ESA/Euclid standard license)) |
| [IMG-003](#img-003) | Euclid Image & Discovery of Complete Einstein Ring in NGC 6505 | 2025-02-10 | ESA / Euclid Collaboration | [Close-up of the Einstein ring around galaxy NGC 6505](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Close-up_of_the_Einstein_ring_around_galaxy_NGC_6505) | ESA/Euclid/Euclid Consortium/NASA (CC BY-SA 3.0 IGO (ESA/Euclid standard license)) |
| [IMG-004](#img-004) | Euclid Quick Data Release 1 (Q1): Deep Field Mosaics, Clusters & Lens Candidates | 2025-03-19 | ESA / Euclid Collaboration / NASA IPAC IRSA | [Euclid Deep Field North preview mosaic (March 2025 Q1 release)](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_Deep_Field_North_preview) | ESA/Euclid/Euclid Consortium/NASA (CC BY-SA 3.0 IGO (ESA/Euclid standard license)) |
| [IMG-005](#img-005) | Euclid DR1-Foundation Release: 1,900 sq deg Survey, M81, NGC 1291 & 15,000 Lens Candidates | 2026-11-12 | ESA / Euclid Collaboration / NASA IPAC IRSA (ENSCI) | [Euclid mission portal showcasing DR1-Foundation mosaics (M81 group, NGC 1291, Horologium Supercluster, ~500-gigapixel northern mosaic)](https://media.esa.int/legacy/web/images/science_exploration/space_science/euclid/24495542-14-eng-GB/370983/image-thumb__370983__social_share/Euclid.1ee6bfad.jpg) | ESA/Euclid/Euclid Consortium/NASA (CC BY-SA 3.0 IGO (ESA/Euclid standard license)) |
| [IMG-006](#img-006) | Gaia Data Release 4 (DR4): Sky Maps, Crowded Fields & 373 Diffuse-Light Candidate Quick-Looks | 2026-12-02 | ESA / Gaia DPAC | [Gaia DR4 quick-look images and supplementary data portal for 373 diffuse-light candidates](https://www.cosmos.esa.int/web/gaia/dr4-quick-look-images-and-supplementary-data-for-373-diffuse-light-candidates) | ESA/Gaia/DPAC (CC BY-SA 3.0 IGO (ESA/Gaia standard license)) |
| [IMG-006](#img-006) | Gaia Data Release 4 (DR4): Sky Maps, Crowded Fields & 373 Diffuse-Light Candidate Quick-Looks | 2026-12-02 | ESA / Gaia DPAC | [Gaia DR4 crowded fields multi-order coverage map (all-sky crowding visualization)](https://www.cosmos.esa.int/web/gaia/dr4-crowded-fields-multi-order-coverage-map) | ESA/Gaia/DPAC (CC BY-SA 3.0 IGO (ESA/Gaia standard license)) |
| [IMG-007](#img-007) | SPHEREx Launch, First Light & First 102-Band All-Sky Infrared Map | 2025-12-18 | NASA / JPL / Caltech (SPHEREx) | [SPHEREx first all-sky infrared map showing stars, hot gas, and cosmic dust across 102 bands](https://d2pn8kiwq2w21t.cloudfront.net/original_images/e1a-SPHEREx_all_sky_stars_and_gas-dust.jpg) | NASA/JPL-Caltech (NASA public domain / NASA Media Usage Guidelines) |
| [IMG-008](#img-008) | SPHEREx Data Release 1 (DR1) Spectral Images & 102-Channel All-Sky Cube | 2026-11 | NASA / JPL / Caltech / IPAC IRSA | [SPHEREx all-sky infrared visual companion (see Dec 2025 JPL release; DR1 provides the calibrated 102-channel FITS spectral cube)](https://d2pn8kiwq2w21t.cloudfront.net/original_images/e1a-SPHEREx_all_sky_stars_and_gas-dust.jpg) | NASA/JPL-Caltech/IPAC (NASA public domain / NASA Media Usage Guidelines) |
| [IMG-009](#img-009) | JWST + Chandra Bullet Cluster (1E 0657-56) High-Resolution Mass & Dark Matter Map | 2025-06-30 | NASA / ESA / CSA / STScI / Chandra X-ray Center (GO-4598) | [JWST NIRCam + Chandra X-ray composite of the Bullet Cluster showing inferred mass/dark matter offset from hot X-ray gas](https://assets.science.nasa.gov/dynamicimage/assets/science/missions/webb/science/2025/06/STScI-01JXZNMPVWMHQN2BSTCBA3YFAQ.png?w=1024&h=430&fit=clip) | NASA, ESA, CSA, STScI; X-ray: NASA/CXC/CfA; Mass map: S. Cha, M. J. Jee (Yonsei Univ.), M. Bradač (NASA public domain / ESA/Webb CC BY 4.0 (check Chandra credit notice)) |
| [IMG-010](#img-010) | JWST MIRI Direct-Imaging Evidence of Saturn-Mass Exoplanet TWA 7b | 2025-06-25 | NASA / ESA / CSA / STScI (JWST MIRI) | [High-contrast MIRI coronagraph image of TWA 7b within the young TWA 7 debris disk (weic2512)](https://cdn.esawebb.org/archives/images/screen/weic2512.jpg) | ESA/Webb, NASA, CSA, A. M. Lagrange, M. Zamani (ESA/Webb) (CC BY 4.0 (ESA/Webb standard license)) |
| [IMG-011](#img-011) | JWST MIRI Picture of the Month: Starburst Galaxy Messier 82 (M82) | 2025-06-30 | NASA / ESA / CSA / STScI (JWST) | [A starburst shines in infrared: Messier 82 (potm2506a)](https://cdn.esawebb.org/archives/images/screen/potm2506a.jpg) | ESA/Webb, NASA & CSA, A. Bolatto (CC BY 4.0 (ESA/Webb standard license)) |
| [IMG-012](#img-012) | JWST 3rd Science Anniversary Image: Cat's Paw Nebula (NGC 6334) | 2025-07-10 | NASA / ESA / CSA / STScI (JWST) | [Cat's Paw Nebula (NGC 6334) NIRCam 3rd anniversary portrait (weic2513a)](https://cdn.esawebb.org/archives/images/screen/weic2513a.jpg) | NASA, ESA, CSA, STScI (CC BY 4.0 (ESA/Webb standard license) / NASA public domain) |
| [IMG-013](#img-013) | JWST NIRCam View of the Helix Nebula (NGC 7293) | 2026-01-20 | NASA / ESA / CSA / STScI (JWST) | [Helix Nebula (NIRCam image, weic2601a)](https://cdn.esawebb.org/archives/images/screen/weic2601a.jpg) | NASA, ESA, CSA, STScI, A. Pagan (STScI) (CC BY 4.0 (ESA/Webb standard license) / NASA public domain) |
| [IMG-014](#img-014) | JWST Confirmation & Image of MoM-z14 at z_spec = 14.44 (280 Myr Post-Big Bang) | 2026-01-28 | NASA / ESA / CSA / STScI (JWST NIRCam + NIRSpec) | [COSMOS Field MoM-z14 galaxy NIRCam pullout image (weic2603a)](https://cdn.esawebb.org/archives/images/screen/weic2603a.jpg) | NASA, ESA, CSA, STScI, R. Naidu (MIT), P. Oesch (Univ. of Geneva) (CC BY 4.0 (ESA/Webb standard license) / NASA public domain) |
| [IMG-015](#img-015) | JWST 4th Science Anniversary Image: Centaurus A (NGC 5128) | 2026-07-06 | NASA / ESA / CSA / STScI (JWST) | [Centaurus A (MIRI image, weic2615a)](https://cdn.esawebb.org/archives/images/screen/weic2615a.jpg) | NASA, ESA, CSA, STScI; Image Processing: A. Pagan (STScI), J. Depasquale (STScI), M. Garcia Marin (ESA Office at STScI) (CC BY 4.0 (ESA/Webb standard license) / NASA public domain) |
| [IMG-015](#img-015) | JWST 4th Science Anniversary Image: Centaurus A (NGC 5128) | 2026-07-06 | NASA / ESA / CSA / STScI (JWST) | [Centaurus A (MIRI + NIRCam combined image, weic2615b)](https://cdn.esawebb.org/archives/images/screen/weic2615b.jpg) | NASA, ESA, CSA, STScI; Image Processing: A. Pagan, J. Depasquale, M. Garcia Marin (CC BY 4.0 (ESA/Webb standard license) / NASA public domain) |
| [IMG-016](#img-016) | Joint Hubble & JWST Image: Ghostly Cat's Head Nebula in Carina | 2026-10-29 | NASA / ESA / CSA / STScI (Hubble WFC3 + JWST NIRCam & MIRI) | [Cat's Head Nebula (Hubble WFC3, Webb NIRCam, and Webb MIRI comparison, weic2622a)](https://cdn.esawebb.org/archives/images/screen/weic2622a.jpg) | NASA & ESA (CC BY 4.0 (ESA/Webb & ESA/Hubble standard license) / NASA public domain) |
| [IMG-017](#img-017) | Hubble Space Telescope 35th Anniversary Commemorative Image Suite (heic2505) | 2025-04-23 | NASA / ESA / STScI (Hubble Space Telescope) | [Hubble 35th Anniversary showcase image suite (Mars, NGC 2899, Rosette Nebula, NGC 5335; heic2505)](https://esahubble.org/news/heic2505/) | NASA, ESA, STScI (CC BY 4.0 (ESA/Hubble standard license) / NASA public domain) |
| [IMG-018](#img-018) | Hubble Space Telescope 36th Anniversary: Trifid Nebula (M20) & HH 399 29-Year Comparison | 2026-04-20 | NASA / ESA / STScI (Hubble Space Telescope) | [Trifid Nebula (M20) and Herbig–Haro 399 jet — Hubble 36th anniversary release (heic2608)](https://esahubble.org/news/heic2608/) | NASA, ESA, STScI (CC BY 4.0 (ESA/Hubble standard license) / NASA public domain) |
| [IMG-019](#img-019) | Interstellar Comet 3I/ATLAS (C/2025 N1): Multi-Observatory Imaging Campaign | 2026-07-06 | ATLAS / Vera C. Rubin / HST / JWST / ESO VLT / Gemini South & North / NASA Mars Assets / ESA Juice | [Growing tail of interstellar comet 3I/ATLAS captured by Gemini South (noirlab2525a)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2525a.jpg) | International Gemini Observatory / NOIRLab / NSF / AURA / Shadow the Scientists (CC BY 4.0 (NSF NOIRLab standard media license)) |
| [IMG-019](#img-019) | Interstellar Comet 3I/ATLAS (C/2025 N1): Multi-Observatory Imaging Campaign | 2026-07-06 | ATLAS / Vera C. Rubin / HST / JWST / ESO VLT / Gemini South & North / NASA Mars Assets / ESA Juice | [Greenish post-perihelion glow of comet 3I/ATLAS on 26 November 2025 from Gemini North (noirlab2532a)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2532a.jpg) | International Gemini Observatory / NOIRLab / NSF / AURA / Shadow the Scientists (CC BY 4.0 (NSF NOIRLab standard media license)) |
| [IMG-019](#img-019) | Interstellar Comet 3I/ATLAS (C/2025 N1): Multi-Observatory Imaging Campaign | 2026-07-06 | ATLAS / Vera C. Rubin / HST / JWST / ESO VLT / Gemini South & North / NASA Mars Assets / ESA Juice | [ESO VLT image of interstellar comet 3I/ATLAS taken 18 January 2026 (eso2608a)](https://www.eso.org/public/images/eso2608a/) | ESO (CC BY 4.0 (ESO standard license)) |
| [IMG-020](#img-020) | Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival) | 2026-12-16 | NASA / Chandra X-ray Center (SAO/Harvard) | [Tycho's Supernova Remnant (Chandra, Nov 30, 2026)](https://chandra.harvard.edu/photo/2026/tycho/) | X-ray: NASA/CXC/SAO (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-020](#img-020) | Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival) | 2026-12-16 | NASA / Chandra X-ray Center (SAO/Harvard) | [Sagittarius A East near the Galactic Center (Chandra, Sep 30, 2026)](https://chandra.harvard.edu/photo/2026/sgrae/) | X-ray: NASA/CXC/SAO (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-020](#img-020) | Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival) | 2026-12-16 | NASA / Chandra X-ray Center (SAO/Harvard) | [Galaxy Gallery — 16-image multiwavelength composite (Chandra/JWST/HST, Aug 25, 2026)](https://chandra.harvard.edu/photo/2026/galaxies/) | X-ray: NASA/CXC; Optical/IR: NASA/ESA/CSA/STScI (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-020](#img-020) | Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival) | 2026-12-16 | NASA / Chandra X-ray Center (SAO/Harvard) | [Chandra & Swift multiwavelength gallery (SMC, NGC 1097, NGC 4151, NGC 1365; Oct 8, 2026)](https://chandra.harvard.edu/photo/2026/swift/) | NASA/CXC/SAO & NASA/Swift (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-020](#img-020) | Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival) | 2026-12-16 | NASA / Chandra X-ray Center (SAO/Harvard) | [Winter Festival star-formation showcase (Orion A, IC 1805, NGC 2264, Sh 2-106; Dec 16, 2026)](https://chandra.harvard.edu/photo/2026/winter/) | NASA/CXC/SAO (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-021](#img-021) | XRISM/Resolve High-Resolution X-ray Spectroscopy: M82 Superwind, Tycho SNR & Galactic Center | 2026 | JAXA / NASA / ESA (XRISM Collaboration) | [Complementary Chandra high-resolution view of Tycho's Supernova Remnant paired with XRISM/Resolve 3D velocity studies](https://chandra.harvard.edu/photo/2026/tycho/) | NASA/CXC/SAO (imaging); JAXA/NASA/ESA XRISM (spectroscopy) (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-022](#img-022) | Event Horizon Telescope M87* Multi-Epoch Polarization Flip (2017–2021 Observations) | 2025-09-29 | Event Horizon Telescope (EHT) Collaboration | [Multi-epoch 2017–2021 polarized images of M87* showing magnetic-field helicity reversal (see paper figures in arXiv:2509.24593)](https://arxiv.org/abs/2509.24593) | Event Horizon Telescope Collaboration (CC BY 4.0 (EHT / arXiv publication figures; check journal license)) |
| [IMG-023](#img-023) | NASA PUNCH Launch (Mar 2025), First Light (Apr 2025) & First 3D Polarized Solar Wind Movies (Dec 2026) | 2026-12-09 | NASA / Southwest Research Institute (SwRI) | [First 3D polarized-light solar wind reconstruction screen grab from NASA's PUNCH mission (SwRI, Dec 9, 2026)](https://www.swri.org/sites/default/files/punch-screen-grab_0.png) | NASA / Southwest Research Institute (SwRI) (NASA public domain / SwRI newsroom media usage) |
| [IMG-024](#img-024) | DKIST VTF Technical First Light (Apr 2025) & Solar Kelvin–Helmholtz Vortices (Nature, Aug 2026) | 2026-08 | NSF Daniel K. Inouye Solar Telescope (DKIST) / NSO / MPS | [NSF National Solar Observatory / DKIST portal featuring ultra-high-resolution photospheric vortex imagery (2025–2026)](https://nso.edu/) | NSF / NSO / AURA / MPS (NSF NSO public outreach / CC BY 4.0 (verify per-image credit on nso.edu)) |
| [IMG-025](#img-025) | Nancy Grace Roman Space Telescope Launch (Aug 30, 2026) & First Light Images (Dec 7, 2026) | 2026-12-07 | NASA / GSFC / STScI / IPAC | [Nancy Grace Roman Space Telescope 2026 spacecraft illustration (NASA Science portal; Dec 7, 2026 first-light release targets include Carina, Orion, LMC, and galaxy clusters)](https://assets.science.nasa.gov/dynamicimage/assets/science/missions/rst/spacecraft-illustrations/Roman_BeautyPass2026-med.png?w=1024&h=576&fit=clip) | NASA / Goddard Space Flight Center (NASA public domain / NASA Media Usage Guidelines) |
| [IMG-026](#img-026) | ALMA Oxygen Discovery & Visual Release for JADES-GS-z14-0 (eso2507) | 2025-03-20 | ALMA / ESO / NAOJ / NRAO | [Oxygen discovered in JADES-GS-z14-0 (ESO/ALMA release visual, eso2507a)](https://cdn.eso.org/images/screen/eso2507a.jpg) | ALMA (ESO/NAOJ/NRAO) / S. Carniani et al. / S. Schouws et al. / JWST (CC BY 4.0 (ESO standard license)) |
| [IMG-027](#img-027) | SKA-Low First Image (Mar 2025) & SKA-Mid First Fringes (Jan 2026) on Path to MeerKAT Integration | 2026-01 | SKA Observatory (SKAO) / SARAO / CSIRO | [SKAO news hub hosting SKA-Low first image (Mar 2025) and SKA-Mid first-fringes (Jan 2026) visual releases](https://www.skao.int/en/news) | SKAO / SARAO / CSIRO (CC BY 4.0 (SKAO standard media attribution; confirm per asset)) |
| [IMG-028](#img-028) | Simons Observatory LAT First Light (Feb 22, 2025) & Full Observatory Online (Late 2026) | 2026-10-23 | Simons Observatory Collaboration (Atacama, Chile) | [Simons Observatory portal (LAT first light Mars image & full-array status)](https://simonsobservatory.org/) | Simons Observatory Collaboration / Simons Foundation (Standard editorial/press attribution (verify per image on simonsobservatory.org)) |
| [IMG-029](#img-029) | ESO Extremely Large Telescope (ELT): Dome Topping Out (Apr 2025), Rotations & >50% M1 Mirrors in Chile (Oct 2026) | 2026-10-14 | European Southern Observatory (ESO) | [More than half of the ELT's giant primary mirror segments now in Chile (ESO ann26009, Oct 14, 2026)](https://www.eso.org/public/announcements/ann26009/) | ESO (CC BY 4.0 (ESO standard license)) |
| [IMG-029](#img-029) | ESO Extremely Large Telescope (ELT): Dome Topping Out (Apr 2025), Rotations & >50% M1 Mirrors in Chile (Oct 2026) | 2026-10-14 | European Southern Observatory (ESO) | [ESO signs agreement for MOSAIC instrument on the ELT (ann25008, Dec 1, 2025)](https://cdn.eso.org/images/screen/ann25008a.jpg) | ESO (CC BY 4.0 (ESO standard license)) |
| [IMG-030](#img-030) | BepiColombo Mercury Orbit Insertion (Nov 21, 2026) & Dual-Orbiter Separation (Dec 9–10, 2026) | 2026-12-10 | ESA / JAXA (BepiColombo) | [BepiColombo mission visual (ESA portal updated Dec 9, 2026)](https://media.esa.int/legacy/web/images/science_exploration/space_science/bepicolombo/19717074-6-eng-GB/370940/image-thumb__370940__social_share/BepiColombo.fc828ad1.jpg) | ESA / ATG medialab (CC BY-SA 3.0 IGO (ESA standard license)) |
| [IMG-031](#img-031) | 2025–2026 Status: SMILE (Launched May 19, 2026), PLATO (Apr 2027), Xuntian/CSST (2027) & ARIEL (2031) | 2026-12 | ESA / CAS (SMILE, Xuntian/CSST) / PLATO & ARIEL Consortia | [ESA SMILE mission page (launched May 19, 2026)](https://www.esa.int/Science_Exploration/Space_Science/Smile) | ESA / CAS (CC BY-SA 3.0 IGO (ESA standard license)) |
| [IMG-034](#img-034) | NASA Neil Gehrels Swift Observatory End of Science (Oct 20, 2026) & Re-entry (Nov 4, 2026) | 2026-11-04 | NASA / Penn State / U.S. Space Force | [Chandra & Swift multiwavelength legacy image gallery (SMC, NGC 1097, NGC 4151, NGC 1365; Oct 8, 2026)](https://chandra.harvard.edu/photo/2026/swift/) | NASA/CXC/SAO & NASA/Swift (NASA/CXC public domain / educational reuse guidelines) |
| [IMG-035](#img-035) | Facility Continuity & Threats: Chandra FY2026 Budget Rescue (Jan 2026) & ESO Paranal INNA Threat (Mar 2025) | 2026-01-15 | U.S. Congress / NASA Chandra / ESO Paranal Observatory | [Paranal Observatory night sky threatened by planned INNA industrial complex (ESO eso2506 / potw2128a)](https://cdn.eso.org/images/screen/potw2128a.jpg) | ESO (CC BY 4.0 (ESO standard license)) |

## Full catalogue by domain

### 01. Exoplanets, planetary science and the Solar System

*Search notes:* Grounded directly in live NASA Exoplanet Archive TAP queries (2026-12-25; 6,488 confirmed planets; 2025=246, 2026=399; TESS total=1,031), ESA Gaia DR4 exoplanet pages and arXiv papers (2612.15775, 2612.06171), arXiv HTML abstracts for verified DOIs and numbers (2504.12267, 2508.05961, 2603.18923, 2605.17803, 2508.08416, 2509.05414, 2509.05407, 2607.14326, 2608.13473, 2608.19120, 2607.00950, 2511.13830, 2609.20748, 2601.00057, 2505.15806, 2611.02371, 2611.39197, 2610.38485, 2602.17884, 2609.15303, 2611.23393), MPC MPECs (K25EF3, K25EF4, K25EF5, K25N12, K25K47), ESA/Webb, ESO, NOIRLab, and NASA news releases. Gaps / unconfirmed items: exact slug URLs for the NASA 6,000-exoplanet release (Sep 17, 2025), NASA TESS 1,000-planet release (Oct 2026), ESA PLATO/Ariel status pages, and Euclid Galactic Bulge microlensing catalog papers could not be directly fetched (some ESA/NASA pages aborted TLS connections or lacked direct URLs); no officially confirmed 4th interstellar object (4I) was found as of 2026-12-25; full DOI suffix for Gaia Collaboration, Segransan et al. (2612.06171) appeared truncated in the arXiv meta tag and is omitted in favor of the verified arXiv URL; Saturn's 11 additional March 2026 moons (bringing reported totals to 293) were seen in search results only and not independently confirmed against an MPEC.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [EXO-001](#exo-001) | NASA Exoplanet Archive live confirmed census: 6,488 exoplanets (2025–2026 surge) | catalogue | 2026-12-25 | regime-baseline |
| [EXO-002](#exo-002) | NASA marks 6,000 confirmed exoplanets milestone | mission_event | 2025-09-17 | catalogue-only |
| [EXO-003](#exo-003) | TESS surpasses 1,000 confirmed exoplanets | mission_event | 2026-10 | catalogue-only |
| [EXO-004](#exo-004) | Gaia DR4 Exoplanet Candidate Catalogue (~9,600 candidates; ~8,200 astrometric) | data_release | 2026-12-09 | A-helpful |
| [EXO-005](#exo-005) | Gaia DR4 astrometric orbits: brown-dwarf desert, Gaia-14 AB b, and PDS 70 e | finding | 2026-12-03 | A-helpful |
| [EXO-006](#exo-006) | Gaia-4 b, Gaia-5 b, and pre-DR4 astrometric companion confirmations (2025–2026) | finding | 2025-02 | A-helpful |
| [EXO-007](#exo-007) | JWST MIRI LRS reports tentative 3-sigma DMS/DMDS features on K2-18 b | finding | 2025-04-17 | catalogue-only |
| [EXO-008](#exo-008) | K2-18 b DMS/DMDS debate: standards-of-evidence critique, hydrocarbon/sulfur hazes, and Hycean models | finding | 2026-05-18 | catalogue-only |
| [EXO-009](#exo-009) | JWST NIRSpec/PRISM places strict limits on secondary atmospheres for TRAPPIST-1 d | constraint | 2025-08-13 | catalogue-only |
| [EXO-010](#exo-010) | JWST-TST DREAMS transmission spectroscopy of habitable-zone planet TRAPPIST-1 e | observation | 2025-09-05 | catalogue-only |
| [EXO-011](#exo-011) | LHS 1140 b escaping-helium claim (Science) vs. four JWST/NIRISS SOSS non-detections | finding | 2026-08-19 | catalogue-only |
| [EXO-012](#exo-012) | TOI-270 d JWST atmospheric retrievals and first MIRI LRS mid-infrared spectrum | observation | 2026-07-01 | catalogue-only |
| [EXO-013](#exo-013) | TWA 7 b: JWST's first directly imaged exoplanet discovery and lightest imaged planet | finding | 2025-06-25 | catalogue-only |
| [EXO-014](#exo-014) | JWST reports strong evidence for a giant planet candidate around Alpha Centauri A | observation | 2025-08-07 | catalogue-only |
| [EXO-015](#exo-015) | RX J0534.0-0221 b: JWST direct-imaging giant planet and debris disk around a young M-dwarf | finding | 2026-09-17 | catalogue-only |
| [EXO-016](#exo-016) | Newborn multi-planet imaging: WISPIT 1 b/c, WISPIT 2 b/c, and HD 135344 A b | finding | 2026-04 | catalogue-only |
| [EXO-017](#exo-017) | 2025–2026 direct-imaging wave: bet Pic d, CWISEP J193518.59-154620.3 b, KOINTREAU-1/3/4 b, and HIP 54515 b | finding | 2026-09 | catalogue-only |
| [EXO-018](#exo-018) | Sub-Earth planets around the closest stars: Barnard's star c/d/e and Proxima Cen d confirmation | finding | 2025-08 | catalogue-only |
| [EXO-019](#exo-019) | Nearby (<15 pc) super-Earth and habitable-zone discoveries (2025–2026): GJ 887 d/e, GJ 251 c, HD 20794 f, Gl 725, 55 Cnc B, HD 101581 | catalogue | 2026-03 | catalogue-only |
| [EXO-020](#exo-020) | First direct mass measurement of a free-floating planet via Gaia+ground microlensing parallax | finding | 2026-01-01 | catalogue-only |
| [EXO-021](#exo-021) | 2025–2026 microlensing exoplanet haul: KMTNet (45), OGLE (6), MOA (3), Gaia (1) | catalogue | 2026-12-25 | catalogue-only |
| [EXO-022](#exo-022) | Nancy Grace Roman Space Telescope launches (Aug 30, 2026) and releases first light (Dec 7, 2026) | instrument_first_light | 2026-12-07 | catalogue-only |
| [EXO-023](#exo-023) | ESA PLATO (April 2027 launch target) and Ariel (~2031 target) mission status | mission_event | 2026-12 | catalogue-only |
| [EXO-024](#exo-024) | 3I/ATLAS (C/2025 N1): third confirmed interstellar object and 2026 nongravitational motion analyses | finding | 2026-10-28 | catalogue-only |
| [EXO-025](#exo-025) | 128 new Saturnian irregular moons recognized by IAU MPC (Saturn total jumps to 274) | finding | 2025-03-11 | catalogue-only |
| [EXO-026](#exo-026) | Vera C. Rubin Observatory early Solar System flood: 2025 MN45, 11,000+ asteroids, and ~380 TNOs | finding | 2026-04 | catalogue-only |
| [EXO-027](#exo-027) | Rubin-discovered dwarf planet candidate 2026 ED138 (89-year archival orbit) | finding | 2026-11-02 | catalogue-only |
| [EXO-028](#exo-028) | Extreme TNO 2017 OF201 challenges Planet Nine clustering; Lykawka et al. (2026) propose 'Planet X2' | finding | 2026-11-29 | catalogue-only |
| [EXO-029](#exo-029) | BepiColombo achieves Mercury orbit insertion (Nov 21, 2026) and MPO/Mio separation (Dec 9–10, 2026) | mission_event | 2026-12-18 | regime-baseline |
| [EXO-030](#exo-030) | Cassini/DE440 tightens Solar System MOND external-field quadrupole Q_2 by 40% | constraint | 2026-02-19 | A-helpful |
| [EXO-031](#exo-031) | Independent LLR equivalence-principle test across EPM21, INPOP21, and DE430 ephemerides | constraint | 2026-09-14 | regime-baseline |
| [EXO-032](#exo-032) | NGLR-1 next-generation lunar retroreflector analysis advances LLR toward 1 mm precision | observation | 2026-11-17 | A-helpful |

#### EXO-001

**NASA Exoplanet Archive live confirmed census: 6,488 exoplanets (2025–2026 surge)** — NASA Exoplanet Science Institute (NExScI) / NASA Exoplanet Archive · catalogue · 2026-12-25 · **regime-baseline**

As of 2026-12-25, the NASA Exoplanet Archive lists 6,488 confirmed exoplanets across both ps (default_flag=1) and pscomppars tables. Annual discoveries accelerated from 260 in 2024 and 246 in 2025 to 399 in 2026 (645 total in 2025–2026). All-time discovery methods are led by Transit (4,803), Radial Velocity (1,207), Microlensing (296), and Imaging (99), while Astrometry stands at 17 all-time with 14 added in 2025–2026 (3 in 2025, 11 in 2026) following Gaia DR4.

- **Key data:** total_confirmed_2026_12_25: 6488; by_year: {"2024": 260, "2025": 246, "2026": 399, "2025_2026_sum": 645}; all_time_by_method: {"Transit": 4803, "Radial Velocity": 1207, "Microlensing": 296, "Imaging": 99, "Transit Timing Variations": 29, "Eclipse Timing Variations": 17, "Astrometry": 17, "Orbital Brightness Modulation": 9, "Pulsar Timing": 8, "Pulsation Timing Variations": 2, "Disk Kinematics": 1}; 2025_2026_by_method: {"2025": {"Transit": 144, "Radial Velocity": 62, "Microlensing": 23, "Imaging": 8, "Transit Timing Variations": 6, "Astrometry": 3}, "2026": {"Transit": 297, "Radial Velocity": 48, "Microlensing": 33, "Astrometry": 11, "Imaging": 8, "Transit Timing Variations": 2}}; top_facilities_2025_2026: {"TESS": 421, "KMTNet": 45, "Multiple Observatories": 37, "La Silla Observatory": 26, "ESA Gaia Satellite": 15, "Multiple Facilities": 13, "Paranal Observatory": 12, "Calar Alto Observatory": 9, "SuperWASP": 9, "Mauna Kea Observatory": 8, "OGLE": 6, "Keck": 6, "Kepler": 6, "Las Campanas": 6, "Roque de los Muchachos": 6, "Gemini": 3, "MOA": 3, "K2": 3, "JWST": 3}
- **EMRF relevance:** Authoritative live exoplanet census snapshot anchoring the 2025–2026 discovery baseline across transit, RV, microlensing, imaging, and Gaia astrometry; does not directly test Candidate A or B.
- **Regimes:** Exoplanets, Solar System context
- **Caveats:** Archive counts update continuously as peer-reviewed confirmations are ingested; Gaia DR4 candidates (~9,600) are mostly not yet in the confirmed table.
- **Data:** [NASA Exoplanet Archive TAP API (pscomppars)](https://exoplanetarchive.ipac.caltech.edu/TAP/sync?format=csv&query=select+count(*)+as+n+from+pscomppars) — Public TAP/CSV REST endpoint
- **Data:** [NASA Exoplanet Archive Home](https://exoplanetarchive.ipac.caltech.edu/) — Web portal & interactive tables
- **Citations:**
  - NASA Exoplanet Archive (2026-12-25), TAP query of ps and pscomppars tables, NExScI/Caltech — [link](https://exoplanetarchive.ipac.caltech.edu/) *(verification: page-fetched)*

#### EXO-002

**NASA marks 6,000 confirmed exoplanets milestone** — NASA / NExScI · mission_event · 2025-09-17 · **catalogue-only**

On September 17, 2025, NASA officially announced that the number of confirmed exoplanets tracked in the NASA Exoplanet Archive had reached 6,000, roughly three decades after the first discoveries around Sun-like stars and three years after passing 5,000 in 2022. Because additions occur on a rolling basis, no single world was designated the 6,000th planet; over 8,000 additional candidates remained awaiting confirmation at the time.

- **Key data:** confirmed_milestone: 6000; milestone_date: 2025-09-17; candidates_pending_approx: >8000
- **EMRF relevance:** Major field milestone documenting exoplanet population growth; no direct bearing on EMRF Candidate A or B tests.
- **Regimes:** Exoplanets
- **Caveats:** Exact nasa.gov article slug for the Sep 17, 2025 press release could not be fetched directly; milestone date and candidate count come from search results and NASA Exoplanets portal assets.
- **Data:** [NASA Science Exoplanets Portal](https://science.nasa.gov/exoplanets/) — Public web portal
- **Image:** [Artist's concept commemorating 6,000 confirmed exoplanets](https://assets.science.nasa.gov/dynamicimage/assets/science/astro/exo-explore/exoplanet-artists-concepts/e1-6000-exoplanets-artists-concept-web.jpg?w=1024&fit=clip) — credit: NASA/JPL-Caltech; NASA public domain media guidelines
- **Citations:**
  - NASA Science (2025), Exoplanets Portal — 6,000 Confirmed Exoplanets Milestone (2025-09-17) — [link](https://science.nasa.gov/exoplanets/) *(verification: search-result-seen)*

#### EXO-003

**TESS surpasses 1,000 confirmed exoplanets** — NASA TESS Mission · mission_event · 2026-10 · **catalogue-only**

In October 2026, NASA's Transiting Exoplanet Survey Satellite (TESS) crossed the milestone of 1,000 confirmed exoplanets discovered by the mission. By 2026-12-25, the live NASA Exoplanet Archive TAP query credits TESS with 1,031 confirmed planets all-time, including 421 added with disc_year >= 2025 — making TESS by far the dominant discovery facility of 2025–2026 alongside thousands of pending TOI candidates.

- **Key data:** tess_total_confirmed_2026_12_25: 1031; tess_confirmed_2025_2026: 421; october_2026_crossing_count: 1,008 reported at milestone announcement
- **EMRF relevance:** Mission throughput milestone supplying nearby targets for RV mass and JWST atmospheric follow-up; no direct test of EMRF A or B.
- **Regimes:** Exoplanets
- **Caveats:** Exact NASA October 2026 press release URL was not fetched directly; total count 1,031 verified live via TAP on 2026-12-25.
- **Data:** [NASA Exoplanet Archive TESS count query](https://exoplanetarchive.ipac.caltech.edu/TAP/sync?format=csv&query=select+count(*)+as+n+from+pscomppars+where+disc_facility+like+'%25TESS%25') — Public TAP/CSV query
- **Data:** [NASA TESS Mission Page](https://www.nasa.gov/missions/tess/) — Public mission portal
- **Citations:**
  - NASA (2026), TESS (Transiting Exoplanet Survey Satellite) mission page — [link](https://www.nasa.gov/missions/tess/) *(verification: page-fetched)*
  - NASA Exoplanet Archive TAP API (2026-12-25), TESS confirmed planet count (1,031) — [link](https://exoplanetarchive.ipac.caltech.edu/) *(verification: page-fetched)*

#### EXO-004

**Gaia DR4 Exoplanet Candidate Catalogue (~9,600 candidates; ~8,200 astrometric)** — ESA Gaia Collaboration (Sozzetti, Pinamonti et al.) · data_release · 2026-12-09 · **A-helpful**

Leveraging 66 months of Gaia DR4 observations (released December 2, 2026), the Gaia Collaboration published a landmark exoplanet candidate catalogue of roughly 9,600 candidates — a massive leap from the 297 candidates in DR3. It contains ~8,200 astrometric candidates (<30 M_Jup, including ~3,600 with mass <13 M_Jup, ~2,800 high-confidence detections with exoplanet probability >50%, ~500 in multiple systems, and ~100 known exoplanets), plus 1,007 transiting candidates (~1/3 new) and ~40 new short-period radial-velocity candidates. Cross-matching with external data yields a new sample of confirmed planets (Gaia-7b through Gaia-14b), reflected in the 9 December 2026 astrometric confirmations in the NASA Exoplanet Archive (including sig1 CrB b, HD 200297 b, HD 26736 b, HD 120056 b, HD 89703 b, HD 131724 b, and HD 85801 b).

- **Key data:** baseline_months: 66; total_candidates_approx: 9600; astrometric_candidates_approx: 8200; astrometric_below_13_Mjup_approx: 3600; high_confidence_prob_gt_50pct: 2800; transiting_candidates: 1007; rv_candidates_approx: 40; robustly_confirmed_esa_story_approx: 550; dr3_comparison: 297; newly_named_confirmed: Gaia-7b through Gaia-14b
- **EMRF relevance:** Major post-2026-10-12 release delivering epoch-astrometry orbital solutions and statistical validation pipelines directly useful for benchmarking EMRF's synthetic-only astrometry fitter.
- **Regimes:** Gaia wide binaries, Epoch astrometry, Exoplanets
- **Caveats:** Preprint posted 2026-12-09 (arXiv:2612.15775); most of the ~9,600 entries remain candidates pending ground-based RV/imaging follow-up.
- **Data:** [ESA Cosmos Gaia DR4 Exoplanets Portal](https://www.cosmos.esa.int/web/gaia/dr4-exoplanets) — Public ESA DR4 story & documentation
- **Data:** [ESA Cosmos Gaia DR4 Overview](https://www.cosmos.esa.int/web/gaia/dr4) — Public Gaia archive gateway
- **Citations:**
  - Gaia Collaboration, Sozzetti, A., Pinamonti, M., et al. (2026), Gaia Data Release 4: The Exoplanet Candidate Catalogue, arXiv:2612.15775 — [arXiv:2612.15775](https://arxiv.org/abs/2612.15775) *(verification: page-fetched)*
  - ESA Gaia Cosmos (2026), Gaia Data Release 4: Exoplanets — [link](https://www.cosmos.esa.int/web/gaia/dr4-exoplanets) *(verification: page-fetched)*

#### EXO-005

**Gaia DR4 astrometric orbits: brown-dwarf desert, Gaia-14 AB b, and PDS 70 e** — ESA Gaia Collaboration (Ségransan, Delisle et al.) · finding · 2026-12-03 · **A-helpful**

Gaia DR4 delivers 150,059 astrometric orbital solutions (mainly within 200 pc, photocentric mass functions <0.5 M_sun), including 1,088 two-Keplerian solutions (730 robust). Using orbit-quality statistics to eliminate twin-binary false positives, the team identifies 1,016 astrometric planetary objects of interest (<30 M_Jup), 2,092 brown-dwarf candidates (30–100 M_Jup), and a gold sample of 566 giant planets (<13 M_Jup, 553 new) within 200 pc. Highlights include a ~20.3 M_Jup circumbinary planet Gaia-14 AB b (P=1,344 d around HD 224810) and a newborn inner third planet PDS 70 e (9.2 M_Jup, P=865 d, ~1.76 au), where archival HARPS spectra reject a twin binary.

- **Key data:** total_astrometric_orbital_solutions: 150059; two_keplerian_solutions: 1088; robust_two_keplerian_solutions: 730; gold_sample_giant_planets_lt_13_Mjup: 566 (553 new); brown_dwarf_desert_floor_Mjup: 15-35; metallicity_transition_Mjup: 23.1 +/- 1.2; Gaia_14_AB_b: M=20.3 M_Jup, P=1344 d, d=87.98 pc (inner binary P=34.5 d); PDS_70_e: M=9.2 M_Jup, P=865 d, a=1.761 au, d=113.06 pc
- **EMRF relevance:** Explicit orbit-quality statistics, two-Keplerian covariance handling, and twin-binary false-positive rejection directly inform validation of EMRF's astrometry fitter.
- **Regimes:** Epoch astrometry, Gaia wide binaries, Exoplanets
- **Caveats:** Preprint posted 2026-12-03 (arXiv:2612.06171); DOI prefix 10.1051/0004-6361/202663 appeared truncated in arXiv metadata and is omitted pending final A&A indexing.
- **Data:** [ESA Gaia DR4 Exoplanets story (with PDS 70 e and HD 224810 animations/figures)](https://www.cosmos.esa.int/web/gaia/dr4-exoplanets) — Public ESA portal
- **Citations:**
  - Gaia Collaboration, Ségransan, D., Delisle, J.-B., et al. (2026), Gaia Data Release 4: Exploring the brown-dwarf desert and the architectures of multiple systems from stellar companions down to giant planets, arXiv:2612.06171 — [arXiv:2612.06171](https://arxiv.org/abs/2612.06171) *(verification: page-fetched)*
  - ESA Gaia Cosmos (2026), Gaia DR4 Exoplanets Story (PDS 70 e & Gaia-14 b) — [link](https://www.cosmos.esa.int/web/gaia/dr4-exoplanets) *(verification: page-fetched)*

#### EXO-006

**Gaia-4 b, Gaia-5 b, and pre-DR4 astrometric companion confirmations (2025–2026)** — ESA Gaia / Ground-based RV follow-up (HPF, NEID, FIES) · finding · 2025-02 · **A-helpful**

Gaia-4 b (11.41 M_Jup, P=588.58 d, d=73.48 pc around a K-dwarf) and Gaia-5 b (20.87 M_Jup brown dwarf, P=358.62 d, d=41.18 pc around an M-dwarf) became the first exoplanet and brown dwarf discovered via Gaia astrometry and confirmed with ground-based radial velocities (Stefánsson et al. 2025). Subsequent pre-DR4 confirmations using Gaia DR3 NSS astrometry + RV added HD 128717 b (19.8 M_Jup, P=3,420 d, Pinamonti et al. 2026), HIP 105707 b (24.55 M_Jup, P=668.76 d), and TYC 4998-437-1 b (28.81 M_Jup, P=558.67 d, Barbato et al. 2026).

- **Key data:** Gaia_4_b: 11.41 M_Jup (3626 M_Earth), P=588.58 d, a=1.20 au, d=73.48 pc; Gaia_5_b: 20.87 M_Jup (6633 M_Earth), P=358.62 d, d=41.18 pc; HD_128717_b: 19.8 M_Jup, P=3420 d, a=4.85 au, d=73.64 pc; HIP_105707_b: 24.55 M_Jup, P=668.76 d, a=1.34 au, d=49.84 pc; TYC_4998_437_1_b: 28.81 M_Jup, P=558.67 d, a=1.27 au, d=134.02 pc
- **EMRF relevance:** Concrete joint Gaia-astrometry + RV orbital solutions providing end-to-end validation benchmarks for EMRF's astrometry fitter.
- **Regimes:** Epoch astrometry, Exoplanets
- **Caveats:** Gaia-5 b, HD 128717 b, HIP 105707 b, and TYC 4998-437-1 b lie in the massive-planet / brown-dwarf regime (>13 M_Jup) but are tracked in the NASA Exoplanet Archive.
- **Data:** [NASA Exoplanet Archive Gaia-4 b / Gaia-5 b entries](https://exoplanetarchive.ipac.caltech.edu/) — Public TAP/CSV catalog
- **Citations:**
  - Stefánsson, G., et al. (2025), Gaia-4b and Gaia-5b: discovery and confirmation of a super-Jupiter and brown dwarf from Gaia astrometry, AJ 169, 107 — [link](https://ui.adsabs.harvard.edu/abs/2025AJ....169..107S/abstract) *(verification: page-fetched)*
  - Pinamonti, M., et al. (2026), HD 128717 b, A&A 707, A67 — [link](https://ui.adsabs.harvard.edu/abs/2026A&A...707A..67P/abstract) *(verification: page-fetched)*
  - Barbato, D., et al. (2026), TYC 4998-437-1 b and HIP 105707 b, A&A 712, A213 — [link](https://ui.adsabs.harvard.edu/abs/2026A&A...712A.213B/abstract) *(verification: page-fetched)*

#### EXO-007

**JWST MIRI LRS reports tentative 3-sigma DMS/DMDS features on K2-18 b** — JWST MIRI LRS (Madhusudhan et al.) · finding · 2025-04-17 · **catalogue-only**

Using JWST MIRI LRS transmission spectroscopy (~6–12 um) of the temperate sub-Neptune / candidate Hycean world K2-18 b, Madhusudhan et al. (2025) reported spectral features inconsistent with a flat spectrum at 3.4-sigma and attributed them to dimethyl sulfide (DMS) and/or dimethyl disulfide (DMDS) at 3-sigma significance with abundance >=10 ppmv. The paper explicitly emphasized that more observations are required to improve statistical robustness, break the DMS/DMDS degeneracy, and rule out abiotic sources.

- **Key data:** wavelength_range_um: 6-12 (MIRI LRS); non_flat_significance: 3.4 sigma; dms_dmds_significance: 3 sigma; inferred_abundance_ppmv: >=10
- **EMRF relevance:** High-profile exoplanet biosignature claim (heavily contested in 2025–2026 reanalyses); no direct impact on EMRF gravity or particle-sector tests.
- **Regimes:** Exoplanets
- **Caveats:** Peer-reviewed in ApJL (doi:10.3847/2041-8213/adc1c8), but statistical significance (3-sigma) is well below discovery threshold and strongly disputed by independent reanalyses.
- **Citations:**
  - Madhusudhan, N., Constantinou, S., Holmberg, M., Sarkar, S., Piette, A. A. A., & Moses, J. I. (2025), New Constraints on DMS and DMDS in the Atmosphere of K2-18 b from JWST MIRI, ApJL, arXiv:2504.12267 — [doi:10.3847/2041-8213/adc1c8](https://doi.org/10.3847/2041-8213/adc1c8) — [arXiv:2504.12267](https://arxiv.org/abs/2504.12267) *(verification: page-fetched)*

#### EXO-008

**K2-18 b DMS/DMDS debate: standards-of-evidence critique, hydrocarbon/sulfur hazes, and Hycean models** — Independent JWST reanalysis & photochemical modeling teams · finding · 2026-05-18 · **catalogue-only**

Following the April 2025 DMS/DMDS claim, Stevenson et al. (2025) evaluated K2-18 b against the five-question astrobiology standards-of-evidence framework, concluding it does not meet the threshold for an authentic biosignature signal. In 2026, Jordan et al. (2026) tested abiotic organosulfur formation pathways, finding that hydrocarbons such as C2H6 offer a plausible alternative spectral match while trace H2S photochemistry produces sulfur hazes; separately, Fujisawa et al. (2026) showed self-consistent 1-bar H2 Hycean models with CH4/CO/CO2 reproduce the 0.8–5.2 um NIRISS+NIRSpec spectra without invoking DMS.

- **Key data:** stevenson_2025: Five-question astrobiology standards of evidence critique; jordan_2026: Abiotic DMS/DMDS pathways sensitive to unmeasured barriers; C2H6 & sulfur haze alternatives; fujisawa_2026: 1 bar H2 envelope Hycean model reproduces 0.8-5.2 um without DMS
- **EMRF relevance:** Notable scientific-integrity/evidence-standards case study in exoplanet atmospheres; not tied to EMRF physics tests.
- **Regimes:** Exoplanets
- **Caveats:** Jordan et al. 2026 carries ApJL DOI 10.3847/2041-8213/ae6864; Stevenson et al. 2025 and Fujisawa et al. 2026 tracked via arXiv preprints.
- **Citations:**
  - Stevenson, K. B., Lustig-Yaeger, J., May, E. M., et al. (2025), K2-18b Does Not Meet The Standards of Evidence For Life, arXiv:2508.05961 — [arXiv:2508.05961](https://arxiv.org/abs/2508.05961) *(verification: page-fetched)*
  - Jordan, S., et al. (2026), Organosulfur Chemistry on sub-Neptunes: Implications for hazes and biosignatures, ApJL, arXiv:2603.18923 — [doi:10.3847/2041-8213/ae6864](https://doi.org/10.3847/2041-8213/ae6864) — [arXiv:2603.18923](https://arxiv.org/abs/2603.18923) *(verification: page-fetched)*
  - Fujisawa, T., et al. (2026), A Hycean Interpretation of K2-18b Supported by Photochemical Atmospheric Compositional Modeling, arXiv:2605.17803 — [arXiv:2605.17803](https://arxiv.org/abs/2605.17803) *(verification: page-fetched)*

#### EXO-009

**JWST NIRSpec/PRISM places strict limits on secondary atmospheres for TRAPPIST-1 d** — JWST NIRSpec/PRISM (Piaulet-Ghorayeb et al.) · constraint · 2025-08-13 · **catalogue-only**

Two JWST NIRSpec/PRISM transits (0.6–5.2 um) of the 0.8 R_Earth, temperate (~262 K) rocky planet TRAPPIST-1 d revealed 500–1,000 ppm stellar contamination from unocculted bright heterogeneities. After correcting for visit-dependent stellar slopes, the spectrum excludes clear hydrogen-rich envelopes and thick secondary atmospheres analogous to cloud-free Venus or Titan, indicating TRAPPIST-1 d is likely airless, very thin-atmosphered, or heavily veiled by high-altitude aerosols.

- **Key data:** transits: 2; wavelength_um: 0.6-5.2; planet_radius_Rearth: 0.8; equilibrium_temp_K: 262; stellar_contamination_ppm: 500-1000
- **EMRF relevance:** Key rocky-planet atmospheric constraint; outside EMRF gravity and particle-physics regimes.
- **Regimes:** Exoplanets
- **Caveats:** Peer-reviewed in ApJ (doi:10.3847/1538-4357/adf207).
- **Image:** [ESA/Webb illustration and spectrum graphic for TRAPPIST-1 d](http://cdn.esawebb.org/archives/images/screen/weic2516a.jpg) — credit: ESA/Webb, NASA, CSA, J. Olmsted (STScI); ESA/Webb CC BY 4.0
- **Citations:**
  - Piaulet-Ghorayeb, C., Benneke, B., Turbet, M., et al. (2025), Strict limits on potential secondary atmospheres on the temperate rocky exo-Earth TRAPPIST-1 d, ApJ, arXiv:2508.08416 — [doi:10.3847/1538-4357/adf207](https://doi.org/10.3847/1538-4357/adf207) — [arXiv:2508.08416](https://arxiv.org/abs/2508.08416) *(verification: page-fetched)*
  - ESA/Webb (2025-08-13), Webb narrows atmospheric possibilities for Earth-sized exoplanet TRAPPIST-1 d (weic2516) — [link](https://esawebb.org/news/weic2516/) *(verification: page-fetched)*

#### EXO-010

**JWST-TST DREAMS transmission spectroscopy of habitable-zone planet TRAPPIST-1 e** — JWST-TST DREAMS Consortium (Espinoza, Glidden et al.) · observation · 2025-09-05 · **catalogue-only**

Four JWST NIRSpec/PRISM transits of the habitable-zone rocky exoplanet TRAPPIST-1 e obtained in mid–late 2023 show pronounced, visit-variable stellar contamination from unocculted starspots and faculae. Companion papers marginalize over stellar activity to rule out clear/cloudy H2-dominated primary atmospheres while placing preliminary constraints on secondary atmospheres (such as N2/CO2/CH4 mixtures), leaving the question of a secondary atmosphere vs. bare rock open for the larger ongoing TRAPPIST-1 e/b program.

- **Key data:** transits: 4; instrument: JWST NIRSpec/PRISM; key_challenge: Visit-variable unocculted stellar contamination
- **EMRF relevance:** Flagship habitable-zone terrestrial exoplanet spectroscopy; no direct EMRF connection.
- **Regimes:** Exoplanets
- **Caveats:** Peer-reviewed pair in ApJL (Espinoza et al. 2025 doi:10.3847/2041-8213/adf42e; Glidden et al. 2025 doi:10.3847/2041-8213/adf62e). Follow-up program overview noted in arXiv:2512.07695.
- **Citations:**
  - Espinoza, N., Allen, N. H., Glidden, A., et al. (2025), JWST-TST DREAMS: NIRSpec/PRISM Transmission Spectroscopy of the Habitable Zone Planet TRAPPIST-1 e, ApJL, arXiv:2509.05414 — [doi:10.3847/2041-8213/adf42e](https://doi.org/10.3847/2041-8213/adf42e) — [arXiv:2509.05414](https://arxiv.org/abs/2509.05414) *(verification: page-fetched)*
  - Glidden, A., Ranjan, S., Seager, S., et al. (2025), JWST-TST DREAMS: Secondary Atmosphere Constraints for the Habitable Zone Planet TRAPPIST-1 e, ApJL, arXiv:2509.05407 — [doi:10.3847/2041-8213/adf62e](https://doi.org/10.3847/2041-8213/adf62e) — [arXiv:2509.05407](https://arxiv.org/abs/2509.05407) *(verification: page-fetched)*

#### EXO-011

**LHS 1140 b escaping-helium claim (Science) vs. four JWST/NIRISS SOSS non-detections** — Magellan/WINERED (Cherubim et al.) & JWST/NIRISS SOSS teams (Bennett et al.; Gressier et al.) · finding · 2026-08-19 · **catalogue-only**

In July 2026, Cherubim et al. reported in Science a detection of time-variable escaping metastable helium on the temperate (T_eq = 226 K) habitable-zone planet LHS 1140 b (5.6 M_Earth, 1.7 R_Earth, P=24.7 d), seen in 2024 but absent in 2025 (with WINERED showing 1.24 +/- 0.23% excess absorption in the first visit). One month later, two independent JWST/NIRISS SOSS analyses of four transits (Bennett et al. 2026; Gressier et al. 2026) found no persistent planetary helium absorption, pointing instead to multiepoch stellar He I variability as a critical confounder.

- **Key data:** planet_mass_Mearth: 5.6; planet_radius_Rearth: 1.7; period_days: 24.7; Teq_K: 226; winered_excess_absorption: 1.24 +/- 0.23% (2024 visit; absent in 2025); jwst_transits_non_detection: 4
- **EMRF relevance:** Major 2026 habitable-zone atmosphere controversy showcasing stellar variability systematics; no direct EMRF link.
- **Regimes:** Exoplanets
- **Caveats:** Tension remains unresolved between episodic planetary escape and stellar He I variability; Gressier et al. published in ApJL 1012, L37 (doi:10.3847/2041-8213/aebf65).
- **Citations:**
  - Cherubim, C., Vissapragada, S., Cunningham, T., et al. (2026), Helium escaping from the atmosphere of a nearby rocky exoplanet orbiting in a habitable zone, Science, arXiv:2607.14326 — [doi:10.1126/science.aea9708](https://doi.org/10.1126/science.aea9708) — [arXiv:2607.14326](https://arxiv.org/abs/2607.14326) *(verification: page-fetched)*
  - Bennett, K. A., Gascón, C., Lustig-Yaeger, J., et al. (2026), No Helium Detected in LHS 1140 b from Four JWST NIRISS/SOSS Transits, arXiv:2608.13473 — [arXiv:2608.13473](https://arxiv.org/abs/2608.13473) *(verification: page-fetched)*
  - Gressier, A., Cadieux, C., Doyon, R., et al. (2026), No Persistent Helium Absorption in LHS 1140 b: Four JWST/NIRISS SOSS Transits and Multiepoch Stellar He I Variability, ApJL 1012, L37, arXiv:2608.19120 — [doi:10.3847/2041-8213/aebf65](https://doi.org/10.3847/2041-8213/aebf65) — [arXiv:2608.19120](https://arxiv.org/abs/2608.19120) *(verification: page-fetched)*

#### EXO-012

**TOI-270 d JWST atmospheric retrievals and first MIRI LRS mid-infrared spectrum** — JWST NIRISS / NIRSpec / MIRI LRS · observation · 2026-07-01 · **catalogue-only**

Building on near-IR JWST detections of CH4 and CO2, late-2025 and mid-2026 analyses of the temperate sub-Neptune TOI-270 d expanded characterization into the mid-infrared. Constantinou, Madhusudhan & Holmberg (2025) reassessed the 1–5 um composition in the context of Hycean vs. mixed-envelope interior scenarios (paired with Nixon et al. 2025 magma-ocean models), while Holmberg, Madhusudhan & Binet (2026) presented the first JWST MIRI LRS (5–12 um) transmission spectrum probing trace absorbers beyond CH4 and CO2.

- **Key data:** wavelength_coverage_um: 1-5 (NIRISS/NIRSpec) and 5-12 (MIRI LRS); key_species_investigated: CH4, CO2, H2O, CS2, trace sulfur/carbon absorbers
- **EMRF relevance:** Comparative temperate sub-Neptune atmosphere benchmark alongside K2-18 b; no direct EMRF relevance.
- **Regimes:** Exoplanets
- **Caveats:** Holmberg et al. 2026 and Constantinou et al. 2025 tracked as arXiv preprints; Nixon et al. 2025 published in ApJ 995, 95 (doi:10.3847/1538-4357/ae17c8, search-result-seen).
- **Citations:**
  - Holmberg, M., Madhusudhan, N., Binet, M., et al. (2026), The Mid-Infrared Transmission Spectrum of the Temperate Sub-Neptune TOI-270 d, arXiv:2607.00950 — [arXiv:2607.00950](https://arxiv.org/abs/2607.00950) *(verification: page-fetched)*
  - Constantinou, S., Madhusudhan, N., & Holmberg, M. (2025), The atmospheric composition of TOI-270 d, arXiv:2511.13830 — [arXiv:2511.13830](https://arxiv.org/abs/2511.13830) *(verification: page-fetched)*

#### EXO-013

**TWA 7 b: JWST's first directly imaged exoplanet discovery and lightest imaged planet** — JWST MIRI Coronagraphy (Lagrange et al.) · finding · 2025-06-25 · **catalogue-only**

Using JWST/MIRI coronagraphic imaging, Lagrange et al. (2025, Nature) discovered TWA 7 b, a Saturn-mass planet (~0.34 M_Jup / 108 M_Earth) orbiting at ~52 au inside a gap in the debris disk of the young M-dwarf TWA 7 (34.00 pc). It is JWST's first direct-imaging discovery of an exoplanet and the lowest-mass planet ever directly imaged.

- **Key data:** mass_Mjup: 0.34; mass_Mearth: 108.06; projected_separation_au: 52.0; distance_pc: 33.9958
- **EMRF relevance:** Milestone high-contrast direct-imaging discovery probing Saturn-mass worlds; outside EMRF test regimes.
- **Regimes:** Exoplanets
- **Caveats:** Peer-reviewed in Nature 642, 905 (2025); NASA Exoplanet Archive lists TWA 7 b as confirmed via Imaging.
- **Image:** [JWST/MIRI coronagraphic image revealing candidate planet TWA 7 b in the debris disk gap](http://cdn.esawebb.org/archives/images/screen/weic2512.jpg) — credit: ESA/Webb, NASA, CSA, A.-M. Lagrange (CNRS/UGA); ESA/Webb CC BY 4.0
- **Citations:**
  - Lagrange, A.-M., et al. (2025), Evidence for a sub-Jovian planet in the young TWA 7 disk, Nature 642, 905 — [link](https://ui.adsabs.harvard.edu/abs/2025Natur.642..905L/abstract) *(verification: page-fetched)*
  - ESA/Webb (2025-06-25), Webb captures evidence of a lightweight planet around TWA 7 (weic2512) — [link](https://esawebb.org/news/weic2512/) *(verification: page-fetched)*

#### EXO-014

**JWST reports strong evidence for a giant planet candidate around Alpha Centauri A** — NASA/ESA/CSA JWST (MIRI) · observation · 2025-08-07 · **catalogue-only**

On August 7, 2025, ESA/Webb and NASA announced JWST observations presenting strong evidence for a giant planet orbiting Alpha Centauri A, the closest solar-type star to the Sun in the Alpha Centauri triple system (~4 light-years away). Because of its extreme proximity, the candidate represents a premier benchmark for future direct-imaging and orbital-monitoring follow-up.

- **Key data:** host_star: Alpha Centauri A; distance_ly_approx: 4
- **EMRF relevance:** Notable nearby exoplanet candidate around the closest solar twin; no direct impact on EMRF tests.
- **Regimes:** Exoplanets
- **Caveats:** ESA/Webb release describes it as strong evidence for a candidate rather than a finalized confirmation; not yet listed in the confirmed NASA Exoplanet Archive TAP table as of 2026-12-25.
- **Citations:**
  - ESA/Webb (2025-08-07), Webb finds new evidence for planet around closest solar twin (weic2515) — [link](https://esawebb.org/news/weic2515/) *(verification: page-fetched)*

#### EXO-015

**RX J0534.0-0221 b: JWST direct-imaging giant planet and debris disk around a young M-dwarf** — JWST/NIRCam & LBTI/LMIRCam (Ferrer-Chavez et al.) · finding · 2026-09-17 · **catalogue-only**

As part of the JWST Sub-Jupiters Survey, Ferrer-Chavez et al. (2026) directly imaged RX J0534.0-0221 b, a 2.8 +/- 0.5 M_Jup planet (T_eff = 674 +57/-49 K) at ~0.41 arcsec (~14 au) orbiting a young (18–26 Myr) beta Pictoris moving group M-dwarf at 34.35 pc. Detected with JWST/NIRCam F444W (SNR ~17.5) and confirmed via common proper motion at 6–7 sigma with LBTI/LMIRCam 16 months later, it is the first Solar-System-scale (<50 au) M-dwarf imaged planet confirmed via common proper motion, accompanied by a resolved F200W debris disk peaking at 79 +/- 3 au.

- **Key data:** mass_Mjup: 2.8 +/- 0.5; Teff_K: 674 (+57/-49); separation_au: 14; distance_pc: 34.3535; debris_disk_radius_au: 79 +/- 3; common_proper_motion_sigma: 6-7
- **EMRF relevance:** Notable JWST direct-imaging discovery confirming a Solar-System-scale giant planet around a young M-dwarf.
- **Regimes:** Exoplanets
- **Caveats:** Preprint posted 2026-09-17 (arXiv:2609.20748); ingested into NASA Exoplanet Archive (2026-10 publication date).
- **Citations:**
  - Ferrer-Chavez, R., Wang, J. J., Wagner, K., et al. (2026), The JWST Sub-Jupiters Survey: Direct Imaging Discovery of a Giant Planet and a Debris Disk Around the Young M-dwarf RX J0534.0-0221, arXiv:2609.20748 — [arXiv:2609.20748](https://arxiv.org/abs/2609.20748) *(verification: page-fetched)*

#### EXO-016

**Newborn multi-planet imaging: WISPIT 1 b/c, WISPIT 2 b/c, and HD 135344 A b** — VLT/Paranal, MagAO-X, LBT, VLTI (ESO) · finding · 2026-04 · **catalogue-only**

Ground-based extreme-AO direct imaging captured multiple forming protoplanets in transitional disks during 2025–2026. These include HD 135344 A b (10.0 M_Jup at 16.5 au, Stolker et al. 2025 / ESO2513), WISPIT 2 b (4.85 M_Jup at 57 au, van Capelleveen et al. 2025) and its inner companion WISPIT 2 c (10.0 M_Jup at 14 au, Lawlor et al. 2026), plus the wide-separation pair WISPIT 1 b (10.4 M_Jup, 338 au) and WISPIT 1 c (5.3 M_Jup, 840 au).

- **Key data:** HD_135344_A_b: 10.0 M_Jup, 16.5 au, d=141.60 pc; WISPIT_2_b: 4.85 M_Jup, 57.0 au, d=134.91 pc; WISPIT_2_c: 10.0 M_Jup, 14.0 au, d=134.91 pc; WISPIT_1_b: 10.4 M_Jup, 338.0 au, d=230.01 pc; WISPIT_1_c: 5.3 M_Jup, 840.0 au, d=230.01 pc
- **EMRF relevance:** Direct-imaging benchmarks of planet formation and disk carving; outside EMRF gravity/particle regimes.
- **Regimes:** Exoplanets
- **Caveats:** All listed planets are ingested in the confirmed NASA Exoplanet Archive pscomppars table (2025-08 to 2026-04).
- **Image:** [VLT/ERIS image of a newborn planet candidate sculpting the disk around HD 135344B/A](https://cdn.eso.org/images/screen/eso2513a.jpg) — credit: ESO/F. Maio et al./T. Stolker et al./ALMA (ESO/NAOJ/NRAO)/N. van der Marel et al.; ESO CC BY 4.0
- **Citations:**
  - Stolker, T., et al. (2025), HD 135344 A b, A&A 700, A21 — [link](https://ui.adsabs.harvard.edu/abs/2025A&A...700A..21S/abstract) *(verification: page-fetched)*
  - ESO (2025-07-21), Astronomers witness newborn planet sculpting the dust around it (eso2513) — [link](https://www.eso.org/public/news/eso2513/) *(verification: page-fetched)*
  - van Capelleveen, R., et al. (2025), WISPIT 2 b, ApJL 990, L8; WISPIT 1 b/c, A&A 704, A221 — [link](https://ui.adsabs.harvard.edu/abs/2025ApJ...990L...8V/abstract) *(verification: page-fetched)*
  - Lawlor, C., et al. (2026), WISPIT 2 c, ApJL 1000, L38 — [link](https://ui.adsabs.harvard.edu/abs/2026ApJ..1000L..38L/abstract) *(verification: page-fetched)*

#### EXO-017

**2025–2026 direct-imaging wave: bet Pic d, CWISEP J193518.59-154620.3 b, KOINTREAU-1/3/4 b, and HIP 54515 b** — Paranal, JWST, Keck, Subaru · finding · 2026-09 · **catalogue-only**

Beyond TWA 7 b, RX J0534 b, and WISPIT, the NASA Exoplanet Archive records a major 2025–2026 direct-imaging harvest (16 planets total: 8 in 2025, 8 in 2026), highlighted by beta Pictoris d (2.4 M_Jup at 26 au, 19.74 pc, Sutlieff et al. 2026), JWST's CWISEP J193518.59-154620.3 b (15.5 M_Jup at 2.48 au, 14.43 pc, De Furio et al. 2025), Keck's KOINTREAU-1 b (10.6 M_Jup), -3 b (3.4 M_Jup), and -4 b (15.3 M_Jup, Walker et al. 2026), Subaru's HIP 54515 b (17.7 M_Jup, Currie et al. 2026), HD 143811 AB b (6.1 M_Jup), and Elias 2-24 b (2.95 M_Jup, Bernardi et al. 2026).

- **Key data:** imaging_discoveries_2025: 8; imaging_discoveries_2026: 8; bet_Pic_d: 2.40 M_Jup, a=26.0 au, P=33200 d, d=19.74 pc; CWISEP_J193518_b: 15.50 M_Jup, a=2.48 au, d=14.43 pc (JWST); KOINTREAU_1_3_4_b: 10.6, 3.4, 15.3 M_Jup at 690, 342, 182 au (Keck); HIP_54515_b: 17.7 M_Jup, a=24.8 au (Subaru); Elias_2_24_b: 2.95 M_Jup, a=54.9 au (Keck)
- **EMRF relevance:** Catalogue of 2025–2026 directly imaged giant planets and brown-dwarf companions; no direct EMRF link.
- **Regimes:** Exoplanets
- **Caveats:** Several companions (CWISEP J193518 b, KOINTREAU-4 b, HIP 54515 b, V2376 Ori b) exceed the 13 M_Jup deuterium-burning boundary.
- **Citations:**
  - Sutlieff, B., et al. (2026), bet Pic d, ApJL 1006, L10 — [link](https://ui.adsabs.harvard.edu/abs/2026ApJ..1006L..10S/abstract) *(verification: page-fetched)*
  - De Furio, M., et al. (2025), CWISEP J193518.59-154620.3 b, ApJL 990, L63 — [link](https://ui.adsabs.harvard.edu/abs/2025ApJ...990L..63D/abstract) *(verification: page-fetched)*
  - Walker, S., et al. (2026), KOINTREAU-1 b (AJ 171, 80) and KOINTREAU-3/4 b (AJ 171, 142) — [link](https://ui.adsabs.harvard.edu/abs/2026AJ....171...80W/abstract) *(verification: page-fetched)*
  - Currie, T., et al. (2026), HIP 54515 b, AJ 171, 5 — [link](https://ui.adsabs.harvard.edu/abs/2026AJ....171....5C/abstract) *(verification: page-fetched)*

#### EXO-018

**Sub-Earth planets around the closest stars: Barnard's star c/d/e and Proxima Cen d confirmation** — Gemini/MAROON-X (Basant et al.) & ESO La Silla/ESPRESSO (Suárez Mascareño et al.) · finding · 2025-08 · **catalogue-only**

In March 2025, Basant et al. (ApJL 982, L1) discovered three sub-Earth-mass planets orbiting Barnard's star (1.83 pc): Barnard d (0.263 M_Earth, P=2.340 d), Barnard c (0.335 M_Earth, P=4.124 d), and Barnard e (0.193 M_Earth, P=6.739 d). In August 2025, Suárez Mascareño et al. (A&A 700, A11) confirmed the sub-Earth planet Proxima Cen d (0.260 M_Earth, P=5.123 d) orbiting the closest star to the Sun (1.30 pc).

- **Key data:** Proxima_Cen_d: d=1.301 pc, M=0.260 M_Earth, P=5.12338 d; Barnard_d: d=1.827 pc, M=0.263 M_Earth, P=2.3402 d; Barnard_c: d=1.827 pc, M=0.335 M_Earth, P=4.1244 d; Barnard_e: d=1.827 pc, M=0.193 M_Earth, P=6.7392 d
- **EMRF relevance:** Landmark extreme-precision RV detections of sub-Earth planets around the two nearest stellar systems to the Sun.
- **Regimes:** Exoplanets
- **Caveats:** Peer-reviewed and confirmed in NASA Exoplanet Archive pscomppars.
- **Citations:**
  - Basant, R., et al. (2025), Four sub-Earth planets orbiting Barnard's Star, ApJL 982, L1 — [link](https://ui.adsabs.harvard.edu/abs/2025ApJ...982L...1B/abstract) *(verification: page-fetched)*
  - Suárez Mascareño, A., et al. (2025), Proxima Cen d confirmation, A&A 700, A11 — [link](https://ui.adsabs.harvard.edu/abs/2025A&A...700A..11M/abstract) *(verification: page-fetched)*

#### EXO-019

**Nearby (<15 pc) super-Earth and habitable-zone discoveries (2025–2026): GJ 887 d/e, GJ 251 c, HD 20794 f, Gl 725, 55 Cnc B, HD 101581** — ESPRESSO, HARPS, CARMENES, HPF, NEID, TESS · catalogue · 2026-03 · **catalogue-only**

Beyond Barnard's star and Proxima Cen, 2025–2026 yielded a rich crop of nearby (<15 pc) small planets in the NASA Exoplanet Archive: GJ 887 d (6.10 M_Earth, P=50.77 d) and e (1.46 M_Earth, 3.29 pc, Hartogh et al. 2026), Gl 725 A b (2.78 M_Earth, 3.52 pc) and Gl 725 B c (3.40 M_Earth, P=37.90 d), GJ 251 c (3.88 M_Earth, P=53.65 d, 5.58 pc, Beard et al. 2025), HD 20794 f (5.82 M_Earth, P=647.6 d habitable-zone super-Earth at 6.00 pc, Nari et al. 2025), 55 Cnc B b/c (3.50/5.30 M_Earth, 12.48 pc, Moutou et al. 2026), and TESS-transiting Earth-sized HD 101581 b/c (0.956/0.990 R_Earth, 12.78 pc, Kunimoto et al. 2025).

- **Key data:** GJ_887_d_e: d=3.29 pc; d: 6.10 M_Earth, 50.77 d; e: 1.46 M_Earth, 4.42 d; Gl_725_A_b_B_c: A b: 2.78 M_Earth (3.52 pc); B c: 3.40 M_Earth, 37.90 d; GJ_251_c: d=5.58 pc, 3.88 M_Earth, P=53.65 d; HD_20794_f: d=6.00 pc, 5.82 M_Earth, P=647.6 d; 55_Cnc_B_b_c: d=12.48 pc, 3.50 & 5.30 M_Earth, P=6.80 & 33.75 d; HD_101581_b_c: d=12.78 pc, 0.956 & 0.990 R_Earth (TESS)
- **EMRF relevance:** Nearby exoplanet demographics and future direct-imaging/spectroscopy target pool within 15 pc.
- **Regimes:** Exoplanets
- **Caveats:** All entries extracted directly from live NASA Exoplanet Archive TAP snapshot (2026-12-25).
- **Citations:**
  - Hartogh, C., et al. (2026), GJ 887 d and e, A&A 707, A93 — [link](https://ui.adsabs.harvard.edu/abs/2026A&A...707A..93H/abstract) *(verification: page-fetched)*
  - Beard, C., et al. (2025), GJ 251 c, AJ 170, 279 — [link](https://ui.adsabs.harvard.edu/abs/2025AJ....170..279B/abstract) *(verification: page-fetched)*
  - Nari, N., et al. (2025), HD 20794 f, A&A 693, A297 — [link](https://ui.adsabs.harvard.edu/abs/2025A&A...693A.297N/abstract) *(verification: page-fetched)*
  - Moutou, C., et al. (2026), 55 Cnc B b and c, A&A 705, A190 — [link](https://ui.adsabs.harvard.edu/abs/2026A&A...705A.190M/abstract) *(verification: page-fetched)*
  - Kunimoto, M., et al. (2025), HD 101581 b and c, AJ 169, 47 — [link](https://ui.adsabs.harvard.edu/abs/2025AJ....169...47K/abstract) *(verification: page-fetched)*

#### EXO-020

**First direct mass measurement of a free-floating planet via Gaia+ground microlensing parallax** — KMTNet, OGLE, and ESA Gaia (Dong et al.) · finding · 2026-01-01 · **catalogue-only**

Published in Science (2026), Dong et al. broke the long-standing microlensing mass-distance degeneracy for free-floating planets (FFPs) by combining ground-based observations (KMTNet, OGLE) with simultaneous space-based observations from ESA's Gaia satellite at L2 for event KMT-2024-BLG-0792/OGLE-2024-BLG-0516. The resulting microlensing parallax yields a Saturn-mass lens of 0.219 (+0.075/-0.046) M_Jup, either unbound or on a very wide orbit, supporting disk formation followed by dynamical ejection rather than isolated brown-dwarf-like formation.

- **Key data:** event: KMT-2024-BLG-0792 / OGLE-2024-BLG-0516; mass_Mjup: 0.219 (+0.075 / -0.046); method: Simultaneous ground + Gaia (L2) microlensing parallax
- **EMRF relevance:** Breakthrough exoplanet microlensing mass measurement; outside EMRF gravity/particle tests.
- **Regimes:** Exoplanets
- **Caveats:** Peer-reviewed in Science 391, 6780, pp. 96–99 (doi:10.1126/science.adv9266). Unbound vs. very-wide-orbit host cannot be strictly separated solely from the event light curve.
- **Citations:**
  - Dong, S., Wu, Z., Ryu, Y.-H., Udalski, A., Mróz, P., et al. (2026), A free-floating-planet microlensing event caused by a Saturn-mass object, Science 391(6780), 96–99, arXiv:2601.00057 — [doi:10.1126/science.adv9266](https://doi.org/10.1126/science.adv9266) — [arXiv:2601.00057](https://arxiv.org/abs/2601.00057) *(verification: page-fetched)*

#### EXO-021

**2025–2026 microlensing exoplanet haul: KMTNet (45), OGLE (6), MOA (3), Gaia (1)** — KMTNet, OGLE, MOA, ESA Gaia, Euclid/Roman precursors · catalogue · 2026-12-25 · **catalogue-only**

Live NASA Exoplanet Archive TAP queries show 56 confirmed microlensing planets discovered in 2025–2026 (23 in 2025, 33 in 2026; 296 all-time), led overwhelmingly by KMTNet (45), followed by OGLE (6), MOA (3), ESA Gaia (1), and Multiple Observatories (1). Alongside ground surveys, Euclid's Galactic Bulge Survey planning and the August 2026 launch of the Nancy Grace Roman Space Telescope position space-based microlensing to scale the bound and rogue-planet census by orders of magnitude.

- **Key data:** all_time_microlensing: 296; 2025_2026_total: 56; 2025_2026_by_facility: {"KMTNet": 45, "OGLE": 6, "MOA": 3, "ESA Gaia": 1, "Multiple Observatories": 1}
- **EMRF relevance:** Exoplanet demographics baseline ahead of Roman Galactic Bulge Time Domain Survey.
- **Regimes:** Exoplanets
- **Caveats:** Euclid Galactic Bulge Survey specific 2025–2026 numbers were not retrieved from a primary paper in this session.
- **Data:** [NASA Exoplanet Archive Microlensing TAP query](https://exoplanetarchive.ipac.caltech.edu/TAP/sync?format=csv&query=select+disc_facility,+count(*)+as+n+from+pscomppars+where+disc_year%3E=2025+and+discoverymethod='Microlensing'+group+by+disc_facility+order+by+n+desc) — Public TAP/CSV REST endpoint
- **Citations:**
  - NASA Exoplanet Archive TAP API (2026-12-25), 2025–2026 microlensing counts by facility — [link](https://exoplanetarchive.ipac.caltech.edu/) *(verification: page-fetched)*

#### EXO-022

**Nancy Grace Roman Space Telescope launches (Aug 30, 2026) and releases first light (Dec 7, 2026)** — NASA / STScI Nancy Grace Roman Space Telescope · instrument_first_light · 2026-12-07 · **catalogue-only**

NASA's flagship Nancy Grace Roman Space Telescope launched on August 30, 2026, aboard a SpaceX Falcon Heavy from Kennedy Space Center toward Sun–Earth L2. On December 7, 2026, NASA unveiled Roman's first-light images from its 300-megapixel Wide Field Instrument (including wide-field mosaics of the Orion Nebula, Galactic Center, and galaxy cluster Abell 3128), opening the era for its cosmological dark-energy surveys and its Galactic Bulge microlensing exoplanet census.

- **Key data:** launch_date: 2026-08-30; first_light_release_date: 2026-12-07; instrument: Wide Field Instrument (300 MP), Coronagraph Instrument
- **EMRF relevance:** Landmark 2026 mission milestone for both exoplanet microlensing/coronagraphy and future cosmological surveys (late-time expansion / weak lensing, which will later become A-helpful once survey catalogues arrive).
- **Regimes:** Exoplanets, Late-time expansion
- **Caveats:** First-light commissioning images only; scientific microlensing and cosmological survey catalogues are forthcoming.
- **Data:** [NASA Roman First Images Release](https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/) — Public NASA press release
- **Image:** [Nancy Grace Roman Space Telescope first-light release featured image](https://www.nasa.gov/wp-content/uploads/2026/12/roman-first-7.jpg) — credit: NASA/STScI; NASA public domain media guidelines
- **Citations:**
  - NASA (2026-08-30), NASA's Dark Universe-Seeking Nancy Grace Roman Space Telescope Launches — [link](https://www.nasa.gov/news-release/nasas-dark-universe-seeking-nancy-grace-roman-space-telescope-launches/) *(verification: page-fetched)*
  - NASA (2026-12-07), NASA Releases First Images From Nancy Grace Roman Space Telescope — [link](https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/) *(verification: page-fetched)*

#### EXO-023

**ESA PLATO (April 2027 launch target) and Ariel (~2031 target) mission status** — ESA PLATO & Ariel Missions · mission_event · 2026-12 · **catalogue-only**

ESA's 26-camera exoplanet-transit mission PLATO completed major spacecraft integration milestones (sunshield and solar arrays) and space-simulation testing at ESTEC, targeting launch on an Ariane 6 rocket in April 2027. ESA's atmospheric-survey mission Ariel progressed through payload hardware testing, including ground first-light verification of its French AIRS infrared spectrometer, with launch currently targeted for ~2031.

- **Key data:** PLATO_launch_target: April 2027 (Ariane 6); PLATO_cameras: 26; Ariel_launch_target: ~2031 (Ariane 6)
- **EMRF relevance:** Upcoming European exoplanet mission schedule tracking; no direct EMRF physics impact.
- **Regimes:** Exoplanets
- **Caveats:** ESA mission pages aborted TLS connections during live fetch; launch targets and AIRS ground first-light come from search results and should be rechecked against ESA press releases.
- **Citations:**
  - ESA (2026), PLATO mission status (search-result-seen; target April 2027 Ariane 6 launch) — [link](https://www.esa.int/Science_Exploration/Space_Science/Plato) *(verification: search-result-seen)*
  - ESA (2026), Ariel mission status (search-result-seen; target ~2031 launch) — [link](https://www.esa.int/Science_Exploration/Space_Science/Ariel) *(verification: search-result-seen)*

#### EXO-024

**3I/ATLAS (C/2025 N1): third confirmed interstellar object and 2026 nongravitational motion analyses** — ATLAS Survey / MPC / Global Multi-Facility Campaign · finding · 2026-10-28 · **catalogue-only**

Discovered on July 1, 2025 by the NASA-funded ATLAS survey in Chile (MPEC 2025-N12), 3I/ATLAS (C/2025 N1) is only the third confirmed interstellar object after 1I/'Oumuamua and 2I/Borisov. It is an active icy comet that passed perihelion around October 29–30, 2025 at ~1.4 au (peak speed ~68.3 km/s), tracked by Mars assets, Hubble, and JWST. Late-2026 papers (Królikowska et al. 2026; Liu et al. 2026) report a robust detection of nongravitational motion far from the Sun and characterize its anisotropic dust activity. No officially designated fourth interstellar object (4I) had been confirmed as of 2026-12-25.

- **Key data:** designation: 3I/ATLAS = C/2025 N1 (ATLAS); discovery_date: 2025-07-01; perihelion_date: 2025-10-29 to 2025-10-30; perihelion_distance_au: ~1.4; peak_speed_kms: ~68.3; 4I_status_2026_12_25: None officially confirmed
- **EMRF relevance:** Major Solar System & interstellar-object discovery; nongravitational acceleration is outgassing-driven, not a gravity anomaly.
- **Regimes:** Solar System
- **Caveats:** Post-October 2026 arXiv papers (2610.38485, 2612.16048) are preprints.
- **Data:** [MPC MPEC 2025-N12](https://www.minorplanetcenter.net/mpec/K25/K25N12.html) — Public Minor Planet Electronic Circular
- **Data:** [NASA Science 3I/ATLAS Hub](https://science.nasa.gov/solar-system/comets/3i-atlas/) — Public NASA portal
- **Citations:**
  - IAU Minor Planet Center (2025), MPEC 2025-N12: 3I/ATLAS = C/2025 N1 (ATLAS) — [link](https://www.minorplanetcenter.net/mpec/K25/K25N12.html) *(verification: page-fetched)*
  - NASA Science (2025–2026), Comet 3I/ATLAS — [link](https://science.nasa.gov/solar-system/comets/3i-atlas/) *(verification: page-fetched)*
  - Królikowska, M., Spada, F., & Dones, L. (2026), Nongravitational Motion of 3I/ATLAS Far from the Sun: Robust Detection, Weak Constraints on the Activity Law, arXiv:2610.38485 — [arXiv:2610.38485](https://arxiv.org/abs/2610.38485) *(verification: page-fetched)*

#### EXO-025

**128 new Saturnian irregular moons recognized by IAU MPC (Saturn total jumps to 274)** — CFHT / IAU Minor Planet Center (Ashton, Gladman et al.) · finding · 2025-03-11 · **catalogue-only**

On March 11, 2025, the IAU Minor Planet Center published three simultaneous circulars announcing 128 newly recognized irregular moons of Saturn: 61 in MPEC 2025-E153, 34 in MPEC 2025-E154, and 33 in MPEC 2025-E155. Discovered via deep shift-and-stack imaging with the Canada–France–Hawaii Telescope, these kilometer-scale collisional fragments raised Saturn's official confirmed moon count to 274 (with search results noting additional 2026 announcements lifting counts further toward 293, while Uranus and Neptune saw no comparable multi-moon haul).

- **Key data:** new_moons_march_2025: 128; MPEC_E153: 61; MPEC_E154: 34; MPEC_E155: 33; saturn_total_after_march_2025: 274; uranus_baseline: 28-29 (search-result-seen); neptune_baseline: 16 (search-result-seen)
- **EMRF relevance:** Major Solar System small-body/satellite discovery milestone; no direct EMRF gravity or particle-sector test.
- **Regimes:** Solar System
- **Caveats:** The three March 2025 MPECs are directly verified (HTTP 200 & titles). Later 2026 additions pushing Saturn to 293 were seen in search results only and not independently confirmed against an MPEC.
- **Data:** [MPEC 2025-E153 (61 new moons)](https://www.minorplanetcenter.net/mpec/K25/K25EF3.html) — Public MPEC
- **Data:** [MPEC 2025-E154 (34 new moons)](https://www.minorplanetcenter.net/mpec/K25/K25EF4.html) — Public MPEC
- **Data:** [MPEC 2025-E155 (33 new moons)](https://www.minorplanetcenter.net/mpec/K25/K25EF5.html) — Public MPEC
- **Citations:**
  - IAU Minor Planet Center (2025-03-11), MPEC 2025-E153: Sixty-One New Saturnian Satellites — [link](https://www.minorplanetcenter.net/mpec/K25/K25EF3.html) *(verification: page-fetched)*
  - IAU Minor Planet Center (2025-03-11), MPEC 2025-E154: Thirty-Four New Saturnian Satellites — [link](https://www.minorplanetcenter.net/mpec/K25/K25EF4.html) *(verification: page-fetched)*
  - IAU Minor Planet Center (2025-03-11), MPEC 2025-E155: Thirty-Three New Saturnian Satellites — [link](https://www.minorplanetcenter.net/mpec/K25/K25EF5.html) *(verification: page-fetched)*

#### EXO-026

**Vera C. Rubin Observatory early Solar System flood: 2025 MN45, 11,000+ asteroids, and ~380 TNOs** — NSF–DOE Vera C. Rubin Observatory / NOIRLab · finding · 2026-04 · **catalogue-only**

Early commissioning and optimization observations with the 3.2-gigapixel LSST Camera demonstrated Rubin's transformative Solar System discovery rate: 2,104 new asteroids in 10 hours during the June 2025 First Look; the first peer-reviewed LSST Camera paper (Greenstreet et al., Jan 7, 2026, ApJL) identifying 19 super/ultra-fast rotators including 2025 MN45 (~710 m, spinning once every 1.88 minutes); and an April 2026 MPC submission confirming 11,000+ new asteroids, ~380 TNOs, and 33 NEOs (with total Rubin discoveries approaching ~50,000 by December 2026 per search results).

- **Key data:** first_look_jun_2025_asteroids: 2,104 in 10 hours (7 NEOs); 2025_MN45_diameter_m: ~710; 2025_MN45_period_min: 1.88; april_2026_mpc_batch: 11,000+ asteroids, ~380 TNOs, 33 NEOs, ~80,000 known measured
- **EMRF relevance:** Major Solar System small-body milestone and precursor to Rubin's 10-year LSST outer Solar System dynamical mapping (later useful for TNO/Planet Nine gravity tests).
- **Regimes:** Solar System
- **Caveats:** April 2026 batch numbers and Dec 2026 ~50,000 cumulative figure are from search results; noirlab2601 and DOI 10.3847/2041-8213/ae2a30 verified directly by page fetch.
- **Data:** [NOIRLab Release noirlab2601 (2025 MN45)](https://noirlab.edu/public/news/noirlab2601/) — Public press release
- **Data:** [Rubin Observatory Press Releases](https://rubinobservatory.org/news/press-releases) — Public news portal
- **Image:** [Illustration of record-breaking ultra-fast-rotating asteroid 2025 MN45 observed by Rubin Observatory](http://storage.noirlab.edu/media/archives/images/screen/noirlab2601a.jpg) — credit: NSF–DOE Vera C. Rubin Observatory/NOIRLab/SLAC/AURA/P. Marenfeld; NOIRLab CC BY 4.0
- **Citations:**
  - Greenstreet, S., et al. (2026-01-07), Rubin Observatory discovery of 19 super/ultra-fast-rotating asteroids including 2025 MN45, ApJL (via NOIRLab noirlab2601) — [doi:10.3847/2041-8213/ae2a30](https://doi.org/10.3847/2041-8213/ae2a30) — [link](https://noirlab.edu/public/news/noirlab2601/) *(verification: page-fetched)*
  - Rubin Observatory (2026-04), 11,000+ new asteroids and ~380 TNOs confirmed by MPC — [link](https://rubinobservatory.org/news/first-asteroids) *(verification: search-result-seen)*

#### EXO-027

**Rubin-discovered dwarf planet candidate 2026 ED138 (89-year archival orbit)** — Vera C. Rubin Observatory / Archival Survey Recovery (Murtagh et al.) · finding · 2026-11-02 · **catalogue-only**

Discovered in early Rubin Observatory data and traced across 89 years of archival observations (DECam back to 2016, SkyMapper, VISTA, ATLAS, 12 photographic plates from 1954–2000, and a marginal 1937 Harvard plate), TNO 2026 ED138 has H_V = 3.11 +/- 0.05 mag — placing it among the largest known TNOs with a diameter of 635–1,590 km (albedo 0.25–0.04). Integrations over +/-1 Gyr show temporary sticking to Neptune's 12:7 resonance, and 15 stellar occultations of G <= 16.5 stars are predicted for 2027–2030.

- **Key data:** H_V_mag: 3.11 +/- 0.05; diameter_km_range: 635-1590 (albedo 0.25-0.04); archival_arc_yr: 89; predicted_occultations_2027_2030: 15; lightcurve_period_hr: 10.4 (20.7 double-peaked, tentative)
- **EMRF relevance:** Post-2026-10-12 major outer Solar System dwarf-planet discovery showcasing Rubin's reach in the southern galactic plane.
- **Regimes:** Solar System
- **Caveats:** Preprint posted 2026-11-02 (arXiv:2611.02371).
- **Citations:**
  - Murtagh, J., Chandler, C. O., Jurić, M., et al. (2026), A Century-Long Archival Search and Analysis of the Rubin Observatory-Discovered Dwarf Planet Candidate 2026 ED138, arXiv:2611.02371 — [arXiv:2611.02371](https://arxiv.org/abs/2611.02371) *(verification: page-fetched)*

#### EXO-028

**Extreme TNO 2017 OF201 challenges Planet Nine clustering; Lykawka et al. (2026) propose 'Planet X2'** — DECam/CFHT archival discovery (Cheng et al.) & N-body modeling (Lykawka et al.) · finding · 2026-11-29 · **catalogue-only**

Cheng, Li & Yang (2025 preprint; 2026 ApJL) discovered the dwarf-planet candidate 2017 OF201 (MPEC 2025-K47), currently at 90 au on an extreme inner-Oort-cloud orbit (a = 830 au, q = 45 au, aphelion ~1,600–1,700 au, ~25,000-yr period). Its orbital orientation does not align with the classic Planet Nine perihelion cluster, challenging that hypothesis. Separately, in November 2026, Lykawka, Bernardinelli & Horner (MNRAS 553, 3) ran 4.5 Gyr N-body simulations proposing a 2 M_Earth 'Planet X2' at a = 350–500 au (q = 200 au, i = 1–15 deg) to reproduce detached, high-inclination, and extreme TNO populations ahead of Rubin LSST tests.

- **Key data:** 2017_OF201_a_au: 830; 2017_OF201_q_au: 45; 2017_OF201_current_au: 90; 2017_OF201_diameter_km_approx: 550-900 (search-result-seen); Planet_X2_model: 2 M_Earth, a=350-500 au, q=200 au, i=1-15 deg
- **EMRF relevance:** Important outer Solar System dynamical-gravity debate relevant to whether unseen mass resides beyond Neptune (distinguished from modified-gravity effects).
- **Regimes:** Solar System
- **Caveats:** Both papers are peer-reviewed (ApJL doi:10.3847/2041-8213/ae3a75; MNRAS doi:10.1093/mnras/stag2033). Distant-planet hypotheses remain unconfirmed pending LSST sky coverage.
- **Data:** [MPC MPEC 2025-K47: 2017 OF201](https://www.minorplanetcenter.net/mpec/K25/K25K47.html) — Public MPEC
- **Citations:**
  - Cheng, S., Li, J., & Yang, E. (2025/2026), Discovery of a dwarf planet candidate in an extremely wide orbit: 2017 OF201, ApJL 998, 6, arXiv:2505.15806 — [doi:10.3847/2041-8213/ae3a75](https://doi.org/10.3847/2041-8213/ae3a75) — [arXiv:2505.15806](https://arxiv.org/abs/2505.15806) *(verification: page-fetched)*
  - IAU Minor Planet Center (2025), MPEC 2025-K47: 2017 OF201 — [link](https://www.minorplanetcenter.net/mpec/K25/K25K47.html) *(verification: page-fetched)*
  - Lykawka, P. S., Bernardinelli, P., & Horner, J. (2026), Signatures of an Earth-class Planet in the Distant Solar System, MNRAS 553(3), arXiv:2611.39197 — [doi:10.1093/mnras/stag2033](https://doi.org/10.1093/mnras/stag2033) — [arXiv:2611.39197](https://arxiv.org/abs/2611.39197) *(verification: page-fetched)*

#### EXO-029

**BepiColombo achieves Mercury orbit insertion (Nov 21, 2026) and MPO/Mio separation (Dec 9–10, 2026)** — ESA / JAXA BepiColombo Mission · mission_event · 2026-12-18 · **regime-baseline**

Following its 6th and final Mercury flyby on January 8, 2025 and Mercury Transfer Module separation on September 3, 2026, BepiColombo entered polar Mercury orbit on November 21, 2026 (a software safety trigger cut the braking burn slightly short, placing the stack in a higher 590 x 11,640 km elliptical orbit). ESA's MPO and JAXA's Mio successfully separated on December 9–10, 2026, becoming the first dual-spacecraft system orbiting Mercury; on December 16–18, 2026, mission control reported that the MOSIF sunshield appeared to remain attached after its separation sequence, with spacecraft safe ahead of eclipse season and nominal science still targeted for April 2027.

- **Key data:** final_flyby_date: 2025-01-08 (295 km); mtm_separation_date: 2026-09-03; orbit_insertion_date: 2026-11-21; initial_orbit_km: 590 x 11,640 polar; mpo_mio_separation_date: 2026-12-09 to 2026-12-10; mosif_status_2026_12_18: Sunshield remained attached; under analysis; nominal_science_start_target: April 2027
- **EMRF relevance:** Major post-2026-10-12 milestone for the Solar System gravity regime: BepiColombo's MORE radio-science experiment (once science begins in 2027) will sharpen Mercury ephemeris, PPN beta/gamma, and GR perihelion-precession tests.
- **Regimes:** Solar System
- **Caveats:** Detailed November–December 2026 orbital/MOSIF timeline parameters come from search results referencing ESA updates; exact individual ESA blog URLs were not fetched directly.
- **Data:** [ESA BepiColombo Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/BepiColombo) — Public ESA mission portal
- **Citations:**
  - ESA (2026), BepiColombo mission portal — [link](https://www.esa.int/Science_Exploration/Space_Science/BepiColombo) *(verification: page-fetched)*

#### EXO-030

**Cassini/DE440 tightens Solar System MOND external-field quadrupole Q_2 by 40%** — Park, Hees & Famaey (JPL DE440 dataset / Physical Review D) · constraint · 2026-02-19 · **A-helpful**

Using the Cassini radio-tracking dataset employed to compute the JPL DE440 planetary ephemerides and fitting the Solar System quadrupole parameter Q_2 simultaneously with ephemeris parameters, Park, Hees & Famaey (2026, Phys. Rev. D) report Q_2 = (1.6 +/- 1.8) x 10^-27 s^-2 (1-sigma), a 40% improvement over prior bounds. They show Jupiter's contribution to the MOND prediction is only 0.05%, find 3–15 sigma tension with external galaxy rotation curves, bound the MOND boost to the Milky Way radial acceleration at the Sun to <=2% (95% CL), and conclude Solar System tracking provides stronger bounds than current wide-binary data on classical modified-gravity MOND.

- **Key data:** Q2_s_minus2: (1.6 +/- 1.8) x 10^-27 (1-sigma); improvement_pct: 40; jupiter_contribution_pct: 0.05; rotation_curve_tension_sigma: 3-15; mw_sun_mond_boost_95cl: <=2%
- **EMRF relevance:** Directly informs EMRF's Solar System and Gaia wide binaries regimes by providing the sharpest 2026 ephemeris-level bound on non-GR tidal/EFE modifications and explicitly comparing Solar System vs. wide-binary MOND constraints.
- **Regimes:** Solar System, Gaia wide binaries, SPARC rotation curves
- **Caveats:** Peer-reviewed in Physical Review D (2026; doi:10.1103/r7n8-kw38). Applies specifically to classical modified-gravity MOND formulations predicting an EFE quadrupole.
- **Citations:**
  - Park, R. S., Hees, A., & Famaey, B. (2026), Improved constraints on modified Newtonian gravity from Cassini radio tracking data, Phys. Rev. D, arXiv:2602.17884 — [doi:10.1103/r7n8-kw38](https://doi.org/10.1103/r7n8-kw38) — [arXiv:2602.17884](https://arxiv.org/abs/2602.17884) *(verification: page-fetched)*

#### EXO-031

**Independent LLR equivalence-principle test across EPM21, INPOP21, and DE430 ephemerides** — Ke, Luo & Li (Physical Review D) · constraint · 2026-09-14 · **regime-baseline**

Ke, Luo & Li (2026) developed an independent Lunar Laser Ranging (LLR) residual-based framework testing the Equivalence Principle (EP) across EPM21, INPOP21 (1970–2024 data), and DE430 (to 2016) ephemerides. After accounting for signal attenuation, solar radiation pressure, and retroreflector thermal response, the Earth–Moon differential free-fall estimates are Delta(m_g/m_i)_EM = (0.900 +/- 3.183) x 10^-14 (EPM21), (0.496 +/- 3.624) x 10^-14 (INPOP21), and (2.669 +/- 7.048) x 10^-14 (DE430) — all consistent with zero and General Relativity.

- **Key data:** EPM21_Delta_mg_mi_EM: (0.900 +/- 3.183) x 10^-14 (1970-2024); INPOP21_Delta_mg_mi_EM: (0.496 +/- 3.624) x 10^-14 (1970-2024); DE430_Delta_mg_mi_EM: (2.669 +/- 7.048) x 10^-14 (to 2016)
- **EMRF relevance:** Cross-ephemeris GR/EP precision benchmark for EMRF's Solar System regime, quantifying ephemeris-dependent systematics between INPOP21, EPM21, and DE430.
- **Regimes:** Solar System
- **Caveats:** Peer-reviewed DOI 10.1103/94kl-p7dd confirmed on arXiv:2609.15303.
- **Citations:**
  - Ke, J., Luo, J., & Li, Q. (2026), Testing the equivalence principle with lunar laser ranging residuals from different planetary and lunar ephemerides, arXiv:2609.15303 — [doi:10.1103/94kl-p7dd](https://doi.org/10.1103/94kl-p7dd) — [arXiv:2609.15303](https://arxiv.org/abs/2609.15303) *(verification: page-fetched)*

#### EXO-032

**NGLR-1 next-generation lunar retroreflector analysis advances LLR toward 1 mm precision** — APOL, Wettzell, Grasse LLR Stations / PEP (Bargiacchi et al.) · observation · 2026-11-17 · **A-helpful**

Bargiacchi, Chandler, Burzillà et al. (2026) presented the first detailed analysis using the Planetary Ephemeris Program (PEP) of Lunar Laser Ranging data collected from NGLR-1 — the first single 10 cm-diameter Cube Corner Retroreflector deployed on the Moon, eliminating the libration-induced pulse broadening that limits legacy Apollo/Lunokhod arrays. Ground returns from Apache Point (APOL), Wettzell, and Grasse demonstrate markedly improved time-of-flight precision, paving the way for millimeter-scale GR and alternative-gravity tests alongside ESA's MPAc retroreflector (scheduled early 2027).

- **Key data:** retroreflector: NGLR-1 (single 10 cm CCR); stations: APOL, Wettzell, Grasse; precision_regime: Sub-cm advancing toward ~1 mm; upcoming_companion: ESA MPAc (MoonLIGHT with Pointing Actuators, early 2027)
- **EMRF relevance:** Post-2026-10-12 observational upgrade directly enhancing future Solar System GR, SEP/Nordtvedt, and alternative-gravity constraints tracked by EMRF.
- **Regimes:** Solar System
- **Caveats:** Preprint posted 2026-11-17 (arXiv:2611.23393); early-dataset precision demonstration rather than a finalized new PPN/EP bound.
- **Citations:**
  - Bargiacchi, G., Chandler, J., Burzillà, N., et al. (2026), Lunar laser ranging analyses of NGLR-1 data with PEP and prospects for MPAc: towards one millimeter range precision, arXiv:2611.23393 — [arXiv:2611.23393](https://arxiv.org/abs/2611.23393) *(verification: page-fetched)*

### 02. Galaxy dynamics and resolved baryonic mass maps

*Search notes:* Searched arXiv astro-ph.GA API and HTML full-text pages, live web search, and official survey portals (MaNGA DynPop, FASHI, WALLABY, CANFAR PHANGS) covering 2025-01-01 to 2026-12-25, plus critical late-2024 active releases (WALLABY Pilot DR2 2024-09, S4G vertical scale heights 2024-10, S4G intrinsic flattening 2024-09/v3 2025-01, BIG-SPARC IAU 392 2024-11, M31 merger model 2024-12/A&A 2025-02). Verified exact overlap with the 11 Leroy/SPARC galaxies (DDO154, IC2574, NGC2403, NGC2841, NGC2976, NGC3198, NGC3521, NGC5055, NGC6946, NGC7331, NGC7793) directly inside arXiv HTML tables/text for 2606.18104 (NGC7793; NGC3198 discussed as historical benchmark), 2603.02670 (NGC2841, NGC3198, NGC3521, NGC5055, NGC7331), 2611.37406 (NGC2403, NGC2976), and 2506.22381 (NGC3521). Gaps / unconfirmed items: (1) BIG-SPARC public data catalogue release was NOT confirmed as published by 2026-12-25 — only the IAU 392 overview (2411.13329) and the AWES/Apertif 568-galaxy first RC release (2610.20718) are confirmed live; (2) No new 2025-2026 bulge-disk decomposition catalogue specifically fixing Abel-inverted positive 3D spherical bulge densities for the 8 failing SPARC galaxies (IC2574, NGC2403, NGC2841, NGC2976, NGC3198, NGC3521, NGC5055, NGC6946) was found; (3) Full 30-galaxy MHONGOOSE public release table was not individually scraped to check any additional overlap beyond NGC7793; (4) Additional notable papers verified by abstract/search but folded out of the 30-entry cap: JWST COSMOS-Web 2,631 edge-on disk scale heights at 0<z<3.5 (arXiv:2601.04988), deep GTC flared structure of NGC 5308 (arXiv:2612.35618), superthin galaxies in NIR (arXiv:2607.00443), AGC 114905 AREPO stability simulations (arXiv:2502.08717), FCC 224 DM-deficient UDG (arXiv:2502.05405), MIGHTEE-HI COSMOS 293-source catalogue (arXiv:2605.28731), MOND reviews by Famaey & Durakovic (arXiv:2501.17006) and Desmond (arXiv:2505.21638), MW RC review by Melchiorri & Ruchika (arXiv:2608.10189), Lelli et al. 2024 empirical laws review (arXiv:2411.02499), and NGC 4631 FEASTS+THINGS CGM filaments (arXiv:2606.22764). Note: brief arXiv API 429 throttling hit late queries on M31/EFE/VERTICO/EMPIRE, so those were cross-checked via web search plus direct arXiv /abs/ fetches.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [GAL-001](#gal-001) | The ultra-deep HI radial profiles of late-type galaxies from MHONGOOSE | finding | 2026-06-16 | A-direct |
| [GAL-002](#gal-002) | FEASTS and MHONGOOSE: z=0 HI Column Density Distribution Down to N_HI = 10^17.8 cm^-2 | finding | 2026-03-03 | A-direct |
| [GAL-003](#gal-003) | HI rotation curves and mass-size relation for 568 galaxies from the Apertif Wide-area Extragalactic Survey (AWES DR1) | data_release | 2026-10-14 | A-direct |
| [GAL-004](#gal-004) | Metal-THINGS: Spatially Resolved Dust-to-Gas and CO-to-H2 Scaling Relations in Five Low-Mass Galaxies | finding | 2026-11-27 | A-direct |
| [GAL-005](#gal-005) | Modeling the Mass Distribution and Gravitational Potential of 17 PHANGS Disk Galaxies: Vertical Equilibrium Gas Scale Heights | finding | 2025-06-27 | A-direct |
| [GAL-006](#gal-006) | The Radial and Vertical Structure of Molecular Gas in the Edge-On Galaxy NGC 4565 (ALMA) | observation | 2026-04-15 | A-direct |
| [GAL-007](#gal-007) | MaNGA DynPop DR17 Public Data Releases: JAM v2 (Feb 2026), SP/SFH v2 (Jun 2025), and 3D Mass Density / MGE Profiles (Paper VII) | data_release | 2026-02-06 | A-direct |
| [GAL-008](#gal-008) | On the Stellar Disk Vertical Scale Height of 46 Edge-on Galaxies from S4G (late-2024 active benchmark) | catalogue | 2024-10-13 | A-direct |
| [GAL-009](#gal-009) | The Intrinsic Flattening (c/a) of 133 Edge-on Galaxy Disks from S4G 3.6 um Imaging | finding | 2025-01-08 | A-direct |
| [GAL-010](#gal-010) | BIG-SPARC: Next-Generation ~4,000-Galaxy Successor to SPARC (Status Baseline) | data_release | 2024-11-20 | A-helpful |
| [GAL-011](#gal-011) | PHANGS-ALMA Cloud-Scale Molecular Gas Surface Densities and Public Tables (67 Galaxies, v2 Errata 2026) | data_release | 2025-02-06 | A-helpful |
| [GAL-012](#gal-012) | PHANGS-JWST: Largest Extragalactic Molecular Cloud Catalog via 7.7 um PAH Emission (66 Galaxies) | catalogue | 2025-11-10 | A-helpful |
| [GAL-013](#gal-013) | GBT-EDGE / EDGE-CALIFA Survey: CO(1-0) Maps & alpha_CO Prescriptions Across 62 Nearby Galaxies | data_release | 2026-06-22 | A-helpful |
| [GAL-014](#gal-014) | WALLABY Pilot Survey Phase 2 Public Data Release (DR2): ~1,760 HI Detections & 126+ Kinematic Models | data_release | 2024-09-20 | A-helpful |
| [GAL-015](#gal-015) | Multi-Resolution HI Kinematic Modelling Method Demonstrated on MHONGOOSE Observations | finding | 2025-08-12 | A-helpful |
| [GAL-016](#gal-016) | MIGHTEE-HI: Resolved Mass Models and Dark Matter Properties for 20 Galaxies with Spatially Varying M/L | finding | 2026-03-17 | A-helpful |
| [GAL-017](#gal-017) | MIGHTEE-HI / LADUMA: RAR and bTFR from 130 Resolved HI-Selected Galaxies up to z ~ 0.09 | finding | 2026-08-04 | A-helpful |
| [GAL-018](#gal-018) | Unified HI Rotation Curve Corpus (423 Galaxies: SPARC, THINGS, LITTLE THINGS, WALLABY DR2) & Dwarf Corpus v1.3 | catalogue | 2026-04-15 | A-helpful |
| [GAL-019](#gal-019) | Euclid ERO: Bulge-Disc Decomposition of 12,786 Background Galaxies (Perseus Field) | catalogue | 2025-02-21 | A-helpful |
| [GAL-020](#gal-020) | Dark Matter and MOND Successes and Degeneracies: 147 SPARC Galaxies + Weak Lensing to ~1 Mpc | finding | 2026-10-23 | A-helpful |
| [GAL-021](#gal-021) | One Acceleration Scale Under Correlated Rotation-Curve Noise: Hierarchical Inference on 153 SPARC Galaxies | finding | 2026-12-15 | A-helpful |
| [GAL-022](#gal-022) | FASHI DR2: FAST All-Sky HI Survey Catalog of 156,411 Extragalactic HI Sources | catalogue | 2026-06-30 | catalogue-only |
| [GAL-023](#gal-023) | Mass Models of CLASH Galaxy Clusters from Non-Parametric Weak-Lensing Reconstruction | finding | 2025-06-16 | regime-baseline |
| [GAL-024](#gal-024) | MUSE-DARK III: Evolution of the Radial Acceleration Relation at 0.33 < z < 1.44 | finding | 2026-04-24 | regime-baseline |
| [GAL-025](#gal-025) | The Radial Acceleration Relation at the Low-Mass Dwarf Frontier (10^4 < M_bar < 10^7.5 Msun) | finding | 2025-10-08 | regime-baseline |
| [GAL-026](#gal-026) | Gaia DR4 Milky Way Circular Velocity Curve: Cepheids & Global Orbit-Superposition Models (Dec 2026) | finding | 2026-12-18 | regime-baseline |
| [GAL-027](#gal-027) | Self-Consistent Jeans Analysis of the Milky Way Rotation Curve: Declining Outer Slope Persists | finding | 2026-09-24 | regime-baseline |
| [GAL-028](#gal-028) | Dark Matter Fraction Derived from the M31 Rotation Curve Including a 2–3 Gyr Major Merger | finding | 2025-02-09 | regime-baseline |
| [GAL-029](#gal-029) | NGC 1052-DF9: Third Dark-Matter-Free Galaxy Confirmed Along the Bullet-Dwarf Trail | observation | 2026-03-16 | regime-baseline |
| [GAL-030](#gal-030) | A Giant Dark Matter Core Extending Far Beyond the Stars of Dwarf Galaxy UGCA 320 (MHONGOOSE + MUSE) | observation | 2026-11-11 | regime-baseline |

#### GAL-001

**The ultra-deep HI radial profiles of late-type galaxies from MHONGOOSE** — MeerKAT / MHONGOOSE Collaboration · finding · 2026-06-16 · **A-direct**

Presents ultra-deep HI radial surface-density profiles for 16 star-forming late-type galaxies from MHONGOOSE spanning M_HI = 10^7 to 10^10 Msun, probing via spectral stacking down to inclination-corrected column densities of a few × 10^17 cm^-2 at ~kpc resolution. Directly revisits the classic NGC 3198 outer-disk break debate and provides an explicit THINGS-vs-MHONGOOSE comparison for NGC 7793 (J2357-32), one of the 11 Leroy/SPARC overlap galaxies. High-mass galaxies (M_HI > 10^9 Msun) show an inner plateau and a knee at ~5×10^20 cm^-2, while low-mass galaxies decline more steeply; no sharp outer edges are unambiguously identified, and profiles appear self-similar when normalized to the radius at 0.01 Msun pc^-2, with a tentative environmental dependence.

- **Key data:** sample_size: 16 late-type galaxies (M_HI = 10^7–10^10 Msun); column_density_depth: few × 10^17 cm^-2 (inclination-corrected, stacked, ~kpc resolution); sparc_11_overlap_verified: NGC 7793 (J2357-32, directly compared with THINGS in Appendix C); NGC 3198 discussed as historical benchmark only; emrf_blocker_mapping: Blocker (b): DIRECT — probes far fainter outer HI tails than THINGS, testing whether outer exponential truncations exist; shows no unambiguous sharp edges down to ~few × 10^17 cm^-2. Blocker (a): PARTIAL — adds deep HI for NGC 7793 (which lacks CO info in Leroy 2008). Blockers (c),(d): not addressed.
- **EMRF relevance:** Directly targets EMRF Candidate A Option 3 blocker (b) (11/20 galaxy/envelope cases failed outer-exponential-tail validation due to nonnegative log-slope at the outermost ring) by showing what real HI outer profiles look like two orders of magnitude deeper than THINGS, and includes NGC 7793 from the 11 Leroy/SPARC overlap list.
- **Regimes:** SPARC rotation curves
- **Caveats:** Preprint (arXiv:2606.18104, 17 pages, 16 figures); journal acceptance not yet listed on arXiv page. Only 1 of the 11 Leroy/SPARC overlaps (NGC 7793) is confirmed in this 16-galaxy subset.
- **Data:** [arXiv preprint and HTML full text (arXiv:2606.18104)](https://arxiv.org/abs/2606.18104) — Open-access PDF / HTML (tables and radial profiles pending journal release)
- **Citations:**
  - Veronese, S., de Blok, W. J. G., Brinks, E., Kleiner, D., Kurapati, S., Healy, J., & Maccagni, F. M. (2026), The ultra-deep HI radial profiles of late-type galaxies from MHONGOOSE, arXiv:2606.18104 — [doi:10.48550/arXiv.2606.18104](https://doi.org/10.48550/arXiv.2606.18104) — [arXiv:2606.18104](https://arxiv.org/abs/2606.18104) *(verification: page-fetched)*

#### GAL-002

**FEASTS and MHONGOOSE: z=0 HI Column Density Distribution Down to N_HI = 10^17.8 cm^-2** — FAST (FEASTS) & MeerKAT (MHONGOOSE) · finding · 2026-03-03 · **A-direct**

Combines high-sensitivity 21-cm emission-line imaging at ~1 kpc resolution from FAST FEASTS and MeerKAT MHONGOOSE (supplemented with THINGS, HALOGAS, LITTLE THINGS, VIVA, and archival VLA cubes) to measure the first z=0 HI column density distribution function f(N_HI) down to log(N_HI/cm^-2) = 17.8 — roughly 100× deeper than prior z=0 21-cm surveys. The verified HTML sample table explicitly includes FIVE of the 11 Leroy/SPARC overlap galaxies: NGC 2841 (THINGS), NGC 3198 (HALOGAS), NGC 3521 (THINGS), NGC 5055 (HALOGAS), and NGC 7331 (THINGS), combined with ultra-deep FEASTS single-dish imaging. Also derives covering fractions (~0.7 inside 1-kpc detected pixels for log N_HI > 17.5; 0.006 within r_vir of MW-like galaxies) and finds systematically lower impact parameters than z~0 absorption studies and TNG50.

- **Key data:** column_density_depth: log(N_HI/cm^-2) >= 17.8 at ~1 kpc resolution (~100x deeper than previous z=0 studies); sparc_11_overlap_verified: 5 of 11 Leroy/SPARC galaxies in sample table: NGC 2841, NGC 3198, NGC 3521, NGC 5055, NGC 7331; comparison_vs_z3: 0.1–0.4 dex lower than z~3 absorbers at 19.2 < log N_HI < 21; comparable at 17.8 < log N_HI < 19.2; emrf_blocker_mapping: Blockers (a) & (b): DIRECT — supplies/benchmarks ultra-deep single-dish+interferometric HI outer-disk imaging covering 5 of the 11 Leroy/SPARC overlap galaxies down to 10^17.8 cm^-2, directly relevant to replacing truncated outer HI profiles. Blockers (c),(d): not addressed.
- **EMRF relevance:** Directly informs Candidate A Option 3 blockers (a) and (b): explicitly verified via HTML sample table to include 5 of the 11 Leroy/SPARC overlap galaxies (NGC 2841, NGC 3198, NGC 3521, NGC 5055, NGC 7331) with FEASTS/HALOGAS/THINGS HI extending well into the low-column-density outer-tail regime.
- **Regimes:** SPARC rotation curves
- **Caveats:** ApJ in press (2026ApJ..1001..123W). Note that raw 2D FEASTS cubes require checking team release policies for machine-readable radial profile tables.
- **Data:** [arXiv preprint and HTML sample table (arXiv:2603.02670)](https://arxiv.org/abs/2603.02670) — Open-access PDF / HTML (ApJ 1001, 123)
- **Citations:**
  - Wang, J., Lin, X., Liang, Z.-Z., de Blok, W. J. G., et al. (2026), FEASTS and MHONGOOSE: HI Column Density Distribution at z=0 for N_HI > 10^17.8 cm^-2, ApJ 1001, 123 (arXiv:2603.02670) — [doi:10.48550/arXiv.2603.02670](https://doi.org/10.48550/arXiv.2603.02670) — [arXiv:2603.02670](https://arxiv.org/abs/2603.02670) *(verification: page-fetched)*

#### GAL-003

**HI rotation curves and mass-size relation for 568 galaxies from the Apertif Wide-area Extragalactic Survey (AWES DR1)** — WSRT / Apertif Team (AWES; incl. BIG-SPARC co-authors) · data_release · 2026-10-14 · **A-direct**

First kinematic data release of the Apertif Wide-area Extragalactic Survey (AWES), published post-2026-10-12 in A&A 714, A250. Starting from 1,924 HI-detected galaxies, the team constructed 568 homogeneous, reliable 3D kinematic models yielding HI rotation curves, velocity dispersion profiles, HI surface-density profiles, and disk geometries — the largest homogeneous HI rotation-curve sample published to date (spanning 3 dex in M_HI, outer velocities ~20–300 km/s, extents 2 to >60 kpc, 3–23 radial rings). Using 213 well-measured galaxies, the HI mass-size relation exhibits a slope of 1.96 ± 0.03 with observed scatter ~0.101 dex and intrinsic scatter 0.067 ± 0.007 dex.

- **Key data:** sample_size: 568 reliable HI kinematic models (from 1,924 HI detections); 213 in HI mass-size fit; radial_rings: 3 to 23 points per rotation curve (peak at 4, broad tail); velocity_and_extent: V_out ~ 20–300 km/s; R_HI = 2 to >60 kpc; 3 dex in M_HI; hi_mass_size_relation: slope 1.96 ± 0.03; intrinsic scatter 0.067 ± 0.007 dex; emrf_blocker_mapping: Precursor pipeline to BIG-SPARC with homogeneous HI surface-density profiles and velocity-dispersion profiles. Does not replace the 11 Leroy/SPARC CO+HI+stellar profiles (blocker a), nor provide bulge-disk decompositions (c) or stellar h_z (d), but establishes a 568-galaxy homogeneous HI kinematic/surface-density testbed.
- **EMRF relevance:** Published 2026-10-14 (after the repo's 2026-10-12 review) by the BIG-SPARC leadership (Haubner, Lelli, Di Teodoro, McGaugh, Schombert, Hess). Provides the largest homogeneous HI rotation-curve and HI surface-density profile sample to date (3.2x SPARC's 175 galaxies), directly expanding Candidate A's rotation-curve and baryonic-surface-density pool.
- **Regimes:** SPARC rotation curves
- **Caveats:** Peer-reviewed (A&A 714, A250, 2026). Many galaxies have only 4 radial rings (lower spatial resolution than THINGS/SPARC); WISE NIR stellar surface-density profiles and CO/H2 maps are not yet bundled in this HI kinematic release.
- **Data:** [A&A 714, A250 publication / arXiv:2610.20718](https://arxiv.org/abs/2610.20718) — Peer-reviewed paper (A&A); kinematic models via Apertif/AWES DR1
- **Citations:**
  - Haubner, K., Lelli, F., Di Teodoro, E., Hess, K. M., Duey, F., McGaugh, S., Schombert, J., et al. (2026), HI rotation curves and mass-size relation for 568 galaxies from the Apertif Wide-area Extragalactic Survey, A&A 714, A250 (arXiv:2610.20718) — [doi:10.48550/arXiv.2610.20718](https://doi.org/10.48550/arXiv.2610.20718) — [arXiv:2610.20718](https://arxiv.org/abs/2610.20718) *(verification: page-fetched)*

#### GAL-004

**Metal-THINGS: Spatially Resolved Dust-to-Gas and CO-to-H2 Scaling Relations in Five Low-Mass Galaxies** — Metal-THINGS / THINGS / HERACLES / DustPedia · finding · 2026-11-27 · **A-direct**

Published post-2026-10-12 (v2 revised 2026-12-05), measures spatially resolved dust-to-gas ratios (DGR) and CO-to-H2 conversion factors (alpha_CO) at 250–550 pc scales in five nearby low-mass star-forming galaxies — explicitly including TWO of the 11 Leroy/SPARC overlap galaxies: NGC 2403 and NGC 2976 (plus NGC 4214, NGC 3077, and NGC 925). Uses optical IFU S-calibration metallicities, pixel-by-pixel CIGALE dust SED fitting on DustPedia photometry, THINGS HI 21-cm maps, and HERACLES CO(2-1) maps to solve DGR and alpha_CO simultaneously. Recovers an alpha_CO–metallicity anti-correlation and positive radial alpha_CO gradients in NGC 2403 and NGC 925, while lower-mass galaxies show flatter profiles and substantial galaxy-to-galaxy scatter.

- **Key data:** sample: NGC 4214, NGC 2976, NGC 3077, NGC 2403, NGC 925 (distances ~2.9–6.4 Mpc; 12+log(O/H) ~ 8.1–8.45); resolution: ~250–550 pc spatially resolved maps; sparc_11_overlap_verified: 2 of 11 Leroy/SPARC galaxies directly analyzed: NGC 2403 and NGC 2976; emrf_blocker_mapping: Blocker (a): DIRECT — updates spatially resolved alpha_CO(r) for H2 surface-density conversion in NGC 2403 and NGC 2976 (and documents the HERACLES/THINGS data limits). Does not supply missing H2 detections where CO is undetected. Blockers (b),(c),(d): not addressed.
- **EMRF relevance:** Post-2026-10-12 study directly targeting two Leroy/SPARC overlap galaxies (NGC 2403 and NGC 2976) with spatially resolved alpha_CO(r) profiles — essential for accurately converting CO(2-1) to Sigma_H2(r) in Candidate A Option 3 3D baryonic density models instead of assuming a constant Galactic alpha_CO.
- **Regimes:** SPARC rotation curves
- **Caveats:** Preprint (arXiv:2611.37406v2, 2026-12-05); journal acceptance not listed. Uses existing THINGS HI and HERACLES CO(2-1), so it refines alpha_CO rather than adding deeper CO observations.
- **Data:** [arXiv preprint and HTML tables (arXiv:2611.37406)](https://arxiv.org/abs/2611.37406) — Open-access PDF / HTML
- **Citations:**
  - Garduño, L. E., Lara-López, M. A., Zaragoza-Cardiel, J., Zinchenko, I. A., et al. (2026), Metal-THINGS: Spatially Resolved Dust-to-Gas and CO-to-H2 scaling relations in Low-Mass Galaxies, arXiv:2611.37406v2 — [doi:10.48550/arXiv.2611.37406](https://doi.org/10.48550/arXiv.2611.37406) — [arXiv:2611.37406](https://arxiv.org/abs/2611.37406) *(verification: page-fetched)*

#### GAL-005

**Modeling the Mass Distribution and Gravitational Potential of 17 PHANGS Disk Galaxies: Vertical Equilibrium Gas Scale Heights** — PHANGS / THINGS / PHANGS-VLA / ApJ · finding · 2025-06-27 · **A-direct**

Constructs joint stellar + gas (CO + HI with spatially varying M/L and alpha_CO prescriptions) + dark-matter three-component mass models for 17 nearby massive disk galaxies from the PHANGS sample — explicitly including NGC 3521 (THINGS), one of the 11 Leroy/SPARC overlap galaxies. Uses the combined gravitational potential to compute vertical hydrostatic equilibrium gas scale heights H_gas(r) and ISM weights. Demonstrates that H_gas increases from ≤100 pc in inner disks to >500 pc at large radii (flaring!), and crucially quantifies sensitivity to the assumed stellar disk scale height H_*, showing H_gas shifts by 30–40% when H_* varies by a factor of 3.

- **Key data:** sample_size: 17 nearby massive PHANGS disk galaxies (PHANGS-VLA & THINGS HI); sparc_11_overlap_verified: 1 of 11 Leroy/SPARC galaxies directly modeled: NGC 3521 (D=13.2 Mpc, log M*=11.0, THINGS); gas_scale_height_trend: H_gas rises from <=100 pc (inner) to >500 pc (outer); varies 30–40% when H_* varies 3x; emrf_blocker_mapping: Blockers (a) & (d): DIRECT — provides complete three-component radial mass modeling methodology (varying M/L + varying alpha_CO) for NGC 3521 and 16 analogs, plus equilibrium gas scale-height flaring profiles H_gas(r). CAVEAT for (d): the DM halo is still fit to rotation curves to compute the vertical potential, so H_gas is NOT purely DM-free/RC-independent.
- **EMRF relevance:** Almost tailor-made for Candidate A Option 3: combines NIR stellar + CO(H2) + HI radial surface-density modeling (explicitly overlapping NGC 3521) with vertical disk scale-height flaring calculations, and quantifies the exact systematic error budget of assuming fixed H_*.
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted for publication in ApJ (2025). Uses maximal-disk assumption and rotation-curve-fitted DM halos to close the vertical potential, so Candidate A Option 3 must replace the DM halo term with its own C-projection / baryonic potential when solving for equilibrium H_gas(r).
- **Data:** [arXiv preprint and HTML tables (arXiv:2506.22381)](https://arxiv.org/abs/2506.22381) — Accepted ApJ; open-access PDF / HTML
- **Citations:**
  - Vijayakumar, V., Sun, J., Ostriker, E. C., Di Teodoro, E. M., Haubner, K., Kim, C.-G., Leroy, A. K., & Querejeta, M. (2025), Modeling the Mass Distribution and Gravitational Potential of Nearby Disk Galaxies: Implications for the ISM Dynamical Equilibrium, ApJ (arXiv:2506.22381) — [doi:10.48550/arXiv.2506.22381](https://doi.org/10.48550/arXiv.2506.22381) — [arXiv:2506.22381](https://arxiv.org/abs/2506.22381) *(verification: page-fetched)*

#### GAL-006

**The Radial and Vertical Structure of Molecular Gas in the Edge-On Galaxy NGC 4565 (ALMA)** — ALMA · observation · 2026-04-15 · **A-direct**

High-resolution (0.94″ ≈ 55 pc) ALMA CO(2-1) and 13CO(2-1) observations of the edge-on Milky Way analog NGC 4565 (i ~ 87.5°) spanning R_gal > ±17 kpc well into the HI-dominated outer disk. Directly measures the molecular gas vertical intensity profile from position-velocity slices without fitting a dark-matter halo: the molecular disk remains strikingly thin with a FWHM scale height of 79.1 ± 1.6 pc and little evidence for vertical flaring. Also measures a consistent 13CO/12CO ratio of 0.086 ± 0.009 across R_gal = 5–13 kpc.

- **Key data:** spatial_resolution: 0.94 arcsec (~55 pc); radial_extent: R_gal > ±17 kpc; molecular_scale_height: FWHM = 79.1 ± 1.6 pc (minimal flaring); isotopologue_ratio: 13CO/12CO = 0.086 ± 0.009 (R_gal = 5–13 kpc); emrf_blocker_mapping: Blocker (d): DIRECT — purely geometric, rotation-curve/DM-independent direct measurement of molecular gas scale height H_H2(r) in a benchmark edge-on spiral. Blockers (a),(b),(c): not directly applicable to the 11 SPARC overlap list.
- **EMRF relevance:** Provides a crisp, rotation-curve-independent empirical prior on molecular-disk vertical scale height (FWHM 79.1 ± 1.6 pc, weak flaring) directly addressing Candidate A Option 3 blocker (d) for thin H2 disks in MW-like spirals.
- **Regimes:** SPARC rotation curves
- **Caveats:** Submitted to AJ (30 pages, 16 figures, 5 tables); single edge-on galaxy (NGC 4565, not among the 11 Leroy/SPARC overlaps).
- **Data:** [arXiv preprint (arXiv:2604.14136)](https://arxiv.org/abs/2604.14136) — Open-access PDF (submitted to AJ)
- **Citations:**
  - Krahm, G., Leroy, A. K., Sun, J., Yim, K., et al. (2026), The Radial and Vertical Structure of Molecular Gas in the Edge-On Galaxy NGC 4565, arXiv:2604.14136 — [doi:10.48550/arXiv.2604.14136](https://doi.org/10.48550/arXiv.2604.14136) — [arXiv:2604.14136](https://arxiv.org/abs/2604.14136) *(verification: page-fetched)*

#### GAL-007

**MaNGA DynPop DR17 Public Data Releases: JAM v2 (Feb 2026), SP/SFH v2 (Jun 2025), and 3D Mass Density / MGE Profiles (Paper VII)** — SDSS-IV MaNGA / MaNGA DynPop Team · data_release · 2026-02-06 · **A-direct**

Major 2025–2026 updates to the MaNGA DynPop value-added catalogues for >10,000 nearby galaxies from SDSS DR17. On 2026-02-06, the Jeans Anisotropic Modelling (JAM) catalogue was updated to v2 (SDSSDR17_MaNGA_JAM_v2.fits) adding two power-law models alongside MFL, NFW, fixedNFW, and gNFW profiles. On 2025-06-26, the Stellar Population and Star-Formation History catalogue (DynPop2_SP_SFH_v2.hdf5) fixed dust/red-fraction parameters and added chi^2 quality metrics. Paper VII releases Multi-Gaussian Expansion (MGE) coefficients and Python scripts to compute 3D mass density profiles, 2D surface mass density maps, and circular velocity curves (stellar, DM, and total).

- **Key data:** sample_size: >10,000 nearby galaxies (SDSS-IV DR17 MaNGA); jam_v2_date: 2026-02-06 (Zenodo 17518315); sp_sfh_v2_date: 2025-06-26 (Zenodo 15742825); products: MGE 3D deprojections, 2D surface mass density maps, 3D mass density profiles, circular velocity curves; emrf_blocker_mapping: Blockers (c) & (d): DIRECT methodological/alternative-sample resource — MGE deprojections guarantee smooth, strictly positive 3D stellar mass density profiles (including bulge+disk components) for >10,000 galaxies, bypassing Abel-inversion negativity seen in single parametric bulge fits! Lacks extended outer HI disks (blocker b) and does not replace the 11 SPARC HI-extended galaxies (blocker a).
- **EMRF relevance:** Offers a huge (>10,000-galaxy) strictly-positive 3D stellar density catalogue via Multi-Gaussian Expansion (MGE) plus circular velocity curves — an immediate blueprint (and independent sample!) to bypass Candidate A Option 3's Abel-inversion bulge failure (blocker c) inside ~1.5–2.5 R_e.
- **Regimes:** SPARC rotation curves, SLACS lensing
- **Caveats:** Stellar IFU kinematics reach only ~1.5–2.5 R_e (not deep outer HI radii), and JAM models assume axisymmetry with fitted DM halos; Paper VII's standalone Zenodo ID was not parsed from the truncated page snippet so navigate via the official portal URL.
- **Data:** [MaNGA DynPop Data Access Portal](https://manga-dynpop.github.io/pages/data_access/) — Web portal linking Zenodo records
- **Data:** [SDSSDR17_MaNGA_JAM_v2.fits & data model (Zenodo 17518315)](https://zenodo.org/records/17518315) — Open-access FITS / PDF on Zenodo
- **Data:** [DynPop2_SP_SFH_v2.hdf5 (Zenodo 15742825)](https://zenodo.org/records/15742825) — Open-access HDF5 on Zenodo
- **Citations:**
  - MaNGA DynPop Collaboration (2025–2026), MaNGA DynPop Public Data Access (JAM v2, SP/SFH v2, Paper VII MGE & mass profiles) — [link](https://manga-dynpop.github.io/pages/data_access/) *(verification: page-fetched)*

#### GAL-008

**On the Stellar Disk Vertical Scale Height of 46 Edge-on Galaxies from S4G (late-2024 active benchmark)** — Spitzer / S4G Survey (ApJ) · catalogue · 2024-10-13 · **A-direct**

Active late-2024 benchmark measuring dust-minimal 3.6 um stellar disk vertical scale heights h_z for 46 edge-on spiral galaxies from the Spitzer Survey of Stellar Structure in Galaxies (S4G) using 1D, 2D, and 3D profile fitting — completely independent of rotation curves or dark-matter halos. Finds that two-thirds of the sample host a distinct thick disk with mean thick-to-thin scale-height ratio 2.65, supports radial disk flaring, and reports tight empirical scaling relations between h_z and both radial scale length h_r and optical radius R_25.

- **Key data:** sample_size: 46 edge-on spiral galaxies at 3.6 um (S4G); thick_disk_fraction: ~2/3 of sample; mean h_z,thick / h_z,thin = 2.65; sparc_11_overlap_verified: 0 of 11 (11 Leroy/SPARC galaxies are inclined/non-edge-on, so this supplies calibration scaling relations); emrf_blocker_mapping: Blocker (d): DIRECT — purely photometric, rotation-curve/DM-independent stellar vertical scale-height relations (h_z vs h_r, R_25, and thick/thin ratio 2.65) in the exact Spitzer 3.6 um band used by SPARC.
- **EMRF relevance:** Slightly predates the 2025-01-01 window (2024-10-13) and remains the active S4G 3.6 um vertical scale-height benchmark directly addressing Candidate A Option 3 blocker (d) in the exact same Spitzer IRAC 3.6 um photometric band used to construct SPARC stellar surface-density profiles.
- **Regimes:** SPARC rotation curves
- **Caveats:** Dated 2024-10-13 (late 2024, included honestly as the active benchmark release). Edge-on sample does not directly contain the 11 moderately-inclined Leroy/SPARC galaxies, so it provides calibration priors rather than per-galaxy measurements.
- **Data:** [arXiv preprint (arXiv:2410.09762)](https://arxiv.org/abs/2410.09762) — Open-access PDF / HTML (accepted ApJ)
- **Citations:**
  - Ranaivoharimina, N., Randriamampandry, T. H., Wang, J., Menéndez-Delmestre, K., & Gonçalves, T. S. (2024), On the Stellar Disk Vertical Scale Height of Edge-on Galaxies from S4G, ApJ (arXiv:2410.09762) — [doi:10.48550/arXiv.2410.09762](https://doi.org/10.48550/arXiv.2410.09762) — [arXiv:2410.09762](https://arxiv.org/abs/2410.09762) *(verification: page-fetched)*

#### GAL-009

**The Intrinsic Flattening (c/a) of 133 Edge-on Galaxy Disks from S4G 3.6 um Imaging** — Spitzer / S4G Survey (ApJ) · finding · 2025-01-08 · **A-direct**

Published in final revised v3 on 2025-01-08 (v1 2024-09-10; ApJ), analyzes dust-free 3.6 um images of 133 edge-on spiral galaxies from S4G and its early-type extension to measure intrinsic disk flattening c/a away from central bulges. Finds c/a is remarkably constant across stellar mass, HI mass, circular velocity, concentration, and scale parameters (only rising for earlier Hubble types), with mean <c/a> = 0.124 ± 0.001 (stat) ± 0.033 (intrinsic/systematic).

- **Key data:** sample_size: 133 edge-on galaxies at 3.6 um (S4G + ETG extension); intrinsic_flattening: <c/a> = 0.124 ± 0.001 (stat) ± 0.033 (intrinsic/sys); correlations: No significant dependence on M_*, M_HI, V_c, or disk scale length; increases only for earlier Hubble types; emrf_blocker_mapping: Blocker (d): DIRECT — purely geometric, rotation-curve/DM-independent 3.6 um intrinsic flattening prior (<c/a> = 0.124 ± 0.033) directly usable for constructing 3D axisymmetric SPARC stellar disks.
- **EMRF relevance:** Directly provides a clean, preregisterable, rotation-curve-independent intrinsic vertical flattening prior in Spitzer 3.6 um (<c/a> = 0.124 ± 0.033) to break the degeneracy behind Candidate A Option 3 blocker (d).
- **Regimes:** SPARC rotation curves
- **Caveats:** Peer-reviewed in ApJ (v1 2024-09-10; v3 2025-01-08). Measures global disk flattening away from bulges, not radial flaring of individual disks.
- **Data:** [arXiv preprint (arXiv:2409.06768)](https://arxiv.org/abs/2409.06768) — Open-access PDF / HTML (published ApJ)
- **Citations:**
  - Favaro, J., Courteau, S., Comerón, S., & Stone, C. (2024/2025), The Intrinsic Flattening of Galaxy Disks, ApJ (arXiv:2409.06768v3) — [doi:10.48550/arXiv.2409.06768](https://doi.org/10.48550/arXiv.2409.06768) — [arXiv:2409.06768](https://arxiv.org/abs/2409.06768) *(verification: page-fetched)*

#### GAL-010

**BIG-SPARC: Next-Generation ~4,000-Galaxy Successor to SPARC (Status Baseline)** — BIG-SPARC / Apertif / ASKAP / MeerKAT / VLA / WSRT / ATCA / GMRT / WISE · data_release · 2024-11-20 · **A-helpful**

Proceedings overview (IAU Symposium 392, late-2024) introducing BIG-SPARC, the official homogeneous successor to the 175-galaxy SPARC database. Targets ~4,000 nearby galaxies (20× larger than SPARC) combining archival HI datacubes from seven interferometers (APERTIF, ASKAP, ATCA, GMRT, MeerKAT, VLA, WSRT) with WISE near-infrared surface photometry to deliver uniform HI rotation curves, surface-brightness profiles, and mass models. As of 2026-12-25, the full ~4,000-galaxy database release is NOT yet confirmed public; the 568-galaxy AWES DR1 release (arXiv:2610.20718) is the first major publicly documented installment from the same team.

- **Key data:** target_sample_size: ~4,000 galaxies (>20x SPARC's 175); photometry: WISE near-infrared (note: replaces Spitzer 3.6 um for uniform all-sky coverage); hi_archives: APERTIF, ASKAP, ATCA, GMRT, MeerKAT, VLA, WSRT; release_status_2026_12: Overview published Nov 2024; full 4,000-galaxy catalogue NOT yet confirmed publicly released (see AWES 568-galaxy release arXiv:2610.20718)
- **EMRF relevance:** The flagship upcoming replacement for SPARC that will eventually expand Candidate A's rotation-curve testbed by >20× with homogeneous HI curves and WISE NIR photometry, though it does not itself bundle CO/H2 maps (blocker a) or solve bulge Abel inversions (blocker c).
- **Regimes:** SPARC rotation curves
- **Caveats:** Dated 2024-11-20 (pre-2025 design/progress paper, noted honestly). Full public data release table URL was not confirmed as live by 2026-12-25 — monitor Haubner/Lelli/McGaugh releases in 2027.
- **Data:** [IAU Symposium 392 overview (arXiv:2411.13329)](https://arxiv.org/abs/2411.13329) — Open-access PDF
- **Citations:**
  - Haubner, K., Lelli, F., Di Teodoro, E., Duey, F., McGaugh, S., Schombert, J., Hess, K. M., & the Apertif Team (2024), BIG-SPARC: The new SPARC database, IAU Symp. 392 (arXiv:2411.13329) — [doi:10.48550/arXiv.2411.13329](https://doi.org/10.48550/arXiv.2411.13329) — [arXiv:2411.13329](https://arxiv.org/abs/2411.13329) *(verification: page-fetched)*

#### GAL-011

**PHANGS-ALMA Cloud-Scale Molecular Gas Surface Densities and Public Tables (67 Galaxies, v2 Errata 2026)** — ALMA / PHANGS Collaboration · data_release · 2025-02-06 · **A-helpful**

Measures cloud-scale (60–150 pc) molecular gas surface density, velocity dispersion, virial parameter, and free-fall time across 67 PHANGS-ALMA galaxies aggregated into 1.5 kpc regions, establishing tau_dep ∝ <tau_ff^cloud>^0.5 and eff ≈ 0.39%. Revised v2 (2026-03-02) incorporates ApJ errata and publishes updated full machine-readable data tables on the PHANGS CANFAR storage vault.

- **Key data:** sample_size: 67 nearby galaxies; scales: 60–150 pc cloud-scale properties binned into 1.5 kpc regions; data_release_update: v2 revised 2026-03-02 with updated tables on CANFAR; emrf_blocker_mapping: Blocker (a): PARTIAL/ANALOG — provides high-quality homogenized Sigma_mol(r) tables for 67 PHANGS spirals (potential alternative sample to Leroy 2008 once paired with HI & NIR), though PHANGS-ALMA targets southern/equatorial spirals and does not complete the missing H2 rows across all 11 Leroy/SPARC galaxies.
- **EMRF relevance:** Major public, homogenized molecular-gas surface-density release with confirmed CANFAR download vault; strengthens any future PHANGS-based Option 3 alternative sample, though it does not replace missing northern Leroy/SPARC H2 profiles directly.
- **Regimes:** SPARC rotation curves
- **Caveats:** Peer-reviewed in ApJ with errata incorporated in arXiv v2 (2026-03-02). Exact per-galaxy overlap of this 67-galaxy subset with the 11 Leroy/SPARC galaxies was not exhaustively enumerated.
- **Data:** [PHANGS CANFAR Release Vault (Leroy_etal_2025)](https://www.canfar.net/storage/vault/list/phangs/RELEASES/Leroy_etal_2025) — HTTP 200 public vault listing (machine-readable tables)
- **Data:** [arXiv v2 (final corrected version, arXiv:2502.04481)](https://arxiv.org/abs/2502.04481) — Open-access PDF / HTML
- **Citations:**
  - Leroy, A. K., Sun, J., Meidt, S., Agertz, O., et al. (2025/2026), Cloud-scale gas properties, depletion times, and star formation efficiency per free-fall time in PHANGS-ALMA, ApJ (arXiv:2502.04481v2) — [doi:10.48550/arXiv.2502.04481](https://doi.org/10.48550/arXiv.2502.04481) — [arXiv:2502.04481](https://arxiv.org/abs/2502.04481) *(verification: page-fetched)*

#### GAL-012

**PHANGS-JWST: Largest Extragalactic Molecular Cloud Catalog via 7.7 um PAH Emission (66 Galaxies)** — JWST (MIRI F770W) / ALMA / PHANGS Collaboration · catalogue · 2025-11-10 · **A-helpful**

Extracts 108,466 molecular cloud candidates (at homogenized 30 pc resolution) and 146,040 at native resolution from PHANGS-JWST 7.7 um PAH maps across 66 nearby spiral galaxies, explicitly tracing both CO-bright GMCs and lower-surface-density CO-dark molecular gas. Cross-matching against ALMA CO at 90 pc in 27 galaxies recovers 41% CO association. Companion 2026 paper (arXiv:2604.24759) derives formation lifetimes (20 Myr for <=10^5 Msun up to 100 Myr for 10^6–10^7 Msun).

- **Key data:** sample_size: 66 nearby spiral galaxies; cloud_counts: 108,466 clouds (30 pc homogenized); 146,040 clouds (native resolution); co_crossmatch: 41% matched to ALMA CO(2-1) at 90 pc across 27 galaxies; emrf_blocker_mapping: Blocker (a): INDIRECT — demonstrates an independent mid-IR PAH proxy for CO-dark H2 gas where CO(2-1) falls below detection limits (relevant to Leroy 2008's 265 missing H2 rows, though PAH-to-H2 conversion carries environmental calibration scatter).
- **EMRF relevance:** Offers a sensitive tracer of faint / CO-dark molecular gas across 66 nearby disks, directly illustrating why Leroy 2008 CO non-detections can underestimate outer H2 surface density in Candidate A Option 3.
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted for publication in A&A (v2 2026-01-13). Uses a linear PAH-to-CO conversion and omits crowded galaxy centers.
- **Data:** [arXiv preprint (arXiv:2511.06596)](https://arxiv.org/abs/2511.06596) — Accepted A&A; open-access PDF
- **Citations:**
  - Bazzi, Z., Colombo, D., Bigiel, F., Leroy, A. K., Rosolowsky, E., Sandstrom, K., et al. (2025/2026), PHANGS-JWST: the largest extragalactic molecular cloud catalog traced by polycyclic aromatic hydrocarbon emission, A&A (arXiv:2511.06596v2) — [doi:10.48550/arXiv.2511.06596](https://doi.org/10.48550/arXiv.2511.06596) — [arXiv:2511.06596](https://arxiv.org/abs/2511.06596) *(verification: page-fetched)*
  - Bazzi, Z., Kobayashi, M. I. N., Colombo, D., Bigiel, F., et al. (2026), The lifetime of 100,000 molecular clouds in the nearby Universe, A&A (arXiv:2604.24759) — [doi:10.48550/arXiv.2604.24759](https://doi.org/10.48550/arXiv.2604.24759) — [arXiv:2604.24759](https://arxiv.org/abs/2604.24759) *(verification: page-fetched)*

#### GAL-013

**GBT-EDGE / EDGE-CALIFA Survey: CO(1-0) Maps & alpha_CO Prescriptions Across 62 Nearby Galaxies** — Green Bank Telescope / EDGE-CALIFA · data_release · 2026-06-22 · **A-helpful**

Publicly releases the GBT-EDGE CO(1-0) survey mapping 62 nearby (10–140 Mpc) CALIFA galaxies spanning the star-forming main sequence, green valley, and red sequence, paired with optical IFS stellar mass surface densities, SFRs, and metallicities. Reports median molecular gas depletion times of 2.10, 6.90, and 127.7 Gyr across the three populations under Galactic alpha_CO, and confirms the systematic SFE drop persists across multiple alpha_CO conversion prescriptions.

- **Key data:** sample_size: 62 nearby galaxies (10–140 Mpc); depletion_times: 2.10 (+2.35/-1.31) Gyr (SFMS); 6.90 (+17.00/-3.67) Gyr (green valley); 127.7 (+201.6/-113.4) Gyr (red); data_archive: Zenodo DOI 10.5281/zenodo.20707368; emrf_blocker_mapping: Blocker (a): INDIRECT — provides open CO(1-0) + IFS stellar-density pairing across 62 local galaxies and benchmarks sensitivity to alpha_CO prescription choice.
- **EMRF relevance:** Open Zenodo CO(1-0) + optical IFS stellar-surface-density dataset testing alpha_CO prescriptions across galaxy types; useful for systematic error budgeting of H2 conversion in Candidate A Option 3.
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted for publication in ApJ (2026). Single-dish GBT spatial resolution is coarser than interferometric ALMA/HERACLES maps and targets CALIFA rather than the 11 SPARC overlap galaxies.
- **Data:** [GBT-EDGE Dataset on Zenodo](https://doi.org/10.5281/zenodo.20707368) — Open-access Zenodo repository
- **Data:** [arXiv preprint (arXiv:2606.23649)](https://arxiv.org/abs/2606.23649) — Accepted ApJ; open-access PDF
- **Citations:**
  - Teng, Y.-H., Bolatto, A. D., Teuben, P. J., Rosolowsky, E., et al. (2026), The EDGE-CALIFA Survey: Star Formation Efficiency and Galaxy Quenching across 62 Main Sequence, Green Valley, and Red Galaxies, ApJ (arXiv:2606.23649) — [doi:10.5281/zenodo.20707368](https://doi.org/10.5281/zenodo.20707368) — [arXiv:2606.23649](https://arxiv.org/abs/2606.23649) *(verification: page-fetched)*

#### GAL-014

**WALLABY Pilot Survey Phase 2 Public Data Release (DR2): ~1,760 HI Detections & 126+ Kinematic Models** — ASKAP / WALLABY Survey (CASDA & CADC) · data_release · 2024-09-20 · **A-helpful**

Active public data release (announced 2024-09-23 on wallaby-survey.org) delivering 1,760 HI detections at 30″ resolution across ~180 deg^2 (NGC 5044 group, NGC 4808 group, Vela field; z <= 0.09), kinematic models for >126 spatially resolved galaxies, and the first 12″ high-resolution cutouts for 80 sources. Companion 2025 WKAPP validation paper (arXiv:2510.02522) tests low-rotation (<50 km/s) models and warns of significant false positives below inclinations of ~40°.

- **Key data:** detections: 1,760 HI sources (30 arcsec); 80 high-res 12 arcsec cutouts; kinematic_models: >126 spatially resolved galaxies (via WKAPP: 3DBarolo + FAT); sensitivity: median rms 1.7 mJy/beam/18.5 kHz; 5-sigma N_HI ~ 9.1×10^19 (1+z)^4 cm^-2 per 20 km/s; emrf_blocker_mapping: Blockers (a)–(d): does not solve any of the 4 Leroy/SPARC blockers (shallower N_HI depth than THINGS/MHONGOOSE and no CO or bulge decompositions), but feeds a large untargetted kinematic catalogue.
- **EMRF relevance:** Active ASKAP HI kinematic benchmark feeding unified corpora (see Flynn 2026) and constraining low-velocity inclination systematics (<40° caution) for future Candidate A population tests.
- **Regimes:** SPARC rotation curves
- **Caveats:** Dated 2024-09-20 (late 2024, confirmed on wallaby-survey.org as the latest public DR2 as of 2026-12-25; no Pilot DR3 confirmed). Paper notes dirty-beam sidelobe flux discrepancies in some fields.
- **Data:** [WALLABY Survey Official Data Portal](https://wallaby-survey.org/data/) — Public portal linking CASDA & CADC archives
- **Data:** [Release paper (arXiv:2409.13130)](https://arxiv.org/abs/2409.13130) — Accepted PASA; open-access PDF
- **Citations:**
  - Murugeshan, C., Deg, N., Westmeier, T., Shen, A. X., et al. (2024), WALLABY Pilot Survey: Public data release of ~1800 HI sources and high-resolution cut-outs from Pilot Survey Phase 2, PASA (arXiv:2409.13130) — [doi:10.48550/arXiv.2409.13130](https://doi.org/10.48550/arXiv.2409.13130) — [arXiv:2409.13130](https://arxiv.org/abs/2409.13130) *(verification: page-fetched)*
  - Deg, N., Spekkens, K., Arora, N., Dudley, R., et al. (2025), WALLABY Pilot Survey: Characterizing Low Rotation Kinematically Modelled Galaxies, ApJ (arXiv:2510.02522) — [doi:10.48550/arXiv.2510.02522](https://doi.org/10.48550/arXiv.2510.02522) — [arXiv:2510.02522](https://arxiv.org/abs/2510.02522) *(verification: page-fetched)*

#### GAL-015

**Multi-Resolution HI Kinematic Modelling Method Demonstrated on MHONGOOSE Observations** — MeerKAT / MHONGOOSE (MNRAS) · finding · 2025-08-12 · **A-helpful**

Introduces a self-consistent radial-weighting method that combines tilted-ring HI kinematic models across MHONGOOSE's extreme dynamic range in resolution (~10″ to 90″) and sensitivity (~30× range). Weights derived from synthetic mock galaxy residuals smooth out unphysical ring-to-ring fluctuations in inclination and PA, reducing systematic rotation-curve errors especially near galaxy centers and outer edges — directly improving outer-radius dynamical profiles.

- **Key data:** resolution_span: ~10 arcsec to 90 arcsec (~30x sensitivity dynamic range); survey_scope: Demonstrated on MHONGOOSE 30-galaxy framework; emrf_blocker_mapping: Blocker (b): HELPFUL methodology — specifically reduces systematic errors at galaxy outer edges where single-resolution tilted-ring fits become noisy or oscillate.
- **EMRF relevance:** Strong methodological upgrade for extracting clean outer-disk rotation curves and geometries from multi-resolution MeerKAT/HI datacubes without outer-ring inclination jumps.
- **Regimes:** SPARC rotation curves
- **Caveats:** MNRAS accepted (v3 2026-02-13). Pilot methodological demonstration rather than a complete public table release for all 30 galaxies.
- **Data:** [arXiv preprint (arXiv:2508.08841)](https://arxiv.org/abs/2508.08841) — MNRAS accepted (v3 2026-02-13); open-access PDF
- **Citations:**
  - Makinson, B. R., Oman, K. A., & Swinbank, A. M. (2025/2026), Multi-resolution kinematic modelling of nearby galaxies: a demonstration using MHONGOOSE observations, MNRAS (arXiv:2508.08841v3) — [doi:10.48550/arXiv.2508.08841](https://doi.org/10.48550/arXiv.2508.08841) — [arXiv:2508.08841](https://arxiv.org/abs/2508.08841) *(verification: page-fetched)*

#### GAL-016

**MIGHTEE-HI: Resolved Mass Models and Dark Matter Properties for 20 Galaxies with Spatially Varying M/L** — MeerKAT / MIGHTEE-HI Survey (MNRAS) · finding · 2026-03-17 · **A-helpful**

Constructs resolved stellar + gas + NFW dark-matter mass models for 20 HI-selected MIGHTEE galaxies, comparing fixed 3.6 um mass-to-light ratios (Upsilon_* = 0.2 and 0.5 Msun/Lsun) against — for the first time in an HI-selected sample — spatially resolved M/L(r) from multi-wavelength SED fitting. Shows that fixed M/L assumptions systematically shift galaxies relative to theoretical stellar-to-halo and baryonic-to-halo mass relations, whereas spatially varying M/L yields the closest agreement with LCDM benchmarks and modifies V_2.2/V_obs galaxy-by-galaxy.

- **Key data:** sample_size: 20 HI-selected MIGHTEE galaxies; ml_comparison: fixed Upsilon_* = 0.2 vs 0.5 Msun/Lsun vs spatially resolved multi-band SED M/L(r); emrf_blocker_mapping: Blockers (a) & (c): HELPFUL methodology — proves that spatially resolved M/L(r) rather than global fixed Upsilon_* materially alters inner baryonic rotation-curve decomposition. Does not overlap the 11 Leroy/SPARC galaxies or include CO maps.
- **EMRF relevance:** Highlights that fixed 3.6 um M/L assumptions introduce systematic inner-profile biases — directly relevant to how Candidate A Option 3 treats stellar mass-to-light gradients when decomposing baryonic density.
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted for publication in MNRAS (2026). Higher-redshift HI-selected sample (no molecular CO/H2 component measured individually).
- **Data:** [arXiv preprint (arXiv:2603.16992)](https://arxiv.org/abs/2603.16992) — Accepted MNRAS; open-access PDF
- **Citations:**
  - Ponomareva, A. A., Mancera Piña, P. E., Vărăşteanu, A. A., Glowacki, M., Desmond, H., Jarvis, M. J., et al. (2026), MIGHTEE-HI: Mass Models and Dark Matter properties, MNRAS (arXiv:2603.16992) — [doi:10.48550/arXiv.2603.16992](https://doi.org/10.48550/arXiv.2603.16992) — [arXiv:2603.16992](https://arxiv.org/abs/2603.16992) *(verification: page-fetched)*

#### GAL-017

**MIGHTEE-HI / LADUMA: RAR and bTFR from 130 Resolved HI-Selected Galaxies up to z ~ 0.09** — MeerKAT / MIGHTEE-HI & LADUMA (MNRAS) · finding · 2026-08-04 · **A-helpful**

Uses 130 purely HI-selected galaxies with resolved HI kinematics and baryonic mass profiles out to z ≈ 0.09 (revised v2 2026-11-25, post-2026-10-12!) to measure a tight RAR with a_0 = (1.50 ± 0.05) × 10^-10 m s^-2 and intrinsic scatter 0.096 ± 0.006 dex, and zero significant redshift evolution in a_0. In the inverse bTFR fit (conditioning on M_bar to mitigate HI flux selection bias), finds slope 0.27 ± 0.01 (forward 3.72 ± 0.16) and vertical intrinsic scatter ~0.05 dex; apparent forward-fit bTFR z-evolution drops from 8.7 sigma to 3.4 sigma under inverse fitting. Fitting the delta-family of MOND interpolating functions yields delta = 4.10 (+1.4/-0.68), compatible with Solar System and null wide-binary constraints. Builds on the 19-galaxy resolved-M/L pilot (arXiv:2504.20857, scatter 0.045 dex).

- **Key data:** sample_size: 130 purely HI-selected galaxies (z <= ~0.09); rar_fit: a_0 = (1.50 ± 0.05) × 10^-10 m s^-2; intrinsic scatter 0.096 ± 0.006 dex; btfr_fit: inverse slope 0.27 ± 0.01 (forward 3.72 ± 0.16); vertical scatter ~0.05 dex; mond_interpolating_delta: 4.10 (+1.4/-0.68) (consistent with Solar System & null wide-binary test)
- **EMRF relevance:** The largest homogeneous HI-selected RAR/bTFR test beyond the immediate local volume; directly links Candidate A's SPARC rotation curves, Solar System, and Gaia wide-binary regimes via the delta-family interpolating constraint (delta ≈ 4.10).
- **Regimes:** SPARC rotation curves, Solar System, Gaia wide binaries
- **Caveats:** Accepted MNRAS (v2 revised 2026-11-25). Note the modest offset in a_0 (~1.50 vs canonical SPARC ~1.2 × 10^-10 m s^-2) and lingering 3.4 sigma inverse bTFR redshift trend; selection effects remain critical.
- **Data:** [arXiv v2 (arXiv:2608.03576)](https://arxiv.org/abs/2608.03576) — Accepted MNRAS; open-access PDF
- **Citations:**
  - Vărăşteanu, A. A., Jarvis, M. J., Desmond, H., Ponomareva, A. A., Yasin, T., et al. (2026), MIGHTEE-HI / LADUMA: Investigating the link between baryons and dynamics with 130 resolved HI-selected galaxies, MNRAS (arXiv:2608.03576v2) — [doi:10.48550/arXiv.2608.03576](https://doi.org/10.48550/arXiv.2608.03576) — [arXiv:2608.03576](https://arxiv.org/abs/2608.03576) *(verification: page-fetched)*
  - Vărăşteanu, A. A., Jarvis, M. J., Ponomareva, A. A., Desmond, H., et al. (2025), MIGHTEE-HI: The radial acceleration relation with resolved stellar mass measurements, MNRAS 2366-2392 (arXiv:2504.20857v2) — [doi:10.48550/arXiv.2504.20857](https://doi.org/10.48550/arXiv.2504.20857) — [arXiv:2504.20857](https://arxiv.org/abs/2504.20857) *(verification: page-fetched)*

#### GAL-018

**Unified HI Rotation Curve Corpus (423 Galaxies: SPARC, THINGS, LITTLE THINGS, WALLABY DR2) & Dwarf Corpus v1.3** — Independent / Zenodo (CC BY 4.0) · catalogue · 2026-04-15 · **A-helpful**

Packages 8,963 spatially resolved HI rotation-curve measurements across 423 galaxies (438 catalog entries incl. 15 metadata-only THINGS galaxies) from SPARC (175), THINGS (34), LITTLE THINGS (26), and WALLABY DR2 (203) into a standardized JSON + CSV corpus with per-ring kpc/km s^-1 kinematics and two-tier quality flags. A companion dwarf/irregular corpus v1.3 (arXiv:2605.22163v2, revised 2026-10-21; Zenodo 23503221) covers 122 dwarfs from LVHIS (32), VLA-ANGST (29), LITTLE THINGS (26, incl. DDO 154), and WALLABY DR2 (35), withdrawing v1 population statistics after pipeline fixes.

- **Key data:** main_corpus: 423 galaxies (438 rows), 8,963 RC points — SPARC 175, THINGS 34, LITTLE THINGS 26, WALLABY DR2 203; dwarf_corpus_v1_3: 122 dwarf/irregular galaxies (LVHIS 32, VLA-ANGST 29, LITTLE THINGS 26, WALLABY DR2 35); sparc_11_overlap_verified: DDO 154 explicitly included in v1.3 worked example; THINGS/SPARC tables cross-listed; emrf_blocker_mapping: Convenience packaging only — does NOT add new observations for blockers (a)–(d), and v1 errata in the dwarf corpus underline the need to cross-check primary source tables.
- **EMRF relevance:** Handy machine-readable unification of SPARC + THINGS + LITTLE THINGS + WALLABY DR2 kinematics, though EMRF's SHA-256 preregistration standard requires auditing against primary survey tables rather than treating secondary aggregations as authoritative.
- **Regimes:** SPARC rotation curves
- **Caveats:** Single-author data-resource submission to Astronomy & Computing; companion dwarf corpus (2605.22163) underwent major corrections from v1.0 to v1.3 (withdrawing v1 population statistics), so verify every ring against primary papers before freezing any EMRF input.
- **Data:** [Unified 438-Entry HI RC Corpus (Zenodo 19563417)](https://zenodo.org/records/19563417) — Open-access JSON + CSV (CC BY 4.0)
- **Data:** [122-Dwarf HI RC Corpus v1.3 (Zenodo 23503221)](https://doi.org/10.5281/zenodo.23503221) — Open-access JSON/JSONL/CSV
- **Citations:**
  - Flynn, D. C. (2026), A Unified HI Rotation Curve Corpus for Computational Astrophysics: 438 Galaxies from SPARC, THINGS, LITTLE THINGS, and WALLABY DR2, arXiv:2604.13489 — [doi:10.5281/zenodo.19563417](https://doi.org/10.5281/zenodo.19563417) — [arXiv:2604.13489](https://arxiv.org/abs/2604.13489) *(verification: page-fetched)*
  - Flynn, D. C. (2026), A Unified HI Rotation Curve Database for 122 Dwarf and Irregular Galaxies (v1.3), arXiv:2605.22163v2 — [doi:10.5281/zenodo.23503221](https://doi.org/10.5281/zenodo.23503221) — [arXiv:2605.22163](https://arxiv.org/abs/2605.22163) *(verification: page-fetched)*

#### GAL-019

**Euclid ERO: Bulge-Disc Decomposition of 12,786 Background Galaxies (Perseus Field)** — ESA Euclid Consortium (A&A) · catalogue · 2025-02-21 · **A-helpful**

Performs two-component Sérsic bulge + exponential disc decompositions (versus single-Sérsic fits) using SourceXtractor++ on Euclid Early Release Observations of the Perseus cluster background field (0.57 deg^2; 0.1″ VIS, 0.3″ NISP). Produces morphological and SED catalogues for 2,445 galaxies (I_E < 21) and 12,786 galaxies (I_E < 23), quantifying -0.08 to +0.01 mag systematic offsets, bulge-disc rest-frame M_g - M_i colour differences (median 0.3 mag), and 5–10% optical-to-NIR disc effective-radius gradients.

- **Key data:** sample_size: 2,445 (I_E < 21) and 12,786 (I_E < 23) galaxies across 0.57 deg^2; angular_resolution: 0.1 arcsec optical (VIS), 0.3 arcsec near-IR (NISP); emrf_blocker_mapping: Blocker (c): METHODOLOGICAL ONLY — demonstrates Euclid-grade two-component bulge+disc decomposition pipeline with SourceXtractor++ and quantifies single-Sérsic biases, but does NOT include the 8 failing local SPARC galaxies (IC2574, NGC2403, NGC2841, NGC2976, NGC3198, NGC3521, NGC5055, NGC6946).
- **EMRF relevance:** Relevant methodological precedent for Candidate A Option 3 blocker (c) (and future Euclid Q1/DR1 nearby-galaxy decompositions), highlighting systematic color/radius biases when single-Sérsic fits replace proper bulge+disc models; note that Abel-inverting Sérsic profiles with n < 0.5 still risks negative densities unless regularized/MGE-expanded.
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted A&A (v3 2026-04-21). Background galaxies in Perseus field, not the 8 local SPARC bulge-failure galaxies.
- **Data:** [arXiv preprint (arXiv:2502.15581v3)](https://arxiv.org/abs/2502.15581) — Accepted A&A (v3 2026-04-21); open-access PDF
- **Citations:**
  - Quilley, L., de Lapparent, V., Bolzonella, M., Baes, M., et al. (2025/2026), Euclid: Galaxy morphology and photometry from bulge-disc decomposition of Early Release Observations, A&A (arXiv:2502.15581v3) — [doi:10.48550/arXiv.2502.15581](https://doi.org/10.48550/arXiv.2502.15581) — [arXiv:2502.15581](https://arxiv.org/abs/2502.15581) *(verification: page-fetched)*

#### GAL-020

**Dark Matter and MOND Successes and Degeneracies: 147 SPARC Galaxies + Weak Lensing to ~1 Mpc** — Independent / Univ. Southampton (MNRAS) · finding · 2026-10-23 · **A-helpful**

Published post-2026-10-12 and accepted in MNRAS, fits 147 late-type SPARC galaxies with CDM (with and without baryonic feedback), WDM, FDM, and MOND, and combines SPARC kinematics with weak-lensing profiles out to ~1 Mpc. Inner SPARC rotation curves marginally favor CDM with baryonic feedback (though distance/inclination uncertainties widen degeneracies), while all DM models struggle to reproduce indefinitely flat mean rotation curves to ~1 Mpc without external mass beyond the bound halo — favoring MOND at the largest scales.

- **Key data:** sample_size: 147 SPARC late-type galaxies + stacked weak lensing to ~1 Mpc; models_compared: CDM, CDM+feedback, WDM, FDM, MOND
- **EMRF relevance:** Up-to-date post-2026-10-12 joint SPARC + 1 Mpc weak-lensing benchmark clarifying exactly where baryonic-coupled predictions and halo models diverge (beyond virial scales) — useful framing for interpreting any future Candidate A Option 3 SPARC fit.
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted in MNRAS (26 pages, 14 figures). Weak-lensing extension relies on stacked outer-halo profiles rather than individual galaxy maps.
- **Data:** [arXiv preprint (arXiv:2610.33157)](https://arxiv.org/abs/2610.33157) — Accepted MNRAS; open-access PDF
- **Citations:**
  - Smith, A., Shankar, F., Jeong, D., Menci, N., Lapi, A., et al. (2026), Dark Matter and MOND successes and degeneracies in reproducing SPARC rotation curves and weak lensing data, MNRAS (arXiv:2610.33157) — [doi:10.48550/arXiv.2610.33157](https://doi.org/10.48550/arXiv.2610.33157) — [arXiv:2610.33157](https://arxiv.org/abs/2610.33157) *(verification: page-fetched)*

#### GAL-021

**One Acceleration Scale Under Correlated Rotation-Curve Noise: Hierarchical Inference on 153 SPARC Galaxies** — Independent / Zenodo · finding · 2026-12-15 · **A-helpful**

Refits 153 SPARC rotation curves (the exact same 153-galaxy subset used by EMRF Candidate A Option 2!) under three noise models: independent errors, fitted error floor, and Gaussian-process covariance between neighboring radii. Switching to correlated noise cuts the apparent intrinsic scatter of log10(a_0) from 0.41 dex down to 0.19 dex and collapses decisive MOND-vs-NFW Bayes factors from 73 galaxies to just 13! Two signals survive mocks: a residual ~0.15 dex intrinsic scatter and a +0.15 ± 0.03 dex/dex surface-brightness trend (3.8 sigma) driven by gas-dominated galaxies fainter than ~30 Lsun pc^-2.

- **Key data:** sample_size: 153 SPARC galaxies; log_a0_scatter: 0.41 dex (independent errors) -> 0.19 dex (GP correlated noise); decisive_bayes_factors: 73 -> 13 galaxies (MOND vs NFW); surface_brightness_slope: beta = +0.15 ± 0.03 dex/dex (3.8 sigma vs mocks); code_and_results: Zenodo DOI 10.5281/zenodo.25258895
- **EMRF relevance:** Critical statistical warning for EMRF Candidate A Option 3 preregistrations on the exact 153-galaxy SPARC sample: ignoring radial correlation in rotation-curve errors inflates both apparent parameter scatter and decisive Bayes factors by ~2–5×!
- **Regimes:** SPARC rotation curves
- **Caveats:** Very recent preprint (2026-12-15, not yet peer-reviewed); author explicitly notes it corrects an earlier preprint (arXiv:2610.05871).
- **Data:** [Code and results on Zenodo](https://doi.org/10.5281/zenodo.25258895) — Open-access Zenodo repository
- **Data:** [arXiv preprint (arXiv:2612.25635)](https://arxiv.org/abs/2612.25635) — Open-access PDF
- **Citations:**
  - da Silva, M. (2026), One acceleration scale under correlated rotation-curve noise: hierarchical inference from SPARC, arXiv:2612.25635 — [doi:10.5281/zenodo.25258895](https://doi.org/10.5281/zenodo.25258895) — [arXiv:2612.25635](https://arxiv.org/abs/2612.25635) *(verification: page-fetched)*

#### GAL-022

**FASHI DR2: FAST All-Sky HI Survey Catalog of 156,411 Extragalactic HI Sources** — FAST / FASHI Collaboration (SCPMA) · catalogue · 2026-06-30 · **catalogue-only**

Massive second data release of the FAST All-Sky HI Survey (SCPMA cover story, public release noted for August 2026), mapping ~19,500 deg^2 north of DEC = -14° and detecting 156,411 extragalactic HI sources at z < 0.09 (median rms 0.57 mJy/beam at 6.4 km/s). Constructs the local HI mass function down to M_HI ~ 10^6.2 Msun using >109,000 completeness-corrected sources: log(M*/h_70^-2 Msun) = 9.89 ± 0.02, alpha = -1.31 ± 0.02, and Omega_HI = (4.71 ± 0.03_stat ± 0.40_sys) × 10^-4 h_70^-1.

- **Key data:** area: ~19,500 deg^2 (DEC > -14 deg); sources: 156,411 extragalactic HI detections at z < 0.09 (>109,000 in HIMF fit); himf: log M* = 9.89 ± 0.02, alpha = -1.31 ± 0.02, phi* = (6.38 ± 0.49)×10^-3 h_70^3 Mpc^-3 dex^-1; omega_hi: (4.71 ± 0.03_stat ± 0.40_sys) × 10^-4 h_70^-1
- **EMRF relevance:** Landmark single-dish HI census (~4× FASHI DR1) for gas inventories and cosmic Omega_HI baseline, but FAST's ~3' single-dish beam cannot resolve inner rotation curves or replace the 11 SPARC baryonic profiles (blockers a–d).
- **Regimes:** SPARC rotation curves
- **Caveats:** Accepted in SCPMA (v3 2026-07-10). Single-dish integrated HI detections; not spatially resolved rotation curves.
- **Data:** [FASHI Official Website & Catalog Portal](https://zcp521.github.io/fashi) — Web portal (accepted SCPMA; Aug 2026 DR2 release)
- **Data:** [arXiv v3 (arXiv:2606.31539)](https://arxiv.org/abs/2606.31539) — Open-access PDF
- **Citations:**
  - Zhang, C.-P., Zhu, M., Jiang, P., Guo, H., Xu, J.-L., et al. (FAST Collaboration) (2026), The FAST All Sky HI Survey DR2: the FASHI Catalog and the HI Mass Function, Sci. China Phys. Mech. Astron. (arXiv:2606.31539v3) — [doi:10.48550/arXiv.2606.31539](https://doi.org/10.48550/arXiv.2606.31539) — [arXiv:2606.31539](https://arxiv.org/abs/2606.31539) *(verification: page-fetched)*

#### GAL-023

**Mass Models of CLASH Galaxy Clusters from Non-Parametric Weak-Lensing Reconstruction** — CLASH / Open Journal of Astrophysics · finding · 2025-06-16 · **regime-baseline**

Applies Mistele et al.'s non-parametric weak-lensing deprojection method to the CLASH galaxy cluster sample, inferring mass profiles and implied circular velocities without assuming an NFW or parametric halo profile. Finds that cluster circular velocities remain approximately flat at large radii, mass estimates agree with LCDM stellar-mass–halo-mass expectations, and — crucially — galaxy clusters systematically deviate from the galaxy-scale RAR and BTFR.

- **Key data:** sample: CLASH galaxy clusters; method: Non-parametric spherical weak-lensing deprojection; key_result: Flat implied circular velocities, but systematic offset above galaxy-scale RAR/BTFR
- **EMRF relevance:** Defines the exact cluster-scale tension confronting purely universal acceleration laws (like galaxy-scale RAR/MOND) — relevant cross-regime context connecting Candidate A's SPARC and Bullet Cluster regimes.
- **Regimes:** SPARC rotation curves, Bullet Cluster
- **Caveats:** Published in OJAp (v2 2025-09-09). Outer X-ray gas mass profiles remain poorly constrained, leaving exact outer cluster baryon fractions uncertain.
- **Data:** [arXiv v2 (arXiv:2506.13716)](https://arxiv.org/abs/2506.13716) — Published in Open Journal of Astrophysics; open-access PDF
- **Citations:**
  - Mistele, T., Lelli, F., McGaugh, S., Schombert, J., & Famaey, B. (2025), Mass models of galaxy clusters from a non-parametric weak-lensing reconstruction, Open J. Astrophys. (arXiv:2506.13716v2) — [doi:10.48550/arXiv.2506.13716](https://doi.org/10.48550/arXiv.2506.13716) — [arXiv:2506.13716](https://arxiv.org/abs/2506.13716) *(verification: page-fetched)*

#### GAL-024

**MUSE-DARK III: Evolution of the Radial Acceleration Relation at 0.33 < z < 1.44** — VLT/MUSE (HUDF) / A&A · finding · 2026-04-24 · **regime-baseline**

Measures the RAR across 79 star-forming galaxies (complete above M* > 10^8.8 Msun) at intermediate redshifts 0.33 < z < 1.44 from the MUSE Hubble Ultra Deep Field survey using 3D forward disk-halo modeling with pressure-support corrections. Reports an offset RAR with a higher characteristic acceleration scale a_0(z~1) = (2.38 ± 0.1) × 10^-10 m s^-2 (roughly 2× local SPARC) and larger intrinsic scatter (~0.17 dex).

- **Key data:** sample_size: 79 star-forming galaxies (0.33 < z < 1.44; M* > 10^8.8 Msun); a0_z1: (2.38 ± 0.1) × 10^-10 m s^-2; intrinsic_scatter: ~0.17 dex
- **EMRF relevance:** Directly populates EMRF's 'high-redshift disks' regime with an empirical claim that the RAR acceleration scale evolves upward by ~2× by z~1 — a crisp falsification axis for any fixed-scale model (whether C0 or MOND a_0).
- **Regimes:** high-redshift disks, SPARC rotation curves
- **Caveats:** Accepted A&A 709, L16 (2026). Higher-z ionized-gas kinematics require substantial pressure-support and gas-fraction modeling compared to local HI disks.
- **Data:** [A&A 709, L16 / arXiv:2604.22613](https://arxiv.org/abs/2604.22613) — Accepted A&A Letters; open-access PDF
- **Citations:**
  - Ciocan, B. I., Bouché, N. F., Fensch, J., Krajnović, D., et al. (2026), MUSE-DARK III: The evolution of the radial acceleration relation at intermediate redshifts, A&A 709, L16 (arXiv:2604.22613) — [doi:10.48550/arXiv.2604.22613](https://doi.org/10.48550/arXiv.2604.22613) — [arXiv:2604.22613](https://arxiv.org/abs/2604.22613) *(verification: page-fetched)*

#### GAL-025

**The Radial Acceleration Relation at the Low-Mass Dwarf Frontier (10^4 < M_bar < 10^7.5 Msun)** — VLT/MUSE-Faint / GravSphere / EDGE Simulations (A&A) · finding · 2025-10-08 · **regime-baseline**

Constructs radially resolved RAR tracks for 12 nearby low-mass dwarf galaxies (10^4 < M_bar < 10^7.5 Msun) using stellar line-of-sight velocities from MUSE-Faint plus literature data modeled with GravSphere Jeans code, and compares against LCDM EDGE simulations. Most observed dwarfs lie systematically above the low-mass extrapolation of the rotation-curve RAR, tracing multi-valued loci with large galaxy-to-galaxy scatter.

- **Key data:** sample_size: 12 nearby dwarf galaxies (10^4 < M_bar < 10^7.5 Msun); method: GravSphere Jeans modeling of stellar velocities + EDGE LCDM comparison
- **EMRF relevance:** Extends RAR diagnostics 3–4 dex below SPARC dwarf masses; documents apparent breakdown of RAR universality in ultra-low-mass pressure-supported dwarfs.
- **Regimes:** SPARC rotation curves
- **Caveats:** Peer-reviewed in A&A 704, A330 (2025). Jeans modeling of dwarf spheroidals/faints carries anisotropy and tidal/non-equilibrium systematics distinct from cold rotating HI disks.
- **Data:** [A&A 704, A330 / arXiv:2510.06905](https://arxiv.org/abs/2510.06905) — Accepted A&A; open-access PDF
- **Citations:**
  - Júlio, M. P., Read, J. I., Pawlowski, M. S., Li, P., et al. (2025), The radial acceleration relation at the EDGE of galaxy formation: testing its universality in low-mass dwarf galaxies, A&A 704, A330 (arXiv:2510.06905) — [doi:10.48550/arXiv.2510.06905](https://doi.org/10.48550/arXiv.2510.06905) — [arXiv:2510.06905](https://arxiv.org/abs/2510.06905) *(verification: page-fetched)*

#### GAL-026

**Gaia DR4 Milky Way Circular Velocity Curve: Cepheids & Global Orbit-Superposition Models (Dec 2026)** — ESA Gaia DR4 · finding · 2026-12-18 · **regime-baseline**

Two flagship December 2026 Gaia DR4 studies (post-2026-10-12!) constrain the Milky Way rotation curve and potential with unprecedented DR4 astrometry. Monari (2026-12-18, arXiv:2612.31334) fits 1,893 classical Cepheids with a Shu distribution function including bar/spiral perturbations, finding v_c(R_0) = 230.8 (+1.2/-1.0) km/s, a rise of +8.0 km/s (10.5–13 kpc), a fall of -14.6 km/s (13–19 kpc), and v_c(22 kpc) = 222.5 km/s — tempering claims of a steep runaway Keplerian drop. Khoperskov et al. (2026-12-16, arXiv:2612.26826) fit a 16-parameter barred orbit-superposition model directly to Gaia DR4, yielding a flat v_c = 236.8 ± 2.1 km/s, R_0 = 8.17 (+0.03/-0.05) kpc, M(<20 kpc) = (2.29 ± 0.10)×10^11 Msun, and rho_DM,local = 0.0117 ± 0.0008 Msun pc^-3 (0.44 ± 0.03 GeV cm^-3).

- **Key data:** cepheids_sample: 1,893 classical Cepheids (Gaia DR4 + mid-IR distances); monari_vc: v_c(R_0) = 230.8 (+1.2/-1.0) km/s; v_c(22 kpc) = 222.5 km/s; khoperskov_vc: flat v_c = 236.8 ± 2.1 km/s; M(<20 kpc) = (2.29 ± 0.10)×10^11 Msun; local_dm_density: 0.0117 ± 0.0008 Msun pc^-3 (0.44 ± 0.03 GeV cm^-3)
- **EMRF relevance:** First post-DR4 Milky Way circular velocity measurements (Dec 2026), directly impacting the outer-disk Keplerian-decline debate and supplying a crisp local benchmark (v_c, Sigma_*, rho_DM) for both Candidate A galaxy dynamics and Gaia epoch astrometry context.
- **Regimes:** SPARC rotation curves, Gaia wide binaries
- **Caveats:** Both are brand-new December 2026 preprints (submitted/to be submitted to A&A, not yet peer-reviewed). Outer bins (>20 kpc) remain sparser in Cepheids; Khoperskov notes dual degenerate bar pattern speeds (35.4 vs 48.2 km/s/kpc).
- **Data:** [Monari (2026) Gaia DR4 Cepheid RC (arXiv:2612.31334)](https://arxiv.org/abs/2612.31334) — Open-access PDF (to be submitted to A&A)
- **Data:** [Khoperskov et al. (2026) Gaia DR4 orbit superposition (arXiv:2612.26826)](https://arxiv.org/abs/2612.26826) — Open-access PDF (submitted to A&A)
- **Citations:**
  - Monari, G. (2026), The Milky Way circular velocity curve traced by classical Cepheids in Gaia DR4, arXiv:2612.31334 — [doi:10.48550/arXiv.2612.31334](https://doi.org/10.48550/arXiv.2612.31334) — [arXiv:2612.31334](https://arxiv.org/abs/2612.31334) *(verification: page-fetched)*
  - Khoperskov, S., Kordopatis, G., van de Ven, G., & Steinmetz, M. (2026), A joint dynamical solution for the Galactic potential, bar pattern speed and solar parameters from Gaia DR4, arXiv:2612.26826 — [doi:10.48550/arXiv.2612.26826](https://doi.org/10.48550/arXiv.2612.26826) — [arXiv:2612.26826](https://arxiv.org/abs/2612.26826) *(verification: page-fetched)*

#### GAL-027

**Self-Consistent Jeans Analysis of the Milky Way Rotation Curve: Declining Outer Slope Persists** — Gaia DR3 / ApJ 1011, 235 · finding · 2026-09-24 · **regime-baseline**

Counterpoint in the Milky Way Keplerian-decline debate (published in ApJ 1011, 235; v3 revised 2026-11-12). Reassesses Jeans-based MW outer RC modeling using a kinematically homogeneous disk tracer sample (double-exponential density profile across 12.5 < R < 21 kpc), neglected cross terms, and outer-substructure velocity offsets. Concludes the outer rotation curve beyond R ≳ 16 kpc remains consistent with a Keplerian decline, yielding an extrapolated dynamical mass of 2.01 (+0.10/-0.08) × 10^11 Msun.

- **Key data:** tracer_range: 12.5 < R < 21 kpc (double-exponential density profile); outer_slope: Consistent with Keplerian decline for R >= ~16 kpc; dynamical_mass: 2.01 (+0.10/-0.08) × 10^11 Msun (extrapolated)
- **EMRF relevance:** Documents the strongest peer-reviewed defense of a Keplerian-declining outer MW rotation curve (~2×10^11 Msun), in active tension with the December 2026 Gaia DR4 Cepheid and orbit-superposition results — highlighting why Jeans outer-disk systematics remain unsettled.
- **Regimes:** SPARC rotation curves
- **Caveats:** Peer-reviewed ApJ 1011, 235 (2026), based on pre-DR4 tracers; in direct tension with Monari (2612.31334) and Khoperskov et al. (2612.26826) from Gaia DR4 and with stellar-stream / satellite-kinematics virial mass estimates.
- **Data:** [ApJ 1011, 235 / arXiv:2609.30364v3](https://arxiv.org/abs/2609.30364) — Peer-reviewed ApJ; open-access PDF
- **Citations:**
  - Jiao, Y., Hammer, F., Akib, I., Yang, Y., & Wang, H. (2026), A Self-Consistent Jeans Analysis of the Milky Way Rotation Curve, ApJ 1011, 235 (arXiv:2609.30364v3) — [doi:10.48550/arXiv.2609.30364](https://doi.org/10.48550/arXiv.2609.30364) — [arXiv:2609.30364](https://arxiv.org/abs/2609.30364) *(verification: page-fetched)*

#### GAL-028

**Dark Matter Fraction Derived from the M31 Rotation Curve Including a 2–3 Gyr Major Merger** — Paris Observatory / A&A 694, A16 · finding · 2025-02-09 · **regime-baseline**

Models M31 (Andromeda) dynamically as a remnant of a major merger 2–3 Gyr ago (arXiv v1 2024-12-03, published A&A 694, A16 Feb 2025). Reproduces M31's bar, outer disk, 14 kpc rotation-curve bump, and >25 kpc velocity rise via returning tidal-tail non-equilibrium gas motions. Scaling to the observed HI rotation curve yields a total dynamical mass of 4.5 × 10^11 Msun within 137 kpc, of which 68% is dark — substantially lower than traditional equilibrium-NFW estimates.

- **Key data:** m31_dynamical_mass: 4.5 × 10^11 Msun within 137 kpc; dark_matter_fraction: 68% within 137 kpc; merger_epoch: 2–3 Gyr ago (non-equilibrium outer gas motions)
- **EMRF relevance:** Illustrates how non-equilibrium post-merger gas motions in the outer disk can bias rotation-curve mass inferences by factors of 2–3 — a key physical caveat for both LCDM and modified-gravity/EMRF equilibrium disk fits.
- **Regimes:** SPARC rotation curves
- **Caveats:** Peer-reviewed A&A 694, A16 (2025; arXiv v1 2024-12-03). Disputed by halo-equilibrium analyses citing outer globular cluster / satellite tracer velocities.
- **Data:** [A&A 694, A16 / arXiv:2412.02737v5](https://arxiv.org/abs/2412.02737) — Peer-reviewed A&A; open-access PDF
- **Citations:**
  - Hammer, F., Yang, Y. B., Amram, P., Chemin, L., Mamon, G. A., et al. (2025), Dark matter fraction derived from the M31 rotation curve, A&A 694, A16 (arXiv:2412.02737v5) — [doi:10.48550/arXiv.2412.02737](https://doi.org/10.48550/arXiv.2412.02737) — [arXiv:2412.02737](https://arxiv.org/abs/2412.02737) *(verification: page-fetched)*

#### GAL-029

**NGC 1052-DF9: Third Dark-Matter-Free Galaxy Confirmed Along the Bullet-Dwarf Trail** — Keck/KCWI, Keck/LRIS, HST & JWST · observation · 2026-03-16 · **regime-baseline**

Using Keck/KCWI spectroscopy, measures a stellar velocity dispersion of 6.5 (+3.9/-4.3) km/s for NGC 1052-DF9 — consistent with the 8.3 (+0.9/-1.4) km/s expected from its 1.4×10^8 Msun stellar mass alone and far below the 24 ± 3 km/s expected for a standard 1.4×10^10 Msun halo. Follows kinematic confirmation of the linear galaxy trail containing DF2 and DF4 (arXiv:2506.10220; 5/7 galaxies follow the predicted velocity trend, p=0.02) and HST/JWST SBF distance checks (arXiv:2606.05144; trail dwarfs lie at ~20 Mpc, not foreground NGC 1035 at ~13 Mpc, though DF2 SBF yields 17.7 ± 1 Mpc).

- **Key data:** df9_sigma_star: 6.5 (+3.9/-4.3) km/s vs 8.3 (+0.9/-1.4) km/s (stars only) vs 24 ± 3 km/s (LCDM halo); df9_stellar_mass: 1.4 × 10^8 Msun; trail_distances: 8 candidate trail dwarfs at ~20 Mpc (HST SBF); DF2 SBF = 17.7 Mpc vs TRGB 21.7 ± 1.2 Mpc
- **EMRF relevance:** Key extreme-regime stress test for both LCDM and universal gravity/curvature-matter laws (like Candidate A Option 3 or MOND without EFE): a third baryon-only dwarf on a coherent kinematic trail challenges any strictly local baryonic-to-total mass relation unless external-field or collision-separation physics enters.
- **Regimes:** SPARC rotation curves, Bullet Cluster
- **Caveats:** Peer-reviewed ApJ 1004, 210 (2026). Residual DF2 distance tension (~17.7 Mpc SBF vs 21.7 Mpc TRGB) noted in Tang et al. (arXiv:2606.05144).
- **Data:** [DF9 discovery paper (arXiv:2603.15860v2; ApJ 1004, 210)](https://arxiv.org/abs/2603.15860) — Published ApJ; open-access PDF
- **Data:** [Trail kinematics (arXiv:2506.10220v2)](https://arxiv.org/abs/2506.10220) — Accepted ApJ; open-access PDF
- **Data:** [HST/JWST trail distances (arXiv:2606.05144v2)](https://arxiv.org/abs/2606.05144) — Accepted ApJ Letters; open-access PDF
- **Citations:**
  - Keim, M. A., van Dokkum, P., Shen, Z., Danieli, S., & Pasha, I. (2026), A Third Galaxy Missing Dark Matter along a Trail of Galaxies in the NGC 1052 Field, ApJ 1004, 210 (arXiv:2603.15860v2) — [doi:10.48550/arXiv.2603.15860](https://doi.org/10.48550/arXiv.2603.15860) — [arXiv:2603.15860](https://arxiv.org/abs/2603.15860) *(verification: page-fetched)*
  - Keim, M. A., van Dokkum, P., Shen, Z., et al. (2025), Kinematic Confirmation of a Remarkable Linear Trail of Galaxies in the NGC 1052 Field, ApJ (arXiv:2506.10220v2) — [doi:10.48550/arXiv.2506.10220](https://doi.org/10.48550/arXiv.2506.10220) — [arXiv:2506.10220](https://arxiv.org/abs/2506.10220) *(verification: page-fetched)*
  - Tang, Y., Anand, G. S., Romanowsky, A. J., van Dokkum, P. G., & Bundy, K. A. (2026), New Measurements of Distances to Galaxies in the NGC 1052 Field with HST and JWST, ApJL (arXiv:2606.05144v2) — [doi:10.48550/arXiv.2606.05144](https://doi.org/10.48550/arXiv.2606.05144) — [arXiv:2606.05144](https://arxiv.org/abs/2606.05144) *(verification: page-fetched)*

#### GAL-030

**A Giant Dark Matter Core Extending Far Beyond the Stars of Dwarf Galaxy UGCA 320 (MHONGOOSE + MUSE)** — MeerKAT (MHONGOOSE) & VLT/MUSE · observation · 2026-11-11 · **regime-baseline**

Published post-2026-10-12 (submitted to Nature Communications), combines inner VLT/MUSE H-alpha kinematics with multi-resolution MeerKAT MHONGOOSE HI cubes to measure an extended rotation curve for the nearby gas-rich edge-on dwarf UGCA 320. After separating a central non-circular HI component (see also tidal/extraplanar study arXiv:2603.25386 showing >=20% anomalous gas), the rotation curve disfavors a cuspy NFW halo and yields a generalized-NFW inner density slope gamma = 0.36 ± 0.12 — a giant shallow core extending far beyond the visible stellar body.

- **Key data:** target: UGCA 320 (edge-on gas-rich dwarf in 3-dwarf group); inner_slope: gNFW gamma = 0.36 ± 0.12 (cored ISO/Burkert preferred over cuspy NFW); anomalous_hi: >=20% kinematically anomalous HI (~10% extraplanar; Zabel et al. 2026)
- **EMRF relevance:** Demonstrates the power (and pitfalls) of combining inner MUSE H-alpha + outer multi-resolution MeerKAT HI kinematics in an edge-on dwarf: non-circular/extraplanar HI (>=20%) must be modeled before drawing dark-matter core vs cusp conclusions.
- **Regimes:** SPARC rotation curves
- **Caveats:** Preprint submitted to Nature Communications (2026-11-11, not yet peer-reviewed). Companion study notes ongoing tidal interaction with UGCA 319 and star-formation outflow.
- **Data:** [arXiv preprint (arXiv:2611.15528)](https://arxiv.org/abs/2611.15528) — Open-access PDF (submitted to Nature Communications)
- **Data:** [Companion MHONGOOSE HI anatomy paper (arXiv:2603.25386)](https://arxiv.org/abs/2603.25386) — Open-access PDF
- **Citations:**
  - Yuan, Q., Shi, Y., Li, X., Zhang, Z., et al. (2026), A giant dark matter core extending far beyond the stars of a dwarf galaxy, arXiv:2611.15528 — [doi:10.48550/arXiv.2611.15528](https://doi.org/10.48550/arXiv.2611.15528) — [arXiv:2611.15528](https://arxiv.org/abs/2611.15528) *(verification: page-fetched)*
  - Zabel, N., Pisano, D. J., Kurapati, S., Scannell, O., et al. (2026), Tracing neutral hydrogen in UGCA 320: A MHONGOOSE perspective on an edge-on dwarf galaxy in a group environment, arXiv:2603.25386 — [doi:10.48550/arXiv.2603.25386](https://doi.org/10.48550/arXiv.2603.25386) — [arXiv:2603.25386](https://arxiv.org/abs/2603.25386) *(verification: page-fetched)*

### 03. Gaia DR4, wide binaries and stellar dynamics

*Search notes:* Primary ESA Cosmos Gaia DR4 pages (dr4, data-release-4, dr4-papers, dr4-known-issues, dr4-parallax-bias-correction, dr4-survey-selection-function-toolkit, and 14 DR4 story pages) were fetched directly on 2026-12-25. Gaia ESA Archive TAP availability (https://gea.esac.esa.int/tap-server/tap/availability) returned HTTP 200. Paper metadata and abstracts were verified directly against https://arxiv.org/abs/<id> (56 papers checked with HTTP 200; export.arxiv.org API returned HTTP 429 rate-limit errors). OpenAlex returned empty results for multi-term queries during this session. Gaps / unconfirmed items: (1) No Gaia DR4-based wide-binary gravity-test result paper had appeared on arXiv by 2026-12-25 (only 23 days after the 2 Dec 2026 release); pre-registered protocols exist (e.g., Boufourou 2026, arXiv:2608.24556). (2) Several Gaia DR4 collaboration/processing papers are marked 'Expected 2027' on ESA dr4-papers, including Gaia-CRF4 paper, Sun/planetary light-bending papers, continuous GW search paper, and photometric calibration paper. (3) The A&A DOI for Lindegren et al. (2026) parallax bias (10.1051/0004-6361/202661211) returned HTTP 403 from the publisher; its content is confirmed via the ESA dr4-parallax-bias-correction page. (4) No new 2025-2026 Keck-only S2 precession update or standalone Gaia DR4 Milky Way total-mass paper was confirmed on arXiv beyond Monari (2026) DR4 Cepheid rotation curve. (5) Sgr A* S301 discovery arXiv:2607.12664 notes journal acceptance in Nature in search snippets, but arXiv metadata did not yet list a final DOI/volume. (6) No Candidate B LHC blinding applies to this domain; all sealed_values fields are empty strings.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [GAIA-001](#gaia-001) | Gaia Data Release 4 (DR4) — Overall Catalogue, Archive & Release Metadata | data_release | 2026-12-02 | A-direct |
| [GAIA-002](#gaia-002) | Gaia DR4 Epoch Astrometry, Epoch Images & Nearest-Stars Dynamics (fit_astrometry.py Upgrade) | data_release | 2026-12-02 | A-direct |
| [GAIA-003](#gaia-003) | Gaia DR4 Epoch Photometry & Variable Stars Catalogue (403M Analysed Sources) | data_release | 2026-12-02 | catalogue-only |
| [GAIA-004](#gaia-004) | Gaia DR4 Epoch & Mean RVS / BP-RP Spectra, Synthetic Photometry & Apsis Parameters | data_release | 2026-12-02 | A-helpful |
| [GAIA-005](#gaia-005) | Gaia DR4 Non-Single Stars (NSS) Catalogue — 32.2M Binary & Multiple Solutions | catalogue | 2026-12-02 | A-direct |
| [GAIA-006](#gaia-006) | Gaia DR4 Dormant Stellar-Mass Black Holes — 26 Confirmed Binaries (23 New) + 100 Candidates | finding | 2026-12-02 | A-helpful |
| [GAIA-007](#gaia-007) | Gaia DR4 All-Sky Microlensing Catalogue — 1,360 Events & 192 Astrometric Lens Masses | catalogue | 2026-12-02 | regime-baseline |
| [GAIA-008](#gaia-008) | Gaia DR4 GravLens Strong Gravitational Lens Catalogue & Lensed-Quasar Time Delays | catalogue | 2026-12-02 | A-helpful |
| [GAIA-009](#gaia-009) | Gaia-CRF4 Quasar Frame (2.83M Sources), Solar System Acceleration (~40σ) & Galaxies Catalogue | finding | 2026-12-03 | regime-baseline |
| [GAIA-010](#gaia-010) | Gaia DR4 Crowded-Field 2D SIF Images (9 Regions, 19.7M Sources) & Local Group Kinematics | data_release | 2026-12-02 | catalogue-only |
| [GAIA-011](#gaia-011) | Gaia DR4 Solar System Objects — 436.5k Bodies, 314 Comets, 718 Binary Candidates & 87 Masses | catalogue | 2026-12-02 | regime-baseline |
| [GAIA-012](#gaia-012) | Gaia DR4 Catalogue Validation, Parallax Bias Recipe, Selection Function & Known Issues | data_release | 2026-12-02 | A-direct |
| [GAIA-013](#gaia-013) | Gaia DR4 Astrometric Exoplanet & Brown-Dwarf Candidate Catalogue (150.8k Orbits) | catalogue | 2026-12-09 | catalogue-only |
| [GAIA-014](#gaia-014) | Hernandez & Kroupa (2025) — Re-analysis of Cookson (2024) Wide-Binary Anomaly | finding | 2025-01-31 | A-direct |
| [GAIA-015](#gaia-015) | Chae (2025) — Bayesian 3D Orbit Modelling of 312 Gaia DR3 Wide Binaries | finding | 2025-05-17 | A-direct |
| [GAIA-016](#gaia-016) | Saglia et al. (2025) — 3D Velocities of Wide Binaries from Gaia DR3 & HARPS | finding | 2025-06-05 | A-direct |
| [GAIA-017](#gaia-017) | Chae et al. (2026) — 36 High-Quality Wide Binaries with Accurate 3D Velocities | finding | 2026-12-09 | A-direct |
| [GAIA-018](#gaia-018) | Pasquini, Saglia et al. (2026) — ESPRESSO Ultra-Wide Binaries & 64-System Orbital Analysis | finding | 2026-11-28 | A-direct |
| [GAIA-019](#gaia-019) | Cookson, Banik, El-Badry, Sutherland, Penoyre & Pittordis (2026) — Wide-Binary Quality Framework | finding | 2026-02-27 | A-direct |
| [GAIA-020](#gaia-020) | Boufourou (2026) — Wide-Binary Estimator Forensics & Pre-Registered Gaia DR4 Protocol | finding | 2026-08-25 | A-direct |
| [GAIA-021](#gaia-021) | GRAVITY Collaboration (2026) — Discovery of S301, a Star Sensitive to the Spin of Sgr A* | finding | 2026-07-14 | A-helpful |
| [GAIA-022](#gaia-022) | Piran, Amaro-Seoane et al. / GRAVITY (2026) — Separating Sgr A* Spin from Extended Mass via S301, S2, S55 & S38 | finding | 2026-10-24 | A-helpful |
| [GAIA-023](#gaia-023) | GRAVITY Collaboration (Dec 2026) — 2PN Inverse Reconstruction of Sgr A*'s 3D Spin Vector from S301 | finding | 2026-12-16 | regime-baseline |
| [GAIA-024](#gaia-024) | Tomaselli & Caputo (2025) — Constraints on Extended Mass & Boson Clouds Around Sgr A* from S2 | constraint | 2025-09-03 | A-helpful |
| [GAIA-025](#gaia-025) | Monari (Dec 2026) — Milky Way Circular Velocity Curve from 1,893 Classical Cepheids in Gaia DR4 | finding | 2026-12-18 | A-direct |
| [GAIA-026](#gaia-026) | DESI DR2 (Nov 2026) — Milky Way Total Mass from 10,036 Outer-Halo Stars (RRL + BHB) | finding | 2026-11-03 | A-helpful |
| [GAIA-027](#gaia-027) | Medina et al. (2025) — Milky Way Outer-Halo Mass from DESI DR1 (50–100 kpc) | finding | 2025-08-26 | regime-baseline |
| [GAIA-028](#gaia-028) | Wu et al. (2025) — Continuous Milky Way Escape Velocity Curve to ~50 kpc (LAMOST + Gaia DR3) | finding | 2025-10-21 | regime-baseline |
| [GAIA-029](#gaia-029) | Dado et al. (2026) — Baryonic Halo Contraction Explains Low Inner-Curve Milky Way Mass Estimates | finding | 2026-03-13 | A-helpful |
| [GAIA-030](#gaia-030) | Hypervelocity Stars (2025) — LMC SMBH Origin of Half of Unbound HVSs & VLT/FORS2 Survey | finding | 2025-03-06 | regime-baseline |

#### GAIA-001

**Gaia Data Release 4 (DR4) — Overall Catalogue, Archive & Release Metadata** — ESA / Gaia / DPAC · data_release · 2026-12-02 · **A-direct**

ESA published Gaia Data Release 4 (DR4) on 2 December 2026, covering 66 months of nominal mission observations (25 July 2014 10:30 UTC to 20 January 2020 22:00 UTC) with reference epoch J2017.5 (TCB, aligned to ICRS via Gaia-CRF4). Total archive volume is ~400 TB (up from 10 TB in DR3), driven primarily by newly released epoch/time-series data (level-1/2 products). It contains ~2.8 billion processed sources (2,793,009,568 rows in all_source_astrometry and all_source_photometry; 2,825,836,030 total sources cited in DPAC story tables including crowded fields and SEAPipe) and a consolidated high-quality core table gaia_source of 2,000,033,276 sources (586 GB). Data are served via IVOA TAP (120 tables), DataLink (~2 dozen complex/epoch products), Parquet bulk-download partitions, astroquery, and ESASky.

- **Key data:** release_date: 2026-12-02; observational_baseline: 66 months (2014-07-25 to 2020-01-20); reference_epoch: J2017.5 (TCB / ICRS via Gaia-CRF4); total_volume: ~400 TB (vs ~10 TB in Gaia DR3); gaia_source_rows: 2,000,033,276 (586 GB); all_source_astrometry_rows: 2,793,009,568 (610 GB); all_source_photometry_rows: 2,793,009,568 (755 GB); all_source_rvs_rows: 312,247,580 (28 GB); tap_tables: 120; magnitude_limit: G ~ 23 (all sources), G = 1.2–21 (main astrometric solution)
- **EMRF relevance:** Primary upstream data release for EMRF's Gaia wide binaries regime, Milky Way rotation/mass modelling, strong-lensing candidates (SLACS/lensing context), and epoch-astrometry upgrades. Unlike DR3, gaia_source consolidates models across AGIS, NSS, SEAPipe, and crowded fields, so EMRF must use explicit DR3-to-DR4 cross-matches via dr3_neighbourhood (never identical source_id).
- **Regimes:** Gaia wide binaries, Milky Way rotation curve, SLACS lensing, Solar System
- **Caveats:** Overview paper is an arXiv preprint (2026-12-03) accompanying the A&A Gaia DR4 Special Issue. Source identifiers are independent from DR3; users must cross-match via gaiadr4.dr3_neighbourhood (2.45B rows). Several collaboration papers (CRF4, Sun/planetary light bending, continuous GW search) are slated for 2027.
- **Data:** [Gaia ESA Archive (Web GUI & DataLink)](https://gea.esac.esa.int/archive/) — Web GUI / ADQL / astroquery / Parquet bulk download
- **Data:** [Gaia DR4 TAP Endpoint](https://gea.esac.esa.int/tap-server/tap) — IVOA TAP / ADQL (HTTP 200 availability verified 2026-12-25)
- **Data:** [Gaia DR4 Content & Table Summary](https://www.cosmos.esa.int/web/gaia/dr4) — ESA Cosmos documentation
- **Data:** [Gaia DR4 Data Model Documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/) — Online HTML documentation
- **Image:** [Gaia DR4 all-sky stellar density map from gaia_source (2 billion sources, logarithmic grey scale).](https://www.cosmos.esa.int/documents/29201/25822744/gaia_dr4_nsrc_cartesian_2000x1000.png/463e34ab-7a7c-efbd-e0b9-9531561514ac?t=1795953706176) — credit: ESA/Gaia/DPAC (Sandro Moreira, Andre Moitinho, LIP); CC BY-SA 3.0
- **Image:** [Gaia DR4 all-sky RGB colour flux map (G_RP, G, G_BP) from gaia_source.](https://www.cosmos.esa.int/documents/29201/25822741/gaia_dr4_rgb_hammer_small.png/545e5ccd-c7f0-cffd-bfa2-574260a26047?t=1796135141418) — credit: ESA/Gaia/DPAC (Sandro Moreira, Andre Moitinho, LIP); CC BY-SA 3.0
- **Citations:**
  - Gaia Collaboration, Brown, A. G. A., Vallenari, A., Sahlmann, J., de Bruijne, J. H. J., Prusti, T. et al. (2026), Gaia Data Release 4. Content and Properties, A&A (submitted) — [arXiv:2612.06191](https://arxiv.org/abs/2612.06191) *(verification: page-fetched)*
  - de Bruijne, J. H. J., Massalkhi, S., Cánovas, H., García-Lario, P., Bakker, J., Molina, E. U. et al. (2026), Gaia Data Release 4: The Gaia ESA archive — [arXiv:2612.02808](https://arxiv.org/abs/2612.02808) *(verification: page-fetched)*
  - ESA Gaia DR4 Portal (2026), Gaia Data Release 4 — [link](https://www.cosmos.esa.int/web/gaia/data-release-4) *(verification: page-fetched)*

#### GAIA-002

**Gaia DR4 Epoch Astrometry, Epoch Images & Nearest-Stars Dynamics (fit_astrometry.py Upgrade)** — ESA / Gaia / DPAC · data_release · 2026-12-02 · **A-direct**

For the first time, Gaia DR4 publishes full astrometric time series (epoch_astrometry: 129,625,750,708 individual measurements, 62 TB via DataLink) and pre-processed sky-projected CCD window images (epoch_image: 129,754,155,338 records, 113 TB via DataLink) spanning 66 months (~70 transits on average, up to >1,600 for high-cadence sky regions). Special-mode astrometry is also included for 49 of the 51 brightest stars (bright_source_epoch_astrometry, 663 rows). A companion performance-verification study of stars within 10 pc achieves +/-33 cm/s tangential-velocity precision on Proxima Centauri, detects planet-compatible photocentric orbits in 18 single stars (including Proxima, epsilon Eri, GJ 832, GJ 3512), and demonstrates sensitivity to subtle effects such as light travel time.

- **Key data:** epoch_astrometry_records: 129,625,750,708 (62 TB, DataLink); epoch_image_records: 129,754,155,338 (113 TB, DataLink); bright_source_astrometry: 49 stars (663 epoch rows); onboard_detection_af_xp: 154,760,472,468 rows (1.9 TB); proxima_cen_vtan_precision: +/- 33 cm/s (with Hipparcos position); 10pc_planet_candidates: 18 single stars with planet-compatible photocentric motion
- **EMRF relevance:** DIRECTLY unblocks upgrading EMRF's Kepler astrometry fitter fit_astrometry.py, currently tagged synthetic_benchmark_not_real_epochs. Real Gaia DR4 along-scan epoch astrometry (with scan-angle geometry and formal covariances) can directly replace synthetic epochs for validation against known binaries, nearest stars, and dormant BHs.
- **Regimes:** Gaia wide binaries, Solar System
- **Caveats:** Known issue posted 2026-12-22: in the PV table nearest_stars_dynamics (359 sources), Galactic Cartesian positions/velocities for the linear ('lin') model mistakenly copy the acceleration ('acc') model values (acc and jerk models are unaffected). Also check nss_epoch_flags when reproducing DPAC binary fits.
- **Data:** [Gaia DR4 epoch_astrometry & epoch_image (DataLink)](https://gea.esac.esa.int/archive/) — DataLink via Gaia ESA Archive
- **Data:** [ESA Gaia DR4 Time Series Story](https://www.cosmos.esa.int/web/gaia/dr4-time-series) — HTML summary & scanning-law figures
- **Data:** [Gaia DR4 Image Data Story](https://www.cosmos.esa.int/web/gaia/dr4-image-data) — HTML summary
- **Image:** [Observation count sky map comparing Gaia DR1, DR2, DR3, and DR4 over 66 months.](https://www.cosmos.esa.int/documents/29201/25823118/gdr4_epoch_counts_small.png/aedd0676-8cce-ae12-5b74-10a1d4bc1483?t=1794951535806) — credit: ESA/Gaia/DPAC (Mark Taylor, Tineke Roegiers); CC BY-SA 3.0 IGO
- **Citations:**
  - Hernández, J., Lindegren, L., Klioner, S., Bastian, U. et al. (2026), Gaia Data Release 4: The astrometric solution — [arXiv:2612.03167](https://arxiv.org/abs/2612.03167) *(verification: page-fetched)*
  - Gaia Collaboration, Kervella, P., Panuzzo, P., Arenou, F. et al. (2026), Gaia Data Release 4: High-accuracy dynamics of the nearest stars — [arXiv:2612.03619](https://arxiv.org/abs/2612.03619) *(verification: page-fetched)*

#### GAIA-003

**Gaia DR4 Epoch Photometry & Variable Stars Catalogue (403M Analysed Sources)** — ESA / Gaia / DPAC · data_release · 2026-12-02 · **catalogue-only**

Gaia DR4 publishes full G, BP, and RP photometric time series at both FoV-transit level (epoch_photometry: 121,845,163,512 records, 7.2 TB) and G-band CCD-transit level (epoch_photometry_ccd: 23 TB). Variability analysis covers 403,061,676 sources (up from 10.5M in DR3), classifying 290,712,804 as variable (112,348,872 candidates) across 36–48 supervised classes/subclasses plus 101,836,005 sources in unsupervised ML clustering. Major tables include 4,437,454 LPVs, 18,237,848 solar-like rotational modulation variables, 8,386,659 short-timescale variables, 2,392,500 eclipsing binaries, 1,966,371 AGN, 246,380 RR Lyrae, 19,339 Cepheids, 218,341 YSOs, 89,355 flaring stars (107,847 flares), 6,224 compact companion candidates, and 1,007 planetary transit candidates. Distances are provided for 221,013 RR Lyrae, 4,154 classical Cepheids, and 5,992 Miras.

- **Key data:** epoch_photometry_records: 121,845,163,512 (7.2 TB FoV; 23 TB CCD); vari_summary_rows: 403,061,676 (137 GB); classified_variable: 290,712,804 (+112,348,872 candidates); rr_lyrae: 246,380 (221,013 with distances); cepheids: 19,339 (4,154 classical with distances); long_period_variables: 4,437,454; eclipsing_binaries: 2,392,500; flaring_stars: 89,355 (107,847 flares); compact_companion_candidates: 6,224
- **EMRF relevance:** Broad astrophysical resource; secondary helper for Milky Way distance-ladder tracers (RR Lyrae and classical Cepheids used in halo mass and rotation-curve studies) and for flagging variable/eclipsing contaminants in wide-binary samples.
- **Regimes:** Milky Way rotation curve, Gaia wide binaries
- **Caveats:** Critical known issue: among 252.3M variable sources with >=10 FoV transits, 40.9M (16.2%) show spurious period excess at scanning-law frequencies — rising to 30% for FAP < 1%; filter using spurious_signal table. Epoch photometry errors require renormalization using ESA auxiliary coefficients. Several vari_* columns contain nulls or zeros (documented on dr4-known-issues).
- **Data:** [Gaia DR4 Variable Stars Story & Counts](https://www.cosmos.esa.int/web/gaia/dr4-variable-stars) — ESA Cosmos documentation
- **Data:** [Gaia DR4 vari_* & epoch_photometry tables](https://gea.esac.esa.int/archive/) — TAP (vari_*) / DataLink (epoch_photometry)
- **Citations:**
  - Gavras, P., Rimoldini, L., Chornay, N., Holl, B. et al. (2026), Gaia Data Release 4: General variability detection — [arXiv:2612.05842](https://arxiv.org/abs/2612.05842) *(verification: page-fetched)*
  - Chornay, N., Holl, B., Rimoldini, L., Gavras, P. et al. (2026), Gaia Data Release 4: Supervised Classification of Variable Sources — [arXiv:2612.02893](https://arxiv.org/abs/2612.02893) *(verification: page-fetched)*
  - Gaia Collaboration, Clementini, G., Garofalo, A., Ripepi, V. et al. (2026), Gaia Data Release 4: Classical pulsating stars, a gold mine for exploring the Milky Way in Space and Time — [arXiv:2612.03531](https://arxiv.org/abs/2612.03531) *(verification: page-fetched)*

#### GAIA-004

**Gaia DR4 Epoch & Mean RVS / BP-RP Spectra, Synthetic Photometry & Apsis Parameters** — ESA / Gaia / DPAC · data_release · 2026-12-02 · **A-helpful**

Gaia DR4 releases epoch-level spectra for the first time: 6,910,785,949 RVS epoch spectra (49 TB, R ~ 11,500, 846–870 nm, down to G_RVS ~ 16) plus 250,022,127 mean RVS spectra (1.8 TB; 85M reliable RVs in all_source_rvs of 312.2M rows), and 121,070,897,406 BP/RP (XP) epoch spectra (119 TB) plus 1,824,229,813 mean XP continuous spectra (22 TB). Over 1.3 billion epoch RVs (to G_RVS = 14) are published including invalid-flagged entries. Synthetic photometry (synthetic_photometry_gspc) expands to 566.5M rows (with XP spectrophotometry reaching G ~ 21). Apsis supplies ~1.0B stellar atmospheric/evolutionary parameters (ap_xp), 35.8M mean RVS GSP-Spec parameterisations and 21-species abundances (ap_chem), 1.79B classifications (ap_class), 533.5M IR-augmented classifications, plus epoch AP tables for pulsating stars (363k) and ultracool dwarfs (356k).

- **Key data:** rvs_epoch_spectra: 6,910,785,949 (49 TB, DataLink; most S/N < 1); rvs_mean_spectra: 250,022,127 (1.8 TB; 85M reliable RVs); rvs_epoch_parameters_single: 6,910,423,894 rows (323 GB; >1.3B epoch RVs computed); xp_epoch_spectra: 121,070,897,406 (119 TB, DataLink); xp_continuous_mean_spectra: 1,824,229,813 (22 TB, DataLink); ap_xp_rows: 999,939,280 (298 GB); ap_chem_rows: 35,825,564 (21 chemical species); synthetic_photometry_gspc: 566,546,415 rows (58 GB); mcmc_samples_gsp_phot: 998,981,564 records (9.3 TB)
- **EMRF relevance:** Epoch RVs enable direct screening for unresolved spectroscopic triples/close binaries (the dominant systematic in EMRF's Gaia wide-binary gravity test) and provide 3D velocities for Milky Way halo/disk tracers.
- **Regimes:** Gaia wide binaries, Milky Way rotation curve
- **Caveats:** Critical known issues: all_source_flags.has_epoch_rv is erroneously 'true' for 296,460,293 sources fainter than G_RVS = 14 whose epoch RVs are empty (filter with all_source_rvs.external_apparent_grvs < 14). Nearly half of the >1.3B computed epoch RVs are flagged invalid (still published). Timestamps in ap_xp_epoch and ap_rvs_epoch are OBMT ns rather than TCB days; ap_chem can list calibrated values where raw values are NaN.
- **Data:** [Gaia DR4 Spectra Story](https://www.cosmos.esa.int/web/gaia/dr4-spectra) — ESA Cosmos documentation
- **Data:** [Gaia DR4 RVS & XP Epoch Spectra (DataLink)](https://gea.esac.esa.int/archive/) — DataLink / GaiaXPy
- **Citations:**
  - Blomme, R., Frémat, Y., Marchal, O., Sartoretti, P. et al. (2026), Gaia Data Release 4: Epoch Radial Velocity Spectrometer spectra and radial velocities — [arXiv:2612.04042](https://arxiv.org/abs/2612.04042) *(verification: page-fetched)*
  - Sartoretti, P., Blomme, R., Guerrier, A., Katz, D. et al. (2026), Gaia Data Release 4. Derivation and publication of the RVS data products — [arXiv:2612.05093](https://arxiv.org/abs/2612.05093) *(verification: page-fetched)*
  - De Angeli, F., Montegriffo, P., Andrae, R., Burgess, P. W. et al. (2026), Gaia Data Release 4: BP/RP spectra calibration and catalogue — [arXiv:2612.18888](https://arxiv.org/abs/2612.18888) *(verification: page-fetched)*
  - Creevey, O. L., Andrae, R., Baudeau, N., Bellas-Velidis, I. et al. (2026), Gaia Data Release 4: The astrophysical parameters — [arXiv:2612.04802](https://arxiv.org/abs/2612.04802) *(verification: page-fetched)*
  - Bellazzini, M., Montegriffo, P., De Angeli, F., Andrae, R. et al. (2026), Gaia Data Release 4: Synthetic photometry from Gaia BP/RP spectra and the Gaia-DR4 Synthetic Photometry Catalogue — [arXiv:2612.05304](https://arxiv.org/abs/2612.05304) *(verification: page-fetched)*

#### GAIA-005

**Gaia DR4 Non-Single Stars (NSS) Catalogue — 32.2M Binary & Multiple Solutions** — ESA / Gaia / DPAC (CU4/NSS) · catalogue · 2026-12-02 · **A-direct**

Gaia DR4 expands the Non-Single Stars census nearly 40-fold from 838,228 solutions in DR3 to 32,239,379 solutions across resolved, astrometric, spectroscopic, and eclipsing channels. For the first time, it delivers a systematic resolved-pair catalogue (separations <= 4 arcsec): 22,829,105 physical pairs (from 170.7M candidates), including ~1.8M with relative linear motion, ~5,000 accelerating pairs, ~2,000 jerk pairs, and ~940,000 candidate hierarchical triples/quadruples. Unresolved solutions include 4,376,713 astrometric orbital solutions (~30x DR3; 263,193 combined AstroSpectro), 3,372,835 astrometric accelerations/jerks (~10x DR3), 638,770 SB1/SB2 spectroscopic orbits (79,674 RV trends; 6,178 EclipsingSpectro), 1,188,430 eclipsing-binary orbits, and 4,323,300 derived masses (nss_masses).

- **Key data:** total_nss_solutions: 32,239,379 (vs 838,228 in DR3); resolved_pairs: 22,829,105 (separations <= 4 arcsec; ~940,000 candidate triples/quadruples); orbital_astrometric_solutions: 4,376,713 (incl. 263,193 astrometric+spectroscopic); orbital_spectroscopic_solutions: 638,770 (SB1/SB2; incl. 6,178 eclipsing+spectroscopic); orbital_eclipsing_binaries: 1,188,430; astrometric_accelerations: 3,372,835; ternary_solutions: 14,971 astrometric + 2,586 spectroscopic; nss_epoch_flags_rows: 2,677,248,510 (20 GB, DataLink); nss_masses_rows: 4,323,300
- **EMRF relevance:** Directly addresses EMRF's stated open blocker on Gaia wide binaries ('pair-level selection/contamination and a justified likelihood'): the 22.8M resolved pairs, 3.37M accelerations, ~940k candidate triples/quadruples, and optical_pair table (10.49M chance alignments) provide an unprecedented catalogue-level triple and contamination veto.
- **Regimes:** Gaia wide binaries
- **Caveats:** Critical known issues (updated 2026-12-21): ~3M binary sources (2,995,624 JerkColour, 539,790 OrbitalPoorlyConstrained, 1,108 AstroSpectroSB2) are missing parallax/PM/RUWE in gaia_source — recover via join to nss_acceleration_astro / nss_two_body_orbit. In rvs_two_body_orbit (638,966 rows), 51,717 have no matching final NSS orbit and 59,646 fail 3-sigma P/e consistency. Bright-source NSS solutions were moved to *_supp tables.
- **Data:** [Gaia DR4 Binary Stars Story & Tables](https://www.cosmos.esa.int/web/gaia/dr4-binary-stars) — ESA Cosmos documentation
- **Data:** [Gaia DR4 nss_* tables & nss_epoch_flags](https://gea.esac.esa.int/archive/) — TAP / DataLink
- **Image:** [Orbital period distribution across Gaia DR4 unresolved NSS categories (eclipsing, spectroscopic, AstroSpectro, astrometric, multiple orbits).](https://www.cosmos.esa.int/documents/29201/25823095/Period_Hist.png/f3ca907f-46e9-c164-4267-f95511dcfcf3?t=1795884622718) — credit: ESA/Gaia/DPAC (CU4/NSS, Sébastien Faes); CC BY-SA 3.0 IGO
- **Citations:**
  - Arenou, F., Panuzzo, P., Leclerc, N., Halbwachs, J.-L. et al. (2026), Gaia DR4: Astrometric Binary Processing — [arXiv:2612.04623](https://arxiv.org/abs/2612.04623) *(verification: page-fetched)*
  - Damerdji, Y., Gosset, E., Delchambre, L., Gavras, P. et al. (2026), Gaia DR4: Single-lined spectroscopic binaries and multiple systems — [arXiv:2612.07386](https://arxiv.org/abs/2612.07386) *(verification: page-fetched)*
  - Dsilva, K., Jorissen, A., Sadowski, G., Siopis, C. et al. (2026), Gaia DR4: Astrometric processing of resolved pairs — [arXiv:2612.05719](https://arxiv.org/abs/2612.05719) *(verification: page-fetched)*
  - Gaia Collaboration, Babusiaux, C., Jorissen, A. et al. (2026), Gaia Data Release 4: Mass-luminosity relation — [arXiv:2612.03650](https://arxiv.org/abs/2612.03650) *(verification: page-fetched)*

#### GAIA-006

**Gaia DR4 Dormant Stellar-Mass Black Holes — 26 Confirmed Binaries (23 New) + 100 Candidates** — ESA / Gaia / DPAC · finding · 2026-12-02 · **A-helpful**

Gaia DR4 expands the census of confirmed dormant stellar-mass black holes in binary systems by an order of magnitude: 26 high-confidence BH binaries (23 newly discovered plus Gaia BH1, BH2, and BH3), along with 100 additional binary BH candidates (and 11 microlensing BH candidates). Standouts include Gaia BH21 (~10 M_sun, 200 pc / 650 ly away — new closest known BH to Earth, uniquely paired with a white dwarf companion), Gaia BH15 (37.4 M_sun, 9,000 ly away, 7.2 yr orbit with a metal-poor giant — heaviest known stellar-origin BH in the Milky Way, surpassing Gaia BH3, now refined from 33 to ~31 M_sun), and Gaia BH4 (~9 M_sun, 1.88-day orbit, 2,600 ly away, detected via RV + ellipsoidal variability + astrometry). Authors infer the Milky Way may host >= 10^5 dormant BH binaries.

- **Key data:** confirmed_bh_binaries: 26 (23 new + BH1, BH2, BH3); additional_binary_bh_candidates: 100; microlensing_bh_candidates: 11 (see separate entry); gaia_bh21: ~10 M_sun, ~200 pc (650 ly), white dwarf companion; gaia_bh15: 37.4 M_sun, ~9,000 ly, P = 7.2 yr, metal-poor red giant companion; gaia_bh3_dr4_mass: ~31 M_sun (revised down from 33 M_sun pre-release); gaia_bh4: ~9 M_sun, P = 1.88 d, ~2,600 ly, v ~ 320 km/s; period_distribution: 20 binaries with P ~ 600–3,000 d; 6 with P < 200 d
- **EMRF relevance:** Provides real, high-SNR benchmark orbits (including astrometry+RV systems) for validating an upgraded EMRF fit_astrometry.py pipeline on real Gaia DR4 epoch astrometry, and informs black-hole population/entropy context.
- **Regimes:** black-hole entropy (area law), Gaia wide binaries
- **Caveats:** Known issue posted 2026-12-22: Gaia-BHOI-027 (Gaia DR4 1375023957225438976) in bh_two_body_orbit has incorrect confidence_level = 2 ('uncertain'); it should be 3 ('unreliable/refuted') due to large eccentricity. Preprint (arXiv:2612.04279) submitted to A&A.
- **Data:** [Gaia DR4 Black Holes Story & Infographics](https://www.cosmos.esa.int/web/gaia/dr4-black-holes) — ESA Cosmos documentation
- **Data:** [PV Archive Table bh_two_body_orbit](https://gea.esac.esa.int/archive/) — TAP (gaiadr4.bh_two_body_orbit)
- **Image:** [Infographic of Gaia DR4 dormant black hole discoveries (23 new BHs, BH21, BH15, BH4).](https://www.cosmos.esa.int/documents/29201/25822735/Infographic_BlackHoles_smaller.png/46ca32a9-c8d5-0732-86b9-cf05584563b2?t=1794952240377) — credit: ESA/Gaia/DPAC (Valentin Reichel, Tineke Roegiers); CC BY-SA 3.0 IGO
- **Image:** [Face-on Milky Way map of all 26 Gaia stellar-mass BHs (BH1-BH3 yellow, 23 new white).](https://www.cosmos.esa.int/documents/29201/25822735/BHFaceOnFull_WithLegend-2026-11-05_small.jpeg/6618ef2f-5fc9-22a6-7277-0a11ef746b72?t=1794953846236) — credit: ESA/Gaia/DPAC (S. Faes, P. Panuzzo, J. Sahlmann); CC BY-SA 3.0 IGO
- **Citations:**
  - Gaia Collaboration, Mazeh, T., Panuzzo, P., Holl, B., El-Badry, K., Babusiaux, C. et al. (2026), Gaia Data Release 4: Dormant black holes discovered in binaries — [arXiv:2612.04279](https://arxiv.org/abs/2612.04279) *(verification: page-fetched)*
  - ESA Gaia DR4 Black Holes Feature Story (2026-12-02) — [link](https://www.cosmos.esa.int/web/gaia/dr4-black-holes) *(verification: page-fetched)*

#### GAIA-007

**Gaia DR4 All-Sky Microlensing Catalogue — 1,360 Events & 192 Astrometric Lens Masses** — ESA / Gaia / DPAC · catalogue · 2026-12-02 · **regime-baseline**

Gaia DR4 provides the first large-scale all-sky sample of microlensing events with combined photometric and astrometric time series. The catalogue identifies 1,360 microlensing candidates (482 new, up from 363 in DR3), including 336 events with reliable angular Einstein-radius measurements and 192 with posterior lens-mass estimates. Among dark/faint lens candidates are 8 brown dwarfs, 17 neutron stars, and 11 isolated black hole candidates. The best BH candidate, GaiaDR4-ULENS-0826, has inferred mass M_L = 5.81 (+11.18/-2.71) M_sun at D_L = 1.33 (+0.93/-0.47) kpc; the lightest candidate mentioned in ESA's summary (GaiaDR4-ULENS-0961) is ~3.5 M_sun. Events trace the Galactic bulge, Carina-Sagittarius Arm, and Orion Arm.

- **Key data:** total_events: 1,360 (482 new; vs 363 in DR3); reliable_theta_E: 336; lens_mass_posteriors: 192; dark_lens_candidates: 11 BH + 17 NS + 8 brown dwarf candidates; best_bh_candidate: GaiaDR4-ULENS-0826: M_L = 5.81 (+11.18/-2.71) M_sun, D_L = 1.33 (+0.93/-0.47) kpc
- **EMRF relevance:** Complements binary dormant BH discoveries with isolated compact-object constraints across the Galactic disk and bulge.
- **Regimes:** black-hole entropy (area law), Milky Way rotation curve
- **Caveats:** Known issue: Paczynski parameter errors are equal to 0 in certain vari_microlensing columns (check dr4-known-issues). Isolated BH candidates await independent follow-up confirmation; posteriors are broad.
- **Data:** [Gaia DR4 vari_microlensing table & epoch series](https://gea.esac.esa.int/archive/) — TAP (1,360 rows, 28 MB) / DataLink
- **Citations:**
  - Wyrzykowski, Ł., Kaczmarek, Z., Kruszyńska, K., Chaudet, C., Mauviard, L., Jabłońska, M. et al. (2026), Gaia Data Release 4. Microlensing events from all over the sky with photometry, astrometry, and lens masses — [arXiv:2612.04044](https://arxiv.org/abs/2612.04044) *(verification: page-fetched)*

#### GAIA-008

**Gaia DR4 GravLens Strong Gravitational Lens Catalogue & Lensed-Quasar Time Delays** — ESA / Gaia / DPAC · catalogue · 2026-12-02 · **A-helpful**

The second-generation Gaia DR4 GravLens catalogue searches transit-level observations around 4,583,376 quasars and QSO candidates independently of standard source cross-matches, cataloguing 7,286,992 potential lens components (6,109,832 with redshifts) and 4,016,822 multiplet combinations. It yields 445 strong gravitational lens candidates overall (up from 381 in FPR), including 63 high-confidence candidates with automated time-delay estimates for 27 systems. Independently, the DR4 time-delays PV paper combines chi-squared light-curve shifting and Gaussian-process DCF on known lensed quasars over 66 months, measuring 45 image-pair time delays to <20% uncertainty (22 measured for the first time), including 17 delays to <5% uncertainty (6 new) suitable for time-delay cosmography (H0).

- **Key data:** input_quasars: 4,583,376 (grav_lens_input_list); lens_components: 7,286,992 (grav_lens_component; 6,109,832 redshifts); strong_lens_candidates: 445 total (63 high-confidence in GravLens paper; 27 with automated time delays); known_lens_time_delays_lt20pct: 45 image pairs (22 new); known_lens_time_delays_lt5pct: 17 image pairs (6 new); grav_lens_xp_mean_spectrum: 3,016,406 spectra (50 GB, DataLink)
- **EMRF relevance:** Complements EMRF's SLACS lensing and late-time expansion (H0) regimes by supplying an all-sky, space-based catalogue of strongly lensed quasars and 17 sub-5% gravitational-lensing time delays unaffected by ground-based seeing/microlensing cadence gaps.
- **Regimes:** SLACS lensing, late-time expansion
- **Caveats:** The PV archive table epoch_photometry_time_delays is marked 'Expected in 2027' on ESA's DR4 content page. Most GravLens candidates remain candidates pending spectroscopic/high-resolution imaging confirmation (pathfinder for Euclid & Rubin/LSST).
- **Data:** [Gaia DR4 Lensing Story](https://www.cosmos.esa.int/web/gaia/dr4-lensing) — ESA Cosmos documentation
- **Data:** [Gaia DR4 grav_lens_* Archive Tables](https://gea.esac.esa.int/archive/) — TAP / DataLink
- **Citations:**
  - Galluccio, L., Delchambre, L., Le Campion, J.-F., Ducourant, C., Braine, J., Pichard, T. et al. (2026), Gaia Data Release 4: A catalogue of sources around quasars to search for strongly lensed quasars — [arXiv:2612.05683](https://arxiv.org/abs/2612.05683) *(verification: page-fetched)*
  - Gaia Collaboration, Raiteri, C. M., Carnerero, M. I., Braine, J., Delchambre, L., Ducourant, C. et al. (2026), Gaia Data Release 4: Time delays in lensed quasars — [arXiv:2612.02659](https://arxiv.org/abs/2612.02659) *(verification: page-fetched)*

#### GAIA-009

**Gaia-CRF4 Quasar Frame (2.83M Sources), Solar System Acceleration (~40σ) & Galaxies Catalogue** — ESA / Gaia / DPAC · finding · 2026-12-03 · **regime-baseline**

Gaia DR4 introduces Gaia-CRF4, an optical celestial reference frame defined by 2,827,696 high-quality quasars (up from 1.61M in DR3; full gaia_crf4 table 4,196,349 rows), alongside 5,370,820 QSO candidates (4.73M redshifts; 167,880 host galaxies detected) and 8,120,093 galaxy candidates (6.39M redshifts; 3,412,904 surface brightness profiles). From Gaia-CRF4 proper motions, DPAC achieves a ~40-sigma measurement of the Solar System barycentre acceleration: (2.69 +/- 0.06) x 10^-10 m s^-2 (proper-motion amplitude 5.83 +/- 0.14 uas/yr) toward alpha = 268.5 +/- 2.3 deg, delta = -32.2 +/- 1.6 deg, offset from the Galactic Centre by the gravitational pull of the Magellanic Clouds. It also sets 95% CL upper limits on nHz gravitational waves (f <= 6.00 nHz): h_70^2 Omega_gw^s <= 0.0028 (single source) and h_70^2 Omega_gw <= 0.0073 (SGWB).

- **Key data:** gaia_crf4_quasars: 2,827,696 (table total 4,196,349 rows); qso_candidates: 5,370,820 (4,728,420 redshifts; 350,108 host SBP); galaxy_candidates: 8,120,093 (6,388,643 redshifts; 3,412,904 SBP); solar_system_acceleration: (2.69 +/- 0.06) x 10^-10 m s^-2 (5.83 +/- 0.14 uas/yr); acceleration_direction: alpha = 268.5 +/- 2.3 deg, delta = -32.2 +/- 1.6 deg; gw_upper_limits_95cl: single source h70^2 Omega^s_gw <= 0.0028; SGWB h70^2 Omega_gw <= 0.0073 (f <= 6.00 nHz)
- **EMRF relevance:** Notice the measured Galactic/Solar System acceleration 2.69e-10 m/s^2 is directly comparable to the MOND external-field scale (~a0) used in EMRF's Gaia wide-binary gravity tests, and establishes the optical reference frame / nHz GW background limits.
- **Regimes:** Gaia wide binaries, GW170817/GW speed
- **Caveats:** Known issues: subsets of CRF4/QSO/galaxy sources with host-galaxy light show systematically negative corrected parallaxes (~ -100 uas, mechanism not yet understood); 10,119 rows in gaia_crf4.source_in_dr3 contain invalid DR3 source IDs. Dedicated Gaia-CRF4 and continuous-GW papers are expected in 2027.
- **Data:** [Gaia DR4 Quasars Story](https://www.cosmos.esa.int/web/gaia/dr4-quasars) — ESA Cosmos documentation
- **Data:** [Gaia DR4 Galaxies Story](https://www.cosmos.esa.int/web/gaia/dr4-galaxies) — ESA Cosmos documentation
- **Image:** [Error ellipse of Solar System acceleration direction in Galactic coordinates showing offset toward the LMC/SMC.](https://www.cosmos.esa.int/documents/29201/25823089/SolarSystemAccelerationDirection.png/cbbae6ec-fa2e-5957-348a-411ab99f8934?t=1796159985966) — credit: ESA/Gaia/DPAC (Sergei Klioner, arXiv:2612.06165); CC BY-SA 3.0 IGO
- **Citations:**
  - Gaia Collaboration, Klioner, S. A., Gerlach, E., Lindegren, L., Mignard, F., Geyer, R. et al. (2026), Gaia Data Release 4: Global patterns in the quasar proper motions — [arXiv:2612.06165](https://arxiv.org/abs/2612.06165) *(verification: page-fetched)*
  - Ducourant, C., Galluccio, L., Teixeira, R., Le Campion, J.-F. et al. (2026), Gaia Data Release 4: Surface brightness profiles of galaxies and the host galaxies of quasars — [arXiv:2612.16503](https://arxiv.org/abs/2612.16503) *(verification: page-fetched)*
  - Carnerero, M. I., Raiteri, C. M., Distefano, E., Rimoldini, L. et al. (2026), Gaia Data Release 4: The second Gaia catalogue of variable active galactic nuclei — [arXiv:2612.02681](https://arxiv.org/abs/2612.02681) *(verification: page-fetched)*

#### GAIA-010

**Gaia DR4 Crowded-Field 2D SIF Images (9 Regions, 19.7M Sources) & Local Group Kinematics** — ESA / Gaia / DPAC · data_release · 2026-12-02 · **catalogue-only**

Gaia DR4 releases full 2D Sky Mapper Service Interface Function (SIF) images for nine hyper-dense regions (LMC, SMC, omega Centauri/NGC 5139, 47 Tuc/NGC 104, Baade's Window, Sagittarius I, M22/NGC 6656, NGC 4372, and M4/NGC 6121): 12,314 calibrated FITS images (584 GB) and 19,719,087 extracted sources (6,992,553 absent from nominal data; 17.50M with full astrometry), increasing depth by ~3 mag and density up to 10x in cluster cores. Companion PV papers measure 3D geometry/parallax of the LMC across 6 million stars and reduce systematic proper-motion uncertainties for M31 and M33 from ~100% (DR3) to <10% relative to local quasars, resolving their internal rotation.

- **Key data:** crowded_field_regions: 9; sif_fits_images: 12,314 (584 GB, DataLink); crowded_field_sources: 19,719,087 (6,992,553 new; 17,504,956 full astrometry); crowded_field_epoch_rows: 662,551,394 astrometry (46 GB) + 662,551,394 photometry (15 GB); lmc_stars_analysed: ~6,000,000; m31_m33_pm_systematic: <10% (down from ~100% in DR3)
- **EMRF relevance:** Major Local Group and globular-cluster dataset; M31/M33/LMC proper motions refine Milky Way–Local Group dynamical modelling, though it does not directly supply SPARC galaxy 3D baryonic maps.
- **Regimes:** Milky Way rotation curve
- **Caveats:** Known issues: crowded_field_source.has_epoch_photometry is erroneously always false even though epoch photometry exists; lmc_smc_members has erroneous vx_prime_vlos, missing vz_prime_vlos, and missing chemical abundance columns. Crowded-field sources lack meaningful colour information.
- **Data:** [Gaia DR4 Crowded Fields Story](https://www.cosmos.esa.int/web/gaia/dr4-crowded-fields) — ESA Cosmos documentation
- **Data:** [Gaia DR4 crowded_field_* tables & FITS images](https://gea.esac.esa.int/archive/) — TAP / DataLink
- **Image:** [Comparison of Sagittarius I cutout between Gaia DR4 SIF crowded-field image and Euclid Q2 image.](https://www.cosmos.esa.int/documents/29201/25822744/SIFCrowdedFields_Comparison_Gaiasif_cutout_200.png/f9471d84-e979-d1d8-7fa6-60e1d601126c?t=1795905222683) — credit: ESA/Gaia/DPAC & ESA/Euclid/Euclid Consortium/NASA/Q2-2026 (A. Mints); CC BY-SA 3.0
- **Image:** [Rotation of Andromeda (M31) and Triangulum (M33) mapped from Gaia DR4 proper motions.](https://www.cosmos.esa.int/documents/29201/25823086/m31-size0.png/83850eed-3608-e65b-4c6f-2d7df028f7ce?t=1795894092334) — credit: ESA/Gaia/DPAC (Mark Taylor, Tineke Roegiers); CC BY-SA 3.0 IGO
- **Citations:**
  - Mints, A., Weingrill, K., Castañeda, J., Hernández, J. et al. (2026), Gaia Data Release 4: Crowded-field image analysis — [doi:10.1051/0004-6361/202663576](https://doi.org/10.1051/0004-6361/202663576) — [arXiv:2612.03488](https://arxiv.org/abs/2612.03488) *(verification: page-fetched)*
  - Gaia Collaboration, Jiménez-Arranz, Ó., Fouesneau, M., McMillan, P. J. et al. (2026), Gaia Data Release 4: From the Magellanic Clouds to M31 and M33 — [doi:10.1051/0004-6361/202662982](https://doi.org/10.1051/0004-6361/202662982) — [arXiv:2612.04025](https://arxiv.org/abs/2612.04025) *(verification: page-fetched)*
  - Gaia Collaboration, Recio-Blanco, A., Navarrete, C., Cruz Reyes, M. et al. (2026), Gaia Data Release 4: The parallax and 3D geometry of the Large Magellanic Cloud — [arXiv:2612.14073](https://arxiv.org/abs/2612.14073) *(verification: page-fetched)*

#### GAIA-011

**Gaia DR4 Solar System Objects — 436.5k Bodies, 314 Comets, 718 Binary Candidates & 87 Masses** — ESA / Gaia / DPAC · catalogue · 2026-12-02 · **regime-baseline**

Gaia DR4 expands Solar System Object coverage >2.7x over DR3 to 436,551 total bodies: 434,237 asteroids, 314 comets/fragments (13,474 observations; 123 Gaia-only comet orbits — first comet release), 38 planetary moons (incl. Europa, Ganymede, Callisto, Triton, Proteus, Nereid), and 4 asteroid moons. It supplies 60,542,356 CCD-transit epoch astrometry rows, 276,921 pure-Gaia orbits, 100,648 mean BP/RP reflectance spectra, 718 candidate binary asteroids from astrometric wobbles, 87 asteroid masses (plus Neptune's mass to ~1 part in 10^7 from satellite perturbations), and 55,510 spin/shape photometric inversions.

- **Key data:** total_ssos: 436,551 (vs 158,152 in DR3); asteroids: 434,237; comets: 314 (310 comets + 4 fragments; 123 Gaia-only orbits); moons: 38 planetary + 4 asteroid moons; sso_epoch_astrometry: 60,542,356 CCD transits (13 GB); sso_orbits: 276,921; reflectance_spectra: 100,648 (vs 60,518 in DR3); binary_asteroid_candidates: 718; asteroid_masses: 87; spin_shape_inversions: 55,510; neptune_mass_precision: ~1 part in 10^7
- **EMRF relevance:** Strengthens the Solar System ephemeris and mass baseline relevant to EMRF's Solar System regime (e.g., Ceres/asteroid perturber masses and Neptune mass). Dedicated DR4 planetary and solar light-bending papers are expected in 2027.
- **Regimes:** Solar System
- **Caveats:** Known issues: sso_observation.phase_angle is in radians instead of degrees (exception in DR4); asteroid (433) Eros is duplicated in sso_source (keep the row with n_observations = 329). Reflectance-spectra taxonomy paper is expected in 2027.
- **Data:** [Gaia DR4 Solar System Story](https://www.cosmos.esa.int/web/gaia/dr4-solar-system) — ESA Cosmos documentation
- **Data:** [Gaia DR4 sso_* Archive Tables](https://gea.esac.esa.int/archive/) — TAP / DataLink
- **Image:** [Asteroid family proper elements coloured by Gaia DR4 reflectance spectral classes.](https://www.cosmos.esa.int/documents/29201/25757515/AsteroidFamilies_proper_realistic_white_high_small.png/3dfac513-8653-c613-657d-49b63c05d4c0?t=1795865478824) — credit: ESA/Gaia/DPAC (Paolo Tanga); CC BY-SA 3.0 IGO
- **Citations:**
  - Gaia Collaboration, Tanga, P., Lainey, V., Liberato, L. et al. (2026), Gaia Data Release 4: Dynamical and physical properties of small bodies from epoch astrometry — [arXiv:2612.04628](https://arxiv.org/abs/2612.04628) *(verification: page-fetched)*
  - Gaia Collaboration, Spoto, F., Galinier, M., Galluccio, L. et al. (2026), Gaia Data Release 4: Asteroid families as seen by Gaia — [arXiv:2612.04578](https://arxiv.org/abs/2612.04578) *(verification: page-fetched)*
  - Cellino, A., Galluccio, L., Muinonen, K., Tanga, P. et al. (2026), Gaia Data Release 4: Physical properties of small Solar System bodies from G, BP, and RP photometry — [arXiv:2612.05482](https://arxiv.org/abs/2612.05482) *(verification: page-fetched)*

#### GAIA-012

**Gaia DR4 Catalogue Validation, Parallax Bias Recipe, Selection Function & Known Issues** — ESA / Gaia / DPAC · data_release · 2026-12-02 · **A-direct**

Gaia DR4 ships with transversal catalogue validation (arXiv:2612.02792), a pre-computed tentative_parallax_bias column (corrected parallax = parallax - tentative_parallax_bias; typically tens of uas, Lindegren et al. 2026 + Python covariance tool), the GaiaUnlimited-derived Survey Selection Toolkit, and a live Known Issues registry updated through 22 Dec 2026. Key caveats affecting gravity/dynamics analyses include: ~3M NSS binary sources missing parallax/PM/RUWE in gaia_source (updated 21 Dec 2026); 118,920 duplicate pairs separated by <120 mas in gaia_source; ~ -100 uas parallax biases on host-galaxy-dominated QSOs/galaxies; 296.5M sources with erroneous has_epoch_rv = true; epoch-photometry error renormalization needed; 16.2% (30% at FAP<1%) scan-law period excess in variables; and Gaia-BHOI-027 downgraded to unreliable/refuted (22 Dec 2026).

- **Key data:** parallax_bias_sign: corrected_parallax = parallax - tentative_parallax_bias (minus sign); missing_pm_plx_in_gaia_source: 2,995,624 JerkColour + 539,790 OrbitalPoorlyConstrained + 1,108 AstroSpectroSB2; duplicate_pairs_lt120mas: 118,920 in gaia_source; erroneous_has_epoch_rv_true: 296,460,293 sources fainter than G_RVS = 14; lia_spurious_or_inconsistent: 51,717 unmatched + 59,646 >3sigma mismatch out of 638,966 rvs_two_body_orbit rows; scan_law_variability_excess: 40.9M / 252.3M (16.2%; 30% for FAP < 1%); latest_known_issue_update: 2026-12-22
- **EMRF relevance:** Mandatory pre-analysis hygiene checklist before EMRF constructs any Gaia DR4 wide-binary, epoch-astrometry, or Milky Way sample — directly prevents the missing-parallax NSS bug, duplicate-pair contamination, unrenormalized errors, and unmodelled selection function.
- **Regimes:** Gaia wide binaries, Milky Way rotation curve, SLACS lensing
- **Caveats:** Living errata page; re-check before freezing any preregistered Gaia DR4 pipeline. Lindegren et al. (2026) DOI 10.1051/0004-6361/202661211 returned HTTP 403 from A&A publisher; details verified from the official ESA parallax-bias page.
- **Data:** [Gaia DR4 Known Issues Registry](https://www.cosmos.esa.int/web/gaia/dr4-known-issues) — HTML (live updates, ADQL workarounds & exclusion CSVs)
- **Data:** [Gaia DR4 Parallax Bias Correction Tool](https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction) — Python package & documentation
- **Data:** [Gaia DR4 Survey Selection Function Toolkit](https://www.cosmos.esa.int/web/gaia/dr4-survey-selection-function-toolkit) — Python package (GaiaUnlimited)
- **Citations:**
  - Fabricius, C., Babusiaux, C., Luri, X., Manteiga, M. et al. (2026), Gaia Data Release 4 Catalogue validation — [arXiv:2612.02792](https://arxiv.org/abs/2612.02792) *(verification: page-fetched)*
  - ESA Gaia DR4 Known Issues (updated 2026-12-22) — [link](https://www.cosmos.esa.int/web/gaia/dr4-known-issues) *(verification: page-fetched)*
  - Lindegren, L., Torra, F., Ramos-Lerate, M. et al. (2026), Gaia Data Release 4. A tentative recipe for the parallax bias versus magnitude, colour, and position, A&A — [doi:10.1051/0004-6361/202661211](https://doi.org/10.1051/0004-6361/202661211) — [link](https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction) *(verification: page-fetched)*

#### GAIA-013

**Gaia DR4 Astrometric Exoplanet & Brown-Dwarf Candidate Catalogue (150.8k Orbits)** — ESA / Gaia / DPAC · catalogue · 2026-12-09 · **catalogue-only**

The Gaia DR4 exoplanet astrometric pipeline processed 66 months of epoch astrometry to deliver 150,830 orbital solutions (including 1,088 two-Keplerian / unresolved triple solutions combining a Keplerian orbit with acceleration or a second Keplerian). Dedicated validation removes false positives such as 'twin binaries', yielding 1,016 Gaia astrometric exoplanet candidates (<30 M_Jup) and 2,092 brown-dwarf candidates, plus combined RV-constrained orbital tables and a cross-instrument exoplanet candidate catalogue.

- **Key data:** exoplanet_pipeline_orbits: 150,830 (incl. 1,088 two-Keplerian); astrometric_planet_candidates_lt30mjup: 1,016; brown_dwarf_candidates: 2,092
- **EMRF relevance:** Secondary relevance for validating sub-mas Kepler orbit fitting (fit_astrometry.py) on real low-amplitude signals; primary exoplanet science belongs to the Exoplanets domain.
- **Caveats:** ArXiv preprints submitted Dec 2026; candidates require RV/imaging confirmation where not already verified (see twin-binary false-positive discussion in arXiv:2612.06171).
- **Data:** [Gaia DR4 Exoplanet Candidate PV Tables](https://gea.esac.esa.int/archive/) — TAP (gaia_exoplanet_candidates, rv_combined_orbital_solutions)
- **Citations:**
  - Sahlmann, J., Delisle, J.-B., Holl, B., Ségransan, D. et al. (2026), Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery — [arXiv:2612.02820](https://arxiv.org/abs/2612.02820) *(verification: page-fetched)*
  - Gaia Collaboration, Ségransan, D., Delisle, J.-B., Sahlmann, J. et al. (2026), Gaia Data Release 4: Exploring the brown-dwarf desert and the architectures of multiple systems from stellar companions down to giant planets — [doi:10.1051/0004-6361/202663](https://doi.org/10.1051/0004-6361/202663) — [arXiv:2612.06171](https://arxiv.org/abs/2612.06171) *(verification: page-fetched)*
  - Gaia Collaboration, Sozzetti, A., Pinamonti, M., Abbas, U. et al. (2026), Gaia Data Release 4: The Exoplanet Candidate Catalogue — [arXiv:2612.15775](https://arxiv.org/abs/2612.15775) *(verification: page-fetched)*

#### GAIA-014

**Hernandez & Kroupa (2025) — Re-analysis of Cookson (2024) Wide-Binary Anomaly** — UNAM / University of Bonn · finding · 2025-01-31 · **A-direct**

Hernandez & Kroupa re-examine Cookson's (2024) claim that 1D RMS wide-binary relative velocities match Newtonian expectations, identifying a mean-total-mass mismatch: Cookson's Newtonian baseline assumed 2.0 M_sun whereas the observed sample's mean total mass is 1.56 M_sun. After correcting this mass normalization, the authors report that the binned velocity-separation scaling is inconsistent with Newtonian predictions at 3.3 sigma and aligns with Milgromian/MOND expectations.

- **Key data:** model_mass_mismatch: 2.0 M_sun assumed vs 1.56 M_sun sample mean; reported_deviation: 3.3 sigma inconsistency in velocity-separation slope
- **EMRF relevance:** Part of the live wide-binary dispute directly tracking EMRF's Gaia wide binaries regime; illustrates how mass-normalization assumptions swing results by several sigma.
- **Regimes:** Gaia wide binaries
- **Caveats:** Pro-MOND camp note (originally submitted Oct 2024, revised 31 Jan 2025); strongly contested by the 2026 Cookson/Banik/Pittordis framework and estimator-forensics analyses.
- **Citations:**
  - Hernandez, X. & Kroupa, P. (2025), A recent confirmation of the wide binary gravitational anomaly, MNRAS — [arXiv:2410.17178](https://arxiv.org/abs/2410.17178) *(verification: page-fetched)*

#### GAIA-015

**Chae (2025) — Bayesian 3D Orbit Modelling of 312 Gaia DR3 Wide Binaries** — Sejong University · finding · 2025-05-17 · **A-direct**

Chae extends wide-binary gravity testing from sky-projected 2D relative velocities to full Bayesian 3D orbit modelling incorporating radial velocities v_r for 312 Gaia DR3 wide binaries (168 < sigma_vr < 380 m/s) spanning 10^-11.0 to 10^-6.7 m s^-2. Measuring Gamma = log10(sqrt(G_eff / G_N)), Chae finds Newtonian agreement at high acceleration (Gamma = 0.000 +/- 0.011, N = 125 for 10^-7.9 to 10^-6.7 m s^-2), but reports a gravitational anomaly at low acceleration: Gamma = 0.085 +/- 0.040 (gamma_g = 1.48 +0.33/-0.23, N = 35) for g_N < 10^-9.5 m s^-2 and Gamma = 0.063 +/- 0.015 (gamma_g = 1.34 +0.10/-0.08, N = 111) for g_N < 10^-8.5 m s^-2.

- **Key data:** sample_size: 312 Gaia DR3 wide binaries (168 < sigma_vr < 380 m/s); high_accel_control: Gamma = 0.000 +/- 0.011 (N = 125, g_N ~ 10^-7.9 to 10^-6.7 m s^-2); mond_regime: Gamma = 0.085 +/- 0.040, gamma_g = 1.48 (+0.33/-0.23) (N = 35, g_N < 10^-9.5 m s^-2); transition_plus_mond: Gamma = 0.063 +/- 0.015, gamma_g = 1.34 (+0.10/-0.08) (N = 111)
- **EMRF relevance:** Direct methodological successor to the Zenodo 8270396 sample currently held by EMRF; illustrates Bayesian 3D likelihood framing while remaining vulnerable to the residual-triple and tail-outlier systematics highlighted by competing 2025-2026 studies.
- **Regimes:** Gaia wide binaries
- **Caveats:** Pro-anomaly result (v1 2025-02-13, v4 2025-05-17). Disputed by Saglia/Pasquini (2025, 2026), Cookson/Banik/Pittordis (2026), and Boufourou (2026) regarding hidden hierarchical triples and estimator sensitivity.
- **Data:** [Chae (2023) Gaia DR3 200 pc sample (EMRF baseline)](https://zenodo.org/records/8270396) — Zenodo dataset
- **Citations:**
  - Chae, K.-H. (2025), Low-Acceleration Gravitational Anomaly from Bayesian 3D Modeling of Wide Binary Orbits: Methodology and Results with Gaia Data Release 3 — [arXiv:2502.09373](https://arxiv.org/abs/2502.09373) *(verification: page-fetched)*

#### GAIA-016

**Saglia et al. (2025) — 3D Velocities of Wide Binaries from Gaia DR3 & HARPS** — MPE / ESO (HARPS & Gaia DR3) · finding · 2025-06-05 · **A-direct**

Saglia, Pasquini, Patat et al. combine Gaia DR3 astrometry with high-precision HARPS radial velocities (corrected for gravitational redshift and convective shift) to measure 3D separations and velocities of wide binaries. Of 44 observed pairs, 27% show multiplicity or unsuitability and are excluded, leaving 32 bona-fide wide binaries up to 14 kAU projected separation. Fitting Keplerian Newtonian orbits reproduces all but one system, finding no trend with separation or acceleration and concluding consistency with Newtonian dynamics.

- **Key data:** initial_pairs: 44 (HARPS + Gaia DR3); rejected_fraction: 27% (multiplicity / unsuitable); clean_sample: 32 bona-fide wide binaries (s <= 14 kAU); verdict: Consistent with Newtonian dynamics (31/32 fit bound orbits)
- **EMRF relevance:** Demonstrates quantitatively why EMRF flags pair-level contamination: even carefully selected pairs suffer a ~27% rejection rate once precision multi-epoch spectroscopy (HARPS) is applied.
- **Regimes:** Gaia wide binaries
- **Caveats:** Peer-reviewed (A&A 699, A151). Small sample (N=32) limits statistical power at the lowest accelerations, motivating the team's 2026 ESPRESSO and 64-system expansions.
- **Citations:**
  - Saglia, R., Pasquini, L., Patat, F., Ludwig, H.-G. et al. (2025), Testing gravity with wide binaries -- 3D velocities and distances of wide binaries from Gaia and HARPS, A&A 699, A151 — [doi:10.1051/0004-6361/202555115](https://doi.org/10.1051/0004-6361/202555115) — [arXiv:2506.05049](https://arxiv.org/abs/2506.05049) *(verification: page-fetched)*

#### GAIA-017

**Chae et al. (2026) — 36 High-Quality Wide Binaries with Accurate 3D Velocities** — Sejong University / UNAM / Korea Astronomy & Space Science Inst. · finding · 2026-12-09 · **A-direct**

Chae, Lee, Hernandez, Orlov et al. assemble 36 nearby (<150 pc) low-acceleration wide binaries with high-precision 3D velocities, multi-epoch RV monitoring, speckle interferometry, CMD/RUWE screening, and Hipparcos-Gaia PM consistency. They report Gamma = 0.102 (+0.028/-0.021) for g_N < 10^-9.1 m s^-2 (0.132 +0.035/-0.027 for <10^-9.5 m s^-2; gravity boost gamma = 1.60 +0.24/-0.14). Crucially, the authors explicitly note this strong anomaly is dominated by TWO pairs (HD 189739/HD 189760 and TYC 259-236-1/TYC 259-906-1) exceeding estimated Newtonian escape velocity; excluding those two drops the signal to Gamma = 0.042 (+0.027/-0.024) (<10^-9.1), 0.057 (+0.035/-0.031) (<10^-9.5), and 0.085 (+0.059/-0.045) (<10^-10.1) — within ~1.7-1.9 sigma of zero.

- **Key data:** sample_size: 36 wide binaries (<150 pc); full_sample_lt9p1: Gamma = 0.102 (+0.028/-0.021), gamma = 1.60 (+0.24/-0.14); excl_two_outliers_lt9p1: Gamma = 0.042 (+0.027/-0.024); excl_two_outliers_lt9p5: Gamma = 0.057 (+0.035/-0.031); excl_two_outliers_lt10p1: Gamma = 0.085 (+0.059/-0.045); outlier_pairs: HD 189739/189760 and TYC 259-236-1/906-1
- **EMRF relevance:** Most recent pro-anomaly paper (revised Dec 9, 2026) — and a textbook demonstration of why EMRF insists on outlier-robust likelihoods and preregistered vetting: just 2 of 36 pairs drive most of the reported significance.
- **Regimes:** Gaia wide binaries
- **Caveats:** ArXiv preprint (v1 2026-01-29, v5 2026-12-09). Excluding the 2 unbound-velocity pairs markedly weakens the Newtonian rejection; Pasquini et al. (2026, arXiv:2602.04661) show ultra-wide binaries can be dynamically perturbed/unbound even without hidden triples.
- **Citations:**
  - Chae, K.-H., Lee, B.-C., Hernandez, X., Orlov, V. G., Lim, D., Turnshek, D. A. (2026), Detection of Gravitational Anomaly at Low Acceleration from a Highest-quality Sample of 36 Wide Binaries with Accurate 3D Velocities — [arXiv:2601.21728](https://arxiv.org/abs/2601.21728) *(verification: page-fetched)*

#### GAIA-018

**Pasquini, Saglia et al. (2026) — ESPRESSO Ultra-Wide Binaries & 64-System Orbital Analysis** — ESO / MPE (VLT-ESPRESSO, HARPS, Gaia DR3) · finding · 2026-11-28 · **A-direct**

Two 2026 follow-ups by Pasquini, Saglia, Patat et al. sharpen the spectroscopic wide-binary test. First (arXiv:2602.04661), VLT-ESPRESSO archival spectra of 26 ultra-wide binaries (s > 13,000 AU) reject 14 systems (12 RV-variable unresolved triples, 1 faint Gaia companion, 1 young star); of the remaining 12, nine admit bound Newtonian orbits while three cannot be fit as bound even though repeated RVs largely rule out inner triples, pointing to possible tidal/encounter disruption. Second (arXiv:2610.28220, revised 28 Nov 2026), Monte Carlo Newtonian orbital analysis of 69 systems (44 prior + 25 twin M-dwarf pairs) yields bound orbits for 64 systems (5 rejected as young/disrupted). For the 27 low-acceleration systems (a_N < 10^-9 m s^-2), the velocity boost parameter is 0.93 < gamma < 1.03 (1 sigma), fully consistent with Newtonian gravity; parallax uncertainty on separation dominates the error budget.

- **Key data:** espresso_ultra_wide: 26 pairs (s > 13 kAU): 14 rejected (12 RV-variable triples), 9 bound, 3 possibly disrupted/unbound; mc_orbital_sample: 64 bound systems (37 high-a_N, 27 low-a_N < 10^-9 m s^-2; 5 excluded); low_accel_gamma_1sigma: 0.93 < gamma < 1.03; dominant_error: Parallax error on 3D separation
- **EMRF relevance:** Directly constrains both contamination channels affecting EMRF's Gaia wide binaries regime: ~46% unresolved-triple incidence in s > 13 kAU pairs and genuine perturbed/disrupting unbound pairs that mimic high-velocity MOND tails.
- **Regimes:** Gaia wide binaries
- **Caveats:** Both papers are 2026 arXiv preprints (v2 of 2610.28220 revised 2026-11-28). Gaia DR4 parallax improvements should directly reduce the separation-error limitation identified here.
- **Citations:**
  - Pasquini, L., Saglia, R., Patat, F., Berni, L., Bossini, D., Magrini, L. et al. (2026), Orbital Parameters for 64 Wide Binary Systems: no evidence for gravitational anomaly at low acceleration — [arXiv:2610.28220](https://arxiv.org/abs/2610.28220) *(verification: page-fetched)*
  - Pasquini, L., Saglia, R., Patat, F., Berni, L. et al. (2026), Wide binaries without viable bound Newtonian orbits — [arXiv:2602.04661](https://arxiv.org/abs/2602.04661) *(verification: page-fetched)*

#### GAIA-019

**Cookson, Banik, El-Badry, Sutherland, Penoyre & Pittordis (2026) — Wide-Binary Quality Framework** — Portsmouth / Caltech / QMUL / Cambridge · finding · 2026-02-27 · **A-direct**

This peer-reviewed MNRAS paper establishes a comprehensive best-practices checklist for the wide-binary gravity test using Gaia DR3 pairs within 130 pc and projected separations 1–30 kAU, mitigating unresolved close binaries, chance alignments, astrometric outliers, and projection biases. In their cleanest sample, the scaled relative-velocity distribution lacks the ~20% MOND enhancement and is consistent with Newtonian gravity across all separations from a0/10 to 200 a0, with Newtonian gravity favoured by up to 1,500x over MOND. A meta-analysis finds that claimed MOND signals systematically weaken as methodological rigour increases.

- **Key data:** distance_cut: < 130 pc (Gaia DR3); separation_range: 1–30 kAU (a0/10 to 200 a0); bayes_odds_favouring_newton: up to 1,500x over MOND in cleanest sample; key_product: Standardized WBT methodological checklist
- **EMRF relevance:** Peer-reviewed reference standard for EMRF's pair-level selection and contamination checklist ahead of migrating EMRF's wide-binary test from Gaia DR3 to DR4.
- **Regimes:** Gaia wide binaries
- **Caveats:** Peer-reviewed (MNRAS 547, stag342). Strongly represents the Newtonian side of the ongoing dispute with Chae and Hernandez; both camps agree that better triple suppression and Gaia DR4 epoch astrometry/RVs will tighten the verdict.
- **Citations:**
  - Cookson, S. A., Banik, I., El-Badry, K., Sutherland, W., Penoyre, Z., Pittordis, C. et al. (2026), A Quality Framework for Testing Gravity with Wide Binaries: No Evidence for MOND, MNRAS 547, issue 2, stag342 — [doi:10.1093/mnras/stag342](https://doi.org/10.1093/mnras/stag342) — [arXiv:2602.24035](https://arxiv.org/abs/2602.24035) *(verification: page-fetched)*

#### GAIA-020

**Boufourou (2026) — Wide-Binary Estimator Forensics & Pre-Registered Gaia DR4 Protocol** — Independent / Zenodo pre-registration · finding · 2026-08-25 · **A-direct**

To explain why Chae/Hernandez and Banik/Pittordis draw opposite conclusions from the same Gaia DR3 catalogue, Boufourou tests three estimator families against a generative population model (Keplerian binaries + hierarchical triples with photocentre & time-averaging effects, validated untuned against Pittordis et al. 2025). Even with a perfect eccentricity correction, a full-median estimator manufactures a spurious gravity boost gamma = 1.08–1.13 in purely Newtonian universes containing 20–30% residual triples, whereas tail-truncated and mixture-likelihood estimators recover <=1.04 and 1.00 (and all three recover >=1.26 when gamma = 1.4 is injected). On the 81,088-pair Chae (2024) sample, calibrated estimators yield gamma = 1.045 [1.025, 1.068] (2–30 kAU) and joint mixture fit gamma = 1.05 [1.04, 1.07] with f_trip = 0.15, rejecting gamma = 1.4 at ~16 sigma. A pre-registered Gaia DR4 protocol (where sigma_stat(gamma) < 0.005) is frozen on Zenodo.

- **Key data:** sample_tested: 81,088 pairs (Chae 2024 DR3 sample, 2–30 kAU); pseudo_signal_newtonian: gamma = 1.08–1.13 (full-median estimator, 20–30% triples); calibrated_tail_truncated: gamma = 1.045 [1.025, 1.068]; joint_mixture_fit: gamma = 1.05 [1.04, 1.07], f_trip = 0.15 (vs 0.17 independent); gamma_1p4_rejection: ~16 sigma; gaia_dr4_projected_stat_err: sigma_stat(gamma) < 0.005
- **EMRF relevance:** Almost an exact match for EMRF's methodology and stated wide-binary blocker ('justified likelihood'): directly diagnoses eccentricity-triple coupling in wide-binary estimators and sets a pre-registered Gaia DR4 protocol. Current balance of 2025–2026 literature: Newtonian/GR strongly favoured once triple-robust likelihoods and high-res RVs are applied, though Chae/Hernandez still report anomalies with smaller 3D/selected samples; NO Gaia DR4-data wide-binary test has been published yet as of 2026-12-25.
- **Regimes:** Gaia wide binaries
- **Caveats:** Single-author arXiv preprint (not yet peer-reviewed as of 2026-12-25). Note small residual ~1.045–1.05 excess above 1.00 could reflect subtle remaining systematics (e.g., tidal disruption or slight triple-model mismatch). Exact Zenodo record URL was not listed in the abstract page text.
- **Data:** [Pre-registered Gaia DR4 protocol (referenced as time-stamped on Zenodo in arXiv:2608.24556)](https://arxiv.org/abs/2608.24556) — arXiv preprint (Zenodo DOI not extracted in abstract)
- **Citations:**
  - Boufourou, H. (2026), Estimator forensics for the wide-binary gravity test: the eccentricity-triple coupling manufactures a pseudo-signal, and a pre-registered protocol for Gaia DR4 — [arXiv:2608.24556](https://arxiv.org/abs/2608.24556) *(verification: page-fetched)*

#### GAIA-021

**GRAVITY Collaboration (2026) — Discovery of S301, a Star Sensitive to the Spin of Sgr A*** — GRAVITY Collaboration (VLTI / ESO) · finding · 2026-07-14 · **A-helpful**

The GRAVITY Collaboration reports the discovery of S301, a faint (m_K = 19.3) main-sequence star orbiting Sgr A* (4.3 x 10^6 M_sun) on an 8.7-year, highly eccentric (e = 0.9825) orbit with pericentre r_p = 280 r_g (per companion paper arXiv:2607.24931), reaching a peak speed of 25,000 km/s. This places S301 inside the regime where order beta^3 = (v/c)^3 Kerr frame-dragging (Lense-Thirring) corrections become accessible to continued VLTI/GRAVITY+ near-infrared interferometry and future ELT spectroscopy. Its extreme eccentricity suggests Hills-mechanism tidal disruption capture of a binary.

- **Key data:** star: S301 (m_K = 19.3, main-sequence); period: 8.7 years; eccentricity: 0.9825; pericentre: 280 r_g (~140 r_s); peak_velocity: 25,000 km/s (~0.083 c); relativistic_order: beta^3 (Kerr spin / Lense-Thirring)
- **EMRF relevance:** Landmark new test particle for EMRF's Sgr A* S-stars regime — adds a second, much tighter relativistic orbit alongside S2, raising the bar for any future joint multi-star Sgr A* likelihood.
- **Regimes:** Sgr A* S-stars
- **Caveats:** ArXiv preprint submitted 2026-07-14 (search snippets mention Nature acceptance, though no final Nature DOI was listed on arXiv metadata when checked).
- **Citations:**
  - Abd El Dayem, K., Abuter, R., Aimar, N., Amaro-Seoane, P. et al. / GRAVITY Collaboration (2026), Discovery of a star sensitive to the spin of Sgr A* — [arXiv:2607.12664](https://arxiv.org/abs/2607.12664) *(verification: page-fetched)*

#### GAIA-022

**Piran, Amaro-Seoane et al. / GRAVITY (2026) — Separating Sgr A* Spin from Extended Mass via S301, S2, S55 & S38** — GRAVITY Collaboration (VLTI / ESO) · finding · 2026-10-24 · **A-helpful**

To disentangle S301's Lense-Thirring nodal precession from 'Newtonian confusion' caused by flattened/disk-like extended mass (stars, remnants, dark matter), the authors show analytically and numerically that secular Newtonian torque depends primarily on apocentre whereas Lense-Thirring depends on pericentre. Apocentre-matched reference stars — S2, S55, and S38 — experience comparable Newtonian torques while having ~30x weaker LT signals (for S2), enabling joint calibration and subtraction of the extended-mass background. Schwarzschild apsidal advance further rotates S301's pericentre against any fixed disk while LT stays fixed to the spin axis.

- **Key data:** target_star: S301 (r_p = 280 r_g, e = 0.9825); calibration_stars: S2, S55, S38 (apocentre-matched); lt_suppression_on_s2: ~30x smaller LT signal than S301
- **EMRF relevance:** Directly informs EMRF's Sgr A* S-stars regime ('missing joint likelihood'): establishes the exact multi-star joint-likelihood strategy needed to separate GR/Kerr effects from extended-mass/dark-matter distributions.
- **Regimes:** Sgr A* S-stars
- **Caveats:** Peer-reviewed in A&A 715, A316 (2026). Full 3D spin-vector recovery requires long-term accumulation of LT apsidal precession beyond near-term GRAVITY+ / ELT in-plane sensitivity.
- **Citations:**
  - Piran, T., Amaro-Seoane, P., Aytac, B., Bourdarot, G., Burkert, A., Calderon, D. et al. (2026), S301 and friends: Measuring the spin of Sgr A*, A&A 715, A316 — [doi:10.1051/0004-6361/202662189](https://doi.org/10.1051/0004-6361/202662189) — [arXiv:2607.24931](https://arxiv.org/abs/2607.24931) *(verification: page-fetched)*

#### GAIA-023

**GRAVITY Collaboration (Dec 2026) — 2PN Inverse Reconstruction of Sgr A*'s 3D Spin Vector from S301** — GRAVITY Collaboration · finding · 2026-12-16 · **regime-baseline**

Formulates an analytic inverse problem through second post-Newtonian (2PN) order to recover Sgr A*'s spin magnitude and 3D orientation from the three observer-frame spin-dependent secular rates (apsidal, nodal, and inclination variations) of a single orbit like S301. The mapping reduces to a single quartic equation for the spin projection onto the orbital angular momentum; even without radial velocities, magnitude and inclination are uniquely recoverable up to a pi ambiguity in spin longitude.

- **Key data:** pn_order: 2PN; observables: apsidal, nodal, and inclination secular variation rates; degeneracy_without_rv: pi ambiguity in spin longitude only
- **EMRF relevance:** Theoretical formalism supporting future GRAVITY+ / ELT joint-likelihood fits in the Sgr A* S-stars regime.
- **Regimes:** Sgr A* S-stars
- **Caveats:** Very recent preprint (2026-12-16), theoretical framework awaiting multi-year S301 astrometric/RV baseline.
- **Citations:**
  - GRAVITY Collaboration, Silva, R. P., Abd El Dayem, K., Aimar, N. et al. (2026), Which way does Sgr A* spin? A dynamical route through S301 — [arXiv:2612.26763](https://arxiv.org/abs/2612.26763) *(verification: page-fetched)*

#### GAIA-024

**Tomaselli & Caputo (2025) — Constraints on Extended Mass & Boson Clouds Around Sgr A* from S2** — IAS / CERN (using GRAVITY S2 data) · constraint · 2025-09-03 · **A-helpful**

Computes apsidal precession induced by extended matter distributions around Sgr A* using Lagrange's equations and compares with GRAVITY's measured S2 precession, reproducing and extending GRAVITY's upper bounds on extended mass (stellar cusps, dark-matter spikes, and ultralight boson clouds). Pushes boson-cloud exclusion bounds to larger gravitational coupling alpha and to the second-fastest superradiant mode, while showing that ~1% Sgr A*-mass environments cause orbital decay via dynamical friction within a few Myr (masked by replenishment).

- **Key data:** primary_tracer: S2 (GRAVITY precession measurement); dynamical_friction_scale: env mass ~1% M_SgrA* -> decay in a few Myr; boson_cloud_extension: larger alpha and second-fastest superradiant mode
- **EMRF relevance:** Quantifies extended-mass and dark-matter-spike/boson-cloud degeneracy in S2 precession, directly relevant to building a physically complete Sgr A* S-stars likelihood.
- **Regimes:** Sgr A* S-stars
- **Caveats:** ArXiv preprint (2025-09-03); S2 remains the cleanest single-star constraint pending longer baselines on tighter S-stars such as S301.
- **Citations:**
  - Tomaselli, G. M. & Caputo, A. (2025), Probing dense environments around Sgr A* with S-stars dynamics — [arXiv:2509.03568](https://arxiv.org/abs/2509.03568) *(verification: page-fetched)*

#### GAIA-025

**Monari (Dec 2026) — Milky Way Circular Velocity Curve from 1,893 Classical Cepheids in Gaia DR4** — Observatoire Astronomique de Strasbourg (Gaia DR4 + WISE) · finding · 2026-12-18 · **A-direct**

One of the earliest post-DR4 Milky Way dynamics results (submitted 16 days after DR4 launch): combines mid-IR WISE distances with Gaia DR4 astrometry and line-of-sight velocities for 1,893 classical Cepheids, fitted with a Shu distribution function including rotating bar and spiral-arm backward orbit integrations. With GRAVITY/Sgr A* priors, local circular speed is v_c(R_0) = 230.8 (+1.2/-1.0) km/s. The curve rises by 8.0 +/- 1.1 km/s from 10.5 to 13 kpc, falls by 14.6 (+2.8/-2.9) km/s from 13 to 19 kpc, and stays high at v_c(22 kpc) = 222.5 (+4.8/-5.1) km/s — challenging recent giant-star claims of a steep Keplerian decline beyond 19 kpc.

- **Key data:** sample: 1,893 classical Cepheids (Gaia DR4 + WISE); v_c_R0: 230.8 (+1.2/-1.0) km/s; rise_10p5_to_13kpc: +8.0 +/- 1.1 km/s; fall_13_to_19kpc: -14.6 (+2.8/-2.9) km/s; v_c_22kpc: 222.5 (+4.8/-5.1) km/s
- **EMRF relevance:** First Gaia DR4 Milky Way rotation-curve measurement — directly informs EMRF's Milky Way rotation-curve / RAR / dark-matter halo tests and mitigates tension caused by DR3 giant-star Keplerian-decline claims.
- **Regimes:** Milky Way rotation curve
- **Caveats:** Very fresh single-author preprint (2026-12-18); small Cepheid count beyond 20 kpc limits slope precision at the outermost radii.
- **Citations:**
  - Monari, G. (2026), The Milky Way circular velocity curve traced by classical Cepheids in Gaia DR4 — [arXiv:2612.31334](https://arxiv.org/abs/2612.31334) *(verification: page-fetched)*

#### GAIA-026

**DESI DR2 (Nov 2026) — Milky Way Total Mass from 10,036 Outer-Halo Stars (RRL + BHB)** — DESI Collaboration + Gaia DR3 · finding · 2026-11-03 · **A-helpful**

DESI DR2 Results III measures the Milky Way mass across ~10–95 kpc using the largest 6D phase-space halo-star sample to date: 10,036 RR Lyrae and BHB stars combining DESI DR2 RVs with Gaia DR3 astrometry. Four independent dynamical modelling methods are calibrated against realistic cosmological mock surveys (AuriDESI) to correct methodological and disequilibrium biases and combine residual correlations. The joint estimate gives M(<80 kpc) = 6.36 (+0.53/-0.48) x 10^11 M_sun and virial mass M_200c = 1.19 (+0.14/-0.12) x 10^12 M_sun (~10–12% precision). Companion papers report empirical DF (emPDF) + satellite constraints log M_200c = 12.12 +/- 0.05 (Zhou et al.) and GME power-law estimates M_200 = 1.12 (+0.14/-0.12) x 10^12 (BHBs) vs 0.89 (+0.11/-0.10) x 10^12 M_sun (RRLs) (Medina et al.).

- **Key data:** sample: 10,036 RRL & BHB stars (10–95 kpc); M_lt_80kpc: 6.36 (+0.53/-0.48) x 10^11 M_sun; M_200c_joint: 1.19 (+0.14/-0.12) x 10^12 M_sun; empdf_plus_satellites: log10(M_200c/M_sun) = 12.12 +/- 0.05, log10(c_200c) = 1.16 (+0.05/-0.03); gme_bhb_vs_rrl_m200: 1.12 (+0.14/-0.12) vs 0.89 (+0.11/-0.10) x 10^12 M_sun
- **EMRF relevance:** Gold-standard 2026 post-10/12 constraint on the Milky Way's outer dark-matter halo mass (10–95 kpc), anchoring the outer boundary condition for Galactic rotation-curve and gravitational-potential comparisons.
- **Regimes:** Milky Way rotation curve
- **Caveats:** ArXiv preprints submitted 2026-11-03 (after the repo's 2026-10-12 review). Systematic offset between BHB and RRL tracers (~20%) persists within individual methods; awaits Gaia DR4 proper-motion updates.
- **Citations:**
  - DESI Collaboration, Aganze, C., Aguilar, J., Ahlen, S. et al. (2026), DESI DR2 Results III: The Mass of the Milky Way — [arXiv:2611.05518](https://arxiv.org/abs/2611.05518) *(verification: page-fetched)*
  - Zhou, Y., Han, J., Wang, W., Li, Z. et al. (2026), Constraining the Milky Way Mass profile with data driven distribution function using DESI DR2 halo stars — [arXiv:2611.05520](https://arxiv.org/abs/2611.05520) *(verification: page-fetched)*
  - Medina, G. E., Callingham, T. M., Valluri, M., Riley, A. H. et al. (2026), A distribution-function estimate of the Milky Way mass profile from outer halo stars in DESI DR2 — [arXiv:2611.05521](https://arxiv.org/abs/2611.05521) *(verification: page-fetched)*

#### GAIA-027

**Medina et al. (2025) — Milky Way Outer-Halo Mass from DESI DR1 (50–100 kpc)** — DESI Collaboration + Gaia DR3 · finding · 2025-08-26 · **regime-baseline**

Using hierarchical Bayesian inference on full 6D phase-space coordinates of 330 BHB stars and 110 RR Lyrae stars from DESI DR1 (~50–100 kpc), Medina et al. derive enclosed masses M(<100 kpc) = 0.57 (+0.08/-0.07) x 10^12 M_sun (BHBs) and 0.55 (+0.12/-0.10) x 10^12 M_sun (RRLs), extrapolating to M_200 = 0.85 (+0.16/-0.14) and 0.78 (+0.19/-0.15) x 10^12 M_sun respectively. Validations on AuriDESI mock halos confirm accuracy across 50–200 kpc and warn of up to ~20% underestimation if inner-Galaxy stars are included.

- **Key data:** sample: 330 BHBs + 110 RRLs (50–100 kpc); M_lt_100kpc: 0.57 (+0.08/-0.07) x 10^12 M_sun (BHB); 0.55 (+0.12/-0.10) x 10^12 M_sun (RRL); M_200: 0.85 (+0.16/-0.14) x 10^12 M_sun (BHB); 0.78 (+0.19/-0.15) x 10^12 M_sun (RRL)
- **EMRF relevance:** Baseline superseded in sample size by DESI DR2 (Nov 2026); illustrates the sensitivity of M_200 extrapolation to tracer radius and sample size.
- **Regimes:** Milky Way rotation curve
- **Caveats:** ArXiv preprint; superseded by DESI DR2 10,036-star analysis (arXiv:2611.05518, 2611.05521) which shifted joint M_200c upward to 1.19 x 10^12 M_sun.
- **Citations:**
  - Medina, G. E., Li, T. S., Eadie, G. M., Riley, A. H., Valluri, M., Rehemtulla, N. et al. (2025), The mass of the Milky Way from outer halo stars measured by DESI DR1 — [arXiv:2508.19351](https://arxiv.org/abs/2508.19351) *(verification: page-fetched)*

#### GAIA-028

**Wu et al. (2025) — Continuous Milky Way Escape Velocity Curve to ~50 kpc (LAMOST + Gaia DR3)** — NAOC (LAMOST DR8 + Gaia DR3) · finding · 2025-10-21 · **regime-baseline**

Combines high-velocity K giants from LAMOST DR8 and Gaia DR3 (full 6D phase space, chemically/kinematically selected isotropic halo) to measure a continuous escape-velocity curve out to Galactocentric radius ~50 kpc. At the Solar position, v_esc(R_sun) = 523.74 (+12.83/-13.47) km/s. Combined with local circular speed under an NFW halo assumption, this yields M_200,total = 0.90 (+0.06/-0.07) x 10^12 M_sun and concentration c_200 = 13.47 (+1.85/-1.70).

- **Key data:** radial_coverage: solar neighbourhood to ~50 kpc; v_esc_solar: 523.74 (+12.83/-13.47) km/s; M_200_total: 0.90 (+0.06/-0.07) x 10^12 M_sun; concentration_c200: 13.47 (+1.85/-1.70)
- **EMRF relevance:** Complements rotation-curve and outer-halo Jeans/DF masses with an independent escape-velocity-curve constraint (sensitive to the high-velocity tail rather than mean moments).
- **Regimes:** Milky Way rotation curve
- **Caveats:** Published in ApJ (DOI 10.3847/1538-4357/adf2a4). Lower M_200 than DESI DR2 joint value (1.19 x 10^12 M_sun); assumes an uncontracted NFW profile and isotropic tail exponent.
- **Citations:**
  - Wu, Y., Li, H., Huang, Y., Xue, X.-X., Zhao, G. (2025), Milky Way Mass Through Escape Velocity Curve from LAMOST K Giants, ApJ — [doi:10.3847/1538-4357/adf2a4](https://doi.org/10.3847/1538-4357/adf2a4) — [arXiv:2510.18227](https://arxiv.org/abs/2510.18227) *(verification: page-fetched)*

#### GAIA-029

**Dado et al. (2026) — Baryonic Halo Contraction Explains Low Inner-Curve Milky Way Mass Estimates** — LJMU / Durham University (ARTEMIS simulations) · finding · 2026-03-13 · **A-helpful**

Using the ARTEMIS suite of Milky Way-mass cosmological hydrodynamical simulations, Dado et al. isolate systematic errors from fitting NFW, Einasto, and gNFW profiles to restricted inner radii (<=30 kpc) where baryon-induced halo contraction alters dark-matter density. Standard NFW fits underestimate true virial mass by a factor of ~2 on average (up to ~4 for some systems) and concentration by ~2x; Einasto and gNFW retain similar global biases despite good local fits. Explicitly contracted halo prescriptions remove the bias, as do tracers beyond >=50 kpc — reconciling low inner-rotation-curve mass claims with the canonical ~10^12 M_sun halo.

- **Key data:** nfw_inner_bias: ~2x average underestimate of M_200 (up to ~4x); bias_resolution_radius: tracers beyond >= 50 kpc; local_dm_density_precision: <= 5% (non-NFW profiles); irreducible_scatter: >= 0.1 dex (~25%) halo-to-halo scatter
- **EMRF relevance:** Critical systematic caution for interpreting Milky Way (and SPARC-like) rotation-curve fits inside <=30 kpc when extrapolating to global dark-matter halo mass vs baryonic-contraction physics.
- **Regimes:** Milky Way rotation curve, SPARC rotation curves
- **Caveats:** Peer-reviewed in MNRAS 552, stag1865 (2026). Simulation-based systematic study using idealized zero-error mock profiles.
- **Citations:**
  - Dado, D., Brown, S. T., Fattahi, A., Font, A. S., McCarthy, I. G. (2026), Implications of a contracted dark matter halo for the Milky Way's inferred virial mass, MNRAS 552, stag1865 — [doi:10.1093/mnras/stag1865](https://doi.org/10.1093/mnras/stag1865) — [arXiv:2603.13516](https://arxiv.org/abs/2603.13516) *(verification: page-fetched)*

#### GAIA-030

**Hypervelocity Stars (2025) — LMC SMBH Origin of Half of Unbound HVSs & VLT/FORS2 Survey** — CfA / Caltech / ESO (Gaia DR3 + VLT/FORS2) · finding · 2025-03-06 · **regime-baseline**

Revisiting the 21 unbound B-type stars of the HVS Survey with Gaia DR3 proper motions and modern MW–LMC orbits, Han et al. (2025) show that half of the unbound hypervelocity stars trace back not to Sgr A* but to the Large Magellanic Cloud. Forward modelling reproduces the conspicuous clustering toward Leo (via a ~300 km/s boost from the LMC's orbital motion) and implies an LMC supermassive black hole of mass 10^(5.8 +0.2/-0.4) M_sun (~6 x 10^5 M_sun). Separately, Carballo-Bello et al. (2025, A&A 700, A172) identify 149 Gaia DR3 HVS candidates (P_esc > 50%), follow up 23 with VLT/FORS2 spectroscopy, and find nearly one-third may have an extra-Galactic origin.

- **Key data:** hvs_survey_unbound_sample: 21 B-type stars (half traced to LMC); inferred_lmc_smbh_mass: 10^(5.8 +0.2/-0.4) M_sun (~6 x 10^5 M_sun); lmc_orbital_boost: ~300 km/s; carballo_bello_candidates: 149 with P_esc > 50% (23 followed up with VLT/FORS2; ~1/3 possibly extra-Galactic)
- **EMRF relevance:** Important caveat when using hypervelocity stars as probes of the Milky Way's outer gravitational potential or Sgr A* Hills-mechanism rate: non-Galactic-Centre (LMC/extragalactic) origins contaminate high-speed tails.
- **Regimes:** Milky Way rotation curve, Sgr A* S-stars
- **Caveats:** Carballo-Bello et al. is peer-reviewed (A&A 700, A172). Han et al. arXiv:2502.00102v2 (2025-03-06); LMC SMBH remains inferred dynamically pending direct electromagnetic detection.
- **Citations:**
  - Han, J. J., El-Badry, K., Lucchini, S., Hernquist, L., Brown, W., Garavito-Camargo, N. (2025), Hypervelocity Stars Trace a Supermassive Black Hole in the Large Magellanic Cloud — [arXiv:2502.00102](https://arxiv.org/abs/2502.00102) *(verification: page-fetched)*
  - Carballo-Bello, J. A., Ramos, P., Corral-Santana, J. M., Navarrete, C., Antoja, T., Gran, F. (2025), Searching for new Hypervelocity Stars with Gaia DR3 and VLT/FORS2 Spectroscopy, A&A 700, A172 — [doi:10.1051/0004-6361/202554784](https://doi.org/10.1051/0004-6361/202554784) — [arXiv:2507.00150](https://arxiv.org/abs/2507.00150) *(verification: page-fetched)*

### 04. Cosmology observations and data releases

*Search notes:* Covered DESI DR1 public spectra & DR2 BAO/FS/bispectrum/neutrino-mass/MG/curvature/critiques; Type Ia SNe (DES-Dovekie, Supernovae Unite, Union3/UNITY1.5, Union3.1/UNITY1.8, ZTF SN Ia DR2); CMB (ACT DR6 spectra/lensing/foregrounds/extensions, SPT-3G D1 TT/TE/EE + lensing, Planck PR4/NPIPE CamSpec-NPIPE-lite & HiLLiPoP, Simons Observatory commissioning); H0 tension (SH0ES JWST, CCHP JWST, TDCOSMO 2025 & 2026 3%, GWTC-4.0/GWTC-5.0 standard sirens, Megamaser Manticore-Local); S8/weak lensing (KiDS-Legacy, DES Y6 3x2pt/cosmic shear/multi-probe, HSC-Y3 recalibrations & unified Stage III); survey releases (Euclid Q1 & DR1-Foundation, Rubin LSST DP1/survey-start/alerts/DP2, SPHEREx launch & DR1); and the cosmic dipole anomaly. All arXiv IDs verified by fetching https://arxiv.org/abs/<id> directly (avoiding export.arxiv.org 429s). All primary portal/GitHub/LAMBDA/DOI/ESA/IRSA/LSST URLs verified HTTP 200 except where noted. Gaps/unconfirmed: (1) full DESI DR2 spectroscopic archive at data.desi.lbl.gov/doc/releases/dr2/ returned HTTP 404 on 2026-12-25 (DR1 remains latest full spectra release); (2) no DESI DR3 / Year-5 cosmology results paper found as of 2026-12-25; (3) no public Simons Observatory CMB power-spectrum release yet (commissioning papers only); (4) Supernovae Unite and TDCOSMO 2026 public likelihood/table releases are pending journal acceptance; (5) Rubin LSST DP1/survey-start/alert-stream exact dates and Euclid DR1 Complete June 2027 date are search-result-seen (DP2 Jul 27 / Dec 15 2026 verified on dp2.lsst.io); (6) no search-engine redirect URLs used anywhere; all URLs are canonical primary links.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [COS-001](#cos-001) | DESI Data Release 1 (DR1) Public Spectroscopic Data Release | data_release | 2025-03-19 | regime-baseline |
| [COS-002](#cos-002) | DESI DR2 BAO Results I & II and Extended Dark Energy Analysis (w0-wa) | finding | 2025-03-18 | regime-baseline |
| [COS-003](#cos-003) | DESI DR2 BAO + DR1 Full-Shape Neutrino Mass Bounds and Oscillation Tension | constraint | 2025-03-18 | both-helpful |
| [COS-004](#cos-004) | DESI DR1 Full-Shape (Power Spectrum + LRG Bispectrum) Combined with DR2 BAO | finding | 2026-12-04 | regime-baseline |
| [COS-005](#cos-005) | DESI Full-Shape Modified Gravity (mu-Sigma) and Fifth-Force Range (<18 Mpc) Constraints | constraint | 2026-12-24 | both-helpful |
| [COS-006](#cos-006) | DESI DR2 Spatial Curvature Alternative, Frequentist Profile Likelihoods, and Redshift-Drift Critiques | finding | 2026-08-31 | regime-baseline |
| [COS-007](#cos-007) | Dovekie Open-Source Cross-Calibration & DES-Dovekie Recalibrated SN Ia Cosmology | data_release | 2026-03-27 | regime-baseline |
| [COS-008](#cos-008) | Supernovae Unite: Merging Pantheon+ and DES-SN5YR (2,884 SNe Ia) | catalogue | 2026-09-09 | regime-baseline |
| [COS-009](#cos-009) | Union3 + UNITY1.5: Peer-Reviewed ApJ Release and Public Repositories | data_release | 2025-06-20 | regime-baseline |
| [COS-010](#cos-010) | Union3.1 Host-Mass Revision & Banana Split (UNITY1.8 Two-Population SN Ia Model) | finding | 2026-10-06 | regime-baseline |
| [COS-011](#cos-011) | ZTF SN Ia DR2: Homogeneous Sample of 3,628 Nearby Type Ia Supernovae | catalogue | 2025-02 | catalogue-only |
| [COS-012](#cos-012) | ACT DR6 Power Spectra, Likelihoods, Foreground Validation, and LCDM Parameters | data_release | 2025-03-18 | regime-baseline |
| [COS-013](#cos-013) | ACT DR6 Constraints on Extended Cosmological Models | constraint | 2025-03-18 | both-helpful |
| [COS-014](#cos-014) | SPT-3G D1: Deepest CMB TT/TE/EE Power Spectra, candl Likelihood, and CMB_SPA | data_release | 2025-06-25 | regime-baseline |
| [COS-015](#cos-015) | SPT-3G D1 Quadratic-Estimator CMB Lensing Reconstruction and Cosmology | finding | 2026-08-31 | regime-baseline |
| [COS-016](#cos-016) | Planck PR4/NPIPE Likelihood Comparison, CamSpec-NPIPE-lite, and Python HiLLiPoP | data_release | 2026-01-22 | regime-baseline |
| [COS-017](#cos-017) | Simons Observatory Commissioning: MF SATs, 63,000-Detector LAT Readout, and TOD Transients | instrument_first_light | 2026-09-30 | catalogue-only |
| [COS-018](#cos-018) | SH0ES JWST Cycle 1+2 Cepheids: Background-Free NGC 3447 Test and H0 = 73.49 ± 0.93 | finding | 2025-09-01 | regime-baseline |
| [COS-019](#cos-019) | CCHP JWST + HST Status Report: TRGB H0 = 70.39 and JAGB H0 = 67.80 | finding | 2025-03-17 | regime-baseline |
| [COS-020](#cos-020) | TDCOSMO 2026 (and 2025): 3% Strong-Lensing Time-Delay H0 = 71.1 +2.4/-2.3 | finding | 2026-10-29 | regime-baseline |
| [COS-021](#cos-021) | GWTC-4.0 Official LVK Cosmology & GWTC-5.0 + TDCOSMO Distance-Sum-Rule H0 | finding | 2026-12-09 | both-helpful |
| [COS-022](#cos-022) | Reanalysis of the Megamaser Hubble Constant with Manticore-Local Peculiar Velocities | finding | 2026-09-15 | A-helpful |
| [COS-023](#cos-023) | KiDS-Legacy (DR5): Complete 1,347 deg^2 Cosmic Shear Resolves S8 Tension with Planck | data_release | 2025-10-21 | regime-baseline |
| [COS-024](#cos-024) | DES Year 6 (Y6): Final 3x2pt and Cosmic Shear Cosmological Constraints | data_release | 2026-11-23 | regime-baseline |
| [COS-025](#cos-025) | Full DES Y6 Multi-Probe Dynamical Dark Energy (SNe Ia + BAO + 3x2pt) | finding | 2026-06-02 | regime-baseline |
| [COS-026](#cos-026) | HSC-Y3 DESI Photo-z Recalibration, 3-Point Shear, Dynamical DE & Unified Stage III Reanalysis | finding | 2026-12-18 | both-helpful |
| [COS-027](#cos-027) | Euclid Quick Data Release 1 (Q1): 63.1 deg^2 Deep Fields (~30 Million Objects) | data_release | 2025-03-19 | catalogue-only |
| [COS-028](#cos-028) | Euclid DR1-Foundation: First Major Release (~1,900 deg^2, >900M Galaxies, ~15,000 Strong Lenses) | data_release | 2026-11-12 | A-helpful |
| [COS-029](#cos-029) | Vera C. Rubin Observatory Data Preview 1 (DP1) | data_release | 2025-06-30 | catalogue-only |
| [COS-030](#cos-030) | Rubin LSST 2026 Milestones: Alert Stream, Official Survey Start, and Full Data Preview 2 (DP2) | data_release | 2026-12-15 | catalogue-only |
| [COS-031](#cos-031) | SPHEREx Launch, First All-Sky Map (2025), and IRSA Data Release 1 (DR1, Nov 2026) | data_release | 2026-11 | catalogue-only |
| [COS-032](#cos-032) | Colloquium: The Cosmic Dipole Anomaly (>5-sigma Tension with CMB Kinematic Frame) | finding | 2025-09-06 | both-helpful |

#### COS-001

**DESI Data Release 1 (DR1) Public Spectroscopic Data Release** — DESI Collaboration (KPNO Mayall 4m) · data_release · 2025-03-19 · **regime-baseline**

Public release of DESI's first year of Main Survey spectroscopic observations (May 2021–June 2022) plus reprocessed Survey Validation data, totaling approximately 18.7 million spectra, redshift catalogs, and value-added catalogs (VACs). As of 2026-12-25, DR1 remains the latest full public spectroscopic release listed on data.desi.lbl.gov (data.desi.lbl.gov/doc/releases/dr2/ returns HTTP 404), whereas DR2 cosmology BAO likelihood products are released separately alongside the DR2 papers.

- **Key data:** total_spectra: ~18.7 million (search-result-seen; portal index verified HTTP 200); dr2_spectra_public_status: Not yet released at data.desi.lbl.gov/doc/releases/dr2/ (HTTP 404 checked 2026-12-25); release_portal: https://data.desi.lbl.gov/doc/releases/dr1/
- **EMRF relevance:** Canonical spectroscopic archive behind EMRF's existing DESI DR1 BAO baseline and a source for DR1 full-shape clustering and VAC products.
- **Regimes:** late-time expansion
- **Caveats:** Full DESI DR2 spectroscopic archive URL was not live as of 2026-12-25; do not confuse the March 2025 DR1 spectra drop with the simultaneous DR2 BAO cosmology papers.
- **Data:** [DESI DR1 Documentation & Release Portal](https://data.desi.lbl.gov/doc/releases/dr1/) — Web documentation, HTTP 200
- **Data:** [DESI DR1 Public Data Archive](https://data.desi.lbl.gov/public/dr1/) — FITS spectra, redshift catalogs, HTTP 200
- **Data:** [DESI DR1 Value-Added Catalogs](https://data.desi.lbl.gov/public/dr1/vac/) — FITS VACs, HTTP 200
- **Data:** [DESI Public Papers Supplementary Data](https://data.desi.lbl.gov/public/papers/) — Paper-linked chains & data vectors, HTTP 200
- **Citations:**
  - DESI Collaboration (2025), Data Release 1 Documentation, LBL DESI Data Portal — [link](https://data.desi.lbl.gov/doc/releases/dr1/) *(verification: page-fetched)*
  - DESI Collaboration (2024/2025), DESI 2024 VII: Cosmological Constraints from the Full-Shape Modeling of Clustering Measurements, JCAP 07 (2025) 028 — [doi:10.1088/1475-7516/2025/07/028](https://doi.org/10.1088/1475-7516/2025/07/028) — [arXiv:2411.12022](https://arxiv.org/abs/2411.12022) *(verification: page-fetched)*

#### COS-002

**DESI DR2 BAO Results I & II and Extended Dark Energy Analysis (w0-wa)** — DESI Collaboration · finding · 2025-03-18 · **regime-baseline**

DESI DR2 (three years of operation) reports BAO measurements from over 14 million galaxies and quasars plus Lyman-alpha forest measurements in over 820,000 quasar spectra and 1.2 million quasar positions (0.65% isotropic Ly-alpha BAO precision). In flat LCDM, DR2 BAO is in mild 2.3-sigma tension with CMB; in CPL w0-waCDM, the quadrant w0 > -1, wa < 0 is preferred over LCDM at 3.1-sigma for DESI BAO + CMB and 2.8–4.2-sigma when adding various SN Ia samples. Companion paper arXiv:2503.14743 confirms the trend with non-parametric reconstructions (binning, Gaussian Processes).

- **Key data:** galaxy_qso_sample: >14 million galaxies and quasars (0.1 < z < 4.2); lya_sample: >820,000 quasar spectra, >1.2 million quasars; 1.1% radial, 1.3% transverse, 0.65% isotropic precision; lcdm_tension_vs_cmb: 2.3 sigma; w0wa_preference_bao_cmb: 3.1 sigma (2.8–4.2 sigma with SNe Ia); cobaya_likelihood: bao.desi_dr2 via CobayaSampler/bao_data
- **EMRF relevance:** Upgrades EMRF's existing DESI DR2 base-LCDM summary entry to peer-reviewed PRD citations (Results I & II), extended DE companion paper, and pinnable `CobayaSampler/bao_data` likelihood URLs for `late-time expansion`.
- **Regimes:** late-time expansion
- **Caveats:** Peer-reviewed in PRD (v3 revised 2025-10-09). The high end (4.2-sigma) used the original DES-SN5YR sample; later DES-Dovekie recalibration reduced this to 3.2-sigma.
- **Data:** [CobayaSampler/bao_data (DESI DR2 BAO data vectors & covariance)](https://github.com/CobayaSampler/bao_data) — GitHub text/covmat, Cobaya `bao.desi_dr2`, HTTP 200
- **Data:** [Cobaya BAO Likelihood Documentation](https://cobaya.readthedocs.io/en/latest/likelihood_bao.html) — Docs, HTTP 200
- **Data:** [DESI Public Papers Archive](https://data.desi.lbl.gov/public/papers/) — Chains & supplementary files, HTTP 200
- **Citations:**
  - DESI Collaboration, Abdul-Karim, M. et al. (2025), DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints, Phys. Rev. D 112, 083515 — [doi:10.1103/tr6y-kpc6](https://doi.org/10.1103/tr6y-kpc6) — [arXiv:2503.14738](https://arxiv.org/abs/2503.14738) *(verification: page-fetched)*
  - DESI Collaboration, Abdul-Karim, M. et al. (2025), DESI DR2 Results I: Baryon Acoustic Oscillations from the Lyman Alpha Forest — [doi:10.1103/2wwn-xjm5](https://doi.org/10.1103/2wwn-xjm5) — [arXiv:2503.14739](https://arxiv.org/abs/2503.14739) *(verification: page-fetched)*
  - Lodha, K., Calderon, R., Matthewson, W. L. et al. (2025), Extended Dark Energy analysis using DESI DR2 BAO measurements — [arXiv:2503.14743](https://arxiv.org/abs/2503.14743) *(verification: page-fetched)*

#### COS-003

**DESI DR2 BAO + DR1 Full-Shape Neutrino Mass Bounds and Oscillation Tension** — DESI Collaboration · constraint · 2025-03-18 · **both-helpful**

Combining DESI DR2 BAO (0.1 < z < 4.2) with Planck and ACT CMB data under flat LCDM yields the tightest cosmological upper bound on the sum of neutrino masses to date: sum(m_nu) < 0.0642 eV (95% Bayesian, sigma = 0.020 eV) and N_eff = 3.23 +0.35/-0.34 (95%). Correcting for the physical boundary at zero mass gives a 95% Feldman-Cousins upper limit of sum(m_nu) < 0.053 eV, breaching the lower limit from neutrino oscillation experiments and motivating effective negative-mass diagnostics and dynamical dark energy checks.

- **Key data:** sum_m_nu_bayesian_95cl: <0.0642 eV (sigma = 0.020 eV, LCDM, 3 degenerate states); sum_m_nu_feldman_cousins_95cl: <0.053 eV; n_eff_95cl: 3.23 +0.35/-0.34; m_lightest_normal_ordering_95cl: <0.023 eV
- **EMRF relevance:** Constrains late-time matter/radiation clustering consistency in `late-time expansion` and `CMB` and bounds extra relativistic species N_eff relevant to any extra energy-exchange sector (Candidate B).
- **Regimes:** late-time expansion, CMB
- **Caveats:** Accepted for publication in Phys. Rev. D (v3 revised 2025-10-07). Tension with oscillation lower bound is strongly model-dependent and softens in w0-waCDM or non-flat cosmologies.
- **Data:** [DESI Public Papers Archive](https://data.desi.lbl.gov/public/papers/) — MCMC chains, HTTP 200
- **Citations:**
  - Elbers, W., Aviles, A., Noriega, H. E. et al. (2025), Constraints on Neutrino Physics from DESI DR2 BAO and DR1 Full Shape, accepted PRD — [arXiv:2503.14744](https://arxiv.org/abs/2503.14744) *(verification: page-fetched)*

#### COS-004

**DESI DR1 Full-Shape (Power Spectrum + LRG Bispectrum) Combined with DR2 BAO** — DESI Collaboration · finding · 2026-12-04 · **regime-baseline**

Two 2026 DESI papers combine DR1 full-shape clustering with DR2 BAO via ShapeFit compression (mitigating Bayesian prior-volume effects) and EZmock cross-covariances. Adding the LRG bispectrum (Forero-Sánchez et al., accepted JCAP, rev 2026-12-04) cuts sigma_8 and S_8 uncertainties by 24% and 22% respectively (sigma_8 = 0.868 ± 0.026, S_8 = 0.880 ± 0.028 in DESI-only LCDM), shifts the DESI-only neutrino mass posterior positive (0.26 ± 0.18 eV, <0.59 eV 95% CL), and weakens evidence for evolving dark energy relative to power-spectrum-only fits (2.8-sigma for DESI P+B+CMB; 1.6-sigma adding DES-Dovekie alone; 3.1-sigma full combination).

- **Key data:** desi_only_pb_sigma8: 0.868 ± 0.026 (24% error reduction vs P-only 0.822 ± 0.034); desi_only_pb_s8: 0.880 ± 0.028 (22% error reduction vs P-only 0.827 ± 0.036); desi_only_pb_mnu: 0.26 ± 0.18 eV (<0.59 eV 95% CL); w0wa_significance_pb: 2.8 sigma (DESI+CMB); 1.6 sigma (DESI+DES-Dovekie); 3.1 sigma (full); desi_dr1_fs_dr2_bao_p_only_lcdm: Omega_m = 0.3035 ± 0.0085, h = 0.6876 ± 0.0059, sigma_8 = 0.822 ± 0.034
- **EMRF relevance:** Major post-2026-10-12 update adding growth-of-structure (S_8, sigma_8) and bispectrum constraints on top of DESI DR2 BAO for `late-time expansion`.
- **Regimes:** late-time expansion
- **Caveats:** Accepted for JCAP (v3 revised 2026-12-04). Power-spectrum-only companion arXiv:2602.18761 is preprint. Note higher central S_8 in DESI-only P+B compared to weak-lensing surveys.
- **Data:** [DESI Public Papers Archive](https://data.desi.lbl.gov/public/papers/) — ShapeFit compression & chains, HTTP 200
- **Citations:**
  - Forero-Sánchez, D., Novell-Masot, S., Gil-Marín, H. et al. (2026), Cosmological constraints from the DESI DR1 Bispectrum Full-Shape and DR2 BAO, accepted JCAP — [arXiv:2606.23936](https://arxiv.org/abs/2606.23936) *(verification: page-fetched)*
  - Forero-Sánchez, D., Gil-Marín, H., Verde, L. et al. (2026), Cosmological constraints from a joint DESI DR1 Full-Shape and DR2 BAO — [arXiv:2602.18761](https://arxiv.org/abs/2602.18761) *(verification: page-fetched)*

#### COS-005

**DESI Full-Shape Modified Gravity (mu-Sigma) and Fifth-Force Range (<18 Mpc) Constraints** — DESI Collaboration · constraint · 2026-12-24 · **both-helpful**

DESI DR1 full-shape clustering tests deviations from GR on cosmological scales in two flagship papers. Ishak et al. (JCAP 09 (2025) 053) constrain the mu-Sigma modified-gravity parameterization using DESI(FS+BAO)+CMB+DESY3+DESY5-SN, obtaining mu_0 = 0.05 ± 0.22 and Sigma_0 = 0.008 ± 0.045 in flat LCDM (and mu_0 = -0.24 +0.32/-0.28, Sigma_0 = 0.006 ± 0.043 in w0-waCDM), consistent with GR, while showing the prior Planck PR3 Sigma_0 anomaly disappears with LoLLiPoP+HiLLiPoP. Gonzalez et al. (v2 revised 2026-12-24) constrain a scale-dependent Yukawa/Hu-Sawicki f(R) fifth force to log10\|f_R0\| < -4.59 (95%), bounding the modification scale to lambda < 18 Mpc (mediator mass m_phi > 3.6e-31 eV).

- **Key data:** mu_0_lcdm: 0.05 ± 0.22 (DESI FS+BAO+CMB+DESY3+DESY5-SN); 0.11 +0.44/-0.54 (DESI+BBN only); sigma_0_lcdm: 0.008 ± 0.045 (consistent with GR = 0); hu_sawicki_fR0_95cl: log10\|f_R0\| < -4.59; fifth_force_range_95cl: lambda < 18 Mpc (for 2*beta^2 = 1/3); m_phi > 3.6e-31 eV
- **EMRF relevance:** Direct GR consistency benchmark (mu_0, Sigma_0) for Candidate A's no-new-force curvature projection and cosmological-scale fifth-force mediator bound complementing Candidate B's scalar-mixing tests.
- **Regimes:** late-time expansion, CMB
- **Caveats:** Ishak et al. is peer-reviewed in JCAP (2025). Gonzalez et al. v2 (2026-12-24) matches the accepted version with screened galaxy simulation validation.
- **Data:** [DESI Public Papers Archive](https://data.desi.lbl.gov/public/papers/) — MCMC chains, HTTP 200
- **Citations:**
  - Ishak, M., Pan, J., Calderon, R. et al. (2025), Modified Gravity Constraints from the Full Shape Modeling of Clustering Measurements from DESI 2024, JCAP 09 (2025) 053 — [doi:10.1088/1475-7516/2025/09/053](https://doi.org/10.1088/1475-7516/2025/09/053) — [arXiv:2411.12026](https://arxiv.org/abs/2411.12026) *(verification: page-fetched)*
  - Gonzalez, D., Niz, G., Aviles, A. et al. (2026), Testing General Relativity: Constraining the Range of a Fifth Force Below 18 Mpc with DESI — [arXiv:2604.26915](https://arxiv.org/abs/2604.26915) *(verification: page-fetched)*

#### COS-006

**DESI DR2 Spatial Curvature Alternative, Frequentist Profile Likelihoods, and Redshift-Drift Critiques** — Independent analyses & DESI Collaboration (Morawetz et al.) · finding · 2026-08-31 · **regime-baseline**

Key checks and alternatives to the DESI DR2 evolving-dark-energy interpretation. Chen & Zaldarriaga (JCAP 2025) show a small negative spatial curvature (R_k = 21 H_0^-1 at 2-sigma from DESI DR2+CMB) can relieve the DESI-CMB LCDM tension while relaxing sum(m_nu) < 0.10 eV (95% CL). Morawetz et al. (JCAP 08 (2026) 001) apply frequentist profile likelihoods to DESI DR1 FS+BAO, finding shifted w0-wa intervals relative to Bayesian posteriors unless SNe Ia are included. Ó Colgáin & Sheikh-Jabbari (2026-08) combine DESI DR2 Ly-alpha FS (z_eff = 2.33) with DR1 FS bins, finding a tentative linear drift d(Omega_m)/dz = 0.022 ± 0.012 (1.8-sigma, statistically indistinguishable from constant Omega_m by AIC/Bayes evidence).

- **Key data:** curvature_radius_chen_zaldarriaga: R_k = 21 H_0^-1 (~2 sigma, negative spatial curvature); neutrino_bound_with_curvature: sum(m_nu) < 0.10 eV (95% CL); tomographic_omega_m_slope: 0.022 ± 0.012 (1.8 sigma from constant)
- **EMRF relevance:** Documents methodological caveats (spatial curvature degeneracy, prior-volume effects, tomographic consistency) essential before over-interpreting w0-wa in EMRF's `late-time expansion` regime.
- **Regimes:** late-time expansion, CMB
- **Caveats:** Mix of peer-reviewed JCAP papers (Chen & Zaldarriaga 2025; Morawetz et al. 2026) and preprint (Ó Colgáin & Sheikh-Jabbari 2026-08). Non-flat curvature and w0-wa remain difficult to separate without higher-z BAO.
- **Data:** [DESI Public Papers Archive](https://data.desi.lbl.gov/public/papers/) — Full-shape data vectors, HTTP 200
- **Citations:**
  - Chen, S.-F. & Zaldarriaga, M. (2025), It's All Ok: Curvature in Light of BAO from DESI DR2, accepted JCAP — [arXiv:2505.00659](https://arxiv.org/abs/2505.00659) *(verification: page-fetched)*
  - Morawetz, J., Zhang, H., Bonici, M. et al. (2026), Frequentist Cosmological Constraints from Full-Shape Clustering Measurements in DESI DR1, JCAP 08 (2026) 001 — [doi:10.1088/1475-7516/2026/08/001](https://doi.org/10.1088/1475-7516/2026/08/001) — [arXiv:2508.11811](https://arxiv.org/abs/2508.11811) *(verification: page-fetched)*
  - Ó Colgáin, E. & Sheikh-Jabbari, M. M. (2026), A Prediction for DESI Full-Shape: Increasing Tomographic Omega_m(z) Trend — [arXiv:2608.19883](https://arxiv.org/abs/2608.19883) *(verification: page-fetched)*

#### COS-007

**Dovekie Open-Source Cross-Calibration & DES-Dovekie Recalibrated SN Ia Cosmology** — DES Supernova Program / Popovic et al. · data_release · 2026-03-27 · **regime-baseline**

Popovic et al. introduce Dovekie, an open-source photometric cross-calibration framework using PS1, Gaia, and DA white dwarfs across 11 photometric systems (reducing Pantheon+ calibration systematics by ~1.5x to 0.016 in Flat-wCDM). Applying Dovekie, retrained SALT3, and a fixed Fitzpatrick99 host-color-law approximation to DES-SN5YR produces DES-Dovekie (~1,600 DES + ~200 low-z SNe Ia). Flat LCDM shifts by Delta(Omega_m) = -0.022 to Omega_m = 0.330 ± 0.015. Combining DES-Dovekie + CMB(Planck+ACT+SPT) + DESI DR2 gives w0 = -0.803 ± 0.054, wa = -0.72 ± 0.21 — reducing the tension with LCDM from 4.2-sigma (DES-SN5YR) to 3.2-sigma (Bayesian odds ~5:1, weak preference).

- **Key data:** sample_size: ~1,600 DES + ~200 low-z likely SNe Ia; flat_lcdm_omega_m: 0.330 ± 0.015 (Delta Omega_m = -0.022 vs original DES-SN5YR); flat_w0wa_with_cmb_desi_dr2: w0 = -0.803 ± 0.054, wa = -0.72 ± 0.21; lcdm_rejection_significance: 3.2 sigma (down from 4.2 sigma); Bayesian odds ~5:1; pantheon_plus_cal_sys_wcdm: 0.016 (1.5x improvement)
- **EMRF relevance:** Direct drop-in recalibrated replacement for EMRF's existing DES-SN5YR baseline in `late-time expansion`; materially lowers the w0-wa significance from 4.2-sigma to 3.2-sigma.
- **Regimes:** late-time expansion
- **Caveats:** Cosmology reanalysis accepted/published in MNRAS (2026), DOI 10.1093/mnras/stag632 (arXiv v3 revised 2026-03-27). Supersedes the 2024 DES-SN5YR calibration.
- **Data:** [bap37/Dovekie cross-calibration code](https://github.com/bap37/Dovekie) — GitHub Python repo, HTTP 200
- **Data:** [des-science/DES-SN5YR (includes DES-Dovekie products & likelihood)](https://github.com/des-science/DES-SN5YR) — GitHub data/likelihoods, HTTP 200
- **Data:** [DES-SN5YR Distances & Covmat directory](https://github.com/des-science/DES-SN5YR/tree/main/4_DISTANCES_COVMAT) — GitHub CSV/covmat, HTTP 200
- **Data:** [CobayaSampler/sn_data](https://github.com/CobayaSampler/sn_data) — GitHub Cobaya SN likelihood data, HTTP 200
- **Citations:**
  - Popovic, B., Shah, P., Kenworthy, W. D. et al. (2026), The Dark Energy Survey Supernova Program: A Reanalysis Of Cosmology Results And Evidence For Evolving Dark Energy With An Updated Type Ia Supernova Calibration, MNRAS (2026) — [doi:10.1093/mnras/stag632](https://doi.org/10.1093/mnras/stag632) — [arXiv:2511.07517](https://arxiv.org/abs/2511.07517) *(verification: page-fetched)*
  - Popovic, B., Kenworthy, W. D., Ginolin, M. et al. (2025), A Reassessment of the Pantheon+ and DES 5YR Calibration Uncertainties: Dovekie — [arXiv:2506.05471](https://arxiv.org/abs/2506.05471) *(verification: page-fetched)*

#### COS-008

**Supernovae Unite: Merging Pantheon+ and DES-SN5YR (2,884 SNe Ia)** — Supernovae Unite Collaboration (Camilleri, Lee, Davis et al.) · catalogue · 2026-09-09 · **regime-baseline**

Unite merges Pantheon+ and DES-SN5YR into the largest internally consistent SN Ia Hubble diagram to date (2,884 likely SNe Ia), harmonizing light-curve modeling, selection, bias corrections, and host-galaxy stellar masses (>98% remeasured). Unite alone gives flat-LCDM Omega_m = 0.310 +0.012/-0.011. Combined with CMB and DES+DESI BAO, flat w0-waCDM gives (Omega_m, w0, wa) = (0.305 ± 0.004, -0.861 +0.044/-0.042, -0.60 +0.17/-0.19) with Dark Energy FoM = 315 (~30% smaller w0-wa contour area than DES Y6+DESI DR2+CMB). Bayesian evidence shows only weak preference over LCDM, whereas frequentist MAP (ML) significance is 3.3-sigma (3.1-sigma). Companion paper Lee et al. identifies a redshift-dependent host-mass inconsistency in original Pantheon+.

- **Key data:** sample_size: 2,884 likely SNe Ia (>98% host masses remeasured); unite_only_omega_m: 0.310 +0.012/-0.011 (flat LCDM); joint_w0wa: Omega_m = 0.305 ± 0.004, w0 = -0.861 +0.044/-0.042, wa = -0.60 +0.17/-0.19; de_fom: 315 (~30% contour-area reduction vs arXiv:2605.27221); significance: Bayesian: weak preference; Frequentist: 3.3 sigma (MAP) / 3.1 sigma (ML)
- **EMRF relevance:** Candidate unified successor to EMRF's separate Pantheon+ and DES-SN5YR baselines once the public Hubble diagram and covariance are unlocked upon journal acceptance.
- **Regimes:** late-time expansion
- **Caveats:** Preprints (submitted to PASA and ApJ, v2 revised 2026-09-09). arXiv comments state full Hubble diagram, likelihood, and host-mass tables will be made public upon acceptance.
- **Data:** [ryancamo/Unite analysis code & likelihoods](https://github.com/ryancamo/Unite) — GitHub repo, HTTP 200 (public Hubble diagram pending acceptance)
- **Data:** [jasonlee17/SN-Unite_Host_Galaxy_Masses](https://github.com/jasonlee17/SN-Unite_Host_Galaxy_Masses) — GitHub repo, HTTP 200 (photometry/masses pending acceptance)
- **Citations:**
  - Camilleri, R., Lee, J., Davis, T. et al. (2026), Supernovae Unite: Combining Pantheon+ and DES-SN5YR, submitted to PASA — [arXiv:2609.05053](https://arxiv.org/abs/2609.05053) *(verification: page-fetched)*
  - Lee, J., Camilleri, R., Davis, T. M. et al. (2026), Supernovae Unite: Host-Galaxy Mass Measurements of Type Ia Supernovae and Their Impact on Cosmology, submitted to ApJ — [arXiv:2609.05321](https://arxiv.org/abs/2609.05321) *(verification: page-fetched)*

#### COS-009

**Union3 + UNITY1.5: Peer-Reviewed ApJ Release and Public Repositories** — Supernova Cosmology Project / Rubin et al. · data_release · 2025-06-20 · **regime-baseline**

The Union3 compilation (2,087 cosmologically useful SNe Ia from 24 datasets, standardized with SALT3 and the UNITY1.5 Bayesian hierarchical framework) reached ApJ acceptance/publication in June 2025 (arXiv v4 revised 2025-06-20). Code, Stan models, and binned/compressed distance modulus posteriors are publicly hosted on GitHub via rubind/union3, rubind/union3_release, and CobayaSampler/sn_data.

- **Key data:** sample_size: 2,087 SNe Ia from 24 datasets; framework: UNITY1.5 Bayesian hierarchical model + SALT3; status: ApJ accepted/published June 2025 (ApJ 986, 231 — search-result-seen)
- **EMRF relevance:** Fulfills EMRF's planned Union3/UNITY1.5 baseline with verified, pinnable GitHub data-product URLs and final peer-reviewed citation.
- **Regimes:** late-time expansion
- **Caveats:** Superseded in host-mass and population modeling by Union3.1 + UNITY1.8 (2026), but still widely used as the reference Union3 comparison baseline with DESI DR2.
- **Data:** [rubind/union3 (Union3/3.1/UNITY1.5-1.8 repo)](https://github.com/rubind/union3) — GitHub Python/Stan/data, HTTP 200
- **Data:** [rubind/union3_release](https://github.com/rubind/union3_release) — GitHub release products, HTTP 200
- **Data:** [CobayaSampler/sn_data](https://github.com/CobayaSampler/sn_data) — GitHub Cobaya SN likelihood data, HTTP 200
- **Citations:**
  - Rubin, D., Aldering, G., Betoule, M. et al. (2025), Union Through UNITY: Cosmology with 2,000 SNe Using a Unified Bayesian Framework, ApJ (accepted version v4 2025-06-20) — [arXiv:2311.12098](https://arxiv.org/abs/2311.12098) *(verification: page-fetched)*

#### COS-010

**Union3.1 Host-Mass Revision & Banana Split (UNITY1.8 Two-Population SN Ia Model)** — Supernova Cosmology Project (Hoyt, Rubin et al.) · finding · 2026-10-06 · **regime-baseline**

Two 2026 ApJ papers upgrade Union3. Hoyt et al. (ApJ 1012, 151, DOI 10.3847/1538-4357/aeb099) remeasure ~2,000 Union3 host galaxies homogeneously using DESI Legacy Imaging Surveys + Prospector (Union3.1), correcting overestimated z < 0.1 host masses and bringing low-z distance offsets with Pantheon+ from >0.03 mag down to 0.01 mag (SNe-only Omega_m = 0.344 +0.026/-0.025; w0 = -0.719 ± 0.084, wa = -0.95 +0.29/-0.26 at 3.4-sigma w/ DESI DR2+CMB). Rubin et al. (accepted ApJ, v2 2026-10-06) apply a two-population light-curve-shape/color model (UNITY1.8) to Union3.1, finding the unreddened host-mass step vanishes, SNe-only Omega_m = 0.334 +0.025/-0.024, and SNe+BAO+CMB w0 = -0.760 +0.084/-0.082, wa = -0.79 +0.28/-0.30 (~3-sigma).

- **Key data:** union3_1_lowz_offset_vs_pantheon_plus: Reduced from >0.03 mag to 0.01 mag; union3_1_lcdm_omega_m: 0.344 +0.026/-0.025 (SNe alone); union3_1_w0wa: w0 = -0.719 ± 0.084, wa = -0.95 +0.29/-0.26 (3.4 sigma w/ DESI DR2+CMB); unity1_8_lcdm_omega_m: 0.334 +0.025/-0.024 (SNe alone); unity1_8_w0wa: w0 = -0.760 +0.084/-0.082, wa = -0.79 +0.28/-0.30 (~3 sigma)
- **EMRF relevance:** State-of-the-art revision to EMRF's planned Union3 baseline, demonstrating how homogeneous host-mass SED fitting and bimodal SN Ia standardization shift w0-wa significance.
- **Regimes:** late-time expansion
- **Caveats:** Union3.1 published in ApJ 1012, 151 (2026); UNITY1.8 accepted in ApJ (v2 2026-10-06).
- **Data:** [rubind/union3 (hosts Union3/3.1/UNITY1.5-1.8)](https://github.com/rubind/union3) — GitHub repo, HTTP 200
- **Citations:**
  - Hoyt, T. J., Rubin, D., Aldering, G. et al. (2026), Union3.1: Reducing Systematics in Supernova Cosmology with Self-consistent Measurements of Host Galaxy Properties for 2000 Type Ia Supernovae, ApJ 1012, 151 — [doi:10.3847/1538-4357/aeb099](https://doi.org/10.3847/1538-4357/aeb099) — [arXiv:2601.19424](https://arxiv.org/abs/2601.19424) *(verification: page-fetched)*
  - Rubin, D., Hoyt, T., Aldering, G., Perlmutter, S. (2026), Banana Split: Improved Cosmological Constraints with Two Light-Curve-Shape and Color Populations Using Union3.1+UNITY1.8, accepted ApJ — [arXiv:2601.19854](https://arxiv.org/abs/2601.19854) *(verification: page-fetched)*

#### COS-011

**ZTF SN Ia DR2: Homogeneous Sample of 3,628 Nearby Type Ia Supernovae** — Zwicky Transient Facility (ZTF) Cosmology Working Group · catalogue · 2025-02 · **catalogue-only**

ZTF SN Ia DR2 (A&A Vol. 694 Special Issue, Feb 2025) releases 3,628 spectroscopically classified nearby (z < 0.3) Type Ia supernovae observed March 2018–December 2020, including 3,000 well-sampled events, 2,667 passing cosmology light-curve cuts, a nearly 1,000-SN volume-limited sample (z < 0.06), forced-photometry gri light curves, 5,138 spectra, and local/global host properties. Increases the low-z SN Ia anchor sample by an order of magnitude for standardization and population-diversity studies.

- **Key data:** total_sne_ia: 3,628 (z < 0.3); 2,667 passing cosmology LC quality cuts; volume_limited_sample: ~1,000 SNe Ia (z < 0.06); spectra: 5,138 spectra; photometry: Forced-photometry gri light curves
- **EMRF relevance:** Important low-redshift SN Ia standardization/systematics catalog; NOT yet usable directly as a Hubble-diagram input for EMRF's `late-time expansion` regime.
- **Regimes:** late-time expansion
- **Caveats:** Overview abstract explicitly warns that DR2 photometric accuracy is not yet suited for cosmological parameter inference (awaiting future DR2.5/DR3 photometric recalibration).
- **Data:** [ZTF SN Ia DR2 Portal](https://ztfcosmo.in2p3.fr/) — Web portal, HTTP 200
- **Data:** [ZwickyTransientFacility/ztfcosmo](https://github.com/ZwickyTransientFacility/ztfcosmo) — GitHub Python access tool, HTTP 200
- **Citations:**
  - Rigault, M., Smith, M., Goobar, A. et al. (2025), ZTF SN Ia DR2: Overview, A&A 694 Special Issue (Feb 2025) — [arXiv:2409.04346](https://arxiv.org/abs/2409.04346) *(verification: page-fetched)*

#### COS-012

**ACT DR6 Power Spectra, Likelihoods, Foreground Validation, and LCDM Parameters** — Atacama Cosmology Telescope (ACT) Collaboration · data_release · 2025-03-18 · **regime-baseline**

ACT DR6 delivers TT, TE, and EE CMB power spectra at 98, 150, and 220 GHz across 19,000 deg^2 of maps (10,000 deg^2 power-spectrum footprint) with polarization white noise 3x lower than Planck. Combining Planck + ACT (P-ACT) with ACT/Planck CMB lensing and DESI DR1 BAO gives H_0 = 68.22 ± 0.36 km/s/Mpc, Omega_b h^2 = 0.0226 ± 0.0001, Omega_c h^2 = 0.118 ± 0.001, n_s = 0.974 ± 0.003, and sigma_8 = 0.813 ± 0.005; adding DESI DR2 tightens H_0 = 68.43 ± 0.27 km/s/Mpc (1.6-sigma agreement between P-ACT and DESI DR2 in LCDM). No excess lensing anomaly or departure from spatial flatness is detected.

- **Key data:** sky_area: 19,000 deg^2 maps; 10,000 deg^2 power-spectrum analysis; frequencies: 98, 150, 220 GHz (polarization white noise 3x lower than Planck); p_act_lensing_desi_dr1: H_0 = 68.22 ± 0.36 km/s/Mpc, n_s = 0.974 ± 0.003, sigma_8 = 0.813 ± 0.005; p_act_lensing_desi_dr2: H_0 = 68.43 ± 0.27 km/s/Mpc (1.6 sigma P-ACT vs DESI DR2)
- **EMRF relevance:** Major upgrade to EMRF's `CMB` regime baseline beyond Planck 2018 alone, supplying public Cobaya likelihoods and P-ACT+DESI DR2 joint parameter constraints.
- **Regimes:** CMB, late-time expansion
- **Caveats:** Power spectra paper accepted in JCAP (v2 revised 2025-06-24). Foreground validation paper published in JCAP 10 (2025) 082; cosmic parameter shifts across foreground model variants are <0.5-sigma.
- **Data:** [NASA LAMBDA ACT/AdvACT Data Products (DR6 tarball)](https://lambda.gsfc.nasa.gov/product/act/actadv_prod_table.html) — LAMBDA downloads, HTTP 200
- **Data:** [ACTCollaboration/act_dr6_mflike](https://github.com/ACTCollaboration/act_dr6_mflike) — GitHub multi-freq Cobaya likelihood, HTTP 200
- **Data:** [ACTCollaboration/act_dr6_lenslike](https://github.com/ACTCollaboration/act_dr6_lenslike) — GitHub lensing likelihood, HTTP 200
- **Citations:**
  - Louis, T., La Posta, A., Atkins, Z. et al. (2025), The Atacama Cosmology Telescope: DR6 Power Spectra, Likelihoods and LambdaCDM Parameters, accepted JCAP — [arXiv:2503.14452](https://arxiv.org/abs/2503.14452) *(verification: page-fetched)*
  - Beringue, B., Surrao, K. M., Hill, J. C. et al. (2025), The Atacama Cosmology Telescope: DR6 Power Spectrum Foreground Model and Validation, JCAP 10 (2025) 082 — [doi:10.1088/1475-7516/2025/10/082](https://doi.org/10.1088/1475-7516/2025/10/082) — [arXiv:2506.06274](https://arxiv.org/abs/2506.06274) *(verification: page-fetched)*

#### COS-013

**ACT DR6 Constraints on Extended Cosmological Models** — Atacama Cosmology Telescope (ACT) Collaboration · constraint · 2025-03-18 · **both-helpful**

Companion ACT DR6 extended-model analysis (combining DR6 + Planck + ACT/Planck lensing + DESI Y1 BAO + Pantheon+) verifies primordial near-scale-invariance (running dn_s/dln(k) = 0.0062 ± 0.0052) and finds no evidence for new light relativistic species (N_eff = 2.86 ± 0.13; 2.89 ± 0.11 with BBN), self-interacting dark radiation (N_idr < 0.134), non-zero neutrino mass (sum(m_nu) < 0.082 eV 95% CL), early dark energy, varying fundamental constants, primordial magnetic fields, or modified recombination.

- **Key data:** n_eff: 2.86 ± 0.13 (2.89 ± 0.11 w/ BBN); n_idr_95cl: <0.134; sum_m_nu_95cl: <0.082 eV; running_dns_dlnk: 0.0062 ± 0.0052
- **EMRF relevance:** Bounds early-universe departures from standard cosmology (CMB regime) and dark-radiation / light-relic energy-exchange degrees of freedom (N_eff, N_idr) relevant to Candidate B.
- **Regimes:** CMB
- **Caveats:** Accepted in JCAP (v2 revised 2025-06-24).
- **Data:** [NASA LAMBDA ACT/AdvACT Data Products](https://lambda.gsfc.nasa.gov/product/act/actadv_prod_table.html) — LAMBDA chains & spectra, HTTP 200
- **Citations:**
  - Calabrese, E., Hill, J. C., Jense, H. T. et al. (2025), The Atacama Cosmology Telescope: DR6 Constraints on Extended Cosmological Models, accepted JCAP — [arXiv:2503.14454](https://arxiv.org/abs/2503.14454) *(verification: page-fetched)*

#### COS-014

**SPT-3G D1: Deepest CMB TT/TE/EE Power Spectra, candl Likelihood, and CMB_SPA** — South Pole Telescope (SPT-3G) Collaboration · data_release · 2025-06-25 · **regime-baseline**

SPT-3G D1 uses 2019–2020 observations of the 1,500 deg^2 (4% sky) SPT-3G Main field — the deepest CMB TT/TE/EE maps to date, with the most precise lensed EE (ell = 1800–4000) and TE (ell = 2200–4000) spectra. SPT-3G alone yields H_0 = 66.66 ± 0.60 km/s/Mpc (6.2-sigma from SH0ES). For the first time, combined ground-based CMB data (SPT+ACT) reach Planck's constraining power on some parameters. The three-experiment combination CMB_SPA (Planck + ACT DR6 + SPT-3G D1) delivers the tightest CMB constraints yet: H_0 = 67.19 ± 0.38 km/s/Mpc and sigma_8 = 0.8137 ± 0.0037 (2.8-sigma difference vs DESI BAO in LCDM). Likelihood is distributed in the differentiable JAX framework `candl`.

- **Key data:** sky_area: 1,500 deg^2 (4% sky), 2019–2020 Main field; spt3g_alone_h0: 66.66 ± 0.60 km/s/Mpc (6.2 sigma vs SH0ES); cmb_spa_h0: 67.19 ± 0.38 km/s/Mpc; cmb_spa_sigma8: 0.8137 ± 0.0037; cmb_vs_desi_bao_tension: 2.8 sigma in LCDM
- **EMRF relevance:** Upgrades EMRF's `CMB` baseline to the 2025–2026 CMB_SPA standard (Planck + ACT DR6 + SPT-3G D1) with modern differentiable Python/JAX likelihoods.
- **Regimes:** CMB, late-time expansion
- **Caveats:** Published in Phys. Rev. D (v2 revised 2026-04-01, DOI 10.1103/7wt3-9v2y).
- **Data:** [NASA LAMBDA SPT-3G Data Products](https://lambda.gsfc.nasa.gov/product/spt/spt3g_prod_table.html) — LAMBDA bandpowers/chains, HTTP 200
- **Data:** [SouthPoleTelescope/spt_candl_data](https://github.com/SouthPoleTelescope/spt_candl_data) — GitHub full & lite likelihoods, HTTP 200
- **Data:** [Lbalkenhol/candl (JAX differentiable likelihood)](https://github.com/Lbalkenhol/candl) — GitHub Python/JAX package, HTTP 200
- **Citations:**
  - Camphuis, E., Quan, W., Balkenhol, L. et al. (2025/2026), SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G Main field, Phys. Rev. D — [doi:10.1103/7wt3-9v2y](https://doi.org/10.1103/7wt3-9v2y) — [arXiv:2506.20707](https://arxiv.org/abs/2506.20707) *(verification: page-fetched)*

#### COS-015

**SPT-3G D1 Quadratic-Estimator CMB Lensing Reconstruction and Cosmology** — South Pole Telescope (SPT-3G) Collaboration · finding · 2026-08-31 · **regime-baseline**

Reconstructs the CMB lensing potential over the 1,500 deg^2 SPT-3G D1 Main field using a joint T/E/B quadratic estimator, achieving the highest signal-to-noise per mode reported to date (polarization-dominated for L <= 600). Measures lensing amplitude consistent with unity at 2% precision relative to CMB_SPA LCDM. Reports sigma_8 Omega_m^0.25 = 0.6046 ± 0.0096 (SPT-3G alone) and 0.6020 ± 0.0084 (combined with ACT DR6 + Planck PR4 lensing). Combining with CMB_SPA + DESI DR2 BAO gives sum(m_nu) < 0.072 eV (95% CL).

- **Key data:** sky_area: 1,500 deg^2 SPT-3G Main field; lensing_amplitude_precision: 2% relative to CMB_SPA LCDM (consistent with unity); growth_spt3g_alone: sigma_8 Omega_m^0.25 = 0.6046 ± 0.0096; growth_joint_cmb_lensing: sigma_8 Omega_m^0.25 = 0.6020 ± 0.0084 (+ACT DR6 + Planck PR4); sum_m_nu_95cl: <0.072 eV (w/ CMB_SPA + DESI DR2)
- **EMRF relevance:** Completes the 2026 CMB lensing triad (Planck PR4 + ACT DR6 + SPT-3G D1) anchoring growth-of-structure consistency in EMRF's `CMB` regime.
- **Regimes:** CMB, late-time expansion
- **Caveats:** Preprint submitted 2026-08-31 (75 pages, 37 figures).
- **Data:** [NASA LAMBDA SPT-3G Data Products](https://lambda.gsfc.nasa.gov/product/spt/spt3g_prod_table.html) — LAMBDA archive, HTTP 200
- **Citations:**
  - Omori, Y., Wu, W. L. K., Nakato, Y. et al. (2026), SPT-3G D1: Quadratic-Estimator CMB Lensing Reconstruction and Cosmology — [arXiv:2608.31136](https://arxiv.org/abs/2608.31136) *(verification: page-fetched)*

#### COS-016

**Planck PR4/NPIPE Likelihood Comparison, CamSpec-NPIPE-lite, and Python HiLLiPoP** — Jense et al. / Planck-NPIPE Community · data_release · 2026-01-22 · **regime-baseline**

Compares cosmological constraints across Planck PR3 and PR4 (NPIPE) maps and likelihoods (CamSpec, HiLLiPoP, LoLLiPoP), confirming that extended-model constraints combined with ground-based CMB data (ACT/SPT) are insensitive to the choice of Planck map/likelihood. Releases a nuisance-marginalized dataset and `CamSpec-NPIPE-lite` likelihood, demonstrating that PR4 gains come from polarization at all scales and temperature at ell > 1500. Paired with the Cobaya-native Python `planck-npipe/hillipop` package, modern Planck PR4 analyses avoid legacy Fortran `clik` dependencies.

- **Key data:** release: CamSpec-NPIPE-lite nuisance-marginalized likelihood + HiLLiPoP Cobaya Python package; pr4_gain_origin: Polarization across all scales + temperature at ell > 1500
- **EMRF relevance:** Upgrades EMRF's planned Planck 2018 (PR3) likelihood directly to lower-noise PR4/NPIPE Python-native likelihoods compatible with ACT DR6 and SPT-3G D1.
- **Regimes:** CMB
- **Caveats:** DOI 10.1103/ff9j-skyj (PRD; arXiv v2 revised 2026-01-22). Full foreground marginalization matters when truncating multipole ranges.
- **Data:** [planck-npipe/hillipop (Cobaya Python PR4 high-ell likelihood)](https://github.com/planck-npipe/hillipop) — GitHub Python/Cobaya, HTTP 200
- **Data:** [Cobaya Planck Likelihood Documentation](https://cobaya.readthedocs.io/en/latest/likelihood_planck.html) — Docs, HTTP 200
- **Citations:**
  - Jense, H., Viña, M., Calabrese, E., Hill, J. C. (2025/2026), The choice of Planck CMB likelihood in cosmological analyses — [doi:10.1103/ff9j-skyj](https://doi.org/10.1103/ff9j-skyj) — [arXiv:2510.09430](https://arxiv.org/abs/2510.09430) *(verification: page-fetched)*

#### COS-017

**Simons Observatory Commissioning: MF SATs, 63,000-Detector LAT Readout, and TOD Transients** — Simons Observatory (SO) Collaboration (Atacama, 5,200 m) · instrument_first_light · 2026-09-30 · **catalogue-only**

Simons Observatory published key commissioning and performance papers in 2026 rather than a public CMB cosmology data release. Two Mid-Frequency (90/150 GHz) Small Aperture Telescopes each operate ~9,400 biased TES detectors (~80% yield at 1 mm PWV), achieving combined NET of 2.4 uK_CMB*sqrt(s) (90 GHz) and 3.2 uK_CMB*sqrt(s) (150 GHz) — substantially outperforming baseline instantaneous sensitivity targets. Companion papers report the cryogenic readout of the 63,000-detector 6 m Large-Aperture Telescope (nearly 100,000 TES bolometers across 4 telescopes) and a rapid time-ordered-data transient detection pipeline (OJA 2026).

- **Key data:** mf_sat_yield: ~9,400 biased TES per SAT (~80% yield at 1 mm PWV); mf_sat_combined_net: 2.4 uK_CMB*s^1/2 (90 GHz), 3.2 uK_CMB*s^1/2 (150 GHz); lat_detectors: 63,000 detectors (~100,000 total across 4 SO telescopes; 860/line mux)
- **EMRF relevance:** Horizon tracker for the next major ground-based CMB release expected after commissioning; no public CMB power spectra or likelihoods available yet.
- **Regimes:** CMB
- **Caveats:** Commissioning papers submitted to ApJ (Sep 2026); rapid-transient pipeline published in OJA (v2 2026-09-22). Public CMB data release pending.
- **Data:** [Simons Observatory arXiv technical & commissioning series](https://arxiv.org/abs/2609.26938) — Open-access PDF/HTML (no public CMB maps yet)
- **Citations:**
  - Harrington, K., Gerras, R., Galitzki, N. et al. (2026), The Simons Observatory: Commissioning of the Mid-Frequency Small Aperture Telescopes, submitted to ApJ — [arXiv:2609.26938](https://arxiv.org/abs/2609.26938) *(verification: page-fetched)*
  - Satterthwaite, T. P., Pinsonneault-Marotte, T., Henderson, S. W. et al. (2026), The Simons Observatory: Design and Initial Performance of the Detector Readout System for the Large-Aperture Telescope, submitted to ApJ — [arXiv:2609.39100](https://arxiv.org/abs/2609.39100) *(verification: page-fetched)*
  - Clancy, J., Baccigalupi, C., Borrow, J. et al. (2026), The Simons Observatory: Development of a Pipeline to Detect Rapid Transients in Time-Ordered Data, OJA — [arXiv:2512.11313](https://arxiv.org/abs/2512.11313) *(verification: page-fetched)*

#### COS-018

**SH0ES JWST Cycle 1+2 Cepheids: Background-Free NGC 3447 Test and H0 = 73.49 ± 0.93** — SH0ES Collaboration (JWST/HST) · finding · 2025-09-01 · **regime-baseline**

JWST Cycle 2 observations of >100 Cepheids in the interacting pair NGC 3447/3447A (mixed spiral + young background-free companion, ~60 Cepheids each) show zero component-to-component offset (sigma < 0.03 mag) and 50% lower scatter (~0.12 mag) in the background-free companion. Across Cycles 1–2 (19 SH0ES hosts, 24 SNe Ia, >50% of the sample), no HST crowding/photometric bias is found. Combining 19 JWST hosts with 37 HST hosts (42 SNe Ia) yields H_0 = 73.49 ± 0.93 km/s/Mpc; adding 35 TRGB calibrations (55 SNe Ia total) yields H_0 = 73.18 ± 0.88 km/s/Mpc, ~6-sigma above LCDM+CMB.

- **Key data:** jwst_sample: 19 hosts, 24 SNe Ia (>50% of SH0ES sample); >100 Cepheids in NGC 3447/3447A; background_free_offset: sigma < 0.03 mag; scatter ~0.12 mag (50% reduction); h0_cepheids_jwst_hst: 73.49 ± 0.93 km/s/Mpc (37 HST hosts, 42 SNe Ia); h0_cepheids_plus_trgb: 73.18 ± 0.88 km/s/Mpc (55 SNe Ia total, ~6 sigma vs LCDM+CMB)
- **EMRF relevance:** Current local Cepheid distance-ladder anchor defining the upper end of the H_0 tension (~6-sigma vs CMB_SPA) for EMRF's `late-time expansion` regime.
- **Regimes:** late-time expansion
- **Caveats:** Preprint submitted to ApJ (2025-09-01). Tension with CCHP TRGB/JAGB persists at ~2-sigma in overlapping hosts due to sample-selection and calibration methodology differences.
- **Data:** [arXiv paper & tables](https://arxiv.org/abs/2509.01667) — Open-access preprint
- **Citations:**
  - Riess, A. G., Li, S., Anand, G. S. et al. (2025), The Perfect Host: JWST Cepheid Observations in a Background-Free SN Ia Host Confirm No Bias in Hubble-Constant Measurements, submitted to ApJ — [arXiv:2509.01667](https://arxiv.org/abs/2509.01667) *(verification: page-fetched)*

#### COS-019

**CCHP JWST + HST Status Report: TRGB H0 = 70.39 and JAGB H0 = 67.80** — Chicago-Carnegie Hubble Program (CCHP, JWST/HST) · finding · 2025-03-17 · **regime-baseline**

Freedman et al. (arXiv v3 revised 2025-03-17, published ApJ 985:203 — search-result-seen) expand TRGB SN Ia calibrators from 10 to 24 using combined HST+JWST data anchored to NGC 4258, yielding a highest-precision TRGB estimate of H_0 = 70.39 ± 1.22 (stat) ± 1.33 (sys) ± 0.70 (sigma_SN) km/s/Mpc. JWST-only measurements give H_0 = 68.81 ± 1.79 (stat) ± 1.32 (sys) for TRGB and H_0 = 67.80 ± 2.17 (stat) ± 1.64 (sys) for JAGB. TRGB and JAGB agree at <1% and with SH0ES Cepheid distances at just over 1%.

- **Key data:** h0_trgb_hst_jwst: 70.39 ± 1.22 (stat) ± 1.33 (sys) ± 0.70 (sigma_SN) km/s/Mpc (24 calibrators); h0_trgb_jwst_only: 68.81 ± 1.79 (stat) ± 1.32 (sys) km/s/Mpc; h0_jagb_jwst_only: 67.80 ± 2.17 (stat) ± 1.64 (sys) km/s/Mpc; method_agreement: TRGB vs JAGB <1%; vs SH0ES Cepheids slightly >1%
- **EMRF relevance:** Key lower-H_0 local distance-ladder counterpoint to SH0ES in EMRF's `late-time expansion` regime, highlighting remaining ~2–3 km/s/Mpc systematic dispersion across calibrator choices.
- **Regimes:** late-time expansion
- **Caveats:** Major v3 update posted 2025-03-17 (published ApJ 985:203, 2025). Debate continues over sample selection and SN Ia calibrator subset choices relative to SH0ES.
- **Data:** [arXiv paper & CCHP tables](https://arxiv.org/abs/2408.06153) — Open-access PDF/HTML
- **Citations:**
  - Freedman, W. L., Madore, B. F., Jang, I. S. et al. (2025), Status Report on the Chicago-Carnegie Hubble Program (CCHP): Measurement of the Hubble Constant Using the Hubble and James Webb Space Telescopes, ApJ 985:203 (v3 2025-03-17) — [arXiv:2408.06153](https://arxiv.org/abs/2408.06153) *(verification: page-fetched)*

#### COS-020

**TDCOSMO 2026 (and 2025): 3% Strong-Lensing Time-Delay H0 = 71.1 +2.4/-2.3** — TDCOSMO Collaboration (JWST, HST, VLT-MUSE, Keck-KCWI) · finding · 2026-10-29 · **regime-baseline**

Following TDCOSMO 2025 (8 lenses, A&A 704, A63, H_0 = 71.6 +3.9/-3.3 km/s/Mpc), TDCOSMO 2026 (v2 revised 2026-10-29) performs a blind hierarchical analysis of 11 strongly lensed quasars with resolved kinematics for 9 systems (6 from JWST-NIRSpec vs 1 in 2025), JWST-NIRCam imaging for 3 lens models, direct axisymmetric dynamical modeling, and Euclid Flagship line-of-sight convergence. With a DES-Dovekie Omega_m prior, flat LCDM yields H_0 = 71.1 +2.4/-2.3 km/s/Mpc (3.3% accounting for mass-sheet degeneracy); adding SLACS + SL2S external lenses sharpens precision to 3.0%. Companion PRL paper (arXiv:2610.14881) shows tension with Planck persists when dropping any one of SNe Ia, Cepheids, or TRGB.

- **Key data:** tdcosmo_2026_h0: 71.1 +2.4/-2.3 km/s/Mpc (3.3% alone; 3.0% w/ SLACS+SL2S); tdcosmo_2025_h0: 71.6 +3.9/-3.3 km/s/Mpc (8 lenses + 11 SLACS + 4 SL2S); sample_upgrades: 11 lensed quasars, 9 w/ resolved kinematics (6 JWST-NIRSpec), Euclid Flagship LOS; omega_m_prior: DES-Dovekie (fully consistent using DESI DR2 BAO)
- **EMRF relevance:** Distance-ladder-independent 3.0–3.3% H_0 constraint bridging EMRF's `late-time expansion` and `SLACS lensing` regimes (directly leverages SLACS lenses with Keck-KCWI resolved kinematics).
- **Regimes:** late-time expansion, SLACS lensing
- **Caveats:** TDCOSMO 2025 is peer-reviewed in A&A 704, A63 (2025). TDCOSMO 2026 submitted to PRD/PRL (v2 revised 2026-10-29); public data and likelihoods stated to release upon acceptance.
- **Data:** [TDCOSMO 2026 detailed PRD paper (likelihoods pending acceptance)](https://arxiv.org/abs/2610.14781) — Open-access preprint
- **Data:** [TDCOSMO 2026 PRL summary paper](https://arxiv.org/abs/2610.14881) — Open-access preprint
- **Citations:**
  - TDCOSMO Collaboration, Birrer, S. et al. (2026), TDCOSMO 2026: A 3% measurement of the Hubble constant from strong lensing and stellar kinematics, submitted to PRD — [arXiv:2610.14781](https://arxiv.org/abs/2610.14781) *(verification: page-fetched)*
  - TDCOSMO Collaboration, Birrer, S. et al. (2026), TDCOSMO 2026: new insights on the Hubble tension from strong lensing time delays, submitted to PRL — [arXiv:2610.14881](https://arxiv.org/abs/2610.14881) *(verification: page-fetched)*
  - TDCOSMO Collaboration, Birrer, S. et al. (2025), TDCOSMO 2025: Cosmological constraints from strong lensing time delays, A&A 704, A63 — [doi:10.1051/0004-6361/202555801](https://doi.org/10.1051/0004-6361/202555801) — [arXiv:2506.03023](https://arxiv.org/abs/2506.03023) *(verification: page-fetched)*

#### COS-021

**GWTC-4.0 Official LVK Cosmology & GWTC-5.0 + TDCOSMO Distance-Sum-Rule H0** — LIGO-Virgo-KAGRA Collaboration; Qi & Zhang (2026) · finding · 2026-12-09 · **both-helpful**

The official LVK GWTC-4.0 cosmology paper (ApJL, DOI 10.3847/2041-8213/ae69dd, rev 2026-08-20) analyzes 142 of 218 GWTC-4.0 sources with GLADE+ and GW170817, obtaining H_0 = 75.4 +12.8/-9.1 km/s/Mpc (68.3% CI; +24.5/-13.3 at 90%) alongside constraints on modified GW propagation. In December 2026, Qi & Zhang combine 231 BBH spectral sirens from GWTC-5.0, GW170817, unanchored Pantheon+ SNe Ia, and 7 TDCOSMO 2025 time-delay lenses via the FLRW distance sum rule to get a cosmological-model-independent H_0 = 74.0 +4.1/-3.7 km/s/Mpc (1.8-sigma above Planck) and calibrate the internal mass-sheet parameter lambda_int,0 = 1.05 +0.18/-0.13 without stellar kinematics.

- **Key data:** gwtc4_sample: 142 of 218 GWTC-4.0 sources (through O4a) + GLADE+ + GW170817; gwtc4_h0_68ci: 75.4 +12.8/-9.1 km/s/Mpc (90% CI: 75.4 +24.5/-13.3); gwtc5_tdcosmo_h0: 74.0 +4.1/-3.7 km/s/Mpc (231 BBH sirens + GW170817 + Pantheon+ + 7 TDCOSMO lenses); lambda_int_0_no_kinematics: 1.05 +0.18/-0.13
- **EMRF relevance:** Independent GW-distance cross-check on `late-time expansion` (and TDCOSMO mass-sheet transformation) plus modified GW propagation bounds relevant to `GW170817/GW speed`.
- **Regimes:** late-time expansion, GW170817/GW speed, SLACS lensing
- **Caveats:** GWTC-4.0 paper is peer-reviewed in ApJL Focus Issue (DOI 10.3847/2041-8213/ae69dd). Qi & Zhang (2026-12-09) is a recent preprint using spectral-siren mass-feature assumptions.
- **Data:** [LVK GWTC-4.0 cosmology paper](https://arxiv.org/abs/2509.04348) — Open-access PDF/HTML
- **Data:** [GWTC-5.0 + TDCOSMO distance-sum-rule paper](https://arxiv.org/abs/2612.15168) — Open-access preprint
- **Citations:**
  - LIGO Scientific, Virgo & KAGRA Collaborations (2025/2026), GWTC-4.0: Constraints on the Cosmic Expansion Rate and Modified Gravitational-wave Propagation, ApJL — [doi:10.3847/2041-8213/ae69dd](https://doi.org/10.3847/2041-8213/ae69dd) — [arXiv:2509.04348](https://arxiv.org/abs/2509.04348) *(verification: page-fetched)*
  - LIGO Scientific, Virgo & KAGRA Collaborations (2025/2026), GWTC-4.0: An Introduction to Version 4.0 of the Gravitational-Wave Transient Catalog, ApJL — [doi:10.3847/2041-8213/ae0c06](https://doi.org/10.3847/2041-8213/ae0c06) — [arXiv:2508.18080](https://arxiv.org/abs/2508.18080) *(verification: page-fetched)*
  - Qi, J.-Z. & Zhang, X. (2026), Cosmological-Model-Independent H0 from GWTC-5.0 Standard Sirens, Unanchored Type Ia Supernovae, and TDCOSMO Time-Delay Lenses — [arXiv:2612.15168](https://arxiv.org/abs/2612.15168) *(verification: page-fetched)*
  - Pierra, G., Colombo, A., Mastrogiovanni, S. (2025), Non-Parametric Reconstruction of the Hubble Parameter from the Fourth Gravitational Wave Transient Catalog and DESI Baryonic Acoustic Oscillations — [arXiv:2511.11795](https://arxiv.org/abs/2511.11795) *(verification: page-fetched)*

#### COS-022

**Reanalysis of the Megamaser Hubble Constant with Manticore-Local Peculiar Velocities** — Stiskalek & Desmond (Megamaser Cosmology Project data) · finding · 2026-09-15 · **A-helpful**

Bayesian forward-modeling of VLBI maser spot positions, velocities, and accelerations for five of six Megamaser Cosmology Project (MCP) galaxies using non-linear constrained peculiar-velocity reconstructions (Manticore-Local) yields H_0 = 71.6 ± 3.7 km/s/Mpc (stat). Relative to ignoring peculiar velocities, linear and non-linear reconstructions lower H_0 by 0.8–1.4 and 1.6–2.1 km/s/Mpc respectively. Modeling the anchor galaxy NGC 4258 separately as eccentric and quadratically warped yields D_A = 7.558 ± 0.073 (stat) Mpc, within 0.13-sigma of the published maser anchor.

- **Key data:** h0_5_mcp_galaxies: 71.6 ± 3.7 km/s/Mpc (stat, non-linear Manticore-Local); peculiar_velocity_shift: -1.6 to -2.1 km/s/Mpc (non-linear) vs ignoring v_pec; ngc4258_distance: 7.558 ± 0.073 (stat) Mpc (0.13 sigma vs published)
- **EMRF relevance:** Independently validates the geometric NGC 4258 distance-ladder anchor and flags ~2 km/s/Mpc peculiar-velocity sensitivity in local H_0 inference (`late-time expansion`).
- **Regimes:** late-time expansion
- **Caveats:** Preprint submitted to Open Journal of Astrophysics (2026-09-15). Reported uncertainties are statistical only.
- **Data:** [arXiv preprint](https://arxiv.org/abs/2609.17684) — Open-access preprint
- **Citations:**
  - Stiskalek, R. & Desmond, H. (2026), A reanalysis of the megamaser Hubble constant: from spot catalogues to peculiar velocities, submitted to OJA — [arXiv:2609.17684](https://arxiv.org/abs/2609.17684) *(verification: page-fetched)*

#### COS-023

**KiDS-Legacy (DR5): Complete 1,347 deg^2 Cosmic Shear Resolves S8 Tension with Planck** — Kilo-Degree Survey (KiDS) Collaboration (VLT Survey Telescope / VISTA) · data_release · 2025-10-21 · **regime-baseline**

The final KiDS-Legacy cosmic shear analysis spans 1,347 deg^2 of nine-band optical+NIR imaging (z_B <= 2.0, plus 23 deg^2 deep spectroscopic calibration), achieving ~32% better constraining power in Sigma_8 = 0.821 +0.014/-0.016 (alpha = 0.58). It reports S_8 = 0.815 +0.016/-0.021 — in full agreement (0.73-sigma) with Planck Legacy CMB, effectively erasing the earlier KiDS-1000 S_8 tension. Companion consistency analysis (Stölzner et al., A&A 702, A169) passes all internal splits and obtains joint KiDS-Legacy+DES Y3+Pantheon++DESI Y1 S_8 = 0.814 +0.011/-0.012.

- **Key data:** sky_area: 1,347 deg^2 (9-band ugri1i2ZYJHKs; z_B <= 2.0); s8_kids_legacy: 0.815 +0.016/-0.021 (0.73 sigma agreement w/ Planck); sigma8_opt: Sigma_8 = 0.821 +0.014/-0.016 (alpha = 0.58; ~32% gain); s8_joint_external: 0.814 +0.011/-0.012 (KiDS-Legacy + DES Y3 + Pantheon+ + DESI Y1)
- **EMRF relevance:** Major 2025 benchmark for late-time growth of structure (S_8) alongside CMB_SPA; removes the headline KiDS low-S_8 tension.
- **Regimes:** late-time expansion, CMB
- **Caveats:** Both papers peer-reviewed in Astronomy & Astrophysics (Vol. 703 A158 and Vol. 702 A169, Oct 2025).
- **Data:** [KiDS-DR5 Official Release Page](https://kids.strw.leidenuniv.nl/DR5/index.php) — Web docs/ESO archive links, HTTP 200
- **Data:** [KiDS Science Data Products (chains, data vectors)](https://kids.strw.leidenuniv.nl/sciencedata.php) — Web downloads, HTTP 200
- **Citations:**
  - Wright, A. H., Stölzner, B., Asgari, M. et al. (2025), KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey, A&A 703, A158 — [doi:10.1051/0004-6361/202554908](https://doi.org/10.1051/0004-6361/202554908) — [arXiv:2503.19441](https://arxiv.org/abs/2503.19441) *(verification: page-fetched)*
  - Stölzner, B., Wright, A. H., Asgari, M. et al. (2025), KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes, A&A 702, A169 — [doi:10.1051/0004-6361/202554893](https://doi.org/10.1051/0004-6361/202554893) — [arXiv:2503.19442](https://arxiv.org/abs/2503.19442) *(verification: page-fetched)*

#### COS-024

**DES Year 6 (Y6): Final 3x2pt and Cosmic Shear Cosmological Constraints** — Dark Energy Survey (DES) Collaboration · data_release · 2026-11-23 · **regime-baseline**

Final six-year DES weak-lensing and galaxy-clustering cosmology over ~5,000 deg^2 (140 million source galaxies at 8.29/arcmin^2, 9 million lens galaxies; cosmic shear S/N = 83, 2x higher than Y3). Y6 3x2pt (accepted PRD, v3 2026-11-20) finds flat-LCDM S_8 = 0.789 ± 0.012 and Omega_m = 0.333 +0.023/-0.028 — a 1.8-sigma full-space (2.6-sigma S_8) difference vs Planck+ACT DR6+SPT-3G D1. Y6 cosmic shear alone (v2 2026-11-23) gives S_8 = 0.798 +0.014/-0.015 (NLA, Bayesian-preferred; 1.1-sigma full-space / 2.0-sigma S_8 vs CMB) and 0.783 +0.019/-0.015 (TATT).

- **Key data:** sky_area: ~5,000 deg^2; sample: 140M source galaxies (8.29/arcmin^2, cosmic shear S/N = 83) + 9M lens galaxies; y6_3x2pt_lcdm: S_8 = 0.789 ± 0.012, Omega_m = 0.333 +0.023/-0.028 (1.8 sigma full-space / 2.6 sigma S_8 vs CMB); y6_3x2pt_wcdm: S_8 = 0.782 +0.021/-0.020, w = -1.12 +0.26/-0.20; y6_cosmic_shear: S_8 = 0.798 +0.014/-0.015 (NLA) / 0.783 +0.019/-0.015 (TATT)
- **EMRF relevance:** Flagship Stage-III weak-lensing + clustering baseline (post-Oct-12-2026 PRD-accepted revisions) constraining growth of structure alongside CMB_SPA and KiDS-Legacy.
- **Regimes:** late-time expansion, CMB
- **Caveats:** Both papers match versions accepted in Phys. Rev. D (revised 2026-11-20 and 2026-11-23). Notice mild contrast with KiDS-Legacy (S_8 = 0.815) and CMB_SPA (~2.0–2.6-sigma in S_8 projection).
- **Data:** [DES Y6A2 Official Release Portal (NCSA)](https://des.ncsa.illinois.edu/releases/y6a2) — Data vectors, chains & catalogs, HTTP 200
- **Data:** [des-science/2pt_pipeline](https://github.com/des-science/2pt_pipeline) — GitHub pipeline repo, HTTP 200
- **Citations:**
  - DES Collaboration, Abbott, T. M. C. et al. (2026), Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing, accepted PRD — [arXiv:2601.14559](https://arxiv.org/abs/2601.14559) *(verification: page-fetched)*
  - DES Collaboration, Abbott, T. M. C. et al. (2026), Dark Energy Survey Year 6 Results: Cosmological Constraints from Cosmic Shear, accepted PRD — [arXiv:2602.10065](https://arxiv.org/abs/2602.10065) *(verification: page-fetched)*

#### COS-025

**Full DES Y6 Multi-Probe Dynamical Dark Energy (SNe Ia + BAO + 3x2pt)** — Dark Energy Survey (DES) Collaboration · finding · 2026-06-02 · **regime-baseline**

Combines all full-survey DES growth and geometric probes (SNe Ia, BAO, and 3x2pt) to test w(a) = w0 + wa(1-a). DES-only yields w0 = -0.84 ± 0.10, wa = -0.44 +0.60/-0.55 (2.2-sigma from Lambda; tightest single-survey test ever). Adding DESI DR2 BAO gives w0 = -0.84 +0.06/-0.07, wa = -0.53 +0.33/-0.28 (2.3-sigma low-z-only, 3x2pt doubles constraining power). Adding primary CMB gives w0 = -0.82 ± 0.05, wa = -0.63 +0.21/-0.18 (3.0-sigma; leave-one-out range 2.3–3.2-sigma, FoM gain ~10%).

- **Key data:** des_only: w0 = -0.84 ± 0.10, wa = -0.44 +0.60/-0.55 (2.2 sigma); des_plus_desi_dr2: w0 = -0.84 +0.06/-0.07, wa = -0.53 +0.33/-0.28 (2.3 sigma, no CMB); des_desi_dr2_cmb: w0 = -0.82 ± 0.05, wa = -0.63 +0.21/-0.18 (3.0 sigma; LOO range 2.3–3.2 sigma)
- **EMRF relevance:** Most stringent single-survey and low-redshift-only dynamical dark-energy constraint for `late-time expansion`, directly complementing DESI DR2 + SN combinations.
- **Regimes:** late-time expansion, CMB
- **Caveats:** Submitted to PRL (v2 revised 2026-06-02). Adding 3x2pt slightly lowers significance vs SN+DESI+CMB (3.2-sigma to 3.0-sigma) while shrinking contour area.
- **Data:** [DES Y6A2 Official Release Portal (NCSA)](https://des.ncsa.illinois.edu/releases/y6a2) — Chains & data vectors, HTTP 200
- **Citations:**
  - DES Collaboration, Abbott, T. M. C. et al. (2026), Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey, submitted to PRL — [arXiv:2605.27221](https://arxiv.org/abs/2605.27221) *(verification: page-fetched)*

#### COS-026

**HSC-Y3 DESI Photo-z Recalibration, 3-Point Shear, Dynamical DE & Unified Stage III Reanalysis** — Independent analyses of HSC-Y3, DES Y3 & KiDS-Legacy · finding · 2026-12-18 · **both-helpful**

A cluster of 2025–2026 reanalyses sharpens weak-lensing systematics. Choppin de Janvry et al. (v5 2026-12-07) recalibrate HSC-Y3 tomographic photo-z with DESI clustering redshifts, shrinking errors 1.8x and shifting S_8 from 0.769 +0.031/-0.034 up to 0.804 +0.019/-0.018 (toward Planck, KiDS-Legacy, and DES Y6). By contrast, Sugiyama et al. (2025-08) add 3-point aperture-mass skewness (+80% FoM) getting lower S_8 = 0.736 ± 0.020 (3.2-sigma vs Planck). Rana et al. (2026-03, DOI 10.1103/mfj8-vt3w) validate photo-z via shear ratios; Mukherjee & More (2026-11) combine HSC-Y3+DESI DR2+DES-Dovekie+BBN (w0 = -0.832 +0.071/-0.059, wa = -1.23 +0.66/-0.44, 2.4-sigma); Samuroff et al. (2026-12-18) unify DES Y3, KiDS-Legacy, and HSC-Y3, finding up to 1.5-sigma S_8 shift across intrinsic-alignment models.

- **Key data:** hsc_y3_desi_clustering_s8: 0.804 +0.019/-0.018 (1.8x error reduction); hsc_y3_2pt_plus_3pt_s8: 0.736 ± 0.020 (3.2 sigma vs Planck; +80% FoM); hsc_y3_w0wa_no_cmb: w0 = -0.832 +0.071/-0.059, wa = -1.23 +0.66/-0.44 (2.4 sigma); stage3_ia_model_spread: Up to 1.5 sigma in mean S_8, up to 35% in uncertainty
- **EMRF relevance:** Quantifies residual photo-z, 3-point, and intrinsic-alignment systematic spreads (up to 1.5-sigma in S_8) critical for interpreting `late-time expansion` and `CMB` growth tensions.
- **Regimes:** late-time expansion, CMB
- **Caveats:** Mostly preprints (except Rana et al. PRD DOI 10.1103/mfj8-vt3w). Highlights that non-Gaussian statistics and IA modeling choices remain major systematic levers.
- **Data:** [Unified Stage III cosmic shear paper](https://arxiv.org/abs/2612.31178) — Open-access preprint
- **Data:** [HSC-Y3 DESI clustering calibration paper](https://arxiv.org/abs/2511.18134) — Open-access preprint
- **Citations:**
  - de Janvry, J. C., Dai, B., Gontcho A Gontcho, S. et al. (2025/2026), Cosmic Shear constraints from HSC Year 3 with clustering calibration of the tomographic redshift distributions from DESI — [arXiv:2511.18134](https://arxiv.org/abs/2511.18134) *(verification: page-fetched)*
  - Samuroff, S., Blazek, J., Georgiou, C. et al. (2026), A unified reanalysis of cosmic shear from Stage III surveys: understanding intrinsic alignment model preferences, submitted to OJA — [arXiv:2612.31178](https://arxiv.org/abs/2612.31178) *(verification: page-fetched)*
  - Mukherjee, S. & More, S. (2026), Probing Dynamical Dark Energy with Hyper Suprime-Cam Year 3 Cosmic Shear — [arXiv:2611.34650](https://arxiv.org/abs/2611.34650) *(verification: page-fetched)*
  - Sugiyama, S., Gomes, R. C. H., Jain, B. (2025), Cosmology from a joint analysis of second and third order shear statistics with Subaru Hyper Suprime-Cam Year 3 data — [arXiv:2508.14019](https://arxiv.org/abs/2508.14019) *(verification: page-fetched)*
  - Rana, D., More, S., Miyatake, H. et al. (2025/2026), Hyper Suprime-Cam Y3 results: photo-z bias calibration with lensing shear ratios and cosmological constraints from cosmic shear — [doi:10.1103/mfj8-vt3w](https://doi.org/10.1103/mfj8-vt3w) — [arXiv:2508.21681](https://arxiv.org/abs/2508.21681) *(verification: page-fetched)*

#### COS-027

**Euclid Quick Data Release 1 (Q1): 63.1 deg^2 Deep Fields (~30 Million Objects)** — ESA / Euclid Consortium · data_release · 2025-03-19 · **catalogue-only**

Euclid's first public Quick Data Release (Q1) delivers 63.1 deg^2 of the Euclid Deep Fields (EDF-North, EDF-South, EDF-Fornax) to nominal Wide-Survey depth, containing ~30 million objects across space-based VIS and NISP imaging/spectroscopy, ground-based ugriz photometry, and quality masks (plus a performance-verification field in Lynds Dark Nebula 1641).

- **Key data:** sky_area: 63.1 deg^2 (EDF-North, EDF-South, EDF-Fornax); objects: ~30 million; bands: VIS + NISP imaging/spectra + ground ugriz
- **EMRF relevance:** First public Euclid preview catalog; precursor to DR1-Foundation and future cosmological weak-lensing/clustering releases.
- **Regimes:** late-time expansion, SLACS lensing
- **Caveats:** Processed with early pipeline versions; superseded in sky area by DR1-Foundation (Nov 2026).
- **Data:** [ESA COSMOS Euclid Q1 Portal](https://www.cosmos.esa.int/web/euclid/euclid-q1-data-release) — Web docs/guide, HTTP 200
- **Data:** [ESA Science Archives (SAS)](https://eas.esac.esa.int/sas/) — FITS/catalog queries, HTTP 200
- **Citations:**
  - Euclid Collaboration, Aussel, H., Tereno, I., Schirmer, M. et al. (2025), Euclid Quick Data Release (Q1) -- Data release overview — [arXiv:2503.15302](https://arxiv.org/abs/2503.15302) *(verification: page-fetched)*
  - ESA (2025), Euclid Q1 Data Release, COSMOS Portal — [link](https://www.cosmos.esa.int/web/euclid/euclid-q1-data-release) *(verification: page-fetched)*

#### COS-028

**Euclid DR1-Foundation: First Major Release (~1,900 deg^2, >900M Galaxies, ~15,000 Strong Lenses)** — ESA / Euclid Consortium · data_release · 2026-11-12 · **A-helpful**

Released November 12, 2026, DR1-Foundation delivers ~13 months of nominal Euclid survey observations (spring 2024–spring 2025) across ~1,900 deg^2 (~14% of the planned 6-year survey) totaling 1.7 million GB. It captures over one billion cosmic objects, including >900 million galaxies, ~15,000 strong gravitational lensing candidates, >60 million quasar candidates, and spectra from >160 million sources. Level-3 shear/cosmology products are scheduled separately in DR1 Complete (June 16, 2027, search-result-seen).

- **Key data:** sky_area: ~1,900 deg^2 (~14% of planned wide survey); data_volume: 1.7 million GB (~1.7 PB); galaxies: >900 million; strong_lens_candidates: ~15,000; quasar_candidates: >60 million; spectra: >160 million sources; dr1_complete_eta: June 16, 2027 (search-result-seen)
- **EMRF relevance:** Major post-2026-10-12 release: ~15,000 strong-lensing candidates dramatically expand potential future strong-lensing geometry checks (`SLACS lensing`), while >900M galaxies lay the foundation for Stage-IV `late-time expansion` cosmology in 2027+.
- **Regimes:** SLACS lensing, late-time expansion
- **Caveats:** Foundation release contains calibrated images, catalogs, and spectra; full Level-3 cosmological shear and clustering constraints arrive with DR1 Complete (scheduled mid-2027).
- **Data:** [ESA Science Archives (SAS)](https://eas.esac.esa.int/sas/) — ESA archive portal, HTTP 200
- **Data:** [ESA DR1-Foundation Announcement](https://www.esa.int/articles/about-us/directorates/science/euclid/euclid-lays-the-foundation-for-its-best-ever-3d-map-of-the-universe) — Official release page, HTTP 200
- **Citations:**
  - ESA (2026), Euclid lays the foundation for its best-ever 3D map of the Universe (DR1-Foundation, 12 Nov 2026) — [link](https://www.esa.int/articles/about-us/directorates/science/euclid/euclid-lays-the-foundation-for-its-best-ever-3d-map-of-the-universe) *(verification: page-fetched)*

#### COS-029

**Vera C. Rubin Observatory Data Preview 1 (DP1)** — Vera C. Rubin Observatory (LSSTComCam) · data_release · 2025-06-30 · **catalogue-only**

Data Preview 1 (DP1), released June 30, 2025, provides initial on-sky calibrated image and catalog products processed by the Rubin Science Pipelines from late-2024 LSSTComCam commissioning observations across seven small sky fields via the Rubin Science Platform.

- **Key data:** instrument: LSSTComCam (commissioning camera); fields: 7 small fields (late 2024 commissioning); release_date: 2025-06-30 (search-result-seen; dp1.lsst.io verified HTTP 200)
- **EMRF relevance:** Pipeline and commissioning preview ahead of the 10-year LSST survey; not yet a cosmological constraining dataset.
- **Regimes:** late-time expansion
- **Caveats:** Data-rights holders access via Rubin Science Platform; superseded in scale by DP2 (Dec 2026).
- **Data:** [Rubin DP1 Documentation Portal](https://dp1.lsst.io/) — Documentation & RSP access guide, HTTP 200
- **Citations:**
  - Vera C. Rubin Observatory (2025), Data Preview 1 (DP1) Documentation — [link](https://dp1.lsst.io/) *(verification: page-fetched)*

#### COS-030

**Rubin LSST 2026 Milestones: Alert Stream, Official Survey Start, and Full Data Preview 2 (DP2)** — Vera C. Rubin Observatory (LSSTCam) · data_release · 2026-12-15 · **catalogue-only**

Landmark 2026 operational year for Rubin LSST: real-time alert streams opened to community brokers on February 24, 2026; the 10-year Legacy Survey of Space and Time officially commenced on June 29, 2026 (search-result-seen); Early Data Preview 2 (EDP2, ~3,000 deg^2 catalogs & deep coadds) dropped July 27, 2026; the Prompt Products Database launched November 30, 2026; and full Data Preview 2 (DP2, ~15,000 deg^2 including visit-level images, difference images, and template coadds from LSSTCam commissioning/validation) released December 15, 2026.

- **Key data:** alert_stream_start: 2026-02-24 (search-result-seen); lsst_survey_start: 2026-06-29 (search-result-seen); edp2_release: 2026-07-27 (~3,000 deg^2); full_dp2_release: 2026-12-15 (~15,000 deg^2 visit-level images, difference images, coadds)
- **EMRF relevance:** Major post-2026-10-12 survey milestone enabling future Stage-IV SN Ia, strong-lensing, and weak-lensing cosmology (no LSST cosmological parameter release yet).
- **Regimes:** late-time expansion, SLACS lensing
- **Caveats:** DP2 requires Rubin data rights; alert stream and public prompt products are open via community brokers.
- **Data:** [Rubin DP2 Documentation Portal](https://dp2.lsst.io/) — RSP access for data-rights holders, HTTP 200
- **Citations:**
  - Vera C. Rubin Observatory (2026), Data Preview 2 (DP2) Documentation (EDP2 Jul 27, full DP2 Dec 15, 2026) — [link](https://dp2.lsst.io/) *(verification: page-fetched)*

#### COS-031

**SPHEREx Launch, First All-Sky Map (2025), and IRSA Data Release 1 (DR1, Nov 2026)** — NASA / Caltech / IPAC IRSA (SPHEREx) · data_release · 2026-11 · **catalogue-only**

NASA's SPHEREx near-infrared spectro-photometric all-sky survey launched March 11, 2025, started weekly Quick Releases (QR1) in July 2025, unveiled its first milestone 102-band all-sky map in December 2025, and published Data Release 1 (DR1) at IRSA in November 2026. DR1 delivers uniformly reprocessed Survey 1 & 2 spectral images (0.75–5.0 um, DOI 10.26131/IRSA678, paired with QR3) plus a flagship All-Sky Spectral Cube across all 102 nominal channels (DOI 10.26131/IRSA679).

- **Key data:** launch_date: 2025-03-11 (SpaceX Falcon 9, search-result-seen); wavelength_coverage: 0.75–5.0 um across 102 spectral channels; dr1_spectral_images_doi: 10.26131/IRSA678; dr1_all_sky_cube_doi: 10.26131/IRSA679; irsa_collections: spherex_dr1, spherex_dr1_deep, spherex_dr1_cube
- **EMRF relevance:** Post-2026-10-12 all-sky NIR spectroscopic cube supporting future primordial non-Gaussianity, galaxy-clustering redshift, and host-galaxy SED cross-calibration.
- **Regimes:** late-time expansion, cosmic dawn
- **Caveats:** No SPHEREx cosmological parameter paper yet; DR1 + QR3 supersede older QR2 images.
- **Data:** [IRSA SPHEREx Mission Portal](https://irsa.ipac.caltech.edu/Missions/spherex.html) — Web/Astroquery/SIA2/AWS S3, HTTP 200
- **Data:** [SPHEREx DR1 Spectral Images (DOI 10.26131/IRSA678)](https://doi.org/10.26131/IRSA678) — IPAC DOI landing page, HTTP 200
- **Data:** [SPHEREx DR1 All-Sky Spectral Cube (DOI 10.26131/IRSA679)](https://doi.org/10.26131/IRSA679) — IPAC DOI landing page, HTTP 200
- **Citations:**
  - NASA/IPAC IRSA (2026), SPHEREx Data Release 1 Spectral Images — [doi:10.26131/IRSA678](https://doi.org/10.26131/IRSA678) *(verification: page-fetched)*
  - NASA/IPAC IRSA (2026), SPHEREx Data Release 1 Spectral All-Sky Cube — [doi:10.26131/IRSA679](https://doi.org/10.26131/IRSA679) *(verification: page-fetched)*
  - NASA/IPAC IRSA (2025/2026), SPHEREx Mission Archive Portal — [link](https://irsa.ipac.caltech.edu/Missions/spherex.html) *(verification: page-fetched)*

#### COS-032

**Colloquium: The Cosmic Dipole Anomaly (>5-sigma Tension with CMB Kinematic Frame)** — Secrest, von Hausegger, Rameez, Mohayaee & Sarkar (Rev. Mod. Phys.) · finding · 2025-09-06 · **both-helpful**

Authoritative Reviews of Modern Physics colloquium reviewing tests of the Cosmological Principle using nearly all-sky radio galaxy and infrared quasar catalogs (e.g., NVSS, CatWISE). While the large-scale matter dipole aligns directionally with the CMB temperature dipole, its amplitude is anomalously larger than expected from kinematic aberration and Doppler boosting in perturbed FLRW cosmology — exceeding 5-sigma significance. This implies either distinct rest frames for matter and radiation or unexpected large-scale intrinsic anisotropy/unmodeled systematics.

- **Key data:** significance: >5 sigma discrepancy vs kinematic CMB expectation; probes: All-sky radio galaxy and infrared quasar catalogs vs Planck CMB dipole
- **EMRF relevance:** Stress-tests the FLRW isotropy/rest-frame assumption underpinning standard cosmological baselines (`CMB`, `late-time expansion`) and any observer-projection framework.
- **Regimes:** CMB, late-time expansion
- **Caveats:** Peer-reviewed in Rev. Mod. Phys. 97, 041001 (2025), DOI 10.1103/9ygx-z2yq. Active debate continues over potential residual systematics, clustering, and flux-threshold effects in quasar/radio catalogs.
- **Data:** [Rev. Mod. Phys. colloquium (arXiv)](https://arxiv.org/abs/2505.23526) — Open-access PDF/HTML
- **Citations:**
  - Secrest, N., von Hausegger, S., Rameez, M., Mohayaee, R., Sarkar, S. (2025), Colloquium: The Cosmic Dipole Anomaly, Rev. Mod. Phys. 97, 041001 — [doi:10.1103/9ygx-z2yq](https://doi.org/10.1103/9ygx-z2yq) — [arXiv:2505.23526](https://arxiv.org/abs/2505.23526) *(verification: page-fetched)*

### 05. Gravitational waves, black holes and strong-field gravity

*Search notes:* Queried live GWOSC v2/eventapi JSON APIs and documentation pages (/GWTC-4.0, /GWTC-4.1, /GWTC-5.0, /GWTC-6.0, /o4_eventdata_docs), LIGO DCC public headers, and direct arXiv abstract pages (arxiv.org/abs/<id>) to verify titles, submission/revision dates, DOIs, and quantitative bounds. Supplemented with web searches for LISA industrial contracts, Einstein Telescope/Cosmic Explorer/IR1-O5 schedules, IPTA DR3 status, EHT 2026 monitoring, and BHEX milestones. Gaps / unconfirmed items: (1) https://observing.docs.ligo.org/plan/ is gated by an Anubis proof-of-work challenge and was NOT accessed directly (IR1 start date 2027-01-13 is marked search-result-seen); (2) GWTC-6.0 dedicated Tests of General Relativity paper arXiv ID could not be independently verified on arxiv.org/abs/ in this pass (only GWTC-6.0 intro, obs, methods, pop, open data, and cosmology/modified-propagation papers were verified directly); (3) GWTC-5.0 and GWTC-6.0 journal DOIs are not yet assigned on arXiv (preprints); (4) EHT 2026 M87* monitoring first-look image (April 3, 2026 scan) and Thales Alenia Space/NASA LISA contract details are based on search-result-seen summaries rather than direct page fetches (eventhorizontelescope.org returned HTTP 403); (5) IPTA DR3 and NANOGrav 17-year public data releases are not yet confirmed as published as of 2026-12-25.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [GW-001](#gw-001) | GWTC-4.0: O4a Gravitational-Wave Transient Catalog & Open Data Release | data_release | 2025-08-25 | regime-baseline |
| [GW-002](#gw-002) | GWTC-4.1 (Updated O4a) and GWTC-5.0 (O4b) Transient Catalogs & Open Data | data_release | 2026-05-26 | regime-baseline |
| [GW-003](#gw-003) | GWTC-6.0: End-of-O4 (O4c) Gravitational-Wave Transient Catalog & Open Data (490 Total Events) | data_release | 2026-12-15 | regime-baseline |
| [GW-004](#gw-004) | GWTC-4.0 Population Properties (158 Mergers) & O4a Injection Campaign | finding | 2025-08-25 | catalogue-only |
| [GW-005](#gw-005) | GWTC-5.0: Population Properties of 267 Merging Compact Binaries | finding | 2026-05-26 | catalogue-only |
| [GW-006](#gw-006) | GWTC-6.0: Population Properties of 303 Merging Compact Binaries | finding | 2026-12-14 | catalogue-only |
| [GW-007](#gw-007) | LVK O4a Gravitational-Wave Lensing Search & O4b Sub-Solar-Mass CBC Search | constraint | 2026-10-14 | catalogue-only |
| [GW-008](#gw-008) | GW250114: Record-Loud BBH Testing Hawking's Area Law and the Kerr Metric | finding | 2025-09-09 | A-helpful |
| [GW-009](#gw-009) | GW250114 Companion Fundamental-Physics Tests: Spectroscopy, Horizon Signatures & Love Numbers | finding | 2026-12-14 | A-helpful |
| [GW-010](#gw-010) | GW231123: Most Massive Binary Black Hole Merger Detected (Total Mass 190–265 Msun) | finding | 2025-07-10 | catalogue-only |
| [GW-011](#gw-011) | GW230814: Loudest GWTC-4.0 Signal (SNR 42.4, Single Detector) & First l=\|m\|=4 Mode | finding | 2025-09-09 | regime-baseline |
| [GW-012](#gw-012) | GW241011 & GW241110: Asymmetric, Rapidly Spinning Black Holes Pointing to Hierarchical Mergers | finding | 2025-10-30 | both-helpful |
| [GW-013](#gw-013) | GW240925 & GW250207: First Informative Astrophysical Calibration of GW Detectors (SNR ~69) | finding | 2026-05-12 | regime-baseline |
| [GW-014](#gw-014) | GWTC-4.0 Tests of General Relativity (Papers I–III): Graviton Mass, Polarization, Remnants & Echoes | constraint | 2026-03-19 | A-helpful |
| [GW-015](#gw-015) | GWTC-5.0: Tests of General Relativity Across 168 Confident Multi-Detector Events | constraint | 2026-07-21 | A-helpful |
| [GW-016](#gw-016) | GWTC-4.0 & GWTC-5.0 Standard-Siren Cosmology and Modified GW Propagation (Xi_0) | constraint | 2026-05-26 | regime-baseline |
| [GW-017](#gw-017) | GWTC-6.0: H_0 & Modified Gravitational-Wave Propagation from 303 Standard Sirens | constraint | 2026-12-14 | regime-baseline |
| [GW-018](#gw-018) | 'Lagging Sirens': Constraining GW Speed & H_0 from BNS–sGRB Time Delays Without Host Galaxies | finding | 2025-03-06 | A-helpful |
| [GW-019](#gw-019) | Evidence for Non-Zero Orbital Eccentricity in NSBH Merger GW200105 | finding | 2025-03-19 | catalogue-only |
| [GW-020](#gw-020) | LVK Isotropic Stochastic Gravitational-Wave Background Upper Limits (O1–April 2025) | constraint | 2026-08-24 | both-helpful |
| [GW-021](#gw-021) | Model-Independent Search for Multi-Peak Early-Universe SGWB in LVK O1–O4a | constraint | 2025-12-01 | catalogue-only |
| [GW-022](#gw-022) | NANOGrav 15-Year Updates: ~8x Stronger Hellings-Downs Bayes Factor & 114-AGN Targeted CW Search | finding | 2026-06-26 | catalogue-only |
| [GW-023](#gw-023) | PPTA DR3 All-Sky Continuous Gravitational-Wave Search | constraint | 2025-10-20 | catalogue-only |
| [GW-024](#gw-024) | InPTA Data Release 2 (uGMRT) and MPTA 4.5-Year SGWB & Anisotropy Results | data_release | 2025-06-20 | catalogue-only |
| [GW-025](#gw-025) | IPTA Third Data Release (DR3) Global Combination Status (2025–2026) | data_release | 2026-03 | catalogue-only |
| [GW-026](#gw-026) | EHT M87* Multi-Year Polarized Imaging (2017–2021): Polarization Flip & Persistent Ring | finding | 2025-09-29 | regime-baseline |
| [GW-027](#gw-027) | EHT 2026 M87* Time-Lapse Monitoring Campaign & April 3, 2026 'First-Look' Image | image | 2026-04-03 | catalogue-only |
| [GW-028](#gw-028) | Sgr A* Near-Infrared Flare Polarization as a Probe of Exotic Compact Objects | finding | 2026-02-11 | regime-baseline |
| [GW-029](#gw-029) | Black Hole Explorer (BHEX) Space-VLBI Prototype & TRL Milestones (SMEX Path, 2031 Target) | mission_event | 2026-04 | catalogue-only |
| [GW-030](#gw-030) | LISA Space Gravitational-Wave Observatory: 2025–2026 ESA Industrial & Telescope Contracts | mission_event | 2026-05-05 | catalogue-only |
| [GW-031](#gw-031) | Post-O4 LVK Roadmap (IR1 Starting Jan 2027, A+/O5) & 3G Detectors (Einstein Telescope, Cosmic Explorer) | mission_event | 2026-11 | catalogue-only |
| [GW-032](#gw-032) | Primordial Black Hole Microlensing Constraints: Subaru HSC M31 Update & Clustering Reassessment | constraint | 2026-03-24 | catalogue-only |

#### GW-001

**GWTC-4.0: O4a Gravitational-Wave Transient Catalog & Open Data Release** — LIGO-Virgo-KAGRA (LVK) Collaboration / GWOSC · data_release · 2025-08-25 · **regime-baseline**

Version 4.0 of the Gravitational-Wave Transient Catalog adds compact binary coalescence (CBC) candidates from the first part of O4 (O4a: 2023-05-24 15:00 UTC to 2024-01-16 16:00 UTC) plus the preceding engineering run. The results paper reports 128 new candidates with p_astro >= 0.5 (129 entries appear in the GWOSC GWTC-4.0 eventapi JSON), accompanied by calibrated strain data, parameter-estimation (PE) posterior samples on Zenodo, and dedicated intro, methods, and open-data papers. The GWTC-4.0 docs explicitly note a likelihood issue in initial O4a PE samples (Methods Section 5.10) with both '(reweighted)' and '(rerun)' corrected samples provided.

- **Key data:** observing_period_utc: 2023-05-24T15:00:00Z to 2024-01-16T16:00:00Z (O4a + preceding ER); new_candidates_paper: 128 (p_astro >= 0.5); gwosc_json_count: 129; gwosc_doi: 10.7935/aes8-px89; revised_versions: arXiv v3/v4 revisions issued Jun-Sep 2026
- **EMRF relevance:** Updates EMRF's planned 'gwtc-catalogs' source from O3 to O4a with public strain and PE posteriors. Provides the foundational catalog baseline for strong-field GR and black-hole population tracking; not direct evidence for Candidate A or B.
- **Regimes:** GW170817/GW speed, black-hole entropy
- **Caveats:** Peer-reviewed in ApJL (2025-2026 revisions). Initial O4a PE samples had a documented likelihood bug (superseded by reweighted/rerun samples and later GWTC-4.1).
- **Data:** [GWOSC GWTC-4.0 Data Release Documentation](https://gwosc.org/GWTC-4.0) — Web docs, GWF/HDF/TXT strain, Event Portal PE tables
- **Data:** [GWOSC GWTC-4.0 JSON API](https://gwosc.org/eventapi/json/GWTC-4.0/) — JSON (129 events)
- **Data:** [GWTC-4.0 Dataset DOI](https://doi.org/10.7935/aes8-px89) — GWOSC / Zenodo archive
- **Citations:**
  - LVK Collaboration (2025/2026), GWTC-4.0: An Introduction to Version 4.0 of the Gravitational-Wave Transient Catalog, ApJL — [doi:10.3847/2041-8213/ae0c06](https://doi.org/10.3847/2041-8213/ae0c06) — [arXiv:2508.18080](https://arxiv.org/abs/2508.18080) *(verification: page-fetched)*
  - LVK Collaboration (2025/2026), GWTC-4.0: Updating the Gravitational-Wave Transient Catalog with Observations from the First Part of the Fourth LIGO-Virgo-KAGRA Observing Run, ApJL — [doi:10.3847/2041-8213/ae2c74](https://doi.org/10.3847/2041-8213/ae2c74) — [arXiv:2508.18082](https://arxiv.org/abs/2508.18082) *(verification: page-fetched)*
  - LVK Collaboration (2025/2026), GWTC-4.0: Methods for Identifying and Characterizing Gravitational-wave Transients, ApJL — [doi:10.3847/2041-8213/ae447b](https://doi.org/10.3847/2041-8213/ae447b) — [arXiv:2508.18081](https://arxiv.org/abs/2508.18081) *(verification: page-fetched)*
  - LVK Collaboration (2025/2026), Open Data from LIGO, Virgo, and KAGRA through the First Part of the Fourth Observing Run — [arXiv:2508.18079](https://arxiv.org/abs/2508.18079) *(verification: page-fetched)*

#### GW-002

**GWTC-4.1 (Updated O4a) and GWTC-5.0 (O4b) Transient Catalogs & Open Data** — LIGO-Virgo-KAGRA (LVK) Collaboration / GWOSC · data_release · 2026-05-26 · **regime-baseline**

GWTC-5.0 expands the cumulative transient catalog with observations from the second part of O4 (O4b: 2024-04-10 15:00 UTC to 2025-01-28 17:00 UTC) plus four days of engineering run ER16 (2024-04-06 to 2024-04-10), adding 161 CBC candidates with p_astro >= 0.5 and pushing the cumulative GWTC tally above 300 (390 total through O4b as cited in GWTC-6.0). Accompanying the release, GWTC-4.1 reanalyzes O4a with updated search pipelines, raising the O4a confident count from 129 to 140 events in GWOSC. Public calibrated LIGO and Virgo strain data, auxiliary noise-subtraction channels, and PE posterior samples are hosted on GWOSC and Zenodo.

- **Key data:** observing_period_utc: O4b: 2024-04-10T15:00:00Z to 2025-01-28T17:00:00Z (+ ER16: 2024-04-06 to 2024-04-10); gwtc_4_1_json_count: 140 (updated O4a); gwtc_5_0_json_count: 161 (new O4b); cumulative_through_o4b: 390 (p_astro >= 0.5); gwosc_doi_gwtc_4_1: 10.7935/6xqf-ba54; gwosc_doi_gwtc_5_0: 10.7935/bk00-6a89
- **EMRF relevance:** Major O4b catalog expansion superseding GWTC-4.0 for O4a (via GWTC-4.1) and incorporating the record-loud event GW250114. Directly fulfills EMRF's planned 'gwtc-catalogs' refresh.
- **Regimes:** GW170817/GW speed, black-hole entropy
- **Caveats:** Preprint series (arXiv v2/v3 revised Jun 2026); journal DOIs not yet listed on arXiv.
- **Data:** [GWOSC GWTC-5.0 Data Release Documentation](https://gwosc.org/GWTC-5.0) — Web docs, GWF/HDF strain, Event Portal PE tables
- **Data:** [GWOSC GWTC-4.1 Data Release Documentation](https://gwosc.org/GWTC-4.1) — Web docs, updated O4a reanalysis
- **Data:** [GWOSC GWTC-5.0 JSON API](https://gwosc.org/eventapi/json/GWTC-5.0/) — JSON (161 events)
- **Data:** [GWTC-5.0 Dataset DOI](https://doi.org/10.7935/bk00-6a89) — GWOSC / Zenodo archive
- **Citations:**
  - LVK Collaboration (2026), GWTC-5.0: An Introduction to Version 5.0 of the Gravitational-Wave Transient Catalog — [arXiv:2605.27223](https://arxiv.org/abs/2605.27223) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-5.0: Observations from the Second Part of the Fourth LIGO-Virgo-KAGRA Observing Run and Updates to the Gravitational-Wave Transient Catalog — [arXiv:2605.27225](https://arxiv.org/abs/2605.27225) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-5.0: Methods for Identifying and Characterizing Gravitational-wave Transients — [arXiv:2605.27224](https://arxiv.org/abs/2605.27224) *(verification: page-fetched)*
  - LVK Collaboration (2026), Open Data from LIGO, Virgo, and KAGRA through the Second Part of the Fourth Observing Run — [arXiv:2605.27090](https://arxiv.org/abs/2605.27090) *(verification: page-fetched)*

#### GW-003

**GWTC-6.0: End-of-O4 (O4c) Gravitational-Wave Transient Catalog & Open Data (490 Total Events)** — LIGO-Virgo-KAGRA (LVK) Collaboration / GWOSC · data_release · 2026-12-15 · **regime-baseline**

Released in mid-December 2026 (after EMRF's Oct 12 2026 literature review), GWTC-6.0 completes the fourth observing run with O4c data (2025-01-28 17:00 UTC to 2025-11-18 16:00 UTC). It identifies 100 unvetoed new CBC candidates with p_astro >= 0.5 (101 in GWOSC JSON including vetoed GW250210_123213), with 67 having FAR < 1/yr and full PE samples; all new O4c candidates are consistent with binary black holes (median component masses 7.2 to 81 Msun), including 7 with network SNR > 20 and GW250207_115645 at SNR 68.9 (second loudest GW event to date). Combined with 390 earlier candidates, the cumulative GWTC reaches 490 confident events (492 JSON keys in GWOSC combined endpoint, covering GWTC-1/2.1/3/4.1/5.0/6.0).

- **Key data:** observing_period_utc: 2025-01-28T17:00:00Z to 2025-11-18T16:00:00Z (O4c); new_unvetoed_candidates: 100 (p_astro >= 0.5; 101 in GWOSC incl. vetoed GW250210_123213); full_pe_candidates: 67 (FAR < 1 yr^-1); cumulative_gwtc_total: 490 unvetoed (492 keys in GWOSC combined GWTC JSON); component_mass_range_msun: 7.2 (GW250911_074639) to 81 (GW250711_032725); loudest_o4c_event: GW250207_115645 (network SNR 68.9; 2nd loudest ever); gwosc_doi: 10.7935/mfe7-gm11
- **EMRF relevance:** Major post-2026-10-12 milestone completing the entire O4 run and doubling-plus-more the pre-O4 catalog to 490 confident mergers. Primary live source for EMRF's planned 'gwtc-catalogs' entry.
- **Regimes:** GW170817/GW speed, black-hole entropy
- **Caveats:** Released as arXiv preprints on 2026-12-14/15; not yet peer-reviewed. All 100 new O4c events are consistent with BBHs (no new confirmed BNS/NSBH in O4c).
- **Data:** [GWOSC GWTC-6.0 Data Release Documentation](https://gwosc.org/GWTC-6.0) — Web docs, GWF/HDF strain, Event Portal PE tables
- **Data:** [GWOSC GWTC-6.0 JSON API](https://gwosc.org/eventapi/json/GWTC-6.0/) — JSON (101 entries)
- **Data:** [GWOSC Combined GWTC JSON API](https://gwosc.org/eventapi/json/GWTC/) — JSON (492 entries across GWTC-1/2.1/3/4.1/5.0/6.0)
- **Data:** [GWTC-6.0 Dataset DOI](https://doi.org/10.7935/mfe7-gm11) — GWOSC / Zenodo archive
- **Citations:**
  - LVK Collaboration (2026), GWTC-6.0: Observations Up to the End of the Fourth LIGO-Virgo-KAGRA Observing Run (LIGO-P2600202) — [arXiv:2612.23563](https://arxiv.org/abs/2612.23563) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-6.0: An Introduction to Version 6.0 of the Gravitational-Wave Transient Catalog (LIGO-P2600193) — [arXiv:2612.29073](https://arxiv.org/abs/2612.29073) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-6.0: Methods for Identifying and Characterizing Gravitational-wave Transients (LIGO-P2600205-v7) — [arXiv:2612.29074](https://arxiv.org/abs/2612.29074) *(verification: page-fetched)*
  - LVK Collaboration (2026), Open Data from LIGO, Virgo, and KAGRA through the End of the Fourth Observing Run (LIGO-P2600344) — [arXiv:2612.24172](https://arxiv.org/abs/2612.24172) *(verification: page-fetched)*

#### GW-004

**GWTC-4.0 Population Properties (158 Mergers) & O4a Injection Campaign** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2025-08-25 · **catalogue-only**

Using 158 compact binary mergers (BNS, NSBH, BBH) from cumulative GWTC-4.0, LVK resolves persistent over- and under-densities in the black-hole primary mass distribution at ~10 Msun and ~35 Msun, with a possible third feature near ~20 Msun. An accompanying sensitivity-estimates paper documents the massive O4a injection campaign (>4.33e8 injections in O4a alone) used to calibrate selection effects for population and cosmological inference.

- **Key data:** sample_size: 158 mergers (cumulative GWTC-4.0); mass_features_msun: ~10, ~35, possible ~20; o4a_injections: >4.33e8
- **EMRF relevance:** Astrophysical population baseline for compact-object mass spectrum and selection-function calibration; no direct test of Candidate A or B.
- **Caveats:** Population paper published in ApJL (DOI 10.3847/2041-8213/ae771e). Injection paper is an arXiv preprint revised Nov 2025.
- **Data:** [GWTC-4.0 Population & Injection Links on GWOSC](https://gwosc.org/GWTC-4.0) — Zenodo links documented on GWOSC
- **Citations:**
  - LVK Collaboration (2025), GWTC-4.0: Population Properties of Merging Compact Binaries, ApJL — [doi:10.3847/2041-8213/ae771e](https://doi.org/10.3847/2041-8213/ae771e) — [arXiv:2508.18083](https://arxiv.org/abs/2508.18083) *(verification: page-fetched)*
  - LVK Collaboration (2025), Compact Binary Coalescence Sensitivity Estimates with Injection Campaigns during the LIGO-Virgo-KAGRA Collaborations' Fourth Observing Run — [arXiv:2508.10638](https://arxiv.org/abs/2508.10638) *(verification: page-fetched)*

#### GW-005

**GWTC-5.0: Population Properties of 267 Merging Compact Binaries** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2026-05-26 · **catalogue-only**

Inferred from 267 mergers in cumulative GWTC-5.0 (through O4b), this paper updates the global binary black hole merger rate for component masses 2.5–200 Msun to 27.5–49.4 Gpc^-3 yr^-1. Because O4b yielded no new sources containing a neutron star, the analysis focuses primarily on BBH mass, spin, and redshift distributions.

- **Key data:** sample_size: 267 mergers; bbh_merger_rate_gpc3_yr: 27.5-49.4 (component masses 2.5-200 Msun)
- **EMRF relevance:** Intermediate O4b astrophysical population update (superseded by GWTC-6.0 Dec 2026).
- **Caveats:** Preprint (v2 revised 2026-07-01); superseded by GWTC-6.0 population paper (arXiv:2612.23189).
- **Data:** [GWTC-5.0 Documentation & Data Links](https://gwosc.org/GWTC-5.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2026), GWTC-5.0: Population Properties of Merging Compact Binaries (LIGO-P2600045) — [arXiv:2605.27226](https://arxiv.org/abs/2605.27226) *(verification: page-fetched)*

#### GW-006

**GWTC-6.0: Population Properties of 303 Merging Compact Binaries** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2026-12-14 · **catalogue-only**

Using 303 mergers with FAR < 0.25 yr^-1 across the full O1–O4c GWTC-6.0 catalog, LVK confirms primary-mass features at ~1.5, ~10, and ~33 Msun and identifies a peak and subsequent drop in the secondary mass distribution at m2 >= 33 Msun. Local (z=0) 90% credible merger rates are 36.8–146.9 (total CBC), 20.7–25.7 (BBH), 5.7–31.8 (NSBH), and 3.9–107.7 Gpc^-3 yr^-1 (BNS); the BBH rate at z=0.2 is 31.0–37.5 Gpc^-3 yr^-1. For the first time, isotropic spin tilts are ruled out using tilt angles alone (98.3–99.9% credibility), favoring partial orbital alignment.

- **Key data:** sample_size: 303 mergers (FAR < 0.25 yr^-1); local_bbh_rate_gpc3_yr: 20.7-25.7 (90% CI); 31.0-37.5 at z=0.2; local_nsbh_rate_gpc3_yr: 5.7-31.8 (90% CI); local_bns_rate_gpc3_yr: 3.9-107.7 (90% CI); spin_tilt_isotropy_excluded: 98.3-99.9% credibility
- **EMRF relevance:** Major post-2026-10-12 astrophysical benchmark for compact-binary mass/spin/rate distributions, including the first tilt-angle-only rejection of isotropic BBH spins. Important input for dark-siren spectral cosmology priors, though not a direct test of EMRF Candidate A or B.
- **Regimes:** late-time expansion
- **Caveats:** Preprint submitted 2026-12-14; not yet peer-reviewed.
- **Data:** [GWTC-6.0 Documentation & Data Links](https://gwosc.org/GWTC-6.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2026), GWTC-6.0: Population Properties of Merging Compact Binaries (LIGO-P2600507) — [arXiv:2612.23189](https://arxiv.org/abs/2612.23189) *(verification: page-fetched)*

#### GW-007

**LVK O4a Gravitational-Wave Lensing Search & O4b Sub-Solar-Mass CBC Search** — LIGO-Virgo-KAGRA (LVK) Collaboration · constraint · 2026-10-14 · **catalogue-only**

Two dedicated LVK null/constraint searches extend O4 fundamental-physics and PBH coverage. First, the GWTC-4.0 lensing search (Dec 2025, rev. Feb 2026) examines O4a data for strong lensing (multiple repeated events) and single distorted signals. Second, the O4b sub-solar-mass CBC search (Oct 14 2026, post-review) targets secondary masses 0.2–1 Msun and primary masses 0.2–10 Msun (mass ratio 0.1–1) across 2024-04-10 to 2025-01-28, constraining potential primordial black hole binaries.

- **Key data:** lensing_run: O4a (strong lensing + wave-optics distortion searches); subsolar_mass_range_msun: m2 in [0.2, 1.0], m1 in [0.2, 10.0], q in [0.1, 1.0] (O4b)
- **EMRF relevance:** Bounds exotic lensing/PBH channels in O4; post-2026-10-12 sub-solar search directly relevant to PBH dark-matter fraction constraints.
- **Caveats:** Both papers are arXiv preprints (2512.16347 rev. Feb 2026; 2610.20276 submitted Oct 14 2026). Sub-solar abstract excerpt did not expose final rate upper limit numbers in first 480 chars.
- **Data:** [GWTC-4.0 / GWTC-5.0 Supplemental Releases on GWOSC](https://gwosc.org/GWTC-5.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2025/2026), GWTC-4.0: Searches for Gravitational-Wave Lensing Signatures (LIGO-P2500419) — [arXiv:2512.16347](https://arxiv.org/abs/2512.16347) *(verification: page-fetched)*
  - LVK Collaboration (2026), Search for Compact Binary Coalescences with Sub-solar Mass Components in Data from the Second Part of LIGO-Virgo-KAGRA's Fourth Observing Run — [arXiv:2610.20276](https://arxiv.org/abs/2610.20276) *(verification: page-fetched)*

#### GW-008

**GW250114: Record-Loud BBH Testing Hawking's Area Law and the Kerr Metric** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2025-09-09 · **A-helpful**

Observed on 2025-01-14 by both LIGO detectors with a network matched-filter SNR of ~80 (76.9 in GWTC-5.0 TGR reruns), GW250114 is the loudest gravitational-wave signal detected to date. Its source comprises near-equal-mass black holes m1 = 33.6 (+1.2/-0.8) Msun and m2 = 32.2 (+0.8/-1.3) Msun with low spins (chi_1,2 <= 0.26, 90% CI) and negligible eccentricity (e <= 0.03). Post-merger ringdown data excluding the peak match the dominant Kerr (l=\|m\|=2) mode and its first overtone, constraining mode frequencies to within +-30% of the Kerr spectrum. Analyses excluding up to 5 of the strongest merger cycles confirm Hawking's black-hole area law (A_final > A_1 + A_2) at high credibility.

- **Key data:** network_snr: ~80 (discovery paper); 76.9 (GWTC-5.0 TGR); component_masses_msun: m1 = 33.6 +1.2/-0.8, m2 = 32.2 +0.8/-1.3; spins_90ci: chi_1,2 <= 0.26; eccentricity_90ci: e <= 0.03; kerr_ringdown_constraint: +-30% on (2,2,0) and first overtone; area_law_test: Confirmed across analyses excluding up to 5 peak merger cycles
- **EMRF relevance:** Directly constrains EMRF's tracked 'black-hole entropy' regime (which notes the Bekenstein-Hawking S = A/4 law is currently assumed without independent derivation): GW250114 provides the highest-confidence observational confirmation of Hawking's classical horizon-area increase law (second law of BH mechanics) and the Kerr remnant nature, though it tests area non-decrease rather than deriving the 1/4 entropy coefficient.
- **Regimes:** black-hole entropy, GW170817/GW speed
- **Caveats:** Peer-reviewed in Physical Review Letters (DOI 10.1103/kw5g-d732). Tests classical horizon area theorem (Delta A >= 0), not quantum microstate counting or the entropy-to-area proportionality constant.
- **Data:** [GWOSC O4 Discovery Paper Data Release (incl. GW250114_082203)](https://gwosc.org/o4_eventdata_docs) — Strain (GWF/HDF) and PE samples
- **Data:** [LIGO DCC P2500421 Public Record](https://dcc.ligo.org/LIGO-P2500421/public) — Paper PDF and supplementary links
- **Citations:**
  - LVK Collaboration (2025), GW250114: testing Hawking's area law and the Kerr nature of black holes, Phys. Rev. Lett. — [doi:10.1103/kw5g-d732](https://doi.org/10.1103/kw5g-d732) — [arXiv:2509.08054](https://arxiv.org/abs/2509.08054) *(verification: page-fetched)*

#### GW-009

**GW250114 Companion Fundamental-Physics Tests: Spectroscopy, Horizon Signatures & Love Numbers** — LVK Collaboration; Lu et al. (Nature); Andrés-Carcasona & Caneva Santoro (PRD) · finding · 2026-12-14 · **A-helpful**

Three landmark follow-up studies leverage GW250114's extreme SNR to probe black-hole horizons and strong-field GR. (1) LVK's companion spectroscopy paper shows at least two quasinormal modes are required post-merger (most damped mode significant for ~1 cycle), matching numerical relativity and constraining quadrupolar frequency to a few percent and (l=m=4) mode to tens of percent—yielding single-event GR bounds comparable to or 2–3x tighter than dozens of GWTC-4.0 events combined. (2) Lu et al. (Nature, 2026) report observational evidence of a 'direct wave' merger component probing horizon rotation frequency Omega_H and surface gravity kappa. (3) Andrés-Carcasona & Caneva Santoro (PRD 114, 124049, Dec 2026) place the tightest BH tidal Love number bound: effective tidal deformability Lambda_tilde < 34.8 (90% CI), capping surrounding matter at <~7e-3 per BH.

- **Key data:** spectroscopy_gain: 2-3x tighter single-event bounds than combined GWTC-4.0 dozens in some tests; direct_wave_probes: Horizon rotation frequency Omega_H and surface gravity kappa; tidal_love_limit_90ci: Lambda_tilde < 34.8; surrounding matter < ~7e-3 per BH
- **EMRF relevance:** Strongly tightens empirical horizon, no-hair, and Kerr-vacuum constraints in EMRF's 'black-hole entropy' regime (horizon surface gravity kappa enters Hawking temperature T_H = hbar*kappa/(2*pi*c*k_B) directly, though no Hawking radiation is detected). The Dec 2026 PRD Love-number update is post-2026-10-12.
- **Regimes:** black-hole entropy
- **Caveats:** Lu et al. published in Nature (DOI 10.1038/s41586-026-10696-0); Love-number paper published in Phys. Rev. D 114, 124049 (v2 2026-12-14); LVK spectroscopy paper hosted with Zenodo DOI 10.5281/zenodo.17018009.
- **Data:** [LVK GW250114 Spectroscopy Zenodo Data Release](https://doi.org/10.5281/zenodo.17018009) — Zenodo archive
- **Citations:**
  - LVK Collaboration (2025), Black Hole Spectroscopy and Tests of General Relativity with GW250114 (LIGO-P2500461) — [doi:10.5281/zenodo.17018009](https://doi.org/10.5281/zenodo.17018009) — [arXiv:2509.08099](https://arxiv.org/abs/2509.08099) *(verification: page-fetched)*
  - Lu, N., Ma, S., Piccinni, O. J., Chen, Y., & Sun, L. (2026), GW250114 reveals black hole horizon signatures, Nature — [doi:10.1038/s41586-026-10696-0](https://doi.org/10.1038/s41586-026-10696-0) — [arXiv:2510.01001](https://arxiv.org/abs/2510.01001) *(verification: page-fetched)*
  - Andrés-Carcasona, M. & Caneva Santoro, G. (2026), Tightest constraints on tidal Love numbers of black holes from GW250114, Phys. Rev. D 114, 124049 — [doi:10.1103/5xhw-xk98](https://doi.org/10.1103/5xhw-xk98) — [arXiv:2512.01918](https://arxiv.org/abs/2512.01918) *(verification: page-fetched)*

#### GW-010

**GW231123: Most Massive Binary Black Hole Merger Detected (Total Mass 190–265 Msun)** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2025-07-10 · **catalogue-only**

Detected on 2023-11-23 by both LIGO detectors with network SNR ~20.7, GW231123 is the most massive BBH merger detected via gravitational waves, with component masses m1 = 137 (+23/-18) Msun and m2 = 101 (+22/-50) Msun (total mass 190–265 Msun), luminosity distance 0.7–4.1 Gpc (z = 0.40 +0.27/-0.25), and very high spins (0.90 +0.10/-0.19 and 0.80 +0.20/-0.52). An independent ringdown analysis supports a massive remnant, placing the primary in or above the theoretical pair-instability mass gap. Significant waveform-model systematics are noted across inferred parameters.

- **Key data:** total_mass_msun: 190-265; component_masses_msun: m1 = 137 +23/-18, m2 = 101 +22/-50 (90% CI); spins: chi1 = 0.90 +0.10/-0.19, chi2 = 0.80 +0.20/-0.52; distance_gpc: 0.7-4.1 (z = 0.40 +0.27/-0.25); network_snr: ~20.7
- **EMRF relevance:** Extreme benchmark in the pair-instability mass gap / IMBH-formation regime (hierarchical merger or exotic origin candidate), with cautionary waveform systematics relevant to any ringdown modeling.
- **Regimes:** black-hole entropy
- **Caveats:** Peer-reviewed in ApJL (DOI 10.3847/2041-8213/ae0c9c; arXiv v3 revised 2025-11-10). Large systematic differences between signal models affect component parameters.
- **Data:** [GWOSC O4 Discovery Paper Data Release (GW231123_135430)](https://gwosc.org/o4_eventdata_docs) — Strain and PE samples
- **Citations:**
  - LVK Collaboration (2025), GW231123: a Binary Black Hole Merger with Total Mass 190-265 Msun, ApJL (LIGO-P2500026-v8) — [doi:10.3847/2041-8213/ae0c9c](https://doi.org/10.3847/2041-8213/ae0c9c) — [arXiv:2507.08219](https://arxiv.org/abs/2507.08219) *(verification: page-fetched)*

#### GW-011

**GW230814: Loudest GWTC-4.0 Signal (SNR 42.4, Single Detector) & First l=\|m\|=4 Mode** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2025-09-09 · **regime-baseline**

Observed by LIGO Livingston alone (only L1 observing) with SNR 42.4, GW230814 is the loudest signal in GWTC-4.0. Its parameters are m1 = 33.7 (+2.9/-2.2) Msun, m2 = 29.9 (+2.1/-2.8) Msun, and small effective inspiral spin chi_eff = -0.01 (+0.06/-0.07). The high SNR enabled the first detection of the l=\|m\|=4 multipole mode in an inspiral-merger-ringdown signal (log10 BF ~ 1) alongside multiple waveform consistency tests.

- **Key data:** network_snr: 42.4 (L1 single detector); component_masses_msun: m1 = 33.7 +2.9/-2.2, m2 = 29.9 +2.1/-2.8; chi_eff: -0.01 +0.06/-0.07; higher_mode: l=\|m\|=4 detected (log10 BF ~ 1)
- **EMRF relevance:** Strong-field multipole-structure baseline for GR waveform validation; complements GW250114 and GW250207 in the high-SNR event set.
- **Caveats:** Peer-reviewed in ApJL (DOI 10.3847/2041-8213/ae2ad3; arXiv v2 revised 2026-06-30). Single-detector observation precludes polarization/coincidence checks.
- **Data:** [GWOSC O4 Discovery Paper Data Release (GW230814_230901)](https://gwosc.org/o4_eventdata_docs) — 4096 s strain (HDF/GWF, 4 & 16 kHz) and PE samples
- **Citations:**
  - LVK Collaboration (2025/2026), GW230814: investigation of a loud gravitational-wave signal observed with a single detector, ApJL (LIGO-P230814) — [doi:10.3847/2041-8213/ae2ad3](https://doi.org/10.3847/2041-8213/ae2ad3) — [arXiv:2509.07348](https://arxiv.org/abs/2509.07348) *(verification: page-fetched)*

#### GW-012

**GW241011 & GW241110: Asymmetric, Rapidly Spinning Black Holes Pointing to Hierarchical Mergers** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2025-10-30 · **both-helpful**

Detected a month apart during O4b, GW241011 (third loudest GW event published at release time) and GW241110 exhibit rapid, precisely measured primary spins, non-negligible spin-orbit misalignment, and unequal mass ratios—hallmarks of second-generation primaries formed in prior mergers in dense stellar environments. They also enable stringent tests of the Kerr metric and constraints on ultralight bosons via superradiance.

- **Key data:** events: GW241011_233834 and GW241110_124123; key_properties: Rapid primary spins, spin-orbit misalignment, asymmetric mass ratios
- **EMRF relevance:** Tests Kerr spin-induced quadrupole / strong-field GR (context for A) and places astrophysical constraints on ultralight bosons via black-hole superradiance (context for light scalar/BSM searches alongside Candidate B).
- **Regimes:** black-hole entropy
- **Caveats:** Peer-reviewed in ApJL (DOI 10.3847/2041-8213/ae0d54). Exact component masses/SNR from press release (~20+6 and ~17+8 Msun, SNR~36) were search-result-seen rather than repeated verbatim in the arXiv abstract snippet.
- **Data:** [GWOSC O4 Discovery Paper Data Release](https://gwosc.org/o4_eventdata_docs) — Strain and PE samples
- **Citations:**
  - LVK Collaboration (2025), GW241011 and GW241110: Exploring Binary Formation and Fundamental Physics with Asymmetric, High-Spin Black Hole Coalescence, ApJL (LIGO-P2500402) — [doi:10.3847/2041-8213/ae0d54](https://doi.org/10.3847/2041-8213/ae0d54) — [arXiv:2510.26931](https://arxiv.org/abs/2510.26931) *(verification: page-fetched)*

#### GW-013

**GW240925 & GW250207: First Informative Astrophysical Calibration of GW Detectors (SNR ~69)** — LIGO-Virgo-KAGRA (LVK) Collaboration · finding · 2026-05-12 · **regime-baseline**

GW240925 (network SNR ~32) and GW250207 (network SNR 68.9, the second loudest gravitational-wave event ever observed, recorded in O4c) were detected by the LIGO Hanford–Livingston–Virgo network. Using GR-predicted waveform phase and amplitude evolution directly, LVK achieved the first informative astrophysical calibration constraints on gravitational-wave detector responses, mitigating instrumental calibration systematics for high-precision strong-field tests.

- **Key data:** gw240925_snr: ~32; gw250207_snr: 68.9 (GWTC-6.0; ~69 in PRL paper); network: LIGO Hanford, LIGO Livingston, Virgo; zenodo_doi: 10.5281/zenodo.18600070
- **EMRF relevance:** Establishes self-calibration methodology critical for keeping systematic errors below statistical errors in next-gen/high-SNR strong-field GR and black-hole spectroscopy tests.
- **Caveats:** Peer-reviewed in Physical Review Letters (DOI 10.1103/gzrj-mwv3; arXiv v2 revised 2026-08-17).
- **Data:** [Zenodo Data Release (GW240925 & GW250207)](https://doi.org/10.5281/zenodo.18600070) — Zenodo archive
- **Data:** [GWOSC O4 Discovery Paper Data Release](https://gwosc.org/o4_eventdata_docs) — Strain and PE samples
- **Citations:**
  - LVK Collaboration (2026), GW240925 and GW250207: Astrophysical Calibration of Gravitational-wave Detectors, Phys. Rev. Lett. (LIGO-P2500565) — [doi:10.1103/gzrj-mwv3](https://doi.org/10.1103/gzrj-mwv3) — [arXiv:2605.11703](https://arxiv.org/abs/2605.11703) *(verification: page-fetched)*

#### GW-014

**GWTC-4.0 Tests of General Relativity (Papers I–III): Graviton Mass, Polarization, Remnants & Echoes** — LIGO-Virgo-KAGRA (LVK) Collaboration · constraint · 2026-03-19 · **A-helpful**

A three-paper suite tests GR on 91 confident multi-detector events (42 new from O4a, 49 earlier; FAR <= 1e-3 yr^-1). Paper I checks residuals, inspiral-merger-ringdown consistency, multipole amplitudes, and non-GR polarizations—finding full consistency with GR. Paper II executes 8 parameterized tests (post-Newtonian deviations tightened 1.2–5.5x, spin-induced quadrupole, dispersive/birefringent propagation, line-of-sight acceleration) and updates the 90% credible graviton mass upper bound to m_g <= 1.92e-23 eV/c^2. Paper III tests Kerr ringdowns and post-merger echoes: no echoes are found, and a mild frequency-domain ringdown tail (98.6% / 99.3% credible boundary) drops to 92.2% / 96.2% when adding GW250114, indicating finite-catalog variance rather than a GR deviation.

- **Key data:** events_analyzed: 91 (42 O4a + 49 O1-O3; >=2 detectors, FAR <= 1e-3 yr^-1); graviton_mass_90ci: m_g <= 1.92e-23 eV/c^2; pn_bound_improvement: 1.2x-5.5x vs GWTC-3; echoes: None detected; ringdown_tension_with_gw250114: 92.2% (96.2%) credible region
- **EMRF relevance:** Directly constrains strong-field GR, dispersive propagation / graviton mass (adjacent to EMRF's 'GW170817/GW speed' regime), non-GR polarizations, and echoes/horizon deviations (adjacent to 'black-hole entropy').
- **Regimes:** GW170817/GW speed, black-hole entropy
- **Caveats:** Preprint trio (Paper II v2 revised 2026-07-20); journal DOIs not yet assigned on arXiv. Partially superseded by GWTC-5.0 TGR (arXiv:2607.19293).
- **Data:** [GWOSC GWTC-4.0 Release Documentation](https://gwosc.org/GWTC-4.0) — Links to companion Zenodo records
- **Citations:**
  - LVK Collaboration (2026), GWTC-4.0: Tests of General Relativity. I. Overview and General Tests (LIGO-P2500065) — [arXiv:2603.19019](https://arxiv.org/abs/2603.19019) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-4.0: Tests of General Relativity. II. Parameterized Tests (LIGO-P2500066) — [arXiv:2603.19020](https://arxiv.org/abs/2603.19020) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-4.0: Tests of General Relativity. III. Tests of the Remnants (LIGO-P2500067) — [arXiv:2603.19021](https://arxiv.org/abs/2603.19021) *(verification: page-fetched)*

#### GW-015

**GWTC-5.0: Tests of General Relativity Across 168 Confident Multi-Detector Events** — LIGO-Virgo-KAGRA (LVK) Collaboration · constraint · 2026-07-21 · **A-helpful**

Extending strong-field GR tests through O4b, LVK performs seven tests across 168 confident multi-detector events (72 new from O4b plus 5 upgraded O4a events; FAR <= 1e-3 yr^-1). Waveform residuals are consistent with noise for all events, no strong evidence appears for non-GR polarizations, and parameterized post-Newtonian generation constraints tighten by factors of 1.2–2.6. Time- and frequency-domain remnant tests show improved consistency with Kerr GR relative to GWTC-4.0, driven strongly by GW250114 (network matched-filter SNR 76.9); overall, no evidence for physics beyond GR is found.

- **Key data:** events_analyzed: 168 (72 O4b + 5 newly qualifying O4a + 91 prior; >=2 detectors, FAR <= 1e-3 yr^-1); pn_bound_improvement: 1.2x-2.6x vs GWTC-4.0; loudest_anchor_event: GW250114 (network matched-filter SNR 76.9)
- **EMRF relevance:** Most current verified multi-event strong-field GR test suite across 168 mergers, confirming vacuum GR polarization, generation, and Kerr remnant predictions.
- **Regimes:** GW170817/GW speed, black-hole entropy
- **Caveats:** Preprint submitted 2026-07-21; a companion GWTC-6.0 Tests of GR paper was seen in search mentions but its exact arXiv ID could not be verified directly in this pass.
- **Data:** [GWOSC GWTC-5.0 Documentation](https://gwosc.org/GWTC-5.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2026), GWTC-5.0: Tests of General Relativity (LIGO-P2500781) — [arXiv:2607.19293](https://arxiv.org/abs/2607.19293) *(verification: page-fetched)*

#### GW-016

**GWTC-4.0 & GWTC-5.0 Standard-Siren Cosmology and Modified GW Propagation (Xi_0)** — LIGO-Virgo-KAGRA (LVK) Collaboration · constraint · 2026-05-26 · **regime-baseline**

GWTC-4.0 (142 of 218 sources + GLADE+ + GW170817 bright siren) measures H_0 = 75.4 (+12.8/-9.1) km/s/Mpc (68.3% CI) and constrains modified gravitational-wave propagation amplitude parameter Xi_0 = 1.4 (+1.0/-0.4) (Xi_0 = 1 recovers GR). GWTC-5.0 expands to 236 sources combined with GW170817 and Dark Energy Survey Year 6 (DES-Y6) galaxy catalogs, yielding H_0 = 71.7 (+9.4/-7.5) km/s/Mpc (22.0% uncertainty reduction) and again finding no departures from GR in parameterized GW propagation.

- **Key data:** gwtc_4_0_h0: 75.4 +12.8/-9.1 km s^-1 Mpc^-1 (68.3% CI; 142 sources); gwtc_4_0_xi0: 1.4 +1.0/-0.4 (68.3% CI; 1.4 +2.8/-0.6 at 90% CI); gwtc_5_0_h0: 71.7 +9.4/-7.5 km s^-1 Mpc^-1 (68% CI; 236 sources; -22.0% uncertainty)
- **EMRF relevance:** Cross-links EMRF's 'late-time expansion' and 'GW170817/GW speed' regimes via dark/bright sirens and GW luminosity-distance friction/propagation tests (Xi_0).
- **Regimes:** GW170817/GW speed, late-time expansion
- **Caveats:** GWTC-4.0 cosmology published in ApJL (DOI 10.3847/2041-8213/ae69dd; v3 revised 2026-08-20). GWTC-5.0 cosmology is a preprint (v2 revised 2026-08-04); superseded by GWTC-6.0 (arXiv:2612.23218).
- **Data:** [GWOSC GWTC-5.0 Documentation](https://gwosc.org/GWTC-5.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2025/2026), GWTC-4.0: Constraints on the Cosmic Expansion Rate and Modified Gravitational-wave Propagation, ApJL (LIGO-P2400152) — [doi:10.3847/2041-8213/ae69dd](https://doi.org/10.3847/2041-8213/ae69dd) — [arXiv:2509.04348](https://arxiv.org/abs/2509.04348) *(verification: page-fetched)*
  - LVK Collaboration (2026), GWTC-5.0: Constraints on the Cosmic Expansion Rate and Modified Gravitational-wave Propagation (LIGO-P2600018) — [arXiv:2605.27227](https://arxiv.org/abs/2605.27227) *(verification: page-fetched)*

#### GW-017

**GWTC-6.0: H_0 & Modified Gravitational-Wave Propagation from 303 Standard Sirens** — LIGO-Virgo-KAGRA (LVK) Collaboration · constraint · 2026-12-14 · **regime-baseline**

Released Dec 14 2026 (post-review), GWTC-6.0 combines 303 CBC standard sirens with luminosity-weighted DES r-band galaxy catalogs and GW170817 bright-siren data to measure H_0 = 71.9 (+8.8/-6.3) km/s/Mpc (68.3% CI, flat LCDM)—an 8.5% uncertainty reduction over GWTC-5.0. Weakly-modeled mass-spectrum extensions give weaker but consistent H_0 posteriors, while mass-dependent spin-magnitude transitions sharpen spectral-siren constraints. Tests of modified GW propagation (assuming luminal c_T = c from GW170817, as noted in search summaries) find no evidence for deviations from GR.

- **Key data:** sample_size: 303 standard sirens; h0_km_s_mpc: 71.9 +8.8/-6.3 (68.3% CI, flat LCDM; -8.5% uncertainty vs GWTC-5.0); modified_propagation: Consistent with GR; no deviations found
- **EMRF relevance:** Latest post-2026-10-12 baseline for EMRF's 'late-time expansion' and 'GW170817/GW speed' regimes: independent distance-ladder check on H_0 and cosmological GW-propagation/friction test.
- **Regimes:** GW170817/GW speed, late-time expansion
- **Caveats:** Preprint submitted 2026-12-14; not yet peer-reviewed. Note that modified-propagation friction tests assume c_GW = c fixed by GW170817 (no new direct BNS+GRB c_GW measurement occurred in O4).
- **Data:** [GWOSC GWTC-6.0 Documentation](https://gwosc.org/GWTC-6.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2026), GWTC-6: Constraints on the Cosmic Expansion Rate and Modified Gravitational-Wave Propagation (LIGO-P2600315) — [arXiv:2612.23218](https://arxiv.org/abs/2612.23218) *(verification: page-fetched)*

#### GW-018

**'Lagging Sirens': Constraining GW Speed & H_0 from BNS–sGRB Time Delays Without Host Galaxies** — Sapienza University of Rome (Iampieri, Mastrogiovanni & Pannarale) · finding · 2025-03-06 · **A-helpful**

Published in Physical Review D (2025), this study defines 'lagging sirens'—multi-messenger binary neutron star (BNS) mergers with observed gravitational waves and short gamma-ray bursts (sGRBs) but no identified host galaxy. Using cosmological (1+z) stretching of observed GW–sGRB arrival time delays, the method jointly constrains the speed of gravity (c_GW), intrinsic prompt-emission delay distributions, and the Hubble constant (forecasting ~10% H_0 precision with ~100 Einstein Telescope lagging sirens).

- **Key data:** target_class: BNS + sGRB without host galaxy ID; forecast_h0_precision: ~10% with ~100 ET lagging sirens
- **EMRF relevance:** Direct methodological extension to EMRF's 'GW170817/GW speed' regime for future BNS+sGRB detections lacking optical host identifications.
- **Regimes:** GW170817/GW speed, late-time expansion
- **Caveats:** Peer-reviewed methodological/forecast paper (Phys. Rev. D 111, 023533, 2025); no new empirical c_GW bound supersedes GW170817+GRB 170817A yet.
- **Citations:**
  - Iampieri, L., Mastrogiovanni, S., & Pannarale, F. (2025), Measuring the speed of gravity and the cosmic expansion with time delays between gravity and light from binary neutron stars, Phys. Rev. D 111, 023533 — [doi:10.1103/PhysRevD.111.023533](https://doi.org/10.1103/PhysRevD.111.023533) — [arXiv:2408.00362](https://arxiv.org/abs/2408.00362) *(verification: page-fetched)*

#### GW-019

**Evidence for Non-Zero Orbital Eccentricity in NSBH Merger GW200105** — Independent analyses (Morras et al.; Planas et al.; Jan et al.) · finding · 2025-03-19 · **catalogue-only**

Re-analyses of the first confident neutron star–black hole merger GW200105 with eccentric waveform models report evidence for non-zero orbital eccentricity. Morras et al. (ApJL, rev. Mar 2026) use a precessing eccentric inspiral model to infer e_20 ~ 0.145 (at 0.1 s orbital period), excluding e_20 < 0.028 at 99.5% confidence. Follow-up full inspiral-merger-ringdown (Planas et al., ApJ) and detailed effective-one-body analyses (Jan et al., rev. Jan 2026) support the eccentric interpretation while highlighting multimodal eccentricity posteriors and waveform-systematic sensitivities.

- **Key data:** event: GW200105_162426 (NSBH); eccentricity_morras: e_20 ~ 0.145 (> 0.028 at 99.5% confidence)
- **EMRF relevance:** Notable astrophysical formation-channel result (dynamical capture vs isolated binary evolution) and cautionary benchmark for eccentric vs precessing waveform systematics.
- **Caveats:** Peer-reviewed ApJL/ApJ for Morras et al. and Planas et al.; Jan et al. arXiv v2 revised Jan 2026. Multimodal posteriors and spin-precession/eccentricity degeneracies remain active debate topics.
- **Data:** [GWOSC GWTC-3 Release (GW200105 strain/PE)](https://gwosc.org/eventapi/json/GWTC/) — GWOSC open data
- **Citations:**
  - Morras, G. et al. (2025/2026), Orbital eccentricity in a neutron star - black hole merger, ApJL (LIGO-P2500105) — [doi:10.3847/2041-8213/ae474c](https://doi.org/10.3847/2041-8213/ae474c) — [arXiv:2503.15393](https://arxiv.org/abs/2503.15393) *(verification: page-fetched)*
  - Planas, M. de L. et al. (2025), First eccentric inspiral-merger-ringdown analysis of neutron star-black hole mergers, ApJ — [doi:10.3847/1538-4357/ae1d7d](https://doi.org/10.3847/1538-4357/ae1d7d) — [arXiv:2506.01760](https://arxiv.org/abs/2506.01760) *(verification: page-fetched)*
  - Jan, A., Tsao, B.-J., O'Shaughnessy, R., Shoemaker, D., & Laguna, P. (2025/2026), GW200105: A detailed study of eccentricity in the neutron star-black hole binary — [arXiv:2508.12460](https://arxiv.org/abs/2508.12460) *(verification: page-fetched)*

#### GW-020

**LVK Isotropic Stochastic Gravitational-Wave Background Upper Limits (O1–April 2025)** — LIGO-Virgo-KAGRA (LVK) Collaboration · constraint · 2026-08-24 · **both-helpful**

Cross-correlation searches for an isotropic stochastic GW background (SGWB) in O1–O4a (Aug 2025) and updated through April 1, 2025 with new frequency-domain non-stationary noise cuts (Aug 2026) find no significant signal. Using a log-uniform prior, 95% credible upper limits reach Omega_GW(25 Hz) <= 2.0e-9 for an alpha = 2/3 compact-binary spectrum and <= 2.8e-9 for a scale-invariant spectrum (1.4x better than previous data reprocessed with the new cuts). Combining with GWTC-5.0 yields a predicted CBC background Omega_CBC(25 Hz) = 6.3 (+5.0/-2.2) e-10 (90% CI), alongside updated bounds on non-GR polarizations.

- **Key data:** omega_gw_25hz_cbc_95ci: <= 2.0e-9 (alpha = 2/3); omega_gw_25hz_flat_95ci: <= 2.8e-9 (alpha = 0); predicted_cbc_bg_gwtc5: 6.3 +5.0/-2.2 e-10 at 25 Hz (90% CI); gwtc4_predicted_cbc_bg: 0.9 +1.1/-0.5 e-9 at 25 Hz (90% CI)
- **EMRF relevance:** Constrains both non-GR stochastic polarization modes (relevant to strong-field/propagation baseline) and early-Universe cosmological backgrounds (phase transitions, cosmic strings, superradiance) adjacent to BSM sectors.
- **Regimes:** GW170817/GW speed
- **Caveats:** Preprints (arXiv:2508.20721, arXiv:2608.23477). Updated Aug 2026 cuts re-processed O4a to remove non-stationary spectral features.
- **Data:** [GWOSC GWTC-5.0 / O4 Open Data Portal](https://gwosc.org/GWTC-5.0) — GWOSC / Zenodo
- **Citations:**
  - LVK Collaboration (2025), Upper Limits on the Isotropic Gravitational-Wave Background from the first part of LIGO, Virgo, and KAGRA's fourth Observing Run (LIGO-P2500349) — [arXiv:2508.20721](https://arxiv.org/abs/2508.20721) *(verification: page-fetched)*
  - LVK Collaboration (2026), Updated Upper Limits on the Isotropic Gravitational-Wave Background from LIGO, Virgo, and KAGRA Data through April 2025 (LIGO-P2600217-v10) — [arXiv:2608.23477](https://arxiv.org/abs/2608.23477) *(verification: page-fetched)*

#### GW-021

**Model-Independent Search for Multi-Peak Early-Universe SGWB in LVK O1–O4a** — Miritescu, Martinez & Pujolas (PRD) · constraint · 2025-12-01 · **catalogue-only**

Beyond single power-law assumptions, this Bayesian study searches LVK O1–O4a isotropic cross-correlation data for double-peaked SGWB spectra using a model-independent superposition of two broken power laws motivated by early-Universe physics. Finding no statistically significant multi-peak signal, it constrains inter-peak spectral slopes correlated with signal amplitude.

- **Key data:** datasets: LVK O1-O4a isotropic cross-correlation spectra; model: Superposition of two normalized broken power laws
- **EMRF relevance:** Complements LVK's baseline power-law SGWB bounds for multi-scale early-Universe phase transitions or inflationary features.
- **Caveats:** Peer-reviewed in Physical Review D (DOI 10.1103/6bpg-kvcx).
- **Citations:**
  - Miritescu, C.-A., Martinez, M., & Pujolas, O. (2025), Search for Peak Structures in the Stochastic Gravitational-Wave Background in LIGO-Virgo-KAGRA O1-O4a Datasets, Phys. Rev. D — [doi:10.1103/6bpg-kvcx](https://doi.org/10.1103/6bpg-kvcx) — [arXiv:2512.01776](https://arxiv.org/abs/2512.01776) *(verification: page-fetched)*

#### GW-022

**NANOGrav 15-Year Updates: ~8x Stronger Hellings-Downs Bayes Factor & 114-AGN Targeted CW Search** — NANOGrav Collaboration · finding · 2026-06-26 · **catalogue-only**

Two flagship NANOGrav 15-year follow-ups refine nanohertz GW evidence. Applying customized chromatic-noise models (CNMs) raises the Hellings–Downs correlation Bayes factor over a common uncorrelated red-noise process to 1571 +/- 14 (14 Fourier modes)—an ~8x increase relative to Agazie et al. (2023a) driven by improved interstellar/chromatic noise mitigation. Separately, the first targeted continuous-wave (CW) search on 114 AGN candidate SMBH binaries improves strain/chirp-mass upper limits by a median factor of ~2.2 over all-sky bounds, disfavoring CW detections across all targets (mean Bayes factor 0.73 +/- 0.32).

- **Key data:** hd_bayes_factor_cnm: 1571 +/- 14 (~8x increase vs 2023a); fourier_modes: 14; targeted_agn_cw_count: 114 AGN; cw_limit_improvement: Median ~2.2x vs all-sky; mean BF = 0.73 +/- 0.32
- **EMRF relevance:** Major progress in confirming the nanohertz stochastic GW background via improved noise modeling; independent frequency band (~nHz) from LVK and current EMRF tests.
- **Caveats:** CNM paper (2606.28554) is a preprint; targeted CW paper published in ApJL 998, L11 (2026). NANOGrav 17-year public data release was not confirmed as published by 2026-12-25.
- **Citations:**
  - NANOGrav Collaboration (2026), The NANOGrav 15 yr Data Set: Impacts of Customized Chromatic Noise Models on Gravitational Wave Analyses — [arXiv:2606.28554](https://arxiv.org/abs/2606.28554) *(verification: page-fetched)*
  - NANOGrav Collaboration (2026), The NANOGrav 15 yr Data Set: Targeted Searches for Supermassive Black Hole Binaries, ApJL 998, L11 — [doi:10.3847/2041-8213/ae3719](https://doi.org/10.3847/2041-8213/ae3719) — [arXiv:2508.16534](https://arxiv.org/abs/2508.16534) *(verification: page-fetched)*

#### GW-023

**PPTA DR3 All-Sky Continuous Gravitational-Wave Search** — Parkes Pulsar Timing Array (PPTA) · constraint · 2025-10-20 · **catalogue-only**

Using PPTA's third data release (DR3), Zhao et al. perform an all-sky search for continuous gravitational waves from individual supermassive binary black holes. While recovering the common-spectrum stochastic process, they find no individual CW signal, placing a sky-averaged 95% credible strain upper limit of ~7e-15 near 10 nHz (sensitive to chirp masses >= 10^9 Msun out to 50 Mpc in the least sensitive directions).

- **Key data:** strain_upper_limit_95ci: ~7e-15 around 10 nHz (sky-averaged); sensitivity_reach: M_chirp >= 1e9 Msun to >= 50 Mpc
- **EMRF relevance:** Key southern-hemisphere PTA constraint complementing NANOGrav 15-yr CW searches and feeding IPTA DR3.
- **Caveats:** Peer-reviewed in ApJ 992, 181 (2025).
- **Citations:**
  - Zhao, S.-Y. et al. (2025), Searching for continuous gravitational waves in the Parkes Pulsar Timing Array Data Release 3, ApJ 992, 181 — [doi:10.3847/1538-4357/ae0719](https://doi.org/10.3847/1538-4357/ae0719) — [arXiv:2508.13944](https://arxiv.org/abs/2508.13944) *(verification: page-fetched)*

#### GW-024

**InPTA Data Release 2 (uGMRT) and MPTA 4.5-Year SGWB & Anisotropy Results** — Indian PTA (InPTA) & MeerKAT PTA (MPTA) · data_release · 2025-06-20 · **catalogue-only**

InPTA Data Release 2 provides 7 years of simultaneous dual-band (300–500 MHz and 1260–1460 MHz) uGMRT timing data, ToAs, dispersion measures, and ephemerides on 27 IPTA millisecond pulsars to improve chromatic interstellar-medium noise mitigation. Companion MeerKAT PTA papers (posted Dec 2024, published MNRAS) report ~250,000 arrival times on 83 pulsars (4.5 yr, median uncertainty 3 us), presenting tentative SGWB evidence and the first spherical-harmonic MPTA anisotropy maps of the nanohertz GW sky.

- **Key data:** inpta_dr2: 7 yr, 27 IPTA MSPs, uGMRT 300-500 & 1260-1460 MHz; mpta_4p5yr: 4.5 yr, 83 MSPs, ~250,000 ToAs, median error 3 us
- **EMRF relevance:** Major regional PTA datasets feeding the forthcoming global IPTA DR3 combination; independent of Candidate A/B active tests.
- **Caveats:** InPTA DR2 published in PASA (DOI 10.1017/pasa.2025.10066). MPTA arXiv postings are Dec 2024 (2412.01153, 2412.01214) with MNRAS publication (2024/2025).
- **Data:** [International Pulsar Timing Array Portal](https://ipta4gw.org/) — PTA collaboration links and data releases
- **Citations:**
  - Rana, P. et al. / InPTA Collaboration (2025), The Indian Pulsar Timing Array Data Release 2: I. Dataset and Timing Analysis, PASA — [doi:10.1017/pasa.2025.10066](https://doi.org/10.1017/pasa.2025.10066) — [arXiv:2506.16769](https://arxiv.org/abs/2506.16769) *(verification: page-fetched)*
  - Miles, M. T. et al. / MPTA Collaboration (2024/2025), The MeerKAT Pulsar Timing Array: The first search for gravitational waves with the MeerKAT radio telescope, MNRAS — [doi:10.1093/mnras/stae2571](https://doi.org/10.1093/mnras/stae2571) — [arXiv:2412.01153](https://arxiv.org/abs/2412.01153) *(verification: page-fetched)*
  - Grunthal, K. et al. / MPTA Collaboration (2024/2025), The MeerKAT Pulsar Timing Array: Maps of the gravitational-wave sky with the 4.5 year data release, MNRAS — [doi:10.1093/mnras/stae2573](https://doi.org/10.1093/mnras/stae2573) — [arXiv:2412.01214](https://arxiv.org/abs/2412.01214) *(verification: page-fetched)*

#### GW-025

**IPTA Third Data Release (DR3) Global Combination Status (2025–2026)** — International Pulsar Timing Array (IPTA) · data_release · 2026-03 · **catalogue-only**

Combining NANOGrav, EPTA, InPTA, PPTA, MPTA, and CPTA/African contributions, IPTA DR3 is assembling ~120–130 millisecond pulsars observed across more than a dozen radio observatories (including CHIME, LOFAR, and NenuFAR). As of late 2026, direct-combination prototype studies show Hellings–Downs consistency just below the 5-sigma discovery threshold, while the formal harmonized IPTA DR3 public release remains in preparation.

- **Key data:** pulsars_planned: ~120-130 MSPs; status_2026_12_25: In preparation (not yet formally released)
- **EMRF relevance:** Horizon tracker for the first global >120-pulsar nHz GW dataset aiming to cross 5-sigma SGWB detection.
- **Caveats:** Status summary based on search-result-seen conference/APS reports and portal check; final IPTA DR3 paper/DOI not yet published as of 2026-12-25.
- **Data:** [IPTA Official Website](https://ipta4gw.org/) — Collaboration portal
- **Citations:**
  - International Pulsar Timing Array (IPTA) Collaboration Portal — [link](https://ipta4gw.org/) *(verification: page-fetched)*

#### GW-026

**EHT M87* Multi-Year Polarized Imaging (2017–2021): Polarization Flip & Persistent Ring** — Event Horizon Telescope (EHT) Collaboration · finding · 2025-09-29 · **regime-baseline**

Comparing 230 GHz polarized EHT images of M87* across 2017, 2018, and 2021 (bolstered in 2021 by Kitt Peak 12m and NOEMA stations), the bright asymmetric ring maintains a persistent diameter of 43.9 +/- 0.6 uas—consistent with GR shadow expectations despite turbulent plasma variability. Peak resolved linear polarization drops from ~15% (2017) to ~5% (2018 and 2021), and the EVPA spiral helicity reverses in 2021, signaling evolving magnetized accretion or Faraday-screen dynamics. Improved 2021 baselines also give the first EHT constraints on <1 mas extended jet emission outside the ring.

- **Key data:** epochs: 2017, 2018, 2021 (230 GHz); ring_diameter_uas: 43.9 +/- 0.6; peak_linear_polarization: ~15% (2017) vs ~5% (2018, 2021); jet_scale_constraint: <= 1 mas (first EHT constraint)
- **EMRF relevance:** Strong-field horizon-scale shadow stability check across 4 years for supermassive black holes, complementing stellar-mass BH ringdown tests (GW250114) and Sgr A* S-star dynamics.
- **Regimes:** black-hole entropy, Sgr A* S-stars
- **Caveats:** Peer-reviewed in Astronomy & Astrophysics (DOI 10.1051/0004-6361/202555855). Event Horizon Telescope news page returned HTTP 403; verified via arXiv:2509.24593.
- **Citations:**
  - Event Horizon Telescope Collaboration (2025), Horizon-scale variability of M87* from 2017--2021 EHT observations, A&A — [doi:10.1051/0004-6361/202555855](https://doi.org/10.1051/0004-6361/202555855) — [arXiv:2509.24593](https://arxiv.org/abs/2509.24593) *(verification: page-fetched)*

#### GW-027

**EHT 2026 M87* Time-Lapse Monitoring Campaign & April 3, 2026 'First-Look' Image** — Event Horizon Telescope (EHT) / IRAM (NOEMA & 30m) · image · 2026-04-03 · **catalogue-only**

In spring 2026, EHT executed its first high-cadence time-lapse monitoring campaign on M87*, collecting 18 observations over ~2 months toward a true horizon-scale black-hole movie. A 'first-look' image reconstructed from a single four-minute scan on April 3, 2026 recovered the familiar asymmetric ring with data-to-image turnaround slashed from years to months.

- **Key data:** campaign_cadence: 18 observations over ~2 months (spring 2026); first_look_scan: 4-minute scan on 2026-04-03
- **EMRF relevance:** Major operational leap toward horizon-scale SMBH movies; full peer-reviewed multi-epoch movie dataset is still forthcoming.
- **Caveats:** First-look press/institute milestone (search-result-seen; peer-reviewed paper not yet posted as of 2026-12-25).
- **Image:** [EHT 2026 M87* first-look single-scan (April 3, 2026) reconstruction (announced by IRAM/EHT partner institutes; direct image URL not retrieved due to HTTP 403 on eventhorizontelescope.org)](https://www.iram-institute.org/) — credit: EHT Collaboration / IRAM; See institute release page
- **Citations:**
  - IRAM / EHT Collaboration (2026), First-look image of M87* from the 2026 EHT monitoring campaign — [link](https://www.iram-institute.org/) *(verification: search-result-seen)*

#### GW-028

**Sgr A* Near-Infrared Flare Polarization as a Probe of Exotic Compact Objects** — Aimar et al. (A&A 708, A379) · finding · 2026-02-11 · **regime-baseline**

Published in Astronomy & Astrophysics (2026), this study models polarized near-infrared flare loops and plunge-through images around Sgr A* (~4.3e6 Msun) to test non-rotating exotic compact objects (e.g., horizonless alternatives replacing event horizons/singularities) against standard black holes using GRAVITY-era polarimetric flare diagnostics.

- **Key data:** target: Sgr A* (~4.3e6 Msun); observable: NIR flare polarization / astrometry
- **EMRF relevance:** Complements EMRF's 'Sgr A* S-stars' Galactic-center strong-field regime by extending horizon tests from stellar orbits to polarized flare emission.
- **Regimes:** Sgr A* S-stars, black-hole entropy
- **Caveats:** Peer-reviewed modeling paper in A&A 708, A379 (2026); observational discrimination awaits higher-cadence GRAVITY+ flare datasets.
- **Citations:**
  - Aimar, N. et al. (2026), Sagittarius A* near-infrared flares polarization as a probe of space-time I: Non-rotating exotic compact objects, A&A 708, A379 — [doi:10.1051/0004-6361/202557669](https://doi.org/10.1051/0004-6361/202557669) — [arXiv:2506.23931](https://arxiv.org/abs/2506.23931) *(verification: page-fetched)*

#### GW-029

**Black Hole Explorer (BHEX) Space-VLBI Prototype & TRL Milestones (SMEX Path, 2031 Target)** — CfA \| Harvard & Smithsonian, MIT Haystack Observatory, MIT Lincoln Laboratory (BHEX) · mission_event · 2026-04 · **catalogue-only**

Collaborating teams at MIT Haystack, MIT Lincoln Laboratory, and CfA completed integrated hardware prototype testing (digital backend, high-speed data recorders, and low-power laser downlink adapted from TBIRD) for the Black Hole Explorer (BHEX) space-VLBI mission concept. Operating alongside ground arrays (including ngEHT), BHEX aims to resolve black-hole photon rings and directly measure SMBH spins. The team prepared a mid-2026 NASA Small Explorer (SMEX) proposal targeting a 2031 launch.

- **Key data:** mission_class: NASA Small Explorer (SMEX) proposal concept; target_launch: 2031 (if selected); science_goal: First direct photon-ring imaging and SMBH spin measurements
- **EMRF relevance:** Future space-VLBI mission capable of sub-horizon-ring Kerr metric tests; no data products yet.
- **Regimes:** black-hole entropy, Sgr A* S-stars
- **Caveats:** Hardware test campaign milestone dates varied between Dec 2025 and Apr 2026 across search summaries; SMEX selection outcome not yet confirmed as of 2026-12-25.
- **Data:** [Black Hole Explorer Official Site](https://www.blackholeexplorer.org/) — Mission overview
- **Citations:**
  - Black Hole Explorer (BHEX) Official Mission Website — [link](https://www.blackholeexplorer.org/) *(verification: page-fetched)*

#### GW-030

**LISA Space Gravitational-Wave Observatory: 2025–2026 ESA Industrial & Telescope Contracts** — ESA / NASA / OHB System AG / Thales Alenia Space / LISA Consortium · mission_event · 2026-05-05 · **catalogue-only**

Following formal ESA adoption in January 2024, LISA advanced into major hardware contracting across 2025–2026. Key announced agreements with Thales Alenia Space include €263M (June 2025, avionics/DFACS/software/comms via OHB), €16.5M (January 2026, propulsion subsystem), and a €26.1M Phase 1 ESA contract (May 5, 2026) to develop the six all-Zerodur optical payload telescopes achieving picometer-level stability. In parallel, NASA teams advanced domestic test-telescope hardware milestones toward the targeted mid-2030s (~2035) launch.

- **Key data:** contracts_reported: EUR 263M (Jun 2025 avionics/DFACS); EUR 16.5M (Jan 2026 propulsion); EUR 26.1M (May 2026 Phase 1 telescopes); target_launch: mid-2030s (~2035)
- **EMRF relevance:** Long-horizon space-based mHz GW observatory relevant to future SMBH ringdown/EMRI tests of Kerr geometry and early-Universe phase transitions.
- **Caveats:** Contract amounts and exact May 5, 2026 date are search-result-seen from Thales Alenia Space press summaries; official ESA Cosmos portal verified HTTP 200.
- **Data:** [ESA Cosmos LISA Mission Portal](https://www.cosmos.esa.int/web/lisa) — Official ESA mission documentation
- **Citations:**
  - ESA Cosmos Portal: Laser Interferometer Space Antenna (LISA) — [link](https://www.cosmos.esa.int/web/lisa) *(verification: page-fetched)*

#### GW-031

**Post-O4 LVK Roadmap (IR1 Starting Jan 2027, A+/O5) & 3G Detectors (Einstein Telescope, Cosmic Explorer)** — LVK Collaboration / Einstein Telescope Organisation / Cosmic Explorer · mission_event · 2026-11 · **catalogue-only**

Following O4's conclusion on 2025-11-18, the LVK network entered a commissioning/upgrade period bridging toward an intermediate observing run (IR1, reported start 2027-01-13 for ~6 months with a 10-week soft start) ahead of full A+/O5 sensitivity upgrades in the late 2020s/early 2030s. For Europe's third-generation Einstein Telescope (ET), three candidate host regions—Sardinia (Sos Enattos), Euregio Meuse-Rhine (BE/DE/NL), and Lusatia (Saxony, DE)—underwent comparative evaluations ahead of a site decision anticipated in H2 2027. The U.S. Cosmic Explorer (40 km + 20 km L-shaped arms) continued parallel R&D toward mid-to-late-2030s operations.

- **Key data:** o4_end_utc: 2025-11-18T16:00:00Z (confirmed via GWTC-6.0); ir1_planned_start: 2027-01-13 (~6 months, search-result-seen); et_candidate_sites: Sardinia (IT), Euregio Meuse-Rhine (BE/DE/NL), Lusatia (DE); et_site_decision_target: H2 2027; ce_arm_lengths: 40 km + 20 km
- **EMRF relevance:** Defines the timeline for the next jumps in GW SNR, BNS+GRB c_GW statistics, and precision BH spectroscopy beyond O4.
- **Regimes:** GW170817/GW speed, black-hole entropy
- **Caveats:** observing.docs.ligo.org/plan/ was gated by an Anubis PoW challenge and NOT fetched directly; IR1/O5 dates and ET site-decision schedule are search-result-seen. Official ET (Italy) and CE homepages verified HTTP 200.
- **Data:** [Einstein Telescope (Italy / Sos Enattos Portal)](https://www.einstein-telescope.it/en/) — Official project site
- **Data:** [Cosmic Explorer Official Site](https://cosmicexplorer.org/) — Official project site
- **Citations:**
  - Einstein Telescope Official Information Portal (Italy) — [link](https://www.einstein-telescope.it/en/) *(verification: page-fetched)*
  - Cosmic Explorer Official Website — [link](https://cosmicexplorer.org/) *(verification: page-fetched)*

#### GW-032

**Primordial Black Hole Microlensing Constraints: Subaru HSC M31 Update & Clustering Reassessment** — Sugiyama et al. (Subaru HSC); Toshchenko et al. · constraint · 2026-03-24 · **catalogue-only**

Sugiyama et al. (Feb 2026) reanalyze 39.3 hours of high-cadence (~2 min) Subaru Hyper Suprime-Cam M31 observations from 2014, 2017, and 2020 using point-lens finite-source light-curve modeling, identifying 12 microlensing candidates with timescales <5 hr (4 high-significance secure candidates) out of >25,000 variable candidates to update planetary/sub-stellar PBH abundance constraints. Complementarily, Toshchenko et al. (Mar 2026) show that PBHs organized into clusters produce complex collective-potential light curves that can evade standard isolated-lens pipelines, affecting—though not wholly eliminating—microlensing bounds.

- **Key data:** hsc_total_exposure_hr: 39.3 (2014, 2017, 2020; ~2 min cadence); hsc_candidates: 12 (<5 hr timescale), 4 secure (from >25,000 variables)
- **EMRF relevance:** Complements LVK sub-solar-mass CBC bounds in mapping viable primordial black hole dark-matter mass windows.
- **Caveats:** Both papers are 2026 arXiv preprints; journal DOIs not yet assigned on arXiv.
- **Citations:**
  - Sugiyama, S., Takada, M., Yasuda, N., & Tominaga, N. (2026), Microlensing constraints on Primordial Black Hole abundance with Subaru Hyper Suprime-Cam observations of Andromeda — [arXiv:2602.05840](https://arxiv.org/abs/2602.05840) *(verification: page-fetched)*
  - Toshchenko, K. A., Baklanov, P. V., Belotsky, K. M., & Blinnikov, S. I. (2026), Microlensing by Cluster of Primordial Black Holes — [arXiv:2603.23412](https://arxiv.org/abs/2603.23412) *(verification: page-fetched)*

### 06. Particle and laboratory physics (Candidate B)

*Search notes:* Searched live web (search_web), arXiv public API (export.arxiv.org), INSPIRE-HEP API (inspirehep.net/api/literature), DataCite API (api.datacite.org), ATLAS public paper pages (atlas.web.cern.ch), CMS public publication pages (cms-results.web.cern.ch), CERN CDS, and NIST CODATA. Verified 40+ arXiv IDs, DOIs, CDS record IDs, and HEPData record IDs/DOIs directly from primary APIs/pages. CRITICAL GAP: HEPData web/JSON endpoints returned HTTP 403 to automated HTTP clients, so individual HEPData archive file listings (specifically whether full pyhf/HistFactory JSON likelihood workspaces or patchsets vs. limit tables are attached) could NOT be programmatically verified and MUST be checked manually in a browser before any Candidate B preregistration. No new 2025-2026 pure H->invisible ATLAS/CMS full Run 2+3 combination paper was found on arXiv (latest ATLAS/CMS Run 2 H->inv combinations remain 2023: arXiv:2301.10731 and arXiv:2303.01214); instead, ATLAS published the Run 3 H->gamma+dark-photon search (arXiv:2606.14362). No new 2025-2026 ALPHA-g antihydrogen gravity measurement paper or post-2022 MICROSCOPE update was found (latest MICROSCOPE final result remains arXiv:2209.15487, PRL 2022). No new Eot-Wash sub-mm torsion-balance data release in 2025-2026 was confirmed beyond the 2026 comprehensive ISL review (arXiv:2605.18212) and neutron-star fifth-force limits (arXiv:2506.19906). Exact CMS/ATLAS Run 3 end-of-run news article slugs returned 404 on HEAD checks and are therefore omitted or cited only via verified search snippets/top-level collaboration portals.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [PART-001](#part-001) | ATLAS Full Run 2 Combination of Higgs Boson Measurements and Interpretations | finding | 2026-08-07 | B-direct |
| [PART-002](#part-002) | CMS Combination and Interpretation of Differential Higgs Boson Production Cross Sections (Run 2) | finding | 2025-04-17 | B-direct |
| [PART-003](#part-003) | CMS Early Run 3 (13.6 TeV) Inclusive and Differential Higgs Cross Sections in 4l and Diphoton Channels | finding | 2025-04-24 | B-helpful |
| [PART-004](#part-004) | ATLAS Off-Shell Higgs Production and Total Width in H* -> ZZ -> 4l Using Neural SBI | finding | 2025-05-22 | B-direct |
| [PART-005](#part-005) | ATLAS Off-Shell Higgs Production and Total Width Constraint in WW -> l nu l nu | finding | 2025-11-28 | B-direct |
| [PART-006](#part-006) | CMS Higgs Boson Total Decay Width Measurement in H -> WW -> e nu mu nu | finding | 2026-05-27 | B-direct |
| [PART-007](#part-007) | CMS Off-Shell Higgs Measurements: Yukawa Couplings, Self-Coupling, Compositeness, and Combined ZZ+WW Width | finding | 2026-12-10 | B-direct |
| [PART-008](#part-008) | ATLAS Full Run 2 + Full Run 3 Measurement of H -> mu+ mu- (447 fb^-1 Total) | finding | 2026-12-07 | B-direct |
| [PART-009](#part-009) | ATLAS Search for Rare Loop-Induced H -> Z gamma Decay (Run 2 + Partial Run 3) | finding | 2026-07-09 | B-direct |
| [PART-010](#part-010) | CMS Search for Rare Loop-Induced H -> Z gamma Decay (Run 2 + Early Run 3) | finding | 2026-09-03 | B-direct |
| [PART-011](#part-011) | ATLAS + CMS Joint Run 2 Combination of Higgs Boson Pair (HH) Production Searches | finding | 2026-02-27 | B-direct |
| [PART-012](#part-012) | ATLAS HH -> bb gamma gamma and CMS Run 3 HH -> bbWW Di-Higgs Searches (13 + 13.6 TeV) | finding | 2026-04-22 | B-direct |
| [PART-013](#part-013) | ATLAS Run 3 Search for Semi-Visible Higgs Decays to a Photon and Dark Photon (H -> gamma gamma_d) | constraint | 2026-06-12 | B-direct |
| [PART-014](#part-014) | CMS-HIG-24-002 Published: Heavy Scalar Resonance X -> ZZ -> 4l with Broad/Narrow Widths & Interference | constraint | 2026-10-08 | B-direct |
| [PART-015](#part-015) | CMS First All-Hadronic Heavy Scalar Search X -> HY -> bbVV (bb4q) Boosted Regime | constraint | 2026-09-05 | B-direct |
| [PART-016](#part-016) | CMS Heavy Resonance Search X -> HY / HH in bbZZ Final States | constraint | 2026-08-11 | B-direct |
| [PART-017](#part-017) | CMS First ZZ/ZH -> bb tau tau Study and High-Mass Spin-0 (X -> ZZ) & Spin-1 (Z' -> ZH) Search | constraint | 2026-07-02 | B-direct |
| [PART-018](#part-018) | ATLAS Heavy Scalar Search X -> S(WW) H(bb) and Non-Resonant HH in bbWW (Single Lepton) | constraint | 2026-11-05 | B-direct |
| [PART-019](#part-019) | ATLAS (199 fb^-1, 13+13.6 TeV) and CMS (132 fb^-1) Heavy Scalar Searches X -> SH/YH in bb gamma gamma | constraint | 2026-05-22 | B-direct |
| [PART-020](#part-020) | CMS Heavy Scalar Resonance Search X -> YH -> bbbb (Run 2) | constraint | 2026-05-04 | B-direct |
| [PART-021](#part-021) | CMS Search for Heavy Scalar/Pseudoscalar Bosons Decaying to ttbar with Interference & Threshold Excess | finding | 2025-12-08 | B-direct |
| [PART-022](#part-022) | ATLAS Heavy Neutral Higgs Boson Search in tau+ tau- (192 fb^-1, 13 + 13.6 TeV) | constraint | 2026-12-04 | B-direct |
| [PART-023](#part-023) | Dark Scalar (Higgs-Portal Mixing) Reinterpretation of LHC Higgs-to-LLP Searches Using Public HEPData | finding | 2025-12-23 | B-direct |
| [PART-024](#part-024) | CMS Low-Mass Diphoton Resonance (10-70 GeV) & ATLAS Exotic H -> 4b/6b and 4tau Scalar Searches | constraint | 2026-08-26 | B-helpful |
| [PART-025](#part-025) | CMS Heavy Neutral Higgs A/H -> ZH (ttZ) & ATLAS Dark Higgs -> HH + MET Searches (Run 2) | constraint | 2025-09-12 | B-helpful |
| [PART-026](#part-026) | LHC Run 3 Conclusion (June 2026), Long Shutdown 3 Start, and HL-LHC Schedule (June 2030) | mission_event | 2026-06-29 | regime-baseline |
| [PART-027](#part-027) | 2026 Update of the European Strategy for Particle Physics (ESPP): FCC-ee Preferred Next Flagship | mission_event | 2026-05-22 | B-helpful |
| [PART-028](#part-028) | LUX-ZEPLIN (LZ) 4.2 Tonne-Year WIMP Search and Low-Energy Electron-Recoil Bounds | constraint | 2025-07-01 | B-helpful |
| [PART-029](#part-029) | LZ Extended Nuclear Recoil Window (up to ~270 keV) Observes 248 keV Candidate Event | observation | 2026-09-02 | B-helpful |
| [PART-030](#part-030) | XENONnT (3.1 t-yr), PandaX-4T (259 d), Combined DIAMX Fit (~8.8 t-yr), & DarkSide-20k vTiles Milestone | constraint | 2025-12-16 | B-helpful |
| [PART-031](#part-031) | Fermilab Muon g-2 Final Result (127 ppb, June 2025) & Theory Initiative 2025 Whitepaper | finding | 2025-06-03 | regime-baseline |
| [PART-032](#part-032) | KATRIN Direct Electron-Antineutrino Mass Upper Limit Improved to < 0.45 eV (Science 2025) | constraint | 2025-04-10 | regime-baseline |
| [PART-033](#part-033) | Short-Range ISL Review (2026), Neutron-Star Scalar Fifth-Force / Higgs-Portal Bound (2025), & Yb Isotope Shifts (2025) | constraint | 2026-09-08 | B-direct |
| [PART-034](#part-034) | Quantum Free-Fall & CSS Space Atom-Interferometer WEP Tests (2026) + CODATA 2022 Publication & 2026 Deadline | finding | 2026-09-02 | regime-baseline |

#### PART-001

**ATLAS Full Run 2 Combination of Higgs Boson Measurements and Interpretations** — ATLAS Collaboration (CERN LHC) · finding · 2026-08-07 · **B-direct**

Comprehensive legacy combination of single-Higgs production and decay measurements (plus combined single- and di-Higgs self-coupling fit, on-/off-shell total width, running b-quark mass, 44 STXS kinematic regions, kappa-framework, and SMEFT interpretations) using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: up to 140 fb^-1). Submitted to Reports on Progress in Physics (118 pages, 49 figures, 26 tables). Numerical outcomes are blinded in sealed_values per EMRF Rule 1.

- **Key data:** sqrt_s: 13 TeV; luminosity: up to 140 fb^-1 (Run 2, 2015-2018); channels_and_observables: Combined single-Higgs production and decay modes; STXS (44 kinematic regions); kappa-framework; single+double Higgs self-coupling; on-/off-shell total width; running b-quark mass; SMEFT; hepdata_record: none indexed in INSPIRE-HEP or ATLAS public page as of 2026-12-25; likelihood_pyhf_status: not yet published on HEPData; paper page shows profile likelihood scan figures only; analysis_code: HIGP-2025-16; cds_record: https://cds.cern.ch/record/2968380
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Supersedes the earlier ATLAS Run 2 Higgs combination used as the baseline in Candidate B's kappa_V/kappa_F and global signal-strength tests. Any future test using this combination requires a new frozen preregistration before unblinding sealed_values and verifying whether a public likelihood/correlation matrix is released upon journal publication.
- **Regimes:** Candidate B Higgs portal, Higgs couplings, Higgs total width, Higgs self-coupling
- **Caveats:** Preprint (submitted to Rep. Prog. Phys., not yet peer-reviewed/published as of 2026-12-25). HEPData record not yet posted.
- **Data:** [ATLAS Public Paper Page (HIGP-2025-16)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2025-16/) — Auxiliary figures/tables (HTTP 200 verified); no HEPData link listed yet
- **Data:** [CERN Document Server Record](https://cds.cern.ch/record/2968380) — Preprint metadata and PDF
- **Citations:**
  - ATLAS Collaboration (2026), Combination of Higgs boson measurements at sqrt(s) = 13 TeV and their interpretations by the ATLAS experiment, HIGP-2025-16, submitted to Rep. Prog. Phys. — [arXiv:2608.07332](https://arxiv.org/abs/2608.07332) *(verification: page-fetched)*

#### PART-002

**CMS Combination and Interpretation of Differential Higgs Boson Production Cross Sections (Run 2)** — CMS Collaboration (CERN LHC) · finding · 2025-04-17 · **B-direct**

Combined fiducial and full-phase-space differential Higgs production cross-section measurements across four decay channels (gamma gamma, ZZ(*), WW(*), tau tau) using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Includes total Higgs production cross section (from gamma gamma and ZZ) and interpretations in the kappa-framework and SMEFT. Published in JHEP 04 (2026) 093. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channels: H -> gamma gamma, ZZ(*), WW(*), tau tau (total sigma from gamma gamma and ZZ); interpretations: kappa-framework and SMEFT; hepdata_record: ins2913615 (DOI: 10.17182/hepdata.156816); likelihood_pyhf_status: HEPData record confirmed via INSPIRE-HEP and CMS page; pyhf/workspace JSON contents unconfirmed due to HEPData HTTP 403; analysis_code: HIG-23-013; cds_record: https://cds.cern.ch/record/2930355
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Complements ATLAS coupling/signal-strength contours with CMS Run 2 combined differential cross sections and kappa/SMEFT constraints across four major decay modes. Must remain blinded until a preregistered CMS cross-check.
- **Regimes:** Candidate B Higgs portal, Higgs couplings, differential cross sections
- **Caveats:** Peer-reviewed (JHEP 04 (2026) 093). HEPData internal file list could not be inspected automatically.
- **Data:** [HEPData Record (ins2913615)](https://www.hepdata.net/record/ins2913615) — DOI 10.17182/hepdata.156816; verify workspace/covariance files manually (HTTP 403 to automated client)
- **Data:** [CMS Public Results Page (HIG-23-013)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-23-013/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Combination and interpretation of differential Higgs boson production cross sections in proton-proton collisions at sqrt(s) = 13 TeV, JHEP 04 (2026) 093. — [doi:10.1007/JHEP04(2026)093](https://doi.org/10.1007/JHEP04(2026)093) — [arXiv:2504.13081](https://arxiv.org/abs/2504.13081) *(verification: page-fetched)*

#### PART-003

**CMS Early Run 3 (13.6 TeV) Inclusive and Differential Higgs Cross Sections in 4l and Diphoton Channels** — CMS Collaboration (CERN LHC) · finding · 2025-04-24 · **B-helpful**

Paired CMS Run 3 2022 pp collision measurements at sqrt(s) = 13.6 TeV (luminosity: 34.7 fb^-1) in the H -> ZZ -> 4l (HIG-24-013, JHEP 05 (2025) 079) and H -> gamma gamma (HIG-23-014, JHEP 09 (2025) 070) channels. Both report inclusive and differential fiducial cross sections (p_T, rapidity, jet multiplicity, leading-jet p_T). Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13.6 TeV (2022 Run 3); luminosity: 34.7 fb^-1; channels: H -> ZZ -> 4l (e, mu) and H -> gamma gamma; hepdata_records: ins2872501 / DOI 10.17182/hepdata.156616 (HIG-24-013, 4l) and ins2915441 / DOI 10.17182/hepdata.157577 (HIG-23-014, gamma gamma); likelihood_pyhf_status: HEPData records confirmed via INSPIRE-HEP; file contents unconfirmed (HTTP 403); analysis_codes: HIG-24-013; HIG-23-014
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** First peer-reviewed 13.6 TeV Run 3 differential Higgs baselines in the two cleanest mass-resolution channels; useful as an energy-scaling baseline before full Run 3 combinations arrive.
- **Regimes:** Candidate B Higgs portal, Run 3 13.6 TeV baseline
- **Caveats:** Early 2022 Run 3 dataset only (34.7 fb^-1); large statistical uncertainties relative to full Run 2 (138 fb^-1). Both peer-reviewed.
- **Data:** [HEPData Record (HIG-24-013, 4l)](https://www.hepdata.net/record/ins2872501) — Data tables (verify archive contents manually)
- **Data:** [HEPData Record (HIG-23-014, gamma gamma)](https://www.hepdata.net/record/ins2915441) — Data tables (verify archive contents manually)
- **Citations:**
  - CMS Collaboration (2025), Measurements of Higgs boson production cross section in the four-lepton final state in proton-proton collisions at sqrt(s) = 13.6 TeV, JHEP 05 (2025) 079 (erratum JHEP 09 (2026) 167). — [doi:10.1007/JHEP05(2025)079](https://doi.org/10.1007/JHEP05(2025)079) — [arXiv:2501.14849](https://arxiv.org/abs/2501.14849) *(verification: page-fetched)*
  - CMS Collaboration (2025), Measurements of inclusive and differential Higgs boson production cross sections at sqrt(s) = 13.6 TeV in the H -> gamma gamma decay channel, JHEP 09 (2025) 070. — [doi:10.1007/JHEP09(2025)070](https://doi.org/10.1007/JHEP09(2025)070) — [arXiv:2504.17755](https://arxiv.org/abs/2504.17755) *(verification: page-fetched)*

#### PART-004

**ATLAS Off-Shell Higgs Production and Total Width in H* -> ZZ -> 4l Using Neural SBI** — ATLAS Collaboration (CERN LHC) · finding · 2025-05-22 · **B-direct**

Measurement of off-shell Higgs boson production in H* -> ZZ -> 4l using neural simulation-based inference (per-event likelihood ratios built with neural networks) on Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 140 fb^-1), superseding the prior ATLAS 4l off-shell result. Also combines with ATLAS ZZ -> 2l2nu and on-shell measurements to constrain Gamma_H. Published in Rep. Prog. Phys. 88 (2025) 057803. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 140 fb^-1 (Run 2); channel: H* -> ZZ -> 4l (combined with ZZ -> 2l2nu and on-shell for width); method: Neural simulation-based inference (per-event neural likelihood ratios); hepdata_record: 156805 / ins2854934 (DOI: 10.17182/hepdata.156805); likelihood_pyhf_status: DataCite metadata for HEPData 156805 explicitly mentions 'likelihood'; exact pyhf/JSON contents unconfirmed (HTTP 403); analysis_code: HIGP-2024-14; cds_record: https://cds.cern.ch/record/2918628
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Directly constrains the Higgs total decay width Gamma_H, a key complementary observable for Candidate B Higgs-portal mixing and invisible/non-SM width budgets (alongside loop-width and interference modeling).
- **Regimes:** Candidate B Higgs portal, Higgs total width, off-shell Higgs
- **Caveats:** Peer-reviewed (Rep. Prog. Phys. 88 (2025) 057803). Off-shell width inference assumes identical on-/off-shell coupling scaling; check model-dependence before using in a portal fit.
- **Data:** [HEPData Record (156805 / ins2854934)](https://www.hepdata.net/record/156805) — DOI 10.17182/hepdata.156805 (DataCite verified); check likelihood tables manually
- **Data:** [ATLAS Public Paper Page (HIGP-2024-14)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2024-14/) — Auxiliary figures/tables (HTTP 200 verified)
- **Citations:**
  - ATLAS Collaboration (2025), Measurement of off-shell Higgs boson production in the H* -> ZZ -> 4l decay channel using a neural simulation-based inference technique in 13 TeV pp collisions with the ATLAS detector, Rep. Prog. Phys. 88 (2025) 057803. — [doi:10.1088/1361-6633/adcd9a](https://doi.org/10.1088/1361-6633/adcd9a) — [arXiv:2412.01548](https://arxiv.org/abs/2412.01548) *(verification: page-fetched)*

#### PART-005

**ATLAS Off-Shell Higgs Production and Total Width Constraint in WW -> l nu l nu** — ATLAS Collaboration (CERN LHC) · finding · 2025-11-28 · **B-direct**

Measurement of off-shell Higgs boson production in H* -> WW -> l nu l nu using neural-network classifiers on Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 140 fb^-1), combined with on-shell WW measurements to bound the Higgs boson total width. Published in Phys. Lett. B 870 (2025) 139898. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 140 fb^-1 (Run 2); channel: H* -> WW -> l nu l nu (lepton flavor, jet multiplicity, NN classifiers); hepdata_record: 157579 (linked on ATLAS HIGP-2024-05 page; DataCite DOI returned 404, verify manually); likelihood_pyhf_status: ATLAS page displays 2D profile likelihood contours for (mu_ggF_off, mu_EW_off) and R_gg/R_VV; HEPData file contents unconfirmed (HTTP 403); analysis_code: HIGP-2024-05; cds_record: https://cds.cern.ch/record/2929871
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Independent WW-channel off-shell constraint on Gamma_H complementing ZZ->4l; directly relevant to Candidate B total-width and off-shell interference modeling.
- **Regimes:** Candidate B Higgs portal, Higgs total width, off-shell Higgs
- **Caveats:** Peer-reviewed (Phys. Lett. B 870 (2025) 139898). Note DataCite lookup for 10.17182/hepdata.157579 returned 404 even though ATLAS links hepdata.net/record/157579/.
- **Data:** [HEPData Record (157579)](https://www.hepdata.net/record/157579/) — Linked directly from ATLAS HIGP-2024-05 page (verify archive contents manually)
- **Data:** [ATLAS Public Paper Page (HIGP-2024-05)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2024-05/) — Auxiliary figures/tables (HTTP 200 verified)
- **Citations:**
  - ATLAS Collaboration (2025), Constraining off-shell Higgs boson production and the Higgs boson total width using WW -> l nu l nu final states with the ATLAS detector, Phys. Lett. B 870 (2025) 139898. — [doi:10.1016/j.physletb.2025.139898](https://doi.org/10.1016/j.physletb.2025.139898) — [arXiv:2504.07710](https://arxiv.org/abs/2504.07710) *(verification: page-fetched)*

#### PART-006

**CMS Higgs Boson Total Decay Width Measurement in H -> WW -> e nu mu nu** — CMS Collaboration (CERN LHC) · finding · 2026-05-27 · **B-direct**

Determination of the Higgs boson total decay width from the ratio of off- to on-shell H -> WW -> e nu mu nu production using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Published in Phys. Rev. D 113 (2026) 092014. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: H -> WW -> e nu mu nu (off-shell/on-shell ratio); hepdata_record: ins3098825 (DOI: 10.17182/hepdata.165422); likelihood_pyhf_status: HEPData record/DOI verified via INSPIRE-HEP and DataCite; internal workspace format unconfirmed (HTTP 403); analysis_code: HIG-24-011; cds_record: https://cds.cern.ch/record/2952151
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** CMS counterpart to ATLAS WW off-shell total-width measurement, providing a major precision upgrade over the previous CMS WW-channel width determination.
- **Regimes:** Candidate B Higgs portal, Higgs total width, off-shell Higgs
- **Caveats:** Peer-reviewed (Phys. Rev. D 113 (2026) 092014). HEPData internal file list unconfirmed due to HTTP 403.
- **Data:** [HEPData Record (ins3098825)](https://www.hepdata.net/record/ins3098825) — DOI 10.17182/hepdata.165422 (DataCite verified)
- **Data:** [CMS Public Results Page (HIG-24-011)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-24-011/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Measurement of the Higgs boson total decay width using the H -> WW -> e nu mu nu decay channel in proton-proton collisions at sqrt(s) = 13 TeV, Phys. Rev. D 113 (2026) 092014. — [doi:10.1103/rny9-zby1](https://doi.org/10.1103/rny9-zby1) — [arXiv:2601.05168](https://arxiv.org/abs/2601.05168) *(verification: page-fetched)*

#### PART-007

**CMS Off-Shell Higgs Measurements: Yukawa Couplings, Self-Coupling, Compositeness, and Combined ZZ+WW Width** — CMS Collaboration (CERN LHC) · finding · 2026-12-10 · **B-direct**

Post-Oct-2026 published off-shell Higgs analysis in the four-lepton channel using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1), including the first direct test of composite Higgs models, SMEFT gluon-fusion tests, first off-shell self-coupling constraint, light-quark Yukawa bounds, BSM-relaxed width constraints, and a combined H->ZZ + H->WW width measurement. Published in Phys. Rev. D 114 (2026) 112013. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: H* -> ZZ -> 4l, combined with H -> WW for Gamma_H; bsm_interpretations: Composite Higgs scale, SMEFT ggF, off-shell self-coupling, light-quark Yukawas, BSM loop/coupling-relaxed Gamma_H; hepdata_record: ins3183548 (DOI: 10.17182/hepdata.181167); likelihood_pyhf_status: HEPData record/DOI verified via CMS page and DataCite; internal workspace format unconfirmed (HTTP 403); analysis_code: HIG-25-003; cds_record: https://cds.cern.ch/record/2967514
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Especially valuable for Candidate B because it explicitly relaxes SM-like loop and coupling assumptions when bounding Gamma_H (accounting for both light and heavy particles in the ggF loop and modified vector couplings) — directly aligned with Candidate B's loop-width next gate.
- **Regimes:** Candidate B Higgs portal, Higgs total width, off-shell Higgs, compositeness
- **Caveats:** Peer-reviewed (Phys. Rev. D 114 (2026) 112013, published after repo's 2026-10-12 review). INSPIRE record lacked final DOI at fetch time, but arXiv v3 lists PRD 114 (2026) 112013 / DOI 10.1103/bpgj-ddf9.
- **Data:** [HEPData Record (ins3183548)](https://www.hepdata.net/record/ins3183548) — DOI 10.17182/hepdata.181167 (DataCite verified)
- **Data:** [CMS Public Results Page (HIG-25-003)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-25-003/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Off-shell Higgs boson measurements: Yukawa couplings, self-coupling, compositeness, and width, Phys. Rev. D 114 (2026) 112013. — [doi:10.1103/bpgj-ddf9](https://doi.org/10.1103/bpgj-ddf9) — [arXiv:2607.23352](https://arxiv.org/abs/2607.23352) *(verification: page-fetched)*

#### PART-008

**ATLAS Full Run 2 + Full Run 3 Measurement of H -> mu+ mu- (447 fb^-1 Total)** — ATLAS Collaboration (CERN LHC) · finding · 2026-12-07 · **B-direct**

Landmark post-Oct-2026 measurement of the rare second-generation Yukawa decay H -> mu+ mu- combining the full LHC Run 3 dataset at sqrt(s) = 13.6 TeV (luminosity: 307 fb^-1) with the full Run 2 dataset at sqrt(s) = 13 TeV (luminosity: 140 fb^-1; combined 447 fb^-1). Supersedes the earlier July 2025 partial Run 3 ATLAS evidence paper (arXiv:2507.03595, PRL 135 (2025) 231802, luminosity: 165 fb^-1 Run 3 + 140 fb^-1 Run 2). Submitted to Rep. Prog. Phys. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV (Run 2) + 13.6 TeV (full Run 3); luminosity: 140 fb^-1 (Run 2) + 307 fb^-1 (full Run 3) = 447 fb^-1 combined; channel: H -> mu+ mu-; hepdata_record: none indexed as of 2026-12-25; analysis_code: HIGP-2025-20; cds_record: https://cds.cern.ch/record/2976845
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** First full Run 3 Higgs decay precision measurement, directly constraining universal Higgs-portal dilution of branching ratios and second-generation Yukawa couplings under a new frozen preregistration.
- **Regimes:** Candidate B Higgs portal, rare Higgs decays, Run 3 full dataset
- **Caveats:** Preprint (submitted to Rep. Prog. Phys., Dec 2026). Supersedes arXiv:2507.03595 (PRL 135 (2025) 231802).
- **Data:** [ATLAS Public Paper Page (HIGP-2025-20)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2025-20/) — Auxiliary figures/tables (HTTP 200 verified)
- **Data:** [CERN Document Server Record](https://cds.cern.ch/record/2976845) — Preprint PDF
- **Citations:**
  - ATLAS Collaboration (2026), Measurement of the H -> mu+ mu- decay in pp collisions with the ATLAS detector, HIGP-2025-20, submitted to Rep. Prog. Phys. — [arXiv:2612.11444](https://arxiv.org/abs/2612.11444) *(verification: page-fetched)*
  - ATLAS Collaboration (2025), Evidence for the dimuon decay of the Higgs boson in pp collisions with the ATLAS detector, Phys. Rev. Lett. 135 (2025) 231802 [superseded partial Run 3 milestone]. — [doi:10.1103/gzdh-p159](https://doi.org/10.1103/gzdh-p159) — [arXiv:2507.03595](https://arxiv.org/abs/2507.03595) *(verification: page-fetched)*

#### PART-009

**ATLAS Search for Rare Loop-Induced H -> Z gamma Decay (Run 2 + Partial Run 3)** — ATLAS Collaboration (CERN LHC) · finding · 2026-07-09 · **B-direct**

Search for the rare loop-induced decay H -> Z gamma (Z -> l+ l-, l = e, mu) combining Run 3 pp collision data at sqrt(s) = 13.6 TeV (luminosity: 165 fb^-1, 2022-2024) with Run 2 data at sqrt(s) = 13 TeV (luminosity: 140 fb^-1; total 305 fb^-1). Published in Phys. Lett. B 876 (2026) 140313. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV (Run 2) + 13.6 TeV (2022-2024 Run 3); luminosity: 140 fb^-1 + 165 fb^-1 = 305 fb^-1; channel: H -> Z gamma -> l+ l- gamma (l = e, mu); hepdata_record: none indexed as of 2026-12-25; analysis_code: HIGP-2024-19; cds_record: https://cds.cern.ch/record/2938358
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Loop-induced rare Higgs decay sensitive to new charged states in loops and universal Higgs-portal coupling rescaling; directly informs loop-level follow-up checks for Candidate B.
- **Regimes:** Candidate B Higgs portal, rare Higgs decays, loop-induced decays
- **Caveats:** Peer-reviewed (Phys. Lett. B 876 (2026) 140313). No dedicated new ATLAS+CMS H->Zgamma combination paper was found in 2025-2026 (prior joint combo remains 2023/2024).
- **Data:** [ATLAS Public Paper Page (HIGP-2024-19)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2024-19/) — Auxiliary figures/tables (HTTP 200 verified); profiled likelihood scan figures
- **Citations:**
  - ATLAS Collaboration (2026), Search for the Higgs boson decay to a Z boson and a photon in pp collisions at sqrt(s) = 13 TeV and 13.6 TeV with the ATLAS detector, Phys. Lett. B 876 (2026) 140313. — [doi:10.1016/j.physletb.2026.140313](https://doi.org/10.1016/j.physletb.2026.140313) — [arXiv:2507.12598](https://arxiv.org/abs/2507.12598) *(verification: page-fetched)*

#### PART-010

**CMS Search for Rare Loop-Induced H -> Z gamma Decay (Run 2 + Early Run 3)** — CMS Collaboration (CERN LHC) · finding · 2026-09-03 · **B-direct**

Search for H -> Z gamma (Z -> l+ l-, l = e, mu) using combined pp collision data at sqrt(s) = 13 and 13.6 TeV (luminosity: 200 fb^-1 total). Separately optimizes ggF, VBF, and associated-production channels with a simultaneous fit to the l+ l- gamma invariant mass spectrum. Submitted to Physics Letters B. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 and 13.6 TeV; luminosity: 200 fb^-1 combined; channel: H -> Z gamma -> l+ l- gamma (ggF, VBF, VH categories); hepdata_record: ins3200158 (DOI: 10.17182/hepdata.181166); likelihood_pyhf_status: HEPData record confirmed via INSPIRE-HEP and CMS page; workspace contents unconfirmed (HTTP 403); analysis_code: HIG-25-010; cds_record: https://cds.cern.ch/record/2970173
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** CMS counterpart to ATLAS H->Zgamma Run 2+3 update, pairing cleanly with ATLAS HIGP-2024-19 for future loop-sensitive Higgs-portal checks.
- **Regimes:** Candidate B Higgs portal, rare Higgs decays, loop-induced decays
- **Caveats:** Preprint (submitted to Phys. Lett. B). Uses partial Run 3 dataset combined with Run 2.
- **Data:** [HEPData Record (ins3200158)](https://www.hepdata.net/record/ins3200158) — DOI 10.17182/hepdata.181166; verify contents manually
- **Data:** [CMS Public Results Page (HIG-25-010)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-25-010/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Search for the rare Higgs boson decay H -> Z gamma in proton-proton collisions at sqrt(s) = 13 and 13.6 TeV, HIG-25-010, submitted to Phys. Lett. B. — [arXiv:2609.04402](https://arxiv.org/abs/2609.04402) *(verification: page-fetched)*

#### PART-011

**ATLAS + CMS Joint Run 2 Combination of Higgs Boson Pair (HH) Production Searches** — ATLAS and CMS Collaborations (CERN LHC) · finding · 2026-02-27 · **B-direct**

Landmark joint ATLAS+CMS combination of non-resonant Higgs boson pair (HH) searches using full LHC Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 126-140 fb^-1 per experiment). Extracts combined HH signal strength and constraints on trilinear self-coupling kappa_lambda and quartic HHVV coupling kappa_2V. Published in Phys. Rev. Lett. 137 (2026) 131803. Builds on individual combos including CMS HIG-20-011 (arXiv:2510.07527, J. Phys. G 53 (2026) 095001, HEPData ins3065780). Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV (Run 2); luminosity: 126-140 fb^-1 per experiment; parameters: Inclusive HH signal strength mu_HH; kappa_lambda; kappa_2V; hepdata_record: ins3124422 (joint combo); ins3065780 / DOI 10.17182/hepdata.165282 (CMS-only HIG-20-011); likelihood_pyhf_status: HEPData link confirmed on ATLAS HIGP-2025-18 page; internal workspace contents unconfirmed (HTTP 403); analysis_codes: HIGP-2025-18 (joint); HIG-20-011 (CMS); cds_record: https://cds.cern.ch/record/2955492
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Strongest LHC Run 2 constraints on Higgs trilinear self-coupling and HHVV quartic coupling, which directly constrain scalar-singlet/Higgs-portal potentials and mixing-induced shifts in lambda_3 and kappa_2V.
- **Regimes:** Candidate B Higgs portal, di-Higgs / HH, Higgs self-coupling
- **Caveats:** Peer-reviewed (PRL 137 (2026) 131803). Run 2 only; Run 3 HH results are arriving separately.
- **Data:** [HEPData Record (ATLAS+CMS HH Combo, ins3124422)](https://www.hepdata.net/record/ins3124422) — Linked directly from ATLAS HIGP-2025-18 page (verify contents manually)
- **Data:** [ATLAS Public Paper Page (HIGP-2025-18)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2025-18/) — Auxiliary figures/likelihood scan plots (HTTP 200 verified)
- **Data:** [HEPData Record (CMS HH Combo, ins3065780)](https://www.hepdata.net/record/ins3065780) — DOI 10.17182/hepdata.165282 (DataCite verified)
- **Citations:**
  - ATLAS and CMS Collaborations (2026), Combination of ATLAS and CMS searches for Higgs boson pair production at sqrt(s) = 13 TeV, Phys. Rev. Lett. 137 (2026) 131803. — [doi:10.1103/27s7-2frt](https://doi.org/10.1103/27s7-2frt) — [arXiv:2602.23991](https://arxiv.org/abs/2602.23991) *(verification: page-fetched)*
  - CMS Collaboration (2026), Combination of searches for nonresonant Higgs boson pair production in proton-proton collisions at sqrt(s) = 13 TeV, J. Phys. G 53 (2026) 095001. — [doi:10.1088/1361-6471/ae8ff1](https://doi.org/10.1088/1361-6471/ae8ff1) — [arXiv:2510.07527](https://arxiv.org/abs/2510.07527) *(verification: page-fetched)*

#### PART-012

**ATLAS HH -> bb gamma gamma and CMS Run 3 HH -> bbWW Di-Higgs Searches (13 + 13.6 TeV)** — ATLAS and CMS Collaborations (CERN LHC) · finding · 2026-04-22 · **B-direct**

First major Run 2+3 and Run 3-only di-Higgs measurements: ATLAS HH -> b bbar gamma gamma combines sqrt(s) = 13 TeV (luminosity: 140 fb^-1) and 13.6 TeV (luminosity: 168 fb^-1; total 308 fb^-1, Phys. Lett. B 876 (2026) 140280), while CMS performs the first 13.6 TeV HH -> b bbar WW (dilepton) search (luminosity: 62 fb^-1, 2022-2023, JHEP 08 (2026) 019). Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 and 13.6 TeV (ATLAS); 13.6 TeV (CMS); luminosity: ATLAS 308 fb^-1 (140+168 fb^-1); CMS 62 fb^-1 (2022-2023); channels: HH -> bb gamma gamma (ATLAS); HH -> bbWW -> bb l nu l nu (CMS); hepdata_records: 160696 / ins2943676 (DOI: 10.17182/hepdata.160696, ATLAS); ins3139023 (CMS); likelihood_pyhf_status: HEPData records verified via DataCite/INSPIRE-HEP; internal workspace contents unconfirmed (HTTP 403); analysis_codes: HIGP-2025-10 (ATLAS); CMS-HIG-25-018 (CMS)
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Extends di-Higgs sensitivity into Run 3 (13.6 TeV), setting single-channel bounds competitive with the entire Run 2 ATLAS+CMS HH combination.
- **Regimes:** Candidate B Higgs portal, di-Higgs / HH, Run 3 13.6 TeV
- **Caveats:** Both peer-reviewed in 2026. Only partial Run 3 luminosities (168 and 62 fb^-1) used so far.
- **Data:** [HEPData Record (ATLAS HIGP-2025-10, 160696)](https://www.hepdata.net/record/160696) — DOI 10.17182/hepdata.160696 (DataCite verified)
- **Data:** [HEPData Record (CMS HIG-25-018, ins3139023)](https://www.hepdata.net/record/ins3139023) — Linked via INSPIRE-HEP
- **Citations:**
  - ATLAS Collaboration (2026), Study of Higgs boson pair production in the HH -> bb gamma gamma final state with 308 fb^-1 of data collected at sqrt(s) = 13 TeV and 13.6 TeV by the ATLAS experiment, Phys. Lett. B 876 (2026) 140280. — [doi:10.1016/j.physletb.2026.140280](https://doi.org/10.1016/j.physletb.2026.140280) — [arXiv:2507.03495](https://arxiv.org/abs/2507.03495) *(verification: page-fetched)*
  - CMS Collaboration (2026), Search for Higgs boson pair production in the bbWW decay channel with two leptons in the final state using proton-proton collision data at sqrt(s) = 13.6 TeV, JHEP 08 (2026) 019. — [doi:10.1007/JHEP08(2026)019](https://doi.org/10.1007/JHEP08(2026)019) — [arXiv:2604.02127](https://arxiv.org/abs/2604.02127) *(verification: page-fetched)*

#### PART-013

**ATLAS Run 3 Search for Semi-Visible Higgs Decays to a Photon and Dark Photon (H -> gamma gamma_d)** — ATLAS Collaboration (CERN LHC) · constraint · 2026-06-12 · **B-direct**

Search for semi-visible Higgs boson decays into a photon and missing transverse momentum (interpreted as H -> gamma + dark photon gamma_d) in gluon-gluon fusion using a novel low-threshold 2023 trigger on Run 3 pp collision data at sqrt(s) = 13.6 TeV (luminosity: 135 fb^-1, 2023-2024), combined with prior Run 2 searches. Published in JHEP 10 (2026) 270. Note: no new pure H -> invisible Run 2+3 paper was found in 2025-2026. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13.6 TeV (2023-2024 Run 3) + Run 2 combo; luminosity: 135 fb^-1 (Run 3); channel: H -> gamma + p_T^miss (ggF, benchmark H -> gamma gamma_d); hepdata_record: none indexed in INSPIRE-HEP as of 2026-12-25; cds_record: https://cds.cern.ch/record/2963854
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Closest 2025-2026 Run 3 LHC probe of Higgs decays to hidden/invisible sectors (portal DM link) while full Run 3 pure H->invisible combinations remain pending.
- **Regimes:** Candidate B Higgs portal, H -> invisible / hidden sector, dark photon
- **Caveats:** Peer-reviewed (JHEP 10 (2026) 270). Targets semi-visible photon + MET rather than fully invisible H -> 4nu/DM-DM. Reinterpreted for massive dark photons (0-70 GeV) in arXiv:2609.24527.
- **Data:** [CERN Document Server Record](https://cds.cern.ch/record/2963854) — Paper PDF and metadata
- **Citations:**
  - ATLAS Collaboration (2026), Search for dark photons from Higgs boson decays in the gluon-gluon fusion channel in proton-proton collisions at sqrt(s) = 13.6 TeV with the ATLAS detector, JHEP 10 (2026) 270. — [doi:10.1007/JHEP10(2026)270](https://doi.org/10.1007/JHEP10(2026)270) — [arXiv:2606.14362](https://arxiv.org/abs/2606.14362) *(verification: page-fetched)*
  - Ahmed et al. (2026), Probing Massive Invisible Dark Photons in Higgs Decays via Gluon-Gluon Fusion at ATLAS Run 3 [pheno reinterpretation]. — [arXiv:2609.24527](https://arxiv.org/abs/2609.24527) *(verification: page-fetched)*

#### PART-014

**CMS-HIG-24-002 Published: Heavy Scalar Resonance X -> ZZ -> 4l with Broad/Narrow Widths & Interference** — CMS Collaboration (CERN LHC) · constraint · 2026-10-08 · **B-direct**

Published JHEP version of CMS-HIG-24-002 (already used as a Candidate B input in EMRF) searching for a new heavy scalar resonance X -> ZZ -> 4l (l = e, mu) across masses 130 GeV to 3 TeV in ggF and VBF production using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Explicitly models both narrow- and broad-width scenarios, including signal-background interference among the heavy resonance, the 125 GeV Higgs, and the continuum. Published in JHEP 10 (2026) 006. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: X -> ZZ -> 4l (l = e, mu), ggF and VBF; mass_range: 130 GeV to 3 TeV; width_scenarios: Narrow- and broad-width scenarios; interference with H(125) and continuum included for broad width; hepdata_record: ins3161000 (DOI: 10.17182/hepdata.172455); likelihood_pyhf_status: HEPData record/DOI verified via INSPIRE-HEP, CMS page, and DataCite; confirm manually whether full statistical model/2D mass-width scans or only 1D limit tables are archived (HTTP 403); analysis_code: HIG-24-002; cds_record: https://cds.cern.ch/record/2963293
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** HIGHEST PRIORITY for Candidate B's exact next gate ('interference, loop widths, or a published resonance statistical model / qualified resonance likelihood'): now peer-reviewed with an official HEPData DOI (10.17182/hepdata.172455) and explicit broad-width interference modeling.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, X -> ZZ -> 4l, interference
- **Caveats:** Peer-reviewed (JHEP 10 (2026) 006). DataCite abstract returned no explicit pyhf/workspace tag; verify actual files in browser before preregistering a likelihood test.
- **Data:** [HEPData Record (ins3161000)](https://www.hepdata.net/record/ins3161000) — DOI 10.17182/hepdata.172455 (DataCite verified); manual browser check required for workspace/likelihood JSON
- **Data:** [CMS Public Results Page (HIG-24-002)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-24-002/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Search for a new heavy scalar resonance decaying to a pair of Z bosons in the four-lepton final state in proton-proton collisions at sqrt(s) = 13 TeV, JHEP 10 (2026) 006. — [doi:10.1007/JHEP10(2026)006](https://doi.org/10.1007/JHEP10(2026)006) — [arXiv:2605.26462](https://arxiv.org/abs/2605.26462) *(verification: page-fetched)*

#### PART-015

**CMS First All-Hadronic Heavy Scalar Search X -> HY -> bbVV (bb4q) Boosted Regime** — CMS Collaboration (CERN LHC) · constraint · 2026-09-05 · **B-direct**

First LHC search for heavy scalar resonances X -> H(bb) Y(VV -> 4q, V = W/Z) in the Lorentz-boosted all-hadronic bb4q final state using an attention-based Particle Transformer jet tagger on Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Scans m_X in 900-4000 GeV and m_Y in 60-2800 GeV. Published in JHEP 08 (2026) 050. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: X -> H(bb) Y(VV -> 4q), V = W or Z (boosted); mass_range: m_X: 900-4000 GeV; m_Y: 60-2800 GeV; hepdata_record: ins3113709 (DOI: 10.17182/hepdata.167732); likelihood_pyhf_status: HEPData record/DOI verified via INSPIRE-HEP and DataCite; internal workspace contents unconfirmed (HTTP 403); analysis_code: B2G-23-007; cds_record: https://cds.cern.ch/record/2953726
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Opens the multi-TeV heavy scalar cascade channel X -> H Y(VV) with HEPData record; complements leptonic X -> ZZ and single-scalar searches for extended-scalar interpretations.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, X -> HH / HY / VV
- **Caveats:** Peer-reviewed (JHEP 08 (2026) 050). Cascade X -> HY topology (also covers Y ~ H if kinematically matched).
- **Data:** [HEPData Record (ins3113709)](https://www.hepdata.net/record/ins3113709) — DOI 10.17182/hepdata.167732 (DataCite verified)
- **Data:** [CMS Public Results Page (B2G-23-007)](https://cms-results.web.cern.ch/cms-results/public-results/publications/B2G-23-007/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Search for heavy scalar resonances decaying to Lorentz-boosted Higgs and Higgs-like bosons in the bb4q final state at sqrt(s) = 13 TeV, JHEP 08 (2026) 050. — [doi:10.1007/JHEP08(2026)050](https://doi.org/10.1007/JHEP08(2026)050) — [arXiv:2602.00273](https://arxiv.org/abs/2602.00273) *(verification: page-fetched)*

#### PART-016

**CMS Heavy Resonance Search X -> HY / HH in bbZZ Final States** — CMS Collaboration (CERN LHC) · constraint · 2026-08-11 · **B-direct**

Search for a new heavy resonance X decaying to H + Y (including the resonant HH case) in bbZZ final states (H -> bb, other H/Y -> ZZ with one Z -> ll and one Z -> qq or nu nu) using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Uses Lorentz-boosted categorization and ML discriminants in a simultaneous fit. Published in Phys. Rev. D 114 (2026) 032001. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: X -> HY / HH -> bbZZ (one Z leptonic, one Z -> qq or nu nu); hepdata_record: ins3122096 (DOI: 10.17182/hepdata.167417); likelihood_pyhf_status: HEPData record/DOI verified via INSPIRE-HEP and DataCite; internal workspace contents unconfirmed (HTTP 403); analysis_code: B2G-24-022; cds_record: https://cds.cern.ch/record/2955185
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Directly constrains resonant X -> HH and X -> HY in bbZZ with a published HEPData record, complementing X -> ZZ -> 4l and X -> bbWW.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, X -> HH / HY
- **Caveats:** Peer-reviewed (Phys. Rev. D 114 (2026) 032001).
- **Data:** [HEPData Record (ins3122096)](https://www.hepdata.net/record/ins3122096) — DOI 10.17182/hepdata.167417 (DataCite verified)
- **Data:** [CMS Public Results Page (B2G-24-022)](https://cms-results.web.cern.ch/cms-results/public-results/publications/B2G-24-022/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Search for a new resonance decaying to a Higgs boson and a scalar boson in events with two b jets and two Z bosons in proton-proton collisions at sqrt(s) = 13 TeV, Phys. Rev. D 114 (2026) 032001. — [doi:10.1103/1b65-rblz](https://doi.org/10.1103/1b65-rblz) — [arXiv:2602.18223](https://arxiv.org/abs/2602.18223) *(verification: page-fetched)*

#### PART-017

**CMS First ZZ/ZH -> bb tau tau Study and High-Mass Spin-0 (X -> ZZ) & Spin-1 (Z' -> ZH) Search** — CMS Collaboration (CERN LHC) · constraint · 2026-07-02 · **B-direct**

First LHC measurement probing SM ZZ and ZH production in the bb tau tau final state alongside BSM searches for heavy spin-0 resonances X -> ZZ (mass range 0.2-5 TeV) and spin-1 resonances Z' -> ZH (mass range 0.5-6 TeV) using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: ZZ/ZH -> bb tau tau; resonant X -> ZZ (spin-0) and Z' -> ZH (spin-1); mass_range: X -> ZZ: 0.2-5 TeV; Z' -> ZH: 0.5-6 TeV; hepdata_record: ins3177277; likelihood_pyhf_status: HEPData record verified via INSPIRE-HEP; internal workspace contents unconfirmed (HTTP 403); cds_record: https://cds.cern.ch/record/2966063
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Extends heavy spin-0 X -> ZZ coverage all the way to 5 TeV (above CMS-HIG-24-002's 3 TeV ceiling) with a HEPData record; directly relevant to high-mass scalar resonance bounds.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, X -> ZZ
- **Caveats:** Preprint (no journal DOI in INSPIRE-HEP as of 2026-12-25). Verify peer-review status and HEPData tables manually.
- **Data:** [HEPData Record (ins3177277)](https://www.hepdata.net/record/ins3177277) — Linked via INSPIRE-HEP (verify contents manually)
- **Data:** [CERN Document Server Record](https://cds.cern.ch/record/2966063) — Preprint metadata and PDF
- **Citations:**
  - CMS Collaboration (2026), Study of ZZ and ZH production in the bb tau tau final state and search for high-mass spin-0 and spin-1 resonances in proton-proton collisions at sqrt(s) = 13 TeV. — [arXiv:2607.01589](https://arxiv.org/abs/2607.01589) *(verification: page-fetched)*

#### PART-018

**ATLAS Heavy Scalar Search X -> S(WW) H(bb) and Non-Resonant HH in bbWW (Single Lepton)** — ATLAS Collaboration (CERN LHC) · constraint · 2026-11-05 · **B-direct**

Post-Oct-2026 ATLAS search for non-resonant HH and resonant heavy scalar cascades X -> SH (S -> W+W-, H -> bb, single-lepton WW* -> l nu q qbar) using full Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 140 fb^-1). Scans m_X in 350-3000 GeV and m_S in 170-2500 GeV. Submitted to JHEP. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 140 fb^-1 (Run 2); channel: HH / X -> SH -> bb W+W- (single lepton); mass_range: m_X: 350-3000 GeV; m_S: 170-2500 GeV; hepdata_record: none indexed as of 2026-12-25; analysis_code: HIGP-2024-30; cds_record: https://cds.cern.ch/record/2974568
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Extends X -> SH -> bbWW heavy-scalar searches to m_X = 3 TeV with explicit 2D (m_X, m_S) mass-plane coverage; directly relevant to multi-scalar/portal extensions.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, X -> SH / bbWW
- **Caveats:** Preprint (submitted to JHEP, Nov 2026). HEPData not yet posted.
- **Data:** [ATLAS Public Paper Page (HIGP-2024-30)](https://atlas.web.cern.ch/Atlas/GROUPS/PHYSICS/PAPERS/HIGP-2024-30/) — Auxiliary figures/tables (HTTP 200 verified)
- **Citations:**
  - ATLAS Collaboration (2026), Search for Higgs boson production in association with another Higgs or an exotic scalar boson in the bbW+W- single lepton final state at sqrt(s) = 13 TeV with the ATLAS experiment, HIGP-2024-30, submitted to JHEP. — [arXiv:2611.08241](https://arxiv.org/abs/2611.08241) *(verification: page-fetched)*

#### PART-019

**ATLAS (199 fb^-1, 13+13.6 TeV) and CMS (132 fb^-1) Heavy Scalar Searches X -> SH/YH in bb gamma gamma** — ATLAS and CMS Collaborations (CERN LHC) · constraint · 2026-05-22 · **B-direct**

Paired heavy-scalar cascade searches into two b quarks and two photons: ATLAS searches X -> S(bb) H(gamma gamma) over m_X = 170-1000 GeV and m_S = 15-500 GeV combining sqrt(s) = 13 TeV (luminosity: 140 fb^-1) and 13.6 TeV (luminosity: 59 fb^-1; total 199 fb^-1, PLB 877 (2026) 140425); CMS searches X -> H(bb) Y(gamma gamma) over m_X = 240-1000 GeV and m_Y = 70-800 GeV at sqrt(s) = 13 TeV (luminosity: 132 fb^-1, JHEP 12 (2025) 178). Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 + 13.6 TeV (ATLAS); 13 TeV (CMS); luminosity: ATLAS 199 fb^-1 (140+59); CMS 132 fb^-1; mass_range: ATLAS m_X: 170-1000, m_S: 15-500 GeV; CMS m_X: 240-1000, m_Y: 70-800 GeV; hepdata_records: ins3062988 (ATLAS HIGP-2024-34); ins2961026 / DOI 10.17182/hepdata.158364 (CMS B2G-24-001); likelihood_pyhf_status: Both HEPData records verified via ATLAS/CMS pages and INSPIRE-HEP; internal workspace contents unconfirmed (HTTP 403)
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Complementary sub-TeV heavy scalar + light singlet scalar searches with official HEPData records; probes the low-to-intermediate scalar mass window alongside single-scalar X -> ZZ.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, singlet scalar
- **Caveats:** Both peer-reviewed (PLB 877 (2026) 140425 and JHEP 12 (2025) 178).
- **Data:** [HEPData Record (ATLAS HIGP-2024-34, ins3062988)](https://www.hepdata.net/record/ins3062988) — Linked directly from ATLAS HIGP-2024-34 page
- **Data:** [HEPData Record (CMS B2G-24-001, ins2961026)](https://www.hepdata.net/record/ins2961026) — DOI 10.17182/hepdata.158364 (DataCite verified)
- **Citations:**
  - ATLAS Collaboration (2026), Search for a resonance decaying into a scalar particle and a Higgs boson in the final state with two bottom quarks and two photons with 199 fb^-1 of data collected at sqrt(s) = 13 and 13.6 TeV with the ATLAS detector, Phys. Lett. B 877 (2026) 140425. — [doi:10.1016/j.physletb.2026.140425](https://doi.org/10.1016/j.physletb.2026.140425) — [arXiv:2510.02857](https://arxiv.org/abs/2510.02857) *(verification: page-fetched)*
  - CMS Collaboration (2025), Search for a new scalar resonance decaying to a Higgs boson and another new scalar particle in the final state with two bottom quarks and two photons in proton-proton collisions at sqrt(s) = 13 TeV, JHEP 12 (2025) 178. — [doi:10.1007/JHEP12(2025)178](https://doi.org/10.1007/JHEP12(2025)178) — [arXiv:2508.11494](https://arxiv.org/abs/2508.11494) *(verification: page-fetched)*

#### PART-020

**CMS Heavy Scalar Resonance Search X -> YH -> bbbb (Run 2)** — CMS Collaboration (CERN LHC) · constraint · 2026-05-04 · **B-direct**

Search for a new heavy scalar resonance X decaying into the 125 GeV Higgs boson H and a new scalar Y in the four-bottom-quark (bbbb) final state using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1). Covers m_X = 400 GeV to 1.6 TeV and m_Y = 60 GeV to 1.4 TeV, with NMSSM interpretation. Submitted to Phys. Rev. D. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: X -> YH -> bbbb; mass_range: m_X: 400-1600 GeV; m_Y: 60-1400 GeV; hepdata_record: ins3151125 (DOI: 10.17182/hepdata.154245); likelihood_pyhf_status: HEPData record/DOI verified via INSPIRE-HEP and DataCite; internal workspace contents unconfirmed (HTTP 403); analysis_code: HIG-20-012; cds_record: https://cds.cern.ch/record/2960489
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Highest-branching-fraction cascade channel for extended scalar sectors (NMSSM / two-scalar portals), with published HEPData record.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, X -> YH -> bbbb
- **Caveats:** Preprint (submitted to Phys. Rev. D). Note reported local fluctuation requires Run 3 follow-up.
- **Data:** [HEPData Record (ins3151125)](https://www.hepdata.net/record/ins3151125) — DOI 10.17182/hepdata.154245 (DataCite verified)
- **Data:** [CMS Public Results Page (HIG-20-012)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-20-012/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2026), Search for a new heavy scalar resonance decaying into the Higgs boson and a new scalar particle in the bbbb final state using proton-proton collisions at sqrt(s) = 13 TeV, HIG-20-012, submitted to Phys. Rev. D. — [arXiv:2605.02848](https://arxiv.org/abs/2605.02848) *(verification: page-fetched)*

#### PART-021

**CMS Search for Heavy Scalar/Pseudoscalar Bosons Decaying to ttbar with Interference & Threshold Excess** — CMS Collaboration (CERN LHC) · finding · 2025-12-08 · **B-direct**

Search for heavy scalar or pseudoscalar bosons decaying to ttbar in single- and dilepton final states using Run 2 pp collision data at sqrt(s) = 13 TeV (luminosity: 138 fb^-1), explicitly including signal-continuum interference (peak-dip line shapes) across m = 365-1000 GeV and relative widths 0.5-25%. Observed excess near the kinematic ttbar threshold matches a color-singlet 1S0 ttbar quasi-bound state (eta_t, NRQCD); limits are derived both with and without eta_t. Published in Rep. Prog. Phys. 88 (2025) 127801. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV; luminosity: 138 fb^-1 (Run 2); channel: phi/A -> ttbar (1l, 2l) with signal-continuum interference; mass_width_grid: m = 365-1000 GeV; relative widths Gamma/m = 0.5-25%; hepdata_record: ins2942928 (DOI: 10.17182/hepdata.159298); likelihood_pyhf_status: HEPData record/DOI verified via INSPIRE-HEP and DataCite; internal workspace contents unconfirmed (HTTP 403); analysis_code: HIG-22-013; cds_record: https://cds.cern.ch/record/2937738
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Critically relevant to Candidate B's interference and width-grid gate: demonstrates both explicit 2D mass-width interference modeling (0.5-25%) in a published heavy-scalar search and the need to control non-perturbative ttbar threshold physics (eta_t).
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, interference, ttbar
- **Caveats:** Peer-reviewed (Rep. Prog. Phys. 88 (2025) 127801). Near-threshold excess is consistent with NRQCD toponium (eta_t) rather than requiring BSM physics.
- **Data:** [HEPData Record (ins2942928)](https://www.hepdata.net/record/ins2942928) — DOI 10.17182/hepdata.159298 (DataCite verified)
- **Data:** [CMS Public Results Page (HIG-22-013)](https://cms-results.web.cern.ch/cms-results/public-results/publications/HIG-22-013/) — Public tables/figures (HTTP 200 verified)
- **Citations:**
  - CMS Collaboration (2025), Search for heavy pseudoscalar and scalar bosons decaying to a top quark pair in proton-proton collisions at sqrt(s) = 13 TeV, Rep. Prog. Phys. 88 (2025) 127801. — [doi:10.1088/1361-6633/ae2207](https://doi.org/10.1088/1361-6633/ae2207) — [arXiv:2507.05119](https://arxiv.org/abs/2507.05119) *(verification: page-fetched)*

#### PART-022

**ATLAS Heavy Neutral Higgs Boson Search in tau+ tau- (192 fb^-1, 13 + 13.6 TeV)** — ATLAS Collaboration (CERN LHC) · constraint · 2026-12-04 · **B-direct**

Post-Oct-2026 search for heavy neutral spin-0 Higgs bosons (200-3000 GeV) in ggF and b-associated production decaying to tau+ tau- (at least one hadronic tau) using Run 2 pp data at sqrt(s) = 13 TeV (luminosity: 140 fb^-1) combined with Run 3 data at sqrt(s) = 13.6 TeV (luminosity: 52 fb^-1; total 192 fb^-1). Interpreted in MSSM M_h^125 scenario. Numerical outcomes are blinded in sealed_values.

- **Key data:** sqrt_s: 13 and 13.6 TeV; luminosity: 140 fb^-1 + 52 fb^-1 = 192 fb^-1; channel: Heavy neutral spin-0 H/A -> tau+ tau- (ggF and bbH); mass_range: 200 GeV to 3000 GeV; hepdata_record: none indexed as of 2026-12-25; cds_record: https://cds.cern.ch/record/2976731
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** First Run 2+3 combined heavy neutral scalar search up to 3 TeV in the fermionic tau+ tau- decay mode; provides a complementary heavy-scalar bound alongside bosonic ZZ/WW modes.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, MSSM / 2HDM
- **Caveats:** Preprint (Dec 4, 2026; no journal DOI yet). Narrow-width assumption.
- **Data:** [CERN Document Server Record](https://cds.cern.ch/record/2976731) — Preprint metadata and PDF
- **Citations:**
  - ATLAS Collaboration (2026), Search for heavy Higgs bosons decaying into a pair of tau leptons using 192 fb^-1 of pp collision data with the ATLAS detector. — [arXiv:2612.07685](https://arxiv.org/abs/2612.07685) *(verification: page-fetched)*

#### PART-023

**Dark Scalar (Higgs-Portal Mixing) Reinterpretation of LHC Higgs-to-LLP Searches Using Public HEPData** — Independent Phenomenology (Escalante del Valle et al.) · finding · 2025-12-23 · **B-direct**

Reinterpretation of selected ATLAS and CMS searches for Higgs boson decays into long-lived particles (LLPs) within the minimal scalar-portal framework (a light singlet scalar mixing with the 125 GeV Higgs boson), built directly from public HEPData records. Identifies phase-space coverage gaps and extrapolates constraints to HL-LHC integrated luminosity and proposed CERN LLP experiments. Published in JHEP 12 (2025) 129. Specific mixing-angle values are omitted/blinded in case of future Candidate B use.

- **Key data:** framework: Minimal scalar Higgs portal (light singlet scalar mixing with H(125)); data_basis: Public ATLAS & CMS HEPData LLP search results; extrapolation: HL-LHC and proposed dedicated CERN LLP detectors
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Methodological template and direct light-scalar benchmark for Candidate B: shows how public HEPData records from ATLAS/CMS are recast into scalar-mixing-angle exclusion planes across complementary final states.
- **Regimes:** Candidate B Higgs portal, singlet scalar mixing, HL-LHC projections
- **Caveats:** Peer-reviewed pheno reinterpretation (JHEP 12 (2025) 129), not an official ATLAS/CMS combination; covers light LLP scalars (m_s < m_H/2), not heavy resonances (m_s > 2 m_Z).
- **Data:** [JHEP Open-Access Article](https://doi.org/10.1007/JHEP12(2025)129) — Journal paper
- **Citations:**
  - Escalante del Valle et al. (2025), Dark scalar reinterpretation of searches for Higgs boson decays into long-lived particles at the LHC, JHEP 12 (2025) 129. — [doi:10.1007/JHEP12(2025)129](https://doi.org/10.1007/JHEP12(2025)129) — [arXiv:2509.02564](https://arxiv.org/abs/2509.02564) *(verification: page-fetched)*

#### PART-024

**CMS Low-Mass Diphoton Resonance (10-70 GeV) & ATLAS Exotic H -> 4b/6b and 4tau Scalar Searches** — ATLAS and CMS Collaborations (CERN LHC) · constraint · 2026-08-26 · **B-helpful**

Selected low-mass scalar/pseudoscalar searches probing extended Higgs sectors: CMS narrow diphoton resonance search over 10-70 GeV using a dedicated 2018 trigger (luminosity: 54.4 fb^-1, PRD 114 (2026) 032005, HEPData ins3125319); ATLAS diphoton resonance search over 66-110 GeV (luminosity: 140 fb^-1, JHEP 01 (2025) 053); ATLAS exotic H -> 2a/a1a2 -> 4b/6b (luminosity: 140 fb^-1, PRD 112 (2025) 072005); and ATLAS H -> aa -> 4tau (luminosity: 140 fb^-1, arXiv:2603.08323). Numerical limits are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV (Run 2); luminosity: 54.4 fb^-1 (CMS 10-70 GeV); 140 fb^-1 (ATLAS analyses); mass_ranges: 10-70 GeV (gamma gamma), 66-110 GeV (gamma gamma), 15-60 GeV (4tau), multi-b (4b/6b); hepdata_records: ins3125319 / DOI 10.17182/hepdata.166445 (CMS HIG-24-014)
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Bounds light additional scalars/pseudoscalars below the Higgs mass that could otherwise appear in extended scalar potentials beyond Candidate B's minimal quadratic single-circle bulk scalar.
- **Regimes:** Candidate B Higgs portal, light scalar / pseudoscalar, diphoton resonances
- **Caveats:** Mix of peer-reviewed 2025-2026 papers; CMS low-mass diphoton uses 2018 trigger subset only.
- **Data:** [HEPData Record (CMS HIG-24-014, ins3125319)](https://www.hepdata.net/record/ins3125319) — Linked via INSPIRE-HEP
- **Citations:**
  - CMS Collaboration (2026), Search for a narrow resonance with a mass between 10 and 70 GeV decaying to a pair of photons in proton-proton collisions at sqrt(s) = 13 TeV, Phys. Rev. D 114 (2026) 032005. — [doi:10.1103/q2mh-7mhj](https://doi.org/10.1103/q2mh-7mhj) — [arXiv:2603.03250](https://arxiv.org/abs/2603.03250) *(verification: page-fetched)*
  - ATLAS Collaboration (2025), Search for diphoton resonances in the 66 to 110 GeV mass range using pp collisions at sqrt(s) = 13 TeV with the ATLAS detector, JHEP 01 (2025) 053. — [doi:10.1007/JHEP01(2025)053](https://doi.org/10.1007/JHEP01(2025)053) — [arXiv:2407.07546](https://arxiv.org/abs/2407.07546) *(verification: page-fetched)*
  - ATLAS Collaboration (2025), Search for decays of the Higgs boson into scalar particles decaying into four or six b-quarks using pp collisions at sqrt(s) = 13 TeV with the ATLAS detector, Phys. Rev. D 112 (2025) 072005. — [doi:10.1103/mzld-ldlt](https://doi.org/10.1103/mzld-ldlt) — [arXiv:2507.01165](https://arxiv.org/abs/2507.01165) *(verification: page-fetched)*
  - ATLAS Collaboration (2026), Search for decays of the Higgs boson into pair-produced pseudoscalar particles decaying into tau+tau-tau+tau- using pp collisions at sqrt(s) = 13 TeV with the ATLAS detector, New J. Phys. (DOI 10.1088/1367-2630/ae78f7). — [doi:10.1088/1367-2630/ae78f7](https://doi.org/10.1088/1367-2630/ae78f7) — [arXiv:2603.08323](https://arxiv.org/abs/2603.08323) *(verification: page-fetched)*

#### PART-025

**CMS Heavy Neutral Higgs A/H -> ZH (ttZ) & ATLAS Dark Higgs -> HH + MET Searches (Run 2)** — ATLAS and CMS Collaborations (CERN LHC) · constraint · 2025-09-12 · **B-helpful**

Complementary heavy-scalar and dark-Higgs searches on full Run 2 data at sqrt(s) = 13 TeV: CMS searches for heavy neutral Higgs bosons A/H in pp -> A -> ZH (Z -> ll, H -> ttbar all-hadronic, luminosity: 138 fb^-1, PLB 866 (2025) 139568, HEPData ins2854935) up to m_A = 2.1 TeV and m_H = 2.0 TeV; ATLAS searches for dark matter produced with a dark Higgs decaying to HH in 3b/4b + MET (luminosity: 140 fb^-1, JHEP 09 (2025) 067). Also note ATLAS heavy charged Higgs H+- -> Wh (arXiv:2411.03969, JHEP 02 (2025) 143, HEPData ins2846106). Numerical limits are blinded in sealed_values.

- **Key data:** sqrt_s: 13 TeV (Run 2); luminosity: 138 fb^-1 (CMS); 140 fb^-1 (ATLAS); mass_ranges: CMS A/H up to 2100/2000 GeV; ATLAS dark Higgs 250-400 GeV, Z' up to 2.3 TeV; hepdata_records: ins2854935 / DOI 10.17182/hepdata.150023 (CMS B2G-23-006); ins2846106 (ATLAS H+- -> Wh)
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Extends the heavy-scalar/dark-Higgs exclusion landscape to ttZ and HH+MET topologies relevant to non-minimal dark-sector and 2HDM extensions.
- **Regimes:** Candidate B Higgs portal, heavy scalar resonances, dark Higgs
- **Caveats:** Peer-reviewed in 2025.
- **Data:** [HEPData Record (CMS B2G-23-006, ins2854935)](https://www.hepdata.net/record/ins2854935) — DOI 10.17182/hepdata.150023
- **Data:** [HEPData Record (ATLAS HMBS-2024-45, ins2846106)](https://www.hepdata.net/record/ins2846106) — Linked via INSPIRE-HEP
- **Citations:**
  - CMS Collaboration (2025), Search for heavy neutral Higgs bosons A and H in the ttZ channel in proton-proton collisions at 13 TeV, Phys. Lett. B 866 (2025) 139568. — [doi:10.1016/j.physletb.2025.139568](https://doi.org/10.1016/j.physletb.2025.139568) — [arXiv:2412.00570](https://arxiv.org/abs/2412.00570) *(verification: page-fetched)*
  - ATLAS Collaboration (2025), A search for dark matter produced in association with a dark Higgs boson decaying into a Higgs boson pair in 3b or 4b final states using pp collisions at sqrt(s) = 13 TeV with the ATLAS detector, JHEP 09 (2025) 067. — [doi:10.1007/JHEP09(2025)067](https://doi.org/10.1007/JHEP09(2025)067) — [arXiv:2507.02175](https://arxiv.org/abs/2507.02175) *(verification: page-fetched)*
  - ATLAS Collaboration (2025), Search for a heavy charged Higgs boson decaying into a W boson and a Higgs boson in final states with leptons and b-jets in sqrt(s) = 13 TeV pp collisions with the ATLAS detector, JHEP 02 (2025) 143. — [doi:10.1007/JHEP02(2025)143](https://doi.org/10.1007/JHEP02(2025)143) — [arXiv:2411.03969](https://arxiv.org/abs/2411.03969) *(verification: page-fetched)*

#### PART-026

**LHC Run 3 Conclusion (June 2026), Long Shutdown 3 Start, and HL-LHC Schedule (June 2030)** — CERN / LHC / ATLAS / CMS · mission_event · 2026-06-29 · **regime-baseline**

LHC Run 3 officially concluded at the end of June 2026, delivering roughly 550 fb^-1 across all interaction points over 2022-2026 (~355 fb^-1 delivered to CMS with ~92% recording efficiency; ~351 fb^-1 delivered, ~332 fb^-1 recorded, ~312 fb^-1 certified good-for-physics for ATLAS, with 307 fb^-1 already used in ATLAS's Dec 2026 H -> mu mu paper). Long Shutdown 3 (LS3) began in July 2026 for Phase-II ATLAS/CMS detector upgrades and HL-LHC civil engineering; Run 4 / HL-LHC start-up is scheduled for June 2030.

- **Key data:** run3_end: late June 2026 (proton beams ended 27/29 June 2026); ls3_start: July 2026 (~4-year shutdown); hl_lhc_start: June 2030 (Run 4); atlas_run3_luminosity: ~351 fb^-1 delivered / ~332 fb^-1 recorded / ~312 fb^-1 good-for-physics (307 fb^-1 calibrated in Dec 2026 H->mumu paper); cms_run3_luminosity: ~355 fb^-1 delivered (~92% recording efficiency)
- **EMRF relevance:** Defines the exact collider data ceiling for the next ~4 years: no new LHC collisions occur until June 2030, meaning Candidate B will draw exclusively on legacy Run 2 + Run 3 (~450 fb^-1/exp combined!) analyses releasing through 2027-2029.
- **Regimes:** Candidate B Higgs portal, collider timeline, HL-LHC
- **Caveats:** Run 3 delivered/recorded totals (~351/355 fb^-1) and LS3/June 2030 HL-LHC dates are from live search summaries (CERN/CMS/ATLAS/CERN Courier); exact final lumi-accounting news slugs returned 404 on HEAD check and are not linked directly. ATLAS's 307 fb^-1 good-for-physics Run 3 sample is independently confirmed by arXiv:2612.11444.
- **Data:** [ATLAS Experiment Official Portal](https://atlas.cern/) — Collaboration portal (HTTP 200 verified)
- **Data:** [ATLAS H->mumu Full Run 3 Luminosity Verification (307 fb^-1)](https://arxiv.org/abs/2612.11444) — Primary preprint (page-fetched)
- **Citations:**
  - ATLAS Collaboration (2026), Measurement of the H -> mu+ mu- decay in pp collisions with the ATLAS detector [confirms full Run 3 307 fb^-1 at 13.6 TeV]. — [arXiv:2612.11444](https://arxiv.org/abs/2612.11444) *(verification: page-fetched)*
  - CERN / CMS / ATLAS public Run 3 conclusion & LS3/HL-LHC June 2030 schedule updates (June-July 2026). — [link](https://atlas.cern/) *(verification: search-result-seen)*

#### PART-027

**2026 Update of the European Strategy for Particle Physics (ESPP): FCC-ee Preferred Next Flagship** — CERN Council & FCC Collaboration · mission_event · 2026-05-22 · **B-helpful**

Following the three-volume Future Circular Collider (FCC) Feasibility Study Report released April 2025 (Vol. 1 Physics/Experiments/Detectors, Vol. 2 Accelerators/Technical Infrastructure, Vol. 3 Civil Engineering/Sustainability), the CERN Council formally adopted the 2026 Update of the European Strategy for Particle Physics on 22 May 2026 (CDS:2962577). It keeps full LHC/HL-LHC exploitation as top medium-term priority and names the electron-positron FCC-ee Higgs/electroweak/top factory as the preferred option for CERN's next flagship project (target Council approval decision ~2028), followed long-term by FCC-hh (~85 TeV pp).

- **Key data:** espp_adoption_date: 2026-05-22 (CERN Council Budapest session); preferred_next_collider: FCC-ee (Higgs/Z/WW/ttbar factory: >6e12 Z, 2e8 WW, ~3e6 H, 2e6 ttbar over 15 yr); stage2_collider: FCC-hh (~85 TeV pp, 5-10x HL-LHC integrated luminosity); approval_target: ~2028 for FCC-ee project decision; cds_resolution: https://cds.cern.ch/record/2962577
- **EMRF relevance:** Establishes the long-term precision Higgs-coupling roadmap (FCC-ee producing ~3 million clean Higgs bosons to probe sub-percent Higgs-portal mixing shifts beyond HL-LHC reach).
- **Regimes:** Candidate B Higgs portal, future colliders, Higgs precision
- **Caveats:** Council decision sets FCC-ee as preferred option, not yet final construction approval (targeted ~2028).
- **Data:** [CERN Council Resolution on 2026 ESPP Update](https://cds.cern.ch/record/2962577) — Official CERN CDS document (HTTP 200 verified)
- **Data:** [European Strategy Portal](https://europeanstrategy.cern/) — Official CERN portal (HTTP 200 verified)
- **Citations:**
  - CERN Council (2026), Council Resolution on the 2026 Update of the European Strategy for Particle Physics, CDS:2962577 (22 May 2026). — [link](https://cds.cern.ch/record/2962577) *(verification: page-fetched)*
  - FCC Collaboration (2025), Future Circular Collider Feasibility Study Report: Volume 1 (Physics, Experiments, Detectors), EPJ C. — [doi:10.1140/epjc/s10052-025-15077-x](https://doi.org/10.1140/epjc/s10052-025-15077-x) — [arXiv:2505.00272](https://arxiv.org/abs/2505.00272) *(verification: page-fetched)*
  - FCC Collaboration (2025), Future Circular Collider Feasibility Study Report: Volume 2 (Accelerators, Technical Infrastructure and Safety), EPJ ST 234. — [doi:10.1140/epjs/s11734-025-01967-4](https://doi.org/10.1140/epjs/s11734-025-01967-4) — [arXiv:2505.00274](https://arxiv.org/abs/2505.00274) *(verification: page-fetched)*
  - FCC Collaboration (2026), Future Circular Collider Feasibility Study Report: Volume 3 (Civil Engineering, Implementation and Sustainability), EPJ ST. — [doi:10.1140/epjs/s11734-026-02231-z](https://doi.org/10.1140/epjs/s11734-026-02231-z) — [arXiv:2505.00273](https://arxiv.org/abs/2505.00273) *(verification: page-fetched)*

#### PART-028

**LUX-ZEPLIN (LZ) 4.2 Tonne-Year WIMP Search and Low-Energy Electron-Recoil Bounds** — LUX-ZEPLIN (LZ) Collaboration (SURF) · constraint · 2025-07-01 · **B-helpful**

From 4.2 +/- 0.1 tonne-years (280 live days) of dual-phase liquid-xenon exposure, LZ found no excess above background and set world-leading spin-independent (SI) WIMP-nucleon cross-section limits for masses >= 9 GeV/c^2, reaching a strongest 90% CL SI exclusion of 2.2e-48 cm^2 at 40 GeV/c^2 (median sensitivity 5.1e-48 cm^2; PRL 135 (2025) 011802, HEPData 155182). A companion 4.2 tonne-year low-energy electron-recoil analysis (PRL 137 (2026) 101803, HEPData ins3085422) set leading bounds on keV Primakoff and 57Fe solar ALPs, bosonic DM, mirror DM, and neutrino millicharge.

- **Key data:** exposure: 4.2 +/- 0.1 tonne-years (280 live days); best_si_limit_90cl: 2.2e-48 cm^2 at m_DM = 40 GeV/c^2; best_si_sensitivity: 5.1e-48 cm^2 at m_DM = 40 GeV/c^2; mass_range_leading: >= 9 GeV/c^2; hepdata_records: 155182 / ins2841863 (WIMP, DOI 10.17182/hepdata.155182); ins3085422 (LER)
- **EMRF relevance:** Strongly constrains Higgs-portal WIMP dark matter across 9 GeV to multi-TeV masses (complementary to LHC invisible/exotic Higgs decays). Open HEPData release enables clean recasting.
- **Regimes:** dark matter direct detection, Candidate B Higgs portal
- **Caveats:** Peer-reviewed (PRL 135 (2025) 011802; PRL 137 (2026) 101803). Standard elastic SI limits assume nominal halo velocity distribution and NR background model.
- **Data:** [HEPData Record (LZ 4.2 t-yr WIMP, 155182)](https://www.hepdata.net/record/155182) — DOI 10.17182/hepdata.155182 (DataCite verified)
- **Data:** [HEPData Record (LZ 4.2 t-yr LER, ins3085422)](https://www.hepdata.net/record/ins3085422) — Linked via INSPIRE-HEP
- **Citations:**
  - LZ Collaboration (2025), Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LUX-ZEPLIN (LZ) Experiment, Phys. Rev. Lett. 135 (2025) 011802. — [doi:10.1103/4dyc-z8zf](https://doi.org/10.1103/4dyc-z8zf) — [arXiv:2410.17036](https://arxiv.org/abs/2410.17036) *(verification: page-fetched)*
  - LZ Collaboration (2026), Search for New Physics via Low-Energy Electron Recoils with a 4.2 Tonne-Year Exposure from the LZ Experiment, Phys. Rev. Lett. 137 (2026) 101803. — [doi:10.1103/wnxl-yf95](https://doi.org/10.1103/wnxl-yf95) — [arXiv:2511.17350](https://arxiv.org/abs/2511.17350) *(verification: page-fetched)*

#### PART-029

**LZ Extended Nuclear Recoil Window (up to ~270 keV) Observes 248 keV Candidate Event** — LUX-ZEPLIN (LZ) Collaboration (SURF) · observation · 2026-09-02 · **B-helpful**

In a 2.84 tonne-year exposure using an extended nuclear recoil energy window up to ~270 keV (targeting EFT and inelastic DM models), LZ observed one event consistent with a 248 +/- 23 (stat) +/- 23 (sys) keV nuclear recoil in a region with low known background expectation. A profile likelihood ratio test yields tension with background-only at 3.4 sigma maximum local significance (2.6 sigma global accounting for look-elsewhere effects). Full data release published on HEPData (10.17182/hepdata.182472.v1).

- **Key data:** exposure: 2.84 tonne-years; recoil_window: extended up to ~270 keV NR; event_energy: 248 +/- 23 (stat) +/- 23 (sys) keV; significance: 3.4 sigma max local / 2.6 sigma global; hepdata_record: 182472.v1 / ins3199115 (DOI: 10.17182/hepdata.182472.v1)
- **EMRF relevance:** Notable 2026 dark-matter anomaly candidate well below discovery threshold (2.6 sigma global); not a test of standard minimal elastic Higgs-portal DM, which predicts low-energy exponentially falling recoils.
- **Regimes:** dark matter direct detection, non-standard / inelastic DM
- **Caveats:** Preprint (no journal DOI yet as of 2026-12-25). Single event with 2.6 sigma global significance; rare background topologies under scrutiny. Sparked exothermic/inelastic DM theory papers.
- **Data:** [HEPData Data Release (182472.v1)](https://www.hepdata.net/record/ins3199115) — DOI 10.17182/hepdata.182472.v1 (DataCite verified)
- **Citations:**
  - LZ Collaboration (2026), Search for dark matter particle interactions in an extended nuclear recoil energy window with the LUX-ZEPLIN (LZ) experiment. — [doi:10.17182/hepdata.182472.v1](https://doi.org/10.17182/hepdata.182472.v1) — [arXiv:2609.02823](https://arxiv.org/abs/2609.02823) *(verification: page-fetched)*

#### PART-030

**XENONnT (3.1 t-yr), PandaX-4T (259 d), Combined DIAMX Fit (~8.8 t-yr), & DarkSide-20k vTiles Milestone** — XENON, PandaX-4T, DIAMX, and DarkSide-20k Collaborations · constraint · 2025-12-16 · **B-helpful**

XENONnT's 3.1 tonne-year blind WIMP search (PRL 135 (2025) 221003) set a minimum 90% CL SI limit of 1.7e-47 cm^2 at 30 GeV/c^2 (median sensitivity 1.4e-47 cm^2 at 41 GeV/c^2). PandaX-4T's 259-day light-DM search (1.04/1.20 t-yr, PRL 135 (2025) 211001) set leading SI limits across 2.5-5.0 GeV/c^2 (1.1e-43 cm^2 at 3 GeV/c^2). A unified DIAMX combined fit across LZ+PandaX-4T+XENONnT (~8.8 t-yr, PLB 881 (2026) 140947) showed 124Xe DEC charge-yield systematics can shift high-energy recoil significance from null to 3.5 sigma. In liquid argon, DarkSide-20k completed production of 1,920 cryogenic veto SiPM tiles (>87% yield, EPJ C 86 (2026) 1089).

- **Key data:** xenonnt_exposure_limit: 3.1 t-yr; SI < 1.7e-47 cm^2 at 30 GeV/c^2 (90% CL); pandax4t_exposure_limit: 259 d (1.04/1.20 t-yr); SI < 1.1e-43 cm^2 at 3 GeV/c^2 (90% CL); diamx_combined_exposure: ~8.8 tonne-years (LZ + PandaX-4T + XENONnT); darkside20k_milestone: 1,920 veto SiPM tiles (vTiles) for 120 PDUs (>87% yield, >80% req.)
- **EMRF relevance:** Cross-checks LZ limits across independent xenon detectors from sub-GeV/3 GeV to TeV masses and documents next-gen liquid-argon DarkSide-20k readiness for future Higgs-portal DM parameter space.
- **Regimes:** dark matter direct detection, Candidate B Higgs portal
- **Caveats:** All four papers peer-reviewed (PRL, PLB, EPJ C). Note DIAMX highlights major systematic sensitivity to 124Xe double-electron-capture charge yields.
- **Data:** [XENONnT 3.1 t-yr Paper (PRL)](https://doi.org/10.1103/msw4-t342) — Journal article / arXiv ancillary limits
- **Data:** [DIAMX Combined Fit Paper (PLB)](https://doi.org/10.1016/j.physletb.2026.140947) — Journal article
- **Citations:**
  - XENON Collaboration (2025), WIMP Dark Matter Search using a 3.1 Tonne-Year Exposure of the XENONnT Experiment, Phys. Rev. Lett. 135 (2025) 221003. — [doi:10.1103/msw4-t342](https://doi.org/10.1103/msw4-t342) — [arXiv:2502.18005](https://arxiv.org/abs/2502.18005) *(verification: page-fetched)*
  - PandaX Collaboration (2025), Search for Light Dark Matter with 259-day data in PandaX-4T, Phys. Rev. Lett. 135 (2025) 211001. — [doi:10.1103/rtnh-jn8s](https://doi.org/10.1103/rtnh-jn8s) — [arXiv:2507.11930](https://arxiv.org/abs/2507.11930) *(verification: page-fetched)*
  - An et al. (2026), Dark Matter implications from the LZ, PandaX-4T and XENONnT Data, Phys. Lett. B 881 (2026) 140947. — [doi:10.1016/j.physletb.2026.140947](https://doi.org/10.1016/j.physletb.2026.140947) — [arXiv:2512.05850](https://arxiv.org/abs/2512.05850) *(verification: page-fetched)*
  - DarkSide-20k Collaboration (2026), Construction and characterisation of the DarkSide-20k veto silicon photo-multiplier tiles, Eur. Phys. J. C 86 (2026) 1089. — [doi:10.1140/epjc/s10052-026-16217-7](https://doi.org/10.1140/epjc/s10052-026-16217-7) — [arXiv:2604.02551](https://arxiv.org/abs/2604.02551) *(verification: page-fetched)*

#### PART-031

**Fermilab Muon g-2 Final Result (127 ppb, June 2025) & Theory Initiative 2025 Whitepaper** — Muon g-2 Collaboration (Fermilab) & Muon g-2 Theory Initiative · finding · 2025-06-03 · **regime-baseline**

On 3 June 2025, Fermilab Muon g-2 released its final measurement (PRL 135 (2025) 101802; detailed final report arXiv:2606.17323, June 2026), obtaining a_mu = 116 592 0705(148) x 10^-12 (127 ppb, beating its 140 ppb design goal) and a new world average a_mu(exp) = 116 592 0715(145) x 10^-12 (124 ppb). In May 2025, the Theory Initiative updated White Paper (Phys. Rept. 1143 (2025)) adopted a consolidated lattice-QCD LO HVP average (~0.9% precision) because CMD-3 made data-driven dispersive combinations internally inconsistent, yielding a_mu(SM) = 116 592 033(62) x 10^-11 (530 ppb). The difference a_mu(exp) - a_mu(SM) = 38(63) x 10^-11 eliminates the former ~4-5 sigma anomaly at current theory precision.

- **Key data:** a_mu_fnal_final: 116 592 0705(148) x 10^-12 (127 ppb); a_mu_world_avg: 116 592 0715(145) x 10^-12 (124 ppb); a_mu_sm_ti2025: 116 592 033(62) x 10^-11 (530 ppb, lattice-QCD LO HVP); exp_minus_sm: 38(63) x 10^-11 (no significant tension); cds_record: https://cds.cern.ch/record/2934005
- **EMRF relevance:** Closes the long-standing Muon g-2 anomaly as an active BSM hint under the lattice-QCD SM baseline, tightening indirect constraints on light leptophilic new physics and serving as a cautionary example for precision SM backgrounds.
- **Regimes:** precision laboratory physics, Standard Model baseline
- **Caveats:** Peer-reviewed (PRL 135 (2025) 101802; Phys. Rept. 1143 (2025)). Tension among data-driven dispersive e+e- -> pi+pi- datasets (e.g. CMD-3 vs BaBar/KLOE) remains unresolved and dominates future theory work.
- **Data:** [Muon g-2 Final PRL Publication](https://doi.org/10.1103/7clf-sm2v) — Journal paper
- **Data:** [Theory Initiative 2025 Update (Phys. Rept.)](https://doi.org/10.1016/j.physrep.2025.08.002) — Review paper
- **Citations:**
  - Muon g-2 Collaboration (2025), Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb, Phys. Rev. Lett. 135 (2025) 101802. — [doi:10.1103/7clf-sm2v](https://doi.org/10.1103/7clf-sm2v) — [arXiv:2506.03069](https://arxiv.org/abs/2506.03069) *(verification: page-fetched)*
  - Muon g-2 Collaboration (2026), Final Report on the Measurement of the Positive Muon Anomalous Magnetic Moment at Fermilab to 127 ppb. — [arXiv:2606.17323](https://arxiv.org/abs/2606.17323) *(verification: page-fetched)*
  - Aliberti et al. / Muon g-2 Theory Initiative (2025), The anomalous magnetic moment of the muon in the Standard Model: an update, Phys. Rept. 1143 (2025) 1-158. — [doi:10.1016/j.physrep.2025.08.002](https://doi.org/10.1016/j.physrep.2025.08.002) — [arXiv:2505.21476](https://arxiv.org/abs/2505.21476) *(verification: page-fetched)*

#### PART-032

**KATRIN Direct Electron-Antineutrino Mass Upper Limit Improved to < 0.45 eV (Science 2025)** — KATRIN Collaboration (KIT) · constraint · 2025-04-10 · **regime-baseline**

From 259 measurement days across its first five campaigns (36 million electrons, 6x prior statistics, lower background, improved systematics), KATRIN derived a best-fit effective electron antineutrino mass-squared of m_nu^2 = -0.14 +0.13/-0.15 eV^2, setting a direct model-independent upper limit of m_nu < 0.45 eV at 90% CL — tightening its prior bound (~0.8 eV) by nearly a factor of two. Published in Science 388, 180-185 (2025).

- **Key data:** measurement_days: 259 days (first 5 campaigns); electron_count: 36 million electrons; m_nu_sq_best_fit: -0.14 +0.13/-0.15 eV^2; upper_limit_90cl: m_nu < 0.45 eV
- **EMRF relevance:** Model-independent kinematic neutrino-mass ceiling relevant for cross-checking cosmological sum(m_nu) tensions (DESI/CMB) and BSM neutrino-sector mass models.
- **Regimes:** precision laboratory physics, neutrino mass, cosmology cross-check
- **Caveats:** Peer-reviewed (Science 388, 180-185 (2025)). Still a factor of several above DESI+CMB cosmological bounds.
- **Data:** [Science Publication](https://doi.org/10.1126/science.adq9592) — Journal article (preprint on arXiv:2406.13516)
- **Citations:**
  - KATRIN Collaboration (2025), Direct neutrino-mass measurement based on 259 days of KATRIN data, Science 388, 180-185 (2025). — [doi:10.1126/science.adq9592](https://doi.org/10.1126/science.adq9592) — [arXiv:2406.13516](https://arxiv.org/abs/2406.13516) *(verification: page-fetched)*

#### PART-033

**Short-Range ISL Review (2026), Neutron-Star Scalar Fifth-Force / Higgs-Portal Bound (2025), & Yb Isotope Shifts (2025)** — Murata & Fujiie; Fiorillo et al.; Yb42+ / Yb+ Collaboration · constraint · 2026-09-08 · **B-direct**

Three landmark 2025-2026 short-range gravity and fifth-force updates: (1) Murata & Fujiie (arXiv:2605.18212, submitted to AAPPS Bulletin) compile a unified decade-update review of gravitational inverse-square-law (ISL) tests across tabletop torsion balances (incl. Eot-Wash), Casimir forces, slow-neutron scattering, extra-dimensional models, and colliders. (2) Fiorillo et al. (PRL 135 (2025) 211003) use isolated neutron-star cooling to bound micro- to picometer (10^-6 to 10^-12 m; eV to MeV) light CP-even scalar fifth forces and Higgs-portal mixing — superseding lab bounds across six decades in scalar mass (numerical couplings placed in sealed_values). (3) Precision Yb42+ mass ratios (4e-12) and Yb+ isotope shifts (4e-9; PRL 134 (2025) 063002) set King-plot fifth-force bounds in the keV-MeV mass range.

- **Key data:** isl_review_scope: Tabletop (Eot-Wash etc.), Casimir, neutron scattering, colliders; Yukawa & power-law / extra-dimension parametrizations; ns_cooling_range: 10^-6 to 10^-12 m (eV <= m_phi <= MeV); yb_isotope_precision: Yb42+ mass ratios 4e-12; Yb+ optical shifts 4e-9 (168,170,172,174,176Yb)
- **Outcome values:** withheld — see [sealed file](SEALED_candidate_b_outcome_values_2026-12-25.md).
- **EMRF relevance:** Directly connects short-range extra-dimension/Yukawa gravity tests (Eot-Wash baseline) and light-scalar Higgs-portal mixing bounds in the eV-MeV regime to Candidate B's compact extra-dimension bulk-scalar framework.
- **Regimes:** short-range gravity, fifth force, Candidate B Higgs portal, extra dimensions
- **Caveats:** PRL 135 (2025) 211003 and PRL 134 (2025) 063002 are peer-reviewed; arXiv:2605.18212 is a review preprint submitted to AAPPS Bulletin. No new Eot-Wash experimental data paper beyond existing sub-mm bounds was confirmed in 2025-2026. Note the NS cooling bound applies to light (eV-MeV) scalars, not heavy (>100 GeV) LHC resonances.
- **Data:** [Short-Range ISL Review (arXiv)](https://arxiv.org/abs/2605.18212) — Review preprint
- **Data:** [Neutron-Star Scalar Fifth-Force Paper (PRL)](https://doi.org/10.1103/tlqz-713s) — Journal article + supplemental
- **Data:** [Ytterbium Isotope-Shift Fifth-Force Paper (PRL)](https://doi.org/10.1103/PhysRevLett.134.063002) — Journal article
- **Citations:**
  - Murata & Fujiie (2026), Short-Range Tests of the Gravitational Inverse-Square Law, submitted to AAPPS Bulletin. — [arXiv:2605.18212](https://arxiv.org/abs/2605.18212) *(verification: page-fetched)*
  - Fiorillo, Lella, et al. (2025), Leading bounds on micro- to picometer fifth forces from neutron star cooling, Phys. Rev. Lett. 135 (2025) 211003. — [doi:10.1103/tlqz-713s](https://doi.org/10.1103/tlqz-713s) — [arXiv:2506.19906](https://arxiv.org/abs/2506.19906) *(verification: page-fetched)*
  - Yb42+ / Yb+ Collaboration (2025), Probing new bosons and nuclear structure with ytterbium isotope shifts, Phys. Rev. Lett. 134 (2025) 063002. — [doi:10.1103/PhysRevLett.134.063002](https://doi.org/10.1103/PhysRevLett.134.063002) — [arXiv:2403.07792](https://arxiv.org/abs/2403.07792) *(verification: page-fetched)*

#### PART-034

**Quantum Free-Fall & CSS Space Atom-Interferometer WEP Tests (2026) + CODATA 2022 Publication & 2026 Deadline** — QGI Collaboration; China Space Station Atom Interferometer Team; CODATA/NIST · finding · 2026-09-02 · **regime-baseline**

Two 2026 Science Advances breakthroughs tested Einstein's Weak Equivalence Principle (WEP) with quantum systems: (1) The Quantum Galileo Interferometer (Sci. Adv. 12, eaec8045, Sept 2026) split an atomic wave packet between a static and a freely falling path, observing the predicted quantum phase of free fall consistent with the WEP. (2) A dual-species 85Rb/87Rb atom interferometer aboard the China Space Station (280 days, Sci. Adv. 12, eaeh4502) reported an in-orbit WEP test result of (-3.1 +/- 4.6) x 10^-7 with statistical uncertainty 2.8 x 10^-8 — 3 orders of magnitude better than prior space atom-interferometer tests. Separately, CODATA 2022 was formally published in Rev. Mod. Phys. 97, 025002 (30 April 2025); no post-2022 adjustment is released yet, and NIST posts a 31 December 2026 data cutoff for the upcoming 2026 CODATA adjustment.

- **Key data:** css_wep_result: (-3.1 +/- 4.6) x 10^-7 (280 days; 2.8e-8 test uncertainty, 85Rb/87Rb); qgi_result: Observed quantum free-fall gauge phase consistent with WEP; codata_status: CODATA 2022 published Apr 30, 2025 (RMP 97, 025002); next 2026 adjustment data cutoff is 2026-12-31; alpha_g_and_microscope_note: No new 2025-2026 ALPHA-g gravity result or post-2022 MICROSCOPE update found (MICROSCOPE final: arXiv:2209.15487, eta = [-1.5 +/- 2.3 +/- 1.5]e-15)
- **EMRF relevance:** Anchors fundamental gravitational constants (CODATA 2022/2026) and quantum-domain WEP bounds for EMRF's universality-of-free-fall and metrology baseline.
- **Regimes:** equivalence principle, quantum matter, fundamental constants
- **Caveats:** Both Science Advances papers and CODATA 2022 RMP paper are peer-reviewed. Note MICROSCOPE (2022) remains the tightest classical WEP bound overall (~10^-15); space atom interferometry is rapidly catching up.
- **Data:** [NIST Fundamental Physical Constants Portal (CODATA 2022 + 2026 Notice)](https://physics.nist.gov/cuu/Constants/) — Live reference database (HTTP 200 verified)
- **Data:** [CODATA Fundamental Physical Constants Task Group](https://codata.org/initiatives/data-science-and-stewardship/fundamental-physical-constants/) — Task group portal (HTTP 200 verified)
- **Citations:**
  - Dobkowski et al. (2026), Observation of the quantum phase of free fall and the consistency with the equivalence principle, Science Advances 12, eaec8045. — [doi:10.1126/sciadv.aec8045](https://doi.org/10.1126/sciadv.aec8045) — [arXiv:2502.14535](https://arxiv.org/abs/2502.14535) *(verification: page-fetched)*
  - China Space Station Atom Interferometer Collaboration (2026), In-orbit Test of the Weak Equivalence Principle with Atom Interferometry, Science Advances 12, eaeh4502. — [doi:10.1126/sciadv.aeh4502](https://doi.org/10.1126/sciadv.aeh4502) — [arXiv:2603.22981](https://arxiv.org/abs/2603.22981) *(verification: page-fetched)*
  - Mohr, Newell, Taylor, & Tiesinga (2025), CODATA Recommended Values of the Fundamental Physical Constants: 2022, Rev. Mod. Phys. 97, 025002. — [doi:10.1103/RevModPhys.97.025002](https://doi.org/10.1103/RevModPhys.97.025002) *(verification: page-fetched)*

### 07. High-redshift universe, clusters and lensing

*Search notes:* Searched web and verified 48 candidate arXiv abstracts directly via https://arxiv.org/abs/<id> (avoiding export.arxiv.org), plus Zenodo REST API metadata for records 15208501, 15003116/15025832, 19654904, 23697784, 15059215, and 17665942, and live HTTP checks on MAST, COSMOS2025, CEERS, JADES, ECLIPSE, and NASA Science pages. Gaps / unconfirmed items: (1) Bullet Cluster Zenodo record 15208501 hosts only SL_multiple_image_catalog.txt (0.01 MB) — the 2D convergence FITS mass map and weak-lensing shear catalogue are not hosted there, although raw JWST GO-4598 imaging is on MAST (DOI 10.17909/8zea-jv19). (2) Abell 3667 had no major new 2025-2026 lensing mass-map release uncovered in searches; JWST cluster WL work centered on Abell 2744 (UNCOVER) and PEARLS clusters. (3) No spectroscopically confirmed galaxy at z > 14.44 was found as of 2026-12-25; MoM-z14 remains the record holder per Fontana et al. (Oct 2026, arXiv:2610.12121). (4) SARAS 3 had no new 2025-2026 detection paper uncovered; REACH updates focused on simulated foreground mapping (arXiv:2607.00299), while EDGES released its full calibration pipeline and raw data (arXiv:2605.16643). (5) TDCOSMO-2026 (arXiv:2610.14781, submitted to PRD) notes data and likelihoods will be released upon acceptance. (6) Tornotti et al. (arXiv:2406.17035) was originally submitted in Jun 2024 but revised and published online in Nature Astronomy on 2025-01-29 (inside window). (7) ESA cosmos.esa.int/web/euclid/dr1 closed connection during automated HTTP check, so Euclid DR1 citations rely on verified arXiv:2611.15883, Zenodo 19654904, and euclid-eclipse-lenses.org. All sealed_values are empty because no entry here is a blinded Candidate B Higgs/collider/portal measurement.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [HIZ-001](#hiz-001) | JWST Strong and Weak Lensing Mass Reconstruction of the Bullet Cluster (1E 0657-56) | finding | 2025-03-27 | A-helpful |
| [HIZ-002](#hiz-002) | SIDM Cross-Section Limit from Shock-to-Shock Chronometry in 11 Double Radio Relic Mergers | constraint | 2026-04-30 | A-helpful |
| [HIZ-003](#hiz-003) | El Gordo Merging Cluster: Single-State SIDM Core Tension and Two-State SIDM Resolution | finding | 2026-08-22 | A-helpful |
| [HIZ-004](#hiz-004) | JEWELS: Public JWST Weak-Lensing Pipeline Applied to Seven UNCOVER and PEARLS Galaxy Clusters | data_release | 2026-12-23 | A-helpful |
| [HIZ-005](#hiz-005) | Euclid Quick Data Release (Q1): Strong Lensing Discovery Engine Catalogue (497 Lenses) | catalogue | 2025-03-19 | A-helpful |
| [HIZ-006](#hiz-006) | Euclid DR1-Foundation ECLIPSE Strong Lens Catalogue (15,072 High-Confidence Candidates) | data_release | 2026-11-12 | A-direct |
| [HIZ-007](#hiz-007) | TDCOSMO 2025: Blind Strong-Lensing Time-Delay H0 Measurement Using JWST/Keck/VLT Kinematics | constraint | 2025-06-03 | regime-baseline |
| [HIZ-008](#hiz-008) | TDCOSMO 2026: 3% Hubble Constant Measurement from 11 Time-Delay Quasars and Resolved JWST Kinematics | constraint | 2026-10-10 | A-helpful |
| [HIZ-009](#hiz-009) | Expansion-History-Independent H0 and Mass-Sheet Calibration from GWTC-5.0, Pantheon+, and TDCOSMO 2025 | constraint | 2026-12-09 | A-helpful |
| [HIZ-010](#hiz-010) | DESI Strong Lensing Searches: Single-Fiber (4,110), Pairwise DR1 (2,046+318), DR10 ML, and Cluster Lenses | catalogue | 2025-12-03 | A-helpful |
| [HIZ-011](#hiz-011) | LaStBeRu: Consolidated Pre-Rubin Compilation of >30,000 Strong-Lens Candidates and GR gamma_PPN Test | catalogue | 2025-09-11 | A-helpful |
| [HIZ-012](#hiz-012) | Million-Solar-Mass Dark Object Detected at z = 0.881 via VLBI Gravitational Imaging | finding | 2025-10-08 | A-helpful |
| [HIZ-013](#hiz-013) | JWST Lensed Quasar Dark Matter Survey V: Hints of Core-Collapsed SIDM in 29 Quads | finding | 2026-09-28 | A-helpful |
| [HIZ-014](#hiz-014) | ALMA Long-Baseline Reanalysis of SDP.81: Prior Subhalo Detection Likely Spurious Multipole Degeneracy | finding | 2025-08-04 | regime-baseline |
| [HIZ-015](#hiz-015) | The Dawn of Disks: First Statistical H-alpha Kinematics Sample of 272 Galaxies at z ~ 3.9-6.5 (geko) | finding | 2025-03-27 | A-direct |
| [HIZ-016](#hiz-016) | High Gas and Dark-Matter Fractions in 163 z ~ 4-6 Galaxies Measured with JWST/NIRCam Grism and geko | finding | 2025-10-16 | A-direct |
| [HIZ-017](#hiz-017) | Dynamically Cold Disks at 3 <= z <= 5: Comparison Between ALMA [C II] Observations and TNG50 | finding | 2026-04-21 | regime-baseline |
| [HIZ-018](#hiz-018) | MoM-z14: Highest Spectroscopically Confirmed Galaxy Redshift (z_spec = 14.44, 280 Myr Post-Big Bang) | observation | 2025-05-16 | regime-baseline |
| [HIZ-019](#hiz-019) | Too Many or Too Bright? Four-Year JWST Meta-Analysis of the UV Luminosity Function at z > 9 | finding | 2026-10-08 | regime-baseline |
| [HIZ-020](#hiz-020) | What Shapes the Bright End of the UV Luminosity Function? 1,365 JADES Galaxies (3 <= z <= 9) | finding | 2026-10-27 | regime-baseline |
| [HIZ-021](#hiz-021) | Little Red Dots as Young Supermassive Black Holes (10^5-10^7 Msun) in Dense Ionized Cocoons | finding | 2026-01 | catalogue-only |
| [HIZ-022](#hiz-022) | Black Hole Stars (BH*): Unified Dense-Gas-Envelope Model for 146 JWST Little Red Dots (z = 2-9) | finding | 2026-08-17 | catalogue-only |
| [HIZ-023](#hiz-023) | HERA Phase II First 21-cm Power Spectrum Upper Limits Across 5.6 <= z <= 24.4 | constraint | 2025-11-26 | regime-baseline |
| [HIZ-024](#hiz-024) | NenuFAR Deepest Cosmic Dawn 21-cm Power Spectrum Limits at z = 17.0 and z = 20.3 | constraint | 2025-07-14 | regime-baseline |
| [HIZ-025](#hiz-025) | MWA Deepest 21-cm EoR Limits (268 h EoR0) and Gaussian-Component Improvement at z = 6.5-7.0 | constraint | 2025-08-06 | regime-baseline |
| [HIZ-026](#hiz-026) | LOFAR Multi-Redshift EoR Upper Limits (z = 8.3-10.1) and First 3C196 Field Limit (z = 9.16) | constraint | 2025-04-25 | regime-baseline |
| [HIZ-027](#hiz-027) | EDGES Global 21-cm Pipeline Documentation, Open-Source Software, and Raw Data Public Release | data_release | 2026-05-15 | regime-baseline |
| [HIZ-028](#hiz-028) | COSMOS2025: Definitive COSMOS-Web JWST+HST+Ground Galaxy Catalogue (>700,000 Galaxies) | data_release | 2025-06-03 | catalogue-only |
| [HIZ-029](#hiz-029) | JADES Data Release 4: Complete NIRSpec Spectroscopic Sample (5,190 Targets, 3,297 Robust Redshifts) | data_release | 2025-10-01 | catalogue-only |
| [HIZ-030](#hiz-030) | CEERS DR1.0 Public Photometric, Redshift, and Physical Parameter Catalogue (>80,000 Galaxies) | data_release | 2025-10-09 | catalogue-only |
| [HIZ-031](#hiz-031) | Direct High-Definition Imaging of a Cosmic Web Filament Connecting a Quasar Pair at z ~ 3.22 (MUDF) | image | 2025-01-29 | catalogue-only |

#### HIZ-001

**JWST Strong and Weak Lensing Mass Reconstruction of the Bullet Cluster (1E 0657-56)** — JWST (GO-4598) / Cha, Jee et al. · finding · 2025-03-27 · **A-helpful**

Using new JWST/NIRCam imaging of the Bullet Cluster (1E 0657-56), Cha et al. produced the highest-resolution mass reconstruction of the merger to date without assuming light traces mass. Combining 146 strong-lensing constraints from 37 multiple-image systems with high-density weak-lensing data (398 background sources arcmin^-2), they resolved an elongated NW-SE main cluster with at least three subclumps aligned with brightest cluster galaxies, a compact E-W elongated subcluster, and a tentative mass and intracluster-light (ICL) trail connecting the subcluster toward the main cluster. The mass distribution closely tracks the ICL with a modified Hausdorff distance of 19.80 +/- 12.46 kpc, suggesting a merger history more complex than a simple binary collision.

- **Key data:** sl_constraints: 146 multiple-image constraints from 37 systems; wl_source_density: 398 sources arcmin^-2; mass_icl_hausdorff_distance_kpc: 19.80 +/- 12.46; jwst_program: GO-4598 (PI: M. Bradac); public_zenodo_content: SL_multiple_image_catalog.txt (0.01 MB); 2D convergence FITS map not in Zenodo record
- **EMRF relevance:** Directly informs EMRF's Bullet Cluster regime (currently NOT TESTED — static synthetic illustration only). Supplies real JWST strong-lensing multiple-image constraints and GO-4598 NIRCam data needed to move beyond a synthetic illustration, although the published 2D convergence FITS map and weak-lensing catalog are not in the Zenodo record and would need to be requested from authors or reconstructed from MAST data.
- **Regimes:** Bullet Cluster
- **Caveats:** Peer-reviewed in ApJL (987, L15, July 2025). Only the strong-lensing multiple-image list is hosted on Zenodo; independent X-ray gas map alignment and a public convergence FITS map are still required for a fully pinned EMRF test.
- **Data:** [Zenodo strong-lensing multiple-image catalog (Cha et al. 2025)](https://zenodo.org/records/15208501) — ASCII txt (SL_multiple_image_catalog.txt, 0.01 MB); DOI 10.5281/zenodo.15208501
- **Data:** [MAST JWST GO-4598 Bullet Cluster collection](https://doi.org/10.17909/8zea-jv19) — FITS imaging/spectroscopy via MAST (DOI referenced in search results)
- **Image:** [JWST/NIRCam + Chandra X-ray + dark-matter lensing map composite of the Bullet Cluster (released 2025-06-30, News Release 2025-128)](https://assets.science.nasa.gov/dynamicimage/assets/science/missions/webb/science/2025/06/STScI-01JXZNMPVWMHQN2BSTCBA3YFAQ.png?w=1024&h=430&fit=clip) — credit: NASA, ESA, CSA, STScI, CXC, M. Bradac, S. Cha, M. J. Jee; NASA/STScI public release image (STScI-01JXZNMPVWMHQN2BSTCBA3YFAQ)
- **Citations:**
  - Cha, S., Cho, B. Y., Joo, H., Lee, W., HyeongHan, K., et al. (2025), A High-Caliber View of the Bullet Cluster Through JWST Strong and Weak Lensing Analyses, ApJL 987, L15 — [doi:10.3847/2041-8213/add2f0](https://doi.org/10.3847/2041-8213/add2f0) — [arXiv:2503.21870](https://arxiv.org/abs/2503.21870) *(verification: page-fetched)*
  - NASA Science Release (2025-06-30), NASA Webb 'Pierces' Bullet Cluster, Refines Its Mass (News 2025-128) — [link](https://science.nasa.gov/missions/webb/nasa-webb-pierces-bullet-cluster-refines-its-mass/) *(verification: page-fetched)*

#### HIZ-002

**SIDM Cross-Section Limit from Shock-to-Shock Chronometry in 11 Double Radio Relic Mergers** — Jee, Park & Lee (2026) · constraint · 2026-04-30 · **A-helpful**

Jee, Park & Lee introduced the shock-to-shock distance traced by symmetric double radio relics as a merger chronometer that timestamps the post-pericenter dynamical phase independently of dark-matter self-interaction. Because shock propagation is nearly independent of the self-interaction cross-section while halo-to-halo separation suffers SIDM drag, comparing the two yields a direct bound. Applied to a gold sample of 11 merging clusters hosting symmetric double radio relics, they obtained sigma/m < 0.22 cm^2/g (68% CL) and < 0.63 cm^2/g (95% CL) while marginalizing over mass uncertainty, viewing angle, collision speed, merger phase, impact parameter, and gas profile slope.

- **Key data:** sample_size: 11 symmetric double radio relic merging clusters; sigma_over_m_68cl: < 0.22 cm^2/g; sigma_over_m_95cl: < 0.63 cm^2/g; marginalized_nuisances: mass, viewing angle, collision speed, merger phase, impact parameter, gas profile slope
- **EMRF relevance:** Provides a much cleaner, multi-cluster observational benchmark than single-cluster galaxy-mass offsets for EMRF's Bullet Cluster / merging-cluster regime, constraining any apparent DM-gas drag or non-collisionless behavior.
- **Regimes:** Bullet Cluster
- **Caveats:** Accepted to ApJ (v2 revised 2026-07-09 on arXiv). Relies on radio-relic shock-tracer identification and simulation calibration; no standalone public catalog URL listed on arXiv abstract.
- **Citations:**
  - Jee, M. J., Park, D., & Lee, W. (2026), A New Robust Constraint on the Self-interaction Cross-section of Dark Matter with Double Radio Relic Clusters, accepted to ApJ — [arXiv:2605.00093](https://arxiv.org/abs/2605.00093) *(verification: page-fetched)*

#### HIZ-003

**El Gordo Merging Cluster: Single-State SIDM Core Tension and Two-State SIDM Resolution** — Valdarnini (2025, 2026) · finding · 2026-08-22 · **A-helpful**

In N-body/hydrodynamical simulations of the massive merging cluster El Gordo (ACT-CL J0102-4915), Valdarnini (2025) showed that elastic SIDM with sigma_DM/m_X ~ 4-5 cm^2/g reproduces the observed spatial offsets between mass components and relative line-of-sight peculiar velocities, but produces post-collision cored halos (r_c ~ 300 kpc) whose weak-lensing tangential shear profiles conflict with NFW-like central profiles and cluster-scale upper bounds. A follow-up suite (2026, accepted to ApJ) shows that adding an inelastic, endothermic up-scattering channel (two-state SIDM: elastic ~ 4-5 cm^2/g, inelastic ~ 2-4 cm^2/g, threshold ~ 1200-1600 km/s) reproduces El Gordo's weak-lensing constraints, though conclusions depend strongly on current uncertainties in primary mass and projected DM separation.

- **Key data:** elastic_sigma_over_m: ~4-5 cm^2/g; elastic_only_core_radius: r_c ~ 300 kpc (tension with WL shear); two_state_inelastic_sigma_over_m: ~2-4 cm^2/g; threshold_velocity: ~1200-1600 km/s
- **EMRF relevance:** Illustrates an important systematic tension in merging-cluster DM-gas offset inference: high elastic SIDM values invoked for El Gordo clash with both the double-relic upper limit (sigma/m < 0.63 cm^2/g at 95% CL) and inner WL profiles, underscoring why EMRF's Bullet Cluster regime must test multiple clusters and profile shapes.
- **Regimes:** Bullet Cluster
- **Caveats:** 2025 paper is a workshop talk review; 2026 paper is accepted to ApJ. Strongly sensitive to weak-lensing uncertainties in El Gordo's primary mass and projected separation.
- **Citations:**
  - Valdarnini, R. (2025), An SIDM simulation of the merging cluster El Gordo and its tension between the post collision DM density profiles and weak lensing constraints, Valencia SIDM workshop talk — [arXiv:2509.01298](https://arxiv.org/abs/2509.01298) *(verification: page-fetched)*
  - Valdarnini, R. (2026), Hydrodynamical simulations of the merging cluster El Gordo in a two-state self-interacting dark matter scenario, accepted to ApJ — [arXiv:2608.21844](https://arxiv.org/abs/2608.21844) *(verification: page-fetched)*

#### HIZ-004

**JEWELS: Public JWST Weak-Lensing Pipeline Applied to Seven UNCOVER and PEARLS Galaxy Clusters** — JWST (UNCOVER & PEARLS) / Golubchik, Zitrin, Windhorst et al. · data_release · 2026-12-23 · **A-helpful**

Golubchik et al. introduced JEWELS, a publicly released, non-parametric JWST weak-lensing pipeline that inverts NIRCam image distortions into model-independent projected matter-distribution maps via the Kaiser & Squires method. Validated on Abell 2744 in UNCOVER imaging and on simulated data, the pipeline was applied to six additional PEARLS clusters: MACS J0416.1-2403, MACS J1149.5+2223, El Gordo, RM J121218.5+273255.1, PLCK G165.7+67.0, and CLIO. The authors note it is directly reusable for future JWST cluster lensing and upcoming Nancy Grace Roman Space Telescope wide surveys.

- **Key data:** clusters_mapped: 7; cluster_list: Abell 2744 (UNCOVER), MACS J0416.1-2403, MACS J1149.5+2223, El Gordo, RM J121218.5+273255.1, PLCK G165.7+67.0, CLIO (PEARLS); method: Model-independent Kaiser & Squires inversion from JWST NIRCam WL shear; release_timing: Post-2026-10-12 (submitted 2026-12-23)
- **EMRF relevance:** Very fresh post-2026-10-12 pipeline release giving EMRF a standardized, model-independent JWST weak-lensing mass-mapping tool applicable to merging clusters including El Gordo, Abell 2744, and (with GO-4598 data) the Bullet Cluster.
- **Regimes:** Bullet Cluster
- **Caveats:** Preprint submitted 2026-12-23; not yet peer-reviewed. Abstract states pipeline is made publicly available, but no repository URL appeared in the arXiv abstract page HTML.
- **Citations:**
  - Golubchik, M., Peled, R., Zitrin, A., Windhorst, R. A., Ortiz, R. III, et al. (2026), JWST weak-lensing analysis pipeline (JEWELS) and its application to seven galaxy clusters imaged for the PEARLS and UNCOVER surveys — [arXiv:2612.39760](https://arxiv.org/abs/2612.39760) *(verification: page-fetched)*

#### HIZ-005

**Euclid Quick Data Release (Q1): Strong Lensing Discovery Engine Catalogue (497 Lenses)** — ESA / Euclid Collaboration (Walmsley et al.) · catalogue · 2025-03-19 · **A-helpful**

From just 63 deg^2 (0.45% of Euclid's planned survey area), the Euclid Strong Lensing Discovery Engine identified 497 galaxy-galaxy strong lens candidates, doubling the previously known sample of space-based lens candidates. The catalogue includes 250 grade A systems (243 previously unpublished), including double-source-plane lenses, edge-on disk lenses, complete Einstein rings, quadruply imaged lenses, and numerous small-Einstein-radius (theta_E < 1 arcsec) systems. Discovery combined deep learning, Space Warps citizen-science inspection, expert vetting, and automated system-by-system mass modelling.

- **Key data:** area_deg2: 63; total_candidates: 497; grade_A: 250; grade_A_new: 243; zenodo_data_volume: ~3.5 GB (CSVs + lens/group/recenter cutout zips)
- **EMRF relevance:** Pathfinder space-based homogeneous lens catalogue with public mass-modelling CSVs directly usable for prototyping EMRF SLACS-lensing pipeline upgrades prior to ingesting the larger DR1 ECLIPSE sample.
- **Regimes:** SLACS lensing
- **Caveats:** Submitted to A&A Q1 Special Issue (Mar 2025). Superseded in sample size by Euclid DR1 ECLIPSE (Nov 2026), though Q1 remains a compact, clean benchmark.
- **Data:** [Euclid Q1 SLDE Zenodo record (catalog CSVs, models, cutouts)](https://zenodo.org/records/15025832) — CSV + ZIP (q1_discovery_engine_lens_catalog.csv, modeling_lens_mass.csv, lens.zip 2.91 GB); concept DOI 10.5281/zenodo.15003116
- **Citations:**
  - Euclid Collaboration: Walmsley, M., Holloway, P., Lines, N. E. P., Rojas, K., et al. (2025), Euclid Quick Data Release (Q1): The Strong Lensing Discovery Engine A -- System overview and lens catalogue, submitted to A&A — [arXiv:2503.15324](https://arxiv.org/abs/2503.15324) *(verification: page-fetched)*
  - Euclid Collaboration (2025), Euclid Quick Data Release (Q1): The Strong Lensing Discovery Engine [Data set], Zenodo — [doi:10.5281/zenodo.15025832](https://doi.org/10.5281/zenodo.15025832) — [link](https://zenodo.org/records/15025832) *(verification: page-fetched)*

#### HIZ-006

**Euclid DR1-Foundation ECLIPSE Strong Lens Catalogue (15,072 High-Confidence Candidates)** — ESA / Euclid Collaboration (Lines et al.) · data_release · 2026-11-12 · **A-direct**

Released alongside Euclid DR1-Foundation on 12 November 2026 (~2,000 deg^2), ECLIPSE delivers 15,072 high-confidence strong lens candidates — 6,073 grade A ('sure lens') and 8,999 grade B ('probable lens') — plus 9,010 grade C ('possible lens') systems, surpassing all prior strong-lens catalogues combined. Out of ~900 million DR1 sources, 68 million passed selection and were processed via five ML models, ~7,000 citizen scientists, and 67 experts. The release includes automated PyAutoLens mass models for Grade A+B systems plus deflector photometric redshifts (z = 0.68 +0.33/-0.29), stellar masses (log10(M*/Msun) = 11.39 +0.29/-0.33, Salpeter IMF), and typical Einstein radius 0.85 +0.44/-0.24 arcsec, including 84 double-source-plane and >1,000 candidate disk lenses.

- **Key data:** area_deg2: 2000; high_confidence_AB: 15072; grade_A: 6073; grade_B: 8999; grade_C: 9010; grade_X: 2580; deflector_photoz: 0.68 +0.33/-0.29; deflector_log_mstar_salpeter: 11.39 +0.29/-0.33; median_einstein_radius_arcsec: 0.85 +0.44/-0.24; rare_classes: 84 double-source-plane, >1,000 disk lens candidates, several hundred lensed AGN/quasars; zenodo_volume: ~81 GB across 28 files (core object catalog 3.49 MB, lens models 225.64 MB, ECLIPSE-D properties 25.72 MB)
- **EMRF relevance:** Major post-2026-10-12 milestone directly transforming EMRF's SLACS lensing regime (currently GR baseline utilities only). Supplies >15,000 homogeneous space-based lenses with automated mass models and deflector stellar masses/photo-z in compact downloadable archives (~255 MB for catalog + models + properties), enabling statistical Einstein-radius / mass-to-light scaling tests across orders of magnitude more deflectors than SLACS (~100 lenses).
- **Regimes:** SLACS lensing
- **Caveats:** Submitted to A&A Euclid DR1 Special Issue (v2 revised 2026-11-23). Candidates have photometric redshifts rather than full spectroscopic confirmations, and automated lens models still require selection-function modeling and kinematic follow-up for dynamical mass-profile tests. Full DR1 weak-lensing/clustering cosmology products are slated for mid-2027.
- **Data:** [Euclid DR1 Strong Lens Catalogue (ECLIPSE) on Zenodo](https://zenodo.org/records/19654904) — ZIP/PNG/JPG (ECLIPSE_object_catalogue.zip 3.49 MB, ECLIPSE_lens_models.zip 225.64 MB, ECLIPSE_D_dr1_redshifts_and_physical_properties.zip 25.72 MB, 20 cutout parts); DOI 10.5281/zenodo.19654904
- **Data:** [ECLIPSE interactive catalogue browser](https://euclid-eclipse-lenses.org) — Web catalogue browser
- **Image:** [ECLIPSE strong lensing collage and Grade A+B mosaic (hosted in Zenodo record 19654904)](https://zenodo.org/records/19654904) — credit: ESA / Euclid Consortium (ECLIPSE); See Zenodo record 19654904 (contains strong_lensing_collage.png 6.55 MB and ECLIPSE_grade_AB_mosaic.jpg 121 MB)
- **Citations:**
  - Euclid Collaboration: Lines, N. E. P., Holloway, P., Li, T., Collett, T. E., et al. (2026), Euclid Data Release 1 (DR1). Euclid Lens Identification Pipeline and Scientific Exploration (ECLIPSE) A: Strong lens catalogue overview, submitted to A&A — [arXiv:2611.15883](https://arxiv.org/abs/2611.15883) *(verification: page-fetched)*
  - Euclid Collaboration (2026), Euclid DR1 Strong Lens Catalogue (ECLIPSE) [Data set], Zenodo — [doi:10.5281/zenodo.19654904](https://doi.org/10.5281/zenodo.19654904) — [link](https://zenodo.org/records/19654904) *(verification: page-fetched)*

#### HIZ-007

**TDCOSMO 2025: Blind Strong-Lensing Time-Delay H0 Measurement Using JWST/Keck/VLT Kinematics** — TDCOSMO Collaboration (Birrer et al.) · constraint · 2025-06-03 · **regime-baseline**

TDCOSMO 2025 performed a blind hierarchical analysis of 8 strongly lensed quasars with new deflector stellar velocity dispersions (integrated JWST for 5, VLT-MUSE for 2, resolved Keck+JWST for RXJ1131-1231), combined with non-time-delay lenses from SLACS (11 systems with Keck-KCWI resolved kinematics) and SL2S (4 systems). Maximally accounting for the mass-sheet degeneracy in deflector mass profiles, they inferred H0 = 71.6 +3.9/-3.3 km s^-1 Mpc^-1 in flat LCDM with Pantheon+ Omega_m, reaching 4.6% precision when combining with SLACS+SL2S, and consistent results with DES-SN5YR or DESI-DR2 BAO.

- **Key data:** time_delay_lenses: 8; external_control_lenses: 11 SLACS (Keck-KCWI resolved) + 4 SL2S; H0_flat_LCDM_kms_Mpc: 71.6 +3.9/-3.3; precision_with_slacs_sl2s: 4.6%
- **EMRF relevance:** Establishes the 2025 peer-reviewed GR+MSD baseline for EMRF's SLACS lensing and late-time expansion regimes, tying SLACS deflector kinematics directly into time-delay distance constraints.
- **Regimes:** SLACS lensing, late-time expansion
- **Caveats:** Published in A&A 704, A63 (2025); superseded in sample size and precision by TDCOSMO 2026 (arXiv:2610.14781).
- **Citations:**
  - TDCOSMO Collaboration: Birrer, S., Buckley-Geer, E. J., Cappellari, M., Courbin, F., et al. (2025), TDCOSMO 2025: Cosmological constraints from strong lensing time delays, A&A 704, A63 — [doi:10.1051/0004-6361/202555801](https://doi.org/10.1051/0004-6361/202555801) — [arXiv:2506.03023](https://arxiv.org/abs/2506.03023) *(verification: page-fetched)*

#### HIZ-008

**TDCOSMO 2026: 3% Hubble Constant Measurement from 11 Time-Delay Quasars and Resolved JWST Kinematics** — TDCOSMO Collaboration (Birrer et al.) · constraint · 2026-10-10 · **A-helpful**

Expanding to 11 time-delay lensed quasars (9 with spatially resolved kinematics including 6 from JWST-NIRSpec, 3 lens models upgraded to JWST-NIRCam, direct axisymmetric dynamical modeling, and Euclid Flagship line-of-sight convergence), TDCOSMO 2026 reports a blind flat-LCDM measurement of H0 = 71.1 +2.4/-2.3 km s^-1 Mpc^-1 (3.3% uncertainty, improving to 3.0% with SLACS+SL2S) using a DES-Dovekie Omega_m prior. In the companion PRL submission, replacing SN with DESI BAO yields a 'no-SN' late-universe H0 in 3.7 sigma tension with Planck (2.7 sigma even without the local distance ladder). Combining TDCOSMO+SLACS+SL2S with DESI-DR2 and DES-Dovekie disfavors w = -1 at 2.3-2.5 sigma (w0 = -0.85 +0.07/-0.06, wa = -0.48 +0.46/-0.44 in w0waCDM). Supporting papers include the first JWST-NIRSpec 2D kinematics pipeline for RXJ1131-1231 (TDCOSMO XXIV) and SDSSJ1433+6007 flexible MSD modeling finding lambda_int = 1.12 +0.05/-0.06 (TDCOSMO XXV).

- **Key data:** time_delay_lenses: 11 (9 spatially resolved kinematics; 6 JWST-NIRSpec; 3 JWST-NIRCam lens models); H0_flat_LCDM_kms_Mpc: 71.1 +2.4/-2.3 (3.3% TDCOSMO alone; 3.0% with SLACS+SL2S); hubble_tension_no_sn: 3.7 sigma vs Planck (2.7 sigma excluding LDL entirely); dark_energy_w0wa: w0 = -0.85 +0.07/-0.06, wa = -0.48 +0.46/-0.44 (2.3-2.5 sigma from w=-1 with DESI-DR2 + DES-Dovekie); sdssj1433_lambda_int: 1.12 +0.05/-0.06 (TDCOSMO XXV, H0 = 73.2 +4.8/-4.7)
- **EMRF relevance:** Landmark late-2026 update touching both EMRF's SLACS lensing and late-time expansion regimes. Provides the tightest non-distance-ladder late-universe H0 measurement while preserving full mass-sheet degeneracy flexibility, and tests w(z) jointly with DESI-DR2 and DES-Dovekie.
- **Regimes:** SLACS lensing, late-time expansion
- **Caveats:** Main 2026 papers (arXiv:2610.14781, 2610.14881) submitted to PRD/PRL (v2 revised 2026-10-29); data and likelihoods stated to be made publicly available upon acceptance. Supporting papers TDCOSMO XXIV and XXV are accepted/published.
- **Citations:**
  - TDCOSMO Collaboration: Birrer, S., Cappellari, M., Courbin, F., Fassnacht, C. D., et al. (2026), TDCOSMO 2026: A 3% measurement of the Hubble constant from strong lensing and stellar kinematics, submitted to PRD — [arXiv:2610.14781](https://arxiv.org/abs/2610.14781) *(verification: page-fetched)*
  - TDCOSMO Collaboration: Birrer, S., Cappellari, M., Courbin, F., Fassnacht, C. D., et al. (2026), TDCOSMO 2026: new insights on the Hubble tension from strong lensing time delays, submitted to PRL — [arXiv:2610.14881](https://arxiv.org/abs/2610.14881) *(verification: page-fetched)*
  - Shajib, A. J., Treu, T., Suyu, S. H., Law, D., Yildirim, A., et al. (2026), TDCOSMO XXIV. First spatially resolved kinematics of the lens galaxy obtained using JWST-NIRSpec to improve time-delay cosmography, A&A 707, A314 — [doi:10.1051/0004-6361/202556126](https://doi.org/10.1051/0004-6361/202556126) — [arXiv:2506.21665](https://arxiv.org/abs/2506.21665) *(verification: page-fetched)*
  - Sheu, W., Treu, T., Millon, M., Dux, F., Williams, D., et al. (2026), TDCOSMO XXV: Measuring H0 to 6.5% precision with quasar strong lensing and maximally flexible mass-sheet dynamics, Phys. Rev. D 114, 063509 — [doi:10.1103/rlrr-pzck](https://doi.org/10.1103/rlrr-pzck) — [arXiv:2604.14145](https://arxiv.org/abs/2604.14145) *(verification: page-fetched)*

#### HIZ-009

**Expansion-History-Independent H0 and Mass-Sheet Calibration from GWTC-5.0, Pantheon+, and TDCOSMO 2025** — Qi & Zhang (2026) · constraint · 2026-12-09 · **A-helpful**

Using the FLRW distance sum rule without assuming an expansion history, Qi & Zhang combine unanchored Pantheon+ Type Ia supernovae (shape to z ~ 2.3), 231 GWTC-5.0 binary black hole spectral sirens plus bright siren GW170817 (absolute distance scale), and all 7 TDCOSMO 2025 time-delay lenses inside the SN redshift range. They obtain H0 = 74.0 +4.1/-3.7 km s^-1 Mpc^-1 (1.8 sigma above Planck) and calibrate the internal mass-sheet transformation parameter independently of stellar kinematics as lambda_int,0 = 1.05 +0.18/-0.13, agreeing with kinematic values.

- **Key data:** gw_sirens: 231 GWTC-5.0 BBH spectral sirens + GW170817; tdcosmo_lenses_used: 7; H0_kms_Mpc: 74.0 +4.1/-3.7; lambda_int_0_no_kinematics: 1.05 +0.18/-0.13
- **EMRF relevance:** Post-2026-10-12 multi-probe cross-check linking EMRF's SLACS lensing, late-time expansion, and GW170817 regimes; provides a dynamics-free test of the leading systematic (internal mass-sheet degeneracy) in strong-lensing cosmography.
- **Regimes:** SLACS lensing, late-time expansion
- **Caveats:** Recent preprint (submitted 2026-12-09), not yet peer-reviewed. Spectral-siren absolute scale depends on BBH population mass-distribution assumptions.
- **Citations:**
  - Qi, J.-Z., & Zhang, X. (2026), Cosmological-Model-Independent H0 from GWTC-5.0 Standard Sirens, Unanchored Type Ia Supernovae, and TDCOSMO Time-Delay Lenses — [arXiv:2612.15168](https://arxiv.org/abs/2612.15168) *(verification: page-fetched)*

#### HIZ-010

**DESI Strong Lensing Searches: Single-Fiber (4,110), Pairwise DR1 (2,046+318), DR10 ML, and Cluster Lenses** — DESI Collaboration / Karp et al., Hsu et al., Huang et al., Inchausti et al., Zhang et al. · catalogue · 2025-12-03 · **A-helpful**

A wave of 2025-2026 DESI strong-lensing catalogues establishes the modern spectroscopic successor to SLACS. Karp et al. (ApJ 2026) selected 4,110 strong-lens candidates (3,887 new; ~53% expected true lenses, theta_E = 0.1-4 arcsec) from 5,837,154 DESI LRGs via background [O II] emission lines. Hsu et al. pioneered pairwise spectroscopic searches in DESI DR1, finding 2,046 conventional candidates (1,906 new) plus 318 dwarf-galaxy 'dimple lens' candidates (M_halo <= 10^13 Msun). Complementary efforts confirmed 20/73 EDR targets (Foundry II), extended deep-learning searches across ~14,000 deg^2 of Legacy DR10, and targeted cluster-scale strong lenses.

- **Key data:** single_fiber_candidates: 4,110 (3,887 new) from 5,837,154 LRGs; ~53% expected purity; pairwise_dr1_candidates: 2,046 conventional (1,906 new) + 318 dimple-lens candidates; legacy_dr10_area_deg2: ~14,000; foundry_ii_edr_confirmed: 20 of 73 observed candidates
- **EMRF relevance:** Direct spectroscopic successors to SLACS for EMRF's SLACS lensing regime; provides deflector and source redshifts immediately from DESI fibers (unlike photo-z-only imaging candidates), plus novel dwarf-scale dimple lenses for testing low-mass halo profiles.
- **Regimes:** SLACS lensing
- **Caveats:** Karp et al. is published in ApJ 999, 198 (2026); companion DESI papers are arXiv preprints/submissions. High-resolution imaging confirmation (e.g., Euclid/HST/JWST) is still needed to measure Einstein radii for single-fiber candidates.
- **Citations:**
  - Karp, J. S. M., Schlegel, D. J., Huang, X., Padmanabhan, N., Bolton, A. S., et al. (2026), The DESI Single Fiber Lens Search. I. Four Thousand Spectroscopically Selected Galaxy-Galaxy Gravitational Lens Candidates, ApJ 999, 198 — [doi:10.3847/1538-4357/ae3f06](https://doi.org/10.3847/1538-4357/ae3f06) — [arXiv:2512.04275](https://arxiv.org/abs/2512.04275) *(verification: page-fetched)*
  - Hsu, Y.-M., Huang, X., Storfer, C. J., Inchausti, J. C., Schlegel, D., et al. (2025), A New Way to Discover Strong Gravitational Lenses: Pair-wise Spectroscopic Search from DESI DR1, submitted to ApJS — [arXiv:2509.16033](https://arxiv.org/abs/2509.16033) *(verification: page-fetched)*
  - Inchausti, J. C., Storfer, C. J., Huang, X., Hsu, Y.-M., Kaufmann, B., et al. (2025), Strong Lens Discoveries in DESI Legacy Imaging Surveys DR10 with Two Deep Learning Architectures — [arXiv:2508.20087](https://arxiv.org/abs/2508.20087) *(verification: page-fetched)*
  - Huang, X., Inchausti, J. C., Storfer, C. J., Tabares-Tarquinio, S., Moustakas, J., et al. (2025), DESI Strong Lens Foundry II: DESI Spectroscopy for Strong Lens Candidates — [arXiv:2509.18089](https://arxiv.org/abs/2509.18089) *(verification: page-fetched)*
  - Zhang, Z., Li, N., Mao, S., Zou, H., & He, Z. (2026), Searching for Galaxy Cluster-Scale Strong lenses from the DESI Legacy Imaging Surveys — [arXiv:2601.11054](https://arxiv.org/abs/2601.11054) *(verification: page-fetched)*

#### HIZ-011

**LaStBeRu: Consolidated Pre-Rubin Compilation of >30,000 Strong-Lens Candidates and GR gamma_PPN Test** — de Oliveira, Franca & Makler (2025) · catalogue · 2025-09-11 · **A-helpful**

In preparation for the Vera C. Rubin Observatory LSST ten-year survey, LaStBeRu ('Last Stand Before Rubin') consolidates over 30,000 unique literature strong-lens candidates cross-matched with photometric/spectroscopic redshifts and velocity dispersions (sigma_v), plus subarcsecond cutouts from CFHTLens, CS82, RCSLens, KiDS, HSC, DES, and DESI Legacy. Using these data to combine null-geodesic strong lensing with non-relativistic stellar kinematics, the authors perform an independent ground-based-only constraint on the Post-Newtonian parameter gamma_PPN, obtaining the tightest combined constraint consistent with GR at ~1 sigma.

- **Key data:** unique_candidates: >30,000; imaging_surveys_cutouts: CFHTLens, CS82, RCSLens, KiDS, HSC, DES, DESI Legacy; gr_test: gamma_PPN consistent with GR at ~1 sigma
- **EMRF relevance:** Consolidated watch list and cross-matched sigma_v/redshift baseline ahead of Rubin LSST for EMRF's SLACS lensing regime; also demonstrates a direct GR gamma_PPN consistency test combining lensing and stellar kinematics.
- **Regimes:** SLACS lensing
- **Caveats:** Preprint (Sep 2025). Heterogeneous literature compilation (unlike homogeneous Euclid DR1 ECLIPSE); exact public table download URL was not embedded on the arXiv abstract HTML.
- **Citations:**
  - de Oliveira, R. A., Franca, J. P. C., & Makler, M. (2025), The Last Stand Before Rubin: a consolidated sample of strong lensing systems in wide-field surveys — [arXiv:2509.09798](https://arxiv.org/abs/2509.09798) *(verification: page-fetched)*

#### HIZ-012

**Million-Solar-Mass Dark Object Detected at z = 0.881 via VLBI Gravitational Imaging** — Global VLBI / Powell, McKean, Vegetti et al. · finding · 2025-10-08 · **A-helpful**

Using milli-arcsecond-resolution global VLBI observations of a thin strongly lensed radio arc, Powell et al. detected an extremely low-mass dark perturber via non-parametric gravitational imaging and confirmed it with parametric modelling. At an assumed redshift z = 0.881, the object encloses m_80 = (1.13 +/- 0.04) x 10^6 Msun within a projected radius of 80 pc (26 sigma significance, 3.3% fractional mass uncertainty, 194 uas astrometric uncertainty), making it the lowest-mass object detected purely gravitationally at cosmological distance by roughly two orders of magnitude.

- **Key data:** m_80_Msun: (1.13 +/- 0.04) x 10^6; significance: 26 sigma; fractional_mass_error: 3.3%; astrometric_uncertainty_uas: 194; assumed_redshift: 0.881
- **EMRF relevance:** Extends gravitational-lensing mass tests down to the 10^6 Msun sub-galactic regime, relevant as a small-scale dark-matter benchmark alongside EMRF's SLACS lensing and galaxy-scale constraints.
- **Regimes:** SLACS lensing
- **Caveats:** Published in Nature Astronomy (Oct 2025). Single-object detection; exact nature (CDM subhalo, dense core-collapsed SIDM halo, dwarf remnant) requires population statistics.
- **Citations:**
  - Powell, D. M., McKean, J. P., Vegetti, S., Spingola, C., White, S. D. M., et al. (2025), A million-solar-mass object detected at cosmological distance using gravitational imaging, Nature Astronomy — [doi:10.1038/s41550-025-02651-2](https://doi.org/10.1038/s41550-025-02651-2) — [arXiv:2510.07382](https://arxiv.org/abs/2510.07382) *(verification: page-fetched)*

#### HIZ-013

**JWST Lensed Quasar Dark Matter Survey V: Hints of Core-Collapsed SIDM in 29 Quads** — JWST / Gilman, Nierenberg et al. · finding · 2026-09-28 · **A-helpful**

Analyzing flux ratios across 29 quadruply imaged quasars, Gilman et al. performed a population-level inference on the abundance of core-collapsed halos and subhalos in the mass range 10^6 - 10^10.7 Msun. Their model shows a strong preference for core-collapsed perturbers, with Bayes factors disfavoring CDM relative to SIDM ranging from 8:1 to 24:1 depending on assumed subhalo abundance and inner structure. Reproducing the data without core collapse requires both an unexpectedly high globular-cluster abundance and more subhalos than predicted by N-body simulations.

- **Key data:** quad_lenses: 29; perturber_mass_range_Msun: 10^6 to 10^10.7; bayes_factor_sidm_vs_cdm: 8:1 to 24:1 favoring SIDM
- **EMRF relevance:** Important sub-galactic lensing anomaly contrasting with cluster-scale SIDM upper limits (double radio relics < 0.22-0.63 cm^2/g), pointing toward velocity-dependent or core-collapsing small-scale behavior relevant to EMRF's SLACS lensing and dark-matter comparisons.
- **Regimes:** SLACS lensing
- **Caveats:** Preprint submitted to PRD (v2 revised 2026-10-14). Moderate statistical preference (8:1-24:1 Bayes factors), sensitive to unmodeled baryonic/globular-cluster populations and smooth macro-lens multipoles.
- **Citations:**
  - Gilman, D., Nierenberg, A. M., Gurian, J., Paugnat, H., Gannon, C., et al. (2026), JWST lensed quasar dark matter survey V: Hints of self-interacting dark matter from 29 quadruply imaged quasars, submitted to PRD — [arXiv:2609.35974](https://arxiv.org/abs/2609.35974) *(verification: page-fetched)*
  - Gannon, C., Nierenberg, A., Benson, A., Keeley, R., Du, X., et al. (2025), Dark Matter Substructure: A Lensing Perspective — [arXiv:2501.17362](https://arxiv.org/abs/2501.17362) *(verification: page-fetched)*

#### HIZ-014

**ALMA Long-Baseline Reanalysis of SDP.81: Prior Subhalo Detection Likely Spurious Multipole Degeneracy** — ALMA / Stacey, Powell, Vegetti, McKean et al. · finding · 2025-08-04 · **regime-baseline**

Reanalyzing ALMA long-baseline observations of the benchmark lensed dusty star-forming galaxy SDP.81, Stacey et al. found no evidence for two previously reported low-mass subhalos, even though mock tests showed a real ~10^9 Msun subhalo would have yielded a log Bayes factor of 29. Instead, the signal is well explained by smooth-lens angular complexity in the form of m = 3 and m = 4 multipoles. The authors recommend requiring multipoles up to 4th order in all future lensing substructure searches.

- **Key data:** system: SDP.81 (ALMA long-baseline); mock_recovery_log_bayes_factor: 29 for ~10^9 Msun subhalo; key_degeneracy: m = 3, 4 multipoles mimicking individual subhalo
- **EMRF relevance:** Critical methodological warning for EMRF's SLACS lensing and substructure claims: smooth mass-model misspecification (omitted m=3,4 multipoles) can mimic spurious ~10^9 Msun dark perturbers. Also highlights emerging image-number anomaly diagnostics (arXiv:2511.16971).
- **Regimes:** SLACS lensing
- **Caveats:** Accepted/published in A&A 703, A285 (2025).
- **Citations:**
  - Stacey, H. R., Powell, D. M., Vegetti, S., McKean, J. P., Wen, D., et al. (2025), Investigation of mass substructure in gravitational lens system SDP.81 with ALMA long-baseline observations, A&A 703, A285 — [doi:10.1051/0004-6361/202555967](https://doi.org/10.1051/0004-6361/202555967) — [arXiv:2508.02776](https://arxiv.org/abs/2508.02776) *(verification: page-fetched)*
  - Hou, W., Liu, J., & Liao, K. (2026), Probing Dark Matter Substructure with Image Number Anomaly in Strong Lensing Systems, Phys. Rev. D 113, 103542 — [doi:10.1103/n8d8-1jdn](https://doi.org/10.1103/n8d8-1jdn) — [arXiv:2511.16971](https://arxiv.org/abs/2511.16971) *(verification: page-fetched)*

#### HIZ-015

**The Dawn of Disks: First Statistical H-alpha Kinematics Sample of 272 Galaxies at z ~ 3.9-6.5 (geko)** — JWST (JADES, FRESCO, CONGRESS) / Danhaive, Tacchella et al. · finding · 2025-03-27 · **A-direct**

Danhaive et al. presented the first population-representative sample of spatially resolved ionized-gas (H-alpha) kinematics at z ~ 3.9-6.5: 272 emitters in GOODS-S and GOODS-N modeled forward with the Bayesian grism code geko across log(M*/Msun) ~ 8-10 and SFR ~ 0.3-100 Msun/yr. Typical ionized-gas dispersions reach sigma_0 ~ 100 km/s with v/sigma_0 ~ 1-2; the fraction of rotationally supported systems (v/sigma_0 > 1) rises slightly from 36 +/- 6% at z ~ 5.5 to 41 +/- 6% at z ~ 4.5 (9 < log M* < 10), showing that dynamically cold disks do not dominate the typical high-z galaxy population.

- **Key data:** sample_size: 272; redshift_range: z ~ 3.9-6.5; stellar_mass_range: log(M*/Msun) ~ 8-10 (representative down to ~9); median_sigma0_kms: ~100; typical_v_over_sigma: ~1-2; rotation_supported_fraction: 36 +/- 6% (z~5.5) to 41 +/- 6% (z~4.5)
- **EMRF relevance:** Directly addresses EMRF's high-redshift disks regime (currently 'observational sample, corrections and specified prediction still required'). Replaces anecdote-driven individual cold disks with a 272-galaxy forward-modeled kinematic sample at z ~ 4-6 with PSF/instrumental corrections built into geko.
- **Regimes:** high-redshift disks
- **Caveats:** Published in MNRAS (2025, 3249-3302, DOI 10.1093/mnras/staf1540). Traces warm ionized gas (H-alpha) rather than cold neutral/molecular gas ([C II]/CO), which can show systematically lower velocity dispersions.
- **Data:** [JADES MAST archive (underlying imaging & spectroscopy)](https://archive.stsci.edu/hlsp/jades) — FITS/HLSP via MAST
- **Citations:**
  - Danhaive, A. L., Tacchella, S., Ubler, H., de Graaff, A., Egami, E., et al. (2025), The dawn of disks: unveiling the turbulent ionised gas kinematics of the galaxy population at z~4-6 with JWST/NIRCam grism spectroscopy, MNRAS 3249-3302 — [doi:10.1093/mnras/staf1540](https://doi.org/10.1093/mnras/staf1540) — [arXiv:2503.21863](https://arxiv.org/abs/2503.21863) *(verification: page-fetched)*
  - Danhaive, A. L., Tacchella, S., McClymont, W., Robertson, B., Carniani, S., et al. (2026), Beyond the stars: Linking H-alpha sizes, kinematics, and star formation in galaxies at z~4-6 with JWST grism surveys and geko, MNRAS — [doi:10.1093/mnras/stag437](https://doi.org/10.1093/mnras/stag437) — [arXiv:2510.06315](https://arxiv.org/abs/2510.06315) *(verification: page-fetched)*

#### HIZ-016

**High Gas and Dark-Matter Fractions in 163 z ~ 4-6 Galaxies Measured with JWST/NIRCam Grism and geko** — JWST (FRESCO, CONGRESS, JADES) / Danhaive, Tacchella et al. · finding · 2025-10-16 · **A-direct**

Extending geko H-alpha morpho-kinematics to 163 galaxies at z ~ 4-6 (log M* ~ 7-10, log M_dyn ~ 9-11) with scaling-relation gas masses, Danhaive et al. inferred high median gas fractions (<f_gas> = 0.77 relative to baryonic mass) and high inner dark-matter fractions (<f_DM(r < r_e)> = 0.73 within r_e ~ 0.5-1 kpc). About two-thirds of systems are DM-dominated inside r_e. Both f_gas and f_DM decline with M*, f_DM anticorrelates with baryonic surface density Sigma_bar, and the stellar Tully-Fisher relation shows tentative offset to higher v_circ with large scatter. Low f_DM (<= 0.4) systems favor cored inner halos while high f_DM favors cuspier/contracted profiles.

- **Key data:** sample_size: 163; redshift_range: z ~ 4-6; stellar_mass_range: log(M*/Msun) ~ 7-10; dynamical_mass_range: log(M_dyn/Msun) ~ 9-11; median_f_gas: 0.77; median_f_DM_within_re: 0.73; dm_dominated_fraction: ~2/3 within r_e ~ 0.5-1 kpc
- **EMRF relevance:** Directly supplies the baryonic vs dynamical decomposition (M*, M_gas via f_gas, M_dyn, f_DM, r_e, Sigma_bar) needed to specify and test a high-redshift-disk prediction for EMRF Candidate A, including direct comparison to the z~0 RAR/SPARC regime.
- **Regimes:** high-redshift disks
- **Caveats:** Published in MNRAS (2026, DOI 10.1093/mnras/stag119). Gas masses are inferred from scaling relations rather than direct CO/[C II] detections, and aperture sizes (r_e ~ 0.5-1 kpc) are much smaller than outer SPARC radii.
- **Data:** [JADES MAST archive (underlying imaging & spectroscopy)](https://archive.stsci.edu/hlsp/jades) — FITS/HLSP via MAST
- **Citations:**
  - Danhaive, A. L., Tacchella, S., Bunker, A. J., Curtis-Lake, E., de Graaff, A., et al. (2026), The dark side of early galaxies: geko uncovers dark-matter fractions at z~4-6, MNRAS — [doi:10.1093/mnras/stag119](https://doi.org/10.1093/mnras/stag119) — [arXiv:2510.14779](https://arxiv.org/abs/2510.14779) *(verification: page-fetched)*

#### HIZ-017

**Dynamically Cold Disks at 3 <= z <= 5: Comparison Between ALMA [C II] Observations and TNG50** — TNG50 / ALMA comparison (He, Guo, Fraternali et al.) · finding · 2026-04-21 · **regime-baseline**

Constructing mock emission-line datacubes of massive (M* >= 10^10 Msun) star-forming galaxies in TNG50 at 3 <= z <= 5 and analyzing them identically to ALMA [C II] observations, He et al. find that simulated galaxies typically have V/sigma ~ 2-3 — lower than observed dynamically cold disks — though a subset reach V/sigma > 5. Extreme V/sigma >= 10 cold-disk phases are transient (<= 200 Myr) and driven by aligned gas accretion and lower accretion rates; by z = 0, one-third evolve into massive disks and two-thirds into early-type galaxies.

- **Key data:** mass_cut: M* >= 10^10 Msun; redshift_range: 3 <= z <= 5; typical_sim_v_over_sigma: 2-3; cold_phase_v_ge_10_lifetime: <= 200 Myr
- **EMRF relevance:** Establishes the LCDM hydrodynamical-simulation baseline and selection-bias warning (transient V/sigma >= 10 phases vs population averages) for EMRF's high-redshift disks regime.
- **Regimes:** high-redshift disks
- **Caveats:** Preprint (Apr 2026), not yet peer-reviewed. Compares massive (M* >= 10^10 Msun) galaxies only, unlike the lower-mass JWST grism sample in Danhaive et al.
- **Citations:**
  - He, Y., Guo, Q., Fraternali, F., Yang, H., Liao, S., et al. (2026), Dynamically cold discs in high-redshift galaxies: comparison between ALMA observations and TNG50 — [arXiv:2604.19543](https://arxiv.org/abs/2604.19543) *(verification: page-fetched)*

#### HIZ-018

**MoM-z14: Highest Spectroscopically Confirmed Galaxy Redshift (z_spec = 14.44, 280 Myr Post-Big Bang)** — JWST / Mirage or Miracle (MoM) Survey (Naidu, Oesch et al.) · observation · 2025-05-16 · **regime-baseline**

MoM-z14 is a luminous (M_UV = -20.2) galaxy in the COSMOS field spectroscopically confirmed with JWST NIRSpec/PRISM at z_spec = 14.44 +/- 0.02 via a sharp Lyman-alpha break and ~3 sigma detections of five rest-UV emission lines — pushing the spectroscopic frontier to ~280 Myr after the Big Bang. Its implied bright z ~ 14-15 number density across ~350 arcmin^2 is 182 +329/-105 times above pre-JWST consensus models. Extremely compact (r_e = 74 +15/-12 pc) yet elongated (b/a = 0.25 +0.11/-0.06), MoM-z14 shows rising star formation (SFR_5Myr/SFR_50Myr = 9.9 +3.0/-5.8), blue slope (beta = -2.5 +/- 0.2), weak damping wing, and super-solar [N/C] > 1.

- **Key data:** z_spec: 14.44 +/- 0.02; cosmic_age_myr: 280; M_UV: -20.2; number_density_excess: 182 +329/-105 x pre-JWST consensus; r_e_pc: 74 +15/-12; axis_ratio_b_over_a: 0.25 +0.11/-0.06; nitrogen_carbon: [N/C] > 1
- **EMRF relevance:** Current spectroscopic frontier benchmark for EMRF's cosmic dawn regime (note: EMRF's current note rightly flags that a prescribed collapse time does not predict a measured galaxy population).
- **Regimes:** cosmic dawn
- **Caveats:** Published in The Open Journal of Astrophysics (v2 revised 2026-01-28). Remains the highest confirmed redshift as of Oct 2026 (arXiv:2610.12121).
- **Citations:**
  - Naidu, R. P., Oesch, P. A., Brammer, G., Weibel, A., Li, Y., et al. (2026), A Cosmic Miracle: A Remarkably Luminous Galaxy at z_spec=14.44 Confirmed with JWST, Open Journal of Astrophysics — [arXiv:2505.11263](https://arxiv.org/abs/2505.11263) *(verification: page-fetched)*

#### HIZ-019

**Too Many or Too Bright? Four-Year JWST Meta-Analysis of the UV Luminosity Function at z > 9** — CSI: Sesto Review / Fontana, Atek, Bromm, Bunker et al. · finding · 2026-10-08 · **regime-baseline**

This community review synthesizes four years of JWST deep and wide surveys characterizing galaxies in the first 500 Myr (z > 9 up to z = 14.44). Performing a meta-analysis of the global UV luminosity function evolution, the authors quantify the excess of bright/numerous early galaxies relative to pre-JWST predictions and compare astrophysical explanations (feedback, bursty star formation, dust, IMF) with proposed cosmological modifications. Notably, they highlight the continuing failure to spectroscopically confirm any galaxy candidate beyond z = 15 and outline requirements for future surveys to break that barrier.

- **Key data:** redshift_frontier: z > 9 to z = 14.44 (no confirmed z > 15); scope: 4-year JWST survey meta-analysis, 24 pages, 12 figures
- **EMRF relevance:** Authoritative late-2026 observational synthesis for EMRF's cosmic dawn regime, framing what a genuine predictive theory must reproduce (full UVLF evolution from z=9 to 14.44, not just a single collapse timescale).
- **Regimes:** cosmic dawn
- **Caveats:** Submitted to Open Journal of Astrophysics (2026-10-08). Review paper summarizing heterogeneous survey selection functions.
- **Citations:**
  - Fontana, A., Atek, H., Bromm, V., Bunker, A. J., Castellano, M., et al. (2026), Too many or too bright? Status and perspectives in the study of the UV Luminosity Function at z>10, submitted to OJA — [arXiv:2610.12121](https://arxiv.org/abs/2610.12121) *(verification: page-fetched)*

#### HIZ-020

**What Shapes the Bright End of the UV Luminosity Function? 1,365 JADES Galaxies (3 <= z <= 9)** — JWST / JADES (Stoffers, Tacchella, Maiolino et al.) · finding · 2026-10-27 · **regime-baseline**

Modeling 1,365 spectroscopically confirmed JADES galaxies at 3 <= z <= 9 with flexible star-formation histories (three priors), two-component dust attenuation, and nebular emission, Stoffers et al. disentangled burst-driven UV brightening from stellar mass and dust. While bursts boost UV brightness at fixed stellar mass (odds of rising SFH increasing up to 2.3x per magnitude below 10^9 Msun), galaxies with M_UV < -20 at z = 3-5 are predominantly massive and ~half have declining SFHs. Sensitivity tests show dust attenuation dominates bright-end number counts, whereas removing SFH scatter shifts counts by at most 0.17 dex.

- **Key data:** sample_size: 1,365 spectroscopically confirmed JADES galaxies; redshift_range: 3 <= z <= 9; sfh_scatter_effect: <= 0.17 dex on bright-end counts; public_tables: 10 machine-readable CSV tables on Zenodo
- **EMRF relevance:** Post-2026-10-12 empirical control for EMRF's cosmic dawn regime, demonstrating with open CSV tables that dust attenuation and stellar mass — rather than burstiness alone — dominate the absolute bright end of the UVLF.
- **Regimes:** cosmic dawn
- **Caveats:** Submitted to MNRAS (2026-10-27). Covers z = 3-9; extrapolation to z > 10 assumes similar dust/SFH physics.
- **Data:** [Zenodo machine-readable CSV tables (Stoffers et al. 2026)](https://zenodo.org/records/23697784) — 10 CSV files (Table1, TableS1-S6, TableC1-C3); DOI 10.5281/zenodo.23697784
- **Citations:**
  - Stoffers, A., Tacchella, S., Johnson, B. D., Robertson, B., Maiolino, R., et al. (2026), What shapes the bright end of the UV luminosity function? Stellar mass, star-formation variability, and dust in JADES, submitted to MNRAS — [doi:10.5281/zenodo.23697784](https://doi.org/10.5281/zenodo.23697784) — [arXiv:2610.37643](https://arxiv.org/abs/2610.37643) *(verification: page-fetched)*

#### HIZ-021

**Little Red Dots as Young Supermassive Black Holes (10^5-10^7 Msun) in Dense Ionized Cocoons** — JWST / Rusakov, Watson et al. · finding · 2026-01 · **catalogue-only**

In Nature (2026), Rusakov et al. showed that the broad hydrogen and helium emission lines in high-quality JWST spectra of compact high-z 'little red dots' (LRDs) are broadened by electron scattering around narrow intrinsic cores rather than purely virial motions. The required compact sizes (light days) and extreme electron column densities point to SMBH accretion, while the narrow intrinsic cores reduce inferred black-hole masses by two orders of magnitude to 10^5-10^7 Msun. Reprocessed nebular emission from dense ionized cocoons naturally explains LRDs' red optical spectra, near-Eddington growth, mild outflows, and famously weak X-ray and radio emission.

- **Key data:** revised_smbh_mass_Msun: 10^5 to 10^7 (~2 dex lower than prior virial estimates); broadening_mechanism: electron scattering in dense ionized cocoon (light-day scale)
- **EMRF relevance:** Resolving the 'overmassive early SMBH' puzzle in cosmic dawn context; reduces apparent tension with standard black-hole-galaxy coevolution, though not a direct EMRF Candidate A/B test.
- **Regimes:** cosmic dawn
- **Caveats:** Peer-reviewed in Nature 649, 574-579 (2026). Debate continues on the exact fraction of LRDs dominated by pure electron scattering vs virial broadening and exact cocoon geometry.
- **Citations:**
  - Rusakov, V., Watson, D., Nikopoulos, G. P., Brammer, G., Gottumukkala, R., et al. (2026), Little red dots as young supermassive black holes in dense ionized cocoons, Nature 649, 574-579 — [doi:10.1038/s41586-025-09900-4](https://doi.org/10.1038/s41586-025-09900-4) — [arXiv:2503.16595](https://arxiv.org/abs/2503.16595) *(verification: page-fetched)*

#### HIZ-022

**Black Hole Stars (BH*): Unified Dense-Gas-Envelope Model for 146 JWST Little Red Dots (z = 2-9)** — JWST / DAWN JWST Archive (Naidu, de Graaff, Sun et al.) · finding · 2026-08-17 · **catalogue-only**

Following Naidu et al.'s discovery of an extreme Balmer-break source 660 Myr after the Big Bang modeled as a dust-free 'black hole star' (BH*), de Graaff et al. (MNRAS 2026) analyzed 146 LRDs at 2.0 < z < 9.3 from the DAWN JWST Archive and found rest-optical continua ubiquitously described by modified blackbodies with T ~ 5000 K (lambda_peak ~ 0.65 um, tail to ~2000 K), tracing a Hayashi-track analogue. Sun et al. (OJA 2026) subtracted [O III]-traced host galaxies from 98 LRDs (z ~ 2-9) and recovered median BH* stacks with Balmer breaks >2x stronger than quiescent galaxies (T_eff ~ 4050 K, R_eff ~ 1300 au, duty cycle ~1%, lifetime ~10 Myr).

- **Key data:** dja_sample_size: 146 LRDs (2.0 < z < 9.3); bh_star_stack_sample: 98 LRDs (z ~ 2-9); effective_temperature_K: ~5000 K (individual locus); ~4050 K (host-subtracted stack); stack_radius_au: ~1300; inferred_lifetime_myr: ~10 (duty cycle ~1%)
- **EMRF relevance:** Major 2025-2026 consensus-building shift in early-universe astrophysics (gas-reddened AGN envelopes rather than extreme dust or impossibly massive galaxies/SMBHs), providing clean public LRD catalogues for cosmic dawn context.
- **Regimes:** cosmic dawn
- **Caveats:** de Graaff et al. accepted in MNRAS (2026) and Sun et al. published in OJA Vol. 9 (2026); Naidu et al. 2025 preprint. Exact radiative-transfer geometry and seeding channel (DCBH vs light seeds) remain active research topics.
- **Data:** [DJA/NIRSpec 146-LRD sample and SED properties (de Graaff et al.)](https://zenodo.org/records/17665942) — 2 files on Zenodo; DOI 10.5281/zenodo.17665942
- **Data:** [JWST GO-5224 MoM BH* NIRSpec prism spectra (Naidu et al. 2025)](https://zenodo.org/records/15059215) — 2 files on Zenodo; DOI 10.5281/zenodo.15059215
- **Citations:**
  - de Graaff, A., Hviding, R. E., Naidu, R. P., Greene, J. E., Miller, T. B., et al. (2026), Little Red Dots host Black Hole Stars: A unified family of gas-reddened AGN revealed by JWST/NIRSpec spectroscopy, MNRAS — [doi:10.1093/mnras/stag1567](https://doi.org/10.1093/mnras/stag1567) — [arXiv:2511.21820](https://arxiv.org/abs/2511.21820) *(verification: page-fetched)*
  - Sun, W. Q., Naidu, R. P., Matthee, J., de Graaff, A., Chisholm, J., et al. (2026), Little Red Dot - Host Galaxy = Black Hole Star: A Gas-Enshrouded Heart at the Center of Every Little Red Dot, Open Journal of Astrophysics Vol. 9 — [doi:10.33232/001c.162505](https://doi.org/10.33232/001c.162505) — [arXiv:2601.20929](https://arxiv.org/abs/2601.20929) *(verification: page-fetched)*
  - Naidu, R. P., Matthee, J., Katz, H., de Graaff, A., Oesch, P., et al. (2025), A 'Black Hole Star' Reveals the Remarkable Gas-Enshrouded Hearts of the Little Red Dots — [arXiv:2503.16596](https://arxiv.org/abs/2503.16596) *(verification: page-fetched)*

#### HIZ-023

**HERA Phase II First 21-cm Power Spectrum Upper Limits Across 5.6 <= z <= 24.4** — The HERA Collaboration · constraint · 2025-11-26 · **regime-baseline**

From a two-week subset of Phase II observations with expanded 50-250 MHz bandwidth, HERA reported 2 sigma 21-cm power-spectrum upper limits in eight spectral bands spanning 5.6 <= z <= 24.4, consistent with thermal noise for k >= 0.6-0.9 h Mpc^-1. Their tightest Cosmic Dawn limit (z > 12) is 1.13 x 10^6 mK^2 at (z = 16.78, k = 0.55 h Mpc^-1), and their tightest EoR limit (5.5 < z < 12) is 1.78 x 10^3 mK^2 at (z = 7.05, k = 0.70 h Mpc^-1). Mutual coupling is identified as the dominant Phase II systematic contaminating low-k modes (k = 0.35-0.55 h Mpc^-1).

- **Key data:** bandwidth_MHz: 50-250; redshift_span: 5.6 <= z <= 24.4 (8 spectral bands); best_cosmic_dawn_2sigma: 1.13 x 10^6 mK^2 at z=16.78, k=0.55 h Mpc^-1; best_eor_2sigma: 1.78 x 10^3 mK^2 at z=7.05, k=0.70 h Mpc^-1
- **EMRF relevance:** Observational upper-limit baseline across both Reionization and Cosmic Dawn for EMRF's cosmic dawn regime.
- **Regimes:** cosmic dawn
- **Caveats:** Submitted to ApJ (Nov 2025). Two-week pilot subset focused on Phase II systematic characterization (mutual coupling).
- **Citations:**
  - The HERA Collaboration: Abdurashidova, Z., Adams, T., Aguirre, J. E., Baartman, R., et al. (2025), First Results from HERA Phase II, submitted to ApJ — [arXiv:2511.21289](https://arxiv.org/abs/2511.21289) *(verification: page-fetched)*

#### HIZ-024

**NenuFAR Deepest Cosmic Dawn 21-cm Power Spectrum Limits at z = 17.0 and z = 20.3** — NenuFAR / Munshi, Mertens, Koopmans et al. · constraint · 2025-07-14 · **regime-baseline**

Using four nights of observations (26.1 h at z = 20.3, 23.6 h at z = 17.0) in a low-sidelobe optimal field, NenuFAR achieved a 50-fold excess-variance reduction over earlier NCP results and set the deepest Cosmic Dawn (z > 15) 21-cm power-spectrum upper limits to date: Delta^2_21 < 4.6 x 10^5 mK^2 at (z = 20.3, k = 0.038 h cMpc^-1) and < 5.0 x 10^6 mK^2 at (z = 17.0, k = 0.041 h cMpc^-1). The z = 20.3 limit is >10x deeper than all prior Cosmic Dawn power-spectrum bounds and begins excluding extreme exotic models stronger than the EDGES absorption claim.

- **Key data:** integration_hours: 26.1 h (z=20.3), 23.6 h (z=17.0); limit_z20_3_2sigma: < 4.6 x 10^5 mK^2 at k = 0.038 h cMpc^-1; limit_z17_0_2sigma: < 5.0 x 10^6 mK^2 at k = 0.041 h cMpc^-1
- **EMRF relevance:** Strongest interferometric 21-cm constraint at z > 15 as of 2026, bounding exotic heating/cooling physics during EMRF's cosmic dawn epoch.
- **Regimes:** cosmic dawn
- **Caveats:** Published in MNRAS (2025, 2785-2807, DOI 10.1093/mnras/staf1386). Residual excess variance is largely incoherent across nights at z=20.3, motivating deeper integrations.
- **Citations:**
  - Munshi, S., Mertens, F. G., Chege, J. K., Koopmans, L. V. E., Offringa, A. R., et al. (2025), Improved upper limits on the 21-cm signal power spectrum at z=17.0 and z=20.3 from an optimal field observed with NenuFAR, MNRAS 2785-2807 — [doi:10.1093/mnras/staf1386](https://doi.org/10.1093/mnras/staf1386) — [arXiv:2507.10533](https://arxiv.org/abs/2507.10533) *(verification: page-fetched)*

#### HIZ-025

**MWA Deepest 21-cm EoR Limits (268 h EoR0) and Gaussian-Component Improvement at z = 6.5-7.0** — Murchison Widefield Array (MWA) / Nunhokee, Trott et al. · constraint · 2025-08-06 · **regime-baseline**

Using 268 hours of EoR0-field data (2013-2023), Nunhokee et al. (May 2025) reported MWA's deepest EW-polarization limits: (30.2 mK)^2 at z=6.5 (k=0.18 h Mpc^-1), (31.2 mK)^2 at z=6.8 (k=0.18), and (39.1 mK)^2 at z=7.0 (k=0.21), providing evidence for a heated IGM. Trott et al. (Aug 2025) exploited the expected Gaussianity of the 21-cm signal to separate non-Gaussian foreground leakage, improving 2 sigma limits to (21.7 mK)^2 (NS) and (23.0 mK)^2 (EW) at z=6.5, (25.9 mK)^2 at z=6.8, and (32.0 mK)^2 at z=7.0.

- **Key data:** integration_hours: 268; nunhokee_ew_limits: (30.2 mK)^2 z=6.5; (31.2 mK)^2 z=6.8; (39.1 mK)^2 z=7.0; trott_gaussian_2sigma: (21.7 mK)^2 NS / (23.0 mK)^2 EW z=6.5; (25.9 mK)^2 z=6.8; (32.0 mK)^2 z=7.0
- **EMRF relevance:** State-of-the-art late-reionization (z=6.5-7.0) 21-cm heating constraints for EMRF's cosmic dawn regime.
- **Regimes:** cosmic dawn
- **Caveats:** Preprints (May and Aug 2025); Trott et al. submitted to ApJ. Gaussian-component extraction is sensitive to assumptions about non-Gaussian foreground separation.
- **Citations:**
  - Nunhokee, C. D., Null, D., Trott, C. M., Barry, N., Qin, Y., et al. (2025), Limits on the 21 cm power spectrum at z=6.5-7.0 from MWA observations — [arXiv:2505.09097](https://arxiv.org/abs/2505.09097) *(verification: page-fetched)*
  - Trott, C. M., Nunhokee, C. D., Null, D., Barry, N., Qin, Y., et al. (2025), Improved limits on the 21cm signal at z=6.5-7.0 with the MWA using Gaussian information, submitted to ApJ — [arXiv:2508.04164](https://arxiv.org/abs/2508.04164) *(verification: page-fetched)*

#### HIZ-026

**LOFAR Multi-Redshift EoR Upper Limits (z = 8.3-10.1) and First 3C196 Field Limit (z = 9.16)** — LOFAR / Mertens, Ceccotti, Koopmans et al. · constraint · 2025-04-25 · **regime-baseline**

Reprocessing LOFAR North Celestial Pole (NCP) observations with improved calibration, RFI mitigation, and ML-based signal-covariance modeling (ML-GPR), Mertens et al. (A&A 2025) improved EoR 21-cm upper limits by 2-4x: Delta^2_21 < (68.7 mK)^2 (z=10.1, k=0.076), (54.3 mK)^2 (z=9.1, k=0.076), and (65.5 mK)^2 (z=8.3, k=0.083 h cMpc^-1). In a second target field centered on 3C196 (~80 Jy), Ceccotti et al. (MNRAS 2025) delivered first 6-hour 2 sigma upper limits of (146.61 mK)^2 at z = 9.16 (k = 0.078 h cMpc^-1), 2x lower than single-night NCP limits.

- **Key data:** ncp_limits: (68.7 mK)^2 z=10.1; (54.3 mK)^2 z=9.1; (65.5 mK)^2 z=8.3; c196_limit_6h: (146.61 mK)^2 at z=9.16, k=0.078 h cMpc^-1
- **EMRF relevance:** Intermediate-redshift EoR 21-cm constraints bridging MWA (z~6.5-7) and NenuFAR/HERA Cosmic Dawn (z>15) for EMRF's cosmic dawn baseline.
- **Regimes:** cosmic dawn
- **Caveats:** Mertens et al. accepted/published in A&A 698, A186 (2025); Ceccotti et al. published in MNRAS 1255-1283 (2025). 3C196 analysis required ML-GPR bias correction.
- **Citations:**
  - Mertens, F. G., Mevius, M., Koopmans, L. V. E., Offringa, A. R., Zaroubi, S., et al. (2025), Deeper multi-redshift upper limits on the Epoch of Reionization 21-cm signal power spectrum from LOFAR between z=8.3 and z=10.1, A&A 698, A186 — [doi:10.1051/0004-6361/202554158](https://doi.org/10.1051/0004-6361/202554158) — [arXiv:2503.05576](https://arxiv.org/abs/2503.05576) *(verification: page-fetched)*
  - Ceccotti, E., Offringa, A. R., Mertens, F. G., Koopmans, L. V. E., Munshi, S., et al. (2025), First upper limits on the 21-cm signal power spectrum of neutral hydrogen at z=9.16 from the LOFAR 3C196 field, MNRAS 1255-1283 — [doi:10.1093/mnras/staf1629](https://doi.org/10.1093/mnras/staf1629) — [arXiv:2504.18534](https://arxiv.org/abs/2504.18534) *(verification: page-fetched)*

#### HIZ-027

**EDGES Global 21-cm Pipeline Documentation, Open-Source Software, and Raw Data Public Release** — EDGES Collaboration (Murray, Mahesh, Bowman, Monsalve et al.) · data_release · 2026-05-15 · **regime-baseline**

Responding to ongoing debate over the disputed EDGES low-band Cosmic Dawn absorption claim, Murray et al. (2026, ApJ) documented for the first time the exact calibration and data-analysis methodology of previous EDGES releases, accompanied by an open-source end-to-end simulation and analysis package for global 21-cm experiments. Critically, the team also publicly released the raw EDGES data used in prior papers to enable independent community verification and systematic checks.

- **Key data:** v2_revision: 2026-08-30 (corrects calibration eqs. 21-25 consistent with erratum); deliverables: calibration methodology + open-source software + raw EDGES data
- **EMRF relevance:** Major reproducibility milestone for global 21-cm Cosmic Dawn measurements; keeps the disputed EDGES signal properly tagged as an open systematic verification problem rather than confirmed physics.
- **Regimes:** cosmic dawn
- **Caveats:** DOI 10.3847/1538-4357/ae7d10 (ApJ 2026); v2 includes calibration equation corrections consistent with erratum. Exact raw-data repository URL was not embedded in the arXiv abstract HTML.
- **Citations:**
  - Murray, S. G., Mahesh, N., Vydula, A. K., Sims, P., Bowman, J., et al. (2026), The EDGES Analysis Pipeline: Description and Validation, ApJ — [doi:10.3847/1538-4357/ae7d10](https://doi.org/10.3847/1538-4357/ae7d10) — [arXiv:2605.16643](https://arxiv.org/abs/2605.16643) *(verification: page-fetched)*

#### HIZ-028

**COSMOS2025: Definitive COSMOS-Web JWST+HST+Ground Galaxy Catalogue (>700,000 Galaxies)** — JWST (COSMOS-Web 255 h) / Shuntov, Casey et al. · data_release · 2025-06-03 · **catalogue-only**

COSMOS2025 delivers photometry, morphology (profile-fitting and ML), photometric redshifts, PDFs, physical parameters, and non-parametric star-formation histories for >700,000 galaxies across ~0.54 deg^2 (NIRCam F115W/F150W/F277W/F444W) and ~0.2 deg^2 (MIRI F770W), combined with 37 total bands spanning 0.3-8 um. Photo-z precision reaches sigma_MAD = 0.012 at m_F444W < 28 (<= 0.03 across color/type; ~2x better than COSMOS2020 at 26 AB), with ~80% completeness down to log(M*/Msun) ~ 9 at z ~ 10 and ~7 at z ~ 0.2 (1 dex deeper than COSMOS2020).

- **Key data:** galaxy_count: >700,000; area_deg2: ~0.54 (NIRCam), ~0.2 (MIRI); bands: 37 (0.3-8 um); photoz_sigma_MAD: 0.012 (m_F444W < 28); mass_completeness_80pct: log M* ~ 9 at z~10; ~7 at z~0.2
- **EMRF relevance:** Foundational wide-area JWST reference catalogue for high-z galaxy populations, morphologies, and large-scale structure supporting cosmic dawn and high-redshift disk sample selection.
- **Regimes:** cosmic dawn, high-redshift disks
- **Caveats:** Published in A&A 704, A339 (2025). Photometric redshifts require spectroscopic confirmation for extreme z > 10 candidates.
- **Data:** [COSMOS-Web DR1 / COSMOS2025 public portal (IAP)](https://cosmos2025.iap.fr/) — Public catalogue, mosaics, photo-z PDFs, documentation
- **Citations:**
  - Shuntov, M., Akins, H. B., Paquereau, L., Casey, C. M., Ilbert, O., et al. (2025), COSMOS2025: The COSMOS-Web galaxy catalog of photometry, morphology, redshifts, and physical parameters from JWST, HST, and ground-based imaging, A&A 704, A339 — [doi:10.1051/0004-6361/202555799](https://doi.org/10.1051/0004-6361/202555799) — [arXiv:2506.03243](https://arxiv.org/abs/2506.03243) *(verification: page-fetched)*

#### HIZ-029

**JADES Data Release 4: Complete NIRSpec Spectroscopic Sample (5,190 Targets, 3,297 Robust Redshifts)** — JWST (JADES) / Curtis-Lake, Scholtz, Bunker, Carniani et al. · data_release · 2025-10-01 · **catalogue-only**

JADES DR4 releases the complete medium, deep, and ultradeep NIRSpec/MSA spectroscopic dataset across GOODS-North and GOODS-South (including HUDF), covering 5,190 targets from 0.6-5.5 um with low-dispersion prism (R ~ 30-300) and three medium-resolution gratings (R ~ 500-1,500). It delivers 3,297 robust spectroscopic redshifts spanning z = 0.5 to z = 14.2 (including 974 at z > 4), fully reduced 1D/2D spectra (3- and 5-pixel extractions), S/N > 5 emission-line flux catalogues, rest-UV luminosity functions at 6 <= z <= 9, and the new JADES Online Database.

- **Key data:** targets_observed: 5190; robust_redshifts: 3,297 (z = 0.5 to 14.2; 974 at z > 4); wavelength_um: 0.6-5.5; products: 1D/2D reduced spectra, redshift & S/N>5 emission-line flux catalogues, online database
- **EMRF relevance:** Premier spectroscopic ground-truth archive for JWST cosmic dawn (z up to 14.2) and cross-calibration of grism/kinematic samples at z = 4-6.
- **Regimes:** cosmic dawn, high-redshift disks
- **Caveats:** Paper I published in MNRAS (2026, DOI 10.1093/mnras/stag836); Paper II submitted to MNRAS. Complex MSA selection function must be accounted for in population studies.
- **Data:** [JADES DR4 data portal (University of Hertfordshire)](https://jades.herts.ac.uk/DR4/) — FITS spectra & catalogues
- **Data:** [JADES Online Database search](https://jades.herts.ac.uk/search/) — Interactive web query
- **Data:** [JADES HLSP at MAST](https://archive.stsci.edu/hlsp/jades) — Permanent MAST HLSP archive
- **Citations:**
  - Curtis-Lake, E., Cameron, A. J., Bunker, A. J., Scholtz, J., Carniani, S., et al. (2026), JADES Data Release 4 Paper I: Sample Selection, Observing Strategy and Redshifts of the complete spectroscopic sample, MNRAS — [doi:10.1093/mnras/stag836](https://doi.org/10.1093/mnras/stag836) — [arXiv:2510.01033](https://arxiv.org/abs/2510.01033) *(verification: page-fetched)*
  - Scholtz, J., Carniani, S., Parlanti, E., D'Eugenio, F., Curtis-Lake, E., et al. (2025), JADES Data Release 4 -- Paper II: Data reduction, analysis and emission-line fluxes of the complete spectroscopic sample, submitted to MNRAS — [arXiv:2510.01034](https://arxiv.org/abs/2510.01034) *(verification: page-fetched)*

#### HIZ-030

**CEERS DR1.0 Public Photometric, Redshift, and Physical Parameter Catalogue (>80,000 Galaxies)** — JWST (CEERS, 77.2 h DD-ERS) / Cox, Finkelstein, Kartaltepe et al. · data_release · 2025-10-09 · **catalogue-only**

CEERS DR1.0 releases v1.0 NIRCam mosaics over ~100 arcmin^2 of the Extended Groth Strip (7 NIRCam filters 1.15-4.44 um + 7 HST filters 0.435-1.6 um) together with a catalogue of >80,000 galaxies containing photometry, LePHARE photometric redshifts (sigma_NMAD = 0.035-0.073 validated to z ~ 10), redshift PDFs, and stellar masses, SFRs, and E(B-V) computed with three independent SED codes. Paired with the Jan 2025 CEERS survey overview paper.

- **Key data:** galaxy_count: >80,000; area_arcmin2: ~100 (EGS); filters: 7 JWST/NIRCam + 7 HST; photoz_sigma_NMAD: 0.035-0.073 (to z~10)
- **EMRF relevance:** Complementary deep-field JWST reference catalogue (EGS) supporting cross-field cosmic-variance checks for cosmic dawn luminosity functions and galaxy assembly.
- **Regimes:** cosmic dawn
- **Caveats:** Preprints (Jan and Oct 2025).
- **Data:** [CEERS Public Data Releases portal](https://ceers.github.io/releases.html) — Mosaics, catalogues, PDFs (DR1.0)
- **Citations:**
  - Cox, I. G., Kartaltepe, J. S., Bagley, M. B., Finkelstein, S. L., Rose, C., et al. (2025), The CEERS Photometric and Physical Parameter Catalog — [arXiv:2510.08743](https://arxiv.org/abs/2510.08743) *(verification: page-fetched)*
  - Finkelstein, S. L., Bagley, M. B., Haro, P. A., Dickinson, M., Ferguson, H. C., et al. (2025), The Cosmic Evolution Early Release Science Survey (CEERS) — [arXiv:2501.04085](https://arxiv.org/abs/2501.04085) *(verification: page-fetched)*

#### HIZ-031

**Direct High-Definition Imaging of a Cosmic Web Filament Connecting a Quasar Pair at z ~ 3.22 (MUDF)** — VLT/MUSE (MUDF) / Tornotti, Fumagalli, Fossati et al. · image · 2025-01-29 · **catalogue-only**

Published online in Nature Astronomy on 29 January 2025, Tornotti et al. presented high-definition direct emission imaging of a cosmic-web filament connecting two quasar-host galaxies at z ~ 3.22 in the MUSE Ultra Deep Field (MUDF). The ultradeep VLT/MUSE observations map the filament's morphology, longitudinal and transverse surface-brightness profiles, and the intergalactic-to-circumgalactic medium transition radius, validating typical filament gas densities predicted by cold dark-matter simulations.

- **Key data:** redshift: z ~ 3.22; instrument: VLT/MUSE (MUSE Ultra Deep Field, ESO Large Programme 1100.A-0528); observable: direct Ly-alpha cosmic-web filament morphology and CGM-IGM transition radius
- **EMRF relevance:** Landmark direct observational verification of cosmic-web filamentary morphology and density at z ~ 3.22 predicted by LCDM; contextual reference for large-scale structure.
- **Regimes:** cosmic dawn
- **Caveats:** Peer-reviewed in Nature Astronomy (published online 2025-01-29; arXiv v1 posted 2024-06-24, v3 updated 2025-01-29). Traces glowing ionized gas near luminous quasars rather than dark matter directly.
- **Data:** [Nature Astronomy publication page (Tornotti et al. 2025)](https://www.nature.com/articles/s41550-024-02463-w) — Journal article (DOI 10.1038/s41550-024-02463-w)
- **Citations:**
  - Tornotti, D., Fumagalli, M., Fossati, M., Benitez-Llambay, A., Izquierdo-Villalba, D., et al. (2025), High-definition imaging of a filamentary connection between a close quasar pair at z=3, Nature Astronomy — [doi:10.1038/s41550-024-02463-w](https://doi.org/10.1038/s41550-024-02463-w) — [arXiv:2406.17035](https://arxiv.org/abs/2406.17035) *(verification: page-fetched)*

### 08. Images, first light and mission events

*Search notes:* Compiled from live web searches (2026-12-25), arXiv API queries (export.arxiv.org), and direct page fetches via curl.exe/Invoke-WebRequest against primary observatory portals (noirlab.edu, rubinobservatory.org, dp2.lsst.io, esawebb.org, science.nasa.gov, jpl.nasa.gov, irsa.ipac.caltech.edu, chandra.harvard.edu, eso.org, cosmos.esa.int, swri.org, stsci.edu, simonsobservatory.org). Live verification notes: (1) Zero search-redirect URLs are included anywhere; only canonical primary URLs are used. (2) Pages on esahubble.org (403), eventhorizontelescope.org (403), and several www.esa.int subpaths (bot-challenge HTML) could not be fetched directly by curl.exe; those citations are marked search-result-seen honestly. (3) Earlier search-suggested slugs that returned 404 live (science.nasa.gov/mission/roman/romans-first-images/, science.nasa.gov/mission/roman/, nasa.gov/news-release/nasas-swift-observatory-re-entered-atmosphere/, skao.int/en/news/skaos-telescope-south-africa-comes-alive-first-fringes-milestone, esawebb.org/images/weic2512a/) were excluded and replaced with verified live URLs or flagged explicitly. (4) Every image entry includes caption, url, credit, and license_note, plus instrument, target, and exact release date in key_data. No Candidate B outcome values are present; sealed_values is empty on all entries.

| ID | Item | Category | Date | Relevance |
|---|---|---|---|---|
| [IMG-001](#img-001) | Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids) | instrument_first_light | 2025-06-23 | regime-baseline |
| [IMG-002](#img-002) | Vera C. Rubin Observatory Early Data Preview 2 (EDP2) & Full Data Preview 2 (DP2) Imagery | data_release | 2026-12-15 | A-helpful |
| [IMG-003](#img-003) | Euclid Image & Discovery of Complete Einstein Ring in NGC 6505 | image | 2025-02-10 | A-helpful |
| [IMG-004](#img-004) | Euclid Quick Data Release 1 (Q1): Deep Field Mosaics, Clusters & Lens Candidates | data_release | 2025-03-19 | A-helpful |
| [IMG-005](#img-005) | Euclid DR1-Foundation Release: 1,900 sq deg Survey, M81, NGC 1291 & 15,000 Lens Candidates | data_release | 2026-11-12 | A-helpful |
| [IMG-006](#img-006) | Gaia Data Release 4 (DR4): Sky Maps, Crowded Fields & 373 Diffuse-Light Candidate Quick-Looks | data_release | 2026-12-02 | A-direct |
| [IMG-007](#img-007) | SPHEREx Launch, First Light & First 102-Band All-Sky Infrared Map | instrument_first_light | 2025-12-18 | regime-baseline |
| [IMG-008](#img-008) | SPHEREx Data Release 1 (DR1) Spectral Images & 102-Channel All-Sky Cube | data_release | 2026-11 | regime-baseline |
| [IMG-009](#img-009) | JWST + Chandra Bullet Cluster (1E 0657-56) High-Resolution Mass & Dark Matter Map | image | 2025-06-30 | A-direct |
| [IMG-010](#img-010) | JWST MIRI Direct-Imaging Evidence of Saturn-Mass Exoplanet TWA 7b | image | 2025-06-25 | catalogue-only |
| [IMG-011](#img-011) | JWST MIRI Picture of the Month: Starburst Galaxy Messier 82 (M82) | image | 2025-06-30 | catalogue-only |
| [IMG-012](#img-012) | JWST 3rd Science Anniversary Image: Cat's Paw Nebula (NGC 6334) | image | 2025-07-10 | catalogue-only |
| [IMG-013](#img-013) | JWST NIRCam View of the Helix Nebula (NGC 7293) | image | 2026-01-20 | catalogue-only |
| [IMG-014](#img-014) | JWST Confirmation & Image of MoM-z14 at z_spec = 14.44 (280 Myr Post-Big Bang) | image | 2026-01-28 | regime-baseline |
| [IMG-015](#img-015) | JWST 4th Science Anniversary Image: Centaurus A (NGC 5128) | image | 2026-07-06 | catalogue-only |
| [IMG-016](#img-016) | Joint Hubble & JWST Image: Ghostly Cat's Head Nebula in Carina | image | 2026-10-29 | catalogue-only |
| [IMG-017](#img-017) | Hubble Space Telescope 35th Anniversary Commemorative Image Suite (heic2505) | image | 2025-04-23 | catalogue-only |
| [IMG-018](#img-018) | Hubble Space Telescope 36th Anniversary: Trifid Nebula (M20) & HH 399 29-Year Comparison | image | 2026-04-20 | catalogue-only |
| [IMG-019](#img-019) | Interstellar Comet 3I/ATLAS (C/2025 N1): Multi-Observatory Imaging Campaign | observation | 2026-07-06 | catalogue-only |
| [IMG-020](#img-020) | Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival) | image | 2026-12-16 | catalogue-only |
| [IMG-021](#img-021) | XRISM/Resolve High-Resolution X-ray Spectroscopy: M82 Superwind, Tycho SNR & Galactic Center | observation | 2026 | catalogue-only |
| [IMG-022](#img-022) | Event Horizon Telescope M87* Multi-Epoch Polarization Flip (2017–2021 Observations) | image | 2025-09-29 | regime-baseline |
| [IMG-023](#img-023) | NASA PUNCH Launch (Mar 2025), First Light (Apr 2025) & First 3D Polarized Solar Wind Movies (Dec 2026) | instrument_first_light | 2026-12-09 | catalogue-only |
| [IMG-024](#img-024) | DKIST VTF Technical First Light (Apr 2025) & Solar Kelvin–Helmholtz Vortices (Nature, Aug 2026) | image | 2026-08 | catalogue-only |
| [IMG-025](#img-025) | Nancy Grace Roman Space Telescope Launch (Aug 30, 2026) & First Light Images (Dec 7, 2026) | instrument_first_light | 2026-12-07 | regime-baseline |
| [IMG-026](#img-026) | ALMA Oxygen Discovery & Visual Release for JADES-GS-z14-0 (eso2507) | image | 2025-03-20 | regime-baseline |
| [IMG-027](#img-027) | SKA-Low First Image (Mar 2025) & SKA-Mid First Fringes (Jan 2026) on Path to MeerKAT Integration | instrument_first_light | 2026-01 | regime-baseline |
| [IMG-028](#img-028) | Simons Observatory LAT First Light (Feb 22, 2025) & Full Observatory Online (Late 2026) | instrument_first_light | 2026-10-23 | regime-baseline |
| [IMG-029](#img-029) | ESO Extremely Large Telescope (ELT): Dome Topping Out (Apr 2025), Rotations & >50% M1 Mirrors in Chile (Oct 2026) | mission_event | 2026-10-14 | catalogue-only |
| [IMG-030](#img-030) | BepiColombo Mercury Orbit Insertion (Nov 21, 2026) & Dual-Orbiter Separation (Dec 9–10, 2026) | mission_event | 2026-12-10 | catalogue-only |
| [IMG-031](#img-031) | 2025–2026 Status: SMILE (Launched May 19, 2026), PLATO (Apr 2027), Xuntian/CSST (2027) & ARIEL (2031) | mission_event | 2026-12 | catalogue-only |
| [IMG-032](#img-032) | ESA Gaia End of Science Observations (Jan 15, 2025) & Spacecraft Passivation (Mar 27, 2025) | mission_event | 2025-03-27 | regime-baseline |
| [IMG-033](#img-033) | ESA INTEGRAL End of Science Operations (Feb 28, 2025) | mission_event | 2025-02-28 | catalogue-only |
| [IMG-034](#img-034) | NASA Neil Gehrels Swift Observatory End of Science (Oct 20, 2026) & Re-entry (Nov 4, 2026) | mission_event | 2026-11-04 | catalogue-only |
| [IMG-035](#img-035) | Facility Continuity & Threats: Chandra FY2026 Budget Rescue (Jan 2026) & ESO Paranal INNA Threat (Mar 2025) | mission_event | 2026-01-15 | catalogue-only |

#### IMG-001

**Vera C. Rubin Observatory First Look Imagery (Trifid & Lagoon, Virgo Cluster, Asteroids)** — NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC · instrument_first_light · 2025-06-23 · **regime-baseline**

On June 23, 2025, the NSF–DOE Vera C. Rubin Observatory unveiled its First Look imagery (release noirlab2521) from the 3,200-megapixel LSST Camera (LSSTCam) on the Simonyi Survey Telescope at Cerro Pachón, Chile. Drawn from just ~10 hours of early test observations spanning a handful of nights, the flagship mosaics included the Trifid and Lagoon Nebulae (M20/M8, plus NGC 6544), deep wide-field excerpts of the Virgo Cluster ('The Cosmic Treasure Chest'), and time-lapse tracking of thousands of newly detected asteroids across the Solar System.

- **Key data:** instrument: LSST Camera (LSSTCam, 3,200 MP, Simonyi Survey Telescope); target: Trifid Nebula (M20), Lagoon Nebula (M8), NGC 6544, Virgo Cluster, Solar System asteroids; release_date: 2025-06-23; release_id: noirlab2521; total_integration_hours: ~10 hours across initial test nights
- **EMRF relevance:** Commissioning milestone for LSST, which will become a premier wide-field baseline for weak gravitational lensing, galaxy photometry/surface brightness, transients, and Solar System/asteroid astrometry. First Look images themselves are public visual demonstrations.
- **Regimes:** SPARC rotation curves, Solar System, late-time expansion
- **Caveats:** First Look visuals are commissioning/test observations rather than calibrated science survey releases; calibrated early science imagery arrived in DP2 (July–December 2026).
- **Data:** [NOIRLab First Look Press Release (noirlab2521)](https://noirlab.edu/public/news/noirlab2521/) — Public press release & full-resolution TIFF/JPEG/zoomable image downloads
- **Data:** [Rubin Observatory First Look Portal](https://rubinobservatory.org/news/rubin-first-look) — Public imagery, videos & interactive Skyviewer
- **Image:** [The Cosmic Treasure Chest (Virgo Cluster wide-field excerpt, noirlab2521a)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521a.jpg) — credit: NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA; CC BY 4.0 (NSF NOIRLab standard media license)
- **Image:** [Trifid and Lagoon Nebulae (M20 and M8 mosaic, noirlab2521b)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521b.jpg) — credit: NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA; CC BY 4.0 (NSF NOIRLab standard media license)
- **Image:** [Excerpts from Virgo Cluster (noirlab2521c)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521c.jpg) — credit: NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA; CC BY 4.0 (NSF NOIRLab standard media license)
- **Image:** [Trifid and Lagoon Nebulae Excerpt: NGC 6544 (noirlab2521aj)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2521aj.jpg) — credit: NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC / AURA; CC BY 4.0 (NSF NOIRLab standard media license)
- **Citations:**
  - NSF NOIRLab (2025-06-23), 'Ever-changing Universe Revealed in First Imagery From NSF–DOE Vera C. Rubin Observatory' (noirlab2521) — [link](https://noirlab.edu/public/news/noirlab2521/) *(verification: page-fetched)*
  - Vera C. Rubin Observatory (2025-06-23), 'Rubin First Look' — [link](https://rubinobservatory.org/news/rubin-first-look) *(verification: page-fetched)*

#### IMG-002

**Vera C. Rubin Observatory Early Data Preview 2 (EDP2) & Full Data Preview 2 (DP2) Imagery** — NSF–DOE Vera C. Rubin Observatory / NSF NOIRLab / SLAC · data_release · 2026-12-15 · **A-helpful**

Rubin Observatory delivered Data Preview 2 (DP2) in two phases during 2026, processed with Rubin Science Pipelines v30 from real LSSTCam observations collected between April 2025 and January 2026. Early Data Preview 2 (EDP2) launched on July 27, 2026 with deep coadd images and catalogs across ~3,000 square degrees (including cell-based coadds and ShearObject catalogs, alongside COSMOS field showcase imagery). Full DP2 followed on December 15, 2026, adding visit-level single-epoch images, difference images, and template coadds spanning ~15,000 square degrees.

- **Key data:** instrument: LSST Camera (LSSTCam, Simonyi Survey Telescope); target: Southern sky wide/deep fields including COSMOS field; release_date: 2026-07-27 (EDP2); 2026-12-15 (Full DP2); pipeline_version: Rubin Science Pipelines v30; observations_window: April 2025 – January 2026; coadd_area_sq_deg: ~3,000; single_epoch_area_sq_deg: ~15,000
- **EMRF relevance:** Multi-band deep optical coadds, cell-based coadds, and ShearObject weak-lensing catalogs across ~3,000 sq deg (plus single-epoch images over ~15,000 sq deg) provide future optical surface-brightness/photometry and weak-lensing RAR calibration once accessible or in public derivative catalogs.
- **Regimes:** SPARC rotation curves, SLACS lensing, late-time expansion
- **Caveats:** Full DP2 data access requires Rubin data rights on the Rubin Science Platform (data.lsst.cloud). Not yet a substitute for resolved HI/H2 + vertical disk density models of SPARC galaxies.
- **Data:** [DP2 Documentation Portal (dp2.lsst.io)](https://dp2.lsst.io/) — Documentation; data served via Rubin Science Platform (data.lsst.cloud) for data-rights holders
- **Data:** [Rubin Observatory EDP2 Announcement](https://rubinobservatory.org/news/edp2) — Public release overview
- **Data:** [Rubin Observatory Full DP2 Announcement](https://rubinobservatory.org/news/dp2) — Public release overview
- **Image:** [Rubin Observatory Data Preview 2 (DP2) documentation & release overview portal](https://dp2.lsst.io/) — credit: NSF–DOE Vera C. Rubin Observatory / NOIRLab / SLAC; CC BY 4.0 (public outreach/documentation imagery; raw DP2 FITS restricted to Rubin data-rights holders)
- **Citations:**
  - Vera C. Rubin Observatory (2026-12-15), 'Vera C. Rubin Observatory Data Preview 2 (DP2)' — [link](https://dp2.lsst.io/) *(verification: page-fetched)*
  - Vera C. Rubin Observatory (2026-07-27), 'Early Data Preview 2 (EDP2)' — [link](https://rubinobservatory.org/news/edp2) *(verification: page-fetched)*
  - Vera C. Rubin Observatory (2026-12-15), 'Data Preview 2 (DP2)' — [link](https://rubinobservatory.org/news/dp2) *(verification: page-fetched)*

#### IMG-003

**Euclid Image & Discovery of Complete Einstein Ring in NGC 6505** — ESA / Euclid Collaboration · image · 2025-02-10 · **A-helpful**

ESA and the Euclid Collaboration unveiled the mission's first strong gravitational lens discovery: a rare, nearly complete Einstein ring centered on the nearby elliptical galaxy NGC 6505 (z = 0.042, ~590 million light-years away in Draco), lensing a background galaxy at z = 0.406 (~4.42 billion light-years away). Captured with Euclid's VIS and NISP instruments during early commissioning/deep-field imaging, it is also the first strong gravitational lens ever found in an NGC galaxy.

- **Key data:** instrument: Euclid VIS + NISP; target: NGC 6505 (elliptical lens galaxy, z = 0.042; background source z = 0.406); release_date: 2025-02-10; distance_lens: ~590 million light-years; distance_source: ~4.42 billion light-years
- **EMRF relevance:** Exceptionally high-S/N strong-lensing Einstein ring in a nearby elliptical galaxy directly benchmarks the SLACS strong-lensing regime and low-redshift lensing mass-to-light modeling.
- **Regimes:** SLACS lensing
- **Caveats:** Peer-reviewed in Astronomy & Astrophysics (694, A145). Note: direct curl.exe checks on www.esa.int image pages hit ESA bot-challenge HTML; URLs were verified via search_web and journal metadata via export.arxiv.org.
- **Data:** [Euclid Collaboration arXiv:2502.06505](https://arxiv.org/abs/2502.06505) — Open-access preprint (A&A 694, A145)
- **Data:** [ESA NGC 6505 Einstein Ring Image Page](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_image_of_a_bright_Einstein_ring_around_galaxy_NGC_6505) — Public high-resolution image release
- **Image:** [Euclid wide-field image of the bright Einstein ring around galaxy NGC 6505](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_image_of_a_bright_Einstein_ring_around_galaxy_NGC_6505) — credit: ESA/Euclid/Euclid Consortium/NASA, image processing by J.-C. Cuillandre, G. Anselmi, T. Li; CC BY-SA 3.0 IGO (ESA/Euclid standard license)
- **Image:** [Close-up of the Einstein ring around galaxy NGC 6505](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Close-up_of_the_Einstein_ring_around_galaxy_NGC_6505) — credit: ESA/Euclid/Euclid Consortium/NASA; CC BY-SA 3.0 IGO (ESA/Euclid standard license)
- **Citations:**
  - O'Riordan, C. M. et al. / Euclid Collaboration (2025), 'Euclid: A complete Einstein ring in NGC 6505', Astronomy & Astrophysics, 694, A145 — [doi:10.1051/0004-6361/202453014](https://doi.org/10.1051/0004-6361/202453014) — [arXiv:2502.06505](https://arxiv.org/abs/2502.06505) *(verification: page-fetched)*
  - ESA (2025-02-10), 'Euclid image of a bright Einstein ring around galaxy NGC 6505' — [link](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_image_of_a_bright_Einstein_ring_around_galaxy_NGC_6505) *(verification: search-result-seen)*

#### IMG-004

**Euclid Quick Data Release 1 (Q1): Deep Field Mosaics, Clusters & Lens Candidates** — ESA / Euclid Collaboration / NASA IPAC IRSA · data_release · 2025-03-19 · **A-helpful**

On March 19, 2025, ESA released Euclid Quick Data Release 1 (Q1), comprising ~35 TB of Level-2 imaging, slitless spectroscopy, and catalogues spanning 63.1 square degrees across the three Euclid Deep Fields (EDF North, EDF Fornax, and EDF South) plus calibration fields (e.g., LDN 1641) down to nominal wide-survey depth. Companion public mosaics highlighted millions of distant galaxies, galaxy clusters, galactic cirrus, and hundreds of newly identified strong gravitational lens candidates.

- **Key data:** instrument: Euclid VIS + NISP; target: Euclid Deep Fields (North, Fornax, South) & LDN 1641; release_date: 2025-03-19; sky_area_sq_deg: 63.1; data_volume: ~35 TB
- **EMRF relevance:** Large homogeneous optical+NIR space-based galaxy imaging and strong-lens candidate catalogues relevant to SLACS-type lensing and galaxy morphology/surface-brightness benchmarks.
- **Regimes:** SLACS lensing, late-time expansion
- **Caveats:** Q1 is a quick-release preview covering single-visit wide-survey depth over the Deep Fields; superseded in scale by DR1-Foundation (Nov 2026).
- **Data:** [Euclid Q1 Overview Paper (arXiv:2503.15302)](https://arxiv.org/abs/2503.15302) — Open-access overview paper
- **Data:** [ESA Euclid Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/Euclid) — Public mission portal & Q1 imagery links
- **Image:** [Euclid Deep Field North preview mosaic (March 2025 Q1 release)](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_Deep_Field_North_preview) — credit: ESA/Euclid/Euclid Consortium/NASA; CC BY-SA 3.0 IGO (ESA/Euclid standard license)
- **Citations:**
  - Euclid Collaboration — Aussel, H., Tereno, I., Schirmer, M. et al. (2025), 'Euclid Quick Data Release (Q1) -- Data release overview' — [arXiv:2503.15302](https://arxiv.org/abs/2503.15302) *(verification: page-fetched)*
  - ESA (2025-03-19), 'Euclid Deep Field North preview' — [link](https://www.esa.int/Science_Exploration/Space_Science/Euclid/Euclid_Deep_Field_North_preview) *(verification: search-result-seen)*

#### IMG-005

**Euclid DR1-Foundation Release: 1,900 sq deg Survey, M81, NGC 1291 & 15,000 Lens Candidates** — ESA / Euclid Collaboration / NASA IPAC IRSA (ENSCI) · data_release · 2026-11-12 · **A-helpful**

On November 12, 2026, ESA and the Euclid Consortium published DR1-Foundation, Euclid's first major formal data release spanning ~13 months of nominal survey observations (spring 2024 – spring 2025) over ~1,900 square degrees (~14% of the planned 6-year survey). The ~1.7 PB dataset catalogs over 900 million galaxies, ~15,000 strong gravitational lens candidates, >60 million quasar candidates, and >160 million spectra, accompanied by public showcase mosaics including Messier 81 (and the M81 group), the ring galaxy NGC 1291, the Horologium Supercluster, and a ~500-gigapixel northern sky mosaic.

- **Key data:** instrument: Euclid VIS + NISP; target: Euclid Wide & Deep Surveys; showcase targets M81 group, NGC 1291, Horologium Supercluster; release_date: 2026-11-12; sky_area_sq_deg: ~1,900 (~14% of 6-year mission survey); data_volume: ~1.7 PB (1.7 million GB); galaxies: >900 million; strong_lens_candidates: ~15,000; quasar_candidates: >60 million; spectra: >160 million
- **EMRF relevance:** Massively expands Euclid strong-lensing (~15,000 candidates), nearby-galaxy NIR/optical imaging (e.g., M81, NGC 1291), and wide-area structure datasets relevant to SLACS-analog strong lensing and future galaxy-scale tests. Post-2026-10-12 major release.
- **Regimes:** SLACS lensing, late-time expansion, SPARC rotation curves
- **Caveats:** DR1-Foundation provides foundational images, spectra, and catalogs; full cosmological weak-lensing and galaxy-clustering science products for DR1 are scheduled for mid-2027. Note: www.cosmos.esa.int/web/euclid/dr1-foundation closed bare PowerShell/curl connections during automated check; marked search-result-seen.
- **Data:** [ESA Cosmos DR1-Foundation Portal](https://www.cosmos.esa.int/web/euclid/dr1-foundation) — ESA Euclid Science Archive / Euclid Data Space (EDS) documentation
- **Data:** [ESA Euclid Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/Euclid) — Public mission news & DR1-Foundation visual releases
- **Image:** [Euclid mission portal showcasing DR1-Foundation mosaics (M81 group, NGC 1291, Horologium Supercluster, ~500-gigapixel northern mosaic)](https://media.esa.int/legacy/web/images/science_exploration/space_science/euclid/24495542-14-eng-GB/370983/image-thumb__370983__social_share/Euclid.1ee6bfad.jpg) — credit: ESA/Euclid/Euclid Consortium/NASA; CC BY-SA 3.0 IGO (ESA/Euclid standard license)
- **Citations:**
  - ESA Cosmos (2026-11-12), 'Euclid DR1-Foundation' — [link](https://www.cosmos.esa.int/web/euclid/dr1-foundation) *(verification: search-result-seen)*
  - ESA (2026), 'Euclid — Exploring the dark Universe' — [link](https://www.esa.int/Science_Exploration/Space_Science/Euclid) *(verification: page-fetched)*

#### IMG-006

**Gaia Data Release 4 (DR4): Sky Maps, Crowded Fields & 373 Diffuse-Light Candidate Quick-Looks** — ESA / Gaia DPAC · data_release · 2026-12-02 · **A-direct**

On December 2, 2026, ESA and the Gaia Data Processing and Analysis Consortium (DPAC) published Gaia Data Release 4 (DR4), spanning 66 months (5.5 years) of observations (~400 TB, ~1.5 trillion individual observations, ~2.8 billion celestial sources). For the first time, DR4 releases epoch astrometry (~130 billion records), epoch photometry, and epoch BP/RP and RVS spectra, alongside auxiliary visual products including a crowded-fields multi-order coverage map and quick-look images plus supplementary data for 373 diffuse-light candidates.

- **Key data:** instrument: Gaia Astrometric, BP/RP Photometric & RVS Instruments; target: All-sky Milky Way, neighbouring galaxies, crowded fields, 373 diffuse-light candidates; release_date: 2026-12-02; baseline_months: 66; data_volume: ~400 TB; sources: ~2.8 billion (~2 billion with consolidated astrometry/photometry); epoch_astrometry_records: ~130 billion
- **EMRF relevance:** Directly advances EMRF's Gaia wide-binaries low-acceleration gravity test, Milky Way rotation-curve constraints, and gives real epoch-level astrometry (~130B epoch records) to move beyond the repository's synthetic-only astrometry fitter. Major post-2026-10-12 release.
- **Regimes:** Gaia wide binaries, SPARC rotation curves, Sgr A* S-stars
- **Caveats:** Accompanying DR4 overview papers posted on arXiv in Dec 2026 (awaiting final A&A publication). Check dr4-known-issues before ingesting epoch astrometry or wide-binary pairs into a preregistered EMRF test.
- **Data:** [Gaia DR4 Content Portal (cosmos.esa.int)](https://www.cosmos.esa.int/web/gaia/dr4) — ESA Gaia Archive (TAP/ADQL), documentation & auxiliary tools
- **Data:** [Quick-look images & supplementary data for 373 diffuse light candidates](https://www.cosmos.esa.int/web/gaia/dr4-quick-look-images-and-supplementary-data-for-373-diffuse-light-candidates) — Public auxiliary quick-look images & tables
- **Data:** [Crowded fields multi-order coverage map (MOC)](https://www.cosmos.esa.int/web/gaia/dr4-crowded-fields-multi-order-coverage-map) — Public HEALPix MOC map
- **Data:** [Gaia DR4 Papers Index](https://www.cosmos.esa.int/web/gaia/dr4-papers) — Public paper directory
- **Image:** [Gaia DR4 quick-look images and supplementary data portal for 373 diffuse-light candidates](https://www.cosmos.esa.int/web/gaia/dr4-quick-look-images-and-supplementary-data-for-373-diffuse-light-candidates) — credit: ESA/Gaia/DPAC; CC BY-SA 3.0 IGO (ESA/Gaia standard license)
- **Image:** [Gaia DR4 crowded fields multi-order coverage map (all-sky crowding visualization)](https://www.cosmos.esa.int/web/gaia/dr4-crowded-fields-multi-order-coverage-map) — credit: ESA/Gaia/DPAC; CC BY-SA 3.0 IGO (ESA/Gaia standard license)
- **Citations:**
  - Gaia Collaboration (2026-12-03), 'Gaia Data Release 4. Content and Properties' — [arXiv:2612.06191](https://arxiv.org/abs/2612.06191) *(verification: page-fetched)*
  - Gaia Collaboration (2026-12-02), 'Gaia Data Release 4: The astrometric solution' — [arXiv:2612.03167](https://arxiv.org/abs/2612.03167) *(verification: page-fetched)*
  - ESA Cosmos (2026-12-02), 'Gaia DR4 content' — [link](https://www.cosmos.esa.int/web/gaia/dr4) *(verification: page-fetched)*

#### IMG-007

**SPHEREx Launch, First Light & First 102-Band All-Sky Infrared Map** — NASA / JPL / Caltech (SPHEREx) · instrument_first_light · 2025-12-18 · **regime-baseline**

NASA's SPHEREx space telescope launched on March 11, 2025 aboard a SpaceX Falcon 9 and began routine science operations on May 1, 2025. On December 18, 2025, NASA/JPL released SPHEREx's first complete all-sky infrared map compiled from May–December 2025 observations across 102 near-infrared spectral bands (0.75–5.0 µm), tracing stars, hot hydrogen gas, cosmic PAH dust, interstellar ices, and hundreds of millions of galaxies.

- **Key data:** instrument: SPHEREx Linear Variable Filter Infrared Spectrophotometer; target: Entire sky (0.75–5.0 µm, 102 nominal spectral bands); release_date: 2025-12-18; launch_date: 2025-03-11; science_ops_start: 2025-05-01
- **EMRF relevance:** Establishes the full-sky near-IR spectrophotometric baseline for cosmic inflation / large-scale-structure mapping, galactic PAH/ice foregrounds, and galaxy SEDs.
- **Regimes:** late-time expansion, cosmic dawn
- **Caveats:** The Dec 2025 map represents SPHEREx's first full-sky pass; formally calibrated, uniformly reprocessed spectral images and an all-sky spectral cube arrived with DR1 in November 2026.
- **Data:** [NASA/JPL First All-Sky Map Release](https://www.jpl.nasa.gov/news/nasas-spherex-observatory-completes-first-cosmic-map-like-no-other/) — Public press release & full-resolution image downloads
- **Image:** [SPHEREx first all-sky infrared map showing stars, hot gas, and cosmic dust across 102 bands](https://d2pn8kiwq2w21t.cloudfront.net/original_images/e1a-SPHEREx_all_sky_stars_and_gas-dust.jpg) — credit: NASA/JPL-Caltech; NASA public domain / NASA Media Usage Guidelines
- **Citations:**
  - NASA JPL (2025-12-18), 'NASA's SPHEREx Observatory Completes First Cosmic Map Like No Other' — [link](https://www.jpl.nasa.gov/news/nasas-spherex-observatory-completes-first-cosmic-map-like-no-other/) *(verification: page-fetched)*

#### IMG-008

**SPHEREx Data Release 1 (DR1) Spectral Images & 102-Channel All-Sky Cube** — NASA / JPL / Caltech / IPAC IRSA · data_release · 2026-11 · **regime-baseline**

In November 2026, NASA's Infrared Science Archive (IRSA) published SPHEREx Data Release 1 (DR1), delivering reprocessed 0.75–5.0 µm spectral images (superseding QR2 and uniformly processed to pair directly with QR3) alongside a new high-level Spectral All-Sky Cube spanning all 102 nominal SPHEREx spectral channels. Data are accessible via the SPHEREx Data Explorer, Astroquery, SIA, on-premises IPAC directories, and AWS S3 cloud storage.

- **Key data:** instrument: SPHEREx Spectrophotometer (0.75–5.0 µm); target: All-sky + SPHEREx Deep Fields; release_date: 2026-11; spectral_channels: 102; doi_spectral_images: 10.26131/IRSA678; doi_all_sky_cube: 10.26131/IRSA679
- **EMRF relevance:** Uniformly calibrated all-sky near-IR spectrophotometry (0.75–5.0 µm) provides a baseline reference for galaxy stellar-mass SEDs and large-scale-structure surveys; post-2026-10-12 release.
- **Regimes:** late-time expansion, SPARC rotation curves
- **Caveats:** Intended to be combined with QR3 spectral images for uniform coverage. Not a direct substitute for resolved 3D baryonic gas/disk models of SPARC galaxies.
- **Data:** [SPHEREx DR1 Spectral Images (DOI: 10.26131/IRSA678)](https://doi.org/10.26131/IRSA678) — FITS / IRSA Data Explorer / Astroquery / SIA / AWS S3
- **Data:** [SPHEREx DR1 Spectral All-Sky Cube (DOI: 10.26131/IRSA679)](https://doi.org/10.26131/IRSA679) — All-sky 102-channel spectral cube via IRSA & cloud
- **Data:** [IRSA SPHEREx DR1 Overview Documentation](https://irsa.ipac.caltech.edu/data/SPHEREx/docs/overview_dr1.html) — Public documentation & Python notebook guides
- **Image:** [SPHEREx all-sky infrared visual companion (see Dec 2025 JPL release; DR1 provides the calibrated 102-channel FITS spectral cube)](https://d2pn8kiwq2w21t.cloudfront.net/original_images/e1a-SPHEREx_all_sky_stars_and_gas-dust.jpg) — credit: NASA/JPL-Caltech/IPAC; NASA public domain / NASA Media Usage Guidelines
- **Citations:**
  - NASA/IPAC IRSA (2026-11), 'SPHEREx Data Release 1 (DR1) Overview' — [doi:10.26131/IRSA678](https://doi.org/10.26131/IRSA678) — [link](https://irsa.ipac.caltech.edu/data/SPHEREx/docs/overview_dr1.html) *(verification: page-fetched)*

#### IMG-009

**JWST + Chandra Bullet Cluster (1E 0657-56) High-Resolution Mass & Dark Matter Map** — NASA / ESA / CSA / STScI / Chandra X-ray Center (GO-4598) · image · 2025-06-30 · **A-direct**

On June 30, 2025, NASA, ESA, CSA, and the Chandra X-ray Center released new composite imagery of the Bullet Cluster (1E 0657-56) pairing JWST NIRCam observations (taken January 20, 2025, Program GO-4598, PI: M. Bradač) with Chandra X-ray gas maps. Using 146 strong-lensing constraints plus high-density weak-lensing and intracluster light (ICL) measurements (Cha et al. 2025, arXiv:2503.21870), the team produced the highest-resolution mass reconstruction of the merging cluster to date, revealing complex substructure and elongated mass/ICL trails beyond a simple binary collision.

- **Key data:** instrument: JWST NIRCam (GO-4598) + Chandra ACIS; target: Bullet Cluster (1E 0657-56, ~3.7–3.8 billion light-years away); release_date: 2025-06-30; jwst_observation_date: 2025-01-20; strong_lensing_constraints: 146; companion_high_z_discovery: Magnified z = 11.10 galaxy behind Bullet Cluster (arXiv:2509.20446)
- **EMRF relevance:** Directly updates the Bullet Cluster regime tracked by EMRF with the highest-resolution strong+weak lensing mass reconstruction and intracluster-light comparison to hot X-ray gas.
- **Regimes:** Bullet Cluster
- **Caveats:** Accompanying lensing reconstruction (arXiv:2503.21870) and z = 11.10 background galaxy study (arXiv:2509.20446) are arXiv preprints; verify final journal status before freezing inputs.
- **Data:** [NASA Science Bullet Cluster Release](https://science.nasa.gov/missions/webb/nasa-webb-pierces-bullet-cluster-refines-its-mass/) — Public press release & high-resolution composite downloads
- **Data:** [Chandra Photo Album: Bullet Cluster (June 30, 2025)](https://chandra.harvard.edu/photo/2025/bullet/) — Public multiwavelength image release
- **Data:** [Cha et al. (2025) Lensing Analysis (arXiv:2503.21870)](https://arxiv.org/abs/2503.21870) — Open-access preprint
- **Image:** [JWST NIRCam + Chandra X-ray composite of the Bullet Cluster showing inferred mass/dark matter offset from hot X-ray gas](https://assets.science.nasa.gov/dynamicimage/assets/science/missions/webb/science/2025/06/STScI-01JXZNMPVWMHQN2BSTCBA3YFAQ.png?w=1024&h=430&fit=clip) — credit: NASA, ESA, CSA, STScI; X-ray: NASA/CXC/CfA; Mass map: S. Cha, M. J. Jee (Yonsei Univ.), M. Bradač; NASA public domain / ESA/Webb CC BY 4.0 (check Chandra credit notice)
- **Citations:**
  - NASA Science (2025-06-30), 'NASA Webb Pierces Bullet Cluster, Refines Its Mass' — [link](https://science.nasa.gov/missions/webb/nasa-webb-pierces-bullet-cluster-refines-its-mass/) *(verification: page-fetched)*
  - Chandra X-ray Center (2025-06-30), 'Bullet Cluster' — [link](https://chandra.harvard.edu/photo/2025/bullet/) *(verification: page-fetched)*
  - Cha, S., Jee, M. J., Bradač, M. et al. (2025), 'A High-Caliber View of the Bullet Cluster Through JWST Strong and Weak Lensing Analyses' — [arXiv:2503.21870](https://arxiv.org/abs/2503.21870) *(verification: page-fetched)*
  - Bradač, M. et al. (2025), 'Star Formation under a Cosmic Microscope: Highly magnified z = 11 galaxy behind the Bullet Cluster' — [arXiv:2509.20446](https://arxiv.org/abs/2509.20446) *(verification: page-fetched)*

#### IMG-010

**JWST MIRI Direct-Imaging Evidence of Saturn-Mass Exoplanet TWA 7b** — NASA / ESA / CSA / STScI (JWST MIRI) · image · 2025-06-25 · **catalogue-only**

On June 25, 2025, ESA/Webb released high-contrast MIRI coronagraph imagery (weic2512) providing compelling evidence for a cold, Saturn-mass (~0.34 M_Jup) exoplanet candidate, TWA 7b, nestled within a debris-disk ring gap around the young nearby star TWA 7 (~111 light-years away). Published in Nature (Lagrange et al. 2025), this marked JWST's first direct-imaging discovery of a new exoplanet and the lightest exoplanet directly imaged to date.

- **Key data:** instrument: JWST MIRI Coronagraph; target: TWA 7 / TWA 7b (~34 pc / ~111 light-years away); release_date: 2025-06-25; release_id: weic2512; mass_estimate: ~0.34 Jupiter masses (~Saturn mass, ~108 Earth masses in NASA Exoplanet Archive)
- **EMRF relevance:** Flagship JWST direct-imaging visual milestone in exoplanet science; does not directly test EMRF Candidate A or B.
- **Caveats:** Peer-reviewed in Nature 642, 905–908 (2025); TWA 7b is also listed in NASA Exoplanet Archive live snapshot (disc_year=2025, Imaging).
- **Data:** [ESA/Webb Release weic2512](https://esawebb.org/news/weic2512/) — Public press release & image downloads
- **Data:** [Lagrange et al. (2025) Preprint arXiv:2502.15081](https://arxiv.org/abs/2502.15081) — Open-access preprint
- **Image:** [High-contrast MIRI coronagraph image of TWA 7b within the young TWA 7 debris disk (weic2512)](https://cdn.esawebb.org/archives/images/screen/weic2512.jpg) — credit: ESA/Webb, NASA, CSA, A. M. Lagrange, M. Zamani (ESA/Webb); CC BY 4.0 (ESA/Webb standard license)
- **Citations:**
  - Lagrange, A.-M. et al. (2025), 'Evidence for a sub-Jovian planet in the young TWA 7 disk', Nature, 642, 905–908 — [doi:10.1038/s41586-025-09150-4](https://doi.org/10.1038/s41586-025-09150-4) — [arXiv:2502.15081](https://arxiv.org/abs/2502.15081) *(verification: page-fetched)*
  - ESA/Webb (2025-06-25), 'Webb captures evidence of a lightweight planet around TWA 7' (weic2512) — [link](https://esawebb.org/news/weic2512/) *(verification: page-fetched)*

#### IMG-011

**JWST MIRI Picture of the Month: Starburst Galaxy Messier 82 (M82)** — NASA / ESA / CSA / STScI (JWST) · image · 2025-06-30 · **catalogue-only**

Published on June 30, 2025 as ESA/Webb's Picture of the Month (potm2506a), this mid-infrared portrait of the nearby starburst galaxy Messier 82 (M82, the Cigar Galaxy) maps PAH-rich filaments and galactic wind structures sculpted by intense nuclear star formation. It complements simultaneous Chandra X-ray and XRISM high-resolution spectroscopic studies of M82's superheated outflowing winds.

- **Key data:** instrument: JWST MIRI / NIRCam; target: Messier 82 (M82 / Cigar Galaxy); release_date: 2025-06-30; release_id: potm2506a
- **EMRF relevance:** Visual infrared counterpart to X-ray starburst wind studies (Chandra/XRISM); catalogues dusty feedback filaments rather than EMRF gravitational/portal inputs.
- **Caveats:** Public image release (Picture of the Month).
- **Data:** [ESA/Webb Picture of the Month potm2506a](https://esawebb.org/images/potm2506a/) — Public high-resolution image downloads
- **Image:** [A starburst shines in infrared: Messier 82 (potm2506a)](https://cdn.esawebb.org/archives/images/screen/potm2506a.jpg) — credit: ESA/Webb, NASA & CSA, A. Bolatto; CC BY 4.0 (ESA/Webb standard license)
- **Citations:**
  - ESA/Webb (2025-06-30), 'A starburst shines in infrared' (potm2506a) — [link](https://esawebb.org/images/potm2506a/) *(verification: page-fetched)*

#### IMG-012

**JWST 3rd Science Anniversary Image: Cat's Paw Nebula (NGC 6334)** — NASA / ESA / CSA / STScI (JWST) · image · 2025-07-10 · **catalogue-only**

To mark its third year of science operations, JWST released a NIRCam image of a massive local star-forming region within the Cat's Paw Nebula (NGC 6334) on July 10, 2025 (weic2513). Peering through thick clouds of dust in Scorpius, Webb resolved intricate cavities, ionization fronts, and a tiered circular structure nicknamed the 'Opera House' sculpted by massive newborn stars.

- **Key data:** instrument: JWST NIRCam; target: Cat's Paw Nebula (NGC 6334, Scorpius); release_date: 2025-07-10; release_id: weic2513
- **EMRF relevance:** Public 3rd-anniversary showcase image of Galactic star formation; not directly used in EMRF A or B tests.
- **Caveats:** Public anniversary outreach release.
- **Data:** [ESA/Webb Release weic2513](https://esawebb.org/news/weic2513/) — Public press release & TIFF/JPEG downloads
- **Image:** [Cat's Paw Nebula (NGC 6334) NIRCam 3rd anniversary portrait (weic2513a)](https://cdn.esawebb.org/archives/images/screen/weic2513a.jpg) — credit: NASA, ESA, CSA, STScI; CC BY 4.0 (ESA/Webb standard license) / NASA public domain
- **Citations:**
  - ESA/Webb (2025-07-10), 'Webb scratches beyond the surface of the Cat's Paw for third anniversary' (weic2513) — [link](https://esawebb.org/news/weic2513/) *(verification: page-fetched)*

#### IMG-013

**JWST NIRCam View of the Helix Nebula (NGC 7293)** — NASA / ESA / CSA / STScI (JWST) · image · 2026-01-20 · **catalogue-only**

On January 20, 2026, ESA/Webb released a high-resolution NIRCam image of the iconic Helix Nebula (weic2601), one of the closest planetary nebulae to Earth. The near-infrared portrait resolves fine cometary knots, expanding shells of gas and dust, and temperature gradients carved by intense ultraviolet radiation from the central dying white dwarf.

- **Key data:** instrument: JWST NIRCam; target: Helix Nebula (NGC 7293); release_date: 2026-01-20; release_id: weic2601
- **EMRF relevance:** Iconic 2026 planetary nebula image complementing Chandra's March 2025 Helix Nebula X-ray release; no direct EMRF A or B input.
- **Caveats:** Public photo release.
- **Data:** [ESA/Webb Release weic2601](https://esawebb.org/news/weic2601/) — Public press release & full-resolution image downloads
- **Image:** [Helix Nebula (NIRCam image, weic2601a)](https://cdn.esawebb.org/archives/images/screen/weic2601a.jpg) — credit: NASA, ESA, CSA, STScI, A. Pagan (STScI); CC BY 4.0 (ESA/Webb standard license) / NASA public domain
- **Citations:**
  - ESA/Webb (2026-01-20), 'Intricacies of the Helix Nebula revealed by Webb' (weic2601) — [link](https://esawebb.org/news/weic2601/) *(verification: page-fetched)*

#### IMG-014

**JWST Confirmation & Image of MoM-z14 at z_spec = 14.44 (280 Myr Post-Big Bang)** — NASA / ESA / CSA / STScI (JWST NIRCam + NIRSpec) · image · 2026-01-28 · **regime-baseline**

On January 28, 2026, ESA/Webb highlighted the spectroscopic confirmation of MoM-z14 (weic2603), a remarkably luminous, compact galaxy in the COSMOS field at z_spec = 14.44 — seen just ~280 million years after the Big Bang. Originally reported in Naidu et al. (arXiv:2505.11263; Open Journal of Astrophysics DOI 10.33232/001c.156033), the release includes a NIRCam pullout image contextualizing MoM-z14 within the COSMOS field.

- **Key data:** instrument: JWST NIRCam + NIRSpec; target: MoM-z14 (COSMOS field, z_spec = 14.44); release_date: 2026-01-28; release_id: weic2603; cosmic_age: ~280 million years after the Big Bang
- **EMRF relevance:** Extends the high-redshift cosmic-dawn frontier tracked by EMRF to z_spec = 14.44, setting an observational benchmark for early galaxy brightness and assembly.
- **Regimes:** cosmic dawn, high-redshift disks
- **Caveats:** Published in The Open Journal of Astrophysics (DOI: 10.33232/001c.156033); high-z luminosity abundance models remain an active area of debate.
- **Data:** [ESA/Webb Release weic2603](https://esawebb.org/news/weic2603/) — Public press release & NIRCam image downloads
- **Data:** [Naidu et al. Preprint arXiv:2505.11263](https://arxiv.org/abs/2505.11263) — Open-access paper
- **Image:** [COSMOS Field MoM-z14 galaxy NIRCam pullout image (weic2603a)](https://cdn.esawebb.org/archives/images/screen/weic2603a.jpg) — credit: NASA, ESA, CSA, STScI, R. Naidu (MIT), P. Oesch (Univ. of Geneva); CC BY 4.0 (ESA/Webb standard license) / NASA public domain
- **Citations:**
  - Naidu, R. P. et al. (2025/2026), 'A Cosmic Miracle: A Remarkably Luminous Galaxy at z_spec = 14.44 Confirmed with JWST', The Open Journal of Astrophysics — [doi:10.33232/001c.156033](https://doi.org/10.33232/001c.156033) — [arXiv:2505.11263](https://arxiv.org/abs/2505.11263) *(verification: page-fetched)*
  - ESA/Webb (2026-01-28), 'Webb pushes boundaries of observable Universe closer to Big Bang' (weic2603) — [link](https://esawebb.org/news/weic2603/) *(verification: page-fetched)*

#### IMG-015

**JWST 4th Science Anniversary Image: Centaurus A (NGC 5128)** — NASA / ESA / CSA / STScI (JWST) · image · 2026-07-06 · **catalogue-only**

Celebrating its fourth science anniversary on July 6, 2026, JWST released MIRI and combined MIRI+NIRCam imagery of the nearby active collisional galaxy Centaurus A (NGC 5128, ~11 million light-years away, weic2615). Webb pierced the dense obscuring dust lanes to resolve millions of stars, the warped inner disk remnant of an ancient galactic merger, and detailed structures surrounding its central supermassive black hole.

- **Key data:** instrument: JWST MIRI + NIRCam; target: Centaurus A (NGC 5128, ~11 million light-years away); release_date: 2026-07-06; release_id: weic2615
- **EMRF relevance:** Flagship 4th-anniversary visual release highlighting merger-driven warped dust/star structure in an active elliptical galaxy; not directly used in EMRF A or B tests.
- **Caveats:** Public anniversary outreach release.
- **Data:** [ESA/Webb Release weic2615](https://esawebb.org/news/weic2615/) — Public press release & MIRI / MIRI+NIRCam image downloads
- **Image:** [Centaurus A (MIRI image, weic2615a)](https://cdn.esawebb.org/archives/images/screen/weic2615a.jpg) — credit: NASA, ESA, CSA, STScI; Image Processing: A. Pagan (STScI), J. Depasquale (STScI), M. Garcia Marin (ESA Office at STScI); CC BY 4.0 (ESA/Webb standard license) / NASA public domain
- **Image:** [Centaurus A (MIRI + NIRCam combined image, weic2615b)](https://cdn.esawebb.org/archives/images/screen/weic2615b.jpg) — credit: NASA, ESA, CSA, STScI; Image Processing: A. Pagan, J. Depasquale, M. Garcia Marin; CC BY 4.0 (ESA/Webb standard license) / NASA public domain
- **Citations:**
  - ESA/Webb (2026-07-06), 'Webb uncovers unusual galaxy shaped by cosmic collision' (weic2615) — [link](https://esawebb.org/news/weic2615/) *(verification: page-fetched)*

#### IMG-016

**Joint Hubble & JWST Image: Ghostly Cat's Head Nebula in Carina** — NASA / ESA / CSA / STScI (Hubble WFC3 + JWST NIRCam & MIRI) · image · 2026-10-29 · **catalogue-only**

On October 29, 2026, NASA and ESA released a joint Halloween-season multiwavelength image set comparing Hubble WFC3 visible-light views with JWST NIRCam and MIRI infrared views of the Cat's Head Nebula pillar inside the Carina Nebula (~7,500 light-years away; weic2622 / heic2614). While Hubble highlights the silhouetted gas-and-dust pillar rimmed by ionized gas, Webb penetrates the shadows to expose hidden young embedded stars.

- **Key data:** instrument: Hubble WFC3 + JWST NIRCam + JWST MIRI; target: Cat's Head Nebula (pillar within Carina Nebula, ~7,500 ly); release_date: 2026-10-29; release_id: weic2622 / heic2614
- **EMRF relevance:** Post-2026-10-12 multiwavelength outreach release comparing optical and infrared star-formation views; catalogue-only for EMRF.
- **Caveats:** Paired ESA/Hubble page heic2614 returned HTTP 403 to curl.exe; ESA/Webb page weic2622 was fetched live.
- **Data:** [ESA/Webb Release weic2622](https://esawebb.org/news/weic2622/) — Public press release & side-by-side image downloads
- **Image:** [Cat's Head Nebula (Hubble WFC3, Webb NIRCam, and Webb MIRI comparison, weic2622a)](https://cdn.esawebb.org/archives/images/screen/weic2622a.jpg) — credit: NASA & ESA; CC BY 4.0 (ESA/Webb & ESA/Hubble standard license) / NASA public domain
- **Citations:**
  - ESA/Webb (2026-10-29), 'Ghostly Cat's Head Nebula lurks within sight of Hubble and Webb' (weic2622) — [link](https://esawebb.org/news/weic2622/) *(verification: page-fetched)*

#### IMG-017

**Hubble Space Telescope 35th Anniversary Commemorative Image Suite (heic2505)** — NASA / ESA / STScI (Hubble Space Telescope) · image · 2025-04-23 · **catalogue-only**

On April 23, 2025, NASA and ESA celebrated Hubble's 35th launch anniversary (deployed April 24, 1990) with a commemorative suite of observations spanning Solar System to extragalactic scales (heic2505). Featured targets included ultraviolet-enhanced views of Mars displaying frosty water-ice clouds (Dec 2024), the bipolar planetary nebula NGC 2899, a dark-veined star-forming region of the Rosette Nebula, and the flocculent barred spiral galaxy NGC 5335.

- **Key data:** instrument: Hubble WFC3 / ACS; target: Mars, NGC 2899, Rosette Nebula, NGC 5335; release_date: 2025-04-23; release_id: heic2505
- **EMRF relevance:** Landmark Hubble anniversary image release; no direct EMRF A or B input.
- **Caveats:** esahubble.org returned HTTP 403 to automated curl.exe checks; verified via search_web.
- **Data:** [ESA/Hubble 35th Anniversary Release (heic2505)](https://esahubble.org/news/heic2505/) — Public press release & image downloads
- **Image:** [Hubble 35th Anniversary showcase image suite (Mars, NGC 2899, Rosette Nebula, NGC 5335; heic2505)](https://esahubble.org/news/heic2505/) — credit: NASA, ESA, STScI; CC BY 4.0 (ESA/Hubble standard license) / NASA public domain
- **Citations:**
  - ESA/Hubble (2025-04-23), Hubble 35th Anniversary release (heic2505) — [link](https://esahubble.org/news/heic2505/) *(verification: search-result-seen)*

#### IMG-018

**Hubble Space Telescope 36th Anniversary: Trifid Nebula (M20) & HH 399 29-Year Comparison** — NASA / ESA / STScI (Hubble Space Telescope) · image · 2026-04-20 · **catalogue-only**

On April 20, 2026, Hubble marked its 36th anniversary (heic2608) by revisiting a star-forming knot inside the Trifid Nebula (Messier 20, ~5,000 light-years away) previously observed in 1997 with WFPC2. Comparing the 2026 WFC3 portrait against archival 1997 data demonstrates a 29-year baseline that visibly tracks the expansion of the Herbig–Haro 399 plasma jet and stellar proper motions.

- **Key data:** instrument: Hubble WFC3 (compared against 1997 WFPC2); target: Trifid Nebula (M20) & Herbig–Haro 399 jet (~5,000 ly); release_date: 2026-04-20; release_id: heic2608; time_baseline_years: 29
- **EMRF relevance:** Notable 2026 anniversary release demonstrating Hubble's multi-decade astrometric/jet-expansion baseline; no direct EMRF A or B input.
- **Caveats:** esahubble.org returned HTTP 403 to automated curl.exe checks; verified via search_web.
- **Data:** [ESA/Hubble 36th Anniversary Release (heic2608)](https://esahubble.org/news/heic2608/) — Public press release & comparison downloads
- **Image:** [Trifid Nebula (M20) and Herbig–Haro 399 jet — Hubble 36th anniversary release (heic2608)](https://esahubble.org/news/heic2608/) — credit: NASA, ESA, STScI; CC BY 4.0 (ESA/Hubble standard license) / NASA public domain
- **Citations:**
  - ESA/Hubble (2026-04-20), Hubble 36th Anniversary: Trifid Nebula (heic2608) — [link](https://esahubble.org/news/heic2608/) *(verification: search-result-seen)*

#### IMG-019

**Interstellar Comet 3I/ATLAS (C/2025 N1): Multi-Observatory Imaging Campaign** — ATLAS / Vera C. Rubin / HST / JWST / ESO VLT / Gemini South & North / NASA Mars Assets / ESA Juice · observation · 2026-07-06 · **catalogue-only**

Discovered on July 1, 2025 by ATLAS in Chile (with Rubin pre-discovery exposures starting June 21, 2025), 3I/ATLAS (C/2025 N1) became the third confirmed interstellar visitor to traverse our Solar System. It triggered a year-long, multi-observatory imaging campaign spanning Hubble (teardrop dust cocoon & sunward anti-tail, July & Nov 2025; heic2509), JWST (water/CO2/methane coma chemistry), Gemini South (growing tail, Sep 4, 2025, noirlab2525), Gemini North (greenish post-perihelion glow, Dec 12, 2025, noirlab2532), NASA Mars orbiters/rovers during its Oct 2025 Mars neighborhood passage, ESA Juice (Nov 2025/Feb–Mar 2026), and ESO VLT imaging/spectra (July 2025 & Jan 18, 2026, released July 6, 2026 as eso2608 indicating isotopic evidence older than the Sun).

- **Key data:** instrument: LSSTCam, HST WFC3, JWST NIRSpec/MIRI, VLT FORS2/UVES, Gemini GMOS-S/GMOS-N, Mars orbiters, Juice NavCam; target: Interstellar Comet 3I/ATLAS (C/2025 N1); release_date: 2025-07-01 to 2026-07-06; discovery_date: 2025-07-01; hyperbolic_speed: ~58 km/s relative to the Sun
- **EMRF relevance:** Signature Solar System / interstellar-object multi-observatory visual event of 2025–2026; not an EMRF A or B test input.
- **Regimes:** Solar System
- **Caveats:** Hubble release heic2509 (Aug 7, 2025) returned HTTP 403 on esahubble.org to curl.exe; NASA, NOIRLab, and ESO pages were fetched live.
- **Data:** [NASA Science Comet 3I/ATLAS Portal](https://science.nasa.gov/solar-system/comets/3i-atlas/) — Public mission gallery & spacecraft tracking hub
- **Data:** [NOIRLab Gemini South Release (noirlab2525)](https://noirlab.edu/public/news/noirlab2525/) — Public press release & FITS/image downloads
- **Data:** [NOIRLab Gemini North Release (noirlab2532)](https://noirlab.edu/public/news/noirlab2532/) — Public press release & image downloads
- **Data:** [ESO VLT Release eso2608 (July 6, 2026)](https://www.eso.org/public/news/eso2608/) — Public press release & image downloads
- **Image:** [Growing tail of interstellar comet 3I/ATLAS captured by Gemini South (noirlab2525a)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2525a.jpg) — credit: International Gemini Observatory / NOIRLab / NSF / AURA / Shadow the Scientists; CC BY 4.0 (NSF NOIRLab standard media license)
- **Image:** [Greenish post-perihelion glow of comet 3I/ATLAS on 26 November 2025 from Gemini North (noirlab2532a)](https://storage.noirlab.edu/media/archives/images/screen/noirlab2532a.jpg) — credit: International Gemini Observatory / NOIRLab / NSF / AURA / Shadow the Scientists; CC BY 4.0 (NSF NOIRLab standard media license)
- **Image:** [ESO VLT image of interstellar comet 3I/ATLAS taken 18 January 2026 (eso2608a)](https://www.eso.org/public/images/eso2608a/) — credit: ESO; CC BY 4.0 (ESO standard license)
- **Citations:**
  - NASA Science (2025–2026), 'Comet 3I/ATLAS' — [link](https://science.nasa.gov/solar-system/comets/3i-atlas/) *(verification: page-fetched)*
  - NSF NOIRLab (2025-09-04), 'Gemini South Captures Growing Tail of Interstellar Comet 3I/ATLAS' (noirlab2525) — [link](https://noirlab.edu/public/news/noirlab2525/) *(verification: page-fetched)*
  - NSF NOIRLab (2025-12-12), 'Gemini North Color Images Reveal Greenish Glow of Comet 3I/ATLAS' (noirlab2532) — [link](https://noirlab.edu/public/news/noirlab2532/) *(verification: page-fetched)*
  - ESO (2026-07-06), 'Older than the Sun: Astronomers find new clues to the origin of interstellar comet 3I/ATLAS' (eso2608) — [link](https://www.eso.org/public/news/eso2608/) *(verification: page-fetched)*

#### IMG-020

**Chandra X-ray Observatory Notable 2025–2026 Image Releases (Tycho, Sgr A East, Galaxy Gallery, Winter Festival)** — NASA / Chandra X-ray Center (SAO/Harvard) · image · 2026-12-16 · **catalogue-only**

Chandra maintained an active high-energy imaging output throughout 2025–2026. Key verified Photo Album releases include the Tarantula Nebula (Feb 12, 2025), Helix Nebula (Mar 4, 2025), Bullet Cluster with JWST (Jun 30, 2025), Galaxy Gallery 16-image composite (Aug 25, 2026), Sagittarius A East (Sep 30, 2026), Chandra & Swift joint SMC/AGN gallery (Oct 8, 2026), AT 2016blu (Nov 9, 2026), Tycho's Supernova Remnant (Nov 30, 2026), and the Winter Festival star-formation showcase (Dec 16, 2026).

- **Key data:** instrument: Chandra ACIS / HRC (with JWST, HST, Swift composites); target: Tycho SNR, Sgr A East, 16 galaxies (incl. M82, Centaurus A, M104, M33), SMC, AT 2016blu, Orion A, NGC 2264; release_date: 2025-02-12 to 2026-12-16
- **EMRF relevance:** Curates Chandra's flagship 2025–2026 X-ray imagery; note the Bullet Cluster joint release is catalogued separately as A-direct.
- **Regimes:** Sgr A* S-stars
- **Caveats:** Chandra survived severe FY2026 budget threats (see entry chandra-budget-rescue-paranal-inna-2025-2026). All five listed photo album pages were fetched live with HTTP 200.
- **Data:** [Chandra Images by Date Archive](https://chandra.harvard.edu/photo/chronological.html) — Public chronological index & FITS/TIFF/JPEG downloads
- **Image:** [Tycho's Supernova Remnant (Chandra, Nov 30, 2026)](https://chandra.harvard.edu/photo/2026/tycho/) — credit: X-ray: NASA/CXC/SAO; NASA/CXC public domain / educational reuse guidelines
- **Image:** [Sagittarius A East near the Galactic Center (Chandra, Sep 30, 2026)](https://chandra.harvard.edu/photo/2026/sgrae/) — credit: X-ray: NASA/CXC/SAO; NASA/CXC public domain / educational reuse guidelines
- **Image:** [Galaxy Gallery — 16-image multiwavelength composite (Chandra/JWST/HST, Aug 25, 2026)](https://chandra.harvard.edu/photo/2026/galaxies/) — credit: X-ray: NASA/CXC; Optical/IR: NASA/ESA/CSA/STScI; NASA/CXC public domain / educational reuse guidelines
- **Image:** [Chandra & Swift multiwavelength gallery (SMC, NGC 1097, NGC 4151, NGC 1365; Oct 8, 2026)](https://chandra.harvard.edu/photo/2026/swift/) — credit: NASA/CXC/SAO & NASA/Swift; NASA/CXC public domain / educational reuse guidelines
- **Image:** [Winter Festival star-formation showcase (Orion A, IC 1805, NGC 2264, Sh 2-106; Dec 16, 2026)](https://chandra.harvard.edu/photo/2026/winter/) — credit: NASA/CXC/SAO; NASA/CXC public domain / educational reuse guidelines
- **Citations:**
  - Chandra X-ray Center (2026), 'Chandra Images by Date' — [link](https://chandra.harvard.edu/photo/chronological.html) *(verification: page-fetched)*
  - Chandra X-ray Center (2026-11-30), 'Tycho's Supernova Remnant' — [link](https://chandra.harvard.edu/photo/2026/tycho/) *(verification: page-fetched)*
  - Chandra X-ray Center (2026-12-16), 'Winter Festival' — [link](https://chandra.harvard.edu/photo/2026/winter/) *(verification: page-fetched)*

#### IMG-021

**XRISM/Resolve High-Resolution X-ray Spectroscopy: M82 Superwind, Tycho SNR & Galactic Center** — JAXA / NASA / ESA (XRISM Collaboration) · observation · 2026 · **catalogue-only**

During 2025–2026, JAXA/NASA/ESA's XRISM mission paired its Resolve X-ray microcalorimeter spectroscopy with Chandra's pinpoint imaging to study 3D gas dynamics across iconic X-ray targets. Highlights included measuring M82's nuclear starburst outflow (speeds ~2 million mph, temperatures ~45 million °F), resolving Doppler-split Si/S/Ar/Ca/Fe ejecta shells in Tycho's Supernova Remnant, and disentangling overlapping diffuse emission and transient binaries near the Galactic Center (Sgr A East).

- **Key data:** instrument: XRISM Resolve microcalorimeter + Xtend (paired with Chandra); target: M82, Tycho's Supernova Remnant, Galactic Center (Sgr A East / transients); release_date: 2025–2026
- **EMRF relevance:** High-energy astrophysics and supernova-feedback milestone; no direct EMRF Candidate A or B test input.
- **Caveats:** Specific XRISM journal/arXiv identifiers were not independently fetched via export.arxiv.org in this session; summary numbers for M82 are from search_web results (marked search-result-seen).
- **Data:** [Chandra Companion Image: Tycho's SNR (Nov 30, 2026)](https://chandra.harvard.edu/photo/2026/tycho/) — Public X-ray image companion
- **Data:** [Chandra Companion Image: Sgr A East (Sep 30, 2026)](https://chandra.harvard.edu/photo/2026/sgrae/) — Public X-ray image companion
- **Image:** [Complementary Chandra high-resolution view of Tycho's Supernova Remnant paired with XRISM/Resolve 3D velocity studies](https://chandra.harvard.edu/photo/2026/tycho/) — credit: NASA/CXC/SAO (imaging); JAXA/NASA/ESA XRISM (spectroscopy); NASA/CXC public domain / educational reuse guidelines
- **Citations:**
  - Chandra X-ray Center (2026-11-30), 'Tycho's Supernova Remnant' (XRISM synergy context) — [link](https://chandra.harvard.edu/photo/2026/tycho/) *(verification: page-fetched)*
  - Chandra X-ray Center (2026-09-30), 'Sagittarius A East' (Galactic Center context) — [link](https://chandra.harvard.edu/photo/2026/sgrae/) *(verification: page-fetched)*

#### IMG-022

**Event Horizon Telescope M87* Multi-Epoch Polarization Flip (2017–2021 Observations)** — Event Horizon Telescope (EHT) Collaboration · image · 2025-09-29 · **regime-baseline**

On September 29, 2025, the EHT Collaboration released multi-epoch polarimetric images of the supermassive black hole M87* comparing 2017, 2018, and 2021 data (bolstered by Kitt Peak and NOEMA stations; arXiv:2509.24593). While the shadow/ring diameter remained steady at 43.9 ± 0.6 µas (consistent with GR), the resolved linear polarization fraction dropped from ~15% (2017) to ~5% (2018, 2021) and the polarization spiral helicity flipped direction, revealing turbulent magnetized plasma near the event horizon and early signatures of the relativistic jet base.

- **Key data:** instrument: Event Horizon Telescope (1.3 mm VLBI, incl. Kitt Peak & NOEMA in 2021); target: M87* supermassive black hole; release_date: 2025-09-29; ring_diameter_uas: 43.9 ± 0.6; linear_polarization_fraction: ~15% (2017) -> ~5% (2018, 2021)
- **EMRF relevance:** Horizon-scale GR consistency check on the M87* ring diameter (43.9 ± 0.6 µas) across three epochs; complements EMRF's black-hole / strong-field gravity regime tracking.
- **Regimes:** black-hole entropy (area law), Sgr A* S-stars
- **Caveats:** eventhorizontelescope.org returned HTTP 403 to curl.exe; paper metadata verified directly via export.arxiv.org.
- **Data:** [EHT Collaboration arXiv:2509.24593](https://arxiv.org/abs/2509.24593) — Open-access preprint
- **Image:** [Multi-epoch 2017–2021 polarized images of M87* showing magnetic-field helicity reversal (see paper figures in arXiv:2509.24593)](https://arxiv.org/abs/2509.24593) — credit: Event Horizon Telescope Collaboration; CC BY 4.0 (EHT / arXiv publication figures; check journal license)
- **Citations:**
  - The Event Horizon Telescope Collaboration (2025-09-29), 'Horizon-scale variability of M87* from 2017--2021 EHT observations' — [arXiv:2509.24593](https://arxiv.org/abs/2509.24593) *(verification: page-fetched)*

#### IMG-023

**NASA PUNCH Launch (Mar 2025), First Light (Apr 2025) & First 3D Polarized Solar Wind Movies (Dec 2026)** — NASA / Southwest Research Institute (SwRI) · instrument_first_light · 2026-12-09 · **catalogue-only**

Launched March 11, 2025 alongside SPHEREx, NASA's four-satellite PUNCH (Polarimeter to Unify the Corona and Heliosphere) constellation opened its instrument doors for first light in mid-April 2025, capturing deep starfields, zodiacal light, and CMEs. On December 9, 2026, SwRI released the mission's milestone first-ever 3D polarized-light images and movies of the solar wind, revealing a 'sea-urchin-like' 3D corona of jets and space storms sweeping past Earth.

- **Key data:** instrument: PUNCH NFI + 3 WFIs (4-microsatellite polarized-light constellation); target: Solar outer corona, solar wind, coronal mass ejections (CMEs); release_date: 2026-12-09 (first 3D movies); 2025-04 (first light); launch_date: 2025-03-11
- **EMRF relevance:** Heliophysics / space-weather imaging milestone (post-2026-10-12); no direct EMRF A or B input.
- **Regimes:** Solar System
- **Caveats:** Both NASA mission page and SwRI Dec 9, 2026 press release were fetched live.
- **Data:** [NASA Science PUNCH Mission Page](https://science.nasa.gov/mission/punch/) — Public mission overview & imagery
- **Data:** [SwRI Dec 9, 2026 Press Release (First 3D Solar Wind Images)](https://www.swri.org/newsroom/press-releases/swri-scientists-release-first-3d-images-of-the-solar-wind) — Public press release & movie/image downloads
- **Image:** [First 3D polarized-light solar wind reconstruction screen grab from NASA's PUNCH mission (SwRI, Dec 9, 2026)](https://www.swri.org/sites/default/files/punch-screen-grab_0.png) — credit: NASA / Southwest Research Institute (SwRI); NASA public domain / SwRI newsroom media usage
- **Citations:**
  - Southwest Research Institute (2026-12-09), 'SwRI scientists release first 3D images of the solar wind from NASA's PUNCH mission' — [link](https://www.swri.org/newsroom/press-releases/swri-scientists-release-first-3d-images-of-the-solar-wind) *(verification: page-fetched)*
  - NASA Science (2025-03-11), 'PUNCH Mission' — [link](https://science.nasa.gov/mission/punch/) *(verification: page-fetched)*

#### IMG-024

**DKIST VTF Technical First Light (Apr 2025) & Solar Kelvin–Helmholtz Vortices (Nature, Aug 2026)** — NSF Daniel K. Inouye Solar Telescope (DKIST) / NSO / MPS · image · 2026-08 · **catalogue-only**

Following technical first light of the Visible Tunable Filter (VTF) in April 2025, the 4-meter NSF Daniel K. Inouye Solar Telescope (Haleakalā, Hawaiʻi) delivered the sharpest solar surface imagery yet, published in Nature in August 2026 (Kuridze et al., DOI: 10.1038/s41586-026-10871-3). The observations confirmed ubiquitous Kelvin–Helmholtz instability vortices on the Sun's photosphere near a sunspot, with rapid follow-up studies probing coronal heating (arXiv:2608.12796) and sub-50 km vortices (arXiv:2609.30051).

- **Key data:** instrument: DKIST 4 m solar telescope, VTF / high-speed photospheric imaging; target: Solar photosphere / sunspot plasma shear layers; release_date: 2026-08 (Nature); 2025-04 (VTF technical first light & raw observations)
- **EMRF relevance:** Major 2025–2026 ground-based solar imaging discovery; no direct EMRF A or B input.
- **Regimes:** Solar System
- **Caveats:** Nature DOI verified via search_web; both follow-up arXiv preprints verified via export.arxiv.org.
- **Data:** [NSF National Solar Observatory (NSO) Portal](https://nso.edu/) — Public DKIST press releases & imagery
- **Data:** [Follow-up Preprint arXiv:2608.12796](https://arxiv.org/abs/2608.12796) — Open-access preprint
- **Data:** [Follow-up Preprint arXiv:2609.30051](https://arxiv.org/abs/2609.30051) — Open-access preprint
- **Image:** [NSF National Solar Observatory / DKIST portal featuring ultra-high-resolution photospheric vortex imagery (2025–2026)](https://nso.edu/) — credit: NSF / NSO / AURA / MPS; NSF NSO public outreach / CC BY 4.0 (verify per-image credit on nso.edu)
- **Citations:**
  - Kuridze, D. et al. (2026), 'Ubiquitous Kelvin–Helmholtz instabilities driving plasma mixing on the Sun', Nature, 656, 595–601 — [doi:10.1038/s41586-026-10871-3](https://doi.org/10.1038/s41586-026-10871-3) *(verification: search-result-seen)*
  - Nykyri, K. (2026-08-13), 'Photospheric Kelvin--Helmholtz Vortices as Possible Drivers of Coronal Heating: Implications of the DKIST Observations' — [arXiv:2608.12796](https://arxiv.org/abs/2608.12796) *(verification: page-fetched)*
  - Vargas Dominguez, S. et al. (2026-09-24), 'DKIST unveils MHD-predicted sub-50 km photospheric vortices' — [arXiv:2609.30051](https://arxiv.org/abs/2609.30051) *(verification: page-fetched)*

#### IMG-025

**Nancy Grace Roman Space Telescope Launch (Aug 30, 2026) & First Light Images (Dec 7, 2026)** — NASA / GSFC / STScI / IPAC · instrument_first_light · 2026-12-07 · **regime-baseline**

NASA's Nancy Grace Roman Space Telescope launched on August 30, 2026 aboard a SpaceX Falcon Heavy from Kennedy Space Center (LC-39A) en route to Sun–Earth L2. On December 7, 2026 (live from AGU26), NASA revealed Roman's first-light wide-field infrared panoramas (up to ~10 billion pixels), showcasing the Carina Nebula Complex, the Orion Nebula, the Large Magellanic Cloud, and distant galaxy clusters. Commissioning is wrapping up ahead of formal science operations scheduled to begin January 1, 2027.

- **Key data:** instrument: Roman Wide Field Instrument (WFI, 300 MP near-IR) + Coronagraph Instrument; target: Carina Nebula Complex, Orion Nebula, Large Magellanic Cloud, distant galaxy clusters; release_date: 2026-12-07; launch_date: 2026-08-30; science_ops_start: 2027-01-01 (scheduled)
- **EMRF relevance:** Major post-2026-10-12 space-observatory milestone. Starting Jan 2027, Roman's wide-field near-IR weak-lensing, supernova, and microlensing surveys will reshape EMRF's late-time expansion, cluster-lensing, and exoplanet regimes.
- **Regimes:** late-time expansion, SLACS lensing, Bullet Cluster
- **Caveats:** First-light press-release target URL (romans-first-images) returned HTTP 404 on live check, so only verified live mission hubs (science.nasa.gov/mission/roman-space-telescope/ and stsci.edu/roman) are linked; first-light release date and target list are flagged as search-result-seen.
- **Data:** [NASA Science Roman Space Telescope Portal](https://science.nasa.gov/mission/roman-space-telescope/) — Public mission status, launch & first-light updates
- **Data:** [STScI Roman Mission Hub](https://www.stsci.edu/roman) — Science operations & future MAST archive access
- **Image:** [Nancy Grace Roman Space Telescope 2026 spacecraft illustration (NASA Science portal; Dec 7, 2026 first-light release targets include Carina, Orion, LMC, and galaxy clusters)](https://assets.science.nasa.gov/dynamicimage/assets/science/missions/rst/spacecraft-illustrations/Roman_BeautyPass2026-med.png?w=1024&h=576&fit=clip) — credit: NASA / Goddard Space Flight Center; NASA public domain / NASA Media Usage Guidelines
- **Citations:**
  - NASA Science (2026), 'Nancy Grace Roman Space Telescope' — [link](https://science.nasa.gov/mission/roman-space-telescope/) *(verification: page-fetched)*
  - STScI (2026), 'Nancy Grace Roman Space Telescope' — [link](https://www.stsci.edu/roman) *(verification: page-fetched)*

#### IMG-026

**ALMA Oxygen Discovery & Visual Release for JADES-GS-z14-0 (eso2507)** — ALMA / ESO / NAOJ / NRAO · image · 2025-03-20 · **regime-baseline**

On March 20, 2025, ESO announced (eso2507) that two independent teams used the Atacama Large Millimeter/submillimeter Array (ALMA) to detect oxygen in JADES-GS-z14-0, then the most distant known confirmed galaxy. The surprising heavy-element enrichment indicates rapid early star formation and chemical maturation only a few hundred million years after the Big Bang.

- **Key data:** instrument: ALMA (Atacama Large Millimeter/submillimeter Array); target: JADES-GS-z14-0; release_date: 2025-03-20; release_id: eso2507
- **EMRF relevance:** Complements MoM-z14 in pinning down rapid early chemical enrichment in the cosmic-dawn / high-z galaxy regime.
- **Regimes:** cosmic dawn, high-redshift disks
- **Caveats:** Later joined by JWST's confirmation of MoM-z14 at z_spec = 14.44 (Jan 2026 release weic2603).
- **Data:** [ESO Press Release eso2507](https://www.eso.org/public/news/eso2507/) — Public press release & visual downloads
- **Image:** [Oxygen discovered in JADES-GS-z14-0 (ESO/ALMA release visual, eso2507a)](https://cdn.eso.org/images/screen/eso2507a.jpg) — credit: ALMA (ESO/NAOJ/NRAO) / S. Carniani et al. / S. Schouws et al. / JWST; CC BY 4.0 (ESO standard license)
- **Citations:**
  - ESO (2025-03-20), 'Oxygen discovered in most distant known galaxy' (eso2507) — [link](https://www.eso.org/public/news/eso2507/) *(verification: page-fetched)*

#### IMG-027

**SKA-Low First Image (Mar 2025) & SKA-Mid First Fringes (Jan 2026) on Path to MeerKAT Integration** — SKA Observatory (SKAO) / SARAO / CSIRO · instrument_first_light · 2026-01 · **regime-baseline**

Under its staged AA0.5 delivery programme, SKAO achieved two landmark radio-interferometry milestones in 2025–2026. In March 2025, SKA-Low in Western Australia released its first sky image using its initial 4 connected stations (1,024 of 131,072 planned antennas), revealing ~85 bright radio galaxies across 25 square degrees. In January 2026, SKA-Mid in South Africa's Northern Cape achieved first fringes by correlating signals from two 15-meter dishes on a radio galaxy 2.6 billion light-years away, advancing toward integration with precursor array MeerKAT.

- **Key data:** instrument: SKA-Low (4 stations / 1,024 antennas in AA0.5 early test); SKA-Mid (2×15 m dishes first fringes); target: 25 sq deg low-frequency sky (~85 radio galaxies); 2.6 Gly radio galaxy (SKA-Mid); release_date: 2025-03 (SKA-Low first image); 2026-01 (SKA-Mid first fringes)
- **EMRF relevance:** Establishes construction/commissioning timeline for the future flagship HI/21-cm facility that will eventually transform resolved outer-disk HI rotation curves and cosmic-dawn observations.
- **Regimes:** SPARC rotation curves, cosmic dawn
- **Caveats:** A specific SKA-Mid news slug from search returned 404 on live curl check, so the verified skao.int/en/news hub is linked; SKA-Low March 2025 and SKA-Mid Jan 2026 details are marked search-result-seen.
- **Data:** [SKAO News Portal](https://www.skao.int/en/news) — Public observatory news & milestone releases
- **Image:** [SKAO news hub hosting SKA-Low first image (Mar 2025) and SKA-Mid first-fringes (Jan 2026) visual releases](https://www.skao.int/en/news) — credit: SKAO / SARAO / CSIRO; CC BY 4.0 (SKAO standard media attribution; confirm per asset)
- **Citations:**
  - SKA Observatory (2025–2026), 'SKAO News — SKA-Low first image & SKA-Mid first fringes milestones' — [link](https://www.skao.int/en/news) *(verification: page-fetched)*

#### IMG-028

**Simons Observatory LAT First Light (Feb 22, 2025) & Full Observatory Online (Late 2026)** — Simons Observatory Collaboration (Atacama, Chile) · instrument_first_light · 2026-10-23 · **regime-baseline**

The 6-meter Large Aperture Telescope (LAT) of the Simons Observatory in Chile's Atacama Desert achieved first light on February 22, 2025 with a millimeter-wave test image of Mars, joining the previously deployed Small Aperture Telescopes (SATs). By late 2026, the collaboration announced that the full Simons Observatory is online and conducting science operations with tens of thousands of polarization-sensitive detectors mapping the Cosmic Microwave Background.

- **Key data:** instrument: 6 m Large Aperture Telescope (LAT) + Small Aperture Telescopes (SATs); target: Cosmic Microwave Background (CMB) temperature & polarization; Mars (LAT first light); release_date: 2025-02-22 (LAT first light); 2026-10 (full observatory online)
- **EMRF relevance:** Key commissioning milestone for the CMB regime; next-generation small-scale and B-mode CMB polarization maps will supersede current ground-based baselines.
- **Regimes:** CMB
- **Caveats:** First public science CMB maps from the full combined LAT+SAT survey are forthcoming; homepage date check confirmed October 23, 2026 update.
- **Data:** [Simons Observatory Official Portal](https://simonsobservatory.org/) — Public observatory status & future CMB map releases
- **Image:** [Simons Observatory portal (LAT first light Mars image & full-array status)](https://simonsobservatory.org/) — credit: Simons Observatory Collaboration / Simons Foundation; Standard editorial/press attribution (verify per image on simonsobservatory.org)
- **Citations:**
  - Simons Observatory Collaboration (2026-10-23), 'Simons Observatory' — [link](https://simonsobservatory.org/) *(verification: page-fetched)*

#### IMG-029

**ESO Extremely Large Telescope (ELT): Dome Topping Out (Apr 2025), Rotations & >50% M1 Mirrors in Chile (Oct 2026)** — European Southern Observatory (ESO) · mission_event · 2026-10-14 · **catalogue-only**

ESO's 39-meter Extremely Large Telescope (ELT) on Cerro Armazones passed major civil and mechanical milestones in 2025–2026: the 80 m dome reached its peak height at the April 2025 Topping Out (*Los Tijerales*) ceremony; ESO signed the agreement for the MOSAIC instrument on December 1, 2025 (ann25008); in mid–late 2026 the 3,500-tonne main structure performed its first azimuthal rotation, the 2,000-tonne altitude structure tilted for the first time, and the dome completed its first full electrical rotation; and on October 14, 2026 ESO announced more than half of the ELT's segmented primary mirror (M1) is now in Chile (ann26009).

- **Key data:** instrument: 39 m ELT dome, main structure, M1 segments, MOSAIC instrument; target: Facility construction milestone (Cerro Armazones, Chile); release_date: 2025-04 to 2026-10-14
- **EMRF relevance:** Major ground-based ELT construction status; first light remains later this decade.
- **Caveats:** ann25008 and ann26009 fetched live; earlier 2025 topping-out and 2026 rotation milestones marked search-result-seen.
- **Data:** [ESO Announcement ann26009 (>50% of ELT M1 mirror in Chile)](https://www.eso.org/public/announcements/ann26009/) — Public announcement & construction photos
- **Data:** [ESO Announcement ann25008 (MOSAIC instrument agreement)](https://www.eso.org/public/announcements/ann25008/) — Public announcement & visual
- **Image:** [More than half of the ELT's giant primary mirror segments now in Chile (ESO ann26009, Oct 14, 2026)](https://www.eso.org/public/announcements/ann26009/) — credit: ESO; CC BY 4.0 (ESO standard license)
- **Image:** [ESO signs agreement for MOSAIC instrument on the ELT (ann25008, Dec 1, 2025)](https://cdn.eso.org/images/screen/ann25008a.jpg) — credit: ESO; CC BY 4.0 (ESO standard license)
- **Citations:**
  - ESO (2026-10-14), 'More than half of the ELT's giant mirror is now in Chile' (ann26009) — [link](https://www.eso.org/public/announcements/ann26009/) *(verification: page-fetched)*
  - ESO (2025-12-01), 'ESO signs agreement for MOSAIC instrument on the ELT' (ann25008) — [link](https://www.eso.org/public/announcements/ann25008/) *(verification: page-fetched)*

#### IMG-030

**BepiColombo Mercury Orbit Insertion (Nov 21, 2026) & Dual-Orbiter Separation (Dec 9–10, 2026)** — ESA / JAXA (BepiColombo) · mission_event · 2026-12-10 · **catalogue-only**

The joint ESA/JAXA BepiColombo mission arrived at Mercury in late 2026, entering an elliptical capture orbit on November 21, 2026 (following an early thruster cutoff that left it safe and healthy in a higher-than-planned orbit). On the night of December 9–10, 2026, the composite stack successfully separated JAXA's Mio (Mercury Magnetospheric Orbiter) from ESA's MPO (Mercury Planetary Orbiter) — placing two independent spacecraft around Mercury simultaneously for the first time, with full science operations targeted for April 2027.

- **Key data:** instrument: ESA MPO + JAXA Mio (dual Mercury orbiters); target: Mercury & Mercury's magnetosphere; release_date: 2026-12-09 / 2026-12-10; orbit_insertion_date: 2026-11-21; science_phase_start: 2027-04 (planned)
- **EMRF relevance:** Major post-2026-10-12 Solar System mission event; Mercury perihelion/relativity experiments from BepiColombo science phase begin April 2027.
- **Regimes:** Solar System
- **Caveats:** Final science orbit adjustments are ongoing following the Nov 21 early thruster cutoff; exact insertion/separation date details from search_web alongside live ESA portal fetch (Dec 9, 2026).
- **Data:** [ESA BepiColombo Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/BepiColombo) — Public mission status & imagery
- **Image:** [BepiColombo mission visual (ESA portal updated Dec 9, 2026)](https://media.esa.int/legacy/web/images/science_exploration/space_science/bepicolombo/19717074-6-eng-GB/370940/image-thumb__370940__social_share/BepiColombo.fc828ad1.jpg) — credit: ESA / ATG medialab; CC BY-SA 3.0 IGO (ESA standard license)
- **Citations:**
  - ESA (2026-12-09), 'BepiColombo — Investigating Mercury's mysteries' — [link](https://www.esa.int/Science_Exploration/Space_Science/BepiColombo) *(verification: page-fetched)*

#### IMG-031

**2025–2026 Status: SMILE (Launched May 19, 2026), PLATO (Apr 2027), Xuntian/CSST (2027) & ARIEL (2031)** — ESA / CAS (SMILE, Xuntian/CSST) / PLATO & ARIEL Consortia · mission_event · 2026-12 · **catalogue-only**

Summary status as of December 2026 for four flagship international space missions: (1) SMILE (ESA/CAS) successfully launched May 19, 2026 on a Vega-C rocket (VV29) from Kourou and began science operations in late September 2026; (2) PLATO (ESA) completed space-simulation environmental testing at ESTEC and delivered its target star catalog ahead of a scheduled April 2027 Ariane 6 launch; (3) Xuntian / CSST (CAS) completed end-to-end observation simulations for its 2 m wide-field telescope targeting a 2027 Long March 5B launch; (4) ARIEL (ESA) progressed through payload structural tests and AIRS methane ground-test detection toward a revised 2031 Ariane 62 launch alongside Comet Interceptor.

- **Key data:** smile_status: Launched 2026-05-19 (Vega-C VV29); science ops started late Sep 2026; plato_status: Environmental testing complete; target launch April 2027 (Ariane 6); xuntian_status: End-to-end simulations complete; target launch 2027 (Long March 5B); ariel_status: Payload testing; revised target launch 2031 (Ariane 62)
- **EMRF relevance:** Tracks upcoming space-observatory launch windows for exoplanet characterization (PLATO, ARIEL), wide-field cosmology (Xuntian), and magnetospheric X-ray imaging (SMILE).
- **Caveats:** All three www.esa.int mission subpages triggered ESA bot-challenge HTML on bare curl.exe; status details and dates are from search_web results (marked search-result-seen).
- **Data:** [ESA SMILE Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/Smile) — Public mission status
- **Data:** [ESA PLATO Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/Plato) — Public mission status
- **Data:** [ESA ARIEL Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/Ariel) — Public mission status
- **Image:** [ESA SMILE mission page (launched May 19, 2026)](https://www.esa.int/Science_Exploration/Space_Science/Smile) — credit: ESA / CAS; CC BY-SA 3.0 IGO (ESA standard license)
- **Citations:**
  - ESA (2026), 'SMILE mission status' (launched May 19, 2026) — [link](https://www.esa.int/Science_Exploration/Space_Science/Smile) *(verification: search-result-seen)*
  - ESA (2026), 'PLATO mission status' (launch April 2027) — [link](https://www.esa.int/Science_Exploration/Space_Science/Plato) *(verification: search-result-seen)*
  - ESA (2026), 'ARIEL mission status' (launch 2031) — [link](https://www.esa.int/Science_Exploration/Space_Science/Ariel) *(verification: search-result-seen)*

#### IMG-032

**ESA Gaia End of Science Observations (Jan 15, 2025) & Spacecraft Passivation (Mar 27, 2025)** — ESA / Gaia DPAC · mission_event · 2025-03-27 · **regime-baseline**

After more than 10.5 years of precision sky scanning, ESA's Gaia spacecraft ended routine science observations on January 15, 2025 as its cold-gas micropropulsion propellant neared depletion. Following post-science engineering and calibration tests, Gaia was moved out of Sun–Earth L2 into a heliocentric retirement orbit and permanently passivated on March 27, 2025; its archive continues through DR4 (Dec 2, 2026) and final DR5 later this decade.

- **Key data:** instrument: Gaia spacecraft (decommissioned); end_of_science: 2025-01-15; passivation_date: 2025-03-27; final_expected_release: Gaia DR5 (late 2020s; full 10.5-year baseline)
- **EMRF relevance:** Fixes the final 10.5-year Gaia observational baseline that will eventually underpin DR5 (after DR4's 66-month release in Dec 2026) for wide binaries and Milky Way dynamics.
- **Regimes:** Gaia wide binaries, SPARC rotation curves
- **Caveats:** www.esa.int/Science_Exploration/Space_Science/Gaia hit ESA bot-challenge HTML on bare curl.exe; dates verified via search_web.
- **Data:** [ESA Gaia Portal](https://www.esa.int/Science_Exploration/Space_Science/Gaia) — Public mission archive & retirement summary
- **Citations:**
  - ESA (2025), 'Gaia end of science observations & passivation' — [link](https://www.esa.int/Science_Exploration/Space_Science/Gaia) *(verification: search-result-seen)*

#### IMG-033

**ESA INTEGRAL End of Science Operations (Feb 28, 2025)** — ESA / NASA / Roscosmos (INTEGRAL) · mission_event · 2025-02-28 · **catalogue-only**

On February 28, 2025, ESA's veteran International Gamma-ray Astrophysics Laboratory (INTEGRAL) concluded science data collection after more than 22 years studying the high-energy gamma-ray and hard X-ray sky. The mission transitioned to its legacy archive phase ahead of natural orbital decay and atmospheric re-entry later in the decade.

- **Key data:** instrument: INTEGRAL (gamma-ray observatory); end_of_science: 2025-02-28; mission_duration_years: >22
- **EMRF relevance:** Notable 2025 observatory retirement marking the close of a 22-year gamma-ray mission.
- **Caveats:** www.esa.int/Science_Exploration/Space_Science/Integral hit ESA bot-challenge HTML on bare curl.exe; end-of-science date verified via search_web.
- **Data:** [ESA INTEGRAL Mission Portal](https://www.esa.int/Science_Exploration/Space_Science/Integral) — Public mission legacy archive
- **Citations:**
  - ESA (2025-02-28), 'INTEGRAL mission concludes science operations' — [link](https://www.esa.int/Science_Exploration/Space_Science/Integral) *(verification: search-result-seen)*

#### IMG-034

**NASA Neil Gehrels Swift Observatory End of Science (Oct 20, 2026) & Re-entry (Nov 4, 2026)** — NASA / Penn State / U.S. Space Force · mission_event · 2026-11-04 · **catalogue-only**

After nearly 22 years tracking over 2,000 gamma-ray bursts and thousands of supernovae, NASA's Neil Gehrels Swift Observatory conducted its final science observation on October 20, 2026 after solar-driven orbital decay pulled it below 171 miles (275 km), preventing steady pointing. Following a failed commercial orbit-raising attempt earlier in 2026 (Katalyst Space), the U.S. Space Force confirmed Swift re-entered Earth's atmosphere on November 4, 2026 at 7:39 a.m. EST over North Sumatra, Indonesia.

- **Key data:** instrument: Swift BAT, XRT, UVOT (decommissioned & re-entered); final_science_date: 2026-10-20; reentry_date: 2026-11-04T12:39Z (7:39 a.m. EST); final_altitude_cutoff: <171 miles (275 km)
- **EMRF relevance:** Major post-2026-10-12 space-observatory loss; concludes a flagship 22-year GRB/transient facility.
- **Caveats:** Earlier search-returned NASA URL (nasa.gov/news-release/nasas-swift-observatory-re-entered-atmosphere/) returned 404 live and was omitted; exact re-entry facts confirmed from multiple science.nasa.gov search summaries (marked search-result-seen).
- **Data:** [Chandra & Swift Joint Legacy Gallery (Oct 8, 2026)](https://chandra.harvard.edu/photo/2026/swift/) — Public multiwavelength legacy showcase
- **Image:** [Chandra & Swift multiwavelength legacy image gallery (SMC, NGC 1097, NGC 4151, NGC 1365; Oct 8, 2026)](https://chandra.harvard.edu/photo/2026/swift/) — credit: NASA/CXC/SAO & NASA/Swift; NASA/CXC public domain / educational reuse guidelines
- **Citations:**
  - Chandra X-ray Center (2026-10-08), 'Chandra & Swift' (pre-end-of-mission joint release) — [link](https://chandra.harvard.edu/photo/2026/swift/) *(verification: page-fetched)*
  - NASA Science (2026-11-04), Neil Gehrels Swift Observatory final science & re-entry reports (via search index; direct release URL unconfirmed) — [link](https://science.nasa.gov/mission/swift/) *(verification: unverified)*

#### IMG-035

**Facility Continuity & Threats: Chandra FY2026 Budget Rescue (Jan 2026) & ESO Paranal INNA Threat (Mar 2025)** — U.S. Congress / NASA Chandra / ESO Paranal Observatory · mission_event · 2026-01-15 · **catalogue-only**

Two high-profile facility-preservation events shaped 2025–2026 astronomy planning: (1) On January 15, 2026, the U.S. Congress passed a bipartisan FY 2026 appropriations package (H.R. 6938) rejecting drastic proposed NASA Science/Chandra budget cuts and adding statutory report language protecting the Chandra X-ray Observatory from premature shutdown or reprogramming; (2) On March 17, 2025, ESO published a technical impact analysis (eso2506) warning that the proposed INNA industrial megaproject near Paranal Observatory, Chile would inflict severe light pollution, atmospheric turbulence, and vibration damage on the VLT and ELT.

- **Key data:** chandra_legislation: FY 2026 Appropriations (H.R. 6938), passed 2026-01-15; eso_paranal_release: eso2506 (2025-03-17) — INNA megaproject impact analysis; related_alma_ctao_updates: ESO signed ALMA correlator/processor upgrade contract (ann26005, Aug 24, 2026) and CTAO southern-site expansion (ann26010, Nov 19, 2026)
- **EMRF relevance:** Tracks major operational continuity and site-protection threats affecting flagship X-ray and optical/IR observatories used across EMRF's reference landscape.
- **Caveats:** Chandra FY2026 bill details confirmed via savechandra.org search summary (search-result-seen); ESO eso2506, ann26005, and ann26010 fetched live.
- **Data:** [ESO Press Release eso2506 (Paranal / INNA analysis)](https://www.eso.org/public/news/eso2506/) — Public technical press release
- **Data:** [ESO Announcement ann26005 (ALMA processor upgrade)](https://www.eso.org/public/announcements/ann26005/) — Public announcement
- **Data:** [ESO Announcement ann26010 (CTAO southern site)](https://www.eso.org/public/announcements/ann26010/) — Public announcement
- **Image:** [Paranal Observatory night sky threatened by planned INNA industrial complex (ESO eso2506 / potw2128a)](https://cdn.eso.org/images/screen/potw2128a.jpg) — credit: ESO; CC BY 4.0 (ESO standard license)
- **Citations:**
  - ESO (2025-03-17), 'New ESO analysis confirms severe damage from industrial complex planned near Paranal' (eso2506) — [link](https://www.eso.org/public/news/eso2506/) *(verification: page-fetched)*
  - ESO (2026-08-24), 'ALMA upgrade: ESO signs contract for advanced processor' (ann26005) — [link](https://www.eso.org/public/announcements/ann26005/) *(verification: page-fetched)*
  - ESO (2026-11-19), 'Two large gamma-ray telescopes to join CTAO's southern site' (ann26010) — [link](https://www.eso.org/public/announcements/ann26010/) *(verification: page-fetched)*

