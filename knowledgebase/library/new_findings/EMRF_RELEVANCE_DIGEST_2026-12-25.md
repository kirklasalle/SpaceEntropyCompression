# EMRF relevance digest — new findings (January 2025 – December 25, 2026)

**Compiled:** 2026-12-25 for Kirk LaSalle (Principal Investigator).
**Companion files:**
- Full human-readable catalogue: [`NEW_FINDINGS_CATALOG_2026-12-25.md`](NEW_FINDINGS_CATALOG_2026-12-25.md) (256 entries across 8 domains; 50 image-bearing entries; dedicated Exoplanets Snapshot and Images Index)
- Machine-readable twin: [`new_findings_catalog_2026-12-25.json`](new_findings_catalog_2026-12-25.json) (sealed values removed)
- Blinded Candidate B outcomes: [`SEALED_candidate_b_outcome_values_2026-12-25.md`](SEALED_candidate_b_outcome_values_2026-12-25.md) (26 entries)

> [!IMPORTANT]
> **Evidence disclaimer:** Nothing in this digest or catalogue confirms or refutes Candidate A or Candidate B.
> Every item is literature, data-release, or observatory provenance that *may* inform a future EMRF gate,
> baseline, or preregistered test. Existing frozen protocols, results, and `knowledgebase/library/data_catalog.json`
> were **not** modified.

> [!WARNING]
> **Candidate B blinding:** No unsealed numerical LHC Higgs coupling, signal-strength, width, mixing, or
> heavy-scalar limit appears in this digest. Freeze any new Candidate B preregistration by SHA-256 **before**
> opening [`SEALED_candidate_b_outcome_values_2026-12-25.md`](SEALED_candidate_b_outcome_values_2026-12-25.md).

---

## 1. Headline snapshot: why the sky feels much bigger

- **Exoplanets (`EXO-001`):** Live NASA Exoplanet Archive TAP query on `2026-12-25` confirms **6,488 exoplanets**
  (`ps` `default_flag=1` and `pscomppars`), up sharply with **246 discovered in 2025** and **399 in 2026**
  (versus 260 in 2024). TESS leads 2025–2026 (421 planets; >1,000 lifetime), followed by KMTNet (45),
  La Silla (26), and **ESA Gaia (15)**.
- **Gaia DR4 ([GAIA-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-001)):** Released **2026-12-02** — 66 months, ~400 TB,
  ~2.8B sources, ~130B epoch astrometry records, **32.24M non-single-star solutions** (~40× DR3), and
  ~9,600 exoplanet candidates (~8,200 astrometric; [EXO-004](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-004)).
- **Gravitational waves ([GW-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-001)–[GW-017](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-017)):**
  GWOSC now hosts **GWTC-4.0, GWTC-4.1, GWTC-5.0, and GWTC-6.0 (O4c, Dec 14–15, 2026)** — **490 unvetoed confident events**
  cumulatively, including `GW250114` (Hawking area-law & Kerr spectroscopy tests).
- **Wide-field & IR surveys:** **Rubin First Look** (Jun 2025) & **full DP2** (Dec 15, 2026), **Euclid Q1** (Mar 2025) &
  **DR1-Foundation** (Nov 12, 2026; ~1,900 deg², >900M galaxies, 15,072 strong lenses), **SPHEREx DR1** (Nov 2026),
  and **Nancy Grace Roman Space Telescope** launch (Aug 30, 2026) & first light (Dec 7, 2026).
- **Particle physics:** **LHC Run 3 ended late June 2026** (LS3 underway; HL-LHC Jun 2030); **2026 ESPP Update**
  selected **FCC-ee** as preferred flagship; new full Run 2 and Run 2+3 Higgs/heavy-scalar papers (several with
  HEPData IDs and interference/width scans) are catalogued blinded for Candidate B.

---

## 2. Direct help for Candidate A (mapped to open EMRF gates & blockers)

### 2.1 Option-3 full-density 3-D baryonic source blockers

EMRF Option 3 (`candidate_a_option3_reconstruction_protocol.json`, fit currently **blocked**) has four concrete
source blockers from the November 4–5 audits. Here is how new releases map directly onto each:

