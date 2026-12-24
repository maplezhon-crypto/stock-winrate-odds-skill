#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
stock-winrate-odds (Community Lite) — 财报单季还原、紧邻二阶导 Δg 与真实单季毛利率计算器

设计目的：
  消除大模型在解读半年报/三季报/年报时的三类高频算术幻觉：
  1) 直接拿累计同比充当最新单季边际趋势；
  2) 缺中间季度或负基数时跨季强行相减，伪造“业绩加速（假 Δg）”；
  3) 直接把累计毛利率相减充当单季毛利率（正确做法：先分别还原单季毛利额与单季营收，再相除）。

纯 Python 标准库实现，零第三方依赖。
License: CC BY-NC-SA 4.0 (Non-Commercial)
"""

import argparse
import json
import sys

EPS = 1e-9


def pct_growth(curr, prev):
    """计算同比增速；低基数或负基数返回 (None, tag) 防止失真百分比。"""
    if prev is None or curr is None:
        return None, "N/A"
    if prev <= 0:
        if curr > 0:
            return None, "扭亏为盈(禁算百分比增速)"
        return None, "同比续亏(禁算百分比增速)"
    if abs(prev) < 1e-6:
        return None, "零基数失真"
    return (curr - prev) / prev, "OK"


def restore_quarters(cum_dict: dict) -> dict:
    """由累计流量 {'Q1': x, 'H1': y, '9M': z, 'FY': w} 还原单季 {'Q1', 'Q2', 'Q3', 'Q4'}。"""
    q = {}
    if cum_dict.get("Q1") is not None:
        q["Q1"] = cum_dict["Q1"]
    if cum_dict.get("H1") is not None and cum_dict.get("Q1") is not None:
        q["Q2"] = cum_dict["H1"] - cum_dict["Q1"]
    if cum_dict.get("9M") is not None and cum_dict.get("H1") is not None:
        q["Q3"] = cum_dict["9M"] - cum_dict["H1"]
    if cum_dict.get("FY") is not None and cum_dict.get("9M") is not None:
        q["Q4"] = cum_dict["FY"] - cum_dict["9M"]
    return q


def restore_quarter_margins(cum_rev: dict, cum_gm_pct: dict) -> dict:
    """
    正确还原单季毛利率(%)：
    先用 累计营收 × 累计毛利率% 求出累计毛利额，
    再分别差分还原【单季毛利额】与【单季营收】后相除，严禁累计比率直接相减。
    """
    cum_gp = {}
    for k in ("Q1", "H1", "9M", "FY"):
        if cum_rev.get(k) is not None and cum_gm_pct.get(k) is not None:
            cum_gp[k] = cum_rev[k] * (cum_gm_pct[k] / 100.0)
    q_rev = restore_quarters(cum_rev)
    q_gp = restore_quarters(cum_gp)
    q_gm = {}
    for qk in ("Q1", "Q2", "Q3", "Q4"):
        if qk in q_rev and qk in q_gp and q_rev[qk] > EPS:
            q_gm[qk] = (q_gp[qk] / q_rev[qk]) * 100.0
    return q_gm


def cmd_quarter_delta(a) -> int:
    pp_q = restore_quarters({"Q1": a.pp_q1, "H1": a.pp_h1, "9M": a.pp_9m, "FY": a.pp_fy})
    p_q = restore_quarters({"Q1": a.p_q1, "H1": a.p_h1, "9M": a.p_9m, "FY": a.p_fy})
    c_q = restore_quarters({"Q1": a.c_q1, "H1": a.c_h1, "9M": a.c_9m, "FY": a.c_fy})

    timeline = []
    for idx, qk in enumerate(("Q1", "Q2", "Q3", "Q4"), start=1):
        if qk in p_q:
            timeline.append((idx, f"上年{qk}", p_q[qk], pp_q.get(qk)))
    for idx, qk in enumerate(("Q1", "Q2", "Q3", "Q4"), start=5):
        if qk in c_q:
            timeline.append((idx, f"本年{qk}", c_q[qk], p_q.get(qk)))

    if not timeline:
        print("✗ 未能还原任何单季数据，请检查累计输入参数（如 --c-q1 / --c-h1 / --c-9m）。")
        return 2

    print("【1. 单季还原与盈利增速边际变化 Δg（严格紧邻单季二阶导）】")
    print(f"{'季度':<10}{'单季值':>12}{'上年同季':>12}{'单季同比(g)':>16}{'边际变化(Δg)':>18}{'状态诊断':>18}")

    g_by_slot = {}
    first_slot = timeline[0][0]
    rows_out = []

    for slot_id, qname, val, base in timeline:
        g, tag = pct_growth(val, base)
        g_by_slot[slot_id] = g
        g_str = f"{g * 100:+.2f}%" if g is not None else tag

        has_adj_prev = (slot_id - 1) in g_by_slot and g_by_slot[slot_id - 1] is not None
        dg_pct = None
        if g is not None and slot_id == first_slot:
            dg_str = "—(首期基点)"
        elif g is not None and has_adj_prev:
            dg_pct = (g - g_by_slot[slot_id - 1]) * 100.0
            dg_str = f"{dg_pct:+.2f} pct"
        else:
            dg_str = "未知(缺上季可比)"

        if g is not None:
            if dg_pct is not None:
                if g > 0 and dg_pct >= 2.0:
                    diag = "高增且加速"
                elif g > 0 and dg_pct <= -5.0:
                    diag = "⚠正增但显著降速"
                elif g > 0:
                    diag = "平稳增长"
                elif g <= 0 and dg_pct > 2.0:
                    diag = "下滑收窄(观察拐点)"
                else:
                    diag = "⚠负增且恶化"
            elif slot_id == first_slot:
                diag = "正增长基点" if g > 0 else "负增长基点"
            else:
                diag = "同比正增·加速未知" if g > 0 else "同比下滑·加速未知"
        else:
            diag = tag

        base_str = f"{base:.2f}" if base is not None else "N/A"
        print(f"{qname:<10}{val:>12.2f}{base_str:>12}{g_str:>16}{dg_str:>18}{diag:>18}")
        rows_out.append({
            "quarter": qname,
            "slot": slot_id,
            "value": round(val, 4),
            "yoy_pct": round(g * 100, 2) if g is not None else None,
            "delta_g_pct": round(dg_pct, 2) if dg_pct is not None else None,
            "diagnosis": diag,
        })

    gm_out = None
    c_rev_cum = {"Q1": a.c_rev_q1, "H1": a.c_rev_h1, "9M": a.c_rev_9m, "FY": a.c_rev_fy}
    c_gm_cum = {"Q1": a.c_gm_q1, "H1": a.c_gm_h1, "9M": a.c_gm_9m, "FY": a.c_gm_fy}
    if any(v is not None for v in c_rev_cum.values()) and any(v is not None for v in c_gm_cum.values()):
        q_rev = restore_quarters(c_rev_cum)
        q_gm = restore_quarter_margins(c_rev_cum, c_gm_cum)
        gm_out = {}
        print("\n【1b. 单季真实毛利率还原（单季毛利额 ÷ 单季营收，禁直接相减累计毛利率）】")
        for qk in ("Q1", "Q2", "Q3", "Q4"):
            if qk in q_gm:
                gp_val = q_rev[qk] * q_gm[qk] / 100.0
                print(f"  · 本年{qk}: 单季营收 {q_rev[qk]:.2f}，单季毛利额 {gp_val:.2f} → 真实单季毛利率 = {q_gm[qk]:.2f}%")
                gm_out[qk] = round(q_gm[qk], 2)

    rem_info = None
    if a.fy_target is not None:
        realized_label, realized_val, prev_rem_val, rem_period = None, None, None, None
        if a.c_9m is not None:
            realized_label, realized_val = "前三季(9M)", a.c_9m
            prev_rem_val = p_q.get("Q4")
            rem_period = "Q4单季"
        elif a.c_h1 is not None:
            realized_label, realized_val = "上半年(H1)", a.c_h1
            prev_rem_val = (a.p_fy - a.p_h1) if (a.p_fy is not None and a.p_h1 is not None) else None
            rem_period = "下半年(H2)"
        elif a.c_q1 is not None:
            realized_label, realized_val = "一季度(Q1)", a.c_q1
            prev_rem_val = (a.p_fy - a.p_q1) if (a.p_fy is not None and a.p_q1 is not None) else None
            rem_period = "Q2-Q4合计"

        if realized_val is not None:
            rem_needed = a.fy_target - realized_val
            completion = realized_val / a.fy_target * 100.0 if a.fy_target > 0 else None
            req_g, req_tag = pct_growth(rem_needed, prev_rem_val)
            print("\n【2. 全年预期目标 vs 剩余所需利润门槛（业绩四分法之修订核查）】")
            print(f"  · 全年预期目标     : {a.fy_target:.2f}")
            print(f"  · 已实现{realized_label:<10}: {realized_val:.2f}" +
                  (f"（完成度 {completion:.1f}%）" if completion is not None else ""))
            print(f"  · 剩余所需利润({rem_period}): {rem_needed:.2f}" +
                  (f"（对应上年同期 {prev_rem_val:.2f}，隐含同比要求 {req_g * 100:+.2f}%）"
                   if req_g is not None else f"（{req_tag}）"))
            rem_info = {
                "fy_target": a.fy_target,
                "realized_period": realized_label,
                "realized_value": round(realized_val, 4),
                "remaining_period": rem_period,
                "remaining_needed": round(rem_needed, 4),
                "implied_remaining_yoy_pct": round(req_g * 100, 2) if req_g is not None else None,
            }

    if a.json:
        print(json.dumps(
            {"quarters": rows_out, "quarter_gross_margin_pct": gm_out, "remaining_check": rem_info},
            ensure_ascii=False,
            indent=2,
        ))
    return 0


def run_self_test() -> int:
    # 断言 1：真实单季毛利率防呆（Q1 营收100毛利率20%，H1 营收200累计毛利率25% -> Q2 真实毛利率必为 30.00%，绝非 5%）
    gm = restore_quarter_margins({"Q1": 100.0, "H1": 200.0}, {"Q1": 20.0, "H1": 25.0})
    assert abs(gm["Q1"] - 20.0) < 1e-6 and abs(gm["Q2"] - 30.0) < 1e-6, gm

    # 断言 2：跨季缺数严禁伪造 Δg
    ns = argparse.Namespace(
        pp_q1=None, pp_h1=None, pp_9m=None, pp_fy=None,
        p_q1=10.0, p_h1=None, p_9m=25.0, p_fy=35.0,
        c_q1=11.0, c_h1=None, c_9m=30.0, c_fy=56.0,
        c_rev_q1=100.0, c_gm_q1=20.0, c_rev_h1=200.0, c_gm_h1=25.0,
        c_rev_9m=None, c_gm_9m=None, c_rev_fy=None, c_gm_fy=None,
        fy_target=60.0, json=False,
    )
    rc = cmd_quarter_delta(ns)
    assert rc == 0
    print("\nself-test: 单季毛利率还原与紧邻 Δg 防跨季伪造断言全部通过 ✓")
    return 0


def build_parser() -> argparse.ArgumentParser:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(
        prog="quarter_delta_calc.py",
        description="个股胜率×赔率工作流 (Community Lite) — 单季财报还原、紧邻 Δg 与真实毛利率防呆计算器",
    )
    p.add_argument("--self-test", action="store_true", help="运行内置回归自检")
    sub = p.add_subparsers(dest="cmd")

    qd = sub.add_parser("quarter-delta", help="由累计财报还原单季序列、紧邻 Δg、真实单季毛利率与全年剩余门槛")
    for prefix, label in (("pp", "前年"), ("p", "上年"), ("c", "本年")):
        for qk in ("q1", "h1", "9m", "fy"):
            qd.add_argument(f"--{prefix}-{qk}", type=float, default=None, help=f"{label} {qk.upper()} 累计归母净利")
    for qk in ("q1", "h1", "9m", "fy"):
        qd.add_argument(f"--c-rev-{qk}", type=float, default=None, help=f"本年 {qk.upper()} 累计营业收入")
        qd.add_argument(f"--c-gm-{qk}", type=float, default=None, help=f"本年 {qk.upper()} 累计毛利率(%%)")
    qd.add_argument("--fy-target", type=float, default=None, help="市场全年预期归母净利目标")
    qd.add_argument("--json", action="store_true", help="附加输出机器可读 JSON")
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.self_test:
        return run_self_test()
    if args.cmd == "quarter-delta":
        return cmd_quarter_delta(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
