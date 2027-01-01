# Deep Research Monograph: The "Champagne" Void-vs-Pressure Cosmology & EMRF Frontier 1 (Late-Time Cosmic Expansion Without Ad-Hoc Λ)

**Principal Investigator:** Kirk LaSalle  
**Framework:** Emergent Matter Research Framework (EMRF) / Space Entropy Compression  
**Date:** 2026-12-31  
**Document Class:** Deep Research Synthesis & First-Principles Architecture — Pre-Execution Theoretical & Observational Audit  
**Target Frontier:** EMRF Frontier 1 — Late-Time Cosmic Expansion $H(z)$ (Supernovae, BAO, Cosmic Voids, CMB Distance Scale & Cross-Regime Screening)  
**Epistemic Invariant:** `candidate_confirmed: false`

> [!IMPORTANT]
> **Epistemic Status & Integrity Disclosure.** Three distinct layers must stay cleanly separated throughout this monograph:
> 1. **Recorded Physical Intuition (Verified):** The picture contrasting *compressed, pressurized, thermodynamic matter regions* against *uncompressed, low-pressure cosmic voids* appears verbatim in PI Kirk LaSalle's earliest recorded full-duplex voice transcript ([`GPT Discussion - the start of it all.txt`](../GPT%20Discussion%20-%20the%20start%20of%20it%20all.txt), September 2, 2026, line 712) and motivates Frontier 1 in [`COSMOLOGICAL_FRONTIERS_PLAN.md`](../COSMOLOGICAL_FRONTIERS_PLAN.md) (§1 & §2.1).
> 2. **What the October 6 Code Actually Computed (Phenomenological, Not Derived):** [`cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py) **did not** derive or solve a void potential $V(C, S)$, a thermodynamic entropy evolution law, or inhomogeneous General Relativistic backreaction. It substituted a standard Chevallier–Polarski–Linder (CPL) $w_0$-$w_a$ formula alongside a hardcoded dark-matter-like placeholder `Omega_C_matter = 0.266`, and its original benchmark numbers were evaluated on synthetic calibration files quarantined on October 7, 2026 ([`SHOW_YOUR_WORK.md`](../SHOW_YOUR_WORK.md)).
> 3. **Current Scientific Status (Open & Untested):** Kirk's "Champagne Theory" mechanism has **never yet been formally derived or tested against real covariance-aware cosmological datasets**. Every observational fit reported below from EMRF's local holdings is explicitly a standard flat-$\Lambda\text{CDM}$ baseline (`baseline_only_not_EMRF`). This monograph builds the complete mathematical, literature, observational, and preregistration blueprint needed to test the real hypotheses honestly.
>
> [!NOTE]
> **Post-Monograph Execution Update (2026-12-31, Candidate-A/B-Agnostic).** Per PI authorization specifying strict independence from Candidates A and B (`candidate_a_b_agnostic: true`, `candidate_confirmed: false`), Stage 1 (`v1`, commit `3f0fa19`) is frozen in [`frontier1_champagne_cosmology_v1.json`](../../research/preregistrations/frontier1_champagne_cosmology_v1.json) ([report](FRONTIER1_CHAMPAGNE_COSMOLOGY_V1_REPORT_2026-12-31.md)), and Stage 2 (`v2`, adding `Planck PR4` early-$\Lambda\text{CDM}$ CMB, bulk-viscous `M4`, and bidirectional exchange `M5`) is frozen in [`frontier1_champagne_cosmology_v2_stage2.json`](../../research/preregistrations/frontier1_champagne_cosmology_v2_stage2.json) ([Stage 2 report](FRONTIER1_V2_STAGE2_CMB_VISCOUS_EXCHANGE_REPORT_2026-12-31.md)).

---

## Executive Summary

Does the Universe accelerate because empty space carries a mysterious, perfectly constant energy density $\Lambda$, or because **cosmic structure separates reality into two radically different thermodynamic and geometric domains**—dense, pressurized, gravitationally bound *walls and filaments* where matter and heat concentrate, versus vast, low-pressure, expanding *cosmic voids* that behave like growing bubbles in a glass of champagne?

This deep research monograph audits that exact question across four rigorous levels:

1. **Provenance & Code Audit (§1–§2):** We trace the concept verbatim to Kirk's September 2, 2026 voice transcript and diagnose **five concrete mathematical gaps** in the October 6 draft ([`COSMOLOGICAL_FRONTIERS_PLAN.md`](../COSMOLOGICAL_FRONTIERS_PLAN.md) §2.1; [`cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py)), including the **phantom-divide no-go theorem** (Vikman 2005, [`arXiv:astro-ph/0407107`](https://arxiv.org/abs/astro-ph/0407107)), why $S(a) = S_0 + \alpha \ln a$ is not Gibbons–Hawking horizon entropy, and the two-domain clustering paradox.
2. **Route A — Inside Pure General Relativity / Candidate A Alignment (§3):** We formalize the "champagne bubbles" picture strictly within 4-D Einstein gravity (zero $\Lambda$, zero new particles, exact $c_{\text{GW}} = c$) via **Buchert scalar averaging** ([`arXiv:gr-qc/9906015`](https://arxiv.org/abs/gr-qc/9906015)) and **Wiltshire's Timescape cosmology** ([`arXiv:0709.0732`](https://arxiv.org/abs/0709.0732), [`arXiv:0909.0749`](https://arxiv.org/abs/0909.0749), [`arXiv:2404.02129`](https://arxiv.org/abs/2404.02129)). We weigh both the 2024–2025 Pantheon+ reanalysis claiming Bayesian preference for Timescape ([`arXiv:2412.15143`](https://arxiv.org/abs/2412.15143)) and the formidable theoretical and empirical pushback: Green–Wald's point-limit theorem ([`arXiv:1011.4920`](https://arxiv.org/abs/1011.4920), [`arXiv:1407.8084`](https://arxiv.org/abs/1407.8084)), numerical relativity simulations (`FLRWSolver`, [`arXiv:1807.01711`](https://arxiv.org/abs/1807.01711), [`arXiv:2111.14423`](https://arxiv.org/abs/2111.14423)), DESI DR2 BAO transverse-vs-radial tension ([`arXiv:2503.14738`](https://arxiv.org/abs/2503.14738)), and EMRF's own December 2026 Bullet Cluster JWST strong-lensing rejection (`ΔBIC = +4,230.1` against local baryon centroids).
3. **Route B — Emergent Entropy, Holographic Equipartition & Bulk Exchange / Candidate B Alignment (§4):** We examine the modern covariant frameworks that turn Kirk's thermodynamic pressure-vs-void intuition into a *derived* dynamical expansion law capable of crossing the apparent $w_{\text{eff}} = -1$ divide without ghosts: **Padmanabhan's holographic equipartition** ([`arXiv:1206.4916`](https://arxiv.org/abs/1206.4916)), **Easson–Frampton–Smoot entropic acceleration** ([`arXiv:1002.4278`](https://arxiv.org/abs/1002.4278)), **Bianconi's 2025–2026 *Gravity from Entropy* (GfE / $\Lambda$GfE)** ([`arXiv:2408.14391`](https://arxiv.org/abs/2408.14391), [`arXiv:2510.22545`](https://arxiv.org/abs/2510.22545), [`arXiv:2610.34496`](https://arxiv.org/abs/2610.34496)), **cosmologically coupled black holes (CCBHs)** converting clustered matter into dark energy ([`arXiv:2504.20338`](https://arxiv.org/abs/2504.20338), [`arXiv:2603.24609`](https://arxiv.org/abs/2603.24609)), and an **EMRF Candidate B brane–bulk exchange extension** subject to LHC, GWTC-6.0, DESI fifth-force (`< 18 Mpc`), and Cassini/DE440 screening guardrails.
4. **2025–2026 Precision Gauntlet & Preregistration Blueprint (§5–§7):** We synthesize EMRF's already-pinned full-covariance baselines (`DESI DR2`, `DES-Dovekie`, `Union3/UNITY1.5`, `Pantheon+`), the 2025–2026 external catalog (`COS-001`–`COS-032`), and direct **cosmic void observatories** (`AVISM`, reconstructed void Alcock–Paczynski, `ACT DR6` void lensing at $7.5\sigma$, and `Cosmic Tunnels` ISW stacks), culminating in a concrete, SHA-256-freezable **Frontier 1 `v1` preregistration specification** using zero new downloads for Stage 1.

---

## 1. Provenance Audit & Physical Translation: From Voice Transcript to Frontier 1

### 1.1 The Plain-English Picture ("The Champagne Glass Analogy")

Imagine looking at a cross-section of the late-time Universe after 13.8 billion years of gravity pulling matter together:

- **The liquid walls and filaments (high compression, active thermodynamics):** Galaxies, groups, and clusters are dense knots trapped inside deep gravitational wells. Inside them, matter collides, heats up, radiates light, forms stars, and drives irreversible thermodynamic change. Gravity has long since overpowered cosmic expansion there—our solar system, our galaxy, and the Virgo cluster are not stretching apart.
- **The expanding bubbles (low compression, cosmic voids):** Between those narrow cosmic filaments lie immense, nearly empty spherical deserts tens to hundreds of megaparsecs across. Inside a void, there is almost no matter, negligible local pressure, and faster spatial expansion than in the cosmic average. As the Universe ages, those bubbles occupy a steadily larger share of total cosmic volume—their volume fraction $f_v(t)$ climbs toward roughly two-thirds or more of all space.

The **"Champagne" cosmological question** asks: *When we sit inside a dense, pressurized galaxy wall and interpret ancient supernova light and sound-wave rulers that crossed mostly empty, fast-expanding bubbles, do we mistake that two-domain bubble-vs-wall physics (or the thermodynamic entropy gradient between compressed matter and uncompressed voids) for a mysterious cosmological constant $\Lambda$?*

Notice how immediately testable and falsifiable this idea is. Unlike vague speculation, it makes **sharp geometric predictions** about:
- the distance–redshift curve $d_L(z)$ of Type Ia supernovae,
- the transverse vs. radial shape of the Baryon Acoustic Oscillation (BAO) ruler ($D_M/r_d$ vs. $D_H/r_d$),
- the distortion, gravitational lensing, and Integrated Sachs–Wolfe (ISW) glow of *individual stacked cosmic voids*, and
- the survival of the early-Universe Cosmic Microwave Background (CMB) acoustic scale $\theta_*$.

### 1.2 Exact Recorded Provenance in the EMRF Repository

For full historical transparency, the literal phrase **"Champagne Theory"** originates from PI Kirk LaSalle's personal iOS tablet full-duplex voice discussions and does not appear verbatim in git-tracked repository text. However, the **exact underlying two-domain physics** is documented in three git-tracked sources:

1. **Earliest full-duplex voice transcript — [`docs/GPT Discussion - the start of it all.txt`](../GPT%20Discussion%20-%20the%20start%20of%20it%20all.txt) (September 2, 2026):**
   - **Line 712 (verbatim excerpt — thermodynamics, pressure, and cosmic voids):**
     > *"So, with thermodynamics, we're, you're talking about change, entropy, okay? So, from going from one state to another, et cetera, at a, at a very basic level. Now, that is matter, because time is observed as matter changing, and that is within that compression. So, I think thermodynamics become a localized version of, of an energy output of my theory. I think thermodynamics becomes an output of that theory, almost like, you know, a, a, a residual output. You know, because think of something under pressure, it's going to create heat. So, something under pressure within, you know, the, let's say the stage of my theory. Now, thermodynamics becomes that heat, it becomes the change. If we were out in space, in a vacuum elsewhere, where there's a void, where we have dark matter, we wouldn't have that. We'd have the exact opposite, so to speak. I wouldn't say an opposite, but obviously, there's no pressure there, there's no compression of time and space at that point. So, thermodynamics are different in that void, where dark matter lies, or what we understand."*
   - **Line 739 (verbatim excerpt — explicit anti-sycophancy mandate):**
     > *"I want to further explore it, but I'm looking for some due diligence to see that you're not just being, you know, agreeable, you know, or, you know, sycophants. I want to know that we do due diligence and that it approaches my math, it approaches the theory, okay? So, where in thermodynamics, out of the different phases, approaches the math that we're talking about?"*
   - **Line 746 (verbatim excerpt — black holes as the canonical reference example):**
     > *"The only example we've ever used is a black hole. So I don't want to confuse the issue, and I don't want to lose you on my theorem. I just want to say that thermodynamics and entropy is part of the theorem as an expression and an effect. And I don't want to say it out of place, so I'm hoping you can help me do the math with that."*

   Line 739 matters scientifically: from day one, Kirk explicitly demanded real due diligence rather than sycophantic validation. That exact standard governs every critique in Sections 2–6 below.

2. **October 6, 2026 Frontier 1 plan — [`docs/COSMOLOGICAL_FRONTIERS_PLAN.md`](../COSMOLOGICAL_FRONTIERS_PLAN.md) (§1 & §2.1, lines 13–54):**
   - Recovered source artifact: `docs/archive/antigravity_recovery/sources/8de1a404-0739-40f4-a4af-8d636b604cc9/COSMOLOGICAL_FRONTIERS_IMPLEMENTATION_PLAN.md` (SHA-256 `f9a4ce24ae4c4a56e4bd57e495b9a2fdac0bfb2533f007430403a1afb2aa29c7`).
   - Poses the explicit Frontier 1 question: *"Does spatial metric compression across cosmological scales naturally drive the observed late-time accelerated expansion of the universe without invoking an ad-hoc cosmological constant $\Lambda$?"*
   - Introduces the scalar compression action modulated by entropy $S(t)$ with $w_C = p_C/\rho_C \to -1$ in cosmic voids and $S(a) = S_0 + \alpha \ln a$.

3. **October 6, 2026 whitepaper & background script:**
   - [`knowledgebase/cosmological_expansion_pantheon_desi.md`](../../knowledgebase/cosmological_expansion_pantheon_desi.md) (§1–§2, lines 11–57) splits compression into **Clustered Metric Compression** (`Omega_C_matter ~ 0.266`) and **Unclustered Void Compression** (`Omega_C_void ~ 0.685`).
   - Both `COSMOLOGICAL_FRONTIERS_PLAN.md` and `cosmological_expansion_pantheon_desi.md` carry the **October 7, 2026 integrity notice** warning that their empirical claims were computed on synthetic files now quarantined in [`data/synthetic/`](../../data/synthetic/README.md) and **must not be cited as evidence**.

### 1.3 Evolution of the Concept & Roadmap Flowchart

```mermaid
flowchart TD
    A["Sept 2, 2026 Voice Transcript (line 712): Pressurized Matter vs. Low-Pressure Cosmic Voids"] --> B["Oct 6, 2026 Frontier 1 Plan (SHA-256 f9a4ce24): Two-Domain Action & Void Plateau"]
    B --> C["Oct 6, 2026 Script (cosmology_expansion.py): Plugged in Phenomenological CPL w0-wa Formula"]
    C --> D["Oct 7, 2026 Integrity Audit (SHOW_YOUR_WORK.md): Quarantined Synthetic Calibration Data"]
    D --> E["Dec 31, 2026 Deep Research Audit: Dual-Route Formalization (This Monograph)"]
    E --> F["Route A (Pure 4D GR / Candidate A): Buchert Averaging & Timescape Void-Wall Clock Dressing"]
    E --> G["Route B (Entropic / Candidate B): Holographic Equipartition, Bianconi GfE, CCBH & Bulk Exchange"]
    F --> H["Stage 1 Preregistered Frontier 1 v1: Full-Covariance DESI DR2 + DES-Dovekie + Union3 + Pantheon+"]
    G --> H
    H --> I["Stage 2 Discriminator: CMB_SPA Distance Scale, Void AP, Void-CMB Lensing & Cross-Regime Screening"]
```

---

## 2. Mathematical Diagnosis of the October 6 Draft Action & Code

Before introducing external theories, scientific honesty requires putting our own October 6 draft under the microscope. Below are the **five exact mathematical and statistical gaps** between what [`COSMOLOGICAL_FRONTIERS_PLAN.md`](../COSMOLOGICAL_FRONTIERS_PLAN.md) §2.1 *claimed* to model and what [`emergent_matter_model/cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py) actually *computed*.

### 2.1 Gap 1: Unspecified Action vs. Hardcoded Phenomenological CPL

Section 2.1 of [`COSMOLOGICAL_FRONTIERS_PLAN.md`](../COSMOLOGICAL_FRONTIERS_PLAN.md) writes the action for a spatial metric compression scalar $C(x^\mu)$ coupled to an entropy functional $S(x^\mu)$:

$$\mathcal{S} = \int d^4x \sqrt{-g} \left[ \frac{R}{16\pi G} - \frac{1}{2} A(S)\, g^{\mu\nu} \partial_\mu C\, \partial_\nu C - V(C, S) \right] + \mathcal{S}_m$$

In a spatially flat FLRW metric $ds^2 = -dt^2 + a^2(t)\, d\mathbf{x}^2$ (units $c = 1$), varying $\mathcal{S}$ with respect to $C(t)$ yields the exact Euler–Lagrange equation of motion:

$$\ddot{C} + \left(3H + \frac{\dot{A}(S)}{A(S)}\right)\dot{C} + \frac{1}{A(S)} \frac{\partial V(C, S)}{\partial C} = 0$$

The associated homogeneous energy density and pressure are:

$$\rho_C = \frac{1}{2} A(S)\dot{C}^2 + V(C, S), \qquad p_C = \frac{1}{2} A(S)\dot{C}^2 - V(C, S)$$

Taking the time derivative of $\rho_C$ and substituting the equation of motion produces the exact continuity (non-conservation / exchange) equation whenever $S(t)$ is treated as an externally varying entropy background rather than an independent conserved field:

$$\dot{\rho}_C + 3H(\rho_C + p_C) = -\frac{1}{2}\dot{A}(S)\dot{C}^2 + \frac{\partial V(C, S)}{\partial S}\dot{S} \equiv Q_S(t)$$

*(If $S$ is instead an independent dynamical field, a separate $\delta \mathcal{S}/\delta S = 0$ equation supplies the balancing stress-energy exchange so $\nabla^\mu T_{\mu\nu}^{\text{tot}} = 0$ by the contracted Bianchi identity $\nabla^\mu G_{\mu\nu} = 0$.)*

**What [`cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py) actually executed:**
- It **never specifies** a functional form for $A(S)$ or $V(C, S)$.
- It **never integrates** the differential equation for $C(t)$ or $Q_S(t)$.
- Instead, `E_z` (lines 55–73) hardcodes the standard phenomenological Chevallier–Polarski–Linder (CPL) expansion factor:

$$f_{\text{DE}}(z) = (1+z)^{3(1 + w_0 + w_a)} \exp\!\left[-3 w_a \frac{z}{1+z}\right]$$

  with default values `w0 = -0.99`, `wa = -0.14`, and closes the flat Friedmann budget by fiat via `Omega_C_void = 1 - Omega_m - Omega_r`.

**Bottom line:** Running CPL with `Omega_C_void` renamed does not test spatial metric compression—it merely relabels standard phenomenological $w_0 w_a\text{CDM}$.

### 2.2 Gap 2: The Phantom-Divide No-Go Theorem (Vikman 2005)

Look at the exact equation of state of the October 6 action:

$$w_C(t) = \frac{p_C}{\rho_C} = \frac{\frac{1}{2}A(S)\dot{C}^2 - V(C, S)}{\frac{1}{2}A(S)\dot{C}^2 + V(C, S)} = -1 + \frac{A(S)\dot{C}^2}{\frac{1}{2}A(S)\dot{C}^2 + V(C, S)}$$

For **any** physically healthy canonical scalar field satisfying $A(S) > 0$ (no ghost) and $V(C, S) \ge 0$ (positive potential energy):

$$\rho_C + p_C = A(S)\dot{C}^2 \ge 0 \quad \Longrightarrow \quad -1 \le w_C(t) \le +1$$

As proven by Vikman (2005, [`arXiv:astro-ph/0407107`](https://arxiv.org/abs/astro-ph/0407107)), a single minimally coupled canonical scalar field **strictly cannot cross the phantom divide $w = -1$** without reversing the sign of its kinetic term ($A(S) < 0$), which introduces a catastrophic perturbative ghost instability (unbounded negative kinetic energy, vacuum decay) and violates the Null Energy Condition (NEC).

Now compare that theorem against **two facts**:
1. The October 6 whitepaper itself ([`cosmological_expansion_pantheon_desi.md`](../../knowledgebase/cosmological_expansion_pantheon_desi.md) §1, line 21) reported best-fit CPL parameters $w_0 = -0.938$, $w_a = -0.500$. Solving $w(z_*) = w_0 + w_a \frac{z_*}{1+z_*} = -1$ gives:
   $$\frac{z_*}{1+z_*} = \frac{-1 - w_0}{w_a} = \frac{-0.062}{-0.500} = 0.124 \quad \Longrightarrow \quad z_* \approx 0.142$$
   For every redshift $z > 0.142$, that fit requires $w_C(z) < -1$—**strictly impossible** for the healthy canonical action printed right beneath it!
2. Real **DESI DR2 BAO + CMB + SNe Ia** analyses ([`arXiv:2503.14738`](https://arxiv.org/abs/2503.14738), [`arXiv:2503.14743`](https://arxiv.org/abs/2503.14743)) likewise favor an *apparent* equation of state crossing from $w_{\text{eff}} < -1$ at $z \gtrsim 0.4$–$0.5$ to $w_0 > -1$ today (though the exact statistical significance shifts substantially with supernova calibration; see §5).

> [!TIP]
> **The crucial constructive takeaway for the Champagne Theory:** An *apparent* crossing of $w_{\text{eff}}(z) = -1$ is NOT forbidden by physics—only a *single minimally coupled canonical 4-D scalar field in a strictly homogeneous FLRW metric* is forbidden from crossing it! Two completely healthy, ghost-free mechanisms allow an apparent $w_{\text{eff}} = -1$ crossing:
> - **Route A (Abandon strict FLRW homogeneity):** Inhomogeneous GR averaging and wall-vs-void clock dressing (*Buchert / Timescape*).
> - **Route B (Abandon isolated 4-D minimal coupling):** Non-minimal curvature coupling $F(\Phi)R$, entropic/holographic horizon dynamics, matter-to-vacuum conversion (CCBH), or energy exchange with a non-4-D bulk reservoir (Candidate B's $S^1$ portal).

### 2.3 Gap 3: $S(a) = S_0 + \alpha \ln a$ Is Not Apparent-Horizon Entropy

In a spatially flat FLRW universe, the Gibbons–Hawking / Bekenstein–Hawking entropy of the cosmological apparent horizon ($r_A = c/H$, area $A_H = 4\pi r_A^2$) is:

$$S_H(a) = \frac{k_B c^3 A_H}{4 G \hbar} = \frac{\pi k_B c^5}{G \hbar\, H^2(a)} \propto H^{-2}(a)$$

Evaluate its actual scale-factor dependence across cosmic epochs:
- **Radiation domination** ($H \propto a^{-2}$): $S_H(a) \propto a^4$.
- **Matter domination** ($H \propto a^{-3/2}$): $S_H(a) \propto a^3$.
- **Asymptotic de Sitter** ($H \to H_\Lambda = \text{const}$): $S_H(a) \to \text{const}$.

It **never** scales as $S_0 + \alpha \ln a$ at leading order! A logarithmic term only appears as a *subleading* quantum-gravity correction $S_H = \frac{A_H}{4 L_P^2} + \gamma \ln\!\left(\frac{A_H}{4 L_P^2}\right)$ or if $S(a)$ denotes a specific coarse-grained entanglement/phase-space entropy distinct from horizon area—which would need to be derived from first principles rather than postulated.

### 2.4 Gap 4: The Two-Domain Clustering Paradox

In [`cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py) lines 28–40, `EMRFCosmologyParams` splits the compression sector into two completely opposite fluids by hand:
- `Omega_C_matter = 0.266`: equation of state $w = 0$, sound speed $c_s^2 = 0$, clustering tightly around galaxies, halos, and filaments (supplying the missing mass in the CMB 3rd acoustic peak and clusters).
- `Omega_C_void = 0.685`: equation of state $w \approx -1$, completely unclustered across cosmic voids.

A single canonical scalar field has **relativistic perturbation sound speed $c_s^2 = 1$** ($c_s = c$). It **cannot clump** on galactic or cluster scales—pressure waves smooth out any perturbation below the Hubble horizon! Solving this paradox requires either:
1. A genuine two-phase / non-canonical Lagrangian ($k$-essence with $P(X,\phi)$ driving $c_s^2 \to 0$ in overdense walls and $w \to -1$ in voids),
2. Distinct physical sectors (actual collisionless dark matter or non-local geometric fields in bound halos, plus void backreaction or entropic dark energy), or
3. A coupled bulk-gravity mechanism where the effective stress tensor behaves differently in virialized high-density interiors versus expanding low-density exteriors.

### 2.5 Gap 5: Diagonal Errors & Quarantined Synthetic Inputs

Lines 163–225 of [`cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py) (`_evaluate_pantheon_loaded` and `_evaluate_desi_loaded`) compute unweighted diagonal sums $\sum (r_i/\sigma_i)^2$, omitting:
- the full $1{,}701 \times 1{,}701$ Pantheon+ STAT+SYS systematic covariance matrix (essential for testing mild $w_0$-$w_a$ curvature across redshift),
- the correlated $D_M/r_d$–$D_H/r_d$ covariance blocks within each DESI redshift bin,
- analytic marginalization over the degenerate supernova absolute magnitude offset $\mathcal{M} = M_B + 5\log_{10}(c/H_0)$, and
- marginalization over the sound horizon $r_d$ (fixed at `147.5 Mpc` in `cosmology_expansion.py` instead of treated as a joint $H_0 r_d$ parameter or constrained by CMB/BBN priors).

All five gaps are completely fixable—and §7 specifies the exact covariance-aware pipeline that eliminates every one of them.

---

## 3. Champagne Route A (Inside Pure General Relativity — Candidate A Alignment): Inhomogeneous Cosmology, Buchert Backreaction & Timescape

If we ask *"What is the cleanest, most mathematically developed version of Kirk's 'expanding bubbles vs. compressed walls' inside pure 4-D General Relativity—zero $\Lambda$, zero extra fields, exact luminal gravitational waves $c_{\text{GW}} = c$?"*, the answer is the **Buchert averaging & Wiltshire Timescape** program.

### 3.1 Plain-English Physical Mechanism: Differential Clocks & Expanding Bubbles

General Relativity does not decree that every cubic megaparsec of space must expand at the same rate. It only dictates local curvature from local mass-energy. In a universe dominated by cosmic webs and voids:

1. **Inside bound galaxy walls** (where we live and build telescopes), local gravity has halted cosmic expansion ($\theta_{\text{wall}} \approx 0$). Matter sits in deeper gravitational potential wells, and gravitational time dilation plus the absence of local expansion means clocks tick differently from clocks suspended in the middle of an expanding void.
2. **Inside cosmic voids** (the growing champagne bubbles), space is slightly negatively curved ($\mathcal{R}_v < 0$) and expands *faster* than the cosmic volume average ($\theta_v > \langle \theta \rangle$).
3. As voids expand faster than walls collapse, the **void volume fraction $f_v(t)$** naturally grows with time.
4. When observers living in a bound wall measure distant supernovae whose light traveled predominantly through fast-expanding voids—and mistakenly plug those measurements into a **single uniform FLRW ruler and uniform clock**—an *apparent* cosmic acceleration emerges without requiring a cosmological constant $\Lambda$.

### 3.2 Exact Buchert Scalar Averaging Equations

In Buchert's exact spatial averaging formalism (Buchert 2000, [`arXiv:gr-qc/9906015`](https://arxiv.org/abs/gr-qc/9906015)), consider a compact comoving spatial domain $\mathcal{D}$ of irrotational, pressureless dust foliated by constant-proper-time hypersurfaces $t$, with Riemannian volume $V_{\mathcal{D}}(t) = \int_{\mathcal{D}} d^3x\,\sqrt{h}$ and **effective volume scale factor**:

$$a_{\mathcal{D}}(t) \equiv \left(\frac{V_{\mathcal{D}}(t)}{V_{\mathcal{D}}(t_i)}\right)^{1/3}, \qquad H_{\mathcal{D}} \equiv \frac{\dot{a}_{\mathcal{D}}}{a_{\mathcal{D}}} = \frac{1}{3}\langle \theta \rangle_{\mathcal{D}}$$

where $\langle \Psi \rangle_{\mathcal{D}} \equiv V_{\mathcal{D}}^{-1} \int_{\mathcal{D}} d^3x\,\sqrt{h}\,\Psi$ denotes the Riemannian volume average. Because spatial averaging **does not commute** with time differentiation ($\partial_t \langle \Psi \rangle_{\mathcal{D}} - \langle \partial_t \Psi \rangle_{\mathcal{D}} = \langle \theta \Psi \rangle_{\mathcal{D}} - \langle \theta \rangle_{\mathcal{D}}\langle \Psi \rangle_{\mathcal{D}}$), averaging the local Raychaudhuri equation, Hamiltonian constraint, and continuity equation produces the **exact Buchert equations**:

$$3\frac{\ddot{a}_{\mathcal{D}}}{a_{\mathcal{D}}} = -4\pi G \langle \rho \rangle_{\mathcal{D}} + \mathcal{Q}_{\mathcal{D}}$$

$$3\left(\frac{\dot{a}_{\mathcal{D}}}{a_{\mathcal{D}}}\right)^2 = 8\pi G \langle \rho \rangle_{\mathcal{D}} - \frac{1}{2}\langle \mathcal{R} \rangle_{\mathcal{D}} - \frac{1}{2}\mathcal{Q}_{\mathcal{D}}$$

$$\partial_t \langle \rho \rangle_{\mathcal{D}} + 3H_{\mathcal{D}} \langle \rho \rangle_{\mathcal{D}} = 0$$

Here $\langle \mathcal{R} \rangle_{\mathcal{D}}$ is the averaged 3-Ricci scalar curvature and $\mathcal{Q}_{\mathcal{D}}$ is the **kinematic backreaction scalar**:

$$\mathcal{Q}_{\mathcal{D}} \equiv \frac{2}{3}\left(\langle \theta^2 \rangle_{\mathcal{D}} - \langle \theta \rangle_{\mathcal{D}}^2\right) - 2\langle \sigma^2 \rangle_{\mathcal{D}}$$

where $\sigma^2 = \frac{1}{2}\sigma_{ij}\sigma^{ij}$ is the shear scalar. Differentiating the Hamiltonian constraint and enforcing consistency with the acceleration equation yields the **exact Buchert integrability condition** (linking backreaction directly to evolving spatial curvature):

$$\frac{1}{a_{\mathcal{D}}^6}\,\partial_t\!\left(a_{\mathcal{D}}^6 \mathcal{Q}_{\mathcal{D}}\right) + \frac{1}{a_{\mathcal{D}}^2}\,\partial_t\!\left(a_{\mathcal{D}}^2 \langle \mathcal{R} \rangle_{\mathcal{D}}\right) = 0$$

Look closely at what these exact GR equations say:
- **Variance of expansion ($\langle \theta^2 \rangle - \langle \theta \rangle^2 > 0$) acts positively**, mimicking repulsive dark energy in the acceleration equation, while shear ($\sigma^2$) acts attractively.
- If $\mathcal{Q}_{\mathcal{D}} = 0$, the average curvature simply scales as standard FLRW $\langle \mathcal{R} \rangle_{\mathcal{D}} \propto a_{\mathcal{D}}^{-2}$. When $\mathcal{Q}_{\mathcal{D}} \neq 0$, curvature **evolves non-trivially** alongside structure growth.
- **Physical distinction:** *True global volume acceleration* requires $\mathcal{Q}_{\mathcal{D}} > 4\pi G \langle \rho \rangle_{\mathcal{D}}$. However, *apparent acceleration* measured by wall observers can occur even when $\mathcal{Q}_{\mathcal{D}}$ is modest, provided $\langle \mathcal{R} \rangle_{\mathcal{D}} < 0$ grows sufficiently negative and clock rates differ systematically between walls and voids.

### 3.3 Wiltshire's Timescape Cosmology & Galactic-Scale Link

David Wiltshire's **Timescape cosmology** (Wiltshire 2007, [`arXiv:0709.0732`](https://arxiv.org/abs/0709.0732); 2009, [`arXiv:0909.0749`](https://arxiv.org/abs/0909.0749); 2024, [`arXiv:2404.02129`](https://arxiv.org/abs/2404.02129)) is the concrete two-scale "champagne bubbles" solution to the Buchert equations:

- Partition the spatial hypersurface at the statistical homogeneity scale into **virialized walls** (volume fraction $f_w = 1 - f_v$, locally flat and non-expanding, proper wall time $\tau$) and **expanding voids** (volume fraction $f_v(t)$, negatively curved, volume-average cosmic time $t$).
- Define the phenomenological **lapse function** $\bar{\gamma}(t) \equiv \frac{dt}{d\tau} > 1$, capturing the cumulative clock-rate offset between volume-average cosmic observers in voids and observers in bound galaxies.
- Along the late-time **Timescape tracker solution**, the entire zero-$\Lambda$ background depends on only **two parameters**—the exact same count ($k = 2$) as flat $\Lambda\text{CDM}$: the present void volume fraction $f_{v0}$ and the bare Hubble constant $\bar{H}_0$! Specifically:

$$\bar{\gamma}(t) = 1 + \frac{1}{2}f_v(t), \qquad \bar{H}(t)\,t = \frac{2 + f_v(t)}{3}$$

$$f_v(t) = \frac{3 f_{v0} \bar{H}_0 t}{3 f_{v0} \bar{H}_0 t + (1 - f_{v0})(2 + f_{v0})}$$

*(Sanity check: evaluating at today $t = t_0$ where $\bar{H}_0 t_0 = \frac{2 + f_{v0}}{3}$ gives $f_v(t_0) = \frac{f_{v0}(2+f_{v0})}{f_{v0}(2+f_{v0}) + (1-f_{v0})(2+f_{v0})} = f_{v0}$ identically.)*

In terms of the **wall-observer dressed Hubble parameter** $H(t) = \bar{\gamma}\bar{H} - \dot{\bar{\gamma}}$ and **dressed effective matter fraction** $\Omega_M(t) = \frac{1}{2}(1 - f_v)(2 + f_v)$:
- Early times ($f_v \to 0$): $\bar{\gamma} \to 1$, $\Omega_M \to 1$ — standard Einstein–de Sitter universe matching early radiation/recombination physics.
- Late times ($f_{v0} \approx 0.695$–$0.78$): void dominance grows, $\bar{\gamma}_0 \approx 1.35$–$1.39$ (void clocks tick ~35–39% faster than galaxy clocks!), and the apparent dressed deceleration parameter $q_0$ turns **negative** ($q_0 < 0$) without any cosmological constant.

**Direct connection to EMRF Candidate A:** Wiltshire's group has recently extended this exact same GR quasilocal-energy philosophy down to galactic scales—constructing stationary axisymmetric GR solutions for differentially rotating disks (Galoppo & Wiltshire 2024, [`arXiv:2406.14157`](https://arxiv.org/abs/2406.14157)) and a quasilocal Newtonian limit (Galoppo, Re & Wiltshire 2025, [`arXiv:2408.00358`](https://arxiv.org/abs/2408.00358), *Class. Quant. Grav.* **42**, 135004). However, notice the critical empirical discipline required by EMRF's own 2026 results: on **cluster strong lensing**, our December 31 146-image JWST Bullet Cluster test ([`bullet_cluster_jwst_lensing_test_2026-12-31.json`](../../results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json)) decisively rejects local 85:15 baryon-proportionate (`ΔBIC = +4,230.1`) and pure X-ray gas (`ΔBIC = +4,671.2`) centroids relative to collisionless BCG centroids—and our 3-D axisymmetric Option 3 SPARC fit ([`candidate_a_option3_sparc_fit_2026-12-25.json`](../../results/candidate_a_option3_sparc_fit_2026-12-25.json)) was rejected against its preregistered halo comparator. Thus, even if pure GR backreaction explains *some* or *all* of dark energy, **dark matter remains an independent hurdle** for Route A.

### 3.4 The Theoretical Battlefield: Green–Wald vs. Buchert & Numerical Relativity

Any honest monograph on void backreaction must give full weight to the sharpest mathematical debate in modern classical cosmology:

| Camp | Primary Citations | Core Mathematical Argument | Implied Magnitude of Dark-Energy-Like Effect |
| :--- | :--- | :--- | :--- |
| **Buchert / Averaging School** | Buchert 2000 ([`gr-qc/9906015`](https://arxiv.org/abs/gr-qc/9906015)); Buchert et al. 2015 ([`1505.07800`](https://arxiv.org/abs/1505.07800)) | Non-local spatial averaging is non-perturbative; Green–Wald implicitly assumes an a-priori global FLRW background and misses evolving average 3-curvature $\langle\mathcal{R}\rangle_{\mathcal{D}}$ and past-light-cone effects. | Potentially $\mathcal{O}(1)$ if curvature-backreaction coupling and clock dressing grow non-perturbatively in the cosmic web. |
| **Green–Wald Point-Limit Theorem** | Green & Wald 2011 ([`1011.4920`](https://arxiv.org/abs/1011.4920)); 2014 ([`1407.8084`](https://arxiv.org/abs/1407.8084)); 2015 ([`1506.06452`](https://arxiv.org/abs/1506.06452)) | Using an Isaacson-style weak-limit sequence of metrics approaching an FLRW limit, the effective stress-energy tensor $t_{\mu\nu}^{(0)}$ induced by small-scale inhomogeneities is **traceless** and satisfies the Weak Energy Condition ($w_{\text{eff}} \ge 1/3$, radiation-like). | Strictly cannot mimic negative-pressure dark energy ($w = -1$); FLRW remains accurate on large scales to $\lesssim 10^{-4}$. |
| **Full Numerical Relativity (NR)** | Macpherson, Price & Lasky 2019 ([`1807.01711`](https://arxiv.org/abs/1807.01711)); Heinesen & Macpherson 2022 ([`2111.14423`](https://arxiv.org/abs/2111.14423)) | Solves the *full nonlinear* Einstein equations (`FLRWSolver` / Einstein Toolkit) with no Newtonian approximation and no short-wave assumption, directly computing $\mathcal{Q}_{\mathcal{D}}$, $\langle \mathcal{R} \rangle_{\mathcal{D}}$, and local Hubble-flow multipoles. | **Global volume backreaction $\mathcal{Q}_{\mathcal{D}}$ is small** ($\sim 10^{-5}$–$10^{-3}$ at homogeneity scales in FLRW-initialized runs—*insufficient to replace $\Omega_\Lambda \approx 0.685$*), **while local anisotropic Hubble-flow and light-cone biases reach $\sim 1$–$5\%$**, directly relevant to low-$z$ $H_0$ and dipole tensions. |

> [!WARNING]
> **Scientific bottom line for Route A (Theory):** Full numerical relativity currently gives **two distinct answers** depending on scale: (1) on global scales, starting from near-homogeneous Planck initial conditions, $\mathcal{Q}_{\mathcal{D}}$ appears far too tiny to manufacture $\Omega_\Lambda \approx 0.685$ by volume averaging alone; (2) on *local* scales ($z \lesssim 0.1$–$0.2$) and along individual past light cones, non-linear void/wall anisotropies produce real few-percent shifts in inferred $H_0$, $q_0$, and the cosmic dipole (`COS-032`, Secrest et al. 2025, [`arXiv:2505.23526`](https://arxiv.org/abs/2505.23526)).

### 3.5 The 2024–2026 Observational Battlefield for Timescape

- **The Pro-Timescape Supernova Claim (2023–2025):** Lane, Seifert, Ridden-Harper & Wiltshire (2023, [`arXiv:2311.01438`](https://arxiv.org/abs/2311.01438)) and Seifert, Lane, Galoppo, Ridden-Harper & Wiltshire (2025, *MNRAS Letters*, [`arXiv:2412.15143`](https://arxiv.org/abs/2412.15143)) reanalyzed the Pantheon+ light curves using a model-independent Tripp relation (removing an implicit FLRW assumption embedded in standard stretch/color standardization) and reported positive Bayesian evidence favoring Timescape over flat $\Lambda\text{CDM}$—very strong across the full sample including low-$z$ supernovae ($\ln B > 5$), narrowing to modest/positive preference ($\ln B \gtrsim 1$) once the local $z < 0.075$ volume is excised.
- **Four Formidable Empirical Hurdles (2025–2026):**
  1. **DESI DR2 BAO Transverse vs. Radial Ratios ($D_M/r_d$ and $D_H/r_d$):** Multi-tracer BAO measurements across $0.295 \le z \le 2.33$ (`COS-002`, [`arXiv:2503.14738`](https://arxiv.org/abs/2503.14738)) lock down both the absolute acoustic scale and the Alcock–Paczynski product $D_M(z) H(z) / c$. Zero-$\Lambda$ Timescape models face severe statistical tension when forced to match DESI DR2's tight $D_M/D_H$ ratios simultaneously with the CMB acoustic angle $\theta_*$ (Section 7 tests this *directly* using our own pinned full-covariance DESI DR2 matrices, avoiding reliance on unrefereed commentary!).
  2. **Supernova Cross-Calibration & Host-Age Systematics:** Recalibrations in 2025–2026—**DES-Dovekie** (`COS-007`, Popovic et al. [`arXiv:2506.05471`](https://arxiv.org/abs/2506.05471), [`arXiv:2511.07517`](https://arxiv.org/abs/2511.07517)), **Supernovae Unite** (`COS-008`, Camilleri/Lee et al. [`arXiv:2609.05053`](https://arxiv.org/abs/2609.05053), [`arXiv:2609.05321`](https://arxiv.org/abs/2609.05321)), and **Union3.1 / UNITY1.8 "Banana Split"** (`COS-010`, Hoyt/Rubin et al. [`arXiv:2601.19424`](https://arxiv.org/abs/2601.19424), [`arXiv:2601.19854`](https://arxiv.org/abs/2601.19854))—prove that modest photometric cross-calibration shifts and two-population host-mass standardization noticeably move dark-energy preferences. Any supernova-only claim for Timescape must survive **DES-Dovekie + Union3.1 + Supernovae Unite**, not just Pantheon+.
  3. **Direct Void-CMB Lensing (`ACT DR6` + `Planck PR4` + `DESI`):** High-redshift cosmic voids traced by $>700{,}000$ DESI DR1 quasars ($1 < z < 2$) yield a $7.5\sigma$ CMB lensing detection consistent with $\Lambda\text{CDM}$ (Richarte, Lambas, Ruiz & Toscano 2026, [`arXiv:2612.27141`](https://arxiv.org/abs/2612.27141)), constraining anomalous void potential evolution.
  4. **CMB Acoustic Scale & Collisionless Dark Matter:** Reproducing both the CMB angular peak spacing $\theta_*$ and the 3rd-to-2nd peak ratio $A_3/A_2$—plus the JWST Bullet Cluster strong-lensing offsets—requires a decoupled, collisionless gravitational component independent of late-time void clock dressing.

---

## 4. Champagne Route B (Emergent Entropy, Horizon Equipartition & Bulk Exchange — Candidate B Alignment)

What if Kirk's deeper intuition—that **thermodynamics and entropy are not merely passengers inside curved spacetime, but participate directly in driving cosmic expansion**—points beyond pure vacuum-free Einstein–de Sitter backreaction? Four rigorous theoretical programs between 2010 and 2026 give that intuition exact covariant mathematics, **and all four cleanly bypass the Vikman phantom-crossing no-go theorem (§2.2)**.

### 4.1 Padmanabhan's Holographic Equipartition (2012)

Thanu Padmanabhan (2012, [`arXiv:1206.4916`](https://arxiv.org/abs/1206.4916)) derived cosmic expansion from a breathtakingly simple thermodynamic disequilibrium law—**cosmic space emerges and expands because the horizon surface holds more degrees of freedom than the bulk inside it**:

$$\frac{dV}{dt} = L_P^2 \left(N_{\text{sur}} - \epsilon\, N_{\text{bulk}}\right)$$

Working in natural units ($\hbar = c = k_B = 1$, $L_P^2 = G$), define:
- **Hubble volume:** $V = \frac{4\pi}{3 H^3}$, so $\frac{dV}{dt} = -\frac{4\pi \dot{H}}{H^4}$.
- **Horizon surface degrees of freedom** at Gibbons–Hawking temperature $T_H = \frac{H}{2\pi}$: $N_{\text{sur}} = \frac{A_H}{L_P^2} = \frac{4\pi}{L_P^2 H^2}$.
- **Bulk equipartition degrees of freedom** sourced by the active gravitational (Komar) energy $E_{\text{Komar}} = (\rho + 3p)V$:
  $$N_{\text{bulk}} = \frac{2 |E_{\text{Komar}}|}{T_H} = \frac{2|(\rho + 3p)| V}{H / (2\pi)}, \qquad \epsilon = -\operatorname{sgn}(\rho + 3p)$$

Substituting these definitions gives:

$$\frac{\ddot{a}}{a} = \dot{H} + H^2 = -\frac{4\pi G}{3}(\rho + 3p)$$

Check the two limits explicitly:
- **Ordinary matter/radiation** ($\rho + 3p > 0 \implies \epsilon = -1$): $N_{\text{bulk}}$ decelerates the universe; in the pressure-dominated compressed walls, matter pulls inward.
- **Empty voids / vacuum** ($\rho + p = 0 \implies \rho + 3p = -2\rho$, $\epsilon = +1$): using the Friedmann equation $H^2 = \frac{8\pi G}{3}\rho$ gives $N_{\text{bulk}} = \frac{8\pi\rho}{H}\frac{4\pi}{3H^3} = \frac{4\pi}{L_P^2 H^2} = N_{\text{sur}}$ **identically**, so $\frac{dV}{dt} \to 0$ (exact asymptotic de Sitter equilibrium).

**Direct tie to Kirk's Champagne picture:** Replacing the standard Bekenstein–Hawking horizon entropy $S_H = A_H/(4 L_P^2)$ with generalized horizon entropy (such as Tsallis/Rényi/quantum-corrected area laws) *modifies $N_{\text{sur}}$ from first principles* and produces a **derived, non-CPL effective Friedmann equation** with a concrete falsifiable exponent $\delta$ (no arbitrary $w_0, w_a$ plugged in).

By contrast, earlier boundary-term entropic-force proposals such as **Easson, Frampton & Smoot (2010, [`arXiv:1002.4278`](https://arxiv.org/abs/1002.4278), *Phys. Lett. B* 696, 273)** added phenomenological surface terms ($\propto H^2$ or $\dot{H}$) directly to the Friedmann equation; follow-up literature showed that naive $\propto H^2$ or $\dot{H}$ terms fail simultaneous growth-of-structure ($f\sigma_8$) and CMB acoustic-scale tests unless grounded in a full covariant action.

### 4.2 Bianconi's *Gravity from Entropy* (GfE / $\Lambda$GfE, 2025–2026)

Among all peer-reviewed papers published in 2025–2026, **Ginestra Bianconi's *Gravity from Entropy* (GfE)** program in *Physical Review D* is the closest modern mathematical realization of Kirk's intuition that *"entropy and thermodynamics emerge from the metric compression of spacetime and matter"*:

1. **Foundational Action — Bianconi (2025, *Phys. Rev. D* 111, 066001, [`arXiv:2408.14391`](https://arxiv.org/abs/2408.14391)):**
   - Treats the Lorentzian spacetime metric $g_{\mu\nu}$ as a quantum operator / effective density matrix, while representing matter fields topologically through the **Dirac–Kähler formalism** (direct sum of $0$-, $1$-, and $2$-forms).
   - Replaces the Einstein–Hilbert action with the **Geometric Quantum Relative Entropy (GQRE)** between the physical metric $g$ and a secondary metric $\mathbf{G}$ *induced* by matter fields and geometry.
   - Introducing an auxiliary **$\mathcal{G}$-field** (via Lagrangian multipliers) produces **second-order** modified Einstein equations (avoiding Ostrogradsky ghosts!) that reduce closely to GR at low curvature **plus a small, positive, emergent dynamical cosmological term $\Lambda_{\mathcal{G}}$** governed by the $\mathcal{G}$-field.
2. **Thermodynamics & Dynamical Dark Energy — Bianconi (2026, *Phys. Rev. D* 114, 024042, [`arXiv:2510.22545`](https://arxiv.org/abs/2510.22545)):**
   - Shows that the GfE Lagrangian inherently generates an **effective dynamical dark energy term** in FRW cosmologies.
   - Establishes a local thermodynamic description with form-degree $k$-temperatures and $k$-pressures obeying a **first law of GfE thermodynamics**, proving that while GQRE per unit volume remains bounded, the **total cosmological entropy is monotonically non-decreasing**.
3. **Vacuum Cancellation — Bianconi (2026, $\Lambda$-Gravity from Entropy, [`arXiv:2610.34496`](https://arxiv.org/abs/2610.34496)):**
   - Imposes local Weyl stationarity alongside a volume constraint, demonstrating that bare QFT vacuum-energy contributions cancel out of the trace-free equations of motion—directly attacking the $10^{120}$ cosmological-constant fine-tuning puzzle.

**Honest caveat:** GfE is mathematically elegant and peer-reviewed, but as of December 2026 it has **not yet passed** full joint precision MCMC fits to `DESI DR2 BAO + CMB_SPA + DES Y6 3x2pt + fσ₈` or Solar System Cassini/DE440 screening checks. It is a prime theoretical blueprint for Route B, not yet an empirically verified theory.

### 4.3 Cosmologically Coupled Black Holes (CCBHs): Matter-to-Vacuum Conversion

In Kirk's September 2 transcript (line 746), he wrote: *"The only example we've ever used is a black hole."* Remarkably, one of the most talked-about DESI DR2 papers in 2025 directly connects **black holes** to **evolving dark energy**:

- **Croker, Farrah et al. (2025, *Phys. Rev. Lett.*, [`arXiv:2504.20338`](https://arxiv.org/abs/2504.20338)):** Proposes that stellar-collapse black holes possess vacuum-energy interiors coupled to the global cosmic expansion ($M_{\text{BH}} \propto a^k$, with $k = 3$ yielding zero dilution of interior energy density $\rho_{\text{BH}} = \text{const}$). As massive stars die following the measured **cosmic star-formation rate density (SFRD)** $\psi(z)$, clustered baryonic matter is progressively *converted* into a dark-energy-like component:

$$\dot{\rho}_m + 3H\rho_m = -\Gamma_{\text{CCBH}}(z), \qquad \dot{\rho}_{\text{DE}} = +\Gamma_{\text{CCBH}}(z)$$

- **Why DESI DR2 brought CCBHs into sharp focus:**
  - It reproduces evolving late-time acceleration **without adding free dark-energy parameters** relative to flat $\Lambda\text{CDM}$.
  - Because consuming a fraction of baryonic/matter density reshapes the late-time matter budget, fitting `DESI DR2 + CMB` naturally restores a **positive, physically allowed sum of neutrino masses** $\sum m_\nu > 0$ compatible with terrestrial oscillation experiments—relieving the negative-mass-like tension found in standard $\Lambda\text{CDM}$ fits (`COS-003`, Elbers et al. [`arXiv:2503.14744`](https://arxiv.org/abs/2503.14744)).
  - Extended exact solutions for CCBHs embedded inside anisotropic dark sectors continued actively in 2026 ([`arXiv:2603.24609`](https://arxiv.org/abs/2603.24609)).
- **Honest falsification counter-checks:** A $k = 3$ coupling faces stringent astrophysical tests from binary black-hole mass-redshift evolution in gravitational-wave catalogs (`GWTC-4.0`/`6.0`), globular cluster dynamics, and elliptical-galaxy SMBH growth histories—none of which are settled yet.

### 4.4 EMRF Candidate B Brane–Bulk Portal Extension (Ghost-Free Apparent Phantom Crossing)

EMRF's **Candidate B** already operates as a collider-bounded compact extra-dimensional ($S^1$) Higgs-portal architecture (with mixing/portal scale $\mu_4$ currently constrained across `12/12` benchmark points by LHC Higgs, off-shell $ZZ$, joint $HH$, and $H\to t\bar{t}$ profile likelihoods; see [`EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md`](../EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md)). Extending that exact covariant architecture to cosmological scales provides a fourth, strictly **ghost-free** Route B realization:

- **Apparent phantom crossing via running Planck mass or bulk exchange:** If the 4-D gravitational coupling runs mildly via a non-minimal scalar-curvature term $F(\Phi)R$, or if cosmic voids exchange energy-entropy flux $Q(t)$ with a higher-dimensional bulk reservoir ($\dot{\rho}_m + 3H\rho_m = -Q(t)$), then inferring $w_{\text{eff}}(z)$ under the *mistaken assumption* of fixed $G$ and zero exchange yields:
  $$1 + w_{\text{eff}}(z) = \frac{1 + w_{\text{true}}(z)}{1 + \Delta_Q(z)} - \frac{1}{3H}\frac{d\ln M_{\text{Pl,eff}}^2}{dt}$$
  which **smoothly crosses $w_{\text{eff}}(z) = -1$** while every fundamental 4-D degree of freedom obeys healthy kinetic signs ($A > 0$, no ghosts).
- **Mandatory cross-regime guardrails:** Any Route B model—whether Padmanabhan-like, Bianconi GfE, CCBH, or $S^1$ brane–bulk—must simultaneously survive:
  1. **GW speed & damping** (`GWTC-4.0` [`arXiv:2509.04348`](https://arxiv.org/abs/2509.04348), `GW250114` [`arXiv:2509.08054`](https://arxiv.org/abs/2509.08054), [`arXiv:2510.01001`](https://arxiv.org/abs/2510.01001), [`arXiv:2512.01918`](https://arxiv.org/abs/2512.01918)): $c_{\text{GW}} = c$ and $d_L^{\text{GW}}/d_L^{\text{EM}} \approx 1$ (strongly disfavoring large running Planck mass unless carefully screened!).
  2. **DESI fifth-force & modified-gravity bounds** (`COS-005`: Ishak et al. [`arXiv:2411.12026`](https://arxiv.org/abs/2411.12026); Gonzalez et al. [`arXiv:2604.26915`](https://arxiv.org/abs/2604.26915), restricting unscreened fifth-force range to `< 18 Mpc`).
  3. **Cassini / DE440 Solar System quadrupole** (`EXO-030`, Park, Hees & Famaey 2026, [`arXiv:2602.17884`](https://arxiv.org/abs/2602.17884)).
  4. **LHC Higgs & Di-Higgs portal bounds** (EMRF Candidate B `v2-A`/`v2-B` bounds and frozen `v3` resonant $X\to HH$ readiness).

### 4.5 Dual-Route Conceptual Architecture

```mermaid
flowchart LR
    Q["Champagne Core Intuition: Compressed Walls vs. Expanding Voids"] --> A["Route A (Pure 4D GR / Candidate A)"]
    Q --> B["Route B (Entropic & Exchange / Candidate B)"]
    A --> A1["Buchert Averaging (Q_D, R_D)"]
    A --> A2["Wiltshire Timescape (f_v, gamma_bar, k=2)"]
    A --> A3["NR & Local Light-Cone Anisotropy (FLRWSolver)"]
    B --> B1["Holographic Equipartition (dV/dt = L_P^2 (N_sur - N_bulk))"]
    B --> B2["Bianconi GfE / Lambda-GfE (GQRE + G-field)"]
    B --> B3["CCBH Conversion (SFRD-driven M ~ a^3)"]
    B --> B4["S^1 Brane-Bulk Exchange (Ghost-free w_eff < -1)"]
    A1 --> G["2025-2026 Observational Gauntlet"]
    A2 --> G
    A3 --> G
    B1 --> G
    B2 --> G
    B3 --> G
    B4 --> G
    G --> G1["Full-Cov BAO + SNe (DESI DR2, Dovekie, Union3, Pantheon+)"]
    G --> G2["Direct Voids (AVISM, Void AP, ACT DR6 Lensing, Cosmic Tunnels ISW)"]
    G --> G3["Guardrails (CMB_SPA, GWTC-6.0, DESI <18 Mpc, Cassini, Bullet Cluster, LHC)"]
```

---

## 5. The 2025–2026 Observational Gauntlet: Pinned EMRF Baselines & Cosmic Void Observatories

### 5.1 Locally Pinned Full-Covariance Real-Data Baselines (`baseline_only_not_EMRF`)

The single strongest asset EMRF possesses entering 2027 is that **we already hold full-covariance real cosmological datasets verified by SHA-256 on disk** ([`regime_baseline_upgrades_2026-12-25.json`](../../results/real_data_followup/regime_baseline_upgrades_2026-12-25.json) and [`pantheon_baseline.json`](../../results/real_data_followup/pantheon_baseline.json)):

| Pinned Dataset | Local Path & SHA-256 Prefix | Sample / Covariance Structure | Flat-$\Lambda\text{CDM}$ Baseline Fit (`baseline_only_not_EMRF`) | Relevance to Champagne Frontier 1 |
| :--- | :--- | :--- | :--- | :--- |
| **DESI DR2 BAO** | `data/external/desi_dr2_bao/` (`9ac154ab…0585`, `252a1432…e509`) | $N = 13$ multi-tracer BAO points; **full covariance** | $\Omega_m = 0.29746$, $c/(H_0 r_d) = 29.5246$, $\chi^2/\text{dof} = 10.271/11$, $\text{BIC} = 2.286$ | Primary geometric kill-shot ($D_M/r_d$ vs. $D_H/r_d$ across $0.295$–$2.33$) |
| **DES-Dovekie 5-Yr SNe Ia** | `data/external/des_dovekie/` (`2f57019d…aaf`, `ffd3124b…463b`) | $N = 1{,}820$ SNe; **full STAT+SYS inverse covariance** | $\Omega_m = 0.32873$, $\chi^2/\text{dof} = 1631.767/1819 = 0.8971$ ($M$ marginalized) | Recalibrated high-$z$ luminosity-distance backbone |
| **Union3 / UNITY1.5 SNe Ia** | `data/external/union3/` (`ef98b7dd…349`) | $N = 22$ spline nodes; **$23\times 23$ covariance** | $\Omega_m = 0.35593$, $\chi^2/\text{dof} = 23.958/21 = 1.1409$ ($M$ marginalized) | Bayesian hierarchical cross-check on low-vs-mid-$z$ curvature |
| **Pantheon+ SNe Ia** | [`pantheon_baseline.json`](../../results/real_data_followup/pantheon_baseline.json) (`8ac67a3d…c499`) | $N = 1{,}590$ Hubble-flow rows ($z_{\text{HD}} > 0.01$); **full STAT+SYS submatrix** | $\Omega_m = 0.33158$, $\chi^2/\text{dof} = 1402.919/1588 = 0.8835$ ($M$ free) | Direct overlap with Timescape Seifert et al. 2025 reanalysis |
| **GWTC-6.0 Cumulative** | `data/external/gwosc/gwtc_all.json` (`781bb3c1…71a`) | $492$ event keys (incl. `GW250114_082203-v2`) | Catalog summary pinned | Standard-siren $H_0$, $c_{\text{GW}}$, damping & Hawking area-law guardrails |
| **Bullet Cluster JWST SL** | `data/external/bullet_cluster/` (`825f19f7…21c`) | $55$ conjugate families, $146$ multiple images | Baryon 85:15 rejected vs. BCG centroids ($\Delta\text{BIC} = +4{,}230.1$) | Collisionless matter requirement constraining pure-baryon Route A |
| **Euclid DR1 ECLIPSE** | `data/external/euclid_dr1_eclipse/` (`5486e828…438`) | $26{,}662$ candidate rows ($15{,}072$ high-confidence strong lenses) | Catalog summary pinned | Future time-delay & halo-mass-profile strong-lensing anchor |

> [!NOTE]
> **Look at the $\Omega_m$ gradient already visible inside our own pinned baselines:**
> - **DESI DR2 BAO:** $\Omega_m = \mathbf{0.2975}$
> - **DES-Dovekie SNe Ia:** $\Omega_m = \mathbf{0.3287}$
> - **Pantheon+ SNe Ia:** $\Omega_m = \mathbf{0.3316}$
> - **Union3 / UNITY1.5 SNe Ia:** $\Omega_m = \mathbf{0.3559}$
>
> That systematic gap of $\Delta\Omega_m \approx +0.031$ to $+0.058$ between high-precision BAO and supernova luminosity distances is **the exact empirical heartbeat of 2025–2026 dynamical dark energy cosmology**—and aligns closely with tomographic $\Omega_m(z)$ evolution tests (`COS-006`, Ó Colgáin & Sheikh-Jabbari 2026, [`arXiv:2608.19883`](https://arxiv.org/abs/2608.19883)) and spatial curvature trade-offs (Chen & Zaldarriaga 2025, [`arXiv:2505.00659`](https://arxiv.org/abs/2505.00659)). Either there is subtle new late-time physics (Champagne Route A/B, $w_0 w_a$, or curvature), or subtle redshift-dependent SN/BAO systematics remain.

### 5.2 Key 2025–2026 External Cosmological Benchmarks (`COS-001`–`COS-032`)

From EMRF's verified 256-entry 2025–2026 literature catalog (`knowledgebase/library/new_findings/`):

- **DESI DR2 & Dynamical Dark Energy (`COS-002`, `COS-004`):** DESI DR2 (`14M+` galaxies/quasars; [`arXiv:2503.14738`](https://arxiv.org/abs/2503.14738), [`arXiv:2503.14739`](https://arxiv.org/abs/2503.14739), [`arXiv:2503.14743`](https://arxiv.org/abs/2503.14743)) plus DR1 full-shape power spectrum & bispectrum ([`arXiv:2602.18761`](https://arxiv.org/abs/2602.18761), [`arXiv:2606.23936`](https://arxiv.org/abs/2606.23936)) establish a $2.8\sigma$–$4.2\sigma$ preference for $w_0 w_a$ depending on the supernova sample paired with it.
- **Next-Gen Supernova Calibration (`COS-007`, `COS-008`, `COS-010`, `COS-011`):** **DES-Dovekie** ([`arXiv:2511.07517`](https://arxiv.org/abs/2511.07517)), **Supernovae Unite** (`2,884` SNe Ia; [`arXiv:2609.05053`](https://arxiv.org/abs/2609.05053)), **Union3.1 / UNITY1.8** ([`arXiv:2601.19424`](https://arxiv.org/abs/2601.19424), [`arXiv:2601.19854`](https://arxiv.org/abs/2601.19854)), and **ZTF SN Ia DR2** (`3,628` low-$z$ SNe; [`arXiv:2409.04346`](https://arxiv.org/abs/2409.04346)) dramatically tighten low-$z$-to-high-$z$ anchor calibration.
- **Next-Gen CMB (`CMB_SPA`: `COS-012`–`COS-016`):** **ACT DR6** ([`arXiv:2503.14452`](https://arxiv.org/abs/2503.14452), [`arXiv:2503.14454`](https://arxiv.org/abs/2503.14454)), **SPT-3G D1** ([`arXiv:2506.20707`](https://arxiv.org/abs/2506.20707), lensing [`arXiv:2608.31136`](https://arxiv.org/abs/2608.31136)), and **Planck PR4/NPIPE** likelihood audits ([`arXiv:2510.09430`](https://arxiv.org/abs/2510.09430)) lock down the early-universe anchor $\theta_*$ and high-$\ell$ lensing tail.
- **Weak Lensing & Growth (`COS-023`–`COS-026`):** **KiDS-Legacy** ([`arXiv:2503.19441`](https://arxiv.org/abs/2503.19441)) resolves its historical $S_8$ tension with Planck; **DES Y6 final 3x2pt & multi-probe dynamical DE** ([`arXiv:2601.14559`](https://arxiv.org/abs/2601.14559), [`arXiv:2602.10065`](https://arxiv.org/abs/2602.10065), [`arXiv:2605.27221`](https://arxiv.org/abs/2605.27221)) and **HSC-Y3** ([`arXiv:2611.34650`](https://arxiv.org/abs/2611.34650)) tightly bound late-time growth of structure.
- **Hubble Constant & Cosmic Dipole (`COS-018`–`COS-022`, `COS-032`):** SH0ES JWST ($H_0 = 73.49 \pm 0.93$, [`arXiv:2509.01667`](https://arxiv.org/abs/2509.01667)), CCHP TRGB/JAGB ($70.39$ / $67.80$, [`arXiv:2408.06153`](https://arxiv.org/abs/2408.06153)), TDCOSMO 2026 ($71.1^{+2.4}_{-2.3}$, [`arXiv:2610.14781`](https://arxiv.org/abs/2610.14781)), GWTC-4.0/5.0 standard sirens ([`arXiv:2509.04348`](https://arxiv.org/abs/2509.04348), [`arXiv:2612.15168`](https://arxiv.org/abs/2612.15168)), and the **$>5\sigma$ Cosmic Dipole Anomaly** (`COS-032`, Secrest et al. 2025, *Rev. Mod. Phys.* **97**, 041001, [`arXiv:2505.23526`](https://arxiv.org/abs/2505.23526))—the latter representing a genuine open anomaly against strict isotropic FLRW!

### 5.3 2025–2026 Direct Cosmic Void Observatories (Measuring the "Champagne Bubbles" Directly)

Crucially, we no longer have to infer voids only indirectly from supernovae. Five 2025–2026 breakthroughs directly map and weigh cosmic voids across $0 < z < 2$:

1. **DESI DR1 AVISM Cosmic Void Catalogs** — Monllor-Berbegal, Planelles & Quilis (`AVISM` algorithm [`arXiv:2509.25329`](https://arxiv.org/abs/2509.25329); DESI DR1 BGS/LRG catalog [`arXiv:2610.18348`](https://arxiv.org/abs/2610.18348)): constructs velocity-reconstructed 3D void catalogs measuring void size functions, 3D ellipticities, density profiles, and linear bias across redshift bins.
2. **Reconstructed Void Alcock–Paczynski (AP) Geometric Test** — Degni et al. (2025/2026, *A&A*, [`arXiv:2509.08884`](https://arxiv.org/abs/2509.08884)): removes redshift-space distortions around stacked cosmic voids to isolate pure geometric $D_M(z)H(z)/c$ expansion ratios—*the* cleanest bubble-shape test of $\Lambda\text{CDM}$ vs. Timescape vs. dynamical dark energy.
3. **High-Redshift Void-CMB Lensing (`ACT DR6 + Planck PR4 + DESI DR1 Quasars`)** — Richarte, Lambas, Ruiz & Toscano (2026, [`arXiv:2612.27141`](https://arxiv.org/abs/2612.27141)): stacks $>700{,}000$ DESI DR1 quasars ($1 < z < 2$) against `ACT DR6` and `Planck PR4` convergence maps, detecting high-$z$ void de-magnification at **$7.5\sigma$** in agreement with $\Lambda\text{CDM}$.
4. **Cluster-Defined Void Lensing (`ACT DR6 + Planck PR4`)** — Toscano et al. (2026, [`arXiv:2612.27365`](https://arxiv.org/abs/2612.27365)): tests large voids identified from rich cluster distributions against full-sky Websky $\Lambda\text{CDM}$ lensing mocks.
5. **Cosmic Tunnels & Integrated Sachs–Wolfe (ISW) Effect** — Davies, Klein, Fumagalli & Mohr (2025, [`arXiv:2510.16799`](https://arxiv.org/abs/2510.16799)): defines 2D cluster-traced underdense lines of sight validated at $63\sigma$ (DESI Legacy Survey), $31\sigma$ (DES Y3 weak lensing), and $15\sigma$ (`ACT DR6` CMB lensing), isolating the Planck ISW temperature imprint (including probing tentative low-$z$ $z < 0.03$ sign reversals!).

Looking ahead into 2027+, **Euclid DR1-Foundation** (`COS-028`, $\sim 1{,}900\text{ deg}^2$, $>900\text{M}$ galaxies), **Rubin LSST DP2** (`COS-030`, `dp2.lsst.io`), and **SPHEREx DR1** (`COS-031`, [`10.26131/IRSA678`](https://doi.org/10.26131/IRSA678), [`10.26131/IRSA679`](https://doi.org/10.26131/IRSA679)) will scale cosmic void counts and weak-lensing signal-to-noise by roughly an order of magnitude.

---

## 6. Discriminating Observables & "Shoot Holes in the Bucket" Falsification Matrix

A scientific theory only advances when you spell out *in advance* what would kill it. Table 6.1 compares four distinct cosmological hypotheses across eight decisive observables:

| Observable / Test | Flat $\Lambda\text{CDM}$ ($k=2$) | Phenomenological $w_0 w_a\text{CDM}$ ($k=4$) | **Champagne Route A** (Timescape / Buchert GR, $k=2$) | **Champagne Route B** (Entropic / GfE / CCBH / Bulk, $k=2$–$3$) |
| :--- | :--- | :--- | :--- | :--- |
| **1. DESI DR2 BAO ($D_M/r_d$, $D_H/r_d$)** | Mild tension when paired with SN ($2.8$–$4.2\sigma$ in joint fits) | Fits smoothly via 2 extra parameters | **Severe risk:** fixed tracker shape strongly constrained by multi-bin $D_M/D_H$ | Derived $H(z)$ tested directly with $0$–$1$ extra param; must match without fine-tuning |
| **2. SN Ia Hubble Curve (Pantheon+, Dovekie, Union3.1)** | $\Omega_m \approx 0.329$–$0.356$ (offset vs. DESI $0.297$) | Bridges BAO–SN gap via evolving $w(z)$ | Favored in non-FLRW Pantheon+ fit (`2412.15143`); **untested on Dovekie & Union3.1** | Must bridge $\Omega_m$ gradient consistently across *all* calibrated SN sets |
| **3. Apparent Phantom Crossing ($w_{\text{eff}} < -1$ at $z \gtrsim 0.4$)** | **Forbidden** ($w \equiv -1$) | Allowed phenomenologically (ghost issue if single canonical scalar) | **Allowed naturally** as clock-dressing / averaging artifact (no ghost!) | **Allowed naturally** via bulk exchange, non-minimal $F(\Phi)R$, or matter conversion (no ghost!) |
| **4. Primary CMB $\theta_*$ & 3rd Peak ($A_3/A_2$)** | Gold-standard fit | Compatible if $w(z)$ freezes early | Must reconcile early EdS + late void dressing to match $\theta_*$; needs DM for 3rd peak | Compatible if entropic/bulk coupling shuts off at $z \gg 10$; needs DM/cluster component |
| **5. Void Lensing ($\kappa_{\text{void}}$) & Void ISW (`ACT DR6`, `DESI`, `Euclid`)** | Matches $7.5\sigma$ high-$z$ quasar void lensing (`2612.27141`) | Mild shift in late-time ISW decay amplitude | Distinct void density/potential evolution & strong low-$z$ curvature signature | Testable shift in ISW sign/amplitude (`2510.16799`) if void entropy drives potential decay |
| **6. Growth $f\sigma_8$, $(\mu,\Sigma)$ & Fifth Force** | Exact GR ($\mu=\Sigma=1$) | Small background-driven growth shift | GR locally, modified effective averaged growth | **Strict gate:** DESI fifth-force range `< 18 Mpc` (`2604.26915`) & DES Y6 $S_8$ |
| **7. GW Propagation ($c_{\text{GW}}, d_L^{\text{GW}}$) & Horizon Area Law** | $c_{\text{GW}} = c$, $d_L^{\text{GW}} = d_L^{\text{EM}}$ | Same as GR | Exact GR ($c_{\text{GW}} = c$, $d_L^{\text{GW}} = d_L^{\text{EM}}$) | **Strict gate:** running $M_{\text{Pl}}$ constrained by `GWTC-4.0`/`6.0`; CCBH faces BH mass-growth bounds |
| **8. Cross-Regime (Cassini, Bullet Cluster, LHC)** | Needs DM + $\Lambda$; passes GR | Needs DM + $w_0 w_a$ | Passes Cassini; **fails pure-baryon Bullet Cluster** (`ΔBIC = +4,230.1`) | Must respect Cassini `EXO-030`, Bullet Cluster, and Candidate B LHC bounds |

### The #1 Kill-Shot Test for Each Route
- **Route A (Pure GR Timescape / Backreaction) Kill-Shot:** Joint full-covariance **DESI DR2 $(D_M/r_d, D_H/r_d)$ + CMB $\theta_*$ + DES-Dovekie** likelihood evaluated at fixed $k=2$, paired with high-$z$ void-CMB lensing (`arXiv:2612.27141`). If Timescape cannot achieve $\Delta\text{BIC} \le +10$ relative to flat $\Lambda\text{CDM}$ across that joint stack, pure zero-$\Lambda$ Timescape is falsified as the sole driver of cosmic acceleration (leaving only $\sim 1$–$5\%$ local Hubble/dipole anisotropy alive).
- **Route B (Entropic / Holographic / CCBH / Bulk) Kill-Shot:** Joint full-covariance **DESI DR2 + DES-Dovekie + Union3 + CMB $\theta_*$** evaluated with the *actual derived ODE* (never CPL!), **plus** simultaneous survival of the DESI `< 18 Mpc` fifth-force limit (`COS-005`), GW luminosity-distance damping (`GWTC-4.0`/`6.0`), and (for CCBH) astrophysical black-hole mass-growth limits.

---

## 7. Concrete Preregistration Roadmap: EMRF Frontier 1 `v1`

This section specifies the exact, SHA-256-freezable **execution blueprint** for a future preregistration file (`research/preregistrations/frontier1_champagne_cosmology_v1_draft.json` — *design specification only; no code or JSON created by this monograph*).

### 7.1 Stage 1 Likelihood Stack (100% Already Pinned Locally — Zero Downloads Needed)

1. **Primary Joint Fit Set:** `DESI DR2 BAO` ($N=13$, full covariance) + `Pantheon+` ($N=1{,}590$, full STAT+SYS submatrix, $M_B$ analytically marginalized).
2. **Zero-Shot Out-of-Sample Cross-Checks (frozen parameters from Primary Fit!):**
   - `DES-Dovekie 5-Yr SNe Ia` ($N=1{,}820$, full STAT+SYS inverse covariance, $M_B$ analytically marginalized).
   - `Union3 / UNITY1.5` ($N=22$ spline nodes, $23\times 23$ covariance, $M_B$ analytically marginalized).
3. **Stage 2 Expansion (Requires Pinning 1 New Small File):** Compressed `CMB_SPA` distance prior $(\theta_*, \omega_b, \omega_c)$ from `ACT DR6` (`COS-012`) + `SPT-3G D1` (`COS-014`) + `Planck PR4` (`COS-016`), plus future void-AP (`2509.08884`) and void-lensing (`2612.27141`) likelihoods.

### 7.2 Competing Models & Exact Parameter Counts ($k$)

| Model ID | Description | Free Background Params ($k$) | Zero-$\Lambda$? | Actual ODE / Formula Solved (No Shortcuts!) |
| :--- | :--- | :---: | :---: | :--- |
| **M0 (Null)** | Flat $\Lambda\text{CDM}$ | $k = 2$: $(\Omega_m, H_0 r_d)$ | No | Standard Friedmann integral |
| **M1 (Ref)** | Flat CPL $w_0 w_a\text{CDM}$ | $k = 4$: $(\Omega_m, H_0 r_d, w_0, w_a)$ | No | Phenomenological reference benchmark *only* (not EMRF) |
| **M2 (Route A)** | Exact Wiltshire Timescape Tracker | $k = 2$: $(f_{v0}, \bar{H}_0 r_d)$ | **Yes** | Exact tracker $f_v(t)$, lapse $\bar{\gamma} = 1 + \frac{1}{2}f_v$, dressed $d_L^{\text{TS}}(z)$ and $(D_M^{\text{TS}}/r_d, D_H^{\text{TS}}/r_d)$ |
| **M3A (Route B1)** | Derived Generalized Horizon-Entropy Equipartition | $k = 3$: $(\Omega_m, H_0 r_d, \delta_{\text{ent}})$ | **Yes** (if $\delta_{\text{ent}}$ drives accel) | Exact Padmanabhan `dV/dt = L_P^2 (N_sur - ε N_bulk)` ODE with Tsallis/quantum-corrected $S_H(A_H; \delta_{\text{ent}})$ |
| **M3B (Route B2)** | Matter-to-Dark-Energy Conversion (CCBH-Style) | $k = 2$ or $3$: $(\Omega_m, H_0 r_d[, \xi_{\text{conv}}])$ | **Yes** | Coupled continuity ODE $\dot{\rho}_m + 3H\rho_m = -\Gamma_{\text{conv}}(z)$, $\dot{\rho}_{\text{void}} = +\Gamma_{\text{conv}}(z)$ driven by a *fixed, published* cosmic SFRD $\psi(z)$ |

*(Any Route B model **must** also run a theoretical sanity check confirming $c_s^2 \ge 0$, no ghost instability, and positive energy density across $0 \le z \le 1100$.)*

### 7.3 Explicit Blinding & Epistemic Classification

Because flat-$\Lambda\text{CDM}$ baselines on `DESI DR2`, `DES-Dovekie`, `Union3`, and `Pantheon+` are already public and locally computed in [`regime_baseline_upgrades_2026-12-25.json`](../../results/real_data_followup/regime_baseline_upgrades_2026-12-25.json), Frontier 1 `v1` must be explicitly classified as a **preregistered, non-blind archival hypothesis test**. Genuine blinding applies to:
- the **Stage 2 zero-shot holdouts** (`DESI DR3`, `Euclid DR1` void AP & void lensing, `Rubin LSST` SNe Ia), and
- locking M2, M3A, and M3B mathematical code + priors by SHA-256 *before* evaluating their joint $\Delta\text{BIC}$.

### 7.4 Pre-Committed Decision Thresholds

- **Falsified (Reject for Frontier 1):** $\Delta\text{BIC} > +10$ relative to flat $\Lambda\text{CDM}$ (**M0**) on the joint primary stack, OR $> 3\sigma$ calibration-marginalized residual failure on `DES-Dovekie` or `Union3` zero-shot holdouts.
- **Competitive Parity (Retain for Stage 2):** $|\Delta\text{BIC}| \le 6$ vs. **M0**, passing all cross-regime guardrails (`EXO-030`, `COS-005`, `GW-008`).
- **Strong Escalation (Full Boltzmann + Void-Stack Test):** $\Delta\text{BIC} < -10$ vs. **M0** *and* $\Delta\text{BIC} \le 0$ vs. phenomenological CPL (**M1**), with early-universe $\theta_*$ compatibility and ghost-free perturbation stability.

---

## 8. Verified Bibliography & Repository Provenance Index

*Zero redirect URLs; every arXiv ID, DOI, official portal URL, and repository hash below was verified directly against source files or primary publication records.*

### 8.1 EMRF Repository Provenance & Frozen Artifacts
- [`docs/GPT Discussion - the start of it all.txt`](../GPT%20Discussion%20-%20the%20start%20of%20it%20all.txt) — Sept 2, 2026 earliest voice transcript (lines 712, 739, 746).
- [`docs/COSMOLOGICAL_FRONTIERS_PLAN.md`](../COSMOLOGICAL_FRONTIERS_PLAN.md) — Oct 6, 2026 Frontier 1 & 2 plan (recovered source SHA-256 `f9a4ce24ae4c4a56e4bd57e495b9a2fdac0bfb2533f007430403a1afb2aa29c7`).
- [`knowledgebase/cosmological_expansion_pantheon_desi.md`](../../knowledgebase/cosmological_expansion_pantheon_desi.md) — Oct 6, 2026 draft whitepaper (integrity notice added Oct 7, 2026).
- [`emergent_matter_model/cosmology_expansion.py`](../../emergent_matter_model/cosmology_expansion.py) — Oct 6, 2026 phenomenological CPL implementation audited in §2.
- [`docs/SHOW_YOUR_WORK.md`](../SHOW_YOUR_WORK.md) & [`data/synthetic/README.md`](../../data/synthetic/README.md) — Oct 7, 2026 independent audit and synthetic-file quarantine.
- [`results/real_data_followup/pantheon_baseline.json`](../../results/real_data_followup/pantheon_baseline.json) — Real full-covariance Pantheon+ flat-$\Lambda\text{CDM}$ baseline (`source_sha256: 8ac67a3d…c499`).
- [`results/real_data_followup/regime_baseline_upgrades_2026-12-25.json`](../../results/real_data_followup/regime_baseline_upgrades_2026-12-25.json) — Pinned Dec 2026 real-data baselines (`DESI DR2`, `DES-Dovekie`, `Union3`, `GWTC-6.0`, `Bullet Cluster JWST SL`, `Euclid ECLIPSE`).
- [`docs/EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md`](../EMRF_2026_YEAR_END_DUAL_CANDIDATE_SYNTHESIS.md) — Master Dec 31 ledger covering Candidate A (`Option 2`, `Option 3`, `Gaia DR4`, `Bullet Cluster`) and Candidate B (`v1`, `v2-A`, `v2-B`, `v3`).
- [`results/candidate_a_option3_sparc_fit_2026-12-25.json`](../../results/candidate_a_option3_sparc_fit_2026-12-25.json) (`1aaa2ac3…2fe6`) & [`results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json`](../../results/real_data_followup/bullet_cluster_jwst_lensing_test_2026-12-31.json).

### 8.2 Inhomogeneous GR, Buchert Averaging, Green–Wald Debate & Numerical Relativity
1. Buchert, T. (2000). *On average properties of inhomogeneous fluids in general relativity I: dust cosmologies.* Gen. Rel. Grav. **32**, 105. [`arXiv:gr-qc/9906015`](https://arxiv.org/abs/gr-qc/9906015)
2. Wiltshire, D. L. (2007). *Cosmic clocks, cosmic variance and cosmic averages.* New J. Phys. **9**, 377. [`arXiv:gr-qc/0702082`](https://arxiv.org/abs/gr-qc/0702082) — and companion exact observational relations [`arXiv:0709.0732`](https://arxiv.org/abs/0709.0732)
3. Wiltshire, D. L. (2009). *Average observational quantities in the timescape cosmology.* Phys. Rev. D **80**, 123512. [`arXiv:0909.0749`](https://arxiv.org/abs/0909.0749)
4. Green, S. R., & Wald, R. M. (2011). *A new framework for analyzing the effects of small scale inhomogeneities in cosmology.* Phys. Rev. D **83**, 084020. [`arXiv:1011.4920`](https://arxiv.org/abs/1011.4920)
5. Green, S. R., & Wald, R. M. (2014). *How well is our universe described by an FLRW model?* Class. Quant. Grav. **31**, 234003. [`arXiv:1407.8084`](https://arxiv.org/abs/1407.8084)
6. Buchert, T., Carfora, M., Ellis, G. F. R., et al. (2015). *Is there proof that backreaction of inhomogeneities is irrelevant in cosmology?* Class. Quant. Grav. **32**, 215021. [`arXiv:1505.07800`](https://arxiv.org/abs/1505.07800)
7. Green, S. R., & Wald, R. M. (2016). *Comments on Backreaction.* [`arXiv:1506.06452`](https://arxiv.org/abs/1506.06452)
8. Macpherson, H. J., Price, D. J., & Lasky, P. D. (2019). *Einstein's Universe: Cosmological structure formation in numerical relativity.* Phys. Rev. D **99**, 063522. [`arXiv:1807.01711`](https://arxiv.org/abs/1807.01711)
9. Heinesen, A., & Macpherson, H. J. (2022). *A prediction for anisotropies in the nearby Hubble flow.* JCAP **03** (2022) 057. [`arXiv:2111.14423`](https://arxiv.org/abs/2111.14423)
10. Lane, Z. G., Seifert, A., Ridden-Harper, R., & Wiltshire, D. L. (2025). *Cosmological foundations revisited with Pantheon+.* MNRAS **536**, 1752. [`arXiv:2311.01438`](https://arxiv.org/abs/2311.01438)
11. Wiltshire, D. L. (2024). *Solution to the cosmological constant problem?* Gravity Research Foundation Essay. [`arXiv:2404.02129`](https://arxiv.org/abs/2404.02129)
12. Galoppo, M., & Wiltshire, D. L. (2024). *Exact solutions for differentially rotating galaxies in general relativity.* [`arXiv:2406.14157`](https://arxiv.org/abs/2406.14157)
13. Galoppo, M., Re, F., & Wiltshire, D. L. (2025). *Quasilocal Newtonian limit of general relativity.* Class. Quant. Grav. **42**, 135004. [`arXiv:2408.00358`](https://arxiv.org/abs/2408.00358)
14. Seifert, A., Lane, Z. G., Galoppo, M., Ridden-Harper, R., & Wiltshire, D. L. (2025). *Supernovae evidence for foundational change to cosmological models.* MNRAS Letters. [`arXiv:2412.15143`](https://arxiv.org/abs/2412.15143)

### 8.3 Phantom Divide, Entropic/Holographic Gravity, Bianconi GfE & CCBHs
15. Vikman, A. (2005). *Can dark energy evolve to the Phantom?* Phys. Rev. D **71**, 023515. [`arXiv:astro-ph/0407107`](https://arxiv.org/abs/astro-ph/0407107)
16. Easson, D. A., Frampton, P. H., & Smoot, G. F. (2011). *Entropic Accelerating Universe.* Phys. Lett. B **696**, 273. [`arXiv:1002.4278`](https://arxiv.org/abs/1002.4278)
17. Padmanabhan, T. (2012). *Emergence and expansion of cosmic space as due to the quest for holographic equipartition.* [`arXiv:1206.4916`](https://arxiv.org/abs/1206.4916)
18. Bianconi, G. (2025). *Gravity from entropy.* Phys. Rev. D **111**, 066001. [`arXiv:2408.14391`](https://arxiv.org/abs/2408.14391)
19. Croker, K. S., Farrah, D., Tarlé, G., et al. (2025). *Positive neutrino masses with DESI DR2 via matter conversion to dark energy.* Phys. Rev. Lett. [`arXiv:2504.20338`](https://arxiv.org/abs/2504.20338)
20. Bianconi, G. (2026). *Thermodynamics of the gravity from entropy theory.* Phys. Rev. D **114**, 024042. [`arXiv:2510.22545`](https://arxiv.org/abs/2510.22545)
21. *Cosmological coupled black holes immersed in dark sector* (2026). [`arXiv:2603.24609`](https://arxiv.org/abs/2603.24609)
22. Bianconi, G. (2026). *$\Lambda$-Gravity from Entropy ($\Lambda$GfE).* [`arXiv:2610.34496`](https://arxiv.org/abs/2610.34496)

### 8.4 2025–2026 Precision Cosmology, Stage-IV Cosmic Voids & Cross-Regime Guardrails
- **DESI (`COS-001`–`COS-006`):** DR2 BAO II [`arXiv:2503.14738`](https://arxiv.org/abs/2503.14738) (DOI [`10.1103/tr6y-kpc6`](https://doi.org/10.1103/tr6y-kpc6)); DR2 Ly-$\alpha$ [`arXiv:2503.14739`](https://arxiv.org/abs/2503.14739); Extended DE [`arXiv:2503.14743`](https://arxiv.org/abs/2503.14743); Neutrino masses [`arXiv:2503.14744`](https://arxiv.org/abs/2503.14744); Joint DR1 FS + DR2 BAO [`arXiv:2602.18761`](https://arxiv.org/abs/2602.18761) & Bispectrum [`arXiv:2606.23936`](https://arxiv.org/abs/2606.23936); Modified Gravity [`arXiv:2411.12026`](https://arxiv.org/abs/2411.12026) & Fifth Force `< 18 Mpc` [`arXiv:2604.26915`](https://arxiv.org/abs/2604.26915); Curvature [`arXiv:2505.00659`](https://arxiv.org/abs/2505.00659); Tomographic $\Omega_m(z)$ [`arXiv:2608.19883`](https://arxiv.org/abs/2608.19883).
- **Supernovae (`COS-007`–`COS-011`):** Dovekie [`arXiv:2506.05471`](https://arxiv.org/abs/2506.05471) & DES-Dovekie [`arXiv:2511.07517`](https://arxiv.org/abs/2511.07517) (DOI [`10.1093/mnras/stag632`](https://doi.org/10.1093/mnras/stag632)); Supernovae Unite [`arXiv:2609.05053`](https://arxiv.org/abs/2609.05053), [`arXiv:2609.05321`](https://arxiv.org/abs/2609.05321); Union3/UNITY1.5 [`arXiv:2311.12098`](https://arxiv.org/abs/2311.12098); Union3.1/UNITY1.8 [`arXiv:2601.19424`](https://arxiv.org/abs/2601.19424), [`arXiv:2601.19854`](https://arxiv.org/abs/2601.19854); ZTF SN Ia DR2 [`arXiv:2409.04346`](https://arxiv.org/abs/2409.04346).
- **CMB (`COS-012`–`COS-016`):** ACT DR6 [`arXiv:2503.14452`](https://arxiv.org/abs/2503.14452), [`arXiv:2503.14454`](https://arxiv.org/abs/2503.14454); SPT-3G D1 [`arXiv:2506.20707`](https://arxiv.org/abs/2506.20707), lensing [`arXiv:2608.31136`](https://arxiv.org/abs/2608.31136); Planck PR4 likelihood audit [`arXiv:2510.09430`](https://arxiv.org/abs/2510.09430).
- **$H_0$, Lensing, Dipole & Stage-IV (`COS-018`–`COS-032`):** SH0ES JWST [`arXiv:2509.01667`](https://arxiv.org/abs/2509.01667); CCHP [`arXiv:2408.06153`](https://arxiv.org/abs/2408.06153); TDCOSMO 2026 [`arXiv:2610.14781`](https://arxiv.org/abs/2610.14781); KiDS-Legacy [`arXiv:2503.19441`](https://arxiv.org/abs/2503.19441); DES Y6 [`arXiv:2601.14559`](https://arxiv.org/abs/2601.14559), [`arXiv:2602.10065`](https://arxiv.org/abs/2602.10065), [`arXiv:2605.27221`](https://arxiv.org/abs/2605.27221); HSC-Y3 [`arXiv:2611.34650`](https://arxiv.org/abs/2611.34650); Rubin DP2 [`dp2.lsst.io`](https://dp2.lsst.io/); SPHEREx DR1 [`10.26131/IRSA678`](https://doi.org/10.26131/IRSA678), [`10.26131/IRSA679`](https://doi.org/10.26131/IRSA679); Cosmic Dipole Anomaly [`arXiv:2505.23526`](https://arxiv.org/abs/2505.23526) (DOI [`10.1103/9ygx-z2yq`](https://doi.org/10.1103/9ygx-z2yq)).
- **Direct Cosmic Void Probes (2025–2026):**
  - Monllor-Berbegal, Ó., Planelles, S., & Quilis, V. (2025). *AVISM.* [`arXiv:2509.25329`](https://arxiv.org/abs/2509.25329)
  - Monllor-Berbegal, Ó., Planelles, S., & Quilis, V. (2026). *Structure and evolution of cosmic voids within DESI DR1.* [`arXiv:2610.18348`](https://arxiv.org/abs/2610.18348)
  - Degni, G., Sarpa, E., Aubert, M., et al. (2025/2026). *Extracting the Alcock-Paczyński signal from voids: A novel approach via reconstruction.* A&A. [`arXiv:2509.08884`](https://arxiv.org/abs/2509.08884)
  - Davies, C. T., Klein, M., Fumagalli, A., & Mohr, J. J. (2025). *Cosmic Tunnels and the Integrated Sachs-Wolfe effect.* [`arXiv:2510.16799`](https://arxiv.org/abs/2510.16799)
  - Richarte, M. G., Lambas, D. G., Ruiz, A. N., & Toscano, F. (2026). *High-redshift cosmic voids traced by DESI quasars: Statistical and CMB lensing analysis.* [`arXiv:2612.27141`](https://arxiv.org/abs/2612.27141)
  - Toscano, F., Caporaso, F. M., Lambas, D. G., et al. (2026). *CMB lensing by cosmic voids derived from the distribution of rich clusters.* [`arXiv:2612.27365`](https://arxiv.org/abs/2612.27365)
- **Cross-Regime Guardrails (`EXO-030`, `GW-008`, `GW-009`, `HIZ-001`, `HIZ-006`):**
  - Cassini/DE440 MOND quadrupole: Park, Hees & Famaey (2026), [`arXiv:2602.17884`](https://arxiv.org/abs/2602.17884) (DOI [`10.1103/r7n8-kw38`](https://doi.org/10.1103/r7n8-kw38)).
  - GWTC-4.0 propagation & cosmology: [`arXiv:2509.04348`](https://arxiv.org/abs/2509.04348); GWTC-5.0/TDCOSMO: [`arXiv:2612.15168`](https://arxiv.org/abs/2612.15168).
  - GW250114 Hawking area law & Kerr tests: [`arXiv:2509.08054`](https://arxiv.org/abs/2509.08054), [`arXiv:2510.01001`](https://arxiv.org/abs/2510.01001), [`arXiv:2512.01918`](https://arxiv.org/abs/2512.01918).
  - Bullet Cluster JWST lensing: Cha et al. (2025), ApJL **987**, L15, [`arXiv:2503.21870`](https://arxiv.org/abs/2503.21870).
  - Euclid DR1 ECLIPSE strong lenses: Lines et al. (2026), [`arXiv:2611.15883`](https://arxiv.org/abs/2611.15883) (DOI [`10.5281/zenodo.19654904`](https://doi.org/10.5281/zenodo.19654904)).
