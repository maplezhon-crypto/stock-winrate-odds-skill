# Stock Win-Rate × Odds Skill (`stock-winrate-odds`)

**个股基本面“胜率（盾）× 赔率（剑）× 四象限” AI 投研工作流 Skill（Community Lite 社区开源版）**

**[English](./README.md) | [简体中文](./README_CN.md)**

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-blue.svg)](./LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B%20(Stdlib%20Only)-green.svg)](./scripts/quarter_delta_calc.py)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-purple.svg)](./SKILL.md)

> **合规免责声明（Disclaimer）**：本项目仅为基本面投资研究方法论与 AI Agent 工作流工程开源演示，不提供任何投资咨询服务。仓库内所有工具与案例仅供学术研究与工程复盘，**绝不构成任何证券买卖建议**。股市有风险，决策须独立。

---

## 为什么做这个项目？（Why Another Equity Research Agent?）

GitHub 上大多数 AI 炒股项目热衷于让七八个角色（技术面、情绪面、多空辩论）拿着二手新闻摘要“开会吵架”，却在最致命的基本面细节上频频翻车：
1. **没立尺子就乱搜资料**：把公关软文里的“战略合作框架、管理负荷、规划产能”直接当成入表利润；
2. **大模型财报心算幻觉**：拿三季报“累计同比”冒充最新单季趋势，甚至直接把“上半年毛利率 25% − 一季度毛利率 20% = 二季度毛利率 5%”（真实值应为 30%！），或在缺中间季度时跨季相减伪造“业绩加速（假 `Δg`）”；
3. **估值两头走极端**：要么犯**“AI 审计师偏见”**（扣完胜率又死锁静态低市盈率，把所有错杀期权票全算成垃圾），要么犯**“牛市后视镜幻觉”**（在缩量震荡市里无脑套用前轮大牛市泡沫估值）。

**`stock-winrate-odds`** 把实战买方研究磨出来的纪律封装成了即插即用的 **Agent Skill + 零依赖确定性财务计算器**：

```mermaid
flowchart LR
    S0["阶段 0<br/>认门牌号与窗口"] --> S1["阶段 1：先立尺子<br/>拆赚钱机制 R1-R5"]
    S1 --> S2["阶段 2：按尺找资料<br/>穿透财报 PDF 附注"]
    S2 --> S3["阶段 3：抓预期差<br/>跑脚本算紧邻 Δg 与真实毛利率"]
    S3 --> S4["阶段 4：三问一结<br/>现价门槛与大盘水温校准"]
    S4 --> S5["阶段 5：盾剑独立<br/>落位四象限 + 5行空头挑刺"]
```

---

## 核心特性（Core Highlights）

- **先立生意尺子，再按尺找资料（First-Principles R1–R5 Ruler）**：搜集资讯前先拆清商业模式本质，强制排查**下游大客户参股/扶持二供压价、产品标准升级 BOM 成本侵蚀、少数股东分走增量利润、集团财务公司存款集中度与历史 Q4 减值惯例**。
- **确定性财务手术刀（[`scripts/quarter_delta_calc.py`](./scripts/quarter_delta_calc.py)）**：纯 Python 标准库零依赖脚本，强制还原单季流量、计算严格紧邻可比季度的增速二阶导 $\Delta g = g_t - g_{t-1}$、还原真实单季毛利率（`单季毛利额 ÷ 单季营收`）并核算全年一致预期剩余门槛。
- **盾剑严格独立 & 四象限决策语法**：
  - **胜率（盾）**只管目标日取得绝对正总回报的确定性（五维交叉验证，严禁端水）；
  - **赔率（剑）**只管看对弹性与看错合理底线的非对称比值（常规坏情景与极端黑天鹅重压测试严格分家，严禁因新业务待验证而在扣完胜率后二次阉割赔率）；
  - 最终清晰落位至**第一象限（高胜率×高赔率黄金区）/ 第二象限（稳健底仓区）/ 第三象限（期权错杀博弈区）/ 第四象限（休息回避区）**，并附 **≤ 5 行空头挑刺**。

---

## 30 秒快速安装（Quick Start）

本仓库遵循通用 `SKILL.md` 规范，直接克隆到你的 AI Coding Agent 技能目录即可激活：

