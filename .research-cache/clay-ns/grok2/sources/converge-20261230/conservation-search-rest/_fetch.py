#!/usr/bin/env python3
"""Live fetch for remaining SuperInstance conservation search hits. No clone, no git, no cargo test."""
from __future__ import annotations

import base64
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/conservation-search-rest"
)
RAW = ROOT / "raw"
SRC = ROOT / "src"
LOG = ROOT / "fetch-log.jsonl"
PACE_CORE = 0.45
PACE_SEARCH = 2.2
MAX_403_RETRIES = 12
MAX_SRC_FILES = 30
MAX_SRC_BYTES = 800_000

ALREADY = {
    "conservation-spectral-core",
    "conservation-spectral-topology-rs",
    "conservation-spectral-v2",
    "lau-conservation-spectral",
    "lau-conservation-laws",
    "conservation-sheaf-flow-rs",
    "wave-conservation",
    "mixing-certificates",
    "conservation-spectral-topology",
    "px4-conservation-poc",
    "kernel-conservation",
    "climate-conservation",
    "protein-conservation",
    "neural-conservation",
    "mud-arena",
    "conservation-docs",
    "conservation-art",
    "conservation-regime",
    "conservation-tomography",
    "conservation-music",
    "conservation-reproducibility",
    "conservation-action",
    "financial-conservation",
    "conservation-checker",
    "conservation-guardian",
    "entropy-conservation",
    "oxide-conservation",
    "ecosystem-conservation",
}

SOURCE_EXTS = {
    ".rs",
    ".py",
    ".js",
    ".mjs",
    ".cjs",
    ".ts",
    ".go",
    ".c",
    ".cc",
    ".cpp",
    ".h",
    ".hpp",
    ".cu",
    ".cuh",
    ".ptx",
    ".lean",
    ".jl",
    ".r",
    ".m",
    ".sh",
    ".yml",
    ".yaml",
    ".toml",
    ".f",
    ".for",
    ".f77",
    ".f90",
    ".f95",
    ".f03",
    ".apl",
    ".lisp",
    ".lsp",
    ".cl",
    ".el",
    ".mojo",
    ".pas",
    ".pp",
    ".dpr",
    ".fs",
    ".fth",
    ".4th",
    ".forth",
    ".wat",
    ".wasm",
    ".chpl",
    ".asm",
    ".s",
    ".lua",
    ".luau",
    ".wgsl",
    ".glsl",
    ".comp",
    ".vert",
    ".frag",
    ".md",
}
SKIP_NAMES = {
    "Cargo.lock",
    "package-lock.json",
    "yarn.lock",
    "poetry.lock",
    "uv.lock",
}
SKIP_DIR_PARTS = {
    "target",
    "node_modules",
    ".git",
    "vendor",
    "dist",
    "build",
    "__pycache__",
    "memory",
}
SKIP_MD_NAMES = {
    "changelog.md",
    "contributing.md",
    "code_of_conduct.md",
    "license.md",
    "agent.md",
    "journal.md",
}

unrecovered_403: list[str] = []
http_counts: dict[str, int] = {}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(event: dict) -> None:
    event = {"t": utc_now(), **event}
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


def parse_http(raw: bytes) -> tuple[str, dict[str, str], bytes]:
    text = raw.decode("utf-8", errors="replace")
    if "\r\n\r\n" in text:
        header_text, body_text = text.split("\r\n\r\n", 1)
        body = body_text.encode("utf-8", errors="replace")
        # gh -i may emit multiple header blocks on redirect; take last
        while "\r\n\r\n" in body_text and body_text.startswith("HTTP/"):
            header_text, body_text = body_text.split("\r\n\r\n", 1)
            body = body_text.encode("utf-8", errors="replace")
    elif "\n\n" in text:
        header_text, body_text = text.split("\n\n", 1)
        body = body_text.encode("utf-8", errors="replace")
    else:
        return "ERR", {}, raw
    lines = header_text.splitlines()
    status = "ERR"
    if lines:
        parts = lines[0].split()
        if len(parts) >= 2:
            status = parts[1]
    headers: dict[str, str] = {}
    for line in lines[1:]:
        if ":" in line:
            k, v = line.split(":", 1)
            headers[k.strip().lower()] = v.strip()
    return status, headers, body


