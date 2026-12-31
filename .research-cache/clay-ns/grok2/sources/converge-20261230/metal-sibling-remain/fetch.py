#!/usr/bin/env python3
"""Paced live fetch for metal-sibling remain audit. No clone."""
from __future__ import annotations

import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

CACHE = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/metal-sibling-remain"
)
UA = "grok-desk-research/1.0"
PACE = 0.55
MAX_RETRIES = 10

LIVE = [
    "gpu-ternary-engine",
    "lau-symplectic-geometry",
    "symplectic-geometry",
    "ternary-hamiltonian",
    "splat-room",
    "quilt-gpu-lab",
    "quilt-gpu-lab-witness",
    "gpu-kernels",
    "gpu-accelerator",
    "async-gpu-dispatch",
    "constraint-gpu-kernels",
    "metal-profile",
    "metal-sentinel",
    "flux-isa-thor",
    "bc-thor",
    "context-lattice",
    "lau-symplectic-agent",
    "lau-symplectic-topology",
    "symplectic-opt",
    "symplectic-opt-rs",
    "gpu-experiments",
    "plato-gpu",
    "flux-gpu",
    "flux-vm-gpu",
]

DEAD = [
    "navier-stokes",
    "lattice-boltzmann-rs",
    "lbm",
    "d3q19",
    "d3q27",
    "ternary-q32",
    "gpu-nbody",
    "nbody-cuda",
    "leapfrog-integrator",
    "yoshida-integrator",
    "ising-model",
    "potts-model",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def token() -> str:
    out = subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    return out


TOK = token()


def pace() -> None:
    time.sleep(PACE)


def curl_fetch(url: str, dest: Path, extra_headers: list[str] | None = None) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    status_path = dest.with_name(dest.name + ".status")
    url_path = dest.with_name(dest.name + ".url")
    headers_path = dest.with_name(dest.name + ".headers")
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
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True)
            code_s = (proc.stdout or "").strip()
            last_status = int(code_s) if code_s.isdigit() else 0
            if proc.returncode != 0 and last_status == 0:
                last_status = 0
                dest.write_text(proc.stderr or "")
        except Exception as exc:
            last_status = 0
            dest.write_text(str(exc))
        status_path.write_text(f"{last_status}\n{utc_now()}\nattempt={attempt}\n")
        if last_status == 403:
            wait = min(30, 4 * attempt)
            time.sleep(wait)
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


def log_status(rows: list[str], name: str, kind: str, path: str, status: int, nbytes: int) -> None:
    rows.append(f"{utc_now()}\t{name}\t{kind}\t{path}\t{status}\t{nbytes}")


