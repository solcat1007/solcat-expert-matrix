#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""SOLCAT 专家矩阵统一命令行工具（零第三方依赖）。

用法示例：
  python3 tools/matrix_cli.py --list                          # 列出全部 41 个专家
  python3 tools/matrix_cli.py --list --domain tech            # 按领域筛选
  python3 tools/matrix_cli.py --inspect drone                 # 查看输入事实键与规则概览
  python3 tools/matrix_cli.py --demo devops                   # 运行单个领域示例推理
  python3 tools/matrix_cli.py --run aquarium --facts '{"缸龄":"1周内","现象":["死鱼"]}'
  python3 tools/matrix_cli.py --run logic-puzzle --backward 解答 --facts '{"A身份":"骗子"}'
  python3 tools/matrix_cli.py --audit all                     # 全矩阵 7 项形式化静态审计
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "kernel"))
sys.path.insert(0, str(ROOT / "tools"))

import core  # noqa: E402
from kb_audit import audit_kb  # noqa: E402

STRATEGIES = {
    "priority": core.ConflictStrategy.PRIORITY,
    "specificity": core.ConflictStrategy.SPECIFICITY,
    "recency": core.ConflictStrategy.RECENCY,
}


def load_matrix() -> Dict[str, Any]:
    return json.loads((ROOT / "matrix.json").read_text(encoding="utf-8"))


def load_kb_data(slug: str) -> Dict[str, Any]:
    kb_path = ROOT / "experts" / slug / "kb.json"
    if not kb_path.is_file():
        raise SystemExit(f"未找到专家领域：{slug}")
    return json.loads(kb_path.read_text(encoding="utf-8"))


def dict_to_facts(facts_map: Dict[str, Any]) -> List[core.Fact]:
    out: List[core.Fact] = []
    for k, raw in facts_map.items():
        if isinstance(raw, dict) and "value" in raw:
            out.append(core.Fact(str(k), raw["value"], cf=float(raw.get("cf", 1.0))))
        else:
            out.append(core.Fact(str(k), raw, cf=1.0))
    return out


def default_demo_facts(kb_data: Dict[str, Any]) -> Dict[str, Any]:
    facts: Dict[str, Any] = {}
    for r in kb_data.get("rules", []):
        if r.get("egg") or r.get("cf", 0) >= 0.99:
            continue
        for c in r.get("conditions") or []:
            if not isinstance(c, dict) or c.get("required") is False:
                continue
            op = str(c.get("op", "=="))
            if "!" in op or "not" in op or c.get("negate"):
                continue
            k, v = c.get("key"), c.get("value")
            if k and v is not None:
                facts[k] = v
        if facts:
            break
    return facts


def cmd_list(matrix: Dict[str, Any], domain: str, as_json: bool) -> int:
    entries = matrix["experts"]
    if domain:
        entries = [e for e in entries if e.get("domain") == domain]
    if as_json:
        print(json.dumps({
            "expert_count": len(entries),
            "total_rules": sum(e["rules"] for e in entries),
            "total_cases": sum(e["cases_total"] for e in entries),
            "experts": [
                {k: e[k] for k in ("slug", "name", "domain", "rules", "cases_total")}
                for e in entries
            ],
        }, ensure_ascii=False, indent=2))
        return 0
    print(f"SOLCAT 专家系统矩阵（共 {len(entries)} 个领域）")
    print(f"{'Slug':<14} {'Domain':<10} {'Rules':>5} {'Cases':>8}  名称")
    print("-" * 70)
    for e in entries:
        print(f"{e['slug']:<14} {e.get('domain', '') or '-':<10} {e['rules']:>5} {e['cases_total']:>8,}  {e['name']}")
    return 0


def cmd_inspect(slug: str, as_json: bool) -> int:
    data = load_kb_data(slug)
    rep = audit_kb(data)
    cond_samples: Dict[str, List[Any]] = {}
    for r in data.get("rules", []):
        if r.get("egg"):
            continue
        for c in r.get("conditions") or []:
            k = c.get("key")
            v = c.get("value")
            if k and v is not None and len(cond_samples.setdefault(k, [])) < 5 and v not in cond_samples[k]:
                cond_samples[k].append(v)
    payload = {
        "slug": slug,
        "name": data.get("name"),
        "description": data.get("description"),
        "rule_count": rep.rule_count,
        "max_chain_depth": rep.max_chain_depth,
        "avg_cf": rep.avg_cf,
        "input_facts": rep.input_facts,
        "derived_facts": rep.derived_facts,
        "sample_values": cond_samples,
    }
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    print(f"[{slug}] {data.get('name')} ({rep.rule_count} 条规则，最大链深 {rep.max_chain_depth}，平均 CF {rep.avg_cf:.3f})")
    print(f"说明: {data.get('description', '')}")
    print("\n输入事实键与典型取值:")
    for k in rep.input_facts:
        print(f"  - {k}: {cond_samples.get(k, [])}")
    print(f"\n输出结论键 ({len(rep.derived_facts)}): {', '.join(rep.derived_facts)}")
    return 0