def gh_api(args: list[str], out_base: Path, pace: float) -> tuple[str, bytes]:
    """Call gh api -i, save raw, retry 403. Returns (status, body)."""
    out_base.parent.mkdir(parents=True, exist_ok=True)
    last_status = "ERR"
    last_body = b""
    for attempt in range(1, MAX_403_RETRIES + 1):
        time.sleep(pace)
        proc = subprocess.run(
            ["gh", "api", "-i", *args],
            capture_output=True,
        )
        raw = proc.stdout if proc.stdout else proc.stderr
        (out_base.parent / (out_base.name + ".headers+body")).write_bytes(raw)
        if proc.stderr:
            (out_base.parent / (out_base.name + ".err")).write_bytes(proc.stderr)
        status, headers, body = parse_http(raw if proc.stdout else b"")
        if status == "ERR" and proc.returncode != 0:
            # try parse stderr as JSON error from gh
            err = proc.stderr.decode("utf-8", errors="replace")
            if "HTTP 404" in err or '"status":"404"' in err or "Not Found" in err:
                status = "404"
                body = proc.stderr
            elif "HTTP 403" in err or "rate limit" in err.lower():
                status = "403"
                body = proc.stderr
            else:
                status = f"ERR{proc.returncode}"
                body = proc.stderr or proc.stdout
        last_status, last_body = status, body
        (out_base.parent / (out_base.name + ".status")).write_text(status + "\n", encoding="utf-8")
        out_base.write_bytes(body)
        http_counts[status] = http_counts.get(status, 0) + 1
        log(
            {
                "kind": "gh",
                "args": args,
                "status": status,
                "attempt": attempt,
                "out": str(out_base),
                "bytes": len(body),
            }
        )
        if status != "403":
            return status, body
        retry_after = headers.get("retry-after")
        wait_s = 60
        remaining = headers.get("x-ratelimit-remaining")
        reset = headers.get("x-ratelimit-reset")
        if retry_after and retry_after.isdigit():
            wait_s = max(int(retry_after), 15)
        elif reset and reset.isdigit():
            wait_s = max(int(reset) - int(time.time()) + 8, 15)
        elif remaining == "0":
            wait_s = 90
        # Honor the reset clock. Do not cap below the remaining window.
        wait_s = min(wait_s, 3600)
        log(
            {
                "kind": "403-wait",
                "args": args,
                "wait_s": wait_s,
                "attempt": attempt,
                "remaining": remaining,
                "reset": reset,
            }
        )
        time.sleep(wait_s)
    unrecovered_403.append(" ".join(args))
    log({"kind": "403-unrecovered", "args": args})
    return last_status, last_body


