#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""SOLCAT 专家系统矩阵 · 全规则/全链条/跨运行时深度自检。

验证范围（覆盖全矩阵 41 个专家、全部产生式规则与彩蛋）：
  1. 静态输入合成 + 多跳前件递归展开，逐一实测每条规则在 Python (kernel/core.py) 中可触发；
  2. 将全部规则测试用例批量送入 Node.js (kernel/engine.js) 对拍，校验触发规则集合、导出事实键值与 CF（误差 < 1e-6）完全一致；
  3. 验证 41 / 41 专家均存在真实多跳（forward 第 >= 2 轮或链深 >= 2）传播与反向链（backward）目标可证明性；
  4. 验证全部彩蛋规则在 Python / JS 双端均可正常解锁。
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "kernel"))
import core  # noqa: E402


NODE_BATCH_RUNNER = r"""
const fs = require("fs");
const path = require("path");
const root = process.argv[1];
const inputFile = process.argv[2];
const EE = require(path.join(root, "kernel", "engine.js"));
const jobs = JSON.parse(fs.readFileSync(inputFile, "utf8"));
const kbCache = new Map();

function toArray(val) {
  return val;
}

const results = [];
for (const job of jobs) {
  if (!kbCache.has(job.slug)) {
    const kbJson = JSON.parse(
      fs.readFileSync(path.join(root, "experts", job.slug, "kb.json"), "utf8")
    );
    kbCache.set(job.slug, kbJson);
  }
  const kb = EE.KnowledgeBase.fromJSON(kbCache.get(job.slug));
  const eng = new EE.InferenceEngine(kb);
  const facts = job.facts.map(([k, v]) => new EE.Fact(k, toArray(v), 1.0, "user"));
  const wm = eng.forward(facts);
  const fired = [];
  const steps = (eng.explanation && eng.explanation.steps) || [];
  for (const step of steps) {
    const rid = step.rule_id || step.ruleId;
    if (step.kind === "fire" && rid) {
      fired.push(rid);
    }
  }
  const outWm = {};
  for (const [k, f] of wm.entries()) {
    outWm[k] = { value: f.value, cf: f.cf };
  }
  let bwProved = null;
  if (job.bw_goal) {
    const engBw = new EE.InferenceEngine(EE.KnowledgeBase.fromJSON(kbCache.get(job.slug)));
    const bwRes = engBw.backward(job.bw_goal, facts);
    bwProved = Boolean(bwRes && bwRes.proved);
  }
  results.push({ id: job.id, fired, wm: outWm, bw_proved: bwProved });
}
process.stdout.write(JSON.stringify(results));
"""


def _build_producer_index(rules: List[dict]) -> Dict[str, List[Tuple[dict, Any]]]:
    """建立 `动作 key -> [(规则, 写入值), ...]` 索引，用于多跳前提展开。"""
    index: Dict[str, List[Tuple[dict, Any]]] = {}
    for r in rules:
        for a in r.get("actions", []):
            k = a.get("key")
            if k:
                index.setdefault(k, []).append((r, a.get("value")))
    return index


def _pick_producer(
    key: str,
    op: str,
    expected: Any,
    producers: Dict[str, List[Tuple[dict, Any]]],
    visited_rules: Set[str],
) -> Optional[dict]:
    cands = producers.get(key, [])
    if not cands:
        return None
    for rule, val in cands:
        if rule["id"] in visited_rules:
            continue
        if op == "==" and val == expected:
            return rule
        if op == "contains" and isinstance(val, str) and isinstance(expected, str) and expected in val:
            return rule
        if op == "true" and bool(val):
            return rule
    for rule, _ in cands:
        if rule["id"] not in visited_rules:
            return rule
    return None


def _collect_leaf_conditions(
    rule: dict,
    producers: Dict[str, List[Tuple[dict, Any]]],
    visited_rules: Optional[Set[str]] = None,
) -> List[dict]:
    """把一条规则的所有条件递归展开为输入事实条件列表（含多跳前件）。"""
    seen = set(visited_rules or set()) | {rule["id"]}
    leaf_conds: List[dict] = []
    for c in rule.get("conditions", []):
        if c.get("required") is False:
            continue
        key = c.get("key", "")
        op = str(c.get("op", "=="))
        val = c.get("value")
        negate = bool(c.get("negate", False))
        if not negate and key in producers:
            up = _pick_producer(key, op, val, producers, seen)
            if up is not None:
                leaf_conds.extend(_collect_leaf_conditions(up, producers, seen))
                continue
        leaf_conds.append(c)
    return leaf_conds


