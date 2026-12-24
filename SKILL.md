---
name: stock-winrate-odds
description: First-principles fundamental equity research workflow evaluating 6-month and 12-month Win-Rate (Shield) × Asymmetric Odds (Sword) × 4-Quadrant placement (Community Lite). Activate when analyzing a public company's business model, auditing single-quarter growth acceleration (Δg) and true single-quarter gross margins, probing supply-chain pricing power erosion, or assessing risk-reward attractiveness across US, HK, or A-share equities.
---

# Stock Win-Rate × Odds × 4-Quadrant Research Workflow (Community Lite)

> **Disclaimer**: This Skill provides a structured fundamental research framework and deterministic financial arithmetic checks for educational and engineering purposes only. **Nothing produced constitutes investment advice.**

This workflow eliminates two common failure modes of general-purpose LLMs in equity research:
1. **Summarizing PR fluff without a business ruler**: Confusing press-release narratives with shareholder cash flow;
2. **Financial arithmetic hallucinations & double-counting**: Eyeballing YTD cumulative ratios or double-penalizing uncertainty across both Win-Rate and Bull-case multiples.

---

## 1. Five-Stage Mandatory Sequence (Do Not Skip Stages)

### Stage 0: Entity Identity & Horizon Lock
1. Confirm full legal name, ticker (strictly isolate similarly named affiliates or unlisted parent-group assets), trading currency, and exact reference closing price (with timestamp).
2. Lock the **6-Month Target Date** and **12-Month Target Date** measured from the reference price date.
3. If unfamiliar with the ticker, verify only its primary revenue mix (what it sells and to whom)—**do not run broad web news searches before Stage 1**.

### Stage 1: [Build the Ruler First] First-Principles Business Mechanics (`R1–R5`)
Before gathering external commentary, construct the **Core Business Driver & Forensic Ruler**:
- **First-Principles Profit Bridge**: Who pays, why they buy, and how `Volume × Price × Mix − Cost − OpEx − Impairments − Minority Interest` converts into parent-shareholder net income and free cash flow.
- **R1 Core Volume & Pricing Levers**: Primary physical/contractual drivers of existing gross profit.
- **R2 Cost Pass-Through & Upgrade BOM Spread**: Raw-material/fuel cost transmission; verify whether ASP increases are offset by spec-upgrade BOM cost increases (`Net Unit Margin Gain = ASP Delta − Upgrade BOM Delta`).
- **R3 Second-Curve Stage & 4 Bargaining-Power Erosion Probes**: True commercialization stage (*R&D / Sample Testing / Pilot Order / Repeat Scale*); mandatory checks for ① substitute tech routes, ② **major customers funding/splitting orders to a 2nd/3rd supplier**, ③ customer in-house vertical integration, and ④ industry overcapacity price wars.
- **R4 Financial Scalpel & Balance-Sheet Forensics**: Adjacent single-quarter growth acceleration `Δg`, true single-quarter gross margin, remaining profit needed to hit full-year consensus, receivables/contract-asset aging, minority-interest profit leakage, recurring Q4 impairments, controlling-shareholder share pledges, and restricted/captive-finance cash.
- **R5 Shareholder Cash Return & Supply Overhang**: Ex-dividend cash dividends earned within each holding window (never double-count), secondary equity/convertible dilution, and lock-up expirations.

### Stage 2: [Search by the Ruler] Targeted Primary Evidence Penetration
1. **Three-Tier Source Hierarchy**:
   - **Tier A (Primary Authority)**: Audited annual/interim/quarterly filing PDFs and footnotes, official exchange filings, official tender awards, regulatory texts;
   - **Tier B (Cross-Check & Consensus)**: Named, dated analyst consensus samples and industry association data (strictly separate pre-earnings stale forecasts from post-earnings revisions);
   - **Tier C (Leads Only — Never in Base Case)**: Unverified rumors and secondary commentary.
2. **Tri-State Corporate Stance Rule**: Strictly distinguish **Undisclosed (mark `Unknown`; NEVER infer "company has no such business" or "company denied it") ≠ Declined to Comment ≠ Explicit Written Denial**.

### Stage 3: [Capture Expectation Gaps & Run Deterministic Math]
1. **Distill to 1–2 Core Decision Drivers**: Use `R1–R5` for exhaustive coverage, then narrow the executive summary to **1–2 decisive expectation gaps**, pairing each with **`Primary Hypothesis vs. Strongest Competing Counter-Explanation`** and a falsifiable leading indicator.
2. **Run Deterministic Single-Quarter Math (Never Mental-Math Ratios)**:
   - Execute `python3 scripts/quarter_delta_calc.py quarter-delta ...`:
     - Restore standalone `Q1–Q4` figures from cumulative filings and compute $\Delta g = g_t - g_{t-1}$ **only across strictly adjacent comparable quarters** (leave unknown if an intermediate quarter is missing or prior base was negative);
     - Compute true single-quarter gross margin by restoring **Single-Q Gross Profit** and **Single-Q Revenue** separately before dividing;
     - Compute **`Remaining Profit Needed = Full-Year Consensus − Realized YTD Profit`** vs. prior-year seasonality.
   - Separate four distinct questions: **① YoY Growth**, **② Acceleration (`Δg`)**, **③ Beat/Miss vs. Pre-Release Consensus**, and **④ Forward Estimate Revisions**.
