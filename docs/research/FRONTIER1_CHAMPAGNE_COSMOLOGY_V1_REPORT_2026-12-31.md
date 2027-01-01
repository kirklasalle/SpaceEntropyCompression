# EMRF Frontier 1 `v1` Results Report: Candidate-A/B-Agnostic Full-Covariance Cosmology Comparison

**Principal Investigator:** Kirk LaSalle  
**Date:** 2026-12-31  
**Preregistration:** [`frontier1_champagne_cosmology_v1.json`](../../research/preregistrations/frontier1_champagne_cosmology_v1.json) (SHA-256 `96166b64d2d1498a8668460e998c63a632bd450ddc67012a0bbb98482e5a0912`)  
**Evaluator Script:** [`evaluate_frontier1_champagne_cosmology.py`](../../tools/evaluate_frontier1_champagne_cosmology.py) (SHA-256 `95bce75acc87023a692e04a146a3a9ed1afac110c4a1cd9b0211dc04a93e0ee4`)  
**CLI Command:** `emrf run evaluate-frontier1-champagne`  
**Result Artifact:** [`frontier1_champagne_cosmology_v1_2026-12-31.json`](../../results/real_data_followup/frontier1_champagne_cosmology_v1_2026-12-31.json) (SHA-256 `5a3327c2c4ac7e34d3d5c9315645efe3f599552e3c3952e665715d724f62154e`)  
**Companion Deep Research Monograph:** [`CHAMPAGNE_VOID_COMPRESSION_COSMOLOGY_DEEP_RESEARCH_2026-12-31.md`](CHAMPAGNE_VOID_COMPRESSION_COSMOLOGY_DEEP_RESEARCH_2026-12-31.md)

> [!IMPORTANT]
> **Explicit Epistemic Scope (`candidate_a_b_agnostic: true`, `candidate_confirmed: false`).**  
> Per PI Kirk LaSalle's explicit instruction on December 31, 2026, **Frontier 1 `v1` is strictly agnostic of EMRF Candidate A and Candidate B**. Nothing in this study tests, confirms, or falsifies Candidate A or Candidate B. Because flat-$\Lambda\text{CDM}$ baselines on these four public datasets were already known locally, the evidence class is explicitly **`preregistered_non_blind_archival_cosmology_comparison_agnostic_of_candidates_a_and_b`** (`blinded_at_freeze: false`).

---

## 1. Plain-English Executive Summary ("What Actually Happened?")

We put five concrete, non-shortcut cosmological expansion laws head-to-head against standard flat $\Lambda\text{CDM}$ (**`M0`**) using **full-covariance real observations**—fitting on **`DESI DR2 BAO` (`13` measurements) + `Pantheon+` (`1,590` supernovae)** (`N = 1,603`), then **freezing the shape parameters** and testing zero-shot predictions on two completely separate supernova catalogs: **`DES-Dovekie` (`1,820` supernovae)** and **`Union3 / UNITY1.5` (`22` spline nodes)**.

Here is the plain-English bottom line:

