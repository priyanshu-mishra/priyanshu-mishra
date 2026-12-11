# Visual Design System — The Monograph × Workbench × Field Notebook

This document defines the reusable design system powering Priyanshu Mishra's GitHub profile, custom SVG asset pipeline (`assets/source/generate_assets.py`), social previews, and future personal website alignment.

---

## 1. Design Synthesis

The approved identity combines three deliberate qualities:
- **The Monograph (Direction A — Primary Foundation):** Warm archival paper & deep ink, editorial serif display typography, generous negative space, and numbered visual plates (`01`–`06`).
- **The Field Notebook (Direction C — Editorial Voice):** Question-led project framing (*"Can multi-agent AI..."*, *"How do you keep a portfolio risk model honest..."*), an understated *"Currently Exploring"* notebook callout, and an organic interest map.
- **The Workbench (Direction B — Technical Precision):** Subtle corner registration crosshairs (`+`), faint 20–24px micro-dot drafting grids inside figure windows, monospace technical telemetry footers (`STACK · EVIDENCE · STATUS`), and a cross-domain **Workshop Systems Map**.

---

## 2. Colour Tokens & WCAG Contrast

All foreground-to-background pairs are verified for WCAG AA contrast (`≥ 4.5:1` for body/mono text, `≥ 3.0:1` for large display/graphical elements):

| Token | Light Mode (GitHub Light) | Dark Mode (GitHub Dark) | Role |
| --- | --- | --- | --- |
| `bg` (Paper / Obsidian) | `#F4F1EA` | `#161614` | Primary SVG plate canvas |
| `surface` (Plate Alt) | `#ECE8DE` | `#1F1E1B` | Inner diagram cards, spec pills |
| `ink` (Primary) | `#20211F` | `#ECEAE2` | Display name, primary diagram strokes |
| `muted` (Graphite / Stone) | `#62655D` | `#9E9C92` | Folios, technical footers, subtitles |
| `subtle` (Hairline Text) | `#87897F` | `#77756D` | Crosshairs, micro-dot grids, labels |
| `rule` (Border) | `#DAD4C8` | `#2E2D28` | Outer plate borders, section dividers |

### Restrained Project Accent System
Each flagship project carries one muted, earthy accent within the shared paper/ink system:

| Project | Accent Name | Light Hex | Dark Hex | Conceptual Motif |
| --- | --- | --- | --- | --- |
| Hero & `agentic-credit-platform` | **Terracotta** | `#B04E31` | `#E07B5B` | Lissajous harmonic surface / Parallel LangGraph + 9-check verifier DAG |
| `aegis` | **Forest** | `#3C6652` | `#5F997D` | Adaptive conformal uncertainty bands widening across 2020 regime shift |
| `Apex-Arena` | **Cobalt** | `#4361A3` | `#7090D4` | L3 order book depth bars + `x·y=k` AMM curve + 1s barrier |
| `better-with-less-demo` | **Ochre** | `#9B7330` | `#CFA154` | 1.72M specialist vs. 494M LLM scale comparison |
| `Kodu` | **Plum-Slate** | `#68577A` | `#9985B0` | Double-entry EUR ledger routing across internal, SEPA, and multi-chain rails |
| `auction-platform` | **Steel-Teal** | `#456673` | `#6F99A8` | Ascending English staircase & descending Dutch price path clearing intersection |

---

## 3. Typography

- **Inside SVG assets:**
  - Display Serif: `'Instrument Serif', Georgia, 'Times New Roman', serif` (author name & monogram)
  - Body / UI Sans: `'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif`
  - Technical Monospace: `'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace`
- **Inside `README.md`:** Native GitHub Flavoured Markdown typography. All substantive copy, project descriptions, metrics, and links live in real Markdown (never baked exclusively into images).

---

## 4. Asset Architecture & Reproducibility

```text
assets/
├── identity/
│   ├── hero-light.svg            # 896×300 asymmetric hero + Lissajous study
│   ├── hero-dark.svg
│   ├── monogram-light.svg        # 96×96 PM monogram
│   └── monogram-dark.svg
├── projects/
│   ├── agentic-credit-platform-{light,dark}.svg   # 432×172 schematic plates
│   ├── aegis-{light,dark}.svg
│   ├── apex-arena-{light,dark}.svg
│   ├── better-with-less-{light,dark}.svg
│   ├── kodu-{light,dark}.svg
│   └── auction-platform-{light,dark}.svg
├── illustrations/
│   └── systems-map-{light,dark}.svg               # 896×200 cross-domain map
├── previews/
│   ├── social-preview.svg        # 1280×640 Open Graph source
│   └── social-preview.png        # 1280×640 rasterized for GitHub Settings
└── source/
    └── generate_assets.py        # Single reproducible Python generator
```

**Regenerating all assets:**
```bash
python3 assets/source/generate_assets.py
```

**GitHub Light/Dark rendering pattern:**
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/identity/hero-dark.svg">
  <img alt="Descriptive alt text" src="assets/identity/hero-light.svg" width="100%">
</picture>
```

---

## 5. Integrity & Accessibility Rules

1. **Conceptual vs. empirical clarity:** Every project plate is explicitly marked `SCHEMATIC` so conceptual diagrams are never mistaken for measured research plots. Measured figures appear only in Markdown prose backed by verified repository outputs.
2. **Zero third-party runtime dependencies:** No external badge servers, no visitor counters, no hosted stat-card APIs. The profile renders 100% reliably from the repository itself.
3. **Meaningful `alt` and `aria-label` attributes** on every SVG and `<img>`.
