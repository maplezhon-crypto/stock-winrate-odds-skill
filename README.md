# Stock Win-Rate × Odds Skill (`stock-winrate-odds`)

**First-Principles Buy-Side Equity Research Agent Skill: Shield (Win-Rate) × Sword (Asymmetric Odds) × 4-Quadrant Decision Matrix**

**[English](./README.md) | [简体中文](./README_CN.md)**

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-blue.svg)](./LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B%20(Zero%20Deps)-green.svg)](./scripts/quarter_delta_calc.py)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-purple.svg)](./SKILL.md)

> **Financial Disclaimer**: This repository is an open-source AI Agent workflow and fundamental equity research methodology for educational and engineering purposes only. Nothing in this repository constitutes financial, legal, or investment advice, nor a recommendation to buy or sell any security.

---

## Why Another Equity Research Agent?

Most open-source "AI stock trading" repositories on GitHub orchestrate 6–8 LLM personas (Technical, Sentiment, Bull/Bear Debate) arguing over scraped news headlines—yet routinely fail at actual institutional fundamental analysis:

1. **Scraping PR Noise Before Defining the Business**: Treating press-release buzzwords ("strategic framework agreements", "planned capacity", "managed load") as recognized GAAP/IFRS earnings.
2. **LLM Financial Arithmetic Hallucinations**: Using YTD cumulative growth to mask single-quarter deceleration; subtracting cumulative gross margins directly (`H1 25% − Q1 20% = Q2 5%`, when true Q2 gross margin is **30%**!); or subtracting non-adjacent quarters to fabricate "earnings acceleration" (fake $\Delta g$).
3. **Bipolar Valuation Extremes**: Swinging wildly between **"AI Bond-Auditor Bias"** (double-penalizing uncertainty by capping Bull-case multiples at static utility floors after already lowering Win-Rate) and **"Bull-Market Rearview Illusion"** (blindly extrapolating peak liquidity bubble multiples into a shrinking-volume consolidation market).

**`stock-winrate-odds`** packages battle-tested buy-side research discipline into a plug-and-play **Agent Skill + zero-dependency deterministic financial calculator**:

```mermaid
flowchart LR
    S0["Stage 0<br/>Entity & Horizon Lock"] --> S1["Stage 1: Build Ruler First<br/>First-Principles R1-R5"]
    S1 --> S2["Stage 2: Targeted Evidence<br/>Audit Filing PDF Footnotes"]
    S2 --> S3["Stage 3: Expectation Gap<br/>Scripted Adjacent Δg & True GM"]
    S3 --> S4["Stage 4: Market Check<br/>Implied Bar & Liquidity Regime"]
    S4 --> S5["Stage 5: Shield × Sword<br/>4-Quadrant + 5-Line Bear Critique"]
```

---

## Key Capabilities

- **Build the Business Ruler Before Searching (`R1–R5` First-Principles Probes)**: Map how customer bills actually convert into parent-shareholder free cash flow before reading external commentary. Systematically audit **customer-backed second-source price pressure, spec-upgrade BOM cost erosion, minority-interest profit leakage, captive finance-company cash concentration, and recurring Q4 impairment patterns**.
- **Deterministic Financial Scalpel ([`scripts/quarter_delta_calc.py`](./scripts/quarter_delta_calc.py))**: Pure Python standard-library CLI tool that restores standalone `Q1–Q4` figures from cumulative filings, computes strictly adjacent comparable YoY growth acceleration ($\Delta g = g_t - g_{t-1}$), restores true single-quarter gross margin (`Single-Q Gross Profit ÷ Single-Q Revenue`), and checks remaining full-year consensus hurdles.
- **Strict Separation of Shield (Win-Rate) & Sword (Asymmetric Odds)**:
  - **Win-Rate (The Shield)** measures the certainty of achieving an **absolute positive total return** by the target date across 5 fixed dimensions (*Industry, Company, Financials, Price-Implied Bar, Catalyst*). Unverified new curves or governance clouds penalize **Win-Rate only**.
  - **Odds (The Sword)** measures conditional upside vs. a **Reasonable Bear Case** (`< 1:1` low-odds floor; `1:1–2:1` equilibrium; `≥ 2:1` with `≥ +25%` absolute Bull upside for High Odds; `≥ 3:1` textbook asymmetric setup), while isolating multi-disaster black swans into a separate **Stress Case** for position-sizing and no-leverage guardrails.
  - Every 6-month and 12-month horizon lands unambiguously in the **4-Quadrant Matrix** (*Q1 High-Win/High-Odds Golden Zone*, *Q2 Core Compounder*, *Q3 Asymmetric Optionality / Contrarian*, *Q4 Avoid / Rest*), accompanied by a mandatory **≤ 5-line Bear Pre-Mortem ("If this loses 30%, what broke?")**.

