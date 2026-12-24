# Forensic Audit & Valuation Calibration Showcase: Power Utility + AI-Compute Synergy Case

**[English](./showcase_utility_energy_audit.md) | [简体中文](./showcase_utility_energy_audit_CN.md)**

> **Educational Demonstration Notice**: This anonymized case illustrates how the `stock-winrate-odds` workflow uses **First-Principles R1–R5 Rulers → Filing PDF Footnote Penetration → Market-Regime Valuation Calibration** to correct standard LLM blind spots. Data reflects a historical filing slice for engineering demonstration only and **is not investment advice**.

---

## 1. Generic LLM Summary vs. R1–R5 Filing Footnote Audit

Ask a standard LLM: *"A clean-energy utility pivoting into Virtual Power Plants (VPP) and AI Data Center (AIDC) compute is down 60% from its highs—is it a bargain?"*
- **Generic LLM Response**: Recites PR highlights (*"accelerating AIDC compute clusters, >30 GW managed VPP load, attractive valuation after a 60% pullback"*).
- **`stock-winrate-odds` R1–R5 Footnote Audit (Uncovered in 3 Minutes from Primary Filings)**:

| Ruler Probe | PR Narrative / Surface Appearance | Verified Primary Filing & Footnote Reality | Impact on Win-Rate (Shield) |
|---|---|---|---|
| **R3 New-Curve Revenue Reality** | Touted as an "AIDC Compute + RWA + Virtual Power Plant" play | ① **Only one segment has real traction**: Power trading service revenue grew **`+92.99%` YoY to `381M`** in H1 (lifting energy-service gross margin to `46.59%`), while traditional power/steam cogeneration still contributes `63%` of total gross profit.<br>② **AI Compute is immaterial**: Management acknowledged on the exchange Q&A platform that compute revenue is *"small and grouped under Other Revenue"*—and filing footnotes show *entire* Other Revenue is just `113M` (`425M` receivable from its compute subsidiary is intercompany, not external customer billing).<br>③ **Energy-storage fundraising project** was just delayed by 12 months. | Strips unbooked theme hype out of Base Case; credits only verified trading-service growth |
| **R4 Shareholder Retention Bridge** | Consolidated 9M net profit rose `+127M` YoY—looks like steady growth | Profit attribution footnote reveals **minority shareholders captured `+98M` (`77%`) of the incremental profit** (minority share jumped from `14.6%` to `22.4%`), leaving **only `+30M` for parent common shareholders**, while operating cash flow fell `563M` short of CapEx. | Exposes *"Consolidated growth ≠ Common shareholder return"* |
| **R4 Single-Q `Δg` & Q4 Impairment Pattern** | 9M parent net profit reached `792M` (~80% of `991M` full-year consensus) | Running `quarter_delta_calc.py` reveals true Q3 gross margin slipped from `32.40%` (Q2) to `28.66%`. Hitting consensus requires `199M` in Q4—yet **the company posted Q4 net losses two years in a row** (`508M` credit & asset impairments booked last year), leaving only ~`37M` of Q4 impairment headroom. | Pinpoints year-end audit impairment as the decisive 6M bottleneck |
| **R5 Governance & Supply Overhang** | Stock dropped `-15.8%` in 5 days after controlling-shareholder regulatory probe | Debt-to-asset ratio sits at `64.21%`, and **`50.84%` of the controlling group's shares are pledged** (plus an exchangeable bond entering its conversion window). | Caps Win-Rate at `Mid-Low (Conditional)`; strictly forbids heavy sizing or leverage |

---

## 2. Three Stages of Valuation Evolution: Why Both "Bond-Auditor AI" and "Bull-Market Rearview" Fail

During live testing on this case, valuation modeling evolved through three distinct stages—giving birth to the Pro Edition's **Market-Regime Valuation Gear Lock**:

| Calibration Iteration | Bull / Bear Modeling Approach | Resulting Odds & Quadrant | Post-Mortem Diagnosis |
|---|---|---|---|
| **Iteration 1: AI Bond-Auditor Bias (Overly Conservative)** | After penalizing Win-Rate, capped Bull PE at a static `18x` utility floor while stuffing a multi-disaster black swan (`-54%` crash to half of its 5-year historical low, `0.53x PB`) into the standard Bear denominator | **`0.80 : 1`**<br>(Quadrant IV — Dead Stock) | **Violated Shield/Sword Independence**: Brutal downside double-kill paired with timid upside cap artificially wiped out all Quadrant III contrarian setups |
| **Iteration 2: Naive 5-Year High-Percentile Anchor (Bull Illusion)** | Separated Stress Case, but anchored Bull PE (`23–24x`) to the post-bubble slope of an earlier `42x PE` liquidity-driven theme bull market | **`4.59 : 1`**<br>(Apparent Home Run) | **Ignored Liquidity Regime Shift**: Nobody knows if next year brings a raging bull market; borrowing bull-market multiples in a shrinking-volume market lures investors into catching falling knives |
| **Iteration 3: Market-Regime Valuation Gear Lock (Final)** | Given current consolidation market volume, **default to a non-bull market**: exclude bubble-year samples, anchor Bull (`19–19.5x`) and Reasonable Bear (`13.5–14x`) strictly to **normal non-bull historical years**, and isolate the `-55%` black swan in `Stress Case` | **`2.18 – 2.60 : 1`**<br>(Quadrant III Edge — Thin-margin contrarian watch; drops to `1.997:1` ex-dividend) | **Matches Institutional Common Sense**: Neither kills contrarian elasticity nor hallucinates bull-market multiples; higher multiples unlock *only* if market volume confirms a new bull regime or scale commercial contracts land |

---

## 3. Executive Summary Output Slice

- **6-Month Horizon**: Win-Rate **Mid-Low (Conditional)** × Primary Odds **`2.18 : 1` (Quadrant III Edge)** — Bull `+38.6%` / Base `-2.9%` / Reasonable Bear `-17.7%` (Standalone Stress Case `-35.1%` for no-leverage control). Without assumed dividend capture, ex-div odds sit at `1.997 : 1` (Equilibrium border).
- **[Bear Pre-Mortem: If This Loses 30%, What Broke?]**
  Mistaking consolidated profit growth for common-shareholder cash return. Consolidated 9M profit rose `127M`, but parent profit rose only `30M`. If year-end asset impairments recur alongside governance spillover raising refinancing costs, creditors and minority partners claim cash flow ahead of common equity.
