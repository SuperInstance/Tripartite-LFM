#!/usr/bin/env python3
"""Bounded fork tree + pin sample. Stdlib only. UA grok-desk-research/1.0.
HTTP 403 stops that host. 403 is not treated as 404.
"""
from __future__ import annotations

import csv
import hashlib
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAW = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231")
UA = "grok-desk-research/1.0"
SLEEP_RAW = 0.30
SLEEP_API = 0.80

RENAMED = [
    "KETI-Andy/NS-exp",
    "Millennialinformaticist/NavierStokesAndEuler-tracktrend",
    "andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler",
    "cos4comp/nse2",
    "joshjvmes/NavierStokesAndEuler-openai",
    "swxrob/fork_navierstokesandeuler",
    "v5ph/navier-study",
]
FIRST8 = [
    "5ky9uy/NavierStokesAndEuler",
    "AMChristian/navierstokesandeuler",
    "AdvancedAI-NL/NavierStokesAndEuler",
    "Allan70/NavierStokesAndEuler",
    "Appeon-a-Lew/NavierStokesAndEuler",
    "Bibars-Amangeldy/NavierStokesAndEuler",
    "BochaoKong/NavierStokesAndEuler",
    "Bohr-niels/NavierStokesAndEuler",
]
SAMPLE = RENAMED + FIRST8

RAW_FILES = [
    ("formalization.yaml", "formalization-yaml"),
    ("ComparatorChallenges/NavierStokes.json", "comparator-navierstokes-json"),
    ("lean-toolchain", "lean-toolchain"),
    ("lakefile.toml", "lakefile-toml"),
    ("lake-manifest.json", "lake-manifest"),
]


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(full_name: str) -> str:
    return full_name.replace("/", "_")


def save_quad(stem: str, status: str, headers: str, body: bytes, err: str) -> None:
    (RAW / f"{stem}.status").write_text(status + "\n", encoding="utf-8")
    (RAW / f"{stem}.headers").write_text(headers, encoding="utf-8")
    (RAW / f"{stem}.body").write_bytes(body)
    (RAW / f"{stem}.err").write_text(err, encoding="utf-8")


def fetch(url: str, accept: str | None = None) -> tuple[str, str, bytes, str]:
    headers = {"User-Agent": UA}
    if accept:
        headers["Accept"] = accept
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            body = resp.read()
            hdr = "".join(f"{k}: {v}\n" for k, v in resp.headers.items())
            return str(resp.status), hdr, body, ""
    except urllib.error.HTTPError as e:
        body = e.read() if e.fp else b""
        hdr = "".join(f"{k}: {v}\n" for k, v in (e.headers.items() if e.headers else []))
        return str(e.code), hdr, body, f"HTTPError {e.code}: {e.reason}"
    except Exception as e:
        return "000", "", b"", f"{type(e).__name__}: {e}"


def md5_hex(body: bytes) -> str:
    return hashlib.md5(body).hexdigest() if body else ""


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    start = utc_now()
    (RAW / "fetch-start.txt").write_text(start + "\n", encoding="utf-8")
    (RAW / "sample-names.txt").write_text("\n".join(SAMPLE) + "\n", encoding="utf-8")

    host_stopped = {"api.github.com": False, "raw.githubusercontent.com": False}
    counts = {"403": 0, "404": 0, "200": 0, "other": 0, "skipped_host_stop": 0}
    trees_fetched = 0
    log_path = RAW / "fetch-log.tsv"
    n = 0

    with log_path.open("w", encoding="utf-8") as log:
        log.write("n\tutc\tfull_name\tkind\thost\thttp\tbytes\tmd5\turl\tstem\tnote\n")

        # Trees first: GitHub API quota is the scarce resource.
        for full_name in SAMPLE:
            owner, repo = full_name.split("/", 1)
            url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/main?recursive=1"
            stem = f"{slug(full_name)}-tree-recursive"
            host = "api.github.com"
            n += 1
            utc = utc_now()
            if host_stopped[host]:
                save_quad(stem, "skipped", "", b"", "host stopped after HTTP 403")
                counts["skipped_host_stop"] += 1
                log.write(f"{n}\t{utc}\t{full_name}\ttree\t{host}\tskipped\t0\t\t{url}\t{stem}\thost_stopped_after_403\n")
                log.flush()
                continue
            status, hdr, body, err = fetch(url, accept="application/vnd.github+json")
            save_quad(stem, status, hdr, body, err)
            if status == "403":
                counts["403"] += 1
                host_stopped[host] = True
                note = "403_stop_host"
            elif status == "404":
                counts["404"] += 1
                note = "404"
            elif status == "200":
                counts["200"] += 1
                trees_fetched += 1
                note = "ok"
            else:
                counts["other"] += 1
                note = "other"
            log.write(f"{n}\t{utc}\t{full_name}\ttree\t{host}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\n")
            log.flush()
            time.sleep(SLEEP_API)

        for full_name in SAMPLE:
            owner, repo = full_name.split("/", 1)
            for path, kind in RAW_FILES:
                url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{path}"
                stem = f"{slug(full_name)}-{kind}"
                host = "raw.githubusercontent.com"
                n += 1
                utc = utc_now()
                if host_stopped[host]:
                    save_quad(stem, "skipped", "", b"", "host stopped after HTTP 403")
                    counts["skipped_host_stop"] += 1
                    log.write(f"{n}\t{utc}\t{full_name}\t{kind}\t{host}\tskipped\t0\t\t{url}\t{stem}\thost_stopped_after_403\n")
                    log.flush()
                    continue
                status, hdr, body, err = fetch(url)
                save_quad(stem, status, hdr, body, err)
                if status == "403":
                    counts["403"] += 1
                    host_stopped[host] = True
                    note = "403_stop_host"
                elif status == "404":
                    counts["404"] += 1
                    note = "404"
                elif status == "200":
                    counts["200"] += 1
                    note = "ok"
                else:
                    counts["other"] += 1
                    note = "other"
                log.write(f"{n}\t{utc}\t{full_name}\t{kind}\t{host}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\n")
                log.flush()
                time.sleep(SLEEP_RAW)

    end = utc_now()
    summary = {
        "start": start,
        "end": end,
        "sample": SAMPLE,
        "fetches": n,
        "trees_fetched_http_200": trees_fetched,
        "http_403": counts["403"],
        "http_404": counts["404"],
        "http_200": counts["200"],
        "other": counts["other"],
        "skipped_host_stop": counts["skipped_host_stop"],
        "host_stopped": host_stopped,
    }
    (RAW / "fetch-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RAW / "fetch-window.txt").write_text(
        f"start={start}\nend={end}\nfetches={n}\ntrees_http_200={trees_fetched}\n"
        f"http_403={counts['403']}\nhttp_404={counts['404']}\nhttp_200={counts['200']}\n"
        f"other={counts['other']}\nskipped_host_stop={counts['skipped_host_stop']}\n"
        f"api_stopped={host_stopped['api.github.com']}\nraw_stopped={host_stopped['raw.githubusercontent.com']}\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