1. **Pure GR Void-vs-Wall Clock Dressing (`M2_timescape_tracker`, zero `Λ`, `k_shape = 1`) is cleanly falsified (`ΔBIC = +75.021`).** Interestingly, on *supernovae alone* it looks competitive (it actually *beats* flat $\Lambda\text{CDM}$ on `Union3` alone with `ΔBIC = -1.417` by choosing a very high void fraction $f_{v0} \approx 0.77$–$0.86$). **The kill-shot comes from DESI DR2 BAO:** when forced to simultaneously match transverse (`D_M/r_d`) and radial (`D_H/r_d`) cosmic rulers, Timescape collapses to $f_{v0} = 0.6925$ (`χ²_BAO = 61.946` vs. `10.870`), missing **`D_H/r_d` at `z = 0.934` by `+5.79σ`**!
2. **A Simple Zero-Constant Horizon-Entropy Power Law (`M3A_zero_const_diagnostic`, zero `Λ`, `k_shape = 1`) is decisively falsified (`ΔBIC = +245.084`).** Without a transition from deceleration to acceleration, a single power law cannot match both early BAO rulers and late-time supernovae (`DES-Dovekie Δχ² = +178.707`, `Union3 Δχ² = +36.068`).
3. **Two Derived Thermodynamic / Conversion Alternatives Achieve `competitive_parity` (and beat phenomenological CPL on BIC!):**
   - **Generalized Horizon-Entropy Equipartition (`M3A_horizon_entropy_equipartition`, `k_shape = 2`):** At $\Omega_m = 0.3428$, $\delta = 0.9529$ (just a ~4.7% departure from standard Bekenstein–Hawking entropy $\delta = 1$), it lowers `χ²` by **`-2.938`** on the primary fit (`ΔBIC = +4.441` due to 1 extra parameter) **AND improves *both* zero-shot holdouts simultaneously** (`DES-Dovekie Δχ² = -2.946`, `Union3 Δχ² = -2.539`). It retains an emergent integration constant $(1 - \Omega_m)$.
   - **SFRD-Driven Matter-to-Dark-Energy Conversion (`M3B_sfrd_matter_conversion`, zero primordial `Λ`, `k_shape = 1`):** Driven by the fixed, published Madau & Dickinson (2014) cosmic star-formation rate density $\psi(z)$ with the *exact same parameter count as flat $\Lambda\text{CDM}$* and zero primordial $\Lambda$, it yields $\Omega_{m0} = 0.2926$ ($\tilde{\xi} = 0.41558$), **`ΔBIC = +4.350`** (`competitive_parity`), and modest holdout penalties (`DES-Dovekie Δχ² = +2.761`, `Union3 Δχ² = +1.727`).
4. **Phenomenological CPL (`M1_cpl_reference`, `k_shape = 3`) is `moderate_disfavor` (`ΔBIC = +9.901`)** on `DESI DR2 + Pantheon+`: it gains `Δχ² = -4.859`, not enough to pay the 2-parameter BIC penalty (`+14.760`), though it improves both zero-shot SN holdouts (`-4.512` on Dovekie, `-4.312` on Union3).

---

## 2. Decision Flow & Verdict Diagram

```mermaid
flowchart TD
    P["Frozen Preregistration (SHA-256 96166b64): Candidate-A/B-Agnostic Frontier 1 v1"] --> G["Machine-Precision Synthetic Gate & 4/4 Local Baseline Parity Checks"]
    G --> J["Primary Full-Cov Joint Fit: DESI DR2 (13) + Pantheon+ (1,590), N = 1,603"]
    J --> H["Zero-Shot Holdouts (Frozen Shape Params): DES-Dovekie (1,820) & Union3 (22)"]
    H --> V0["M0 Flat LCDM: Null Baseline (chi2 = 1416.139, dBIC = 0.000)"]
    H --> V1["M1 CPL Reference (k=3): moderate_disfavor (dBIC = +9.901)"]
    H --> V2["M2 Timescape Tracker (zero Lambda, k=1): falsified_primary (dBIC = +75.021)"]
    H --> V3A["M3A Horizon-Entropy Eq. (k=2): competitive_parity (dBIC = +4.441, holds both SN)"]
    H --> V3Z["M3A Zero-Const Power Law (k=1): falsified_primary (dBIC = +245.084)"]
    H --> V3B["M3B SFRD Conversion (zero Lambda, k=1): competitive_parity (dBIC = +4.350)"]
```

---

## 3. Provenance, Cryptographic Locks & Input Verification

All seven input files were verified byte-for-byte against [`frontier1_champagne_cosmology_v1.json`](../../research/preregistrations/frontier1_champagne_cosmology_v1.json) prior to executing any fit:

