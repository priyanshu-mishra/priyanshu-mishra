# GitHub Profile & Portfolio Audit — `priyanshu-mishra`

**Audit date:** 2026-12-11  
**Scope:** Public GitHub profile (`https://github.com/priyanshu-mishra`), all 20 public repositories, GitHub Pages deployments, and personal website (`https://priyanshumishra.com`).  
**Privacy note:** Only publicly accessible endpoints and public repositories were inspected. No private repositories, private credentials, or private contact details were accessed.

---

## 1. Executive Summary

### Verified State
Your recent engineering and research output (late 2025 through December 2026) is substantially stronger, deeper, and more cohesive than what a first-time visitor currently sees on your GitHub profile:

1. **No profile README exists.** The special repository `priyanshu-mishra/priyanshu-mishra` does not exist yet. Visitors land directly on a bare repository pin grid with no framing, context, or editorial curation.
2. **Profile bio is empty (`bio: null`).** Aside from your name, Frankfurt location, and school affiliation, there is no one-line introduction.
3. **Your strongest 2026 project is not pinned.** `agentic-credit-platform` (updated 2026-12-09, 364 automated pytest cases + 10 Playwright E2E tests, live interactive site) is absent from your six pinned slots, while `Capstone-2023` (which contains only a PDF, an Excel sheet, and a 2-line README with no code) occupies a pinned slot.
4. **High-signal projects are obscured by missing or placeholder metadata.** `better-with-less-demo` (a full PyTorch NLP replication + 17-scene interactive web programme) has the description `"Live Demo Link"` and zero topics. `auction-platform` (Next.js 16 + Socket.IO + Prisma real-time auction simulator) has no description, no topics, and no license. `Ad-Recommendation-System` has no description, no topics, and a `yourusername` placeholder in its clone command.
5. **Naming collision across two flagship repositories.** Both `aegis` (empirical conformal risk forecasting) and `agentic-credit-platform` (multi-agent institutional credit research) present themselves as **Aegis** in their READMEs and descriptions, which will confuse visitors clicking between them.
6. **Personal website (`priyanshumishra.com`) is out of sync.** Last updated in September 2024, it still uses the tagline *"an engineer on my quest to becoming a polymath"*, dark-only `gray-900` styling, and features only 2023 NYU/TCS work—omitting all 2025–2026 Frankfurt FinTech, AI, and systems projects.

---

## 2. Native GitHub Profile Audit

### Verified Findings (`GET /users/priyanshu-mishra` + Profile HTML)

| Field | Current Value (Verified) | Assessment |
| --- | --- | --- |
| **Display Name** | `Priyanshu Mishra` | Good. Clear and consistent. |
| **Bio** | `null` (empty) | **Gap.** Missed opportunity for immediate 10-second framing. |
| **Company / Affiliation** | `Frankfurt School of Finance and Management \| New York University` | Accurate, slightly long; consider keeping or tightening to `Frankfurt School · NYU`. |
| **Location** | `Frankfurt am Main, Germany` | Accurate and clear. |
| **Website (`blog`)** | `www.priyanshumishra.com` | **Minor bug:** Missing `https://` scheme; works on GitHub UI via implicit prefix, but canonical `https://priyanshumishra.com` is cleaner for parsers and crawlers. |
| **Social Links** | LinkedIn (`priyanshu-mishra-`), X (`PriyanshuM_`), Instagram (`priyanshu.mishra_`) | All verified. Consider whether Instagram should remain on GitHub (fine if photography-focused, optional otherwise). |
| **Email** | `null` (not publicly listed) | Appropriate for privacy unless you want a dedicated public contact alias. |
| **Hireable** | `true` | Active. |
| **Profile README repo** | `priyanshu-mishra/priyanshu-mishra` **does not exist** | **Primary gap.** Must be created to host the redesigned profile. |
| **Pinned Repositories (6)** | `Apex-Arena`, `aegis`, `priyanshumishra.com`, `Veritas`, `Kodu`, `Capstone-2023` | **Misaligned.** Missing `agentic-credit-platform` and `better-with-less-demo` / `Ad-Recommendation-System`; `Capstone-2023` has no code in the repo. |
| **Public Repos / Followers** | 20 public repos, 5 followers, 1 following | Account created 2017-08-25; active through 2026-12-09. |

### Proposed Profile Changes
- Create `priyanshu-mishra/priyanshu-mishra` with the approved Workshop README and custom SVG assets.
- Set Bio (≤160 chars), e.g.: `Engineer by training, builder by nature. Exploring software, AI, financial markets, mathematics, and design.` (107 chars).
- Normalize Website URL to `https://priyanshumishra.com`.
- Update the 6 pinned repositories (see Section 5).