3. **Scenario Construction & Market-Regime Awareness**:
   - Build internally consistent **Bull / Base / Reasonable Bear** cases, and isolate multi-disaster tail events into a standalone **Stress Case** (for position-sizing and no-leverage warnings—never stuff tail disasters into the standard Odds denominator).
   - Anchor multiples to the current market liquidity regime: in non-bull / shrinking-volume consolidation regimes, anchor Bull multiples to **normal non-bull historical years** (avoiding both static bond-auditor caps and peak liquidity-bubble extrapolations). *(Full Market-Regime Valuation Gear Lock, through-cycle normalized PE dual-track checks, and ex-div 3-band price zone solvers are part of the Pro Edition.)*

### Stage 4: [Pre-Conclusion Market Check] Three Questions & One Synthesis
- **Q1 (Price-Implied Bar)**: What annualized parent profit is required to justify the current market cap at a fair mid-cycle multiple? Why is the counterparty willing to sell here?
- **Q2 (Macro & Liquidity Regime)**: Is broader market volume expanding in a risk-on bull regime or consolidating in a stock-picking regime?
- **Q3 (Price Reaction & Supply)**: Is price action confirming fundamentals, showing downside exhaustion on bad news, or breaking down relative to peers (persistent underperformance mandates a reverse audit for missed red flags)?

### Stage 5: [Shield × Sword 4-Quadrant Placement & 5-Line Bear Pre-Mortem]
1. **Strict Independence of Shield & Sword (No Double Penalization)**:
   - **Win-Rate (Shield — Certainty)**: Qualitative likelihood (`High / Mid-High / Mid / Mid-Low / Low` or `Conditional`) of achieving an **absolute positive total return** by the target date across *Industry / Company / Financials / Price / Catalyst*. Commercial uncertainty penalizes Win-Rate only.
   - **Odds (Sword — Asymmetry)**: `Bull Upside ÷ Reasonable Bear Downside` (`< 1:1` Low Odds; `1:1–2:1` Equilibrium; `≥ 2:1` **and** `≥ +25%` absolute Bull return = High Odds, with `≥ 3:1` as textbook 3-to-1 asymmetry).
2. **Unambiguous 4-Quadrant Landing (Zero Fence-Sitting)**:
   - **Quadrant I (High Win-Rate × High Odds)**: Rare Golden Zone (Base Case itself must deliver solid positive return ≥ +5%, plus ≥ 2:1 upside asymmetry);
   - **Quadrant II (High Win-Rate × Low/Equilibrium Odds)**: Core Compounder / Wait-for-Pullback Zone;
   - **Quadrant III (Low/Mid Win-Rate × High Odds)**: Asymmetric Optionality / Contrarian Zone (small sizing, zero leverage, milestone-driven);
   - **Quadrant IV (Low/Mid-Low Win-Rate × Low/Equilibrium Odds)**: Avoid / Rest Zone.
3. **5-Line Bear Pre-Mortem (Mandatory)**:
   - Conclude the executive summary in ≤ 5 lines answering: **"If this position is down 30% at expiration, which core assumption most likely failed, and what is the strongest counter-evidence already visible in the filings?"**

---

## 2. Executive Summary Output Template

```markdown
# [Company Name (Ticker)] | Win-Rate × Odds Research Brief
**Market/Currency**: ... | **Ref Price**: XX.XX (YYYY-MM-DD Close) | **Horizons**: 6M YYYY-MM-DD · 12M YYYY-MM-DD

### 1. Business Mechanics & Core Decision Drivers (1–2 Items)
- **First-Principles Profit Engine**: ...
- **Key Expectation Gaps (Primary Hypothesis vs. Counter-Explanation)**: ...

### 2. Market Calibration (3 Questions & 1 Synthesis)
- **Implied Bar** / **Liquidity Regime** / **Price & Supply Feedback** / **Horizon Calibration**

### 3. Dual-Horizon "Win-Rate × Odds × 4-Quadrant" Matrix
| Target Date | Win-Rate (Shield) & 5D Basis | Bull / Base / Reasonable Bear Return | Primary Odds & Quadrant | Key Re-Rating Triggers |
|---|---|---|---|---|

### 4. Bear Pre-Mortem: If This Loses 30%, What Broke?
(≤ 5 lines pinpointing the single most fragile assumption and primary filing counter-evidence)
```