def cmd_run(slug: str, facts_map: Dict[str, Any], strategy: str, backward: str, as_json: bool) -> int:
    data = load_kb_data(slug)
    kb = core.KnowledgeBase.from_json(json.dumps(data, ensure_ascii=False))
    eng = core.InferenceEngine(kb, strategy=STRATEGIES.get(strategy, core.ConflictStrategy.PRIORITY))
    input_facts = dict_to_facts(facts_map)

    if backward:
        ok, cf = eng.backward(backward, facts=input_facts)
        payload = {
            "slug": slug,
            "mode": "backward",
            "goal": backward,
            "proved": bool(ok),
            "cf": round(float(cf), 4),
            "trace": eng.get_explanation().timeline(),
        }
        if as_json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print(f"[{slug}] 反向链证明「{backward}」: {'可证明' if ok else '不可证明'} (CF={cf:.3f})")
            for line in payload["trace"]:
                print(" ", line)
        return 0

    input_keys = {f.key for f in input_facts}
    wm = eng.forward(input_facts)
    derived = []
    for k, fact in wm.items():
        if k in input_keys and fact.source == "user":
            continue
        derived.append({"key": k, "value": fact.value, "cf": round(fact.cf, 4), "source": fact.source})
    derived.sort(key=lambda x: -abs(x["cf"]))
    payload = {
        "slug": slug,
        "mode": "forward",
        "strategy": strategy,
        "input_facts": facts_map,
        "conclusions": derived,
        "trace": eng.get_explanation().timeline(),
    }
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"[{slug}] {kb.name} — 正向链推理（策略: {strategy}）")
        for item in derived:
            print(f"  * {item['key']}: {item['value']} (CF={item['cf']:.3f}, {item['source']})")
        print("推理轨迹:")
        for line in payload["trace"]:
            print(" ", line)
    return 0


def cmd_audit(matrix: Dict[str, Any], target: str, as_json: bool) -> int:
    slugs = [e["slug"] for e in matrix["experts"]] if target == "all" else [target]
    reports = []
    total_err = 0
    total_warn = 0
    for s in slugs:
        rep = audit_kb(load_kb_data(s))
        total_err += rep.error_count
        total_warn += rep.warn_count
        d = rep.to_dict()
        d["slug"] = s
        reports.append(d)
    if as_json:
        print(json.dumps({
            "checked": len(reports),
            "error_count": total_err,
            "warn_count": total_warn,
            "reports": reports,
        }, ensure_ascii=False, indent=2))
    else:
        for r in reports:
            status = "PASS" if r["passed"] else "FAIL"
            print(f"{status} {r['slug']:<14} rules={r['rule_count']:>2} depth={r['max_chain_depth']:>2} "
                  f"E={r['error_count']} W={r['warn_count']}")
        print(f"\n审计汇总：{len(reports)} 个知识库，{total_err} ERROR，{total_warn} WARN")
    return 1 if total_err > 0 else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="SOLCAT 专家系统矩阵统一命令行入口")
    ap.add_argument("--list", action="store_true", help="列出矩阵专家列表")
    ap.add_argument("--domain", default="", help="按领域过滤（health/tech/food/nature/learning）")
    ap.add_argument("--inspect", metavar="SLUG", help="查看指定领域的输入事实与规则结构")
    ap.add_argument("--demo", metavar="SLUG", help="运行指定领域（或 all）的默认正向链推理")
    ap.add_argument("--run", metavar="SLUG", help="对指定领域执行推理")
    ap.add_argument("--facts", default="{}", help="JSON 格式输入事实字典")
    ap.add_argument("--strategy", choices=sorted(STRATEGIES), default="priority", help="冲突消解策略")
    ap.add_argument("--backward", default="", help="反向链证明目标结论键")
    ap.add_argument("--audit", metavar="SLUG", help="对指定领域（或 all）执行 7 项静态形式化审计")
    ap.add_argument("--json", action="store_true", help="输出结构化 JSON")
    args = ap.parse_args()

    matrix = load_matrix()
    if args.list:
        return cmd_list(matrix, args.domain, args.json)
    if args.inspect:
        return cmd_inspect(args.inspect, args.json)
    if args.audit:
        return cmd_audit(matrix, args.audit, args.json)
    if args.demo:
        if args.demo == "all":
            for e in matrix["experts"]:
                data = load_kb_data(e["slug"])
                cmd_run(e["slug"], default_demo_facts(data), args.strategy, "", args.json)
            return 0
        data = load_kb_data(args.demo)
        return cmd_run(args.demo, default_demo_facts(data), args.strategy, args.backward, args.json)
    if args.run:
        facts_map = json.loads(args.facts)
        return cmd_run(args.run, facts_map, args.strategy, args.backward, args.json)

    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
