#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
"""SOLCAT 专家矩阵 · 案例资料库阶梯扩充生成器（零第三方依赖）。

用法：
    CASES_TARGET=10000 python3 corpus/gen_corpus.py experts/coffee experts/network

环境变量：
    CASES_TARGET  单个专家的目标案例条数（默认 3600；阶梯目标 3600 / 10000 / 100000 / 200000）
    CASES_SHARD   单片上限（默认 20000，超过时自动拆分为 cases-01.json ...）

输出约定：
    - 仅写 cases.json（以及 >20000 条时的 cases-XX.json 分片），不生成任何前端文件；
    - 案例由 kb.json 的启用业务规则系统性派生，是结构化教学演示数据，非真实个案；
    - 同一 (slug, target) 的输出完全确定，可重复生成并做字节级校验。
"""
import argparse
import json
import os
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from domain_config import DOMAINS, DEFAULT

SHARD_LIMIT = 20000
FALLBACK_VALUES = {
    "spirit": ["尚可"], "appetite": ["正常"], "days": ["1天", "2天", "3天", "约1周"],
    "home": ["无特殊", "体健"], "season": ["春季", "夏季", "秋季", "冬季"],
    "part": ["局部", "整体"], "scene": ["日常场景", "使用中"], "mileage": ["5万"],
    "asset": ["终端"], "period": ["工作时间"], "taste": ["清淡"], "diet": ["无特殊"],
    "expect": ["成长"], "amount": ["万元级"], "income": ["中等"], "risk": ["稳健"],
    "goal": ["增值"], "bf": ["正常"], "db": ["数据库"], "scale": ["GB级"],
    "scope": ["局部"], "device": ["路由器"], "layer": ["网络层"], "stage": ["运行"],
    "platform": ["Docker"], "subject": ["综合"], "hours": ["2"], "conscious": ["清醒"],
    "breath": ["正常"], "env": ["居家"], "duration": ["数周"], "severity": ["中度"],
    "support": ["一般"], "gear": ["手冲 V60", "意式机", "法压壶"],
    "roast": ["浅烘", "中烘", "深烘"], "ware": ["玻璃杯", "盖碗"],
    "tea": ["绿茶", "乌龙茶"], "habit": ["三餐规律", "规律运动"],
}


def cond_to_fact(c):
    key, op, val = c.get("key", ""), c.get("op", ""), c.get("value", "")
    neg = c.get("negate", False)
    if any(key.startswith(p) for p in ("诊断:", "菜品:", "岗位:", "推荐:", "方案:", "结论:", "状态:", "分级:")):
        show, basis = f"前置判断「{val}」", f"前置推导「{val}」"
    elif op == "in" and isinstance(val, list):
        joined = "/".join(str(x) for x in val)
        show, basis = f"{key}为{joined}", f"{key}∈[{joined}]"
    elif op == "contains":
        show = f"{key}{val}"
        basis = f"{key}含「{val}」"
    elif op == ">=":
        show, basis = f"{key}{val}以上", f"{key}>={val}"
    elif op == ">":
        show, basis = f"{key}超过{val}", f"{key}>{val}"
    elif op == "<=":
        show, basis = f"{key}{val}以内", f"{key}<={val}"
    elif op == "<":
        show, basis = f"{key}不足{val}", f"{key}<{val}"
    elif op in ("==", "!="):
        show = f"{key}{'否' if val in ('否', 'false', 'False', False) else val}" if key in ("发热", "群体发病") else f"{key}{val}"
        basis = f"{key}{op}{val}"
    else:
        show, basis = f"{key}{val}", f"{key}={val}"
    if neg:
        show, basis = "无" + show, "非" + basis
    return show, basis


def rule_actions(r):
    diag, advice, level = "", "", ""
    for a in r.get("actions", []):
        k, v = a.get("key", ""), str(a.get("value", ""))
        at = a.get("action_type", "")
        if at == "recommend" or k.startswith("建议"):
            advice = advice or v
        elif k in ("分级", "level", "紧急程度") or "分级" in k:
            level = level or v
        elif (
            k in ("诊断", "结论", "diag")
            or any(k.startswith(p) for p in ("诊断:", "菜品:", "岗位:", "推荐:", "方案:", "结论:", "状态:", "分级:"))
        ):
            diag = diag or v
    return diag or r.get("name", ""), advice, level or r.get("level", "") or (r.get("tags") or [""])[0]


NARR_WHEN = (
    "近期初查阶段：", "本周复盘期间：", "日常实操排查中，", "集中自检时，",
    "连续观察数日后：", "本次例行评估显示：", "现场核验过程中：", "阶段性复核记录：",
    "结合过往经历看，", "在当前条件下，",
)
NARR_OBS = (
    "关键证据链稳定可复现", "各前置指标之间存在协同放大效应", "局部表现已偏离常规基线",
    "多维度约束均呈正向匹配", "相关边界条件需同步纳入评估", "已达到规则触发的主导阈值",
    "伴随特征对置信度提升显著", "结合辅助线索可基本收敛",
    "建议按优先级顺序分步响应", "现场复测结果与预期模式高度吻合",
)
NARR_TAIL = (
    "优先聚焦核心矛盾处置", "持续追踪变化趋势", "注意区分偶发扰动与系统性诱因",
    "保留原始依据以便后续交叉核验", "动态微调参数观察反馈", "避免单一维度误判",
    "建议配合二阶衍生规则进一步排查", "建议记录处置前后的对比基线",
)


