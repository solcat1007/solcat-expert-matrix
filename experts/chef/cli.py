# -*- coding: UTF-8 -*-
"""
智能菜谱搭配专家系统 — Python 命令行交互入口
用法：python3 cli.py
仅供参考，祝你吃得开心。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb import build_chef_kb, export_kb, recommend  # noqa: E402

OPTION_SETS = {
    "食材": ["鸡蛋", "番茄", "土豆", "鸡肉", "牛肉", "豆腐", "青椒", "洋葱", "大蒜",
             "米饭", "面条", "虾", "青菜", "蘑菇", "胡萝卜", "牛奶", "面粉", "香蕉", "柠檬"],
    "口味": ["辣", "清淡", "甜", "酸", "咸鲜", "酸辣"],
    "场景": ["快手", "宴客", "减脂", "早餐", "夜宵"],
    "忌口": ["素食", "无麸质", "坚果过敏", "乳糖不耐"],
}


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
    kb = build_chef_kb()
    print("=" * 62)
    print("🍳  智能菜谱搭配专家系统  v2.1")
    print(f"    已加载 {len(kb)} 条规则 · MYCIN CF 不确定性推理")
    print("=" * 62)
    print("仅供参考，请根据实际食材与身体状况调整。")
    if "--demo" in sys.argv:
        result = recommend({
            "食材": ["番茄", "鸡蛋", "米饭"],
            "口味": "咸鲜",
            "场景": "快手",
            "忌口": [],
        }, verbose=True)
        print("\n【汇总】")
        print("  推荐菜品:", len(result["dishes"]), " 建议:", len(result["advice"]))
        print("  规则总数:", result["kb_size"])
        return

    facts = {}
    for key, options in OPTION_SETS.items():
        val = choose(key, options, multi=(key in ("食材", "忌口")))
        if val:
            facts[key] = val
        elif key in ("食材", "忌口"):
            facts[key] = []

    egg = input("\n神秘暗号（可选，输入后有黑暗惊喜）: ").strip()
    if egg:
        facts["彩蛋关键词"] = egg

    print("\n正在推理 ...")
    result = recommend(facts, verbose=True)

    print("\n【汇总】")
    print("  推荐菜品:", len(result["dishes"]), " 建议:", len(result["advice"]))
    print("  规则总数:", result["kb_size"])


if __name__ == "__main__":
    main()