def synthesize_facts(rule: dict, producers: Dict[str, List[Tuple[dict, Any]]]) -> Dict[str, Any]:
    """为规则合成满足全部正/反、区间、集合及多跳依赖的最小输入事实字典。"""
    conds = _collect_leaf_conditions(rule, producers)
    buckets: Dict[str, List[dict]] = {}
    for c in conds:
        k = c.get("key")
        if k:
            buckets.setdefault(k, []).append(c)

    facts: Dict[str, Any] = {}
    for k, clist in buckets.items():
        eq_vals = [c["value"] for c in clist if not c.get("negate") and c.get("op") == "=="]
        in_sets = [set(c["value"]) for c in clist if not c.get("negate") and c.get("op") == "in" and isinstance(c.get("value"), list)]
        true_ops = [c for c in clist if not c.get("negate") and c.get("op") == "true"]
        contains_pos = [c["value"] for c in clist if not c.get("negate") and c.get("op") == "contains"]
        contains_neg = {c["value"] for c in clist if c.get("negate") and c.get("op") == "contains"}
        neq_vals = {c["value"] for c in clist if c.get("negate") or c.get("op") == "!="}

        num_lo: Optional[float] = None
        num_hi: Optional[float] = None
        for c in clist:
            op = c.get("op")
            v = c.get("value")
            if c.get("negate") or not isinstance(v, (int, float)):
                continue
            if op == ">=":
                num_lo = float(v) if num_lo is None else max(num_lo, float(v))
            elif op == ">":
                num_lo = float(v) + 1.0 if num_lo is None else max(num_lo, float(v) + 1.0)
            elif op == "<=":
                num_hi = float(v) if num_hi is None else min(num_hi, float(v))
            elif op == "<":
                num_hi = float(v) - 1.0 if num_hi is None else min(num_hi, float(v) - 1.0)

        if eq_vals:
            facts[k] = eq_vals[0]
        elif in_sets:
            common = set.intersection(*in_sets)
            picked = next((x for x in sorted(map(str, common)) if x not in neq_vals), None)
            if picked is not None:
                # 还原原列表元素类型
                first_list = next(c["value"] for c in clist if c.get("op") == "in")
                facts[k] = next((x for x in first_list if str(x) == picked), picked)
            else:
                facts[k] = next(iter(in_sets[0]))
        elif true_ops:
            facts[k] = True
        elif num_lo is not None or num_hi is not None:
            if num_lo is not None and num_hi is not None:
                val = (num_lo + num_hi) / 2.0
                if abs(val - round(val)) < 1e-9:
                    val = int(round(val))
            elif num_lo is not None:
                val = int(num_lo) if abs(num_lo - round(num_lo)) < 1e-9 else num_lo
            else:
                val = int(num_hi) if abs(num_hi - round(num_hi)) < 1e-9 else num_hi
            facts[k] = val
        elif contains_pos:
            items: List[Any] = []
            for v in contains_pos:
                if v not in contains_neg and v not in items:
                    items.append(v)
            facts[k] = items[0] if len(items) == 1 else items
        elif contains_neg or neq_vals:
            facts[k] = "__solcat_other__"

    return facts


