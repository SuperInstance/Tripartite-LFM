#!/usr/bin/env python3
"""Paced live fetch for fluid-estate remain audit. No clone. No git."""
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
PACE = 0.55
MAX_RETRIES = 8

# Unread candidate names only. Closed census names are not repeated:
# cfd-rs, lattice-boltzmann, navier-stokes, lbm, lattice-boltzmann-rs,
# lattice-boltzmann-3d, gpu-fluid, lau-gpu-fluid, fluid-sim, lau-fluid-dynamics.
CANDIDATES = [
    "cfd",
    "fluid",
    "fluids",
    "navier",
    "stokes",
    "lbm-rs",
    "sph",
    "sph-rs",
    "shallow-water",
    "vorticity",
    "turbulence",
    "rans",
    "les",
    "openfoam",
    "openfoam-rs",
    "icoFoam",
    "simpleFoam",
    "pisoFoam",
    "GeoFlood",
]

# Narrow single-token searches (0 AND/OR/NOT operators) to find unread
# SuperInstance fluid / CFD / NS-adjacent names not in the candidate list.
SEARCHES = [
    "user:SuperInstance cfd",
    "user:SuperInstance sph",
    "user:SuperInstance lbm",
    "user:SuperInstance openfoam",
    "user:SuperInstance turbulence",
    "user:SuperInstance shallow",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def token() -> str:
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()


TOK = token()


def pace() -> None:
    time.sleep(PACE)


def nbytes(path: Path) -> int:
    try:
        return path.stat().st_size
    except FileNotFoundError:
        return 0


def curl_fetch(url: str, dest: Path, extra_headers: list[str] | None = None) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    status_path = dest.with_name(dest.name + ".status")
    url_path = dest.with_name(dest.name + ".url")
    headers_path = dest.with_name(dest.name + ".headers")
    err_path = dest.with_name(dest.name + ".err")
    url_path.write_text(url + "\n")
    attempt = 0
    last_status = 0
    while attempt < MAX_RETRIES:
        attempt += 1
        pace()
        cmd = [
            "curl",
            "-sS",
            "-L",
            "--max-time",
            "60",
            "-A",
            UA,
        ]
        if extra_headers:
            for h in extra_headers:
                cmd.extend(["-H", h])
        cmd.extend(
            [
                "-D",
                str(headers_path),
                "-o",
                str(dest),
                "-w",
                "%{http_code}",
                url,
            ]
        )
        proc = subprocess.run(cmd, capture_output=True, text=True)
        err_path.write_text(proc.stderr or "")
        code_s = (proc.stdout or "").strip()
        last_status = int(code_s) if code_s.isdigit() else 0
        if proc.returncode != 0 and last_status == 0:
            dest.write_bytes((proc.stderr or "").encode())
        status_path.write_text(f"{last_status}\n{utc_now()}\nattempt={attempt}\n")
        if last_status == 403:
            time.sleep(min(30, 4 * attempt))
            continue
        if last_status == 0:
            time.sleep(min(20, 3 * attempt))
            continue
        return last_status
    return last_status


def api_headers() -> list[str]:
    return [
        "Accept: application/vnd.github+json",
        f"Authorization: Bearer {TOK}",
        "X-GitHub-Api-Version: 2022-11-28",
    ]


def log_row(rows: list[str], name: str, kind: str, path: str, status: int, n: int) -> None:
    rows.append(f"{utc_now()}\t{name}\t{kind}\t{path}\t{status}\t{n}")


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    rows: list[str] = ["utc\tname\tkind\tpath\tstatus\tbytes"]
    summary: dict = {"started": utc_now(), "lookups": {}, "searches": {}}

    for name in CANDIDATES:
        dest = CACHE / "lookups" / f"{name}.repo.json"
        url = f"https://api.github.com/repos/SuperInstance/{name}"
        status = curl_fetch(url, dest, api_headers())
        log_row(rows, name, "repo", url, status, nbytes(dest))
        rec = {"status": status, "bytes": nbytes(dest)}
        if status == 200:
            try:
                body = json.loads(dest.read_text())
                rec.update(
                    {
                        "full_name": body.get("full_name"),
                        "default_branch": body.get("default_branch"),
                        "language": body.get("language"),
                        "fork": body.get("fork"),
                        "pushed_at": body.get("pushed_at"),
                        "description": body.get("description"),
                        "size": body.get("size"),
                    }
                )
            except Exception as exc:
                rec["parse_error"] = str(exc)
        summary["lookups"][name] = rec
        print(f"LOOKUP {name} {status}", flush=True)

    for q in SEARCHES:
        slug = q.replace(":", "_").replace(" ", "_")
        dest = CACHE / "search" / f"{slug}.json"
        url = "https://api.github.com/search/repositories?q=" + q.replace(" ", "+") + "&per_page=20"
        status = curl_fetch(url, dest, api_headers())
        log_row(rows, slug, "search", url, status, nbytes(dest))
        rec = {"status": status, "q": q, "bytes": nbytes(dest)}
        if status == 200:
            try:
                body = json.loads(dest.read_text())
                rec["total_count"] = body.get("total_count")
                rec["incomplete_results"] = body.get("incomplete_results")
                rec["names"] = [it.get("full_name") for it in body.get("items") or []]
            except Exception as exc:
                rec["parse_error"] = str(exc)
        summary["searches"][q] = rec
        print(f"SEARCH {q} {status} {rec.get('total_count')}", flush=True)

    summary["ended"] = utc_now()
    (CACHE / "lookup-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (CACHE / "status.tsv").write_text("\n".join(rows) + "\n")
    print("DONE lookups", summary["ended"], flush=True)


if __name__ == "__main__":
    main()