```bash
# Claude Code / Antigravity / 通用 ~/.agents 技能目录
git clone https://github.com/maplezhon-crypto/stock-winrate-odds-skill.git ~/.agents/skills/stock-winrate-odds

# OpenAI Codex CLI 技能目录
git clone https://github.com/maplezhon-crypto/stock-winrate-odds-skill.git ~/.codex/skills/stock-winrate-odds
```

### 运行内置财务防呆计算器自检

```bash
python3 ~/.agents/skills/stock-winrate-odds/scripts/quarter_delta_calc.py --self-test
```

计算单只股票的单季还原、紧邻 `Δg` 二阶导、真实单季毛利率与全年预期剩余门槛示例：

```bash
python3 ~/.agents/skills/stock-winrate-odds/scripts/quarter_delta_calc.py quarter-delta \
  --p-q1 2.54 --p-h1 5.20 --p-9m 7.63 --p-fy 4.04 \
  --c-q1 2.88 --c-h1 5.48 --c-9m 7.92 \
  --c-rev-q1 23.06 --c-gm-q1 30.62 \
  --c-rev-h1 48.90 --c-gm-h1 31.56 \
  --c-rev-9m 74.58 --c-gm-9m 30.56 \
  --fy-target 9.91
```

### 在 Agent 中使用

直接把上市公司年报/季报 PDF 丢进工作区，对 Agent 说：
> `用 stock-winrate-odds 研究一下这家公司未来半年和一年的胜率、赔率与四象限落位，先立 R1-R5 尺子再穿透财报附注排雷。`

完整实战演示见：[**`examples/showcase_utility_energy_audit_CN.md`**](./examples/showcase_utility_energy_audit_CN.md)（展示如何一眼扒出“少数股东分走 77% 增量利润 + 算力尚未规模入表 + 连续两年 Q4 减值风险”，以及如何完成三次估值水温校准）。

---

## Community Lite vs. Pro 持续演进路线图（Roadmap）

当前开源仓库为 **`Community Lite` 通用基础版**。作者正在真实投研实战中持续迭代以下深水区模块（**Pro / 持续更新计划**）：

| 模块 | Community Lite（本开源库） | Pro 进阶体系（持续迭代中） |
|---|---|---|
| **核心工作流** | 五阶段通用 SOP + 四象限基础定档 + 5 行空头挑刺 | 完整宪法级母本（含信息滞后防呆、累计偏差防温水煮青蛙、增量更新契约） |
| **确定性计算引擎** | `quarter-delta` 单季还原、紧邻 `Δg` 与真实单季毛利率 | 全功能定价桥计算器（含分红除息三档价格条件带反推、H 股/定增同分母摊薄矩阵、周期股隐含正常化 PE 交叉检查、到期可交易性结算纯函数） |
| **估值校准心法** | 基础情景分离原则 | **大盘水温联动挂挡锁**完整参数 + 六类商业模式财报领先科目地图 + 基钦库存周期四步确认卡 |
| **细分行业尺子包** | 通用基础尺子示范 | **20+ 细分赛道专属 R1–R5 排雷尺子库**（电网招投标拆包、锂电单 Wh 税费与二供博弈、综合能源与算电协同、AI 光互连硬件等） |
| **自动化追踪架构** | 单次手动触发交互 | **多 Agent 无人值守每日增量巡检流水线**（自动收件箱采集 → 观察清单 v1→vN 自动演进 → 价格条件带触达自动复核 → 同赛道多龙头同日比性价比） |

**关注更新**：如果你对后续的**细分行业专属排雷尺子包**与 **Pro 自动化盯盘工作流**感兴趣，欢迎先点右上角 **Star / Watch** 本仓库，或在 Issues 中交流你最想看的行业尺子！

---

## 开源许可（License）

本项目采用 **[CC BY-NC-SA 4.0（署名-非商业性使用-相同方式共享 4.0 国际）](./LICENSE)** 许可协议：
- 欢迎个人投资者、开发者与学术研究者免费使用、修改与分享；
- **严禁任何机构或个人未经作者书面授权，将本项目的方法论、Prompt 模板、脚本或案例用于付费课程、付费社群、商业培训或商业 SaaS 产品。** 商业合作或授权请通过仓库主页联系作者。
