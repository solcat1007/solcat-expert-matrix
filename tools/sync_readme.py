#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""根据 matrix.json 同步根目录 README.md 的徽章、规模总览与 41 领域索引表。"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    matrix = json.loads((ROOT / "matrix.json").read_text(encoding="utf-8"))
    readme_path = ROOT / "README.md"
    text = readme_path.read_text(encoding="utf-8")

    n_exp = matrix["expert_count"]
    n_rules = matrix["total_rules"]
    n_cases = matrix["total_cases"]
    ten_k = sorted(e["slug"] for e in matrix["experts"] if e["cases_total"] >= 10000)
    ten_k_list = " / ".join(f"`{s}`" for s in ten_k)

    text = re.sub(r"experts-\d+-0f766e", f"experts-{n_exp}-0f766e", text)
    text = re.sub(r"rules-\d+-2563eb", f"rules-{n_rules}-2563eb", text)
    text = re.sub(r"cases-\d+-b45309", f"cases-{n_cases}-b45309", text)

    text = re.sub(
        r"\| 产生式规则总数 \| \*\*[\d,]+\*\* \|",
        f"| 产生式规则总数 | **{n_rules:,}** |",
        text,
    )
    text = re.sub(
        r"\| 案例资料库总量 \| \*\*[\d,]+\*\* \|",
        f"| 案例资料库总量 | **{n_cases:,}** |",
        text,
    )
    text = re.sub(
        r"\| 已达 1 万条阶段目标 \| \*\*[^\n]+ \|",
        f"| 已达 1 万条阶段目标 | **{len(ten_k)} / {n_exp}**（{ten_k_list}） |",
        text,
    )

    rows = [
        "| 领域目录 | 专家系统名称 | 所属域 | 规则数 | 案例数 | 归档状态 |",
        "| :--- | :--- | :--- | ---: | ---: | :--- |",
    ]
    for e in sorted(matrix["experts"], key=lambda x: x["slug"]):
        slug = e["slug"]
        rows.append(
            f"| [{slug}](experts/{slug}/) | {e['name']} | `{e.get('domain', '-')}` | "
            f"{e['rules']} | {e['cases_total']:,} | 已并入 `experts/{slug}/` |"
        )
    new_table = "\n".join(rows)

    pattern = re.compile(
        r"(\| 领域目录 \| 专家系统名称 \|[^\n]*\n\| :--- \| :--- \|[^\n]*\n(?:\| [^\n]+\n)+)"
    )
    assert pattern.search(text), "未能匹配 README.md 专家系统索引表"
    text = pattern.sub(new_table + "\n", text, count=1)

    readme_path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Synced README.md: {n_exp} experts, {n_rules} rules, {n_cases} cases ({len(ten_k)}/{n_exp} at 10k)")


if __name__ == "__main__":
    main()
