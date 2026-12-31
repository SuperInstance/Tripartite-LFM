#!/usr/bin/env python3
"""Fetch first-8 SuperInstance cuda-* listing names. gh api for GitHub. Stop a host on HTTP 403."""
from __future__ import annotations

import json
import os
import ssl
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from http.client import IncompleteRead
from pathlib import Path

CACHE = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/cuda-star-first8")
LISTING = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json")
UA = "grok-desk-research/1.0"
PARENT_COUNT = 143
PARENT_FIRST8 = [
    "cuda-a2a",
    "cuda-actor",
    "cuda-adaptation",
    "cuda-adaptive-rate",
    "cuda-artifact",
    "cuda-assembler",
    "cuda-atp-market",
    "cuda-attention",
]
IMPL_EXT = {
    ".rs", ".py", ".c", ".h", ".cc", ".cpp", ".hpp", ".cu", ".cuh", ".ptx",
    ".cl", ".go", ".js", ".ts", ".cs", ".java", ".lean", ".f", ".f90",
}
MANIFEST_NAMES = {
    "Cargo.toml", "pyproject.toml", "setup.py", "setup.cfg", "package.json",
    "go.mod", "CMakeLists.txt", "Makefile", "makefile", "meson.build",
    "requirements.txt", "Cargo.lock",
}
README_CANDIDATES = [
    "README.md", "readme.md", "README.MD", "Readme.md", "README", "README.rst",
    "README.txt",
]
HOST_STOPPED = {
    "api.github.com": False,
    "raw.githubusercontent.com": False,
    "crates.io": False,
}
LOG = []
LAST_GH = 0.0
IMPL_CAP = 8


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def save_sidecars(dest_stem: Path, url: str, status: str, headers_text: str, body: bytes, err: str) -> None:
    dest_stem.parent.mkdir(parents=True, exist_ok=True)
    write_text(Path(str(dest_stem) + ".url"), url + "\n")
    extra = err.strip()
    status_text = status if not extra else f"{status}\n{extra}"
    write_text(Path(str(dest_stem) + ".status"), status_text + ("\n" if not status_text.endswith("\n") else ""))
    write_text(
        Path(str(dest_stem) + ".headers"),
        headers_text if headers_text.endswith("\n") or headers_text == "" else headers_text + "\n",
    )
    write_bytes(Path(str(dest_stem) + ".body"), body)
    write_text(Path(str(dest_stem) + ".err"), (err if err.endswith("\n") or err == "" else err + "\n"))


def sleep_github() -> None:
    global LAST_GH
    now = time.time()
    wait = 1.2 - (now - LAST_GH)
    if LAST_GH and wait > 0:
        time.sleep(wait)
    LAST_GH = time.time()


def parse_gh_include(raw: bytes) -> tuple[str, str, bytes]:
    text = raw.decode("utf-8", errors="replace")
    parts = text.replace("\r\n", "\n").split("\n\n")
    header_block = ""
    body_text = ""
    status = "000"
    for i, part in enumerate(parts):
        first = part.split("\n", 1)[0] if part else ""
        if first.startswith("HTTP/"):
            header_block = part
            bits = first.split()
            if len(bits) >= 2 and bits[1].isdigit():
                status = bits[1]
            body_text = "\n\n".join(parts[i + 1 :])
    if not header_block:
        return "000", "", raw
    headers = "\n".join(header_block.split("\n")[1:]).strip()
    if headers:
        headers += "\n"
    return status, headers, body_text.encode("utf-8")


