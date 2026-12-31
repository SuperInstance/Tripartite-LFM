#!/usr/bin/env python3
"""Fetch continuum-runtime family. Stdlib only. Stop a host on HTTP 403."""
from __future__ import annotations

import json
import os
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.client import IncompleteRead
from pathlib import Path

CACHE = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/continuum-runtime-family")
UA = "grok-desk-research/1.0"
NAMES = [
    "continuum-runtime",
    "beam-quilt",
    "quilt-engine",
    "quilt-engine-ports",
    "chrono-tensor",
    "chrono-flight",
    "tells",
]
SEARCHES = [
    ("continuum", "user:SuperInstance continuum"),
    ("dyadic", "user:SuperInstance dyadic"),
    ("opencl", "user:SuperInstance opencl"),
]
IMPL_EXT = {
    ".rs", ".py", ".c", ".h", ".cc", ".cpp", ".hpp", ".cu", ".cuh", ".cl",
    ".go", ".js", ".ts", ".gd", ".cs", ".java", ".kt", ".swift", ".m", ".mm",
    ".lean", ".f", ".f90", ".jl", ".r", ".lua", ".zig", ".nim", ".ex", ".exs",
    ".toml", ".json", ".yml", ".yaml",
}
CRATE_ROOT_NAMES = {
    "Cargo.toml", "pyproject.toml", "setup.py", "setup.cfg", "package.json",
    "go.mod", "CMakeLists.txt", "Makefile", "meson.build", "lib.rs", "main.rs",
    "mod.rs", "__init__.py",
}
README_CANDIDATES = [
    "README.md", "readme.md", "README.MD", "Readme.md", "README", "README.rst",
    "README.txt",
]
HOST_STOPPED = {"api.github.com": False, "raw.githubusercontent.com": False, "crates.io": False}
LOG = []


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def host_of(url: str) -> str:
    return urllib.parse.urlparse(url).hostname or ""


def write_status(path: Path, code: str, extra: str | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = code if extra is None else f"{code}\n{extra}"
    path.write_text(text + ("\n" if not text.endswith("\n") else ""), encoding="utf-8")


def save_headers(path: Path, headers) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if headers is None:
        path.write_text("", encoding="utf-8")
        return
    lines = []
    for k, v in headers.items():
        lines.append(f"{k}: {v}")
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def fetch(url: str, dest_stem: Path, accept: str | None = None) -> tuple[str, bytes]:
    """Return (status_code_str, body). dest_stem has no suffix; writes .status/.headers/.body/.url."""
    host = host_of(url)
    dest_stem.parent.mkdir(parents=True, exist_ok=True)
    (dest_stem.parent / (dest_stem.name + ".url")).write_text(url + "\n", encoding="utf-8")
    if HOST_STOPPED.get(host):
        write_status(Path(str(dest_stem) + ".status"), "SKIPPED", f"host {host} stopped after 403")
        LOG.append({"t": utc_now(), "url": url, "status": "SKIPPED", "reason": "host-stopped"})
        return "SKIPPED", b""

    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept or "*/*"})
    status = "000"
    body = b""
    headers = None
    err_note = None
    try:
        ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=60, context=ctx) as resp:
            status = str(resp.status)
            headers = resp.headers
            try:
                body = resp.read()
            except IncompleteRead as e:
                status = "000"
                body = e.partial or b""
                err_note = f"IncompleteRead: {e}"
            except Exception as e:
                msg = str(e)
                if "unexpected EOF" in msg or "IncompleteRead" in msg:
                    status = "000"
                    err_note = msg
                else:
                    status = "000"
                    err_note = msg
    except urllib.error.HTTPError as e:
        status = str(e.code)
        headers = e.headers
        try:
            body = e.read()
        except IncompleteRead as ie:
            status = "000"
            body = ie.partial or b""
            err_note = f"IncompleteRead on HTTPError: {ie}"
        except Exception as re:
            msg = str(re)
            if "unexpected EOF" in msg or "IncompleteRead" in msg:
                status = "000"
                err_note = msg
            else:
                err_note = msg
                try:
                    body = b""
                except Exception:
                    body = b""
    except IncompleteRead as e:
        status = "000"
        body = e.partial or b""
        err_note = f"IncompleteRead: {e}"
    except Exception as e:
        status = "000"
        err_note = f"{type(e).__name__}: {e}"

    extra = err_note
    write_status(Path(str(dest_stem) + ".status"), status, extra)
    save_headers(Path(str(dest_stem) + ".headers"), headers)
    Path(str(dest_stem) + ".body").write_bytes(body)
    LOG.append({"t": utc_now(), "url": url, "status": status, "bytes": len(body), "err": err_note})

    if status == "403":
        HOST_STOPPED[host] = True
        LOG.append({"t": utc_now(), "event": "host-stopped", "host": host, "reason": "HTTP 403"})
    return status, body


