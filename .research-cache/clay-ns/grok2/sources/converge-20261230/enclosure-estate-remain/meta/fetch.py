#!/usr/bin/env python3
"""Fetch enclosure-family remain bodies. No clone. No git. Archive, never delete."""
from __future__ import annotations

import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

CACHE = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/"
    "sources/converge-20261230/enclosure-estate-remain"
)
UA = "grok-desk-research/1.0"
REPOS = [
    "interval-core",
    "honest-core",
    "exact-units",
    "continued-fractions",
    "deterministic-transcendental",
    "e-process",
    "e-fixed",
]
HOST_STOP = {
    "api.github.com": False,
    "raw.githubusercontent.com": False,
    "crates.io": False,
}
LOG = CACHE / "meta" / "fetch-log.jsonl"


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(rec: dict) -> None:
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=True) + "\n")


def save_sidecars(stem: Path, status: str, headers: str, body: bytes, err: str, url: str) -> None:
    stem.parent.mkdir(parents=True, exist_ok=True)
    (stem.parent / (stem.name + ".status")).write_text(status + "\n", encoding="utf-8")
    (stem.parent / (stem.name + ".headers")).write_text(headers, encoding="utf-8")
    (stem.parent / (stem.name + ".body")).write_bytes(body)
    (stem.parent / (stem.name + ".err")).write_text(err, encoding="utf-8")
    (stem.parent / (stem.name + ".url")).write_text(url + "\n", encoding="utf-8")


def parse_http_include(raw: bytes) -> tuple[str, str, bytes]:
    text = raw.decode("utf-8", errors="replace")
    parts = text.split("\r\n\r\n")
    if len(parts) == 1:
        parts = text.split("\n\n")
    if len(parts) < 2:
        return "000", text, b""
    header_block = parts[-2]
    sep = b"\r\n\r\n" if b"\r\n\r\n" in raw else b"\n\n"
    chunks = raw.split(sep)
    body = chunks[-1] if len(chunks) >= 2 else b""
    status = "000"
    for line in header_block.splitlines():
        if line.upper().startswith("HTTP/"):
            bits = line.split()
            if len(bits) >= 2 and bits[1].isdigit():
                status = bits[1]
    return status, header_block + "\n", body


def host_of(url: str) -> str:
    if "api.github.com" in url:
        return "api.github.com"
    if "raw.githubusercontent.com" in url:
        return "raw.githubusercontent.com"
    if "crates.io" in url:
        return "crates.io"
    return "other"


def stop_if_403(status: str, url: str) -> None:
    if status == "403":
        HOST_STOP[host_of(url)] = True


def already_saved(stem: Path) -> bool:
    return (stem.parent / (stem.name + ".status")).exists() and (
        stem.parent / (stem.name + ".body")
    ).exists()


def fetch_gh(api_path: str, stem: Path, url: str) -> tuple[str, bytes]:
    if already_saved(stem):
        status = (stem.parent / (stem.name + ".status")).read_text(encoding="utf-8").strip()
        body = (stem.parent / (stem.name + ".body")).read_bytes()
        return status, body
    if HOST_STOP["api.github.com"]:
        save_sidecars(stem, "SKIP-HOST-STOP", "", b"", "api.github.com stopped after 403\n", url)
        log({"t": utc_now(), "url": url, "status": "SKIP-HOST-STOP", "bytes": 0, "err": "host-stop"})
        return "SKIP-HOST-STOP", b""
    cmd = [
        "gh",
        "api",
        "-i",
        "-H",
        f"User-Agent: {UA}",
        "-H",
        "Accept: application/vnd.github+json",
        api_path,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, timeout=60)
        raw = proc.stdout
        err = proc.stderr.decode("utf-8", errors="replace")
        status, headers, body = parse_http_include(raw)
        if status == "000" and proc.returncode != 0:
            if raw and not raw.lstrip().startswith(b"HTTP/"):
                body = raw
                headers = ""
            for token in err.replace(":", " ").split():
                if token.isdigit() and len(token) == 3:
                    status = token
                    break
        save_sidecars(stem, status, headers, body, err, url)
        log({"t": utc_now(), "url": url, "status": status, "bytes": len(body), "err": err or None, "rc": proc.returncode})
        stop_if_403(status, url)
        return status, body
    except Exception as exc:
        save_sidecars(stem, "000", "", b"", str(exc) + "\n", url)
        log({"t": utc_now(), "url": url, "status": "000", "bytes": 0, "err": str(exc)})
        return "000", b""


