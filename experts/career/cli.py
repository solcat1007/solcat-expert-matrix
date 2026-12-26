# -*- coding: UTF-8 -*-
"""
IT 职业规划专家系统 — Python 命令行交互入口
用法：python3 cli.py
仅供参考。
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb import build_career_kb, export_kb, plan  # noqa: E402

OPTION_SETS = {
    "技能": ["HTML/CSS", "JavaScript", "TypeScript", "React", "Vue", "Node.js", "Java",
             "Spring Boot", "Python", "Go", "C++", "SQL", "Redis", "Docker", "Kubernetes",
             "Linux", "机器学习", "深度学习", "PyTorch", "数据分析", "Excel", "测试框架",
             "Selenium", "网络安全", "渗透测试", "嵌入式", "C语言", "Figma", "Axure", "沟通协作"],
    "兴趣": ["前端交互", "底层系统", "数据洞察", "算法模型", "自动化运维", "质量保障",
             "产品规划", "攻防安全", "硬件开发"],
    "工作年限": ["应届生", "1-3年", "3-5年", "5年以上"],
    "学历": ["大专", "本科", "硕士", "博士"],
    "期望": ["高薪", "稳定", "创新", "平衡"],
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
    kb = build_career_kb()
    print("=" * 62)
    print("🧭  IT 职业规划专家系统  v2.1")
    print(f"    已加载 {len(kb)} 条规则 · MYCIN CF 不确定性推理")
    print("=" * 62)
    print("仅供参考，实际发展取决于个人努力、行业环境与时机的综合作用。")
    if "--demo" in sys.argv:
        result = plan({
            "技能": ["Python", "SQL", "机器学习", "深度学习", "PyTorch"],
            "兴趣": "算法模型",
            "工作年限": "3-5年",
            "学历": "硕士",
            "期望": ["高薪", "创新"],
        }, verbose=True)
        print("\n【汇总】")
        print("  推荐岗位:", len(result["jobs"]), " 建议:", len(result["advice"]))
        print("  规则总数:", result["kb_size"])
        return

    facts = {}
    for key, options in OPTION_SETS.items():
        val = choose(key, options, multi=(key in ("技能", "期望")))
        if val:
            facts[key] = val
        elif key in ("技能", "期望"):
            facts[key] = []

    egg = input("\n神秘暗号（可选，输入后有惊喜）: ").strip()
    if egg:
        facts["彩蛋关键词"] = egg

    print("\n正在推理 ...")
    result = plan(facts, verbose=True)

    print("\n【汇总】")
    print("  推荐岗位:", len(result["jobs"]), " 建议:", len(result["advice"]))
    print("  规则总数:", result["kb_size"])


if __name__ == "__main__":
    main()
