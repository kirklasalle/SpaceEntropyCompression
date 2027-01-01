# EMRF Frontier 1 `v2` (Stage 2) Report: The $z = 1100$ CMB Wall, Viscous Dark Fluid & Bidirectional Exchange

**Principal Investigator:** Kirk LaSalle  
**Date:** 2026-12-31  
**Preregistration:** [`frontier1_champagne_cosmology_v2_stage2.json`](../../research/preregistrations/frontier1_champagne_cosmology_v2_stage2.json) (SHA-256 `161bb6a3224f31a83c443c28811a0e66080597835d03a7d418cf14ce4713e1d0`)  
**Evaluator Script:** [`evaluate_frontier1_v2_stage2.py`](../../tools/evaluate_frontier1_v2_stage2.py) (SHA-256 `cb5ca28337daea72a5fec9d052396c39bd8672a1d83fb0d50e3854b5100f748b`)  
**CLI Command:** `emrf run evaluate-frontier1-v2-stage2`  
**Result Artifact:** [`frontier1_v2_stage2_cmb_viscous_exchange_2026-12-31.json`](../../results/real_data_followup/frontier1_v2_stage2_cmb_viscous_exchange_2026-12-31.json) (SHA-256 `0e46d02d29d0d6a3326dacf67ecb3bb55a51efaba1e642c06cecf9b1cd5329c1`)  
**Prior Baseline:** [`Frontier 1 v1 Report`](FRONTIER1_CHAMPAGNE_COSMOLOGY_V1_REPORT_2026-12-31.md) (committed at `3f0fa19`)  
**Deep Research Monograph:** [`CHAMPAGNE_VOID_COMPRESSION_COSMOLOGY_DEEP_RESEARCH_2026-12-31.md`](CHAMPAGNE_VOID_COMPRESSION_COSMOLOGY_DEEP_RESEARCH_2026-12-31.md)

> [!IMPORTANT]
> **Explicit Epistemic Scope (`candidate_a_b_agnostic: true`, `candidate_confirmed: false`).**  
> Frontier 1 `v2` (Stage 2) is **strictly agnostic of EMRF Candidate A and Candidate B**. No result here confirms or falsifies either Candidate A or Candidate B. Because the `Planck PR4` early-$\Lambda\text{CDM}$ CMB anchor and `v1` baseline fits were prior knowledge, the evidence class is **`preregistered_non_blind_archival_cosmology_comparison_stage2_with_cmb_anchor_agnostic_of_candidates_a_and_b`** (`blinded_at_freeze: false`).

---

## 1. Plain-English Executive Summary: What the $z = 1100$ CMB Wall Decided

In Stage 1 (`v1`, commit `3f0fa19`), we saw pure-GR Timescape (`M2`, `ΔBIC = +75.021`) and zero-constant power-law entropy (`M3A_zero_const`, `+245.084`) fall to `DESI DR2 BAO`, leaving **`M3A`** (generalized horizon-entropy equipartition) and **`M3B`** (zero-$\Lambda$ SFRD matter-to-DE conversion) standing in `competitive_parity`.

