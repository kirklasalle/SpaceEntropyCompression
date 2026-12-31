# Pull Request Merge & Website Deployment Brief (2026-12-31)

**Source Branch:** `research/candidate-a-validation-linear`  
**Target Branch:** `main` (linear history required)  
**Principal Investigator:** Kirk LaSalle  

---

## 1. Recommended Pull Request Title & Description

**PR Title:**
```text
Complete Dec 2026 dual-candidate real-data program: Option-3 CUDA SPARC fit, live Gaia DR4 + triples/Cassini, JWST Bullet Cluster lensing, and Candidate B v2-A-box / v2-B / v3 readiness
```

**PR Summary Body:**
- **Epistemic Invariant (`candidate_confirmed: false` across all artifacts):** Preserves every frozen preregistration, all 7 SHA-256 provenance-locked scripts, `SEALED_candidate_b_outcome_values_2026-12-25.md` (`e8939fcd…1dff3`), and the locked SPARC manuscript build (`results/real_data_v1/manuscript_build.json`). Neither Candidate A nor Candidate B is empirically confirmed.
- **2025–2026 Cited Reference Catalogue & Content-Addressed Data Library (`Track 1`):**
  - `256`-entry primary 2025–2026 findings catalogue (`0` QA warnings, `0` redirect URLs, `0` blinding leaks).
  - `34` cataloged datasets (`21 existing_holding`, `13 planned`) synchronized byte-for-byte between `knowledgebase/library/data_catalog.json` and `emergent_matter_model/src/emrf/data/data_catalog.json`.
  - `65/65` managed holdings verified in `ContentAddressedStore` (`DataLibrary.verify(): healthy=True`) and validated via cryptographic restore drill `knowledgebase/library/drills/restore-2026-12-31.json`.
- **Candidate A — Option 3 CUDA SPARC Fit, Gaia DR4 Wide Binaries + Triples/Cassini & Bullet Cluster JWST Strong Lensing (`Action 1A/1B`, `Action 2`, `Track 3`):**
  - **Option 3 Amendments 2–3 & Action 1B SPARC Fit:** Passed all model-only gates (`V1` `6.00e-4`, `V3` `1.21e-3`, `V3b` `1.05e-15`), executed full CUDA `float64` + exact TRF SPARC fit (`1aaa2ac3…2fe6`, pre-velocity `V3b = 5.33e-14`), reporting quantitative **rejection** on both the 10-galaxy primary sample (`ΔQ_cons = 263.53–307.78 > 45.31`) and 6-galaxy CO sample (`254.65–345.78 > 32.91`).
  - **Live ESA Gaia DR4 Wide-Binary Mixture Test (`24d41f21…7556`) & `P > 20 yr` Hierarchical-Triple / Cassini Consistency (`7ea58b5b…1f5`):** Vetoed `6,826` (35.7%) DR4 NSS inner multiples; Mardling–Aarseth + DR4 PM-noise forward model explains `59.3%` of the post-NSS `low_test` boost at joint best-fit `f_star = 0.125` (`146%` at Tokovinin `f_star = 0.28`), while smooth unscreened EFE without triples stands in `4.20σ` tension with the 2026 Cassini/DE440 `≤ 2%` quadrupole bound.
  - **Bullet Cluster 146-Image JWST Strong-Lensing Test (`53b88644…2d8c`):** Across `55` conjugate families (`146` JWST images, including `34` Western Subcluster images offset by `47.7"` from the Chandra X-ray Mach cone), collisionless BCG centroids (`RMS = 2.16"`, `BIC = 715.0`) decisively reject local 85:15 baryon-proportionate (`ΔBIC = +4230.1`) and pure X-ray gas (`ΔBIC = +4671.2`) centroids (`M4` fitted gas/BCG ratio `0.000` vs `5.667` visible baryons).
- **Candidate B — Exact 6-Flavor Quark-Box `v2-A-box`, Live 5-Archive `v2-B`, and Blinded `v3` Resonant `X -> HH / HY` Readiness (`Action 3A/3B`, `Track 2`):**
  - **`v2-A-box` (`21d0d80e…1ac70`):** Exact Passarino–Veltman 6-flavor `gg -> ZZ` quark-box continuum interference (`2/12` core, `3/12` wide tighter than ATLAS global-`μ` bounds; `6/12` net destructive interference).
  - **Live `v2-B` (`d5822a5c…c16e`):** Evaluated 5 browser-downloaded HEPData archives (`ins3124422` 2D `HH` `κ_lo = 0.86712` across `12/12` points via exact `g_000/g_SM = κ^3`; `ins3183548` off-shell `ZZ+WW` `κ_lo = 0.80076`; `156805` ATLAS NSBI `κ_lo = 0.68886`; `ins2942928` heavy `H -> ttbar` `357.00 / 374.95 GeV` at `(1000, 300)`).
  - **`v3` Resonant `HH/HY` Readiness (`3a321031…4271` / `24550531…711e`):** Exact scalar partial-width sum rule verified to `8.32e-15`; NWA-gated (`Γ/M <= 2%`) synthetic Tier-2/Tier-3 verification passed; maps single-peak (`148.12 fb` `H1@306.1 GeV` at `(1000, 300)`, `55.86 fb` `H2@318.7 GeV` at `(100, 300)`) vs. dense-tower (`6.62 fb` max peak / `129.27 fb` inclusive at `(10, 300)`) cascades across 8 INSPIRE-verified HEPData records.

---

## 2. Cryptographic Provenance & Verification Gate Summary

- **Registered CLI Commands:** `78` (`emrf doctor` healthy; CLI & REST v2 reference docs regenerated via `tools/generate_docs_reference.py --check`).
- **Knowledge Graph Parity:** `124` nodes, `148` edges synchronized across `knowledgebase/GRAPH_MEMORY.json` and `emergent_matter_model/src/emrf/knowledge/graph_memory.json`.
- **7 Provenance-Locked Scripts:** `git diff --exit-code` clean across all 7 locked modules, all frozen preregistrations, `SEALED_candidate_b_outcome_values_2026-12-25.md`, and `paper/sparc_horizon_test.*`.

---

## 3. Public Observatory Website Deployment (`spaceentropycompresion.com`)

- **Hydrated Source Root:** `D:\Projects\Websites\spaceentropycompresion.com`
- **Ready-to-Upload Deployment Archive:** `D:\Projects\Websites\spaceentropycompresion_deploy_2026-12-31.zip`
- **Architecture:** Pure zero-build static HTML5 / CSS3 / Vanilla ES6 + Canvas 3D + KaTeX + `.htaccess` security/caching headers (zero server runtime required; works directly on Apache/cPanel, Nginx, Cloudflare Pages, Netlify, or GitHub Pages).
- **Deployment Steps:**
  1. Upload and extract `spaceentropycompresion_deploy_2026-12-31.zip` into the web root (`public_html/`) of `spaceentropycompresion.com` (or deploy `D:\Projects\Websites\spaceentropycompresion.com` directly via Cloudflare Pages / Netlify).
  2. Verify `/index.html`, `/candidate-a.html`, `/candidate-b.html`, `/regimes-and-dr4.html`, `/catalogue.html`, `/methodology.html`, and `/data/emrf_research_bundle.json` over HTTPS.