def fetch_gh(endpoint: str, dest_stem: Path, accept: str | None = None, retry: bool = False) -> tuple[str, bytes]:
    url = f"https://api.github.com/{endpoint.lstrip('/')}"
    stem = dest_stem if not retry else Path(str(dest_stem) + ".retry")
    if HOST_STOPPED["api.github.com"]:
        save_sidecars(stem, url, "SKIPPED", "", b"", "host api.github.com stopped after 403")
        LOG.append({"t": utc_now(), "url": url, "status": "SKIPPED", "reason": "host-stopped"})
        return "SKIPPED", b""

    sleep_github()
    status = "000"
    body = b""
    headers_text = ""
    err = ""
    cmd = ["gh", "api", "--include", "-H", f"User-Agent: {UA}"]
    if accept:
        cmd.extend(["-H", f"Accept: {accept}"])
    cmd.append(endpoint)
    try:
        proc = subprocess.run(cmd, capture_output=True, timeout=90)
        raw_out = proc.stdout or b""
        raw_err = (proc.stderr or b"").decode("utf-8", errors="replace")
        if raw_out:
            status, headers_text, body = parse_gh_include(raw_out)
        if status == "000" and proc.returncode != 0:
            err = raw_err or f"gh exit {proc.returncode}"
            if raw_out and not body:
                body = raw_out
        elif proc.returncode != 0 and status not in {"403", "404", "409", "401", "422"}:
            err = raw_err
        if "unexpected EOF" in raw_err or "IncompleteRead" in raw_err:
            status = "000"
            err = raw_err
    except subprocess.TimeoutExpired as e:
        status = "000"
        err = f"TimeoutExpired: {e}"
    except Exception as e:
        status = "000"
        err = f"{type(e).__name__}: {e}"

    save_sidecars(stem, url, status, headers_text, body, err)
    LOG.append({
        "t": utc_now(),
        "url": url,
        "status": status,
        "bytes": len(body),
        "err": err or None,
        "retry": retry,
        "via": "gh api --include",
    })

    if status == "403":
        HOST_STOPPED["api.github.com"] = True
        LOG.append({"t": utc_now(), "event": "host-stopped", "host": "api.github.com", "reason": "HTTP 403"})
        return status, body

    if status == "000" and not retry:
        LOG.append({"t": utc_now(), "event": "retry-once", "url": url})
        return fetch_gh(endpoint, dest_stem, accept=accept, retry=True)
    return status, body


def fetch_http(url: str, dest_stem: Path, accept: str | None = None, retry: bool = False) -> tuple[str, bytes]:
    host = urllib.parse.urlparse(url).hostname or ""
    stem = dest_stem if not retry else Path(str(dest_stem) + ".retry")
    if HOST_STOPPED.get(host):
        save_sidecars(stem, url, "SKIPPED", "", b"", f"host {host} stopped after 403")
        LOG.append({"t": utc_now(), "url": url, "status": "SKIPPED", "reason": "host-stopped"})
        return "SKIPPED", b""

    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept or "*/*"})
    status = "000"
    body = b""
    headers_text = ""
    err = ""
    try:
        ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=60, context=ctx) as resp:
            status = str(resp.status)
            headers_text = "".join(f"{k}: {v}\n" for k, v in resp.headers.items())
            try:
                body = resp.read()
            except IncompleteRead as e:
                status = "000"
                body = e.partial or b""
                err = f"IncompleteRead: {e}"
            except Exception as e:
                status = "000"
                err = str(e)
    except urllib.error.HTTPError as e:
        status = str(e.code)
        headers_text = "".join(f"{k}: {v}\n" for k, v in (e.headers.items() if e.headers else []))
        try:
            body = e.read()
        except IncompleteRead as ie:
            status = "000"
            body = ie.partial or b""
            err = f"IncompleteRead on HTTPError: {ie}"
        except Exception as re:
            msg = str(re)
            if "unexpected EOF" in msg or "IncompleteRead" in msg:
                status = "000"
            err = msg
    except IncompleteRead as e:
        status = "000"
        body = e.partial or b""
        err = f"IncompleteRead: {e}"
    except Exception as e:
        status = "000"
        err = f"{type(e).__name__}: {e}"

    save_sidecars(stem, url, status, headers_text, body, err)
    LOG.append({"t": utc_now(), "url": url, "status": status, "bytes": len(body), "err": err or None, "retry": retry})

    if status == "403":
        HOST_STOPPED[host] = True
        LOG.append({"t": utc_now(), "event": "host-stopped", "host": host, "reason": "HTTP 403"})
        return status, body

    if status == "000" and not retry:
        LOG.append({"t": utc_now(), "event": "retry-once", "url": url})
        time.sleep(0.4)
        return fetch_http(url, dest_stem, accept=accept, retry=True)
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


def is_manifest(path: str) -> bool:
    base = path.split("/")[-1]
    if base in MANIFEST_NAMES:
        return True
    if "/" not in path and base.endswith(".toml"):
        return True
    return False


def is_impl(path: str) -> bool:
    if is_manifest(path):
        return False
    base = path.split("/")[-1]
    if base.lower().startswith("readme"):
        return False
    ext = os.path.splitext(base)[1].lower()
    if ext in IMPL_EXT:
        return True
    if path.startswith("kernels/") or "/kernels/" in path or path.startswith("src/") or "/src/" in path:
        return ext in IMPL_EXT or ext in {".cu", ".cuh", ".ptx", ".c", ".h", ".cpp", ".hpp"}
    return False