| Option-3 blocker | Current EMRF failure | Directly relevant catalogue entries | What they supply / caveats |
|---|---|---|---|
| **(a) Complete stellar + HI + H2 profiles overlapping 11 Leroy/SPARC galaxies** | 0/11 complete; 265 missing H2 rows, 13 missing HI rows; `NGC 7793` excluded (no CO) | [GAL-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-001) MHONGOOSE radial profiles; [GAL-002](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-002) FEASTS+MHONGOOSE; [GAL-004](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-004) Metal-THINGS `alpha_CO(r)`; [GAL-005](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-005) PHANGS 17-galaxy mass models | Verified overlaps across the 11 SPARC/Leroy galaxies: `NGC 2841, 3198, 3521, 5055, 7331` in FEASTS+MHONGOOSE; `NGC 7793` in MHONGOOSE radial profiles; `NGC 2403, 2976` in Metal-THINGS (`alpha_CO(r)` at 250–550 pc); `NGC 3521` in PHANGS mass models. None supply all 11 complete at once; `NGC 6946` and `IC 2574` remain unconfirmed in 2025–2026 deep HI releases. |
| **(b) Outer-tail HI extent with finite decaying tails** | 11/20 galaxy/envelope cases failed `outer_exponential_tails` (nonnegative outer log-slope) | [GAL-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-001) MHONGOOSE (down to few × 10¹⁷ cm⁻²); [GAL-002](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-002) FEASTS+MHONGOOSE (`log N_HI = 17.8`); [GAL-003](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-003) AWES/Apertif (568 HI RCs) | ~100× deeper than prior 21-cm maps. Critically, MHONGOOSE finds **no unambiguous sharp outer HI truncation** in stacked late-type profiles — empirical support for evaluating outer-support truncation rules (such as Draft Amendment 2) rather than unbounded positive-slope exponential extrapolation. |
| **(c) Bulge-disk decompositions yielding positive 3-D spherical bulge densities** | 8 galaxies failed Abel inversion (`IC2574, NGC2403, NGC2841, NGC2976, NGC3198, NGC3521, NGC5055, NGC6946`) | [GAL-007](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-007) MaNGA DynPop DR17 v2 (JAM v2 Feb 2026, Paper VII MGE) | No 2025–2026 catalogue specifically re-decomposes those 8 SPARC bulges with guaranteed-positive Abel inversions. However, MaNGA DynPop's Multi-Gaussian Expansion (MGE) pipeline delivers **strictly positive 3-D stellar densities** and circular velocities for >10,000 galaxies — a direct architectural alternative to raw Abel inversion alongside Draft Amendment 2's PAVA regularization. |
| **(d) Rotation-curve-independent vertical scale heights** | Frozen protocol relies on Bershady (2010) & Marasco (2017) MW gas thickness; Bacchini (2019) excluded (uses DM halos) | [GAL-006](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-006) NGC 4565 ALMA vertical CO (`79.1 ± 1.6 pc`, DM-free); [GAL-008](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-008) S4G 46 edge-on scale heights; [GAL-009](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-009) S4G 133 disk flattening (`c/a`); [GAL-005](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-005) PHANGS `H_gas(r)` | `GAL-006`, `GAL-008`, and `GAL-009` are **DM-halo-free** geometric priors on stellar flattening and CO scale height. `GAL-005` quantifies 30–40% `H_gas` sensitivity to 3× changes in `H_*`, **but** includes a fitted DM halo in the vertical potential so cannot be imported without noting circularity. |

*Additional SPARC caution:* `dasilva-sparc-correlated-noise-2026` (Domain 02, `arXiv:2612.25635`) analyzes correlated noise across the 153 SPARC galaxies — directly relevant to EMRF's caveat that SPARC profile widths lack calibrated correlated-error covariance. Note also that **BIG-SPARC** (~4,000 galaxies) is **not** confirmed publicly released as of 2026-12-25.

### 2.2 Gaia DR4, epoch astrometry & wide binaries

