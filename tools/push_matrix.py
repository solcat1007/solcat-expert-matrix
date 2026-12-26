#!/usr/bin/env python3
"""把本地专家矩阵母版推送到 solcat-expert-matrix 仓库（Git Data API 原子提交）。

用法：GH_TOKEN=xxx python3 tools/push_matrix.py [--workers 6]

特点：
  - 只推送 matrix.json 清单登记的实质文件，绝不推送网站前端文件；
  - 上传 blob（内容寻址、并发安全）→ 一次性创建 tree → commit → 更新 ref，原子无竞态；
  - 通过 git blob SHA 比对，内容一致的文件跳过。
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
                r = self.s.request(method, API + path, timeout=120, **kwargs)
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
    for name in ("README.md", "CHANGELOG.md", "matrix.json", "LICENSE", ".gitignore", ".gitattributes",
                 ".github/workflows/ci.yml",
                 "kernel/engine.js", "kernel/core.py",
                 "tools/sync_matrix.py", "tools/verify_matrix.py", "tools/push_matrix.py",
                 "tools/kb_audit.py", "tools/matrix_cli.py", "tools/update_manifest.py",
                 "tools/sync_readme.py", "tools/test_matrix_deep.py",
                 "corpus/gen_corpus.py", "corpus/domain_config.py"):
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
        parent_sha = None
    else:
        tree = gh.req("GET", f"/repos/{OWNER}/{REPO}/git/trees/main?recursive=1")
        remote = {e["path"]: e["sha"] for e in tree["tree"] if e["type"] == "blob"}
        ref = gh.req("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
        parent_sha = ref["object"]["sha"] if ref else None

    todo = [(path, raw, remote.get(path)) for path, raw in tasks if remote.get(path) != blob_sha(raw)]
    print(f"共 {len(tasks)} 个文件，远端 {len(remote)} 个，需更新 {len(todo)} 个", flush=True)
    if not todo:
        print("矩阵与远端完全一致")
        return

    # 1. 并发上传 blob（内容寻址，无分支竞态）
    created = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        def upload(item):
            path, raw, _ = item
            res = gh.req("POST", f"/repos/{OWNER}/{REPO}/git/blobs", json={
                "content": base64.b64encode(raw).decode("ascii"),
                "encoding": "base64",
            })
            return path, res["sha"]

        futs = {pool.submit(upload, item): item[0] for item in todo}
        for i, fut in enumerate(as_completed(futs), 1):
            path, sha = fut.result()
            created[path] = sha
            if i % 50 == 0 or i == len(todo):
                print(f"  blob [{i}/{len(todo)}]", flush=True)

    # 2. 一次性创建 tree（保留未变更条目 + 新增/更新条目）
    tree_entries = [
        {"path": p, "mode": "100644", "type": "blob", "sha": sha}
        for p, sha in remote.items() if p not in created
    ] + [
        {"path": p, "mode": "100644", "type": "blob", "sha": sha}
        for p, sha in created.items()
    ]
    new_tree = gh.req("POST", f"/repos/{OWNER}/{REPO}/git/trees", json={"tree": tree_entries})
    commit_body = {
        "message": f"matrix: 同步 {len(created)} 个实质文件（专家矩阵母版）",
        "tree": new_tree["sha"],
    }
    if parent_sha:
        commit_body["parents"] = [parent_sha]
    commit = gh.req("POST", f"/repos/{OWNER}/{REPO}/git/commits", json=commit_body)
    if parent_sha:
        gh.req("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main", json={"sha": commit["sha"]})
    else:
        gh.req("POST", f"/repos/{OWNER}/{REPO}/git/refs", json={"ref": "refs/heads/main", "sha": commit["sha"]})
    print(f"完成：原子提交 {commit['sha'][:12]}，更新 {len(created)} 个文件，"
          f"仓库共 {len(tree_entries)} 个文件")


if __name__ == "__main__":
    main()
