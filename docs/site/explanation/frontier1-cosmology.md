# Frontier 1 Cosmology (Candidate-A/B-Agnostic)

Frontier 1 tests whether late-time cosmic acceleration $H(z)$ can arise from
void-vs-wall geometry, horizon thermodynamics, or matter-to-dark-energy
conversion without an ad-hoc cosmological constant $\Lambda$.

!!! warning "Strict independence from Candidates A and B"
    Per Principal Investigator Kirk LaSalle's direction (December 31, 2026),
    **Frontier 1 `v1` is strictly agnostic of Candidate A and Candidate B**
    (`candidate_a_b_agnostic: true`, `candidate_confirmed: false`). No result
    on this page confirms or refutes either Candidate A or Candidate B.

## Frozen preregistration and provenance

- **Evidence class:** `preregistered_non_blind_archival_cosmology_comparison_agnostic_of_candidates_a_and_b` (`blinded_at_freeze: false`; flat-$\Lambda\text{CDM}$ local baselines were already known).
- **Preregistration:** `research/preregistrations/frontier1_champagne_cosmology_v1.json` (SHA-256 `96166b64d2d1498a8668460e998c63a632bd450ddc67012a0bbb98482e5a0912`).
- **Result artifact:** `results/real_data_followup/frontier1_champagne_cosmology_v1_2026-12-31.json` (SHA-256 `5a3327c2c4ac7e34d3d5c9315645efe3f599552e3c3952e665715d724f62154e`).
- **Full scientific report:** `docs/research/FRONTIER1_CHAMPAGNE_COSMOLOGY_V1_REPORT_2026-12-31.md`.
- **Deep research monograph:** `docs/research/CHAMPAGNE_VOID_COMPRESSION_COSMOLOGY_DEEP_RESEARCH_2026-12-31.md`.

## CLI execution

```bash
# Synthetic math & parameter-recovery gate (zero real data touched)
python tools/evaluate_frontier1_champagne_cosmology.py --verify-synthetic

# Verify preregistration and all 7 pinned input SHA-256 digests
python tools/evaluate_frontier1_champagne_cosmology.py --dry-run

# Full-covariance evaluation via the registered EMRF CLI
emrf run evaluate-frontier1-champagne
```

## Primary joint fit (`DESI DR2 + Pantheon+`, `N = 1,603`) and zero-shot holdouts

Shape parameters are fitted once on full-covariance `DESI DR2 BAO` (`13`
measurements) plus `Pantheon+` (`1,590` supernovae, `zHD > 0.01`), then frozen
for zero-shot out-of-sample evaluation on `DES-Dovekie` (`1,820` SNe) and
`Union3 / UNITY1.5` (`22` spline nodes):

| Model | Zero $\Lambda$? | $k_{\text{shape}}$ | Primary Params | $\chi^2_{\text{tot}}$ | $\Delta\text{BIC}$ vs `M0` | Dovekie $\Delta\chi^2$ | Union3 $\Delta\chi^2$ | Verdict |
|---|---|---:|---|---:|---:|---:|---:|---|
| `M0_flat_lcdm` | No | `1` | $\Omega_m = 0.3042$ | `1416.139` | `0.000` | `0.000` | `0.000` | `null_baseline` |
| `M1_cpl_reference` | No | `3` | $\Omega_m = 0.3052, w_0 = -0.8906, w_a = -0.2148$ | `1411.280` | `+9.901` | `-4.512` | `-4.312` | `moderate_disfavor` |
| `M2_timescape_tracker` | Yes | `1` | $f_{v0} = 0.6925$ | `1491.161` | `+75.021` | `+26.853` | `-2.100` | `falsified_primary` |
| `M3A_horizon_entropy_equipartition` | No (emerg. const) | `2` | $\Omega_m = 0.3428, \delta = 0.9529$ | `1413.201` | `+4.441` | `-2.946` | `-2.539` | `competitive_parity` |
| `M3A_zero_const_diagnostic` | Yes | `1` | $\delta = 0.5787$ | `1661.223` | `+245.084` | `+178.707` | `+36.068` | `falsified_primary` |
| `M3B_sfrd_matter_conversion` | Yes | `1` | $\Omega_{m0} = 0.2926$ ($\tilde{\xi} = 0.41558$) | `1420.489` | `+4.350` | `+2.761` | `+1.727` | `competitive_parity` |

## Key takeaways

- **Why pure-GR Timescape (`M2`) fails:** While competitive on supernovae alone
  (`Union3 ΔBIC = -1.417` at $f_{v0} = 0.7695$), combining it with `DESI DR2 BAO`
  exposes a `+5.79σ` radial Hubble-distance discrepancy (`D_H/r_d`) at
  $z = 0.934$ (`χ²_BAO = 61.946` vs. `10.870`).
