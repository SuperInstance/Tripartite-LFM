#!/usr/bin/env python3
"""Fetch four SuperInstance OpenCL repos. Stdlib + gh api. Stop a host on HTTP 403."""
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

CACHE = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/opencl-estate")
UA = "grok-desk-research/1.0"
NAMES = [
    "tile-opencl",
    "conservation-spectral-opencl",
    "lau-math-opencl",
    "grand-pattern-opencl",
]
IMPL_EXT = {
    ".rs", ".py", ".c", ".h", ".cc", ".cpp", ".hpp", ".cu", ".cuh", ".cl",
    ".go", ".js", ".ts", ".gd", ".cs", ".java", ".kt", ".swift", ".m", ".mm",
    ".lean", ".f", ".f90", ".jl", ".r", ".lua", ".zig", ".nim", ".ex", ".exs",
}
MANIFEST_NAMES = {
    "Cargo.toml", "pyproject.toml", "setup.py", "setup.cfg", "package.json",
    "go.mod", "CMakeLists.txt", "Makefile", "makefile", "meson.build",
    "build.zig", "pom.xml", "requirements.txt", "Cargo.lock",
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


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def host_of(url: str) -> str:
    return urllib.parse.urlparse(url).hostname or ""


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
    write_text(Path(str(dest_stem) + ".headers"), headers_text if headers_text.endswith("\n") or headers_text == "" else headers_text + "\n")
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
    # gh --include may emit multiple header blocks on redirect; take the last.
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
    body = body_text.encode("utf-8")
    # If original used CRLF, body reconstruction from decoded text is acceptable for JSON.
    return status, headers, body


def fetch_gh(endpoint: str, dest_stem: Path, retry: bool = False) -> tuple[str, bytes]:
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
    try:
        proc = subprocess.run(
            ["gh", "api", "--include", endpoint],
            capture_output=True,
            timeout=90,
        )
        raw_out = proc.stdout or b""
        raw_err = (proc.stderr or b"").decode("utf-8", errors="replace")
        if raw_out:
            status, headers_text, body = parse_gh_include(raw_out)
        if status == "000" and proc.returncode != 0:
            err = raw_err or f"gh exit {proc.returncode}"
            # Some gh failures put the JSON error on stdout without --include parse.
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
    LOG.append({"t": utc_now(), "url": url, "status": status, "bytes": len(body), "err": err or None, "retry": retry, "via": "gh api --include"})

    if status == "403":
        HOST_STOPPED["api.github.com"] = True
        LOG.append({"t": utc_now(), "event": "host-stopped", "host": "api.github.com", "reason": "HTTP 403"})
        return status, body

    if status == "000" and not retry:
        LOG.append({"t": utc_now(), "event": "retry-once", "url": url})
        return fetch_gh(endpoint, dest_stem, retry=True)
    return status, body


def fetch_http(url: str, dest_stem: Path, accept: str | None = None, retry: bool = False) -> tuple[str, bytes]:
    host = host_of(url)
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
                msg = str(e)
                status = "000"
                err = msg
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
    ext = os.path.splitext(base)[1].lower()
    if path.startswith("src/") or "/src/" in path:
        return ext in IMPL_EXT or ext in {".cl", ".c", ".h"}
    if path.startswith("kernels/") or "/kernels/" in path or path.startswith("kernel/") or path.startswith("cl/") or "/cl/" in path:
        return True
    if path.startswith("include/") or "/include/" in path:
        return ext in IMPL_EXT or ext in {".h", ".hpp", ".cl"}
    if "/" not in path and ext in {".rs", ".py", ".c", ".h", ".cu", ".cl", ".cpp", ".hpp"}:
        return True
    if ext in {".rs", ".py", ".cu", ".cuh", ".cl", ".c", ".h", ".cpp", ".hpp", ".gd", ".cs"}:
        if not path.startswith("tests/") and not path.startswith("test/") and "/tests/" not in path:
            return True
    return False


def rank_impl(path: str) -> tuple:
    base = path.split("/")[-1]
    ext = os.path.splitext(base)[1].lower()
    if ext == ".cl":
        bucket = 0
    elif path.startswith("src/") or "/src/" in path:
        bucket = 1
    elif path.startswith("kernels/") or "/kernels/" in path or path.startswith("kernel/"):
        bucket = 2
    elif path.startswith("include/") or "/include/" in path:
        bucket = 3
    elif "/" not in path:
        bucket = 4
    else:
        bucket = 5
    name_score = 0
    low = path.lower()
    for token in ("kernel", "laplacian", "spectral", "matrix", "opencl", "residual", "navier", "stokes", "continuum"):
        if token in low:
            name_score -= 1
    return (bucket, name_score, path)


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    listing_src = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json")
    listing = json.loads(listing_src.read_text(encoding="utf-8"))
    listing_map = {row["name"]: row for row in listing}
    opencl_listing = [row for row in listing if "opencl" in str(row.get("name", "")).lower()]
    excerpt = []
    for name in NAMES:
        excerpt.append(listing_map.get(name, {"name": name, "missing_from_listing": True}))
    write_text(CACHE / "listing" / "four-names.json", json.dumps({
        "listing_path": str(listing_src),
        "listing_count": len(listing),
        "names": excerpt,
        "opencl_substring_matches": opencl_listing,
        "opencl_substring_count": len(opencl_listing),
    }, indent=2) + "\n")

    # Saved continuum search, not re-fetched.
    search_src = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/continuum-runtime-family/search")
    write_text(CACHE / "listing" / "saved-opencl-search.json", json.dumps({
        "note": "continuum-runtime-family search not re-run; copied pointers only",
        "status_path": str(search_src / "opencl.status"),
        "url_path": str(search_src / "opencl.url"),
        "body_path": str(search_src / "opencl.body"),
        "status_first_line": (search_src / "opencl.status").read_text(encoding="utf-8").splitlines()[0],
        "url": (search_src / "opencl.url").read_text(encoding="utf-8").strip(),
    }, indent=2) + "\n")

    live = []
    dead = []
    other = []
    repo_meta = {}
    head_sha = {}

    for name in NAMES:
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

        tree_endpoint = f"repos/SuperInstance/{name}/git/trees/{urllib.parse.quote(branch)}?recursive=1"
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
            except Exception as e:
                tree_info["parse_error"] = str(e)
        opened[name] = {"tree": tree_info, "files": [], "unopened_impl": [], "unopened_blobs": []}

        files_to_fetch = []
        readme = pick_readme(blob_paths) if blob_paths else "README.md"
        if readme:
            files_to_fetch.append(("readme", readme))

        manifests = [p for p in blob_paths if is_manifest(p)]
        for p in sorted(manifests):
            files_to_fetch.append(("manifest", p))

        impl = [p for p in blob_paths if is_impl(p)]
        impl_sorted = sorted(impl, key=rank_impl)
        large = len(blob_paths) > 24 or len(impl_sorted) > 12
        cap = 12 if large else len(impl_sorted)
        if cap > 12:
            cap = 12 if large else cap
        chosen = impl_sorted[:cap]
        unopened_impl = impl_sorted[cap:]
        tree_info["impl_candidates"] = len(impl_sorted)
        tree_info["impl_opened_cap"] = cap
        tree_info["tree_large"] = large
        tree_info["manifests"] = manifests
        for p in chosen:
            files_to_fetch.append(("impl", p))

        opened_paths = {p for _, p in files_to_fetch}
        opened[name]["unopened_impl"] = unopened_impl
        opened[name]["unopened_blobs"] = [p for p in blob_paths if p not in opened_paths]

        raw_dir = CACHE / "raw" / name
        raw_dir.mkdir(parents=True, exist_ok=True)
        for kind, path in files_to_fetch:
            if HOST_STOPPED["raw.githubusercontent.com"]:
                opened[name]["files"].append({"kind": kind, "path": path, "status": "SKIPPED", "safe": path.replace("/", "__")})
                continue
            raw_url = (
                f"https://raw.githubusercontent.com/SuperInstance/{name}/"
                f"{urllib.parse.quote(str(sha))}/{urllib.parse.quote(path)}"
            )
            safe = path.replace("/", "__")
            st, _ = fetch_http(raw_url, raw_dir / safe)
            opened[name]["files"].append({"kind": kind, "path": path, "status": st, "safe": safe, "url": raw_url})
            time.sleep(0.08)

        if not HOST_STOPPED["crates.io"]:
            crate_url = f"https://crates.io/api/v1/crates/{name}"
            fetch_http(crate_url, CACHE / "crates" / name, accept="application/json")
            time.sleep(0.25)

    # crates.io for dead names too
    for name in dead:
        if HOST_STOPPED["crates.io"]:
            break
        crate_url = f"https://crates.io/api/v1/crates/{name}"
        fetch_http(crate_url, CACHE / "crates" / name, accept="application/json")
        time.sleep(0.25)

    summary = {
        "live": live,
        "dead": dead,
        "other": other,
        "host_stopped": HOST_STOPPED,
        "head_sha": head_sha,
        "opened": opened,
        "listing_count": len(listing),
        "opencl_substring_count": len(opencl_listing),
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
        "continuum_search_rerun": False,
    }
    write_text(CACHE / "meta" / "summary.json", json.dumps(summary, indent=2) + "\n")
    write_text(CACHE / "meta" / "fetch-log.jsonl", "".join(json.dumps(x) + "\n" for x in LOG))
    write_text(CACHE / "meta" / "fetch-end.txt", utc_now() + "\n")
    print(json.dumps({
        "live": live,
        "dead": dead,
        "other": other,
        "host_stopped": HOST_STOPPED,
        "head_sha": head_sha,
        "opened_counts": {k: len(v.get("files") or []) for k, v in opened.items()},
        "impl_candidates": {k: (v.get("tree") or {}).get("impl_candidates") for k, v in opened.items()},
        "unopened_impl": {k: v.get("unopened_impl") for k, v in opened.items()},
        "blob_count": {k: (v.get("tree") or {}).get("blob_count") for k, v in opened.items()},
    }, indent=2))


if __name__ == "__main__":
    main()