| Dataset / Role | Logical Path | Bytes | SHA-256 |
| :--- | :--- | ---: | :--- |
| **DESI DR2 BAO** (primary) | `data/external/desi_dr2_bao/desi_gaussian_bao_ALL_GCcomb_mean.txt` | `472` | `9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585` |
| **DESI DR2 BAO Cov** (primary) | `data/external/desi_dr2_bao/desi_gaussian_bao_ALL_GCcomb_cov.txt` | `2,547` | `252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509` |
| **Pantheon+ Data** (primary) | `data/external/Pantheon+SH0ES.dat.txt` | `579,283` | `1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8` |
| **Pantheon+ Cov** (primary) | `data/external/Pantheon+SH0ES_STAT+SYS.cov.txt` | `33,284,960` | `abf806d966485e64afdb359c87bffc0ecc00d05eff0a31ced66f247385df0fdc` |
| **DES-Dovekie HD** (holdout) | `data/external/des_dovekie/DES-Dovekie_HD.csv` | `148,002` | `2f57019d783eaa976df80a41b0054171a2d994ee9808d715ce850c2df5720aaf` |
| **DES-Dovekie InvCov** (holdout) | `data/external/des_dovekie/STAT+SYS.npz` | `6,244,951` | `ffd3124b32148b1372bd95fda9299269f0352a9f8eee02d416c610e38495463b` |
| **Union3 / UNITY1.5** (holdout) | `data/external/union3/mu_mat_union3_cosmo=2_mu.fits` | `8,640` | `ef98b7dde1025ee7134f3242aaea3f1f0ed3f2b29a718458c550a8e4e24d0349` |

**Runtime:** Python `3.12.10`, NumPy, SciPy (`DOP853` ODE solver, 64-node Gauss–Legendre quadrature, lower Cholesky exact profiling, `brentq` root-finding), total elapsed wall time `204.55 s`.

---

## 4. Synthetic Mathematical Gate & Local Baseline Parity Checks

### 4.1 Synthetic Verification Gate (`--verify-synthetic`, Zero Real Data Touched)

| Check | Measured Error / Value | Threshold | Result |
| :--- | :--- | :--- | :---: |
| `M2` Timescape quadrature vs. closed-form $\mathcal{F}(y)$ ($f_{v0} \in \{0.1, 0.5, 0.76, 0.9\}$) | `6.66e-16` | `< 1e-12` | PASS |
| `M2` Timescape $f_{v0} \to 0$ Einstein–de Sitter limit | `5.07e-8` | `< 1e-5` | PASS |
| `M2` Timescape low-$z$ Hubble slope error | `6.31e-6` | `< 1e-4` | PASS |
| `M3A` $\delta = 1$ nested parity vs. flat $\Lambda\text{CDM}$ | `2.22e-16` | `< 1e-13` | PASS |
| `M3B` ODE boundary residual $|y_{\text{DE}}(z=20)|$ ($\Omega_{m0}=0.30$, $\tilde{\xi}=0.41564$) | `8.21e-15` | `< 1e-10` | PASS |
| `M3B` local covariant continuity residual $(1+z)^3 y'_m + y'_{\text{DE}}$ | `6.94e-18` | `< 1e-12` | PASS |
| `M3B` positivity ($y_m > 0, y_{\text{DE}} \ge 0$ on $[0, 10]$) | `True` | `True` | PASS |
| `M2` noiseless synthetic parameter recovery ($f_{v0,\text{true}} = 0.72$) | `1.48e-7` | `< 1e-4` | PASS |

### 4.2 Exact Reproduction of Pinned Local Flat-$\Lambda\text{CDM}$ Baselines

| Dataset | Recovered $\Omega_m$ | Reference $\Omega_m$ | $|\Delta\Omega_m|$ | Recovered $\chi^2$ | Reference $\chi^2$ | $|\Delta\chi^2|$ | Status |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **DESI DR2 BAO** (`N = 13`) | `0.29746183` | `0.29746182` | `9.21e-9` | `10.27104100` | `10.27104100` | `1.31e-12` | PASS |
| **Pantheon+** (`N = 1,590`) | `0.33157578` | `0.33157578` | `7.80e-9` | `1402.91912826` | `1402.91912826` | `1.59e-12` | PASS |
| **DES-Dovekie** (`zHD` parity check, `N = 1,820`) | `0.32873304` | `0.32873288` | `1.61e-7` | `1631.76719867` | `1631.76719873` | `5.96e-8` | PASS |
| **Union3 / UNITY1.5** (`N = 22`) | `0.35592470` | `0.35592522` | `5.23e-7` | `23.95800979` | `23.95800978` | `5.33e-9` | PASS |