- **Why `M3A` and `M3B` survive to Stage 2:** `M3A` improves both zero-shot
  supernova holdouts with $\delta \approx 0.953$, and `M3B` achieves
  `competitive_parity` with zero primordial $\Lambda$ and the same parameter
  count as flat $\Lambda\text{CDM}$.
- **Stage 2 next gates:** Adding a compressed `CMB_SPA` distance prior
  ($\theta_*$, $\omega_b$, $\omega_c$), direct DESI/ACT cosmic-void Alcock–Paczynski
  and lensing likelihoods, and astrophysical black-hole growth bounds.

## Stage 2 (`v2`): The $z = 1100$ CMB wall, viscous fluid (`M4`) & bidirectional exchange (`M5`)

Under frozen preregistration `research/preregistrations/frontier1_champagne_cosmology_v2_stage2.json`
(`SHA-256: 161bb6a3…e1d0`, still strictly `candidate_a_b_agnostic: true`,
`candidate_confirmed: false`), Stage 2 adds the published **`Planck PR4` early-$\Lambda\text{CDM}$
CMB anchor** (`Lemos & Lewis 2023`, `arXiv:2302.12911`) with exact `CAMB 1.6.0`-calibrated
sound horizons (`max |Δr*/r*| = 6.77e-6`, `max |Δr_d/r_d| = 6.11e-6`, zero floating BAO scale)
and tests two new physical models alongside `v1` survivors `M3A` and `M3B`:

```bash
# Verify CAMB 1.6.0 calibration parity & nested model identities
python tools/evaluate_frontier1_v2_stage2.py --verify-synthetic

# Execute Stage 2 full-covariance evaluation
emrf run evaluate-frontier1-v2-stage2
```

| Model | Zero $\Lambda$? | $k_{\text{tot}}$ | Primary Params (`N = 1,606`) | $\chi^2_{\text{tot}}$ | $\Delta\text{BIC}$ vs `M0` | Dovekie $\Delta\chi^2$ | Union3 $\Delta\chi^2$ | Verdict |
|---|---|---:|---|---:|---:|---:|---:|---|
| `M0_flat_lcdm` | No | `4` | $H_0=68.28$, $\omega_b=0.02236$, $\omega_c=0.11742$ | `1419.478` | `0.000` | `0.000` | `0.000` | `null_baseline` |
| `M1_cpl_reference` | No | `6` | $H_0=67.46$, $w_0=-0.8595$, $w_a=-0.4753$ | `1412.611` | `+7.895` | `-5.727` | `-5.101` | `moderate_disfavor` |
| `M3A_horizon_entropy_equipartition` | No (emerg. const) | `5` | $H_0=69.12$, $\delta=1.00047$ | `1417.232` | `+5.135` | `+1.084` | `+0.678` | `competitive_parity` |
| `M3B_sfrd_matter_conversion` | Yes | `4` | $H_0=69.90$, $\omega_{c0}=0.10874$ | `1432.594` | `+13.115` | `+12.594` | `+6.794` | `falsified_primary` |
| `M4_bulk_viscous_dark_fluid` | Yes | `5` | $H_0=67.88$, $\tilde{\zeta}_0=0.6643$, $\alpha=-0.4966$ | `1417.835` | `+5.738` | `-2.497` | `-1.767` | `competitive_parity` |
| `M5_bidirectional_dark_exchange` | No | `5` | $H_0=67.73$, $\beta_{\text{ex}}=+0.02635$ (`DE->DM`) | `1418.277` | `+6.180` | `-3.037` | `-2.214` | `moderate_disfavor` |

**Stage 2 headlines:**
- Adding `Planck PR4` at $z = 1100$ **falsifies `M3B`** (`DM -> DE`, `+13.115` primary; `+16.459` Dovekie, `+10.680` Union3).
- Allowing the exchange sign to float (**`M5`**) consistently selects **`DE -> DM` ($\beta_{\text{ex}} \approx +0.026$–$+0.032$)** across all three SN datasets.
- Zero-$\Lambda$ bulk-viscous **`M4`** converges to **$\alpha \approx -0.49$–$-0.50$** across all three stacks, lowering raw $\chi^2$ below flat $\Lambda\text{CDM}$ and improving both zero-shot holdouts (`competitive_parity`), awaiting Stage 3 linear perturbation ($P(k)$, $f\sigma_8$) checks.
- **`M3A`** snaps straight to **$\delta = 1.00047$** (`χ²_CMB = 0.009`, `H0 = 69.12`).

Full report: `docs/research/FRONTIER1_V2_STAGE2_CMB_VISCOUS_EXCHANGE_REPORT_2026-12-31.md`.
