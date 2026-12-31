#!/usr/bin/env python3
"""Fetch remaining fork README.md bodies. Stdlib only. UA grok-desk-research/1.0."""
from __future__ import annotations

import csv
import hashlib
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAW = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-remain-186-20261231")
UA = "grok-desk-research/1.0"
SLEEP_OK = 0.35
MAX_403_RETRIES = 6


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
        with urllib.request.urlopen(req, timeout=45) as resp:
            body = resp.read()
            hdr = "".join(f"{k}: {v}\n" for k, v in resp.headers.items())
            return str(resp.status), hdr, body, ""
    except urllib.error.HTTPError as e:
        body = e.read() if e.fp else b""
        hdr = "".join(f"{k}: {v}\n" for k, v in (e.headers.items() if e.headers else []))
        return str(e.code), hdr, body, f"HTTPError {e.code}: {e.reason}"
    except Exception as e:
        return "000", "", b"", f"{type(e).__name__}: {e}"


def fetch_with_403_backoff(url: str, accept: str | None = None) -> tuple[str, str, bytes, str, int]:
    retries = 0
    delay = 8.0
    while True:
        status, hdr, body, err = fetch(url, accept=accept)
        if status != "403":
            return status, hdr, body, err, retries
        retries += 1
        if retries > MAX_403_RETRIES:
            return status, hdr, body, err, retries
        time.sleep(delay)
        delay = min(delay * 2, 90.0)


def main() -> None:
    names = []
    with (RAW / "names-186.tsv").open(encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            names.append(row["full_name"])
    assert len(names) == 186, len(names)

    start = utc_now()
    (RAW / "fetch-start.txt").write_text(start + "\n", encoding="utf-8")
    log_path = RAW / "fetch-log.tsv"
    with log_path.open("w", encoding="utf-8") as log:
        log.write("n\tutc\tfull_name\tmethod\thttp\tbytes\tmd5\tretries_403\turl\n")

        fetch_count = 0
        count_403 = 0
        count_404 = 0
        landed = 0

        for i, full_name in enumerate(names, 1):
            owner, repo = full_name.split("/", 1)
            raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md"
            stem = f"{slug(full_name)}-README"
            t = utc_now()
            status, hdr, body, err, retries = fetch_with_403_backoff(raw_url)
            fetch_count += 1 + retries
            method = "raw"
            used_url = raw_url

            # REST only if raw fails and the failure is not an unresolved 403.
            if status != "200" and status != "403":
                rest_url = f"https://api.github.com/repos/{owner}/{repo}/readme"
                r_status, r_hdr, r_body, r_err, r_retries = fetch_with_403_backoff(
                    rest_url, accept="application/vnd.github.raw"
                )
                fetch_count += 1 + r_retries
                save_quad(f"{stem}-rest", r_status, r_hdr, r_body, r_err)
                if r_status == "200":
                    status, hdr, body, err = r_status, r_hdr, r_body, r_err
                    method = "rest-after-raw-fail"
                    used_url = rest_url
                    retries = r_retries
                elif r_status == "403":
                    # Keep raw outcome unless REST is the only recorded 403 after raw 404.
                    method = "raw-fail-then-rest-403"
                    count_403 += 1
                else:
                    method = f"raw-{status}-rest-{r_status}"

            if status == "403":
                count_403 += 1
            if status == "404":
                count_404 += 1
            if status == "200":
                landed += 1

            save_quad(stem, status, hdr, body, err)
            md5 = hashlib.md5(body).hexdigest() if body else ""
            log.write(
                f"{i}\t{t}\t{full_name}\t{method}\t{status}\t{len(body)}\t{md5}\t{retries}\t{used_url}\n"
            )
            log.flush()
            print(f"{i:03d} {status} {len(body):5d} {method} {full_name}", flush=True)
            time.sleep(SLEEP_OK)

        # Buckmaster lean/README.md if not already in this lane raw dirs.
        tb_url = "https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/HEAD/lean/README.md"
        t = utc_now()
        status, hdr, body, err, retries = fetch_with_403_backoff(tb_url)
        fetch_count += 1 + retries
        save_quad("buckmaster-lean-README", status, hdr, body, err)
        if status == "403":
            count_403 += 1
        if status == "404":
            count_404 += 1
        md5 = hashlib.md5(body).hexdigest() if body else ""
        log.write(
            f"tb\t{t}\ttristanbuckmaster/navier-stokes\traw\t{status}\t{len(body)}\t{md5}\t{retries}\t{tb_url}\n"
        )
        print(f"tb  {status} {len(body):5d} raw tristanbuckmaster/navier-stokes lean/README.md", flush=True)

    end = utc_now()
    summary = {
        "fetch_start_utc": start,
        "fetch_end_utc": end,
        "fetch_count": fetch_count,
        "http_403": count_403,
        "http_404": count_404,
        "readme_200": landed,
        "names": 186,
    }
    (RAW / "fetch-end.txt").write_text(end + "\n", encoding="utf-8")
    (RAW / "fetch-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