Stage 2 drops the **hardest background anchor in cosmology**—the **`Planck PR4` early-$\Lambda\text{CDM}$ CMB acoustic prior** ($\theta_*$, $\omega_b$, $\omega_{c,\text{early}}$; Lemos & Lewis 2023, [`arXiv:2302.12911`](https://arxiv.org/abs/2302.12911))—fixing the exact physical BAO sound horizon $r_d$ with **zero floating $c/(H_0 r_d)$ nuisance parameter**, and adds **two new testable models** inspired by Kirk's December 31 physical themes:

1. **`M3B` (DM $\to$ DE conversion, zero `Λ`) is now `falsified_primary` (`ΔBIC = +13.115`)!** Once anchored to `Planck PR4` at $z = 1100$, converting dark matter into dark energy drives `H0` up to `69.90` and pushes `ω_c0` down to `0.1087`, wrecking both `DESI DR2` (`χ²_BAO = 16.620` vs `11.746`) and `Pantheon+` (`χ²_SN = 1414.979` vs `1405.808`), **plus** failing zero-shot `DES-Dovekie` (`Δχ² = +12.594`). Across secondary stacks it fails even harder (`+16.459` with Dovekie, `+10.680` with Union3).
2. **`M5` (sign-free bidirectional dark-sector exchange) exposes *why* `M3B` failed:** when the data are allowed to choose the *sign* of late-time dark-sector energy flow (while strictly conserving BBN baryons!), **every single dataset combination picks $\beta_{\text{ex}} > 0$ — vacuum/dark-energy feeding late-time dark matter, *not* matter converting to dark energy!**
   - Primary (`Pantheon+`): $\beta_{\text{ex}} = +0.02635$ (`Δχ² = -1.201`, holdouts **`-3.037` Dovekie / `-2.214` Union3**, `ΔBIC = +6.180` `moderate_disfavor` due to the 1-param BIC penalty `ln(1606) = 7.38`).
   - Secondary (`Dovekie`): $\beta_{\text{ex}} = +0.0319$ (`ΔBIC = +5.483`). Secondary (`Union3`): $\beta_{\text{ex}} = +0.0319$ (`ΔBIC = +2.440`).
3. **`M4` (density-dependent bulk-viscous dark fluid, ZERO `Λ`!) hits `competitive_parity` (`ΔBIC = +5.738`) and beats flat $\Lambda\text{CDM}$ in raw `χ²` across ALL three SN datasets!**
   - Operationalizing *"variants of viscosity"* and *"supportive at high density $\to$ subtractive negative pressure at low density"* with strictly positive entropy production ($\tilde{\zeta}_0 > 0$), it converges rock-solidly to **$\alpha \approx -0.49$ to $-0.50$, $\tilde{\zeta}_0 \approx 0.661$–$0.664$** (a classic Generalized-Chaplygin-like exponent!) across all three `CMB + BAO + SN` stacks:
     - Primary (`Pantheon+`): `χ²_tot = 1417.835` (`Δχ² = -1.643` *better* than flat $\Lambda\text{CDM}$!), **improves BOTH zero-shot SN holdouts** (`Dovekie -2.497`, `Union3 -1.767`), `w_eff(0) = -0.7174`, `w_eff(1090) ≈ 0` (pure cold dust at recombination!), beating `M1` CPL reference by `2.16` BIC points!
   - **Mandatory Stage 3 caveat for `M4`:** Background `α ≈ -0.5` bulk viscosity is well-known to face sharp **linear perturbation / matter power-spectrum ($P(k)$, $f\sigma_8$, CMB ISW)** constraints in Stage 3—background `competitive_parity` is **NOT** confirmation!
4. **`M3A` (generalized Tsallis/Padmanabhan equipartition) snaps straight back to standard Bekenstein–Hawking ($\delta = 1.00047$!)** Once `Planck PR4` enters, $\delta$ moves from Stage 1's `0.9529` to **`1.00047`** (`+0.047%` above GR!), slashing `χ²_CMB` to **`0.009`** and gently raising `H0` to **`69.12 km/s/Mpc`** (`Δχ² = -2.246`, `ΔBIC = +5.135`, `competitive_parity`; `Union3` secondary `ΔBIC = +1.272`).

---

## 2. Conceptual Provenance & Epistemic Boundary

Following PI Kirk LaSalle's December 31, 2026 notes:
- **Tested quantitatively in Stage 2 (exact equations, zero shortcuts):**
  - *Dark-sector viscosity & supportive-to-subtractive density transition* → **`M4_bulk_viscous_dark_fluid`** ($\frac{dy_d}{d\ln(1+z)} = 3(y_d - \tilde{\zeta}_0 E(z) y_d^\alpha)$, positive entropy production, zero $\Lambda$).
  - *Sign-free dark-sector energy exchange (BBN baryons strictly conserved)* → **`M5_bidirectional_dark_exchange`** ($\beta_{\text{ex}} > 0$: DE $\to$ DM; $\beta_{\text{ex}} < 0$: DM $\to$ DE).
  - *Stage 1 survivors vs. $z = 1100$ CMB wall* → **`M3A`** and **`M3B`**.
- **Explicitly NOT tested in Stage 2 (pre-mathematical intuition):**
  - *"Black hole ejections / plasma entropy decays"*: astrophysical BHs form at $z \lesssim 20$–$30$, far after the $z = 1100$ CMB wall confirmed ~84% cold dark matter (`ω_c ≈ 0.119` vs `ω_b ≈ 0.0222`); only *primordial* (pre-recombination) decays/PBHs can source bulk DM.
  - *"Quantum dimensional dead spot"* and *"waves of sand (fabric with dimensional heights and angles)"*: remain philosophical / pre-mathematical intuitions requiring explicit covariant equations before any empirical test can evaluate them.

```mermaid
flowchart TD
    C["Planck PR4 Early-LCDM CMB Anchor (arXiv:2302.12911) + CAMB 1.6.0 Calibrated r_*, r_d (<7e-6)"] --> J["Primary Full-Cov Joint Fit: DESI DR2 (13, exact r_d) + Pantheon+ (1,590) + CMB (3), N = 1,606"]
    J --> H["Zero-Shot Holdouts: DES-Dovekie (1,820) & Union3 (22)"]
    H --> M0["M0 Flat LCDM: H0=68.28, chi2=1419.478, dBIC=0.000"]
    H --> M1["M1 CPL Ref (k=6): dchi2=-6.868, dBIC=+7.895 (moderate_disfavor)"]
    H --> M3A["M3A Horizon Entropy (k=5): delta=1.00047, H0=69.12, dBIC=+5.135 (competitive_parity)"]
    H --> M3B["M3B SFRD DM->DE (zero Lambda, k=4): dBIC=+13.115, Dovekie +12.594 (falsified_primary)"]
    H --> M4["M4 Bulk-Viscous Fluid (zero Lambda, k=5): alpha=-0.4966, dchi2=-1.643, dBIC=+5.738 (competitive_parity)"]
    H --> M5["M5 Bidirectional Exchange (k=5): beta=+0.02635 (DE->DM), dchi2=-1.201, dBIC=+6.180 (moderate_disfavor)"]
```

---

## 3. `CAMB 1.6.0` Calibration Verification (`--verify-synthetic`)

Sound horizons $r_*(z_*)$ and $r_d(z_d)$ are computed directly from each model's actual $H(a)$ (with massive neutrino transition $\sum m_\nu = 0.06\text{ eV}$, $N_{\text{eff}} = 3.044$, $T_{\text{CMB}} = 2.7255\text{ K}$) and verified across 5 diverse cosmologies against `CAMB 1.6.0`:

| `H0` | $\omega_b$ | $\omega_c$ | $|\Delta r_*| / r_*$ | $|\Delta r_d| / r_d$ | $|\Delta(100\theta_*)| / \sigma_\theta$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| `67.44` | `0.02223` | `0.1192` | `6.16e-6` | `7.58e-7` | `0.038σ` |
| `67.36` | `0.02237` | `0.1200` | `6.06e-6` | `2.81e-6` | `0.038σ` |
| `68.50` | `0.02250` | `0.1180` | `6.27e-6` | `1.64e-6` | `0.039σ` |
| `70.00` | `0.02200` | `0.1220` | `6.06e-6` | `4.68e-6` | `0.038σ` |
| `65.00` | `0.02280` | `0.1150` | `6.77e-6` | `6.11e-6` | `0.037σ` |

**Nested & physical identity checks:** `M3A(δ=1) == M0` (`0.0 Mpc`), `M5(β_ex=0) == M0` (`0.0 Mpc`), `M3B |y_DE(20)| = 1.22e-14`, `M4 w_eff(0) = -0.747`, `w_eff(1090) = -1.05e-9`, positive entropy rate `True`.

---

## 4. Primary Joint Fit (`DESI DR2 + Pantheon+ + Planck PR4 CMB`, `N = 1,606`) & Zero-Shot Holdouts

| Model | Zero $\Lambda$? | $k_{\text{tot}}$ | Best-Fit Parameters | $\chi^2_{\text{CMB}}$ (`3`) | $\chi^2_{\text{BAO}}$ (`13`) | $\chi^2_{\text{P+}}$ (`1,590`) | $\chi^2_{\text{tot}}$ | $\Delta\chi^2$ | $\Delta\text{BIC}$ vs `M0` | Dovekie Holdout $\Delta\chi^2$ | Union3 Holdout $\Delta\chi^2$ | Verdict |
| :--- | :---: | :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`M0_flat_lcdm`** | No | `4` | $H_0=68.28$, $\omega_b=0.02236$, $\omega_c=0.11742$ | `1.924` | `11.746` | `1405.808` | `1419.478` | `0.000` | **`0.000`** | `0.000` | `0.000` | `null_baseline` |
| **`M1_cpl_reference`** *(phenom.)* | No | `6` | $H_0=67.46$, $w_0=-0.8595$, $w_a=-0.4753$ | `0.511` | `9.212` | `1402.888` | `1412.611` | `-6.868` | **`+7.895`** | `-5.727` | `-5.101` | `moderate_disfavor` |
| **`M3A_horizon_entropy_equipartition`** | No *(emerg. const)* | `5` | $H_0=69.12$, $\omega_b=0.02223$, $\omega_c=0.11911$, **$\delta=1.00047$** | **`0.009`** | `10.622` | `1406.601` | `1417.232` | `-2.246` | **`+5.135`** | `+1.084` | `+0.678` | **`competitive_parity`** |
| **`M3B_sfrd_matter_conversion`** | **Yes** | `4` | $H_0=69.90$, $\omega_b=0.02212$, $\omega_{c0}=0.10874$ ($\tilde{\xi}=0.4147$) | `0.995` | **`16.620`** | **`1414.979`** | `1432.594` | `+13.115` | **`+13.115`** | **`+12.594`** | `+6.794` | **`falsified_primary`** |
| **`M4_bulk_viscous_dark_fluid`** | **Yes** | `5` | $H_0=67.88$, $\omega_b=0.02238$, $\tilde{\zeta}_0=0.6643$, **$\alpha=-0.4966$** | `2.724` | `11.168` | `1403.943` | `1417.835` | **`-1.643`** | **`+5.738`** | **`-2.497`** | **`-1.767`** | **`competitive_parity`** |
| **`M5_bidirectional_dark_exchange`** | No | `5` | $H_0=67.73$, $\omega_b=0.02240$, $\omega_{c0}=0.12522$, **$\beta_{\text{ex}}=+0.02635$** | `3.399` | `11.325` | `1403.553` | `1418.277` | `-1.201` | **`+6.180`** | **`-3.037`** | **`-2.214`** | `moderate_disfavor` |

**Key Derived Quantities (Primary Joint Fit):**

| Model | $r_*$ (Mpc) | $r_d$ (Mpc) | $100\theta_*$ | $\omega_{c,\text{early}}$ | CMB Pulls $(\theta_*, \omega_b, \omega_c)$ | Special Diagnostic |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `M0_flat_lcdm` | `145.124` | `147.805` | `1.04122` | `0.11742` | `(+0.74, +0.86, -1.37)σ` | $\text{BIC} = 1449.004$ |
| `M1_cpl_reference` | `144.945` | `147.642` | `1.04113` | `0.11828` | `(+0.39, +0.44, -0.70)σ` | $\Delta\text{BIC}(\text{vs M0}) = +7.895$ |
| `M3A` | `143.956` | `146.657` | `1.04105` | `0.11911` | `(+0.07, +0.01, -0.07)σ` | $\delta = 1.00047$, $\Delta\text{BIC}(\text{vs M1}) = -2.760$ |
| `M3B` | `144.512` | `147.257` | `1.04093` | `0.12047` | `(-0.38, -0.76, +0.97)σ` | $|y_{\text{DE}}(20)| \approx 0$, $\tilde{\xi} = 0.41469$ |
| `M4` | `145.193` | `147.866` | `1.04125` | `0.11707` | `(+0.86, +1.05, -1.63)σ` | $w_{\text{eff}}(0) = -0.7174$, $w_{\text{eff}}(1090) \approx 0$, $\dot{S}>0$ |
| `M5` | `145.244` | `147.912` | `1.04128` | `0.11682` | `(+0.95, +1.18, -1.82)σ` | Direction: **`DE_to_DM`**, $\Delta\text{BIC}(\text{vs M1}) = -1.715$ |

---

## 5. Secondary Sensitivity Fits (`DES-Dovekie + CMB`, `Union3 + CMB`)

| Stack | `M0` $\chi^2$ | `M1` $\Delta\chi^2$ / $\Delta\text{BIC}$ | `M3A` $\delta$ / $\Delta\text{BIC}$ | `M3B` $\Delta\text{BIC}$ | `M4` $(\tilde{\zeta}_0, \alpha)$ / $\Delta\text{BIC}$ | `M5` $\beta_{\text{ex}}$ / $\Delta\text{BIC}$ |
| :--- | ---: | :--- | :--- | ---: | :--- | :--- |
| **`DESI + Dovekie + CMB`** (`N=1,836`) | `1648.851` | `-9.964` / `+5.067` | `1.0004` / `+5.545` | **`+16.459`** | `(0.6608, -0.4883)` / **`+5.191`** | **`+0.0319`** / **`+5.483`** |
| **`DESI + Union3 + CMB`** (`N=38`) | `42.099` | `-12.740` / `-5.465` | `1.0005` / **`+1.272`** | **`+10.680`** | `(0.6629, -0.4932)` / **`+2.087`** | **`+0.0319`** / **`+2.440`** |

Notice the striking **cross-survey convergence**:
- `M4` recovers **$\alpha = -0.497, -0.488, -0.493$** and **$\tilde{\zeta}_0 = 0.664, 0.661, 0.663$** independently across `Pantheon+`, `DES-Dovekie`, and `Union3`!
- `M5` recovers **$\beta_{\text{ex}} = +0.026, +0.032, +0.032$ (`DE -> DM`)** independently across all three supernova compilations!
- `M3B` (`DM -> DE`) is **rejected by `+10.7` to `+16.5` BIC points** on every single `CMB + BAO + SN` stack!

---

## 6. Stage 3 Next Horizon (Strict Perturbation & Void-Stack Tests)

Background success is only half the test—here are the exact kill-shots waiting in Stage 3:
1. **Linear perturbation & growth test for `M4` (`α ≈ -0.5` bulk viscosity):** Background-only bulk-viscous/Chaplygin-like fluids famously struggle with non-zero acoustic oscillations and damping in the linear matter power spectrum $P(k)$, $f\sigma_8$, and CMB ISW unless framed as a causal Israel–Stewart / dark-sector-coupled fluid with $c_s^2 \ll 1$. Computing full `CAMB` / Boltzmann perturbation spectra is the #1 test for `M4`.
2. **Full-sky `CMB_SPA` & `DES Y6 3x2pt` likelihoods for `M3A` ($\delta \approx 1.0005$) and `M5` ($\beta_{\text{ex}} \approx +0.03$):** Testing whether `M3A`'s slight `H0 = 69.12` lift and `M5`'s mild `DE -> DM` sign survive full `TT/TE/EE + lensing` and `S8` growth constraints.
3. **Direct Cosmic Void Observables:** `DESI DR1/DR2` AVISM void Alcock–Paczynski (`arXiv:2509.08884`, `arXiv:2610.18348`) and `ACT DR6` high-$z$ void-CMB lensing (`arXiv:2612.27141`, $7.5\sigma$).
4. **Formalizing pre-mathematical intuitions:** Any test of a *"quantum dimensional substrate"* or *"waves of sand"* requires first writing down an explicit covariant action or dispersion relation producing a falsifiable departure from GR/$\Lambda\text{CDM}$.