---

## 3. Complete Public Repository Inventory (20 Repositories)

### Tier 1 — Flagship Original Work (High Technical Substance & Presentation)

| Repository | Updated | Primary Lang | Live Site (HTTP 200) | License | Topics | Verified Audit Findings |
| --- | --- | --- | --- | --- | --- | --- |
| **`agentic-credit-platform`** | 2026-12-09 | TypeScript (UI) + Python (Backend) | [GitHub Pages](https://priyanshu-mishra.github.io/agentic-credit-platform/) | MIT | 8 topics | **Strongest recent systems+AI build.** LangGraph 5-stage parallel credit research + Python `Decimal` SEC EDGAR/ESEF XBRL kernel + 9-check deterministic verifier + SHA-256 human approval gate. 364 pytest + 10 Playwright tests. Transparently labels `[SYNTHETIC PORTFOLIO]`, `[SYNTHETIC SAMPLE]`, and `PLACEHOLDER SIMULATION`. **Issue:** Uses `# Aegis` title, colliding with `aegis` repo. Not currently pinned. |
| **`aegis`** | 2026-11-04 | Python | [GitHub Pages](https://priyanshu-mishra.github.io/aegis/) | MIT | 16 topics | **Exemplary quantitative research repo.** Adaptive Conformal Inference (ACI) around volatility/VaR/ES forecasts, audited walk-forward across 1,712 unseen trading days (2020–2026), 201 offline tests, nightly CI refresh, dark/light SVG charts, honest reporting of null results (FOMC text added nothing; FHS matched accuracy). Already pinned. |
| **`Apex-Arena`** | 2026-11-17 | TypeScript (Web) + Rust (Core) + Python (SDK) | [GitHub Pages](https://priyanshu-mishra.github.io/Apex-Arena/) | **None** (README badge says MIT, no root `LICENSE` file detected by API) | 14 topics | **Standout systems + simulation build.** Deterministic Rust fixed-point L3 order book + embedded `revm` 19.7 AMM + Markov-Hawkes chaos engine + PyO3/MCP agent bridge + Next.js 15 / WebGL / WASM workstation. 5/5 identical SHA-256 determinism proof. **Issue:** Missing root `LICENSE` file so GitHub API reports `license=None`. Already pinned. |
| **`better-with-less-demo`** | 2026-11-28 | TypeScript + Python/PyTorch | [GitHub Pages](https://priyanshu-mishra.github.io/better-with-less-demo/) | **None** | **0 topics** | **Hidden gem.** *Better with Less Studio* (collaborative NLP project, Nov 2026): PyTorch replication of JPMorgan's small-specialist vs. LLM financial transaction paper + 17-scene interactive web programme (reader & presenter modes), Colab notebook, provenance tags on every metric. **Critical metadata issue:** Repo description is literally `"Live Demo Link"`, zero topics, no license. |
| **`Kodu`** | 2025-10-13 | TypeScript | None | **None** | **0 topics** | **Strong product + payments architecture build.** Hybrid P2P payment app bridging EUR double-entry PostgreSQL ledger (Supabase), simulated/linked bank rails, and Thirdweb multi-chain crypto settlement (`EUR_INTERNAL`, `BANK_TRANSFER`, `ONCHAIN_DIRECT`, `CRYPTO_TO_FIAT`). 420-line README with Mermaid architecture diagrams. **Issues:** No license, no topics, no live preview/screenshots in README, description is terse (`"P2P Payment Defi/TradFi App"`). |

### Tier 2 — Substantive Secondary Projects & Breadth Demonstrators

| Repository | Updated | Primary Lang | Live Site | License | Topics | Verified Audit Findings |
| --- | --- | --- | --- | --- | --- | --- |
| **`auction-platform`** | 2025-12-01 | TypeScript | None | **None** | **0 topics** | Full-stack real-time auction simulator (First-Price, Vickrey/SPA, English with anti-sniping, Dutch) built with Next.js 16, Socket.IO, Prisma, SQLite, `Decimal.js`, and classroom simulation mode. Great evidence of **economics + mechanism design + real-time web engineering**. **Issues:** No repo description, no topics, no license. |
| **`Ad-Recommendation-System`** | 2024-10-02 | Jupyter Notebook / Python | None | **None** | **0 topics** | Real Two-Tower neural network implementation (`train_model.py`, `inference_service.py`, `.keras` models, FastAPI) exploring YouTube/Instagram-style retrieval. **Issues:** No repo description, no topics, no license; README has `git clone https://github.com/yourusername/ad-recommendation-system.git` placeholder and wrong `cd .../backend` path (files are at repo root); `ad-rec-frontend` is a submodule pointer. |
| **`Design-Innovation-NYUAD`** | 2025-02-08 | C++ | None | MIT | **0 topics** | **Hardware & embedded breadth.** Custom PCB design (`PCB.jpeg`, schematics, 3D CAD models) and embedded C++ firmware for an NYU Abu Dhabi bicycle light & thermometer hardware project. **Issues:** Completely missing `README.md` (`readme=None`) and missing repo description. |
| **`Veritas`** | 2024-09-21 | HTML / JS | [Wix Landing Page](https://ss11077.wixsite.com/veritas) (HTTP 200) | **None** | 4 topics | Chrome extension built for Mozilla MVP Lab Summer 2020 (offered a place in Mozilla Open Lab 2020) to compare news bias across the political spectrum. Shows early civic-tech / product initiative. Currently pinned (2 stars), though README is brief (18 lines) and Chrome Web Store / Loom links may age. |
| **`priyanshumishra.com`** | 2024-09-21 | TypeScript | [priyanshumishra.com](https://priyanshumishra.com) (HTTP 200) | **None** | **0 topics** | Personal Next.js + Tailwind portfolio website. Currently pinned. **Issues:** `homepage` field is `None` in GitHub metadata (URL only written in description), no license, no topics, content is ~2 years behind current work. |

### Tier 3 — Smaller Experiments, Learning Notebooks & Archives

| Repository | Updated | Primary Lang | Fork? | Verified Audit Findings |
| --- | --- | --- | --- | --- |
| **`Capstone-2023`** | 2022-09-09 | None | No | **Currently pinned**, yet contains only `CapstoneDesignDoc - pm3013.pdf`, `Project Management.xlsx`, `LICENSE` (GPL-3.0), and a 2-line stub README (`# Capstone-2023`). Valuable as robotics/RLHF academic history, but should be unpinned unless code + full documentation are added. |
| **`Simple-Brain`** | 2024-10-20 | Jupyter Notebook | No | Clean 72-line README + TensorFlow/Keras Fashion MNIST tutorial notebook inspired by NVIDIA's *Building a Brain in 10 Minutes*. Early ML learning artifact; fine as a public archive, not a flagship item. |
| **`Colour_to_BW`** | 2020-04-28 | Python | No | Simple 2020 Pillow grayscale image conversion script with clear 20-line README and MIT license. Early scripting artifact. |

### Tier 4 — Forks, Duplicates & Empty Stubs (Cleanup / De-emphasis Candidates)

| Repository | Fork? | Verified Audit Findings | Recommended Action (Manual, Pending Approval) |
| --- | --- | --- | --- |
| **`Portfolio-test`** | No | Duplicate staging version of `priyanshumishra.com` deployed at `portfolio-website-phi-gray.vercel.app`. **Contains unresolved Git merge conflict markers (`<<<<<<< HEAD` / `=======` / `>>>>>>> origin/main`)** in `README.md`. | Archive or make private (do not delete without explicit intent), or clean up conflict markers. |
| **`FSMFS`** | No | Empty stub: only `LICENSE` (MIT) and 3-line `README.md` (`Five Star Means Five Star`). | Archive or keep unfeatured. |
| **`bypass-paywalls-chrome`** | No | Empty stub: only 2-line `README.md`, no source files. Also potentially sensitive/off-brand for a professional engineering profile. | Consider archiving or making private. |
| **`ML_learning_machines`** | **Yes** | Fork of *Learning Machines: Companion Notebooks*. No custom description. | Leave unfeatured in profile README. |
| **`Quant-Dev-Resources`** | **Yes** | Fork of `Quant-Developers-Resources`. | Leave unfeatured in profile README. |
| **`forage-jpmc-swe-task-1`** | **Yes** | Fork of JPMC Forage starter repo (2-line README). | Leave unfeatured in profile README. |
| **`algorithm-visualizer`** | **Yes** | Fork of `algorithm-visualizer` (2020). | Leave unfeatured in profile README. |

---

## 4. Portfolio Themes That Emerge Naturally From the Work

Rather than grouping by programming language, the verified repositories cluster organically into four authentic intellectual domains:

1. **Intelligent Systems** — `agentic-credit-platform`, `better-with-less-demo`, `Ad-Recommendation-System`
2. **Markets, Risk & Mechanism Design** — `aegis`, `Apex-Arena`, `auction-platform`
3. **Products & Financial Infrastructure** — `Kodu`, `Veritas`
4. **Hardware, Robotics & Early Explorations** — `Design-Innovation-NYUAD`, `Capstone-2023`, `priyanshumishra.com`, `Colour_to_BW`

*(Notice how these four collections naturally communicate breadth across AI, quantitative risk, systems/Rust, economics, payments, embedded hardware, robotics, and design—without ever having to announce "I am multidisciplinary.")*

---

## 5. Pinned Repository Recommendation (6 Slots)

### Current Pins vs. Recommended Pins

| Slot | Current Pin | Recommended Pin | Rationale |
| --- | --- | --- | --- |
| 1 | `Apex-Arena` | **`agentic-credit-platform`** | Flagship 2026 multi-agent + deterministic financial systems build; 364 tests; live site. |
| 2 | `aegis` | **`aegis`** | Flagship empirical quantitative research project; nightly CI; 1,712-day walk-forward study. |
| 3 | `priyanshumishra.com` | **`Apex-Arena`** | Flagship Rust/revm/WASM market simulation & AI trading benchmark; live interactive site. |
| 4 | `Veritas` | **`better-with-less-demo`** | High-craft NLP replication + 17-scene interactive programme; live site (once description is updated from `"Live Demo Link"`). |
| 5 | `Kodu` | **`Kodu`** | Product + payments infrastructure (EUR double-entry ledger + multi-chain settlement). |
| 6 | `Capstone-2023` | **`auction-platform`** *(or `Ad-Recommendation-System` / `priyanshumishra.com`)* | **`auction-platform`** adds mechanism design & real-time full-stack engineering with zero broken README links; alternatively **`priyanshumishra.com`** once refreshed, or **`Ad-Recommendation-System`** once its README placeholder is fixed. |

---

## 6. Personal Website Audit (`priyanshumishra.com`)

### Verified Findings
- **Stack:** Next.js App Router, React, TypeScript, Tailwind CSS (`Inter` + `Calistoga` serif, dark-only `bg-gray-900 text-white`).
- **Content age:** Last repo update `2024-09-21`. Features 2023 NYU Capstone (RLHF autonomous navigation with ROS2/TD3/3D LiDAR) and 2023 TCS Global Engineering Internship.
- **Tone mismatch with new direction:**
  - Meta description & hero explicitly state: *"an engineer on my quest to becoming a polymath"* — directly contradicts the new *"show, don't announce"* philosophy.
  - Uses casual emoji headers (`"Probably Building Something Cool 😎"`, `"Hey there! 👋"`) and a repeating scrolling ticker of 14 buzzwords (`Engineering · Data · Design · Finance · AI · Research · Photography · UI/UX · Music · Creative · Cloud · Robotics · Analysis · Cinematography`).
- **Strategic relationship going forward:**
  - **GitHub** = *The Independent Workshop* (active technical index, code, reproducible studies, architecture, live interactive demos).
  - **`priyanshumishra.com`** = *The Broader Studio & Notebook* (long-form project case studies, photography, music composition/production, writing, and personal story), aligned visually with the warm neutral palette and restrained editorial typography chosen for GitHub.

---

## 7. Key Risks & Discrepancies to Resolve Before Publishing

1. **Clarify the "Aegis" name collision** in the profile README: refer to `agentic-credit-platform` as **Agentic Credit Platform** (noting its internal Aegis engine only if needed, or keeping the repo title clear) and `aegis` as **Aegis** (*Conformal Portfolio Risk*) so visitors immediately see they are two distinct projects.
2. **Preserve empirical honesty everywhere:**
   - Never describe `agentic-credit-platform` as a production investment system; keep the distinction between real SEC/ESEF filings and synthetic portfolio/RAG/placeholder benchmark sandboxes.
   - Cite only verified figures from `aegis` (`95.0%` coverage across 1,712 out-of-sample days, `0.93%` 99% VaR breach rate vs `1.93%` RiskMetrics) and `better-with-less-demo` (clearly noting synthetic benchmark replication).
3. **Repository-level quick wins** (to be proposed in detail in Phase 4, not modified without your approval):
   - Update `better-with-less-demo` description & topics.
   - Add descriptions, topics, and `LICENSE` files where missing (`Apex-Arena`, `Kodu`, `auction-platform`, `Ad-Recommendation-System`, `better-with-less-demo`).
   - Fix `yourusername` in `Ad-Recommendation-System` README and add a README to `Design-Innovation-NYUAD`.
   - Archive or clean up `Portfolio-test` (merge conflict markers).
