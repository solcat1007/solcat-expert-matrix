#!/usr/bin/env python3
"""SOLCAT 专家矩阵高质量验收器。

验收项目：
  1. matrix.json 清单与汇总统计、领域分类、文件 SHA256 一致；
  2. 规则内核 engine.js 与 kernel/engine.js、engine/core.py 与 kernel/core.py 逐字节一致；
  3. 无网站前端文件（index.html / cases.js / cases-view.js / sw.js / manifest.webmanifest / icon.svg 等）；
  4. kb.json 规则数与 kb.py 一致，CF 范围 0.6–0.99，通过 7 项静态形式化审计（0 ERROR / 0 WARN）；
  5. cases.json 的 total 与 cases-XX.json 分片 count 之和一致，CF / 依据 / 唯一 ID 完整；
  6. corpus/domain_config.py 覆盖全矩阵所有领域；
  7. 每个专家 cli.py --demo 与 Python/JS 推理引擎实测通过，且不修改 kb.json。
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "corpus"))
from sync_matrix import allowed, BLOCKED_NAMES
from kb_audit import audit_kb
from domain_config import DOMAINS

ROOT = Path(__file__).resolve().parent.parent
CASE_SHARD_RE = re.compile(r"^cases-\d+\.json$")
SHARED_ENGINE = ROOT / "kernel" / "engine.js"
SHARED_CORE = ROOT / "kernel" / "core.py"
VALID_DOMAINS = {"health", "tech", "food", "nature", "learning"}
STALE_WEB_RE = re.compile(
    r"(?:index\.html|cases-view\.js|manifest\.webmanifest|\bsw\.js\b|\bcases\.js\b)"
)

PROBE = r'''
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.abspath(os.getcwd())
import kb, core
assert os.path.abspath(core.__file__).startswith(HERE), "core 内核不是仓库内自包含副本"
builder = getattr(kb, "build_kb", None)
if not callable(builder):
    builders = [getattr(kb, n) for n in dir(kb)
                if n.startswith("build_") and callable(getattr(kb, n))]
    assert builders, "未找到 build_*_kb 函数"
    builder = builders[0]
kbobj = builder()
data = json.load(open("kb.json", encoding="utf-8"))
assert len(kbobj.rules) == len(data["rules"]), f"kb.py 规则数 {len(kbobj.rules)} != kb.json {len(data['rules'])}"
facts = {}
for r in data["rules"]:
    if r.get("egg") or r.get("cf", 0) >= 0.99:
        continue
    conds = r.get("conditions") or r.get("conds") or []
    for c in conds:
        if isinstance(c, dict):
            if c.get("required") is False:
                continue
            op, k, v = c.get("op", ""), c.get("key"), c.get("value")
        elif isinstance(c, (list, tuple)) and len(c) >= 3:
            k, op, v = c[0], c[1], c[2]
        else:
            continue
        if any(x in str(op) for x in ("not", "!=")):
            continue
        if k and v is not None:
            facts[k] = v
    break
assert facts, "无法从规则构造演示事实"
engine = core.InferenceEngine(kbobj)
wm = engine.forward([core.Fact(k, v) for k, v in facts.items()])
assert wm, "推理工作记忆为空"
best = max(getattr(f, "cf", 0) for f in wm.values())
assert best > 0, "推理置信度为 0"
assert engine.get_explanation().steps, "解释追踪为空"
print(f"CF_OK rules={len(kbobj.rules)} max_cf={best:.3f}")
'''

NODE_PARITY_SCRIPT = r'''
const fs = require("fs");
const path = require("path");
const root = process.argv[1];
const EE = require(path.join(root, "kernel", "engine.js"));
const matrix = JSON.parse(fs.readFileSync(path.join(root, "matrix.json"), "utf8"));
let count = 0;
for (const e of matrix.experts) {
  const kbJson = JSON.parse(fs.readFileSync(path.join(root, "experts", e.slug, "kb.json"), "utf8"));
  const kb = EE.KnowledgeBase.fromJSON(kbJson);
  const facts = [];
  for (const r of kbJson.rules || []) {
    if (r.egg || (r.cf || 0) >= 0.99) continue;
    for (const c of (r.conditions || [])) {
      if (c.required === false || c.negate) continue;
      const op = String(c.op || "");
      if (op.includes("!") || op.includes("not")) continue;
      if (c.key && c.value !== undefined && c.value !== null) {
        facts.push(new EE.Fact(c.key, c.value, 1.0, "test"));
      }
    }
    break;
  }
  const engine = new EE.InferenceEngine(kb);
  const wm = engine.forward(facts);
  if (wm.size === 0 || engine.explanation.steps.length === 0) {
    console.error(`FAIL JS inference: ${e.slug}`);
    process.exit(1);
  }
  count++;
}
console.log(`NODE_OK experts=${count}`);
'''


def check_one(entry, shared_md5, shared_core_md5, run_demo=True):
    slug = entry["slug"]
    dirpath = ROOT / "experts" / slug
    errors = []
    if not dirpath.is_dir():
        return [f"{slug}: 目录不存在"]

    if entry.get("domain") not in VALID_DOMAINS:
        errors.append(f"{slug}: matrix.json 缺少合法 domain ({entry.get('domain')!r})")

    if f"{slug}-expert" not in DOMAINS and slug not in DOMAINS:
        errors.append(f"{slug}: 缺少 corpus/domain_config.py 领域配置")

    files = {
        p.relative_to(dirpath).as_posix(): p
        for p in sorted(dirpath.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts
    }
    for path in files:
        if path in BLOCKED_NAMES or not allowed(path):
            errors.append(f"{slug}: 出现禁止的网站/非实质文件 {path}")
        if path in entry["files"]:
            want = entry["files"][path]["sha256"]
            got = hashlib.sha256(files[path].read_bytes()).hexdigest()
            if want != got:
                errors.append(f"{slug}/{path}: sha256 与清单不一致")
        else:
            errors.append(f"{slug}/{path}: 未登记在 matrix.json")

    for path in entry["files"]:
        if path not in files:
            errors.append(f"{slug}/{path}: 清单登记但文件缺失")

    for required in ("LICENSE", ".gitignore", "README.md", "kb.json", "cases.json", "engine/core.py"):
        if required not in files:
            errors.append(f"{slug}: 缺少必备文件 {required}")

    if "engine.js" in files:
        got = hashlib.md5(files["engine.js"].read_bytes()).hexdigest()
        if got != shared_md5:
            errors.append(f"{slug}: engine.js 与共享内核不一致")

    if "engine/core.py" in files:
        got_core = hashlib.md5(files["engine/core.py"].read_bytes()).hexdigest()
        if got_core != shared_core_md5:
            errors.append(f"{slug}: engine/core.py 与共享内核不一致")

    kb = json.loads(files["kb.json"].read_text(encoding="utf-8"))
    rules = kb.get("rules", [])
    if len(rules) != entry["rules"]:
        errors.append(f"{slug}: 规则数 {len(rules)} != 清单 {entry['rules']}")
    for r in rules:
        cf = r.get("cf")
        if not isinstance(cf, (int, float)) or not (0.6 <= cf <= 0.99):
            errors.append(f"{slug}: 规则 {r.get('id')} CF 越界 {cf}")
            break

    rep = audit_kb(kb)
    for finding in rep.findings:
        if finding.severity in ("ERROR", "WARN"):
            errors.append(f"{slug}: KB静态审计 [{finding.code}] {finding.message}")

    cases = json.loads(files["cases.json"].read_text(encoding="utf-8"))
    total = int(cases.get("total", 0))
    if total != entry["cases_total"]:
        errors.append(f"{slug}: cases total {total} != 清单 {entry['cases_total']}")
    shard_sum = 0
    case_buckets = [cases.get("cases", [])]
    for path, p in files.items():
        if CASE_SHARD_RE.match(path):
            shard = json.loads(p.read_text(encoding="utf-8"))
            shard_sum += int(shard.get("count", 0))
            bucket = shard.get("cases", [])
            if len(bucket) != int(shard.get("count", 0)):
                errors.append(f"{slug}/{path}: 分片条数 {len(bucket)} != count {shard.get('count', 0)}")
            case_buckets.append(bucket)
    if shard_sum and shard_sum != total:
        errors.append(f"{slug}: 分片总数 {shard_sum} != total {total}")
    if not shard_sum and len(case_buckets[0]) != total:
        errors.append(f"{slug}: cases.json 条数 {len(case_buckets[0])} != total {total}")
    seen_ids = set()
    for bucket in case_buckets:
        for c in bucket:
            cf = c.get("cf")
            cid = c.get("id")
            if not isinstance(cf, (int, float)) or not (0.6 <= cf <= 0.99):
                errors.append(f"{slug}: 案例 {cid} CF 越界 {cf}")
                break
            if not c.get("diag") or not c.get("basis"):
                errors.append(f"{slug}: 案例 {cid} 缺少诊断或推理依据")
                break
            if cid in seen_ids:
                errors.append(f"{slug}: 案例 ID 重复 {cid}")
                break
            seen_ids.add(cid)

    readme = files["README.md"].read_text(encoding="utf-8") if "README.md" in files else ""
    if "免责" not in readme and "科普" not in readme:
        errors.append(f"{slug}: README 缺少科普/免责声明")
    stale_hit = STALE_WEB_RE.search(readme)
    if stale_hit:
        errors.append(f"{slug}: README 残留已下线前端引用 ({stale_hit.group(0)})")

    if run_demo:
        for src in ("kb.py", "cli.py", "engine/core.py"):
            p = files.get(src)
            if not p:
                continue
            try:
                compile(p.read_text(encoding="utf-8"), str(p), "exec")
            except SyntaxError as exc:
                errors.append(f"{slug}/{src}: 语法错误 {exc}")
        try:
            proc = subprocess.run(
                [sys.executable, "-B", "-c", PROBE],
                cwd=dirpath, capture_output=True, text=True, timeout=30,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
            out = proc.stdout + proc.stderr
            if proc.returncode != 0 or "CF_OK" not in out:
                errors.append(f"{slug}: 本地推理实测失败: {out[-260:]}")
        except Exception as exc:
            errors.append(f"{slug}: 本地推理实测异常 {exc}")

        kb_before = files["kb.json"].read_bytes()
        try:
            cli_proc = subprocess.run(
                [sys.executable, "-B", "cli.py", "--demo"],
                cwd=dirpath, input="", capture_output=True, text=True, timeout=30,
                encoding="utf-8", errors="replace",
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
            if cli_proc.returncode != 0 or not cli_proc.stdout.strip():
                errors.append(f"{slug}: cli.py --demo 失败 (rc={cli_proc.returncode})")
            elif files["kb.json"].read_bytes() != kb_before:
                errors.append(f"{slug}: cli.py --demo 意外修改了 kb.json")
        except Exception as exc:
            errors.append(f"{slug}: cli.py --demo 异常 {exc}")
    return errors


def main():
    ap = argparse.ArgumentParser(description="SOLCAT 专家矩阵高质量验收器")
    ap.add_argument("--require-node", action="store_true", help="强制要求执行 Node.js engine.js 跨端校验")
    args = ap.parse_args()

    matrix = json.loads((ROOT / "matrix.json").read_text(encoding="utf-8"))
    shared_md5 = hashlib.md5(SHARED_ENGINE.read_bytes()).hexdigest()
    shared_core_md5 = hashlib.md5(SHARED_CORE.read_bytes()).hexdigest()
    if matrix["shared_engine_md5"] != shared_md5:
        print("FAIL 共享内核 md5 与清单不一致")
        sys.exit(1)

    if matrix["expert_count"] != len(matrix["experts"]):
        print(f"FAIL expert_count={matrix['expert_count']} != len(experts)={len(matrix['experts'])}")
        sys.exit(1)
    sum_rules = sum(e["rules"] for e in matrix["experts"])
    sum_cases = sum(e["cases_total"] for e in matrix["experts"])
    if matrix["total_rules"] != sum_rules or matrix["total_cases"] != sum_cases:
        print(f"FAIL 统计汇总不一致: rules={matrix['total_rules']}/{sum_rules}, cases={matrix['total_cases']}/{sum_cases}")
        sys.exit(1)

    corpus_tool = ROOT / "corpus" / "gen_corpus.py"
    if not corpus_tool.is_file() or "CASES_TARGET" not in corpus_tool.read_text(encoding="utf-8"):
        print("FAIL 缺少 corpus/gen_corpus.py（CASES_TARGET 阶梯扩充工具链）")
        sys.exit(1)

    all_errors = []
    for entry in matrix["experts"]:
        errs = check_one(entry, shared_md5, shared_core_md5)
        all_errors.extend(errs)
        print(f"{'FAIL' if errs else 'PASS'} {entry['slug']} "
              f"[{entry.get('domain', '-')}] "
              f"(规则 {entry['rules']}, 案例 {entry['cases_total']})"
              + (": " + "; ".join(errs[:3]) if errs else ""), flush=True)

    node_bin = shutil.which("node")
    if node_bin:
        node_proc = subprocess.run(
            [node_bin, "-e", NODE_PARITY_SCRIPT, str(ROOT)],
            capture_output=True, text=True, timeout=60,
        )
        if node_proc.returncode != 0 or "NODE_OK" not in node_proc.stdout:
            all_errors.append(f"Node.js engine.js 校验失败: {node_proc.stdout + node_proc.stderr}")
        else:
            print(f"PASS JS kernel parity ({node_proc.stdout.strip()})", flush=True)
    elif args.require_node:
        all_errors.append("缺少 node 运行时（--require-node 已启用）")

    # 矩阵统一 CLI 冒烟测试
    cli_check = subprocess.run(
        [sys.executable, "-B", str(ROOT / "tools" / "matrix_cli.py"), "--list", "--json"],
        capture_output=True, text=True, timeout=20, encoding="utf-8",
    )
    if cli_check.returncode != 0:
        all_errors.append(f"tools/matrix_cli.py --list 失败: {cli_check.stderr}")
    else:
        print("PASS tools/matrix_cli.py smoke check", flush=True)

    # 全规则可达性 / 多跳链 / 反向链 / Python↔JS 跨端深度对拍
    from test_matrix_deep import run_deep_suite
    deep_res = run_deep_suite(require_node=bool(node_bin or args.require_node), verbose=False)
    if deep_res["errors"]:
        all_errors.extend(deep_res["errors"])
    else:
        print(
            f"PASS deep cross-runtime suite (rules={deep_res['rules_tested']}, "
            f"multihop={deep_res['multihop_experts']}/{deep_res['experts']}, "
            f"backward={deep_res['backward_passed']}/{deep_res['experts']}, "
            f"node_jobs={deep_res['node_parity_jobs']})",
            flush=True,
        )

    if all_errors:
        print(f"\n验收失败：{len(all_errors)} 项问题")
        for e in all_errors[:30]:
            print("  -", e)
        sys.exit(1)
    print(f"\n验收通过：{matrix['expert_count']} 个专家，"
          f"{matrix['total_rules']} 条规则，{matrix['total_cases']} 条案例")


if __name__ == "__main__":
    main()