def run_deep_suite(require_node: bool = True, verbose: bool = True) -> dict:
    matrix = json.loads((ROOT / "matrix.json").read_text(encoding="utf-8"))
    total_rules = 0
    total_eggs = 0
    multihop_experts = 0
    bw_passed = 0
    errors: List[str] = []
    node_jobs: List[dict] = []
    py_snapshots: Dict[Tuple[str, str], dict] = {}

    for entry in matrix["experts"]:
        slug = entry["slug"]
        kb_data = json.loads((ROOT / "experts" / slug / "kb.json").read_text(encoding="utf-8"))
        rules = kb_data.get("rules", [])
        producers = _build_producer_index(rules)
        expert_has_multihop = False
        expert_bw_checked = False

        for r in rules:
            total_rules += 1
            is_egg = bool(r.get("egg")) or "EGG" in r["id"]
            if is_egg:
                total_eggs += 1

            facts_dict = synthesize_facts(r, producers)
            kb_obj = core.KnowledgeBase.from_dict(kb_data)
            eng = core.InferenceEngine(kb_obj)
            fact_objs = [core.Fact(k, v) for k, v in facts_dict.items()]
            wm = eng.forward(fact_objs)
            steps = eng.get_explanation().steps
            fired = [s.rule_id for s in steps if s.kind == "fire" and s.rule_id]
            start_iters = [s for s in steps if s.kind == "fire" and "第1轮" not in s.message]
            if start_iters:
                expert_has_multihop = True

            if r["id"] not in fired:
                errors.append(f"{slug}/{r['id']}: Python 规则未触发 (facts={facts_dict}, fired={fired})")

            # 挑选每个专家第一条非彩蛋规则验证 backward()
            bw_goal: Optional[str] = None
            if not expert_bw_checked and not is_egg:
                primary_action = next(
                    (a["key"] for a in r.get("actions", [])
                     if ":" not in a["key"] and not a["key"].startswith("建议#")
                     and a["key"] not in ("分级", "路径")),
                    None,
                )
                if primary_action:
                    bw_goal = primary_action
                    bw_eng = core.InferenceEngine(core.KnowledgeBase.from_dict(kb_data))
                    ok_bw, bw_cf = bw_eng.backward(bw_goal, fact_objs)
                    if not ok_bw or bw_cf <= 0.2:
                        errors.append(f"{slug}/{r['id']}: Python backward({bw_goal!r}) 失败 (ok={ok_bw}, cf={bw_cf:.3f})")
                    else:
                        bw_passed += 1
                    expert_bw_checked = True

            key_tuple = (slug, r["id"])
            py_snapshots[key_tuple] = {
                "fired": set(fired),
                "wm": {k: (f.value, float(f.cf)) for k, f in wm.items()},
                "bw_goal": bw_goal,
            }
            node_jobs.append({
                "id": f"{slug}:{r['id']}",
                "slug": slug,
                "rule_id": r["id"],
                "facts": [[k, v] for k, v in facts_dict.items()],
                "bw_goal": bw_goal,
            })

        if expert_has_multihop:
            multihop_experts += 1
        else:
            errors.append(f"{slug}: 未观测到第 >= 2 轮多跳前向触发")
        if not expert_bw_checked:
            errors.append(f"{slug}: 未完成 backward() 目标可证明性检查")

    # Node.js kernel/engine.js 批量跨端对拍
    node_bin = shutil.which("node")
    node_checked = 0
    if not node_bin:
        if require_node:
            errors.append("缺少 Node.js 运行时，无法执行全规则跨端对拍")
    else:
        tmp_dir = ROOT / "tools" / ".tmp"
        tmp_dir.mkdir(exist_ok=True)
        jobs_file = tmp_dir / "deep_jobs.json"
        try:
            jobs_file.write_text(json.dumps(node_jobs, ensure_ascii=False), encoding="utf-8")
            proc = subprocess.run(
                [node_bin, "-e", NODE_BATCH_RUNNER, str(ROOT), str(jobs_file)],
                capture_output=True, text=True, timeout=90, encoding="utf-8",
            )
            if proc.returncode != 0:
                errors.append(f"Node 批量对拍进程失败: {proc.stderr[-400:]}")
            else:
                js_results = json.loads(proc.stdout)
                for res in js_results:
                    node_checked += 1
                    slug, rid = res["id"].split(":", 1)
                    snap = py_snapshots[(slug, rid)]
                    js_fired = set(res["fired"])
                    if js_fired != snap["fired"]:
                        errors.append(
                            f"{slug}/{rid}: 触发规则不一致 Py={sorted(snap['fired'])} JS={sorted(js_fired)}"
                        )
                        continue
                    for k, (py_val, py_cf) in snap["wm"].items():
                        if k not in res["wm"]:
                            errors.append(f"{slug}/{rid}: JS 缺少导出事实 {k!r}")
                            break
                        js_val = res["wm"][k]["value"]
                        js_cf = float(res["wm"][k]["cf"])
                        if js_val != py_val:
                            errors.append(f"{slug}/{rid}: 事实 {k!r} 值不一致 Py={py_val!r} JS={js_val!r}")
                            break
                        if abs(js_cf - py_cf) > 1e-6:
                            errors.append(f"{slug}/{rid}: 事实 {k!r} CF 偏差过大 Py={py_cf:.6f} JS={js_cf:.6f}")
                            break
                    if snap["bw_goal"] and res["bw_proved"] is not True:
                        errors.append(f"{slug}/{rid}: JS backward({snap['bw_goal']!r}) 失败")
        finally:
            if jobs_file.exists():
                jobs_file.unlink()
            try:
                tmp_dir.rmdir()
            except OSError:
                pass

    summary = {
        "experts": len(matrix["experts"]),
        "rules_tested": total_rules,
        "eggs_tested": total_eggs,
        "multihop_experts": multihop_experts,
        "backward_passed": bw_passed,
        "node_parity_jobs": node_checked,
        "errors": errors,
    }
    if verbose:
        print(
            f"DEEP_TEST experts={summary['experts']} rules={total_rules} "
            f"eggs={total_eggs} multihop={multihop_experts}/{summary['experts']} "
            f"backward={bw_passed}/{summary['experts']} node_jobs={node_checked} "
            f"errors={len(errors)}"
        )
        for e in errors[:20]:
            print("  -", e)
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description="SOLCAT 专家系统矩阵全规则跨端深度自检")
    ap.add_argument("--no-node", action="store_true", help="跳过 Node.js 跨端对拍")
    args = ap.parse_args()
    summary = run_deep_suite(require_node=not args.no_node, verbose=True)
    if summary["errors"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