| EMRF asset / blocker | Directly relevant entries | Immediate opportunity & mandatory caveats |
|---|---|---|
| **`fit_astrometry.py`** (currently `synthetic_benchmark_not_real_epochs`) | [GAIA-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-001), [GAIA-002](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-002), [EXO-004](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-004), [EXO-005](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-005), [EXO-006](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-006) | Replace synthetic Kepler epochs with **real Gaia DR4 along-scan epoch astrometry** (129.6B epoch records, 62 TB via DataLink) and benchmark against `Gaia-14 AB b`, `PDS 70 e`, `Gaia-4 b`, `Gaia-5 b` (150,059 astrometric orbital solutions). |
| **Gaia wide binaries** (holds Chae DR3 Zenodo `8270396`; blocker: selection/contamination & justified likelihood) | [GAIA-005](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-005) (32.24M NSS solutions, ~940k triples/quadruples, 10.49M optical pairs); [GAIA-014](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-014)–[GAIA-020](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-020) | **No DR4-data wide-binary gravity-test paper exists yet** (23 days post-release). Pre-DR4 2025–2026 analyses remain fiercely split: [GAIA-019](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-019) & [GAIA-020](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-020) show full-median estimators manufacture `gamma = 1.08–1.13` from 20–30% residual triples and propose a **pre-registered DR4 protocol** (`sigma_stat(gamma) < 0.005`), contrasted with [GAIA-015](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-015), [GAIA-017](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-017), [GAIA-018](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-018). |
| **Mandatory DR4 hygiene** | [GAIA-012](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-012) | Must handle `tentative_parallax_bias` (minus sign), ~3M NSS binaries missing parallax/PM in `gaia_source` (recoverable via join), 118,920 duplicate pairs <120 mas, erroneous `has_epoch_rv = true` on 296.5M faint stars, and downgraded `Gaia-BHOI-027`. |
| **Milky Way rotation curve & Solar System MOND/EFE cross-checks** | [GAIA-025](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-025) (1,893 DR4 Cepheids: flat out to 22 kpc, `222.5 +4.8/-5.1 km/s`); [EXO-030](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-030) (Cassini/DE440 quadrupole `Q_2` 40% tighter, `<= 2%` 95% CL MW MOND boost at Sun) | Directly informs low-acceleration gravity consistency checks alongside wide binaries; `EXO-030` reports 3–15σ tension with galaxy rotation-curve MOND extrapolations. |

### 2.3 Other direct-help items for Candidate A regimes