---

## 30-Second Quick Start

Clone directly into your AI Coding Agent's skills directory (supports global markets: US, A-Shares, HKEX):

```bash
# Claude Code / Antigravity / Universal ~/.agents directory
git clone https://github.com/maplezhon-crypto/stock-winrate-odds-skill.git ~/.agents/skills/stock-winrate-odds

# OpenAI Codex CLI skills directory
git clone https://github.com/maplezhon-crypto/stock-winrate-odds-skill.git ~/.codex/skills/stock-winrate-odds
```

### Run Deterministic Calculator Self-Test

```bash
python3 ~/.agents/skills/stock-winrate-odds/scripts/quarter_delta_calc.py --self-test
```

Run standalone single-quarter restoration, adjacent $\Delta g$, true single-quarter gross margin, and consensus hurdle check:

```bash
python3 ~/.agents/skills/stock-winrate-odds/scripts/quarter_delta_calc.py quarter-delta \
  --p-q1 2.54 --p-h1 5.20 --p-9m 7.63 --p-fy 4.04 \
  --c-q1 2.88 --c-h1 5.48 --c-9m 7.92 \
  --c-rev-q1 23.06 --c-gm-q1 30.62 \
  --c-rev-h1 48.90 --c-gm-h1 31.56 \
  --c-rev-9m 74.58 --c-gm-9m 30.56 \
  --fy-target 9.91
```

### Trigger in Your Agent

Drop a company's annual/quarterly filing PDFs into your workspace and prompt:
> `Use stock-winrate-odds to evaluate this company's 6-month and 12-month Win-Rate, Odds, and 4-Quadrant placement. Build the R1-R5 business ruler first, then audit the filing footnotes.`

Read the full anonymized walkthrough: [**`examples/showcase_utility_energy_audit.md`**](./examples/showcase_utility_energy_audit.md) (demonstrating how R1–R5 footnote auditing uncovers 77% minority-interest profit leakage, AI-compute revenue footnotes, and the 3-stage **Market-Regime Valuation Gear Lock**).

---

## Community Lite vs. Pro Edition Roadmap

This public repository provides the **`Community Lite`** core foundation. Advanced modules are actively developed in live buy-side workflows (**Pro Edition / Ongoing Releases**):

| Module | Community Lite (Open Source) | Pro Edition (Ongoing Evolution) |
|---|---|---|
| **Research SOP** | 5-stage core workflow + 4-Quadrant placement + 5-line Bear Pre-Mortem | Full Constitutional Specification (information-lag guardrails, cumulative-drift tracking, incremental update ledger) |
| **Deterministic Engine** | `quarter-delta` (single-Q restoration, adjacent $\Delta g$, true single-Q gross margin) | Full Pricing-Bridge Suite (ex-div 3-band price zones, secondary-offering dilution stress matrix, through-cycle normalized PE cross-check, tradable holding-period settlement engine) |
| **Valuation Calibration** | Base / Bull / Reasonable Bear vs. Stress separation | **Market-Regime Valuation Gear Lock** + 6-Business-Model Accounting Lead-Indicator Map + Kitchin Inventory Cycle Playbook |
| **Sector Ruler Packs** | Universal baseline R1–R5 template | **20+ Sector-Specific R1–R5 Forensic Ruler Packs** (Grid Equipment Tenders, EV Battery per-Wh Economics & 2nd-Source Dynamics, Power/Compute Synergy, AI Optical Interconnects, etc.) |
| **Automated Tracking** | Single-run interactive analysis | **Unattended Multi-Agent Daily Surveillance Pipeline** (inbox ingestion → self-evolving watchlists `v1→vN` → price-band trigger alerts → cross-peer same-day valuation matrix) |

**Stay Updated**: Star / Watch this repository to follow upcoming **Sector-Specific R1–R5 Ruler Packs** and **Pro Workflow** updates, or open an Issue to suggest industries you want covered next.

---

## License

Released under **[CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike 4.0 International)](./LICENSE)**:
- Free for personal investors, developers, and academic researchers to use, adapt, and share with attribution.
- **Commercial use—including paid courses, paid newsletters/communities, commercial training, or commercial SaaS wrappers—is strictly prohibited without explicit written permission from the author.**
