#!/usr/bin/env python3
"""把本地专家矩阵母版推送到 solcat-expert-matrix 仓库（GitHub Contents API）。

用法：GH_TOKEN=xxx python3 tools/push_matrix.py [--workers 6]

特点：
  - 只推送 matrix.json 清单登记的实质文件，绝不推送网站前端文件；
  - 基于 git blob SHA 比对，内容一致的文件跳过；
  - 自动创建仓库（若不存在），支持断点续推与网络波动重试。
"""
import argparse
import base64
import hashlib
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com"
OWNER = "solcat1007"
REPO = "solcat-expert-matrix"
TOKEN = os.environ.get("GH_TOKEN", "")


def blob_sha(raw: bytes) -> str:
    h = hashlib.sha1()
    h.update(f"blob {len(raw)}\0".encode("ascii"))
    h.update(raw)
    return h.hexdigest()


class GH:
    def __init__(self, token):
        self.s = requests.Session()
        self.s.headers.update({
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })

    def req(self, method, path, **kwargs):
        last = None
        for attempt in range(4):
            try:
                r = self.s.request(method, API + path, timeout=90, **kwargs)
                if r.status_code == 404 and method == "GET":
                    return None
                if r.status_code == 409 and "empty" in r.text.lower():
                    return {"tree": []}
                if r.status_code >= 400:
                    raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:240]}")
                return r.json()
            except Exception as exc:
                last = exc
                if attempt == 3:
                    raise
                time.sleep(1.5 * (attempt + 1))
        raise last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()
    if not TOKEN:
        sys.exit("缺少 GH_TOKEN 环境变量")

    matrix = json.loads((ROOT / "matrix.json").read_text(encoding="utf-8"))
    tasks = []
    for name in ("README.md", "matrix.json", "LICENSE", ".gitignore",
                 "kernel/engine.js", "kernel/core.py",
                 "tools/sync_matrix.py", "tools/verify_matrix.py", "tools/push_matrix.py"):
        p = ROOT / name
        if p.exists():
            tasks.append((name, p.read_bytes()))
    for e in matrix["experts"]:
        d = ROOT / "experts" / e["slug"]
        for rel in e["files"]:
            p = d / rel
            if not p.exists():
                sys.exit(f"矩阵文件缺失：{p}")
            tasks.append((f"experts/{e['slug']}/{rel}", p.read_bytes()))

    gh = GH(TOKEN)
    info = gh.req("GET", f"/repos/{OWNER}/{REPO}")
    if info is None:
        gh.req("POST", "/user/repos", json={
            "name": REPO,
            "description": "SOLCAT 专家系统矩阵 · 39 个领域专家系统唯一权威母版与分发源",
            "public": True,
            "auto_init": False,
        })
        remote = {}
    else:
        tree = gh.req("GET", f"/repos/{OWNER}/{REPO}/git/trees/main?recursive=1")
        remote = {e["path"]: e["sha"] for e in tree["tree"] if e["type"] == "blob"}

    todo = [(path, raw, remote.get(path)) for path, raw in tasks if remote.get(path) != blob_sha(raw)]
    print(f"共 {len(tasks)} 个文件，需推送 {len(todo)} 个", flush=True)

    ok = 0
    errors = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        def push(item):
            path, raw, old_sha = item
            payload = {
                "message": "matrix: 同步专家矩阵母版",
                "content": base64.b64encode(raw).decode("ascii"),
            }
            if old_sha:
                payload["sha"] = old_sha
            gh.req("PUT", f"/repos/{OWNER}/{REPO}/contents/{path}", json=payload)
            return path

        futs = {pool.submit(push, item): item[0] for item in todo}
        for i, fut in enumerate(as_completed(futs), 1):
            path = futs[fut]
            try:
                fut.result()
                ok += 1
                if i % 25 == 0 or i == len(todo):
                    print(f"  [{i}/{len(todo)}] 已推送 {ok}", flush=True)
            except Exception as exc:
                errors.append((path, str(exc)))
                print(f"FAIL {path}: {exc}", flush=True)

    print(f"\n完成：成功 {ok}，失败 {len(errors)}")
    if errors:
        for p, e in errors[:20]:
            print("  -", p, e[:160])
        sys.exit(1)


if __name__ == "__main__":
    main()
