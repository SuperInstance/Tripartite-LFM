#!/usr/bin/env python3
"""Live-refresh public rerun handles. Save every fetch. No overwrite of prior caches."""
from __future__ import annotations

import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

RAW = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-handles-refresh-20261231")
UA = "grok-desk-research/1.0"
SLEEP_GH = 1.2

LOG = RAW / "fetch-log.tsv"
if not LOG.exists():
    LOG.write_text("name\tutc\thttp\tbytes\ttool_exit\turl\n", encoding="utf-8")


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def save_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def parse_http_from_headers(headers: str) -> str:
    for line in headers.splitlines():
        if line.upper().startswith("HTTP/"):
            parts = line.split()
            if len(parts) >= 2 and parts[1].isdigit():
                return parts[1]
    return "000"


def split_gh_include(combined: str) -> tuple[str, str]:
    # gh api --include writes headers then a blank line then body.
    if "\r\n\r\n" in combined:
        headers, body = combined.split("\r\n\r\n", 1)
        return headers + "\r\n", body
    if "\n\n" in combined:
        headers, body = combined.split("\n\n", 1)
        return headers + "\n", body
    return combined, ""


def fetch_gh(name: str, endpoint: str, accept: str | None = None) -> dict:
    url = f"https://api.github.com/{endpoint}"
    save_text(RAW / f"{name}.url", url + "\n")
    cmd = [
        "gh",
        "api",
        "--include",
        "-H",
        f"User-Agent: {UA}",
        "-H",
        "X-GitHub-Api-Version: 2022-11-28",
    ]
    if accept:
        cmd.extend(["-H", f"Accept: {accept}"])
    cmd.append(endpoint)
    utc = utc_now()
    proc = subprocess.run(cmd, capture_output=True)
    combined = proc.stdout.decode("utf-8", errors="replace")
    err = proc.stderr.decode("utf-8", errors="replace")
    headers, body = split_gh_include(combined)
    http = parse_http_from_headers(headers)
    if http == "000" and combined.strip().startswith("{"):
        # Some gh versions print only the JSON body on error.
        headers = ""
        body = combined
        try:
            parsed = json.loads(body)
            if isinstance(parsed, dict) and str(parsed.get("status", "")).isdigit():
                http = str(parsed["status"])
        except json.JSONDecodeError:
            pass
    (RAW / f"{name}.headers").write_text(headers, encoding="utf-8")
    (RAW / f"{name}.body").write_bytes(body.encode("utf-8"))
    save_text(RAW / f"{name}.err", err)
    save_text(RAW / f"{name}.status", http + "\n")
    save_text(RAW / f"{name}.gh_exit", str(proc.returncode) + "\n")
    save_text(RAW / f"{name}.utc", utc + "\n")
    save_text(RAW / f"{name}.combined", combined)
    nbytes = len(body.encode("utf-8"))
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(f"{name}\t{utc}\t{http}\t{nbytes}\t{proc.returncode}\t{url}\n")
    print(f"{utc} {name} HTTP {http} bytes {nbytes} gh_exit {proc.returncode}", flush=True)
    return {"name": name, "utc": utc, "http": http, "bytes": nbytes, "url": url, "exit": proc.returncode}


def fetch_curl(name: str, url: str, timeout: int = 60) -> dict:
    save_text(RAW / f"{name}.url", url + "\n")
    headers_path = RAW / f"{name}.headers"
    body_path = RAW / f"{name}.body"
    err_path = RAW / f"{name}.err"
    utc = utc_now()
    cmd = [
        "curl",
        "-sS",
        "-L",
        "--max-time",
        str(timeout),
        "-A",
        UA,
        "-D",
        str(headers_path),
        "-o",
        str(body_path),
        "-w",
        "%{http_code}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True)
    http = proc.stdout.decode("utf-8", errors="replace").strip() or "000"
    if not http.isdigit():
        http = "000"
    err = proc.stderr.decode("utf-8", errors="replace")
    save_text(err_path, err)
    save_text(RAW / f"{name}.status", http + "\n")
    save_text(RAW / f"{name}.curl_exit", str(proc.returncode) + "\n")
    save_text(RAW / f"{name}.utc", utc + "\n")
    if not headers_path.exists():
        headers_path.write_text("", encoding="utf-8")
    if not body_path.exists():
        body_path.write_bytes(b"")
    nbytes = body_path.stat().st_size
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(f"{name}\t{utc}\t{http}\t{nbytes}\t{proc.returncode}\t{url}\n")
    print(f"{utc} {name} HTTP {http} bytes {nbytes} curl_exit {proc.returncode}", flush=True)
    return {"name": name, "utc": utc, "http": http, "bytes": nbytes, "url": url, "exit": proc.returncode}


def main() -> None:
    os.chdir(RAW)
    gh_calls = [
        ("openai-repo-api", "repos/openai/NavierStokesAndEuler", None),
        ("buckmaster-repo-api", "repos/tristanbuckmaster/navier-stokes", None),
        ("buckmaster-readme", "repos/tristanbuckmaster/navier-stokes/readme", "application/vnd.github.raw"),
        ("papexlabs-checks-api", "repos/papexlabs/checks", None),
        ("rayman813-rebuild-api", "repos/rayman813/navierstokes-lean-independent-rebuild", None),
        ("sunnyspot-audit-api", "repos/sunnyspot114514/NavierStokesAndEuler-audit", None),
        ("shoal-navier-stokes-api", "repos/shoal/navier-stokes", None),
        ("bigospeedrun-verifier-api", "repos/bigospeedrun/verifier", None),
        ("bigospeedrun-readme", "repos/bigospeedrun/verifier/readme", "application/vnd.github.raw"),
        ("bigospeedrun-targets-md", "repos/bigospeedrun/verifier/contents/docs/targets.md", "application/vnd.github.raw"),
    ]
    first = True
    for name, endpoint, accept in gh_calls:
        if not first:
            time.sleep(SLEEP_GH)
        first = False
        fetch_gh(name, endpoint, accept)

    # Clay problem page. URL named in prior grok3 cache.
    fetch_curl(
        "clay-ns-problem",
        "https://www.claymath.org/millennium/navier-stokes-equation/",
        timeout=60,
    )

    # Kernel Arena pages whose exact URLs are named in prior grok3 notes.
    arena = [
        ("arena-archived-test", "https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/"),
        ("arena-current-test", "https://arena.lean-lang.org/test/navier-stokes-euler/"),
        ("arena-archived-official", "https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/"),
        ("arena-current-official", "https://arena.lean-lang.org/run/official/navier-stokes-euler/"),
    ]
    for name, url in arena:
        fetch_curl(name, url, timeout=60)

    save_text(RAW / "fetch-end.txt", utc_now() + "\n")
    print("FETCH_DONE", flush=True)


if __name__ == "__main__":
    main()