def fetch_curl(url: str, stem: Path, host: str) -> tuple[str, bytes]:
    if already_saved(stem):
        status = (stem.parent / (stem.name + ".status")).read_text(encoding="utf-8").strip()
        body = (stem.parent / (stem.name + ".body")).read_bytes()
        return status, body
    if HOST_STOP.get(host):
        save_sidecars(stem, "SKIP-HOST-STOP", "", b"", f"{host} stopped after 403\n", url)
        log({"t": utc_now(), "url": url, "status": "SKIP-HOST-STOP", "bytes": 0, "err": "host-stop"})
        return "SKIP-HOST-STOP", b""
    hdr_tmp = stem.parent / (stem.name + ".headers.tmp")
    body_tmp = stem.parent / (stem.name + ".body.tmp")
    stem.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "curl",
        "-sS",
        "-L",
        "--max-redirs",
        "5",
        "-D",
        str(hdr_tmp),
        "-o",
        str(body_tmp),
        "-w",
        "%{http_code}",
        "-A",
        UA,
        "-H",
        f"User-Agent: {UA}",
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, timeout=60)
        status = proc.stdout.decode("utf-8", errors="replace").strip() or "000"
        if not status.isdigit():
            status = "000"
        headers = hdr_tmp.read_text(encoding="utf-8", errors="replace") if hdr_tmp.exists() else ""
        body = body_tmp.read_bytes() if body_tmp.exists() else b""
        err = proc.stderr.decode("utf-8", errors="replace")
        save_sidecars(stem, status, headers, body, err, url)
        if hdr_tmp.exists():
            hdr_tmp.rename(stem.parent / (stem.name + ".headers.tmp-archived"))
        if body_tmp.exists():
            body_tmp.rename(stem.parent / (stem.name + ".body.tmp-archived"))
        log({"t": utc_now(), "url": url, "status": status, "bytes": len(body), "err": err or None, "rc": proc.returncode})
        stop_if_403(status, url)
        return status, body
    except Exception as exc:
        save_sidecars(stem, "000", "", b"", str(exc) + "\n", url)
        log({"t": utc_now(), "url": url, "status": "000", "bytes": 0, "err": str(exc)})
        return "000", b""


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / "meta").mkdir(parents=True, exist_ok=True)
    summary = {
        "started": utc_now(),
        "repos": {},
        "host_stopped": HOST_STOP,
        "opened": {},
    }

    for name in REPOS:
        rec = {"name": name}
        repo_url = f"https://api.github.com/repos/SuperInstance/{name}"
        status, body = fetch_gh(f"repos/SuperInstance/{name}", CACHE / "repos" / name, repo_url)
        rec["repo_status"] = status
        branch = None
        if status == "200":
            meta = json.loads(body.decode("utf-8"))
            branch = meta.get("default_branch")
            rec["default_branch"] = branch
            rec["language"] = meta.get("language")
            rec["description"] = meta.get("description")
            rec["pushed_at"] = meta.get("pushed_at")
            rec["fork"] = meta.get("fork")
            rec["archived"] = meta.get("archived")
            rec["size"] = meta.get("size")
            rec["stargazers_count"] = meta.get("stargazers_count")
            rec["full_name"] = meta.get("full_name")
            rec["html_url"] = meta.get("html_url")
        time.sleep(0.2)

        blobs = []
        if branch and status == "200" and not HOST_STOP["api.github.com"]:
            tree_url = f"https://api.github.com/repos/SuperInstance/{name}/git/trees/{quote(branch)}?recursive=1"
            tstatus, tbody = fetch_gh(
                f"repos/SuperInstance/{name}/git/trees/{quote(branch)}?recursive=1",
                CACHE / "trees" / name,
                tree_url,
            )
            rec["tree_status"] = tstatus
            if tstatus == "200":
                tree = json.loads(tbody.decode("utf-8"))
                blobs = [e["path"] for e in tree.get("tree", []) if e.get("type") == "blob"]
                rec["tree"] = {
                    "status": tstatus,
                    "branch": branch,
                    "url": tree_url,
                    "truncated": tree.get("truncated"),
                    "sha": tree.get("sha"),
                    "entry_count": len(tree.get("tree", [])),
                    "blob_count": len(blobs),
                    "has_readme": "README.md" in blobs,
                    "has_cargo": "Cargo.toml" in blobs,
                    "has_results": "RESULTS.md" in blobs,
                    "results_paths": [p for p in blobs if p.endswith("RESULTS.md") or p.endswith("RESULTS-L2.md") or "RESULTS" in p.rsplit("/", 1)[-1]],
                    "src_lib": "src/lib.rs" in blobs,
                }
        else:
            rec["tree_status"] = "SKIP"
        time.sleep(0.2)

        crates_url = f"https://crates.io/api/v1/crates/{name}"
        cstatus, cbody = fetch_curl(crates_url, CACHE / "crates" / name, "crates.io")
        rec["crates_status"] = cstatus
        if cstatus == "200":
            try:
                crate = json.loads(cbody.decode("utf-8"))
                rec["crates_max_version"] = (crate.get("crate") or {}).get("max_version")
                rec["crates_newest_version"] = (crate.get("crate") or {}).get("newest_version")
                rec["crates_name"] = (crate.get("crate") or {}).get("name")
                rec["crates_repository"] = (crate.get("crate") or {}).get("repository")
                rec["crates_description"] = (crate.get("crate") or {}).get("description")
                rec["crates_updated_at"] = (crate.get("crate") or {}).get("updated_at")
                versions = crate.get("versions") or []
                rec["crates_versions"] = [
                    {
                        "num": v.get("num"),
                        "yanked": v.get("yanked"),
                        "created_at": v.get("created_at"),
                        "updated_at": v.get("updated_at"),
                    }
                    for v in versions
                ]
            except Exception as exc:
                rec["crates_parse_err"] = str(exc)
        time.sleep(0.2)

        opened_files = []
        if branch and rec.get("tree_status") == "200" and not HOST_STOP["raw.githubusercontent.com"]:
            wanted = []
            for cand in ("README.md", "readme.md", "Readme.md"):
                if cand in blobs:
                    wanted.append(cand)
                    break
            if "Cargo.toml" in blobs:
                wanted.append("Cargo.toml")
            if "RESULTS.md" in blobs:
                wanted.append("RESULTS.md")
            rec["results_present"] = "RESULTS.md" in blobs
            rec["readme_present"] = any(c in blobs for c in ("README.md", "readme.md", "Readme.md"))
            rec["cargo_present"] = "Cargo.toml" in blobs
            for path in wanted:
                if HOST_STOP["raw.githubusercontent.com"]:
                    break
                raw_url = f"https://raw.githubusercontent.com/SuperInstance/{name}/{branch}/{path}"
                safe = path.replace("/", "__")
                rstatus, rbody = fetch_curl(raw_url, CACHE / "raw" / name / safe, "raw.githubusercontent.com")
                opened_files.append(
                    {
                        "path": path,
                        "status": rstatus,
                        "safe": safe,
                        "bytes": len(rbody),
                    }
                )
                time.sleep(0.15)
        else:
            rec["results_present"] = None
        summary["opened"][name] = opened_files
        summary["repos"][name] = rec

    summary["finished"] = utc_now()
    summary["host_stopped"] = HOST_STOP
    (CACHE / "meta" / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (CACHE / "meta" / "host-stop.json").write_text(json.dumps(HOST_STOP, indent=2) + "\n", encoding="utf-8")
    (CACHE / "fetch-end.txt").write_text(summary["finished"] + "\n", encoding="utf-8")
    (CACHE / "meta" / "fetch-end.txt").write_text(summary["finished"] + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "started": summary["started"],
                "finished": summary["finished"],
                "host_stopped": HOST_STOP,
                "repos": {
                    k: {
                        "repo": v.get("repo_status"),
                        "tree": v.get("tree_status"),
                        "crates": v.get("crates_status"),
                        "branch": v.get("default_branch"),
                        "crates_max": v.get("crates_max_version"),
                        "results_present": v.get("results_present"),
                        "opened": summary["opened"].get(k),
                    }
                    for k, v in summary["repos"].items()
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
