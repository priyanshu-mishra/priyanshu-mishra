# Visual & Technical Quality Assurance Report

**Date:** 2026-12-11  
**Branch:** `redesign/monograph-workshop`  
**Preview file:** [`previews/profile-preview.html`](../previews/profile-preview.html)

---

## 1. Visual Rendering Verification (Headless Chrome Captures)

Rendered previews were captured and visually inspected across GitHub Light and GitHub Dark themes:
- **1440px Desktop — Light:** [`previews/qa-1440-light.png`](../previews/qa-1440-light.png) — Verified asymmetric hero framing, Lissajous harmonic alignment, 2-column Selected Work plate balance, readable spacing, and hairline consistency.
- **1440px Desktop — Dark:** [`previews/qa-1440-dark.png`](../previews/qa-1440-dark.png) — Verified warm obsidian (`#161614`) plates blend seamlessly into GitHub's `#0d1117` dark canvas without harsh white boxes.
- **390px Mobile — Light:** [`previews/qa-390-light.png`](../previews/qa-390-light.png) — Verified single-column vertical flow and legibility of SVGs and project copy.
- **1280×640 Social Preview:** [`assets/previews/social-preview.png`](../assets/previews/social-preview.png) — Visually inspected pixel-exact Open Graph rendering.

### Defects Caught & Fixed During QA
1. **Social preview rasterization crop (`qlmanage` vs. headless Chrome):** Initial macOS `qlmanage` rasterization zoomed/cropped the SVG; switched to headless Chrome `--window-size=1280,640` and verified the exact full-bleed `1280 × 640` PNG visually.
2. **Light Terracotta small-text contrast:** Initial `#C45D3E` on `#F4F1EA` measured `3.74:1` (AA-Large only). Refined Light Terracotta to `#B04E31`, raising contrast to **`4.68:1` (WCAG AA)** across all text sizes while preserving the warm earthy hue.
3. **Mobile preview container padding:** Tightened `.shell.vp-390` in `previews/profile-preview.html` to `max-width: 390px` so the local 390px simulator has zero right-edge overflow.

---

## 2. Asset & SVG Integrity

- **19 / 19** generated SVG files in `assets/` validated cleanly via Python `xml.etree.ElementTree` (strict well-formed XML).
- **16 / 16** local asset references (`src` and `srcset`) in `README.md` exist on disk and resolve cleanly.
- Lightweight payloads: project plates are `7.1 KB – 9.4 KB`; systems map is `20 KB`; Lissajous hero is `40.9 KB`. Zero external runtime dependencies or third-party badge servers.

---

## 3. Link & Accuracy Verification

- **Repository & Live Site URLs (18 / 18):** All 12 GitHub repository links, all 4 GitHub Pages live demos (`agentic-credit-platform`, `aegis`, `Apex-Arena`, `better-with-less-demo`), `https://priyanshumishra.com`, and `https://x.com/PriyanshuM_` returned `HTTP/2 200`.
- **LinkedIn URL (`https://www.linkedin.com/in/priyanshu-mishra-/`):** Verified directly from your live GitHub profile HTML (returns `HTTP/2 405` to automated `HEAD` requests per LinkedIn bot policy, opens normally in browser).
- **Factual & Integrity Check:**
  - `agentic-credit-platform` is clearly distinguished from `aegis`, accurately states real SEC EDGAR / ESEF XBRL filings (`UPS`, `VOD`, `CMCSA`), and explicitly notes synthetic portfolio/RAG sandboxes and placeholder benchmarks.
  - `aegis` cites only verified README figures (`95.0%` coverage across 1,712 unseen trading days, `0.93%` 99% VaR breach rate vs. `1.93%` RiskMetrics).
  - `better-with-less-demo` explicitly notes collaborative replication on a synthetic 5,000-merchant benchmark.
  - Zero private repositories, zero private contact details, zero fabricated metrics or screenshots.

---

## 4. WCAG 2.1 Colour Contrast Matrix

| Pair | Ratio | Grade |
| --- | --- | --- |
| Light Ink (`#20211F`) / Paper (`#F4F1EA`) | `14.33:1` | **AAA** |
| Light Muted (`#62655D`) / Paper (`#F4F1EA`) | `5.26:1` | **AA** |
| Light Terracotta (`#B04E31`) / Paper (`#F4F1EA`) | `4.68:1` | **AA** |
| Light Forest (`#3C6652`) / Paper (`#F4F1EA`) | `5.79:1` | **AA** |
| Light Cobalt (`#4361A3`) / Paper (`#F4F1EA`) | `5.35:1` | **AA** |
| Dark Bone (`#ECEAE2`) / Obsidian (`#161614`) | `15.04:1` | **AAA** |
| Dark Muted (`#9E9C92`) / Obsidian (`#161614`) | `6.58:1` | **AA** |
| Dark Terracotta (`#E07B5B`) / Obsidian (`#161614`) | `6.17:1` | **AA** |
| Dark Forest (`#5F997D`) / Obsidian (`#161614`) | `5.47:1` | **AA** |
| Dark Cobalt (`#7090D4`) / Obsidian (`#161614`) | `5.72:1` | **AA** |
