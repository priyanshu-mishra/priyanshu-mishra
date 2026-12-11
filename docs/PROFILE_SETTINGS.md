# Native GitHub Profile Settings & Publishing Checklist

Because GitHub profile metadata, pinned repositories, and repository creation require authenticated account actions (and you requested no publishing/merging without your explicit approval), follow this exact checklist once you are ready to go live.

---

## 1. Native GitHub Profile Settings (`github.com/settings/profile`)

| Setting | Current Value | Recommended Value | Notes |
| --- | --- | --- | --- |
| **Name** | `Priyanshu Mishra` | `Priyanshu Mishra` | Keep as-is. |
| **Bio** (max 160 chars) | *(empty)* | `Engineer by training, builder by nature. Exploring software, AI, financial markets, mathematics, and design.` | **107 chars.** Warm, concise, zero buzzwords. |
| **Company** | `Frankfurt School of Finance and Management \| New York University` | `Frankfurt School · NYU` *(or keep full)* | Tighter on mobile sidebars while preserving both affiliations. |
| **Location** | `Frankfurt am Main, Germany` | `Frankfurt am Main, Germany` | Keep as-is. |
| **Website** | `www.priyanshumishra.com` | `https://priyanshumishra.com` | Fixes missing `https://` protocol. |
| **Social accounts** | LinkedIn, X, Instagram | LinkedIn (`priyanshu-mishra-`), X (`PriyanshuM_`) *(keep Instagram if photography-focused)* | Verified links only; no phone number or private email. |

---

## 2. Pinned Repositories Strategy (6 Slots)

Update via **Profile → Customize your pins**:

1. **`agentic-credit-platform`** — Multi-agent credit research + deterministic Python `Decimal` kernel (Flagship AI + Systems).
2. **`aegis`** — Adaptive conformal risk forecasting audited walk-forward across 1,712 days (Flagship Quant Research).
3. **`Apex-Arena`** — Deterministic Rust L3 order book + `revm` AMM + Hawkes chaos engine (Flagship Systems + Simulation).
4. **`better-with-less-demo`** — PyTorch small-specialist vs. LLM replication + 17-scene web programme (Flagship NLP + Craft). *(Update repo description from `"Live Demo Link"` first!)*
5. **`Kodu`** — Hybrid P2P payments with PostgreSQL double-entry EUR ledger + multi-chain settlement (Flagship Product + Infrastructure).
6. **`auction-platform`** — Real-time First-Price, Vickrey, English, and Dutch auction simulator (Mechanism Design + Full-Stack). *(Alternative: `priyanshumishra.com` once refreshed, or `Ad-Recommendation-System` once its README placeholder is fixed.)*

**Unpin:** `Capstone-2023` (design-doc only, no code) and `Veritas` (2020 archive—still featured cleanly in the README's *Other Explorations* table).

---

## 3. Publishing `priyanshu-mishra/priyanshu-mishra`

The special profile repository does not exist yet. Once you approve this redesign:

1. Create a new **public** repository on GitHub named exactly **`priyanshu-mishra`** (under `priyanshu-mishra/priyanshu-mishra`). Do not initialize it with a default README.
2. From this local workspace (`/Users/priyanshum/.gemini/antigravity/scratch/github-workshop-redesign`), push the approved branch or merge to `main` and push:
   ```bash
   git remote add origin https://github.com/priyanshu-mishra/priyanshu-mishra.git
   git checkout -b main
   git merge --ff-only redesign/monograph-workshop
   git push -u origin main
   ```
   *(Optional: if you prefer keeping `docs/` and `previews/` out of the public profile repo, you can push a clean branch containing only `README.md` and `assets/`—or keep `docs/` as transparent workshop process documentation.)*
3. **Upload Social Preview:** In `priyanshu-mishra/priyanshu-mishra → Settings → General → Social preview → Edit`, upload `assets/previews/social-preview.png` (`1280 × 640`).
4. **Verify live rendering:** Open `https://github.com/priyanshu-mishra` in both GitHub Light and GitHub Dark themes on desktop and mobile.
