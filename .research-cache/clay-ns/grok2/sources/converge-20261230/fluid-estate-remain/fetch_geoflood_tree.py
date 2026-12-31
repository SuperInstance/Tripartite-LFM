#!/usr/bin/env python3
"""Fetch GeoFlood HEAD commit and recursive tree. No clone."""
from __future__ import annotations

import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

CACHE = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/fluid-estate-remain"
)
UA = "grok-desk-research/1.0"
TOK = subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def curl_fetch(url: str, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    headers_path = dest.with_name(dest.name + ".headers")
    status_path = dest.with_name(dest.name + ".status")
    url_path = dest.with_name(dest.name + ".url")
    err_path = dest.with_name(dest.name + ".err")
    url_path.write_text(url + "\n")
    time.sleep(0.55)
    cmd = [
        "curl", "-sS", "-L", "--max-time", "90", "-A", UA,
        "-H", "Accept: application/vnd.github+json",
        "-H", f"Authorization: Bearer {TOK}",
        "-H", "X-GitHub-Api-Version: 2022-11-28",
        "-D", str(headers_path),
        "-o", str(dest),
        "-w", "%{http_code}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    err_path.write_text(proc.stderr or "")
    code_s = (proc.stdout or "").strip()
    status = int(code_s) if code_s.isdigit() else 0
    status_path.write_text(f"{status}\n{utc_now()}\n")
    return status


def append_tsv(name: str, kind: str, path: str, status: int, n: int) -> None:
    tsv = CACHE / "status.tsv"
    with tsv.open("a") as f:
        f.write(f"{utc_now()}\t{name}\t{kind}\t{path}\t{status}\t{n}\n")


def main() -> None:
    live = CACHE / "live" / "GeoFlood"
    live.mkdir(parents=True, exist_ok=True)
    head_url = "https://api.github.com/repos/SuperInstance/GeoFlood/commits/master"
    st = curl_fetch(head_url, live / "head.json")
    append_tsv("GeoFlood", "head", head_url, st, (live / "head.json").stat().st_size)
    print("HEAD", st, flush=True)
    sha = None
    if st == 200:
        sha = json.loads((live / "head.json").read_text()).get("sha")
        print("SHA", sha, flush=True)
    tree_ref = sha or "master"
    tree_url = f"https://api.github.com/repos/SuperInstance/GeoFlood/git/trees/{tree_ref}?recursive=1"
    st = curl_fetch(tree_url, live / "tree.json")
    append_tsv("GeoFlood", "tree", tree_url, st, (live / "tree.json").stat().st_size)
    print("TREE", st, flush=True)
    if st == 200:
        tree = json.loads((live / "tree.json").read_text())
        blobs = [t for t in tree.get("tree") or [] if t.get("type") == "blob"]
        print("truncated", tree.get("truncated"), "entries", len(tree.get("tree") or []), "blobs", len(blobs), flush=True)
        (live / "tree.blobs.txt").write_text(
            "\n".join(f"{b.get('path')}\t{b.get('size')}" for b in blobs) + "\n"
        )


if __name__ == "__main__":
    main()
