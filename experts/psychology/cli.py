# -*- coding: UTF-8 -*-
"""
心理调适专家系统 — Python 命令行交互入口
用法：python3 cli.py
⚠️ 强免责声明：仅供心理健康科普，不替代心理咨询/治疗，严重情况请寻求专业帮助。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb import build_psychology_kb, export_kb, plan, DISCLAIMER  # noqa: E402


OPTION_SETS = {
    "困扰类型": ["压力过大", "睡眠问题", "情绪低落", "焦虑不安", "人际冲突", "职业倦怠", "自信心不足", "专注力差"],
    "持续时间": ["少于2周", "2周至1个月", "1至6个月", "超过6个月"],
    "严重程度": ["轻微", "中等", "严重"],
    "生活事件": ["考试压力", "工作变动", "关系变故", "经济压力", "亲人变故", "无明显事件"],
    "支持系统": ["家人朋友", "同事同学", "独处", "已寻求专业帮助"],
}
MULTI = {"困扰类型"}


def choose(title, options, multi=False):
    print(f"\n【{title}】")
    for i, opt in enumerate(options, 1):
        print(f"  {i:>2}. {opt}")
    raw = input("请输入序号（多选以空格分隔，直接回车跳过）: ").strip()
    if not raw:
        return [] if multi else None
    picked = []
    for token in raw.split():
        if token.isdigit() and 1 <= int(token) <= len(options):
            picked.append(options[int(token) - 1])
    if multi:
        return picked
    return picked[0] if picked else None


def main():
    kb = build_psychology_kb()
    print("=" * 62)
    print("🌱  心理调适专家系统  v2.1")
    print(f"    已加载 {len(kb)} 条规则 · MYCIN CF 不确定性推理")
    print("=" * 62)
    if "--demo" in sys.argv:
        result = plan({
            "困扰类型": ["睡眠问题", "焦虑不安", "压力过大"],
            "持续时间": "2周至1个月",
            "严重程度": "中等",
            "生活事件": "工作变动",
            "支持系统": "家人朋友",
        }, verbose=True)
        print("\n【汇总】")
        print("  可能状态:", len(result["states"]), " 建议:", len(result["advice"]))
        print("  规则总数:", result["kb_size"])
        print("\n" + DISCLAIMER)
        return
    print(DISCLAIMER)
    print("=" * 62)

    facts = {}
    for key, options in OPTION_SETS.items():
        val = choose(key, options, multi=(key in MULTI))
        if val:
            facts[key] = val
        elif key in MULTI:
            facts[key] = []

    egg = input("\n神秘暗号（可选，输入后有惊喜）: ").strip()
    if egg:
        facts["彩蛋关键词"] = egg

    print("\n正在推理 ...")
    result = plan(facts, verbose=True)

    print("\n【汇总】")
    print("  可能状态:", len(result["states"]), " 建议:", len(result["advice"]))
    print("  规则总数:", result["kb_size"])
    print("\n" + DISCLAIMER)


if __name__ == "__main__":
    main()
