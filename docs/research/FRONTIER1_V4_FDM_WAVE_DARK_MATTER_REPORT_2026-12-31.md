# EMRF Frontier 1 `v4` (Stage 4): Ultra-Light Wave / Fuzzy Dark Matter (`FDM`) Multi-Scale Test & Bianconi *Gravity from Entropy* (`GfE`) Readiness Audit

- **Date:** December 31, 2026
- **Principal Investigator:** Kirk LaSalle
- **Research Section:** **Section III — Agnostic Cosmology Testbed (Frontier 1)** (see [EMRF Sectioned Research Charter](../EMRF_SECTIONED_RESEARCH_CHARTER.md))
- **Epistemic Status:** `candidate_a_b_agnostic: true` | `candidate_confirmed: false` | `blinded_at_freeze: false`
- **Evidence Class:** `preregistered_non_blind_archival_fdm_multiscale_cosmology_and_gfe_readiness_audit_agnostic_of_candidates_a_and_b`

> **Strict Independence Notice:** Frontier 1 `v4` tests standard wave-like ultra-light scalar dark matter (`FDM` / `ULA`) phenomenology and audits theoretical readiness of Ginestra Bianconi's *Gravity from Entropy* (`GfE` / $\Lambda\text{GfE}$) equations. No result here confirms or falsifies **Candidate A** (Section I) or **Candidate B** (Section II).

---

## 1. Plain-English Summary ("Why Did We Run Stage 4?")

In **Stage 3 (`v3`)**, we discovered a strict speed limit for any viscous or "wave-like" dark sector: on galaxy-cluster scales ($k = 0.10\, h/\text{Mpc}$), its effective sound speed squared must satisfy **`c_eff² ≤ 1.0 × 10⁻⁶` ($c_{\text{eff}} \le 0.001\, c$)**, or acoustic pressure erases `99.5%` of galaxy clustering.

Two genuinely open physics doors remained after Stage 3:

1. **Door 2 — Ultra-Light Wave / Fuzzy Dark Matter (`FDM`):** Unlike a constant-sound-speed fluid, a quantum wave field has a **scale-dependent quantum pressure** ($c_s^2 \propto k^2 / (4 m_\psi^2 a^2)$). It behaves like dead-cold particles on huge cosmic scales (potentially beating our Stage 3 limit!) while rippling like *"waves of sand"* on small dwarf-galaxy scales. We tested whether *any* single particle mass $m_\psi \in [10^{-28}, 10^{-18}]\text{ eV}$ can pass large-scale structure (`Stage 3`), the Lyman-$\alpha$ forest, ultra-faint dwarf heating, **and** still produce fluffy `0.5–2.0 kpc` dwarf-galaxy cores.
   - **Result — The FDM Catch-22 Confirmed Quantitatively (`n = 0` pure-FDM solutions):**
     - At the dwarf-core mass ($m_\psi = 10^{-22}\text{ eV}$), the large-scale sound speed is $c_s^2 = 4.77\times 10^{-18}$ (**12 orders of magnitude below** the Stage 3 ceiling!), giving zero LSS penalty (`Δχ² = 0.000`, `R_P(0.10) = 1.00000`) and a `1.60 kpc` soliton core.
     - **However**, Lyman-$\alpha$ forest clumpiness requires $m_\psi > 2.0\times 10^{-20}\text{ eV}$ (shrinking the core to **`0.008 kpc = 8 pc`**) and ultra-faint dwarf heating requires $m_\psi > 3.0\times 10^{-19}\text{ eV}$ (shrinking the core to **`0.00053 kpc = 0.53 pc`**). **Zero** of the `23` tested pure-FDM masses satisfy all constraints while solving the dwarf core-cusp scale.
     - In a **mixed dark-matter** sector (wave fraction $f_\psi$ + cold fraction $1 - f_\psi$), Stage 3 LSS permits **`f_psi ≤ 0.01`** for $m_\psi \le 3.16\times 10^{-27}\text{ eV}$ and **`f_psi ≤ 0.10`** at $m_\psi = 10^{-26}\text{ eV}$.