*(Note: for the official `DES-Dovekie` likelihood evaluations below, we use `(1 + zHEL) * D_M(zHD)` exactly as prescribed in `data/external/des_dovekie/DES-Dovekie-SN_Likelihood.py`, which shifts individual `M0` slightly from `Ω_m = 0.3287, χ² = 1631.767` to `Ω_m = 0.3303, χ² = 1631.421`.)*

---

## 5. Primary Joint Fit (`DESI DR2 + Pantheon+`, `N = 1,603`) & Zero-Shot Holdouts

| Model | Zero $\Lambda$? | $k_{\text{shape}}$ / $k_{\text{joint}}$ | Best-Fit Parameters | $\chi^2_{\text{BAO}}$ (`13`) | $\chi^2_{\text{P+}}$ (`1,590`) | $\chi^2_{\text{tot}}$ | $\Delta\chi^2$ vs `M0` | $\Delta\text{AIC}$ vs `M0` | $\Delta\text{BIC}$ vs `M0` | Dovekie Holdout $\Delta\chi^2$ | Union3 Holdout $\Delta\chi^2$ | Verdict |
| :--- | :---: | :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`M0_flat_lcdm`** | No | `1 / 3` | $\Omega_m = 0.3042$ | `10.870` | `1405.269` | `1416.139` | `0.000` | `0.000` | **`0.000`** | `0.000` | `0.000` | `null_baseline` |
| **`M1_cpl_reference`** *(phenom. ref)* | No | `3 / 5` | $\Omega_m = 0.3052$, $w_0 = -0.8906$, $w_a = -0.2148$ | `8.699` | `1402.582` | `1411.280` | `-4.859` | `-0.859` | **`+9.901`** | `-4.512` | `-4.312` | `moderate_disfavor` |
| **`M2_timescape_tracker`** | **Yes** | `1 / 3` | $f_{v0} = 0.6925$ ($\bar{\gamma}_0 = 1.3463$, $\Omega_{M,0} = 0.4139$) | **`61.946`** | **`1429.215`** | `1491.161` | `+75.021` | `+75.021` | **`+75.021`** | **`+26.853`** | `-2.100` | **`falsified_primary`** |
| **`M3A_horizon_entropy_equipartition`** | No *(emerg. const)* | `2 / 4` | $\Omega_m = 0.3428$, $\delta = 0.9529$ | `10.272` | `1402.928` | `1413.201` | `-2.938` | `-0.938` | **`+4.441`** | **`-2.946`** | **`-2.539`** | **`competitive_parity`** |
| **`M3A_zero_const_diagnostic`** | **Yes** | `1 / 3` | $\delta = 0.5787$ | `112.727` | `1548.496` | `1661.223` | `+245.084` | `+245.084` | **`+245.084`** | **`+178.707`** | **`+36.068`** | **`falsified_primary`** |
| **`M3B_sfrd_matter_conversion`** | **Yes** | `1 / 3` | $\Omega_{m0} = 0.2926$ ($\tilde{\xi} = 0.41558$, $|y_{\text{DE}}(20)| \approx 0$) | `13.103` | `1407.386` | `1420.489` | `+4.350` | `+4.350` | **`+4.350`** | `+2.761` | `+1.727` | **`competitive_parity`** |

**Additional Primary Derived Quantities:**
- `M0_flat_lcdm`: $c/(H_0 r_d) = 29.6786$, $\text{AIC} = 1422.139$, $\text{BIC} = 1438.278$, $\Delta\text{BIC}(\text{M0} - \text{M1}) = -9.901$.
- `M1_cpl_reference`: $c/(H_0 r_d) = 30.0664$, phantom crossing $z_* = 1.0390$, $\text{AIC} = 1421.280$, $\text{BIC} = 1448.179$.
- `M2_timescape_tracker`: $c/(H_0 r_d) = 31.8861$, $H_0 t_0 = 1.10183$, $\text{AIC} = 1497.161$, $\text{BIC} = 1513.299$, $\Delta\text{BIC}(\text{M2} - \text{M1}) = +65.121$.
- `M3A_horizon_entropy_equipartition`: $c/(H_0 r_d) = 29.9389$, $\text{AIC} = 1421.201$, $\text{BIC} = 1442.719$, $\Delta\text{BIC}(\text{M3A} - \text{M1}) = -5.459$.
- `M3B_sfrd_matter_conversion`: $c/(H_0 r_d) = 29.5456$, $\text{AIC} = 1426.489$, $\text{BIC} = 1442.628$, $\Delta\text{BIC}(\text{M3B} - \text{M1}) = -5.551$.