def pick_readme(paths: list[str]) -> str | None:
    lower = {p.lower(): p for p in paths}
    for cand in README_CANDIDATES:
        if cand.lower() in lower and "/" not in lower[cand.lower()]:
            return lower[cand.lower()]
    for p in paths:
        base = p.split("/")[-1]
        if "/" not in p and base.lower().startswith("readme"):
            return p
    return None


def is_impl(path: str) -> bool:
    base = path.split("/")[-1]
    ext = os.path.splitext(base)[1].lower()
    if path.startswith("src/") or "/src/" in path:
        return ext in IMPL_EXT or base in CRATE_ROOT_NAMES
    if path.startswith("kernels/") or "/kernels/" in path or path.startswith("kernel/"):
        return True
    if "/" not in path and (base in CRATE_ROOT_NAMES or ext in {".rs", ".py", ".c", ".h", ".cu", ".cl", ".gd", ".js", ".ts", ".go"}):
        return True
    if ext in {".rs", ".py", ".cu", ".cuh", ".cl", ".c", ".h", ".cpp", ".hpp", ".gd", ".cs"}:
        # implementing source outside src/ still counts if the tree is source-heavy
        if not path.startswith("tests/") and not path.startswith("test/") and "/tests/" not in path:
            return True
    return False


def rank_impl(path: str) -> tuple:
    base = path.split("/")[-1]
    ext = os.path.splitext(base)[1].lower()
    # lower is better
    if path.startswith("src/") or "/src/" in path:
        bucket = 0
    elif path.startswith("kernels/") or "/kernels/" in path:
        bucket = 1
    elif "/" not in path and base in CRATE_ROOT_NAMES:
        bucket = 2
    elif "/" not in path:
        bucket = 3
    else:
        bucket = 4
    # prefer lib/main and operator-looking names
    name_score = 0
    low = path.lower()
    for token in ("lib.rs", "main.rs", "continuum", "residual", "operator", "kernel", "engine", "runtime"):
        if token in low:
            name_score -= 1
    return (bucket, name_score, path)


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    listing_src = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json")
    listing = json.loads(listing_src.read_text(encoding="utf-8"))
    listing_map = {row["name"]: row for row in listing}
    excerpt = []
    for name in NAMES:
        excerpt.append(listing_map.get(name, {"name": name, "missing_from_listing": True}))
    (CACHE / "listing" / "seven-names.json").write_text(json.dumps({
        "listing_path": str(listing_src),
        "listing_count": len(listing),
        "names": excerpt,
    }, indent=2) + "\n", encoding="utf-8")

    live = []
    dead = []
    other = []
    repo_meta = {}

    for name in NAMES:
        url = f"https://api.github.com/repos/SuperInstance/{name}"
        status, body = fetch(url, CACHE / "repos" / name, accept="application/vnd.github+json")
        rec = {"name": name, "status": status, "url": url}
        if status == "200":
            live.append(name)
            try:
                repo_meta[name] = json.loads(body.decode("utf-8"))
            except Exception as e:
                repo_meta[name] = {"parse_error": str(e)}
        elif status == "404":
            dead.append(name)
        else:
            other.append(rec)
        if HOST_STOPPED["api.github.com"]:
            break
        time.sleep(0.2)

    search_results = {}
    for slug, q in SEARCHES:
        if HOST_STOPPED["api.github.com"]:
            search_results[slug] = {"status": "SKIPPED", "query": q}
            continue
        encoded = urllib.parse.quote(q, safe=":")
        url = f"https://api.github.com/search/repositories?q={encoded}&per_page=100"
        status, body = fetch(url, CACHE / "search" / slug, accept="application/vnd.github+json")
        rec = {"query": q, "status": status, "url": url}
        if status == "200":
            try:
                data = json.loads(body.decode("utf-8"))
                rec["total_count"] = data.get("total_count")
                rec["incomplete_results"] = data.get("incomplete_results")
                rec["hit_names"] = [it.get("full_name") for it in data.get("items", [])]
            except Exception as e:
                rec["parse_error"] = str(e)
        search_results[slug] = rec
        time.sleep(0.4)

    opened = {}
    for name in live:
        if HOST_STOPPED["api.github.com"]:
            break
        meta = repo_meta.get(name) or {}
        branch = meta.get("default_branch") or "main"
        tree_url = f"https://api.github.com/repos/SuperInstance/{name}/git/trees/{urllib.parse.quote(branch)}?recursive=1"
        status, body = fetch(tree_url, CACHE / "trees" / name, accept="application/vnd.github+json")
        tree_info = {"status": status, "branch": branch, "url": tree_url}
        blob_paths = []
        if status == "409":
            tree_info["note"] = "HTTP 409 empty repository; neither 403 nor 404"
        elif status == "200":
            try:
                tree = json.loads(body.decode("utf-8"))
                tree_info["truncated"] = tree.get("truncated")
                tree_info["sha"] = tree.get("sha")
                entries = tree.get("tree") or []
                tree_info["entry_count"] = len(entries)
                blob_paths = [e["path"] for e in entries if e.get("type") == "blob"]
                tree_info["blob_count"] = len(blob_paths)
            except Exception as e:
                tree_info["parse_error"] = str(e)
        opened[name] = {"tree": tree_info, "files": []}

        # README
        readme = pick_readme(blob_paths) if blob_paths else "README.md"
        files_to_fetch = []
        if readme:
            files_to_fetch.append(("readme", readme))

        impl = [p for p in blob_paths if is_impl(p)]
        impl_sorted = sorted(impl, key=rank_impl)
        small = len(blob_paths) <= 24 or len(impl_sorted) <= 12
        cap = len(impl_sorted) if small else 12
        chosen = impl_sorted[:cap]
        tree_info["impl_candidates"] = len(impl_sorted)
        tree_info["impl_opened_cap"] = cap
        tree_info["tree_small"] = small
        for p in chosen:
            files_to_fetch.append(("impl", p))

        # also fetch SPEC.md / crate docs if present and not already chosen, when tree small
        extras = []
        if small:
            for p in blob_paths:
                base = p.split("/")[-1]
                if base in {"SPEC.md", "CLAIMS.md", "EVIDENCE.md", "FINDINGS.md"} and p not in [f[1] for f in files_to_fetch]:
                    extras.append(p)
        for p in extras:
            files_to_fetch.append(("extra", p))

        raw_dir = CACHE / "raw" / name
        raw_dir.mkdir(parents=True, exist_ok=True)
        for kind, path in files_to_fetch:
            if HOST_STOPPED["raw.githubusercontent.com"]:
                break
            raw_url = f"https://raw.githubusercontent.com/SuperInstance/{name}/{urllib.parse.quote(branch)}/{urllib.parse.quote(path)}"
            safe = path.replace("/", "__")
            st, _ = fetch(raw_url, raw_dir / safe)
            opened[name]["files"].append({"kind": kind, "path": path, "status": st, "safe": safe})
            time.sleep(0.05)

        # crates.io for live names
        if not HOST_STOPPED["crates.io"]:
            crate_url = f"https://crates.io/api/v1/crates/{name}"
            fetch(crate_url, CACHE / "crates" / name, accept="application/json")
            time.sleep(0.2)

        time.sleep(0.15)

    # crates.io for dead names too? User said "crates.io lookup for each live name."
    summary = {
        "live": live,
        "dead": dead,
        "other": other,
        "host_stopped": HOST_STOPPED,
        "search": search_results,
        "opened": opened,
        "repo_meta_keys": {k: {
            "full_name": (v or {}).get("full_name"),
            "default_branch": (v or {}).get("default_branch"),
            "language": (v or {}).get("language"),
            "description": (v or {}).get("description"),
            "pushed_at": (v or {}).get("pushed_at"),
            "fork": (v or {}).get("fork"),
            "archived": (v or {}).get("archived"),
            "size": (v or {}).get("size"),
            "stargazers_count": (v or {}).get("stargazers_count"),
        } for k, v in repo_meta.items()},
    }
    (CACHE / "meta" / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (CACHE / "meta" / "fetch-log.jsonl").write_text("".join(json.dumps(x) + "\n" for x in LOG), encoding="utf-8")
    print(json.dumps({
        "live": live,
        "dead": dead,
        "other": other,
        "host_stopped": HOST_STOPPED,
        "search": {k: {"status": v.get("status"), "total_count": v.get("total_count"), "hits": v.get("hit_names")} for k, v in search_results.items()},
        "opened_counts": {k: len(v.get("files") or []) for k, v in opened.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