def rank_impl(path: str) -> tuple:
    base = path.split("/")[-1]
    ext = os.path.splitext(base)[1].lower()
    low = path.lower()
    test_penalty = 1 if ("/test" in low or low.startswith("test") or low.startswith("tests/")) else 0
    if path in {"src/lib.rs", "src/main.rs"}:
        bucket = 0
    elif path.startswith("src/") and ext == ".rs":
        bucket = 1
    elif ext in {".cu", ".cuh"}:
        bucket = 2
    elif ext == ".ptx":
        bucket = 3
    elif ext == ".rs":
        bucket = 4
    elif path.startswith("src/") or "/src/" in path:
        bucket = 5
    elif path.startswith("kernels/") or "/kernels/" in path:
        bucket = 6
    elif "/" not in path:
        bucket = 7
    else:
        bucket = 8
    name_score = 0
    for token in ("kernel", "residual", "navier", "stokes", "continuum", "cuda", "attention"):
        if token in low:
            name_score -= 1
    return (test_penalty, bucket, name_score, path)


def recount_listing(listing: list) -> dict:
    names = [row["name"] for row in listing]
    cuda_star = sorted({n for n in names if n.startswith("cuda-")})
    cuda_star_ci = sorted({n for n in names if n.lower().startswith("cuda-")}, key=str.lower)
    first8 = cuda_star[:8]
    return {
        "listing_path": str(LISTING),
        "listing_count": len(listing),
        "unique_names": len(set(names)),
        "cuda_star_count_case_sensitive": len(cuda_star),
        "cuda_star_count_case_insensitive": len(cuda_star_ci),
        "cuda_star_names": cuda_star,
        "first8": first8,
        "parent_count": PARENT_COUNT,
        "parent_first8": PARENT_FIRST8,
        "count_agrees": len(cuda_star) == PARENT_COUNT,
        "first8_agrees": first8 == PARENT_FIRST8,
        "last_cuda_star": cuda_star[-1] if cuda_star else None,
    }


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    write_text(CACHE / "meta" / "fetch-start.txt", utc_now() + "\n")
    listing = json.loads(LISTING.read_text(encoding="utf-8"))
    recount = recount_listing(listing)
    write_text(CACHE / "listing" / "recount.json", json.dumps(recount, indent=2) + "\n")
    names = recount["first8"]
    listing_map = {row["name"]: row for row in listing}
    excerpt = [listing_map.get(name, {"name": name, "missing_from_listing": True}) for name in names]
    write_text(CACHE / "listing" / "eight-names.json", json.dumps({
        "listing_path": str(LISTING),
        "listing_count": len(listing),
        "cuda_star_count": recount["cuda_star_count_case_sensitive"],
        "names": excerpt,
    }, indent=2) + "\n")

    live = []
    dead = []
    other = []
    repo_meta = {}
    head_sha = {}

    for name in names:
        status, body = fetch_gh(f"repos/SuperInstance/{name}", CACHE / "repos" / name)
        rec = {"name": name, "status": status, "url": f"https://api.github.com/repos/SuperInstance/{name}"}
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

    opened = {}
    for name in live:
        if HOST_STOPPED["api.github.com"]:
            break
        meta = repo_meta.get(name) or {}
        branch = meta.get("default_branch") or "main"

        commit_status, commit_body = fetch_gh(
            f"repos/SuperInstance/{name}/commits/{urllib.parse.quote(branch)}",
            CACHE / "commits" / name,
        )
        sha = None
        if commit_status == "200":
            try:
                sha = json.loads(commit_body.decode("utf-8")).get("sha")
            except Exception:
                sha = None
        if not sha:
            sha = branch
        head_sha[name] = {"status": commit_status, "sha": sha, "branch": branch}

        tree_endpoint = f"repos/SuperInstance/{name}/git/trees/{urllib.parse.quote(str(sha))}?recursive=1"
        status, body = fetch_gh(tree_endpoint, CACHE / "trees" / name)
        tree_info = {
            "status": status,
            "branch": branch,
            "url": f"https://api.github.com/{tree_endpoint}",
            "head_sha": sha,
            "commit_status": commit_status,
        }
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
                tree_info["cu_count"] = sum(1 for p in blob_paths if p.lower().endswith((".cu", ".cuh")))
                tree_info["rs_count"] = sum(1 for p in blob_paths if p.lower().endswith(".rs"))
                tree_info["ptx_count"] = sum(1 for p in blob_paths if p.lower().endswith(".ptx"))
            except Exception as e:
                tree_info["parse_error"] = str(e)
        opened[name] = {"tree": tree_info, "files": [], "unopened_impl": [], "unopened_blobs": []}

        files_to_fetch = []
        readme = pick_readme(blob_paths) if blob_paths else "README.md"
        if readme:
            files_to_fetch.append(("readme", readme))
        elif blob_paths:
            files_to_fetch.append(("readme", "README.md"))

        impl = [p for p in blob_paths if is_impl(p)]
        impl_sorted = sorted(impl, key=rank_impl)
        chosen = impl_sorted[:IMPL_CAP]
        unopened_impl = impl_sorted[IMPL_CAP:]
        tree_info["impl_candidates"] = len(impl_sorted)
        tree_info["impl_opened_cap"] = min(IMPL_CAP, len(impl_sorted))
        for p in chosen:
            files_to_fetch.append(("impl", p))

        opened_paths = {p for _, p in files_to_fetch}
        opened[name]["unopened_impl"] = unopened_impl
        opened[name]["unopened_blobs"] = [p for p in blob_paths if p not in opened_paths]

        raw_dir = CACHE / "raw" / name
        raw_dir.mkdir(parents=True, exist_ok=True)
        for kind, path in files_to_fetch:
            if HOST_STOPPED["api.github.com"]:
                opened[name]["files"].append({
                    "kind": kind, "path": path, "status": "SKIPPED",
                    "safe": path.replace("/", "__"),
                })
                continue
            encoded_path = "/".join(urllib.parse.quote(seg) for seg in path.split("/"))
            endpoint = f"repos/SuperInstance/{name}/contents/{encoded_path}?ref={urllib.parse.quote(str(sha))}"
            safe = path.replace("/", "__")
            st, _ = fetch_gh(endpoint, raw_dir / safe, accept="application/vnd.github.raw")
            opened[name]["files"].append({
                "kind": kind,
                "path": path,
                "status": st,
                "safe": safe,
                "url": f"https://api.github.com/{endpoint}",
            })

        if not HOST_STOPPED["crates.io"]:
            crate_url = f"https://crates.io/api/v1/crates/{urllib.parse.quote(name)}"
            fetch_http(crate_url, CACHE / "crates" / name, accept="application/json")
            time.sleep(0.25)

    for name in dead:
        if HOST_STOPPED["crates.io"]:
            break
        crate_url = f"https://crates.io/api/v1/crates/{urllib.parse.quote(name)}"
        fetch_http(crate_url, CACHE / "crates" / name, accept="application/json")
        time.sleep(0.25)

    summary = {
        "recount": {
            "cuda_star_count": recount["cuda_star_count_case_sensitive"],
            "first8": names,
            "count_agrees": recount["count_agrees"],
            "first8_agrees": recount["first8_agrees"],
        },
        "live": live,
        "dead": dead,
        "other": other,
        "host_stopped": HOST_STOPPED,
        "head_sha": head_sha,
        "opened": opened,
        "listing_count": len(listing),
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
            "license": ((v or {}).get("license") or {}).get("spdx_id") if isinstance((v or {}).get("license"), dict) else (v or {}).get("license"),
            "parent": ((v or {}).get("parent") or {}).get("full_name") if isinstance((v or {}).get("parent"), dict) else None,
        } for k, v in repo_meta.items()},
    }
    write_text(CACHE / "meta" / "summary.json", json.dumps(summary, indent=2) + "\n")
    write_text(CACHE / "meta" / "fetch-log.jsonl", "".join(json.dumps(x) + "\n" for x in LOG))
    write_text(CACHE / "meta" / "fetch-end.txt", utc_now() + "\n")
    print(json.dumps({
        "recount": summary["recount"],
        "live": live,
        "dead": dead,
        "other": other,
        "host_stopped": HOST_STOPPED,
        "head_sha": head_sha,
        "opened_counts": {k: len(v.get("files") or []) for k, v in opened.items()},
        "impl_candidates": {k: (v.get("tree") or {}).get("impl_candidates") for k, v in opened.items()},
        "unopened_impl": {k: v.get("unopened_impl") for k, v in opened.items()},
        "blob_count": {k: (v.get("tree") or {}).get("blob_count") for k, v in opened.items()},
        "rs_count": {k: (v.get("tree") or {}).get("rs_count") for k, v in opened.items()},
        "cu_count": {k: (v.get("tree") or {}).get("cu_count") for k, v in opened.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
