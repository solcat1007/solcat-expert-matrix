#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""重新计算并更新 matrix.json 的文件清单、SHA256、规则/案例统计与领域分类。"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASE_SHARD_RE = re.compile(r"^cases-\d+\.json$")

DOMAIN_MAP = {
    # health (8)
    "med": "health", "emergency": "health", "psychology": "health", "nutrition": "health",
    "fitness": "health", "skincare": "health", "pet": "health", "sleep": "health",
    # tech (10)
    "prompt": "tech", "sec": "tech", "devops": "tech", "network": "tech",
    "dba": "tech", "car": "tech", "career": "tech", "pc-build": "tech",
    "watch": "tech", "drone": "tech",
    # food (8)
    "chef": "food", "baking": "food", "coffee": "food", "tea": "food",
    "wine": "food", "cocktail": "food", "beer": "food", "perfume": "food",
    # nature (7)
    "plant": "nature", "aquarium": "nature", "fishing": "nature", "camping": "nature",
    "astronomy": "nature", "weather": "nature", "bicycle": "nature",
    # learning (8)
    "logic-puzzle": "learning", "chess": "learning", "study": "learning", "language": "learning",
    "music": "learning", "photo": "learning", "legal": "learning", "financial": "learning",
}


def main() -> None:
    manifest_path = ROOT / "matrix.json"
    matrix = json.loads(manifest_path.read_text(encoding="utf-8"))
    shared_md5 = hashlib.md5((ROOT / "kernel" / "engine.js").read_bytes()).hexdigest()
    matrix["shared_engine_md5"] = shared_md5

    total_rules = 0
    total_cases = 0
    for entry in matrix["experts"]:
        slug = entry["slug"]
        dirpath = ROOT / "experts" / slug
        kb = json.loads((dirpath / "kb.json").read_text(encoding="utf-8"))
        cases = json.loads((dirpath / "cases.json").read_text(encoding="utf-8"))

        entry["domain"] = DOMAIN_MAP.get(slug, entry.get("domain", ""))
        entry["rules"] = len(kb.get("rules", []))
        entry["cases_total"] = int(cases.get("total", 0))
        entry["engine_md5"] = hashlib.md5((dirpath / "engine.js").read_bytes()).hexdigest()

        shards = {}
        file_meta = {}
        for p in sorted(dirpath.rglob("*")):
            if not p.is_file() or "__pycache__" in p.parts:
                continue
            rel = p.relative_to(dirpath).as_posix()
            raw = p.read_bytes()
            file_meta[rel] = {
                "size": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
            }
            if CASE_SHARD_RE.match(rel):
                shard_data = json.loads(raw.decode("utf-8"))
                shards[rel] = int(shard_data.get("count", 0))

        entry["shards"] = shards
        entry["files"] = file_meta
        total_rules += entry["rules"]
        total_cases += entry["cases_total"]

    matrix["expert_count"] = len(matrix["experts"])
    matrix["total_rules"] = total_rules
    matrix["total_cases"] = total_cases

    manifest_path.write_text(
        json.dumps(matrix, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        f"Updated matrix.json: {matrix['expert_count']} experts, "
        f"{matrix['total_rules']} rules, {matrix['total_cases']} cases"
    )


if __name__ == "__main__":
    main()