---

## 6. Why `M2_timescape_tracker` Failed: DESI DR2 Per-Bin Residual Anatomy

The diagonal pulls $(y_{\text{obs}} - y_{\text{pred}})/\sigma_{\text{diag}}$ across all 13 `DESI DR2` measurements reveal the exact Alcock–Paczynski mechanism that killed Timescape:

| $z$ | Observable | Observed | `M0` Pull ($\sigma$) | `M2` Timescape Pull ($\sigma$) | `M3A` Entropy Pull ($\sigma$) | `M3B` SFRD Pull ($\sigma$) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| `0.295` | `DV_over_rs` | `7.9417` | `+0.18` | `-1.46` | `-0.11` | `+0.32` |
| `0.510` | `DM_over_rs` | `13.5876` | `+1.74` | `-0.16` | `+1.61` | `+1.81` |
| `0.510` | `DH_over_rs` | `21.8629` | `-1.44` | `+1.37` | `-1.23` | `-1.55` |
| `0.706` | `DM_over_rs` | `17.3507` | `-0.56` | **`-2.24`** | `-0.57` | `-0.56` |
| `0.706` | `DH_over_rs` | `19.4553` | `-1.57` | **`+2.00`** | `-1.25` | `-1.76` |
| `0.934` | `DM_over_rs` | `21.5756` | `-0.82` | **`-2.64`** | `-0.70` | `-0.91` |
| `0.934` | `DH_over_rs` | `17.6415` | `+1.01` | **`+5.79`** | `+1.48` | `+0.74` |
| `1.321` | `DM_over_rs` | `27.6009` | `-0.48` | `-1.54` | `-0.34` | `-0.57` |
| `1.321` | `DH_over_rs` | `14.1760` | `+0.82` | **`+2.96`** | `+0.97` | `+0.75` |
| `1.484` | `DM_over_rs` | `30.5119` | `+0.75` | `+0.24` | `+0.81` | `+0.71` |
| `1.484` | `DH_over_rs` | `12.8170` | `-0.01` | `+0.58` | `+0.00` | `-0.01` |
| `2.330` | `DH_over_rs` | `8.6315` | `+0.38` | `-1.90` | `-0.64` | `+1.01` |
| `2.330` | `DM_over_rs` | `38.9890` | `+0.32` | `-0.99` | `+0.33` | `+0.33` |

Notice the textbook geometric signature: at $z = 0.706$–$1.321$, Timescape simultaneously **over-predicts** `DM_over_rs` (negative pulls `-2.24σ`, `-2.64σ`, `-1.54σ`) and **severely under-predicts** `DH_over_rs` (positive pulls `+2.00σ`, **`+5.79σ`**, `+2.96σ`). No adjustment of $f_{v0}$ or $r_d$ can cancel opposite-signed errors between transverse and radial rulers—this is why pure-GR Timescape fails BAO while looking reasonable on luminosity-distance-only supernovae!

---

## 7. Secondary Diagnostic & Sensitivity Fits

