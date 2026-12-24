# -*- coding: UTF-8 -*-
"""自行车故障诊断与养护专家系统 — Python 交互式命令行推理入口。"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb import build_kb, diagnose, FACT_CONFIG, EGG_BANNER


def ask_multi(group):
    print("\n【%s】可多选，输入序号（逗号分隔），回车跳过：" % group["label"])
    for i, v in enumerate(group["options"], 1):
        print("  %2d. %s" % (i, v))
    raw = input("  > ").strip()
    picked = []
    for token in raw.replace("，", ",").split(","):
        token = token.strip()
        if token.isdigit() and 1 <= int(token) <= len(group["options"]):
            picked.append(group["options"][int(token) - 1])
    return picked


def ask_single(group):
    print("\n【%s】" % group["label"])
    for i, v in enumerate(group["options"], 1):
        print("  %2d. %s" % (i, v))
    raw = input("  输入序号（回车跳过）> ").strip()
    if raw.isdigit() and 1 <= int(raw) <= len(group["options"]):
        return group["options"][int(raw) - 1]
    return None


def collect():
    facts = {}
    for g in FACT_CONFIG["multi"]:
        v = ask_multi(g)
        if v:
            facts[g["key"]] = v
    for g in FACT_CONFIG["single"]:
        v = ask_single(g)
        if v is not None:
            facts[g["key"]] = v
    for g in FACT_CONFIG["number"]:
        raw = input("\n【%s】输入数字（回车跳过）> " % g["label"]).strip()
        if raw:
            try:
                facts[g["key"]] = float(raw) if "." in raw else int(raw)
            except ValueError:
                print("  忽略无效输入")
    for g in FACT_CONFIG["text"]:
        raw = input("\n【%s】> " % g["label"]).strip()
        if raw:
            facts[g["key"]] = raw
    return facts


def main():
    print(EGG_BANNER)
    print("🚲 自行车故障诊断与养护专家系统")
    print("⚠ 本系统仅供自行车养护与故障排查科普演示，结论为通用参考，不构成维修安全或专业技师意见；涉及刹车、转向、车轮等关键安全部件请交由专业车店检修。")
    if "--demo" in sys.argv:
        diagnose(FACT_CONFIG["demo"])
        return
    print("\n规则库共 %d 条产生式规则。" % len(build_kb()))
    while True:
        facts = collect()
        if not facts:
            print("未输入任何事实，已退出。")
            break
        diagnose(facts)
        again = input("\n继续推理？(y/N) > ").strip().lower()
        if again != "y":
            break


if __name__ == "__main__":
    main()
