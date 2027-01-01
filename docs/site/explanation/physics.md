# Physics scope

EMRF studies whether specified geometric and thermodynamic descriptions can
provide useful, falsifiable mappings across gravitational regimes.

The recorded phenomenological mapping is:

```text
M(X,t) = k [C(X,t) / C0]^alpha
```

Its physical meaning depends on explicit definitions of `C`, `M`, units,
observers, dynamics, and validity conditions. Reproducing a standard identity
inside general relativity is a consistency result, not a new derivation of
matter or the full Einstein dynamics.

Entropy is a thermodynamic state variable, not an extra spatial coordinate.
Two candidate programs run concurrently. Candidate A re-describes existing
geometry and energy organization inside general relativity; Candidate B adds a
separately budgeted exchange sector, tested so far as a restricted
extra-dimension Higgs portal. Both remain research programs, not confirmed replacements for general relativity
or dark matter (`candidate_confirmed: false` across all artifacts):

- **Candidate A (within GR):** Kirk authorized testing all three `C_m` options.
  Option 1 passes conditional GR algebra checks (`81` checks, not empirical support).
  Option 2 (`M = observed baryons, alpha = 1`) is **rejected** across `153` SPARC
  galaxies, and the fixed power-law 3-D Option-3 operationalization under Amendments
  1–3 is **rejected** across `10` primary (`ΔQ_cons = 263.5–307.8` vs `45.31`) and
  `6` CO (`254.7–345.8` vs `32.91`) Leroy/SPARC galaxies. Separately, the 146-image
  JWST Bullet Cluster strong-lensing test rejects local 85:15 baryon (`ΔBIC = +4,230.1`)
  and pure X-ray gas (`+4,671.2`) centroids relative to collisionless BCG peaks, while
  live ESA Gaia DR4 wide-binary reanalysis vetoes `6,826` (`35.7%`) NSS inner multiples
  and shows `59.3%` of the post-NSS boost explained by `P > 20 yr` triples at
  `f_star = 0.125` (`4.20σ` tension for smooth unscreened EFE vs. 2026 Cassini/DE440).
- **Candidate B (extra-dimensional exchange):** Tested on the restricted `S^1`
  Kaluza–Klein Higgs portal across `v1` (ATLAS contour & global-`mu`), `v2-A-box`
  (exact 6-flavor Passarino–Veltman `gg -> ZZ` quark-box continuum), live 5-archive
  `v2-B` external HEPData profile likelihoods (`ins3124422` `HH` `κ_lo = 0.86712`
  across `12/12` points, `ins3183548` `0.80076`, `156805` `0.68886`, `ins2942928`
  `H -> ttbar` `357.00 / 374.95 GeV` at `(1000, 300)`), and blinded `v3` resonant
  `X -> HH / HY` cascade readiness. Because `mu4 = 0` reduces identically to the
  Standard Model, all collider tests set upper bounds on `mu4` and never confirm B.

## Candidate-A/B-agnostic cosmological Frontier 1 (`v1`)

Independent of both Candidate A and Candidate B (`candidate_a_b_agnostic: true`,
`candidate_confirmed: false`), [Frontier 1 cosmology](frontier1-cosmology.md)
evaluates void-vs-wall Timescape clock dressing (`M2`), generalized
Tsallis/Padmanabhan horizon-entropy equipartition (`M3A`, `M3A_zero_const`), and
Madau–Dickinson SFRD matter-to-dark-energy conversion (`M3B`) against
full-covariance `DESI DR2 BAO` + `Pantheon+` (`N = 1,603`) with zero-shot
holdouts on `DES-Dovekie` (`1,820`) and `Union3` (`22`). `M2` (`ΔBIC = +75.021`,
`+5.79σ` `D_H/r_d` pull at $z = 0.934$) and `M3A_zero_const` (`+245.084`) are
falsified; `M3A` (`+4.441`, improves both holdouts) and `M3B` (`+4.350`, zero
primordial $\Lambda$) reach `competitive_parity` for Stage 2 testing.
In Stage 2 (`v2`, adding the `Planck PR4` early-$\Lambda\text{CDM}$ CMB anchor
with `CAMB 1.6.0`-calibrated $r_*, r_d$), `M3B` (`DM -> DE`) is **falsified**
(`ΔBIC = +13.115`), `M3A` snaps to $\delta = 1.00047$ (`+5.135`, `H0 = 69.12`),
zero-$\Lambda$ bulk-viscous `M4` ($\alpha = -0.4966$, $\dot{S} > 0$) achieves
`competitive_parity` (`+5.738`, improves both holdouts), and sign-free `M5`
selects `DE -> DM` ($\beta_{\text{ex}} = +0.02635$, `+6.180`).
In Stage 3 (`v3`, linear perturbations, $f\sigma_8$, $S_8$, `ACT DR6` void lensing,
and small-scale clustering with `CAMB 1.6.0` parity `0.35%`), adiabatic viscous `M4a`
(`R_P(0.10) = 0.0049`, `Δχ² = +11,529.2`) and `DE -> DM` exchange `M5` (`+12.451`)
are **falsified** (`c_eff^2 <= 1.0e-6` required for `M4`); causal silent `M4b`
is in tension (`+4.843`); and `M3A` survives (`+0.173` / `+2.887`) at $\delta = 1.00047$.
In Stage 4 (`v4`, ultra-light wave / `FDM` multi-scale test & Bianconi `GfE` audit),
pure FDM clears the Stage 3 LSS bound for $m_\psi \ge 3.16\times 10^{-26}\text{ eV}$
($c_s^2 = 4.77\times 10^{-18}$ at $10^{-22}\text{ eV}$), **but** fails the pure-FDM
Catch-22 (`0 / 23` masses solve both `0.5–2.0 kpc` dwarf cores and Lyman-$\alpha$/UFD
bounds), while mixed wave fractions remain constrained (`f_psi <= 0.01–0.10` below
$10^{-26}\text{ eV}$). Bianconi `GfE` (`2408.14391`, `2510.22545`, `2610.34496`) is
logged as `deferred_theoretical_closure_not_fabricated`. See
[research sections (I–IV)](research-sections.md).
