# -*- coding: UTF-8 -*-
"""
宠物健康问诊专家系统 — Python 命令行交互入口
用法：python3 cli.py

⚠ 免责声明：本工具仅供科普与娱乐，不构成医疗建议，不能替代执业兽医诊断。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb import CARE_ORDER, build_pet_kb, diagnose, export_kb  # noqa: E402

OPTION_SETS = {
    "物种": ["猫", "狗"],
    "症状": ["呕吐", "腹泻", "食欲不振", "发热", "咳嗽", "皮肤病", "耳螨", "寄生虫",
             "泌尿问题", "流口水", "呼吸困难", "抽搐", "便血", "打喷嚏", "眼睛分泌物",
             "瘙痒", "排便困难", "跛行"],
    "持续时长": ["少于1天", "1-3天", "超过3天"],
    "精神状态": ["活泼", "萎靡", "极度沉郁"],
    "食欲": ["正常", "下降", "废绝"],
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
    kb = build_pet_kb()
    print("=" * 62)
    print("🐾  宠物健康问诊专家系统（猫狗）  v2.1")
    print(f"    已加载 {len(kb)} 条规则 · MYCIN CF 不确定性推理")
    print("=" * 62)
    print("⚠ 仅供科普与娱乐，不替代执业兽医诊断。病情危急请立即就医。")
    if "--demo" in sys.argv:
        result = diagnose({
            "物种": "猫",
            "症状": ["泌尿问题", "呕吐"],
            "持续时长": "1-3天",
            "精神状态": "萎靡",
            "食欲": "下降",
        }, verbose=True)
        print("\n【汇总】")
        print("  护理分级:", result["care"]["name"] if result["care"] else "未判定")
        print("  结论数量:", len(result["conclusions"]), " 建议数量:", len(result["advice"]))
        print("  规则总数:", result["kb_size"])
        return

    facts = {}
    for key, options in OPTION_SETS.items():
        val = choose(key, options, multi=(key == "症状"))
        if val:
            facts[key] = val

    egg = input("\n神秘暗号（可选，输入后有惊喜）: ").strip()
    if egg:
        facts["彩蛋关键词"] = egg

    print("\n正在推理 ...")
    result = diagnose(facts, verbose=True)

    print("\n【汇总】")
    print("  护理分级:", result["care"]["name"] if result["care"] else "未判定")
    print("  结论数量:", len(result["conclusions"]), " 建议数量:", len(result["advice"]))
    print("  规则总数:", result["kb_size"])


if __name__ == "__main__":
    main()
