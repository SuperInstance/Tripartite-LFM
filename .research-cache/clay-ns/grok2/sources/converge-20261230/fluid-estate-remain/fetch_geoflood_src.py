#!/usr/bin/env python3
"""Fetch GeoFlood README plus implementing src bodies from raw.githubusercontent.com."""
from __future__ import annotations

import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

CACHE = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/fluid-estate-remain"
)
UA = "grok-desk-research/1.0"
SHA = "cf9a82345e77c614c2ccd93e57cf392af687b763"
SRC_EXT = {".c", ".cpp", ".h", ".hpp", ".cu", ".cuh", ".f", ".f90", ".F90"}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def curl_fetch(url: str, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    headers_path = dest.with_name(dest.name + ".headers")
    status_path = dest.with_name(dest.name + ".status")
    url_path = dest.with_name(dest.name + ".url")
    err_path = dest.with_name(dest.name + ".err")
    url_path.write_text(url + "\n")
    time.sleep(0.45)
    cmd = [
        "curl", "-sS", "-L", "--max-time", "60", "-A", UA,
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
    blobs = []
    for line in (CACHE / "live/GeoFlood/tree.blobs.txt").read_text().splitlines():
        path, size = line.split("\t")
        blobs.append(path)
    wanted = ["README.md", "CMakeLists.txt"]
    for path in blobs:
        if path.startswith("src/") and Path(path).suffix in SRC_EXT:
            wanted.append(path)
    print("wanted", len(wanted), flush=True)
    out_root = CACHE / "live/GeoFlood/raw"
    ok = fail = 0
    for path in wanted:
        dest = out_root / path.replace("/", "__")
        url = f"https://raw.githubusercontent.com/SuperInstance/GeoFlood/{SHA}/{path}"
        status = curl_fetch(url, dest)
        n = dest.stat().st_size if dest.exists() else 0
        append_tsv("GeoFlood", "raw", url, status, n)
        if status == 200:
            ok += 1
        else:
            fail += 1
        print(f"{status} {path} {n}", flush=True)
    print("DONE", ok, fail, utc_now(), flush=True)
    (CACHE / "fetch-src-end.txt").write_text(utc_now() + "\n")


if __name__ == "__main__":
    main()