def decode_contents(body: bytes, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        obj = json.loads(body.decode("utf-8"))
    except Exception:
        dest.write_bytes(body)
        return
    if isinstance(obj, dict) and obj.get("encoding") == "base64" and "content" in obj:
        raw = base64.b64decode(obj["content"])
        dest.write_bytes(raw)
    elif isinstance(obj, dict) and obj.get("message"):
        dest.write_bytes(body)
    else:
        dest.write_bytes(body)


def is_source_path(path: str, size: int | None) -> bool:
    p = Path(path)
    if p.name in SKIP_NAMES:
        return False
    if any(part in SKIP_DIR_PARTS for part in p.parts):
        return False
    if size is not None and size > MAX_SRC_BYTES:
        return False
    suffix = p.suffix.lower()
    name = p.name.lower()
    if name in SKIP_MD_NAMES:
        return False
    if name in {"readme.md", "results.md", "cargo.toml", "pyproject.toml", "package.json"}:
        return True
    if suffix == ".md":
        return True
    if suffix in SOURCE_EXTS:
        return True
    if name in {"makefile", "dockerfile", "action.yml"}:
        return True
    return False


def source_rank(path: str) -> tuple[int, str]:
    p = path.lower()
    suffix = Path(path).suffix.lower()
    if p.startswith("src/"):
        return (0, path)
    if suffix in {".rs", ".py", ".c", ".js", ".f", ".f90", ".cu", ".lua", ".luau"} and "/" not in path:
        return (1, path)
    if p.startswith(("lib/", "crates/", "python/", "pkg/", "src/")):
        return (2, path)
    if suffix in SOURCE_EXTS and suffix != ".md":
        return (3, path)
    if p in {"readme.md", "results.md", "cargo.toml", "pyproject.toml"}:
        return (4, path)
    if suffix == ".md":
        return (5, path)
    return (6, path)


def fetch_search() -> list[dict]:
    pages = []
    names: list[str] = []
    for page in (2, 3, 4):
        out = RAW / f"search-page-{page}.json"
        status, body = gh_api(
            [
                "-X",
                "GET",
                "search/repositories",
                "-f",
                "q=user:SuperInstance conservation",
                "-F",
                "per_page=20",
                "-F",
                f"page={page}",
            ],
            out,
            PACE_SEARCH,
        )
        rec = {"page": page, "status": status}
        if status == "200":
            obj = json.loads(body.decode("utf-8"))
            rec["total_count"] = obj.get("total_count")
            rec["incomplete_results"] = obj.get("incomplete_results")
            rec["item_count"] = len(obj.get("items") or [])
            rec["names"] = [it.get("name") for it in obj.get("items") or []]
            names.extend(rec["names"])
        pages.append(rec)
        (RAW / f"search-page-{page}.summary.json").write_text(
            json.dumps(rec, indent=2) + "\n", encoding="utf-8"
        )
    (ROOT / "search-pages-summary.json").write_text(
        json.dumps({"pages": pages, "names": names}, indent=2) + "\n", encoding="utf-8"
    )
    return pages


def select_sources(blobs: list[dict]) -> list[str]:
    candidates = []
    for blob in blobs:
        path = blob.get("path") or ""
        size = blob.get("size")
        if path in {"RESULTS.md", "Cargo.toml", "pyproject.toml", "README.md"}:
            continue
        if is_source_path(path, size):
            candidates.append((source_rank(path), path, size))
    candidates.sort()
    return [c[1] for c in candidates[:MAX_SRC_FILES]], len(candidates)


def fetch_selected_sources(name: str, selected: list[str], rec: dict) -> None:
    d = RAW / name
    rec.setdefault("source_http", {})
    for path in selected:
        dest = SRC / name / path
        if dest.exists() and dest.stat().st_size > 0:
            rec["source_http"][path] = rec["source_http"].get(path, "200-cached")
            continue
        safe = path.replace("/", "__")
        st, body = gh_api(
            [f"repos/SuperInstance/{name}/contents/{path}"],
            d / f"contents-{safe}.json",
            PACE_CORE,
        )
        rec["source_http"][path] = st
        if st == "200":
            decode_contents(body, SRC / name / path)


def already_fetched(name: str) -> dict | None:
    summary = RAW / name / "fetch-summary.json"
    tree_path = RAW / name / "tree.json"
    if not summary.exists() or not tree_path.exists():
        return None
    try:
        rec = json.loads(summary.read_text(encoding="utf-8"))
        tree = json.loads(tree_path.read_text(encoding="utf-8"))
    except Exception:
        return None
    if not (
        rec.get("meta_http") == "200"
        and rec.get("head_http") == "200"
        and rec.get("tree_http") == "200"
    ):
        return None
    blobs = [t for t in (tree.get("tree") or []) if t.get("type") == "blob"]
    selected, n_cand = select_sources(blobs)
    rec["source_candidates"] = n_cand
    rec["source_selected"] = selected
    missing = [p for p in selected if not (SRC / name / p).exists()]
    if missing:
        log({"kind": "fill-src", "name": name, "missing": missing})
        fetch_selected_sources(name, selected, rec)
        (RAW / name / "fetch-summary.json").write_text(
            json.dumps(rec, indent=2) + "\n", encoding="utf-8"
        )
    else:
        log({"kind": "skip-complete", "name": name})
    return rec


def fetch_repo(name: str) -> dict:
    prior = already_fetched(name)
    if prior is not None:
        return prior
    d = RAW / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "fetched_at").write_text(utc_now() + "\n", encoding="utf-8")
    rec: dict = {"name": name, "already": name in ALREADY}

    st, body = gh_api(["repos/SuperInstance/" + name], d / "repo.json", PACE_CORE)
    rec["meta_http"] = st
    default = None
    if st == "200":
        meta = json.loads(body.decode("utf-8"))
        default = meta.get("default_branch")
        rec["default_branch"] = default
        rec["pushed_at"] = meta.get("pushed_at")
        rec["language"] = meta.get("language")
        rec["stars"] = meta.get("stargazers_count")
        rec["description"] = meta.get("description")
        rec["private"] = meta.get("private")
        rec["html_url"] = meta.get("html_url")
    else:
        (d / "fetch-summary.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
        return rec

    st, body = gh_api(
        [f"repos/SuperInstance/{name}/commits/{default}"],
        d / "head.json",
        PACE_CORE,
    )
    rec["head_http"] = st
    if st == "200":
        head = json.loads(body.decode("utf-8"))
        rec["head_sha"] = head.get("sha")
        rec["head_date"] = ((head.get("commit") or {}).get("committer") or {}).get("date")

    st, body = gh_api(
        [f"repos/SuperInstance/{name}/git/trees/{default}?recursive=1"],
        d / "tree.json",
        PACE_CORE,
    )
    rec["tree_http"] = st
    blobs: list[dict] = []
    if st == "200":
        tree = json.loads(body.decode("utf-8"))
        rec["tree_truncated"] = tree.get("truncated")
        rec["tree_sha"] = tree.get("sha")
        blobs = [t for t in (tree.get("tree") or []) if t.get("type") == "blob"]
        rec["blob_count"] = len(blobs)
        rec["first_party_paths"] = [
            t.get("path")
            for t in blobs
            if t.get("path")
            and not any(part in SKIP_DIR_PARTS for part in Path(t.get("path")).parts)
        ]

    for fname, key in (
        ("RESULTS.md", "results_http"),
        ("Cargo.toml", "cargo_http"),
        ("pyproject.toml", "pyproject_http"),
        ("README.md", "readme_http"),
    ):
        st, body = gh_api(
            [f"repos/SuperInstance/{name}/contents/{fname}"],
            d / f"contents-{fname}.json",
            PACE_CORE,
        )
        rec[key] = st
        if st == "200":
            decode_contents(body, SRC / name / fname)
            decode_contents(body, d / fname)

    selected, n_cand = select_sources(blobs)
    rec["source_candidates"] = n_cand
    rec["source_selected"] = selected
    rec["source_http"] = {}
    fetch_selected_sources(name, selected, rec)

    (d / "fetch-summary.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return rec


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    SRC.mkdir(parents=True, exist_ok=True)
    (ROOT / "fetch-run-start.txt").write_text(utc_now() + "\n", encoding="utf-8")
    names_path = ROOT / "names.json"
    if names_path.exists() and (ROOT / "search-pages-summary.json").exists():
        saved = json.loads(names_path.read_text(encoding="utf-8"))
        ordered = saved.get("paged_names") or []
        new_names = saved.get("new_names") or []
        skipped = saved.get("skipped_already_fetched") or []
        log({"kind": "resume-search", "new_names": len(new_names)})
    else:
        pages = fetch_search()
        names: list[str] = []
        for p in pages:
            names.extend(p.get("names") or [])
        # unique preserve order
        seen = set()
        ordered = []
        for n in names:
            if n and n not in seen:
                seen.add(n)
                ordered.append(n)
        new_names = [n for n in ordered if n not in ALREADY]
        skipped = [n for n in ordered if n in ALREADY]
        names_path.write_text(
            json.dumps(
                {
                    "paged_names": ordered,
                    "new_names": new_names,
                    "skipped_already_fetched": skipped,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
    summaries = []
    for i, name in enumerate(new_names, 1):
        print(f"[{i}/{len(new_names)}] {name}", flush=True)
        summaries.append(fetch_repo(name))
    (ROOT / "fetch-summaries.json").write_text(
        json.dumps(summaries, indent=2) + "\n", encoding="utf-8"
    )
    end = {
        "end": utc_now(),
        "http_counts": http_counts,
        "unrecovered_403": unrecovered_403,
        "new_names": new_names,
        "skipped_already_fetched": skipped,
        "repo_404": [s["name"] for s in summaries if s.get("meta_http") == "404"],
    }
    (ROOT / "fetch-run-end.json").write_text(json.dumps(end, indent=2) + "\n", encoding="utf-8")
    (ROOT / "fetch-end.txt").write_text(utc_now() + "\n", encoding="utf-8")
    print(json.dumps(end, indent=2), flush=True)


if __name__ == "__main__":
    main()