| Dataset Subset | `M0` $\Omega_m$ / $\chi^2$ | `M1` CPL $\Delta\chi^2$ / $\Delta\text{BIC}$ | `M2` Timescape $f_{v0}$ / $\Delta\text{BIC}$ | `M3A` $(\Omega_m, \delta)$ / $\Delta\text{BIC}$ | `M3A_zc` $\delta$ / $\Delta\text{BIC}$ | `M3B` $\Omega_{m0}$ / $\Delta\text{BIC}$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`desi_dr2_only`** (`N=13`) | `0.2975` / `10.271` | `-4.652` / `+0.477` | `0.6772` / **`+49.245`** | `(0.3189, 0.9755)` / `+2.126` | `0.6313` / `+86.694` | `0.2829` / `+1.654` |
| **`pantheon_plus_only`** (`N=1,590`) | `0.3316` / `1402.919` | `-0.523` / `+14.220` | `0.8557` / `+5.128` | `(0.4154, 0.8175)` / `+6.847` | `0.0500` / `+12.344` | `0.3295` / **`+0.138`** |
| **`des_dovekie_only`** (`N=1,820`) | `0.3303` / `1631.421` | `-4.790` / `+10.223` | `0.8533` / `+1.971` | `(0.4481, 0.7525)` / `+6.983` | `0.0500` / `+7.913` | `0.3281` / **`+0.088`** |
| **`union3_only`** (`N=22`) | `0.3559` / `23.958` | `-3.402` / `+2.780` | `0.7695` / **`-1.417`** | `(0.5596, 0.6471)` / `+1.904` | `0.1109` / `+0.924` | `0.3534` / **`+0.133`** |
| **`desi_plus_dovekie`** (`N=1,833`) | `0.3060` / `1645.278` | `-7.158` / `+7.869` | `0.6971` / **`+77.733`** | `(0.3444, 0.9516)` / `+4.021` | `0.5631` / `+279.115` | `0.2953` / `+4.929` |
| **`desi_plus_union3`** (`N=35`) | `0.3037` / `38.814` | `-10.031` / **`-2.920`** | `0.6824` / **`+47.844`** | `(0.3541, 0.9431)` / **`+0.277`** | `0.6100` / `+132.142` | `0.2908` / `+3.923` |

**Key diagnostic insight:** Across every single combination tested—`DESI + Pantheon+`, `DESI + Dovekie`, and `DESI + Union3`—`M2_timescape_tracker` suffers `ΔBIC = +47.8` to `+77.7`, whereas **`M3A`** drops consistently to $\delta \approx 0.94$–$0.95$ with `ΔBIC = +0.28` to `+4.44` and **`M3B`** stays at $\Omega_{m0} \approx 0.291$–$0.295$ with `ΔBIC = +3.92` to `+4.93`.

---

## 8. Limitations & Stage 2 Next Gates (Still Candidate-A/B-Agnostic)

1. **No early-universe CMB distance prior yet:** Frontier 1 `v1` evaluates late-time BAO + SNe Ia (`z <= 2.33`). Stage 2 must pin a compressed **`CMB_SPA`** distance prior $(\theta_*, \omega_b, \omega_c)$ from `ACT DR6` + `SPT-3G D1` + `Planck PR4` (`COS-012`–`COS-016`), which will sharply test both `M3A` ($\delta \approx 0.95$ modifies the high-$z$ expansion exponent!) and `M3B` (higher early $\Omega_m$ shifts the acoustic scale & equality epoch!).
2. **No direct cosmic-void likelihood yet:** Future Stage 2 void checks should incorporate **DESI DR1/DR2 void Alcock–Paczynski** (`arXiv:2509.08884`, `arXiv:2610.18348`) and **`ACT DR6` high-$z$ void-CMB lensing** (`arXiv:2612.27141`, $7.5\sigma$).
3. **No Bianconi GfE background solver yet:** Implementing an explicit numerical ODE solver for Bianconi's *Gravity from Entropy* (`arXiv:2408.14391`, `arXiv:2510.22545`, `arXiv:2610.34496`) requires fixing a specific matter-coupling ansatz before preregistering `v2`.
4. **Astrophysical BH growth bounds for `M3B`:** While the pure SFRD-driven background ODE passes `competitive_parity` with zero primordial $\Lambda$, real CCBH physics must also confront stellar-mass black-hole growth constraints from `GWTC-4.0`/`6.0` and globular-cluster binaries.
5. **Re-confirming scope:** None of these Stage 1 results confirms or falsifies Candidate A or Candidate B.
