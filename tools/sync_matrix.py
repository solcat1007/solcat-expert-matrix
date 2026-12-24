#!/usr/bin/env python3
"""SOLCAT 专家矩阵历史分发器（已停用，只读模式）。

账号大归类后，solcat-expert-matrix 是全部专家系统的唯一权威仓库，独立
*-expert 仓库已删除且禁止重建。本工具仅保留只读比对能力，用于确认没有
独立仓库被意外重建；不会再创建或写入任何独立仓库。

用法：
    GH_TOKEN=xxx python3 tools/sync_matrix.py                # 只读比对全部专家
    GH_TOKEN=xxx python3 tools/sync_matrix.py --only med     # 只读比对单个领域
    GH_TOKEN=xxx python3 tools/sync_matrix.py --check        # 同上
"""
import argparse
import base64
import hashlib
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com"
OWNER = "solcat1007"
CASE_SHARD_RE = re.compile(r"^cases-\d+\.json$")
WHITELIST_ROOT = {
    "README.md", "LICENSE", ".gitignore", "PROJECT_DNA.md", "CHANGELOG.md",
    "kb.json", "kb.py", "engine.js", "cli.py", "cases.json",
    "manifest.json", "pyproject.toml", "setup.py", "requirements.txt",
}
BLOCKED_NAMES = {
    "index.html", "cases.js", "cases-view.js", "manifest.webmanifest",
    "sw.js", "icon.svg",
}


def allowed(path: str) -> bool:
    """实质文件白名单；同时硬拦截网站前端文件。"""
    if path in BLOCKED_NAMES or path.endswith((".html", ".css", ".svg", ".png", ".jpg", ".ico", ".webp")):
        return False
    parts = path.split("/")
    if len(parts) == 1:
        return parts[0] in WHITELIST_ROOT or bool(CASE_SHARD_RE.match(parts[0]))
    if len(parts) == 2 and parts[0] == "engine":
        return parts[1].endswith((".py", ".js", ".md"))
    return False


def blob_sha(raw: bytes) -> str:
    h = hashlib.sha1()
    h.update(f"blob {len(raw)}\0".encode("ascii"))
    h.update(raw)
    return h.hexdigest()


class GitHub:
    def __init__(self, token: str):
        self.s = requests.Session()
        self.s.headers.update({
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })

    def request(self, method, path, **kwargs):
        r = self.s.request(method, API + path, timeout=60, **kwargs)
        if r.status_code == 404 and method == "GET" and path.startswith("/repos/"):
            return None
        if r.status_code >= 400:
            raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:300]}")
        return r.json()

    def repo_tree(self, repo):
        res = self.request("GET", f"/repos/{OWNER}/{repo}/git/trees/main?recursive=1")
        if res is None:
            return None
        if res.get("truncated"):
            raise RuntimeError(f"{repo}: tree 被截断")
        return {e["path"]: e["sha"] for e in res["tree"] if e["type"] == "blob"}

    def create_repo(self, repo, description):
        return self.request("POST", "/user/repos", json={
            "name": repo,
            "description": description,
            "public": True,
            "auto_init": False,
        })

    def put_file(self, repo, path, raw, old_sha, message):
        payload = {
            "message": message,
            "content": base64.b64encode(raw).decode("ascii"),
        }
        if old_sha:
            payload["sha"] = old_sha
        return self.request("PUT", f"/repos/{OWNER}/{repo}/contents/{path}", json=payload)


def sync_one(gh: GitHub, entry: dict, check_only: bool, allow_create: bool = False):
    slug = entry["slug"]
    repo = entry["repo"]
    src_dir = ROOT / "experts" / slug
    files = {
        p.relative_to(src_dir).as_posix(): p.read_bytes()
        for p in sorted(src_dir.rglob("*"))
        if p.is_file() and allowed(p.relative_to(src_dir).as_posix())
    }
    declared = set(entry["files"].keys())
    if set(files) != declared:
        raise RuntimeError(f"{slug}: 矩阵清单与本地文件不一致 "
                           f"(多={set(files)-declared}, 少={declared-set(files)})")

    remote = gh.repo_tree(repo)
    if remote is None:
        if check_only or not allow_create:
            return slug, "missing_repo", len(files), 0, 0
        raise RuntimeError(f"{repo}: 独立仓库已停用；账号大归类后不再创建独立专家仓库")
    created = False

    to_write = []
    for path, raw in files.items():
        want = blob_sha(raw)
        if remote.get(path) != want:
            to_write.append((path, raw, remote.get(path)))
    if check_only or not to_write:
        status = "created" if created else ("in_sync" if not to_write else "diff")
        return slug, status, len(files), len(to_write), 0

    msg = f"matrix sync: 从 solcat-expert-matrix 分发 {len(to_write)} 个实质文件"
    for path, raw, old_sha in to_write:
        gh.put_file(repo, path, raw, old_sha, msg)
    return slug, "synced", len(files), len(to_write), 1 if created else 0


def main():
    ap = argparse.ArgumentParser(description="SOLCAT 专家矩阵分发器")
    ap.add_argument("--only", help="逗号分隔的 slug 列表")
    ap.add_argument("--check", action="store_true", help="只比对差异，不写入（默认即为只读模式）")
    ap.add_argument("--allow-create", action="store_true", help="已停用：本工具不再创建独立仓库")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    # 大归类后矩阵是唯一权威仓库，本工具默认只读，禁止向独立仓库写入或建仓
    check_only = True
    if args.allow_create:
        sys.exit("独立专家仓库已停用，不再支持分发或创建")

    token = os.environ.get("GH_TOKEN", "")
    if not token:
        sys.exit("缺少 GH_TOKEN 环境变量")
    matrix = json.loads((ROOT / "matrix.json").read_text(encoding="utf-8"))
    entries = matrix["experts"]
    if args.only:
        wanted = {x.strip() for x in args.only.split(",") if x.strip()}
        entries = [e for e in entries if e["slug"] in wanted]
    if not entries:
        sys.exit("没有匹配的专家")

    gh = GitHub(token)
    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(sync_one, gh, e, check_only): e["slug"] for e in entries}
        for fut in as_completed(futs):
            slug = futs[fut]
            try:
                results.append(fut.result())
                print(f"OK   {slug}: {results[-1][1]} "
                      f"(文件 {results[-1][2]}, 变更 {results[-1][3]})", flush=True)
            except Exception as exc:
                results.append((slug, "error", 0, 0, 0))
                print(f"FAIL {slug}: {exc}", flush=True)

    errors = [r for r in results if r[1] == "error"]
    changed = sum(r[3] for r in results)
    print(f"\n汇总：{len(results)} 专家，变更文件 {changed}，失败 {len(errors)}")
    if errors:
        print("失败列表：" + ", ".join(r[0] for r in errors))
        sys.exit(1)


if __name__ == "__main__":
    main()
