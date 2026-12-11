# Personal Website Alignment Proposal — `priyanshumishra.com`

**Status:** Proposal only (the `priyanshumishra.com` repository has not been modified).  
**Goal:** Align your GitHub profile and personal website into a single, unmistakable personal identity where each platform plays its natural role.

---

## 1. Division of Roles

| Dimension | GitHub (`github.com/priyanshu-mishra`) | Personal Website (`priyanshumishra.com`) |
| --- | --- | --- |
| **Role** | **The Independent Workshop** — technical index, code, reproducible studies, interactive demos, system schematics. | **The Studio & Notebook** — long-form project case studies, essays/notes, photography gallery, music/audio pieces, and full story. |
| **Visitor Intent** | Fast technical evaluation & code exploration (10 seconds to first repo click). | Deeper exploration of how you think, write, design, and create beyond code. |
| **Update Cadence** | Continuously reflects active engineering & research repositories. | Curated case studies and selected creative work. |

---

## 2. Verified Gaps on the Current `priyanshumishra.com`

1. **Outdated content (Sept 2024):** Highlights only the 2023 NYU RLHF Robotics Capstone and 2023 TCS internship. None of your 2025–2026 Frankfurt work (`agentic-credit-platform`, `aegis`, `Apex-Arena`, `better-with-less-demo`, `Kodu`, `auction-platform`) appears.
2. **Tone conflict:** The hero and `<meta name="description">` currently read *"an engineer on my quest to becoming a polymath"*, paired with `"Probably Building Something Cool 😎"`, `"Hey there! 👋"`, and a 14-word scrolling buzzword marquee. This clashes with the grounded *"show, don't announce"* voice of your redesigned GitHub.
3. **Visual disconnect:** Dark-only `bg-gray-900` + `Calistoga` serif vs. the new warm archival paper (`#F4F1EA`) / obsidian (`#161614`) Monograph × Workbench palette.

---

## 3. Recommended Refresh Plan (When You're Ready)

1. **Adopt the shared Monograph × Workbench palette & light/dark toggle:**
   - Default to warm paper `#F4F1EA` + ink `#20211F` with an optional obsidian `#161614` dark mode (using CSS variables in `globals.css`).
   - Replace `Calistoga` with `Instrument Serif` (display) + `Inter` (body) + `IBM Plex Mono` (metadata/indices) via `next/font/google`.
2. **Replace the polymath tagline & buzzword marquee** with the concise Monograph opening:
   - Hero: *"Priyanshu Mishra — Engineer by training. Builder by nature."*
   - Reuse the Lissajous harmonic SVG (or an interactive HTML Canvas version that responds subtly to cursor phase `δ`).
3. **Promote 4–6 structured Case Studies** linking directly to the live GitHub Pages apps (`agentic-credit-platform`, `aegis`, `Apex-Arena`, `better-with-less-demo`, `Kodu`, plus the 2023 RLHF Robotics Capstone as a visual engineering case study).
4. **Add a dedicated "Offline / Creative" section** for **Photography** (contact-sheet grid) and **Music Composition & Production** (embedded audio snippets)—areas that belong naturally on `priyanshumishra.com` rather than crowding GitHub.
5. **Update GitHub metadata:** Set `priyanshumishra.com`'s GitHub `homepage` field to `https://priyanshumishra.com` and archive `Portfolio-test`.
