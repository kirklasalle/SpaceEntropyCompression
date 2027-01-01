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