2. **Door 1 — Bianconi's *Gravity from Entropy* (`GfE` / $\Lambda\text{GfE}$):** We audited `arXiv:2408.14391`, `2510.22545`, and `2610.34496` honestly. Because their low-energy FRW solutions reduce to standard Friedmann cosmology with emergent $\Lambda$ while exact beyond-$\Lambda\text{CDM}$ $H(z)$ deviations require specifying the induced matter metric operator and coupling functions, we refuse to invent an ad-hoc proxy equation and record the status as **`deferred_theoretical_closure_not_fabricated`**.

---

## 2. Cryptographic Provenance & SHA-256 Ledger

| Artifact | Path | SHA-256 |
|---|---|---|
| **Frozen `v4` Preregistration** | [`frontier1_v4_fdm_wave_dark_matter.json`](../../research/preregistrations/frontier1_v4_fdm_wave_dark_matter.json) | `06a4515633df016c3e15365e9c0527c847ea5d88e274ddb6150f22114ccd4276` |
| **Evaluator (`emrf run evaluate-frontier1-v4-fdm`)** | [`evaluate_frontier1_v4_fdm.py`](../../tools/evaluate_frontier1_v4_fdm.py) | `a1f948c091a158fcef4f1e4e07f6195a5b4070c9dbcf06c4f356c31e311cd565` |
| **Pinned Stage 2 Background (`M0`)** | [`frontier1_v2_stage2_cmb_viscous_exchange_2026-12-31.json`](../../results/real_data_followup/frontier1_v2_stage2_cmb_viscous_exchange_2026-12-31.json) | `0e46d02d29d0d6a3326dacf67ecb3bb55a51efaba1e642c06cecf9b1cd5329c1` |
| **Pinned Stage 3 Perturbations** | [`frontier1_v3_stage3_perturbations_growth_2026-12-31.json`](../../results/real_data_followup/frontier1_v3_stage3_perturbations_growth_2026-12-31.json) | `fa3796b247543026b5f7961745777bb7012d133ae644ef2303aacae72db79ede` |
| **Live `v4` Result JSON (`4.06 s`)** | [`frontier1_v4_fdm_wave_dark_matter_2026-12-31.json`](../../results/real_data_followup/frontier1_v4_fdm_wave_dark_matter_2026-12-31.json) | `cccc5c32dd6364c1f5fe637a96b3a64d27e2200c158314724a09a8fe6e2951e6` |

Baseline frozen `M0_flat_lcdm` parameters from Stage 2: $H_0 = 68.280\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\omega_b = 0.02236$, $\omega_c = 0.11742$, $\Omega_{m0} = 0.30118$, $\sigma_8(0) = 0.8137$, $S_8 = 0.8153$, $\chi^2_{\text{growth}}(N=9) = 15.997$, Stage 3 ceiling $c_{\text{eff}}^2 \le 1.0\times 10^{-6}$.

---

## 3. Exact Mathematical Formulation & Synthetic Gates

For a coupled 3-fluid system (baryons `b`, cold DM fraction `1 - f_psi`, ultra-light wave DM fraction `f_psi`) integrated from $a_{\text{init}} = 0.01$ ($z = 99$) to $a = 1$ in $x = \ln a$:

- **Quantum-pressure sound speed squared** ([Hwang & Noh 2009](https://arxiv.org/abs/0902.4738); [Marsh 2016](https://arxiv.org/abs/1510.07633)):
  $$c_{s,\text{FDM}}^2(k, a) = \frac{\kappa^2}{1 + \kappa^2}, \qquad \kappa = \frac{\hbar c\, k_{\text{phys}}}{2 m_\psi a}$$
- **Comoving Jeans wavenumber** ([Hu, Barkana & Gruzinov 2000](https://arxiv.org/abs/astro-ph/0003365)):
  $$k_J(a) = (6 \Omega_m(a))^{1/4} a \frac{\sqrt{m_\psi \hbar H(a)}}{\hbar c}$$
- **Matter-equality initial transfer envelope** ([Hu, Barkana & Gruzinov 2000](https://arxiv.org/abs/astro-ph/0003365), Eqs. 8–9):
  $$|T_{\text{HBG}}(k; m_\psi)| = \frac{|\cos(x_J^3)|}{1 + x_J^8}, \qquad x_J = 1.61\, m_{22}^{1/18}\frac{k_{\text{phys}}}{9.0\, m_{22}^{1/2}\,\text{Mpc}^{-1}}$$
- **Dwarf soliton core radius** ([Schive et al. 2014](https://arxiv.org/abs/1407.7762)):
  $$r_c(m_\psi, M_h) = 1.6\,\text{kpc}\left(\frac{m_\psi}{10^{-22}\,\text{eV}}\right)^{-1}\left(\frac{M_h}{10^9\,M_\odot}\right)^{-1/3}$$

All **7 synthetic & analytic verification gates passed** (`verify_synthetic_v4()["all_passed"] == True`):
- Pure CDM limit ($f_\psi = 0$): `7.19e-11` relative error vs. Stage 3 `M0` (`< 1e-9`).
- Heavy-mass limit ($m_\psi = 10^{-10}\text{ eV}, f_\psi = 1$): `9.04e-12` relative error vs. `M0` (`< 1e-9`).
- Analytic Jeans wavenumber at $10^{-22}\text{ eV}$: `69.19 Mpc^-1` (in `[65, 75]`).
- Canonical power half-mode wavenumber ($T_{\text{HBG}}^2(k_{1/2}) = 0.5$) at $10^{-22}\text{ eV}$: `4.584 Mpc^-1` (`1.87%` vs. `4.5 Mpc^-1`).
- Exact `DOP853` ODE vs. cycle-averaged WKB branch continuity at $k = 3.05\, k_J(z=0)$: `R_P = 2.12e-4` (exact) vs. `1.55e-4` (WKB), both `< 1e-3`.
- Monotonicity of `R_P(0.10)` in both `m_psi` and cold fraction `(1 - f_psi)`: **True / True**.

---

## 4. Pure 100% FDM Multi-Scale Scan (`23` Masses)

| $m_\psi$ (eV) | $k_J(z=0)$ ($h$/Mpc) | $c_s^2(0.10, z=0)$ | $R_P(0.10)$ | $R_P(0.20)$ | $R_P(5.0)$ | $\sigma_8(0)$ | $\Delta\chi^2_{\text{Stage3}}$ | $r_c(10^9 M_\odot)$ (kpc) | LSS | Ly-$\alpha$ | UFD | Core | Verdict |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|:---:|---|
| `1.00e-28` | `0.101` | `4.77e-06` | `0.00041` | `0.00017` | `0.00015` | `0.0165` | `+12376.046` | `1.60e+06` | ✗ | ✗ | ✗ | ✗ | `falsified_stage3_lss` |
| `3.16e-28` | `0.180` | `4.77e-07` | `0.00365` | `0.00031` | `0.00015` | `0.0492` | `+11373.552` | `5.06e+05` | ✗ | ✗ | ✗ | ✗ | `falsified_stage3_lss` |
| `1.00e-27` | `0.320` | `4.77e-08` | `0.01985` | `0.00211` | `0.00015` | `0.1147` | `+9495.689` | `1.60e+05` | ✗ | ✗ | ✗ | ✗ | `falsified_stage3_lss` |
| `3.16e-27` | `0.570` | `4.77e-09` | `0.03629` | `0.01692` | `0.00015` | `0.1550` | `+8423.291` | `5.06e+04` | ✗ | ✗ | ✗ | ✗ | `falsified_stage3_lss` |
| `1.00e-26` | `1.013` | `4.77e-10` | `0.76168` | `0.03639` | `0.00015` | `0.7102` | `+192.048` | `1.60e+04` | ✗ | ✗ | ✗ | ✗ | `falsified_stage3_lss` |
| `3.16e-26` | `1.802` | `4.77e-11` | `0.99078` | `0.40873` | `0.00016` | `0.8099` | `-0.416` | `5.06e+03` | ✓ | ✗ | ✗ | ✗ | `passes_lss_falsified_lyman_alpha` |
| `1.00e-25` | `3.205` | `4.77e-12` | `0.99959` | `0.97117` | `0.00020` | `0.8135` | `-0.030` | `1.60e+03` | ✓ | ✗ | ✗ | ✗ | `passes_lss_falsified_lyman_alpha` |
| `1.00e-24` | `10.134` | `4.77e-14` | `1.00000` | `0.99994` | `0.00635` | `0.8137` | `0.000` | `1.60e+02` | ✓ | ✗ | ✗ | ✗ | `passes_lss_falsified_lyman_alpha` |
| `1.00e-23` | `32.045` | `4.77e-16` | `1.00000` | `1.00000` | `0.02565` | `0.8137` | `0.000` | `1.60e+01` | ✓ | ✗ | ✗ | ✗ | `passes_lss_falsified_lyman_alpha` |
| `1.00e-22` | `101.337` | `4.77e-18` | `1.00000` | `1.00000` | `0.92631` | `0.8137` | `0.000` | **`1.60`** | ✓ | ✗ | ✗ | **✓** | `passes_lss_falsified_lyman_alpha` |
| `3.16e-22` | `180.205` | `4.77e-19` | `1.00000` | `1.00000` | `0.99738` | `0.8137` | `0.000` | **`0.51`** | ✓ | ✗ | ✗ | **✓** | `passes_lss_falsified_lyman_alpha` |
| `1.00e-21` | `320.455` | `4.77e-20` | `1.00000` | `1.00000` | `0.99989` | `0.8137` | `0.000` | `0.16` | ✓ | ✗ | ✗ | ✗ | `passes_lss_falsified_lyman_alpha` |
| `2.00e-20` | `1433.118` | `1.19e-22` | `1.00000` | `1.00000` | `1.00000` | `0.8137` | `0.000` | `0.0080` | ✓ | **✓** | ✗ | ✗ | `passes_lss_and_lyman_alpha_tension_ufd` |
| `3.00e-19` | `5550.443` | `5.30e-25` | `1.00000` | `1.00000` | `1.00000` | `0.8137` | `0.000` | `0.00053` | ✓ | ✓ | **✓** | ✗ | `passes_all_bounds_cdm_like_no_dwarf_core` |
| `1.00e-18` | `10133.676` | `4.77e-26` | `1.00000` | `1.00000` | `1.00000` | `0.8137` | `0.000` | `0.00016` | ✓ | ✓ | ✓ | ✗ | `passes_all_bounds_cdm_like_no_dwarf_core` |

*(Full 23-mass table including intermediate half-dex points is stored in [`frontier1_v4_fdm_wave_dark_matter_2026-12-31.json`](../../results/real_data_followup/frontier1_v4_fdm_wave_dark_matter_2026-12-31.json).)*

**Summary Bounds:**
- **Stage 3 LSS lower bound (100% FDM, `k = 0.10 h/Mpc`):** $m_\psi \ge 3.16\times 10^{-26}\text{ eV}$ (`R_P(0.10) = 0.99078`, `Δχ² = -0.416`).
- **Lyman-$\alpha$ lower bound** ([Rogers & Peiris 2021](https://arxiv.org/abs/2007.12705)): $m_\psi > 2.0\times 10^{-20}\text{ eV}$ → $r_c(10^9 M_\odot) = 0.008\text{ kpc}$ (`8 pc`).
- **UFD dynamical heating lower bound** ([Dalal & Kravtsov 2022](https://arxiv.org/abs/2203.05750); [May, Dalal & Kravtsov 2025](https://arxiv.org/abs/2509.02781)): $m_\psi > 3.0\times 10^{-19}\text{ eV}$ → $r_c(10^9 M_\odot) = 0.00053\text{ kpc}$ (`0.53 pc`).
- **Pure-FDM Catch-22:** `0 / 23` masses satisfy both the dwarf-core window (`0.5–2.0 kpc`) and Lyman-$\alpha$/UFD bounds simultaneously.

---

## 5. Mixed Dark Matter (`f_psi` Wave Fraction + Cold DM)

| $m_\psi$ (eV) | $\log_{10}(m_\psi/\text{eV})$ | Max Passing $f_\psi$ (`Stage 3 LSS`) | Sample Excluded Point |
|---:|---:|---:|---|
| `1.00e-28` | `-28.0` | **`0.01`** | `f_psi = 0.05` → `σ8 = 0.7214`, `Δχ² = +151.98` |
| `3.16e-28` | `-27.5` | **`0.01`** | — |
| `1.00e-27` | `-27.0` | **`0.01`** | `f_psi = 0.05` → `σ8 = 0.7747`, `Δχ² = +22.72` |
| `3.16e-27` | `-26.5` | **`0.01`** | — |
| `1.00e-26` | `-26.0` | **`0.10`** | `f_psi = 0.25` → `σ8 = 0.7878`, `Δχ² = +8.44` |
| `3.16e-26` | `-25.5` | **`1.00`** | *(excluded by Lyman-$\alpha$, not `k=0.10` LSS)* |
| `1.00e-25` | `-25.0` | **`1.00`** | *(excluded by Lyman-$\alpha$, not `k=0.10` LSS)* |
| `1.00e-24` | `-24.0` | **`1.00`** | *(excluded by Lyman-$\alpha$, not `k=0.10` LSS)* |

For comparison, the published **DESI DR1 EFTofLSS + Planck + ACT** full-shape analysis ([Verdiani et al. 2026, Phys. Rev. D 114, 083506](https://arxiv.org/abs/2607.11876)) tightens the ultra-light axion subcomponent bound even further at $m_a \sim 10^{-29}\text{ eV}$ to $f_{\text{ULA}} < 0.003$ (`0.3%` of total matter).

---

## 6. Bianconi *Gravity from Entropy* (`GfE` / $\Lambda\text{GfE}$) Theoretical Readiness Audit

- **Recorded Status:** `deferred_theoretical_closure_not_fabricated`
- **Primary Literature Audited:**
  - Bianconi, G. (2025). *Gravity from entropy.* Phys. Rev. D **111**, 066001. [`arXiv:2408.14391`](https://arxiv.org/abs/2408.14391)
  - Bianconi, G. (2026). *Thermodynamics of the gravity from entropy theory.* Phys. Rev. D **114**, 024042. [`arXiv:2510.22545`](https://arxiv.org/abs/2510.22545)
  - Bianconi, G. (2026). *$\Lambda$-Gravity from Entropy ($\Lambda$GfE).* [`arXiv:2610.34496`](https://arxiv.org/abs/2610.34496)
- **Honest Assessment:** In the low-energy, small-curvature regime with perfect-fluid matter and radiation, GfE yields solutions well-approximated by standard Friedmann cosmologies with an emergent effective dark-energy term, local $k$-temperatures and $k$-pressures obeying a first law, and non-decreasing total entropy. However, quantitative deviations in $H(z)$ beyond flat $\Lambda\text{CDM}$ depend on specifying the induced matter metric operator $\mathbf{G}$ and coupling constants that are not yet uniquely reduced to a single closed-form observational $H(z)$ ODE. Consistent with EMRF's zero-fabrication rule, no proxy $H(z)$ formula is invented here.

---

## 7. Relation to Section IV Intuitions (Without Overclaiming)

PI Kirk LaSalle's Section IV intuition of ***"waves of sand"*** (waves and particles across dimensional scales; see [Section IV Conceptual Origin Sandbox](SECTION_IV_CONCEPTUAL_ORIGIN_SANDBOX.md)) motivated testing whether wave-particle dark matter could pass the Stage 3 sound-speed ceiling (`c_eff² ≤ 1.0e-6`) while softening galactic cores. **What the data actually showed:** wave dark matter *does* trivially satisfy the large-scale sound-speed ceiling ($c_s^2 \sim 10^{-18}$ at $m_\psi = 10^{-22}\text{ eV}$), **yet** small-scale Lyman-$\alpha$ and ultra-faint dwarf observations rule out pure-FDM dwarf-scale wave cores by more than two orders of magnitude in mass. A discrete quantized-spacetime-fabric interpretation remains unformalized in Section IV.

---

## 8. Reproduction Commands

```powershell
py -3.12 tools/evaluate_frontier1_v4_fdm.py --verify-synthetic
py -3.12 tools/evaluate_frontier1_v4_fdm.py --dry-run
emrf run evaluate-frontier1-v4-fdm
py -3.12 -m pytest tests/test_frontier1_v4_fdm.py -q
```

## 9. Verified References

1. Hu, W., Barkana, R., & Gruzinov, A. (2000). *Cold and Fuzzy Dark Matter.* Phys. Rev. Lett. **85**, 1158. [`arXiv:astro-ph/0003365`](https://arxiv.org/abs/astro-ph/0003365)
2. Hwang, J.-c., & Noh, H. (2009). *Axion as a Cold Dark Matter candidate.* Phys. Lett. B **680**, 1. [`arXiv:0902.4738`](https://arxiv.org/abs/0902.4738)
3. Schive, H.-Y., Chiueh, T., & Broadhurst, T. (2014). *Cosmic structure as the quantum interference of a coherent dark wave.* Nature Phys. **10**, 496 / Phys. Rev. Lett. **113**, 261302. [`arXiv:1407.7762`](https://arxiv.org/abs/1407.7762)
4. Marsh, D. J. E. (2016). *Axion Cosmology.* Phys. Rep. **643**, 1. [`arXiv:1510.07633`](https://arxiv.org/abs/1510.07633)
5. Alam, S., et al. (eBOSS Collaboration, 2021). *Completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey.* Phys. Rev. D **103**, 083533. [`arXiv:2007.08991`](https://arxiv.org/abs/2007.08991)
6. Rogers, K. K., & Peiris, H. V. (2021). *Strong Bound on Canonical Ultralight Axion Dark Matter from the Lyman-Alpha Forest.* Phys. Rev. Lett. **126**, 071302. [`arXiv:2007.12705`](https://arxiv.org/abs/2007.12705)
7. Dalal, N., & Kravtsov, A. (2022). *Excluding fuzzy dark matter with sizes and stellar kinematics of ultrafaint dwarf galaxies.* Phys. Rev. D **106**, 063517. [`arXiv:2203.05750`](https://arxiv.org/abs/2203.05750)
8. May, S., Dalal, N., & Kravtsov, A. (2025). *Schrödinger–Poisson constraints on fuzzy dark matter from ultra-faint dwarfs.* [`arXiv:2509.02781`](https://arxiv.org/abs/2509.02781)
9. Verdiani, F., et al. (2026). *Constraints on ultralight axions from the DESI DR1 full shape, Planck, and ACT datasets.* Phys. Rev. D **114**, 083506. [`arXiv:2607.11876`](https://arxiv.org/abs/2607.11876)
10. Bianconi, G. (2025). *Gravity from entropy.* Phys. Rev. D **111**, 066001. [`arXiv:2408.14391`](https://arxiv.org/abs/2408.14391)
11. Bianconi, G. (2026). *Thermodynamics of the gravity from entropy theory.* Phys. Rev. D **114**, 024042. [`arXiv:2510.22545`](https://arxiv.org/abs/2510.22545)
12. Bianconi, G. (2026). *$\Lambda$-Gravity from Entropy ($\Lambda$GfE).* [`arXiv:2610.34496`](https://arxiv.org/abs/2610.34496)
