# EMRF Sectioned Research Charter (Sections I–IV)

- **Effective Date:** December 31, 2026
- **Author & Principal Investigator:** Kirk LaSalle
- **Global Epistemic Invariant:** `candidate_confirmed: false` across all sections unless independently proven and replicated

> **Purpose:** Organize the Emergent Matter Research Framework (EMRF) as an independent research institute with **four strictly separated Sections**. All four share one content-addressed data library (`34` catalogued datasets, `65` verified holdings), one SHA-256 preregistration discipline, and one anti-overclaim covenant — while enforcing hard epistemic walls so a negative result, upper bound, or raw creative intuition in one section never contaminates another.

---

## 1. The Four Research Sections

| Section | Name & Scope | Epistemic Class / Flag | Current Status (Dec 31, 2026) |
| :--- | :--- | :--- | :--- |
| **Section I** | **Candidate A — 4-D GR Geometry & Astrophysics** (`SPARC`, `Gaia DR4`, `Cassini/DE440`, `JWST Bullet Cluster`) | `candidate_a` (`candidate_confirmed: false`) | Option 1: 81 conditional GR identities. Option 2 (`153` galaxies) & fixed-power-law 3-D Option 3 (`10` primary + `6` CO) **rejected**. Bullet Cluster local baryons **rejected** (`ΔBIC = +4,230.1`). `Gaia DR4` NSS vetoes `6,826` triples; `P > 20 yr` triples explain `59.3%` at `f_star = 0.125` (`4.20σ` smooth-EFE vs Cassini tension). `MGE v2` prototyped. |
| **Section II** | **Candidate B — Extra-Dimensional $S^1$ Exchange & Colliders** (`ATLAS`, `CMS`, `HEPData`, `HXSWG`) | `candidate_b` (`candidate_confirmed: false`) | `v1` ATLAS contour/global-`mu`, `v2-A-box` 6-flavor quark-box, live 5-archive `v2-B` (`ins3124422` `κ_lo = 0.86712`), and blinded `v3` resonant `HH/HY` readiness. Sets 95% CL upper bounds on `μ4`; **never** confirmation. `SEALED_candidate_b_outcome_values_2026-12-25.md` intact. |
| **Section III** | **Agnostic Cosmology Testbed — Frontier 1** (`DESI DR2`, `Pantheon+`, `Dovekie`, `Union3`, `Planck PR4`, `eBOSS/DES Y6/KiDS/CMB lensing`, `FDM`, `GfE`) | `candidate_a_b_agnostic: true` (`candidate_confirmed: false`) | 4-stage gauntlet (`v1`–`v4`) complete. Falsified: `M2` Timescape (`+75.021`), `M3A_zc` (`+245.084`), `M3B` (`+13.115`), `M4a` adiabatic viscous (`c_eff² ≤ 1.0e-6` bound), `M5` `DE->DM` (`+12.451`), and pure-FDM Catch-22 (`0/23` masses). Tension: `M4b` silent (`+4.843`). Survives: `M3A` at `δ = 1.00047`. `GfE`: `deferred_theoretical_closure_not_fabricated`. |
| **Section IV** | **Conceptual & Pre-Mathematical Origin Sandbox** (*"Porch / Origin Vault"*) | `pre_mathematical_intuition_not_empirical_claim` | Preserves PI Kirk LaSalle's raw physical intuitions *before* they become equations ([sandbox document](research/SECTION_IV_CONCEPTUAL_ORIGIN_SANDBOX.md)): *Champagne bubbles*, *BH ejections/decays*, *variants of viscosity*, *quantum dimensional dead spot*, and *waves of sand*. **Strictly non-empirical.** |

---

## 2. One-Way Epistemic Promotion Gate

No idea inside **Section IV** may ever be cited as a derived theorem, simulation result, or empirical evidence. Promotion is strictly **one-way** and requires writing explicit equations and freezing a SHA-256 preregistration before touching real data:

```mermaid
flowchart LR
  S4["Section IV: Conceptual Origin Sandbox (pre-mathematical)"] -->|"Formalize explicit equations"| PREREG["SHA-256 Frozen Preregistration"]
  PREREG -->|"4-D GR / Astro"| S1["Section I: Candidate A"]
  PREREG -->|"Extra-D / Collider"| S2["Section II: Candidate B"]
  PREREG -->|"Agnostic Cosmology"| S3["Section III: Frontier 1"]
  S1 --> ART["Evidence-Qualified Results (candidate_confirmed: false)"]
  S2 --> ART
  S3 --> ART
  ART -->|"Cross-section isolation enforced"| STORE["ContentAddressedStore & Knowledge Graph"]
```

---

## 3. Five Hard Firewall Rules

1. **No Cross-Candidate Credit:** A rejection or anomaly in **Section I (Candidate A)** never counts as support for **Section II (Candidate B)**, and vice versa.
2. **Cosmology Stays Agnostic:** Every **Section III (Frontier 1)** artifact carries `candidate_a_b_agnostic: true` until and unless a specific closed-form equation is formally derived from Candidate A or Candidate B and newly preregistered.
3. **Section IV Never Claims Evidence:** Every entry in **Section IV** carries `evidence_class: pre_mathematical_intuition_not_empirical_claim` and links cleanly to any subset that was later formalized and tested (recording both passes and falsifications).
4. **Zero Fabricated Closures:** If a published theory (such as Bianconi's *Gravity from Entropy* `GfE`, `arXiv:2408.14391` / `2510.22545` / `2610.34496`) does not supply a uniquely specified closed-form observational $H(z)$ equation, EMRF logs it honestly as `deferred_theoretical_closure_not_fabricated` rather than inventing a proxy formula.
5. **Immutable Audit Trail:** All 7 provenance-locked scripts, all frozen preregistrations, `SEALED_candidate_b_outcome_values_2026-12-25.md`, `paper/sparc_horizon_test.*`, and `docs/archive/antigravity_recovery/**` remain byte-identical across every research wave.

---

## 4. Primary Navigation Links

- **Section I:** [Candidate A functional comparison](EMRF_CANDIDATE_A_FUNCTIONAL_COMPARISON.md)
- **Section II:** [Candidate B `v2-B` results](engineering/CANDIDATE_B_V2B_RESULTS_2026-12-31.md) · [`v3` resonant `HH/HY` readiness](engineering/CANDIDATE_B_V3_RESONANT_HH_READINESS_2026-12-31.md)
- **Section III:** [Champagne / void deep research](research/CHAMPAGNE_VOID_COMPRESSION_COSMOLOGY_DEEP_RESEARCH_2026-12-31.md) · [`v1`](research/FRONTIER1_CHAMPAGNE_COSMOLOGY_V1_REPORT_2026-12-31.md) · [`v2`](research/FRONTIER1_V2_STAGE2_CMB_VISCOUS_EXCHANGE_REPORT_2026-12-31.md) · [`v3`](research/FRONTIER1_V3_STAGE3_PERTURBATIONS_GROWTH_REPORT_2026-12-31.md) · [`v4` FDM & GfE](research/FRONTIER1_V4_FDM_WAVE_DARK_MATTER_REPORT_2026-12-31.md)
- **Section IV:** [Conceptual & Pre-Mathematical Origin Sandbox](research/SECTION_IV_CONCEPTUAL_ORIGIN_SANDBOX.md)
- **Year-End Synthesis:** [2026 dual-candidate synthesis](EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md)