def nbytes(path: Path) -> int:
    try:
        return path.stat().st_size
    except FileNotFoundError:
        return 0


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    rows: list[str] = ["utc\tname\tkind\tpath\tstatus\tbytes"]
    summary: dict = {"live": {}, "dead": {}, "started": utc_now()}

    for name in DEAD:
        dest = CACHE / "dead" / f"{name}.repo.json"
        url = f"https://api.github.com/repos/SuperInstance/{name}"
        status = curl_fetch(url, dest, api_headers())
        log_status(rows, name, "dead-repo", url, status, nbytes(dest))
        summary["dead"][name] = {"status": status, "url": url}

    for name in LIVE:
        rec: dict = {"fetches": []}
        repo_dest = CACHE / name / "repo.json"
        repo_url = f"https://api.github.com/repos/SuperInstance/{name}"
        repo_status = curl_fetch(repo_url, repo_dest, api_headers())
        log_status(rows, name, "repo", repo_url, repo_status, nbytes(repo_dest))
        rec["repo_status"] = repo_status
        default_branch = "main"
        if repo_status == 200:
            try:
                meta = json.loads(repo_dest.read_text())
                default_branch = meta.get("default_branch") or "main"
                rec["default_branch"] = default_branch
                rec["language"] = meta.get("language")
                rec["pushed_at"] = meta.get("pushed_at")
                rec["description"] = meta.get("description")
                rec["size"] = meta.get("size")
            except Exception as exc:
                rec["repo_parse_error"] = str(exc)
        rec["fetches"].append({"kind": "repo", "status": repo_status})

        tree_dest = CACHE / name / "tree.json"
        tree_url = (
            f"https://api.github.com/repos/SuperInstance/{name}/git/trees/"
            f"{default_branch}?recursive=1"
        )
        tree_status = curl_fetch(tree_url, tree_dest, api_headers())
        log_status(rows, name, "tree", tree_url, tree_status, nbytes(tree_dest))
        rec["tree_status"] = tree_status
        rec["fetches"].append({"kind": "tree", "status": tree_status})

        paths: list[str] = []
        truncated = False
        if tree_status == 200:
            try:
                tree = json.loads(tree_dest.read_text())
                truncated = bool(tree.get("truncated"))
                for ent in tree.get("tree") or []:
                    if ent.get("type") == "blob":
                        paths.append(ent.get("path") or "")
            except Exception as exc:
                rec["tree_parse_error"] = str(exc)
        rec["truncated"] = truncated
        rec["blob_count"] = len(paths)
        (CACHE / name / "tree.blobs.txt").write_text("\n".join(paths) + ("\n" if paths else ""))

        wanted: list[str] = []
        # README variants
        readme_cands = [
            p
            for p in paths
            if p.lower() in {"readme.md", "readme", "readme.txt"}
            or p.lower().endswith("/readme.md")
        ]
        if not readme_cands:
            readme_cands = ["README.md"]
        # Prefer root README
        root_readmes = [p for p in readme_cands if "/" not in p]
        wanted.extend(root_readmes or readme_cands[:1])

        for manifest in ("Cargo.toml", "pyproject.toml", "package.json", "setup.py"):
            if manifest in paths or not paths:
                wanted.append(manifest)

        for p in paths:
            low = p.lower()
            if low.startswith("src/") and low.endswith(".rs"):
                wanted.append(p)
            elif low.endswith(".cu") or low.endswith(".cuh"):
                wanted.append(p)
            elif low.endswith(".py"):
                wanted.append(p)

        # If no rs/cu/py implementing source, take other source named by the tree.
        impl = [
            p
            for p in paths
            if p.lower().endswith(
                (".rs", ".cu", ".cuh", ".py", ".ts", ".js", ".mjs", ".c", ".cpp", ".h", ".wgsl")
            )
            and not p.lower().endswith(".d.ts")
        ]
        has_named = any(
            (p.lower().startswith("src/") and p.lower().endswith(".rs"))
            or p.lower().endswith(".cu")
            or p.lower().endswith(".cuh")
            or p.lower().endswith(".py")
            for p in paths
        )
        rec["has_named_rs_cu_py"] = has_named
        if not has_named:
            for p in impl:
                wanted.append(p)
            # also fetch a few top-level docs that describe the artifact
            for p in paths:
                if "/" not in p and p.lower().endswith((".md", ".txt")) and p not in wanted:
                    if p.lower() not in {"license", "license.md"}:
                        wanted.append(p)

        # de-dupe preserve order
        seen = set()
        ordered = []
        for p in wanted:
            if p and p not in seen:
                seen.add(p)
                ordered.append(p)
        rec["wanted"] = ordered

        for p in ordered:
            raw_url = f"https://raw.githubusercontent.com/SuperInstance/{name}/{default_branch}/{p}"
            safe = p.replace("/", "__")
            dest = CACHE / name / safe
            status = curl_fetch(raw_url, dest)
            log_status(rows, name, "raw", p, status, nbytes(dest))
            rec["fetches"].append({"kind": "raw", "path": p, "status": status, "bytes": nbytes(dest)})
            # If README 404 on default branch, try master once
            if status == 404 and p.lower().startswith("readme") and default_branch != "master":
                raw_url2 = f"https://raw.githubusercontent.com/SuperInstance/{name}/master/{p}"
                dest2 = CACHE / name / f"{safe}.master"
                status2 = curl_fetch(raw_url2, dest2)
                log_status(rows, name, "raw-master", p, status2, nbytes(dest2))
                rec["fetches"].append(
                    {"kind": "raw-master", "path": p, "status": status2, "bytes": nbytes(dest2)}
                )

        summary["live"][name] = rec
        (CACHE / "status.tsv").write_text("\n".join(rows) + "\n")
        (CACHE / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    summary["ended"] = utc_now()
    (CACHE / "status.tsv").write_text("\n".join(rows) + "\n")
    (CACHE / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (CACHE / "fetch-end.txt").write_text(summary["ended"] + "\n")
    print(json.dumps({"ended": summary["ended"], "live": len(LIVE), "dead": len(DEAD)}))


if __name__ == "__main__":
    main()
