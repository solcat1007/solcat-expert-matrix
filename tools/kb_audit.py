#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""SOLCAT 产生式知识库静态一致性审计器（矩阵共享模块）。

对任意 kb.json 执行 7 项形式化静态检查（零第三方依赖）：
  1. DUP_RULE_ID            重复规则 ID
  2. EMPTY_RULE             空前提或空动作规则
  3. CF_OUT_OF_RANGE        规则或动作 CF 越界（要求 0.6–0.99 / [-1, 1]）
  4. CONTRADICTORY_PREMISE  单条规则内部条件自相矛盾（永不可触发死规则）
  5. RULE_CYCLE             规则-事实依赖有向图存在循环推导环
  6. SHADOWED_RULE          完全同前提的重复断言或同优先级歧义冲突
  7. UNCONSUMED_FACT        非终端中间结论未被任何下游规则消费
"""
from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional, Set, Tuple

TERMINAL_PREFIXES = (
    "建议", "故障原因", "诊断", "结论", "推荐", "风险", "方案", "定性", "评估", "步骤", "提示", "等级"
)


@dataclass
class Finding:
    severity: str       # "ERROR" | "WARN" | "INFO"
    code: str
    rule_id: str
    message: str


@dataclass
class AuditReport:
    kb_name: str
    rule_count: int
    input_facts: List[str]
    derived_facts: List[str]
    max_chain_depth: int
    avg_cf: float
    findings: List[Finding]

    @property
    def error_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == "ERROR")

    @property
    def warn_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == "WARN")

    @property
    def passed(self) -> bool:
        return self.error_count == 0

    def to_dict(self) -> Dict[str, Any]:
        payload = asdict(self)
        payload["passed"] = self.passed
        payload["error_count"] = self.error_count
        payload["warn_count"] = self.warn_count
        return payload


def _is_terminal_key(key: str, action_type: str = "assert") -> bool:
    if action_type == "recommend":
        return True
    return any(key.startswith(p) or (":" in key) for p in TERMINAL_PREFIXES)


def _check_contradictory_conditions(conditions: List[Dict[str, Any]]) -> Optional[str]:
    """检测同一条规则内部是否存在明显互斥的前提条件。"""
    eq_vals: Dict[str, Set[str]] = defaultdict(set)
    neq_vals: Dict[str, Set[str]] = defaultdict(set)
    lower_bounds: Dict[str, List[Tuple[float, bool]]] = defaultdict(list)
    upper_bounds: Dict[str, List[Tuple[float, bool]]] = defaultdict(list)

    for c in conditions:
        key = str(c.get("key", "")).strip()
        op = str(c.get("op", "==")).strip()
        neg = bool(c.get("negate", False))
        val = c.get("value")
        if not key:
            continue

        eff_op = op
        if neg:
            invert = {"==": "!=", "!=": "==", ">": "<=", ">=": "<", "<": ">=", "<=": ">"}
            eff_op = invert.get(op, f"!{op}")

        sval = json.dumps(val, ensure_ascii=False, sort_keys=True)
        if eff_op == "==":
            eq_vals[key].add(sval)
        elif eff_op == "!=":
            neq_vals[key].add(sval)

        if isinstance(val, (int, float)) and not isinstance(val, bool):
            fval = float(val)
            if eff_op == ">":
                lower_bounds[key].append((fval, True))
            elif eff_op == ">=":
                lower_bounds[key].append((fval, False))
            elif eff_op == "<":
                upper_bounds[key].append((fval, True))
            elif eff_op == "<=":
                upper_bounds[key].append((fval, False))
            elif eff_op == "==":
                lower_bounds[key].append((fval, False))
                upper_bounds[key].append((fval, False))

    for key, vals in eq_vals.items():
        if len(vals) > 1:
            return f"事实键 '{key}' 同时要求等于多个互斥值: {sorted(vals)}"
        only = next(iter(vals))
        if only in neq_vals.get(key, set()):
            return f"事实键 '{key}' 同时要求 == {only} 且 != {only}"

    for key in set(lower_bounds.keys()) & set(upper_bounds.keys()):
        max_lo, lo_strict = max(lower_bounds[key], key=lambda x: (x[0], x[1]))
        min_hi, hi_strict = min(upper_bounds[key], key=lambda x: (x[0], not x[1]))
        if max_lo > min_hi or (max_lo == min_hi and (lo_strict or hi_strict)):
            return f"事实键 '{key}' 数值区间为空集（下界 {max_lo} 与上界 {min_hi} 互斥）"

    return None


def audit_kb(data: Dict[str, Any]) -> AuditReport:
    """对知识库字典执行静态形式化一致性检查。"""
    kb_name = str(data.get("name", "未命名知识库"))
    rules = data.get("rules", [])
    if not isinstance(rules, list):
        raise ValueError("知识库 JSON 格式错误：'rules' 必须为数组")

    findings: List[Finding] = []
    seen_ids: Set[str] = set()
    cond_keys_all: Set[str] = set()
    act_keys_all: Set[str] = set()
    non_terminal_produced: Dict[str, List[str]] = defaultdict(list)

    producers_of: Dict[str, List[str]] = defaultdict(list)
    rule_cond_keys: Dict[str, Set[str]] = {}
    premise_signatures: Dict[Tuple[Tuple[str, str, str, bool], ...], List[Dict[str, Any]]] = defaultdict(list)
    cfs: List[float] = []

    for idx, r in enumerate(rules):
        rid = str(r.get("id", f"#idx-{idx}")).strip() or f"#idx-{idx}"
        conds = r.get("conditions") or []
        acts = r.get("actions") or []
        cf = r.get("cf", 1.0)
        enabled = r.get("enabled", True)

        if rid in seen_ids:
            findings.append(Finding("ERROR", "DUP_RULE_ID", rid, f"重复的规则 ID '{rid}'"))
        seen_ids.add(rid)

        if not enabled:
            findings.append(Finding("INFO", "DISABLED_RULE", rid, "规则处于禁用状态 (enabled=false)"))

        if not conds or not acts:
            findings.append(Finding("ERROR", "EMPTY_RULE", rid, "规则缺少前提条件 (conditions) 或结论动作 (actions)"))

        try:
            cf_val = float(cf)
            cfs.append(cf_val)
            if not (-1.0 <= cf_val <= 1.0):
                findings.append(Finding("ERROR", "CF_OUT_OF_RANGE", rid, f"规则 CF={cf_val} 超出合法区间 [-1.0, 1.0]"))
            elif abs(cf_val) < 1e-9:
                findings.append(Finding("WARN", "ZERO_CF_RULE", rid, "规则 CF=0，触发后不会产生任何有效置信度"))
        except (TypeError, ValueError):
            findings.append(Finding("ERROR", "CF_OUT_OF_RANGE", rid, f"规则 CF='{cf}' 不是合法数值"))

        for a in acts:
            acf = a.get("cf", 1.0)
            try:
                acf_val = float(acf)
                if not (-1.0 <= acf_val <= 1.0):
                    findings.append(Finding("ERROR", "CF_OUT_OF_RANGE", rid, f"动作 '{a.get('key')}' 的 CF={acf_val} 超出 [-1.0, 1.0]"))
            except (TypeError, ValueError):
                findings.append(Finding("ERROR", "CF_OUT_OF_RANGE", rid, f"动作 CF='{acf}' 不是合法数值"))

        contra = _check_contradictory_conditions(conds)
        if contra:
            findings.append(Finding("ERROR", "CONTRADICTORY_PREMISE", rid, f"死规则（前提自相矛盾）：{contra}"))

        r_ckeys: Set[str] = set()
        sig_items = []
        for c in conds:
            k = str(c.get("key", "")).strip()
            if k:
                cond_keys_all.add(k)
                r_ckeys.add(k)
                sig_items.append((
                    k,
                    str(c.get("op", "==")),
                    json.dumps(c.get("value"), ensure_ascii=False, sort_keys=True),
                    bool(c.get("negate", False)),
                ))
        rule_cond_keys[rid] = r_ckeys
        if sig_items:
            premise_signatures[tuple(sorted(set(sig_items)))].append(r)

        for a in acts:
            ak = str(a.get("key", "")).strip()
            atype = str(a.get("action_type", "assert")).strip()
            if ak:
                act_keys_all.add(ak)
                producers_of[ak].append(rid)
                if not _is_terminal_key(ak, atype):
                    non_terminal_produced[ak].append(rid)

    def _primary_actions(rule_obj: Dict[str, Any]) -> Set[Tuple[str, str]]:
        out: Set[Tuple[str, str]] = set()
        for a in (rule_obj.get("actions") or []):
            ak = str(a.get("key", "")).strip()
            at = str(a.get("action_type", "assert")).strip()
            if not ak or at == "recommend" or ak in ("分级", "彩蛋") or ak.startswith("建议"):
                continue
            out.add((ak, json.dumps(a.get("value"), ensure_ascii=False, sort_keys=True)))
        return out

    for sig, group in premise_signatures.items():
        if len(group) < 2:
            continue
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                r1, r2 = group[i], group[j]
                id1, id2 = str(r1.get("id")), str(r2.get("id"))
                a1 = _primary_actions(r1)
                a2 = _primary_actions(r2)
                if a1 & a2:
                    findings.append(Finding("WARN", "SHADOWED_RULE", f"{id1},{id2}", f"规则 {id1} 与 {id2} 前提完全相同且重复断言相同结论"))
                elif r1.get("priority", 0) == r2.get("priority", 0):
                    k1 = {k for k, _ in a1}
                    k2 = {k for k, _ in a2}
                    if k1 & k2:
                        findings.append(Finding("WARN", "SHADOWED_RULE", f"{id1},{id2}", f"规则 {id1} 与 {id2} 前提相同、优先级相同，但对 {sorted(k1 & k2)} 给出不同结论"))

    adj: Dict[str, Set[str]] = defaultdict(set)
    all_rids = [str(r.get("id", f"#idx-{i}")) for i, r in enumerate(rules)]
    for rid, ckeys in rule_cond_keys.items():
        for ck in ckeys:
            for prod_rid in producers_of.get(ck, []):
                adj[prod_rid].add(rid)

    WHITE, GRAY, BLACK = 0, 1, 2
    color: Dict[str, int] = {rid: WHITE for rid in all_rids}
    stack: List[str] = []
    reported_cycles: Set[Tuple[str, ...]] = set()

    def dfs(u: str) -> None:
        color[u] = GRAY
        stack.append(u)
        for v in sorted(adj.get(u, ())):
            if color.get(v, WHITE) == GRAY:
                idx = stack.index(v)
                cyc = stack[idx:] + [v]
                canon = tuple(cyc)
                if canon not in reported_cycles:
                    reported_cycles.add(canon)
                    findings.append(Finding("ERROR", "RULE_CYCLE", v, "检测到规则循环依赖环: " + " -> ".join(cyc)))
            elif color.get(v, WHITE) == WHITE:
                dfs(v)
        stack.pop()
        color[u] = BLACK

    for rid in all_rids:
        if color[rid] == WHITE:
            dfs(rid)

    memo_depth: Dict[str, int] = {}
    visiting: Set[str] = set()

    def depth(u: str) -> int:
        if u in memo_depth:
            return memo_depth[u]
        if u in visiting:
            return 0
        visiting.add(u)
        best = 1
        for v in adj.get(u, ()):
            best = max(best, 1 + depth(v))
        visiting.remove(u)
        memo_depth[u] = best
        return best

    max_depth = max((depth(rid) for rid in all_rids), default=0)

    for fk, rids in sorted(non_terminal_produced.items()):
        if fk not in cond_keys_all:
            findings.append(Finding(
                "INFO",
                "UNCONSUMED_FACT",
                ",".join(rids),
                f"中间事实 '{fk}' 由规则 {rids} 产生，但未被任何下游规则引用",
            ))

    input_facts = sorted(cond_keys_all - act_keys_all)
    derived_facts = sorted(act_keys_all)
    avg_cf = round(sum(cfs) / len(cfs), 4) if cfs else 0.0

    return AuditReport(
        kb_name=kb_name,
        rule_count=len(rules),
        input_facts=input_facts,
        derived_facts=derived_facts,
        max_chain_depth=max_depth,
        avg_cf=avg_cf,
        findings=findings,
    )
