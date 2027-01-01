# Emergent Matter Research Framework

EMRF is scientific research software for reproducible gravitational and
astrophysical analyses, durable observational-data management, typed Python,
CLI and REST interfaces, and evidence-qualified scientific memory.

!!! warning "Research status"
    Passing software tests does not establish physical truth. EMRF contains
    standard baselines, observational re-analyses, synthetic validation, and
    hypotheses. Every result must retain its evidence class and limitations.

## Choose your path

- **New researcher:** complete [the first SPARC result](tutorials/first-sparc-result.md).
- **Operator:** follow [installation](how-to/install.md), [API](how-to/api.md),
  and [support](how-to/support.md) procedures.
- **Developer:** read [architecture](explanation/architecture.md), then
  [contributing](development/contributing.md) and the
  [extension tutorial](development/extensions.md).
- **Reviewer:** start with [evidence classes](explanation/evidence.md) and
  [physics scope](explanation/physics.md).

## Supported surfaces

The typed `EMRFClient` application layer is authoritative. The `emrf` CLI,
Flask REST v1 compatibility API, and FastAPI REST v2 call that layer.
REST v1 remains stable for existing clients; new functionality targets v2.

Current supported Python versions are `3.10.1+` and `3.12` (`3.12` recommended;
CPython `3.10.0` triggers a `bpo-45662` warning in `emrf doctor`). JavaFX
compatibility is certified on Java 17 and exercised on JDK 25.

## December 2026 research & tooling status

As of December 31, 2026, EMRF operates as **four strictly separated
[research sections (I–IV)](explanation/research-sections.md)**, registers
**82 CLI commands** (documented in the [CLI reference](reference/cli.md) and
[REST v2 reference](reference/api-v2.md)), tracks **34 observational datasets**
(`21 existing_holding`, `13 planned`) in the content-addressed data library,
maintains a **124-node / 148-edge** evidence-qualified knowledge graph, and
passes **716+ non-golden software tests**. Neither Candidate A nor Candidate B
is empirically confirmed (`candidate_confirmed: false`):

- **Candidate A:** Option 2 (`153` SPARC galaxies) and fixed-power-law 3-D Option 3
  (`10` primary + `6` CO Leroy/SPARC galaxies under Amendments 1–3 on CUDA `float64`)
  are quantitatively **rejected**, and the 146-image JWST Bullet Cluster strong-lensing
  centroid comparison rejects local 85:15 baryon (`ΔBIC = +4,230.1`) and pure X-ray
  gas (`+4,671.2`) centroids relative to collisionless BCG peaks. Live ESA Gaia DR4
  wide-binary reanalysis vetoes `6,826` (`35.7%`) NSS inner multiples (`γ_low = 1.0982 ± 0.0211`),
  with `59.3%` of the post-NSS boost explained by `P > 20 yr` hierarchical triples
  at `f_star = 0.125` (`4.20σ` tension for smooth unscreened EFE vs. 2026 Cassini/DE440).
- **Candidate B:** Restricted `S^1` Higgs-portal evaluations across `v1` (ATLAS contour
  & global-`mu`), `v2-A-box` (exact 6-flavor `gg -> ZZ` quark-box continuum), live
  5-archive `v2-B` external HEPData profile likelihoods (`ins3124422` `HH` `κ_lo = 0.86712`
  across `12/12` points, `ins3183548` `0.80076`, `156805` `0.68886`, `ins2942928`
  `H -> ttbar` `357.00 / 374.95 GeV` at `(1000, 300)`), and blinded `v3` resonant
  `X -> HH / HY` cascade readiness yield 95% CL upper bounds on `μ4`, never confirmation.
- **Frontier 1 cosmology (agnostic of A and B):**
  [Frontier 1 `v1`](explanation/frontier1-cosmology.md) (`emrf run evaluate-frontier1-champagne`,
  `candidate_a_b_agnostic: true`) evaluates Timescape (`M2`), generalized
  horizon-entropy equipartition (`M3A`, `M3A_zero_const`), and Madau–Dickinson SFRD
  matter-to-dark-energy conversion (`M3B`) against full-covariance `DESI DR2 + Pantheon+`
  (`N = 1,603`) plus zero-shot `DES-Dovekie` and `Union3` holdouts. `M2` (`ΔBIC = +75.021`)
  and `M3A_zero_const` (`+245.084`) are falsified; `M3A` (`+4.441`) and `M3B` (`+4.350`,
  zero primordial $\Lambda$) achieve `competitive_parity`. Stage 2 (`v2`,
  `emrf run evaluate-frontier1-v2-stage2`, adding `Planck PR4` CMB) falsifies `M3B`
  (`+13.115`), snaps `M3A` to $\delta = 1.00047$ (`+5.135`), gives `competitive_parity`
  for zero-$\Lambda$ bulk-viscous `M4` ($\alpha = -0.4966$, `+5.738`, improves both
  holdouts), and selects `DE -> DM` in `M5` ($\beta_{\text{ex}} = +0.02635$, `+6.180`).
  Stage 3 (`v3`, `emrf run evaluate-frontier1-v3-stage3`, linear growth & $P(k)$)
  falsifies adiabatic viscous `M4a` (`R_P(0.10) = 0.0049`, `c_eff^2 <= 1.0e-6` bound)
  and `M5` (`+12.451`), puts causal silent `M4b` in tension (`+4.843`), and leaves
  `M3A` surviving (`+0.173`/`+2.887`) at $\delta = 1.00047$. Stage 4 (`v4`,
  `emrf run evaluate-frontier1-v4-fdm`, ultra-light wave / `FDM` multi-scale test
  & Bianconi `GfE` audit) quantifies the pure-FDM Catch-22 (`0/23` masses satisfy
  both dwarf cores and Lyman-$\alpha$/UFD bounds; LSS allows `f_psi <= 0.01–0.10`
  below $10^{-26}\text{ eV}$) and logs `GfE` honestly as
  `deferred_theoretical_closure_not_fabricated`.