- **Bullet Cluster (`NOT TESTED` -> real-data ready):** [IMG-009](NEW_FINDINGS_CATALOG_2026-12-25.md#img-009) & [HIZ-001](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-001) deliver JWST GO-4598 + Chandra imaging and 146 strong-lensing constraints (`ICL–mass` offset `19.80 ± 12.46 kpc`). **Caveat:** Zenodo `15208501` contains only `SL_multiple_image_catalog.txt`, *not* the 2D convergence FITS map; raw JWST imaging is on MAST (`10.17909/8zea-jv19`). Pair with [HIZ-004](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-004) (`JEWELS`, public JWST weak-lensing Kaiser-Squires pipeline on 7 clusters).
- **SLACS lensing:** [HIZ-006](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-006) — **Euclid DR1-Foundation ECLIPSE** strong-lens catalogue (**15,072 high-confidence candidates** with `PyAutoLens` models & deflector stellar masses on Zenodo `10.5281/zenodo.19654904`, ~255 MB core).
- **High-redshift disks:** [HIZ-015](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-015) (272 Hα emitters at `z ~ 3.9–6.5`, forward-modeled with `geko`) & [HIZ-016](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-016) (163 galaxies at `z ~ 4–6`, median `f_gas = 0.77`, `f_DM(r < r_e) = 0.73`).

---

## 3. Direct help for Candidate B (metadata only — blinded)

EMRF Candidate B's restricted Higgs-portal model already uses ATLAS Run-2 `kappa_V/kappa_F` + global-`mu` likelihood and CMS-HIG-24-002 heavy-scalar limit tables (STXS closed as redundant with global-`mu`). Its open next gates are **interference, loop widths, and a qualified resonance statistical model (likelihood)** — each needing a new SHA-256-frozen preregistration **before** opening the sealed file.

| Candidate B next gate | Priority catalogue entries (blinded metadata only) | Data-product / HEPData note |
|---|---|---|
| **Interference & broad/narrow resonance likelihoods** | [PART-014](NEW_FINDINGS_CATALOG_2026-12-25.md#part-014) CMS-HIG-24-002 **published** (`JHEP 10 (2026) 006`, `X -> ZZ -> 4l`, 130 GeV–3 TeV, narrow+broad widths + `H(125)`/continuum interference); [PART-021](NEW_FINDINGS_CATALOG_2026-12-25.md#part-021) CMS heavy scalar/pseudoscalar `-> ttbar` (2D mass-width interference scan 0.5–25%) | `PART-014` HEPData `ins3161000` (`10.17182/hepdata.172455`); `PART-021` HEPData `ins2942928`. **Note:** `hepdata.net` blocked automated inspection (`HTTP 403`); manually check archive contents for `pyhf` JSON workspaces vs. limit tables before preregistering! |
| **Updated Higgs couplings, off-shell widths & loop-induced decays** | [PART-001](NEW_FINDINGS_CATALOG_2026-12-25.md#part-001) ATLAS full Run 2 combo (`arXiv:2608.07332`, supersedes Nature 2022 combo used so far!); [PART-007](NEW_FINDINGS_CATALOG_2026-12-25.md#part-007) CMS off-shell `ZZ+WW` width & compositeness (Dec 2026, relaxes SM-like ggF loop assumption; HEPData `ins3183548`); [PART-008](NEW_FINDINGS_CATALOG_2026-12-25.md#part-008) ATLAS full Run 2+3 `H -> mu+mu-` (Dec 7, 2026, 447 fb⁻¹); [PART-009](NEW_FINDINGS_CATALOG_2026-12-25.md#part-009) & [PART-010](NEW_FINDINGS_CATALOG_2026-12-25.md#part-010) `H -> Z gamma` | `PART-001` has no HEPData posted yet; `PART-004` (`10.17182/hepdata.156805` references `likelihood` in DataCite metadata), `PART-005`, `PART-006`, `PART-007` cover off-shell width in `ZZ` and `WW`. |
| **Heavy scalar cascade / `SH` / `YH` / `VV` / `tautau` searches** | [PART-011](NEW_FINDINGS_CATALOG_2026-12-25.md#part-011) ATLAS+CMS Run 2 `HH` combo (HEPData `ins3124422`); [PART-015](NEW_FINDINGS_CATALOG_2026-12-25.md#part-015)–[PART-020](NEW_FINDINGS_CATALOG_2026-12-25.md#part-020) (`bb4q`, `bbZZ`, `bbtautau` spin-0 `X->ZZ` to 5 TeV, `SH->bbWW`, `SH/YH->bbgg`, `YH->bbbb`); [PART-022](NEW_FINDINGS_CATALOG_2026-12-25.md#part-022) ATLAS heavy `H->tautau` (192 fb⁻¹, Dec 2026) | Key HEPData IDs verified via INSPIRE/DataCite: `ins3177277` (`PART-017`), `ins3065780` (CMS `HH`), `ins3124422` (`PART-011`). |
| **Portal mixing, hidden sector, dark matter & short-range gravity** | [PART-013](NEW_FINDINGS_CATALOG_2026-12-25.md#part-013) ATLAS Run 3 `H -> gamma + dark photon`; [PART-023](NEW_FINDINGS_CATALOG_2026-12-25.md#part-023) dark-scalar Higgs-portal LLP reinterpretation; [PART-033](NEW_FINDINGS_CATALOG_2026-12-25.md#part-033) ISL review & NS-cooling scalar fifth-force bound; [PART-028](NEW_FINDINGS_CATALOG_2026-12-25.md#part-028) & [PART-029](NEW_FINDINGS_CATALOG_2026-12-25.md#part-029) LZ 4.2 t-yr & 248 keV extended recoil event | No new pure `H -> invisible` Run 2+3 combo, ALPHA-g, post-2022 MICROSCOPE, or new Eöt-Wash data papers were found in 2025–2026. |

*Strategic context (non-blinded):* [PART-026](NEW_FINDINGS_CATALOG_2026-12-25.md#part-026) records LHC Run 3 ending late June 2026 (HL-LHC scheduled June 2030), and [PART-027](NEW_FINDINGS_CATALOG_2026-12-25.md#part-027) logs the May 22, 2026 ESPP Update selecting **FCC-ee** as preferred next flagship.

---

## 4. Regime baseline upgrades (ten regimes + three horizons)

| EMRF regime / horizon | Current EMRF status | Key 2025–2026 upgrade entries | What changes |
|---|---|---|---|
| **Sgr A* S-stars** | Missing joint likelihood & C mapping | Domain 03 (`S301`, `arXiv:2607.12664` + `2607.24931`) | New 8.7-yr, `e = 0.9825` spin-sensitive S-star around Sgr A*. |
| **Solar System** | Analytic high-acc check only | [EXO-030](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-030), [EXO-031](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-031), [EXO-032](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-032), [EXO-029](NEW_FINDINGS_CATALOG_2026-12-25.md#exo-029) | Tighter Cassini/DE440 quadrupole `Q_2`, EPM21/INPOP21/DE430 LLR EP test, NGLR-1 mm-class LLR, BepiColombo Mercury orbit insertion. |
| **SPARC rotation curves** | 153 galaxies, conditional profiles | [GAL-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-001)–[GAL-009](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-009) + `arXiv:2612.25635` | 3-D source inputs, `alpha_CO(r)`, outer HI depths, MGE alternative, correlated-noise caution. |
| **SLACS lensing** | Standard GR baseline utilities | [HIZ-006](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-006), [HIZ-008](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-008), [HIZ-011](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-011) | 15,072 Euclid DR1-Foundation lenses (`PyAutoLens` models), >30k LaStBeRu compilation, 3% TDCOSMO 2026 `H0`. |
| **Bullet Cluster** | `NOT TESTED` (synthetic only) | [HIZ-001](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-001), [IMG-009](NEW_FINDINGS_CATALOG_2026-12-25.md#img-009), [HIZ-004](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-004) | Real JWST GO-4598 + Chandra mass/gas data (raw imaging on MAST; SL catalog on Zenodo; full 2D FITS map not yet posted). |
| **High-redshift disks** | Sample & prediction missing | [HIZ-015](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-015), [HIZ-016](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-016) | 272 + 163 `z ~ 4–6.5` JWST kinematic samples with `f_gas` and `f_DM(r < r_e)`. |
| **GW170817 / GW speed** | Published bound only | [GW-014](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-014), [GW-015](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-015), [GW-017](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-017), [GW-018](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-018) | GWTC-4/5/6 TGR (`m_g <= 1.92e-23 eV/c^2`, modified propagation assuming luminal `c_T = c`), lagging-sirens host-less method. No new direct BNS+GRB `c_GW` event in O4. |
| **Gaia wide binaries** | Chae DR3 Zenodo `8270396` | [GAIA-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-001), [GAIA-005](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-005), [GAIA-012](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-012), [GAIA-014](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-014)–[GAIA-020](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-020) | DR4 32.24M NSS + 10.49M optical pairs + pre-registered DR4 estimator protocol (`sigma_stat < 0.005`). |
| **Late-time expansion** | Pantheon+, DESI DR1/DR2-sum, DES-SN5YR | [COS-002](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-002), [COS-004](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-004), [COS-007](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-007), [COS-009](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-009), [COS-010](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-010), [COS-023](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-023), [COS-024](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-024), [COS-028](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-028) | DES-Dovekie drop-in recalibration (`w0-wa` 4.2σ -> 3.2σ), Union3/UNITY1.5 public repos, DESI DR2 PRD + LRG bispectrum, KiDS-Legacy & DES Y6 3x2pt. |
| **CMB** | `Planck 2018` planned | [COS-012](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-012)–[COS-016](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-016) | `CMB_SPA` triad: ACT DR6 + SPT-3G D1 (`TT/TE/EE` + lensing) + Planck PR4/NPIPE (`CamSpec-NPIPE-lite`, `HiLLiPoP`). |
| **Quantum matter** | Input-mass normalization only | [PART-031](NEW_FINDINGS_CATALOG_2026-12-25.md#part-031), [PART-032](NEW_FINDINGS_CATALOG_2026-12-25.md#part-032), [PART-034](NEW_FINDINGS_CATALOG_2026-12-25.md#part-034) | Muon `g-2` final 127 ppb, KATRIN `< 0.45 eV`, 2026 quantum/space WEP tests, CODATA 2022 RMP (2026 adjustment cutoff 2026-12-31). |
| **Black-hole entropy** | Assumed `A/4` coefficient | [GW-008](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-008), [GW-009](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-009) | `GW250114` (SNR ~80) tests **classical** Hawking area theorem (`Delta A >= 0`), Kerr `(2,2,0)` + overtone, horizon signatures, and BH tidal Love number (`< 34.8`). Does **not** test the Bekenstein–Hawking `1/4` coefficient. |
| **Cosmic dawn** | Prescribed collapse time | [HIZ-018](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-018), [HIZ-019](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-019), [HIZ-020](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-020) | `MoM-z14` (`z_spec = 14.44 ± 0.02`), four-year `z > 10` UVLF meta-analysis, 1,365 JADES bright-end galaxies. |

---

## 5. Recommended next acquisition & preregistration queue

1. **Candidate A Option 3 (highest-leverage immediate decision):**
   - Review & decide on Draft Amendment 2 (PAVA bulge regularization + outer-support truncation), informed by [GAL-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-001) (no sharp HI edges) and [GAL-007](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-007) (MGE positive 3-D density architecture).
   - Queue for `data_catalog.json` qualification/pinning: [GAL-004](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-004) (`NGC 2403, 2976` `alpha_CO(r)`), [GAL-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-001)/[GAL-002](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-002) (7+ SPARC overlaps in deep HI), and [GAL-006](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-006)/[GAL-008](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-008)/[GAL-009](NEW_FINDINGS_CATALOG_2026-12-25.md#gal-009) (DM-free vertical priors).
2. **Candidate A — Gaia DR4 upgrade:**
   - Pin a small epoch-astrometry benchmark subset (`Gaia-14 AB b`, `PDS 70 e`) to replace synthetic epochs in `fit_astrometry.py`.
   - Freeze a **new DR4 wide-binary preregistration** incorporating [GAIA-012](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-012) known-issue filters, [GAIA-005](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-005) NSS/optical-pair cuts, and the [GAIA-020](NEW_FINDINGS_CATALOG_2026-12-25.md#gaia-020) mixture likelihood *before* querying DR4 wide binaries.
3. **Candidate B (strictly before unsealing):**
   - Manually inspect HEPData records in a browser (`ins3161000`, `ins3183548`, `ins2942928`, `ins3124422`, `ins3177277`, `hepdata.156805`) to verify whether full `pyhf` JSON / HistFactory likelihood workspaces exist — **without** reading result plots/tables.
   - Freeze a new SHA-256 preregistration for interference + off-shell/loop widths + resonance likelihood **before** opening [`SEALED_candidate_b_outcome_values_2026-12-25.md`](SEALED_candidate_b_outcome_values_2026-12-25.md).
4. **Regime baselines (easy high-value pins):**
   - Replace/supplement `DES-SN5YR` with **DES-Dovekie** ([COS-007](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-007)); promote **Union3** ([COS-009](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-009)) and **GWTC-6.0** ([GW-001](NEW_FINDINGS_CATALOG_2026-12-25.md#gw-001)) from `planned` to `existing_holding`; adopt `CMB_SPA` (`ACT DR6` + `SPT-3G D1` + `Planck PR4`, [COS-012](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-012)–[COS-016](NEW_FINDINGS_CATALOG_2026-12-25.md#cos-016)) alongside `Planck 2018`.
   - Pin **Euclid DR1-Foundation ECLIPSE** Zenodo `19654904` ([HIZ-006](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-006)) and **Bullet Cluster** Zenodo `15208501` + MAST `10.17909/8zea-jv19` ([HIZ-001](NEW_FINDINGS_CATALOG_2026-12-25.md#hiz-001)).