def gen_narrative(rng, cfg, diag, facts, level, cf):
    who = rng.choice(cfg.get("who", DEFAULT["who"]))
    lo, hi, label = rng.choice(cfg.get("ages", DEFAULT["ages"]))
    lo_c = max(0, lo)
    hi_c = max(lo_c, hi)
    age = rng.randint(lo_c, hi_c)
    vals = {"who": who, "age": age, "label": label, "diag": diag,
            "level": level, "facts": "、".join(facts[:3]) if facts else "相关表现"}
    extra = cfg.get("extra", {})
    for k, default in FALLBACK_VALUES.items():
        vals[k] = rng.choice(extra.get(k, default))
    tmpl = rng.choice(cfg.get("narr", DEFAULT["narr"]))
    try:
        base = tmpl.format(**vals).rstrip("。；; ")
    except (KeyError, IndexError, ValueError):
        base = f"{who}（{label}）记录「{vals['facts']}」，综合研判为{diag}（置信度{cf:.0%}）"
    when = rng.choice(NARR_WHEN)
    obs = rng.choice(NARR_OBS)
    tail = rng.choice(NARR_TAIL)
    return f"{when}{base}；{obs}，{tail}（CF≈{cf:.2f}）。"


def build(dirpath, target, shard_limit):
    dirpath = Path(dirpath).resolve()
    slug = dirpath.name
    kb = json.loads((dirpath / "kb.json").read_text(encoding="utf-8"))
    cfg = DOMAINS.get(f"{slug}-expert", DOMAINS.get(slug, DEFAULT))
    rules = [r for r in kb.get("rules", []) if r.get("enabled", True)]
    real_rules = [r for r in rules if not r.get("egg") and "彩蛋" not in r.get("name", "")]
    chosen = real_rules or rules
    if not chosen:
        raise ValueError(f"{slug}: kb.json 无可用规则")

    rng = random.Random(f"{slug}:{target}:20261226")
    cases = []
    idx = 0
    while len(cases) < target:
        r = chosen[idx % len(chosen)]
        idx += 1
        diag, advice, level = rule_actions(r)
        cf_base = r.get("cf", 0.85)
        pairs = [cond_to_fact(c) for c in r.get("conditions", []) if c.get("required", True)]
        facts_all = [p[0] for p in pairs]
        basis_all = [p[1] for p in pairs]

        mode = len(cases) % 4
        if mode == 0 and len(facts_all) > 2:
            facts = rng.sample(facts_all, rng.randint(2, len(facts_all)))
        elif mode == 1:
            facts = facts_all[:]
            rng.shuffle(facts)
        elif mode == 2 and len(facts_all) > 1:
            facts = facts_all[:-1]
        else:
            facts = facts_all[:]

        cf = max(0.60, min(0.99, round(cf_base + rng.uniform(-0.05, 0.04), 2)))
        basis = "；".join(basis_all) if basis_all else diag
        cases.append({
            "id": f"{slug[:3].upper()}-C{len(cases) + 1:06d}",
            "rule": r.get("id", ""),
            "diag": diag,
            "level": str(level)[:12],
            "cf": cf,
            "facts": facts,
            "narr": gen_narrative(rng, cfg, diag, facts, level, cf),
            "basis": basis[:160],
            "advice": advice[:200],
            "seed": len(cases),
        })

    header = {
        "name": kb.get("name", slug),
        "domain": slug,
        "unit": cfg.get("unit", "案例"),
        "icon": cfg.get("icon", "🧠"),
        "total": len(cases),
        "source_rules": len(chosen),
        "note": "本资料库由 SOLCAT 推理内核基于知识库规则自动派生，案例为结构化教学演示数据，非真实个案。",
    }
    if len(cases) > shard_limit:
        shards = []
        for i in range(0, len(cases), shard_limit):
            chunk = cases[i:i + shard_limit]
            name = f"cases-{len(shards) + 1:02d}.json"
            (dirpath / name).write_text(
                json.dumps({"domain": slug, "count": len(chunk), "cases": chunk},
                           ensure_ascii=False, separators=(",", ":")),
                encoding="utf-8")
            shards.append({"file": name, "count": len(chunk)})
        header["cases"] = []
        header["shards"] = shards
    else:
        header["cases"] = cases
        # 清理旧分片，避免 total 与分片计数不一致
        for old in dirpath.glob("cases-*.json"):
            old.unlink()

    (dirpath / "cases.json").write_text(
        json.dumps(header, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    size_kb = (dirpath / "cases.json").stat().st_size // 1024
    print(f"OK {slug:16} target={target:6d} rules={len(chosen):2d} "
          f"shards={len(header.get('shards', []))} cases.json={size_kb}KB", flush=True)
    return len(cases)


def main():
    ap = argparse.ArgumentParser(description="SOLCAT 专家资料库阶梯扩充生成器")
    ap.add_argument("dirs", nargs="+", help="专家目录，如 experts/coffee")
    ap.add_argument("--target", type=int, default=None, help="覆盖 CASES_TARGET")
    ap.add_argument("--shard-limit", type=int, default=int(os.environ.get("CASES_SHARD", SHARD_LIMIT)))
    args = ap.parse_args()
    target = args.target if args.target is not None else int(os.environ.get("CASES_TARGET", 3600))
    if target <= 0:
        sys.exit("CASES_TARGET 必须为正整数")
    if args.shard_limit <= 0:
        sys.exit("CASES_SHARD 必须为正整数")
    total = 0
    for d in args.dirs:
        total += build(d, target, args.shard_limit)
    print(f"合计 {total} 条案例", flush=True)


if __name__ == "__main__":
    main()
