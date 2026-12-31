#!/usr/bin/env python3
"""Continue the bounded fork-tree sample. Stdlib only. UA grok-desk-research/1.0.
HTTP 403 is not 404. Status 0/000 is neither. On 403, wait for reset.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

RAW = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231")
ARCHIVE = Path("/home/proart/tmp-archive/lean-fork-trees-20261231-incomplete-20261231T0534Z")
UA = "grok-desk-research/1.0"
SLEEP = 1.2
MAX_TRIES = 4

TARGETS = [
    ("openai/NavierStokesAndEuler", "openai_NavierStokesAndEuler-tree-recursive", False),
    ("Millennialinformaticist/NavierStokesAndEuler-tracktrend", "Millennialinformaticist_NavierStokesAndEuler-tracktrend-tree-recursive", True),
    ("v5ph/navier-study", "v5ph_navier-study-tree-recursive", True),
    ("5ky9uy/NavierStokesAndEuler", "5ky9uy_NavierStokesAndEuler-tree-recursive", True),
]


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def md5_hex(body: bytes) -> str:
    return hashlib.md5(body).hexdigest() if body else ""


def header_value(headers: str, name: str) -> str:
    want = name.lower() + ":"
    for line in headers.splitlines():
        if line.lower().startswith(want):
            return line.split(":", 1)[1].strip()
    return ""


def archive_quad(stem: str) -> list[str]:
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    moved = []
    for ext in (".status", ".headers", ".body", ".err"):
        src = RAW / f"{stem}{ext}"
        if src.exists():
            dst = ARCHIVE / f"{stem}{ext}"
            if dst.exists():
                dst = ARCHIVE / f"{stem}{ext}.{utc_now().replace(':', '')}"
            shutil.move(str(src), str(dst))
            moved.append(str(dst))
    return moved


def curl_fetch(url: str, stem: str, attempt: int) -> tuple[str, str, bytes, str]:
    hdr_path = RAW / f".tmp-{stem}-{attempt}.headers"
    body_path = RAW / f".tmp-{stem}-{attempt}.body"
    err_path = RAW / f".tmp-{stem}-{attempt}.err"
    cmd = [
        "curl",
        "-sS",
        "-L",
        "--max-time",
        "180",
        "-A",
        UA,
        "-H",
        "Accept: application/vnd.github+json",
        "-D",
        str(hdr_path),
        "-o",
        str(body_path),
        "-w",
        "%{http_code}",
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=200)
        status = (proc.stdout or "").strip() or "000"
        err = proc.stderr or ""
        if proc.returncode != 0 and status in ("", "000"):
            status = "000"
            if not err:
                err = f"curl_exit_{proc.returncode}"
        headers = hdr_path.read_text(encoding="utf-8", errors="replace") if hdr_path.exists() else ""
        body = body_path.read_bytes() if body_path.exists() else b""
        # Keep only the last header block if redirects occurred.
        if "\r\n\r\n" in headers:
            parts = [p for p in headers.split("\r\n\r\n") if p.strip()]
            headers = parts[-1] + "\n" if parts else headers
        elif "\n\n" in headers:
            parts = [p for p in headers.split("\n\n") if p.strip()]
            headers = parts[-1] + "\n" if parts else headers
        return status, headers, body, err
    except Exception as e:
        return "000", "", b"", f"{type(e).__name__}: {e}"
    finally:
        for p in (hdr_path, body_path, err_path):
            if p.exists():
                p.unlink()


def save_quad(stem: str, status: str, headers: str, body: bytes, err: str) -> None:
    (RAW / f"{stem}.status").write_text(status + "\n", encoding="utf-8")
    (RAW / f"{stem}.headers").write_text(headers, encoding="utf-8")
    (RAW / f"{stem}.body").write_bytes(body)
    (RAW / f"{stem}.err").write_text(err, encoding="utf-8")


def wait_for_reset(headers: str) -> None:
    reset = header_value(headers, "X-RateLimit-Reset")
    retry_after = header_value(headers, "Retry-After")
    now = time.time()
    wait_s = 60.0
    if retry_after.isdigit():
        wait_s = max(wait_s, float(retry_after) + 2)
    elif reset.isdigit():
        wait_s = max(5.0, float(reset) - now + 3)
    print(f"{utc_now()} HTTP 403; waiting {wait_s:.0f}s for reset (not treating as 404)", flush=True)
    time.sleep(wait_s)


def main() -> None:
    start = utc_now()
    (RAW / "continue-start.txt").write_text(start + "\n", encoding="utf-8")
    log_path = RAW / "continue-log.tsv"
    counts = {"200": 0, "403": 0, "404": 0, "000": 0, "other": 0}
    rows = []
    n = 0

    with log_path.open("w", encoding="utf-8") as log:
        log.write("n\tutc\tfull_name\tattempt\thttp\tbytes\tmd5\turl\tstem\tnote\tarchived\n")
        for full_name, stem, replace_failed in TARGETS:
            owner, repo = full_name.split("/", 1)
            url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/main?recursive=1"
            archived = ""
            status_path = RAW / f"{stem}.status"
            if status_path.exists():
                existing = status_path.read_text(encoding="utf-8").strip()
                body_path = RAW / f"{stem}.body"
                if existing == "200" and body_path.exists() and body_path.stat().st_size > 0:
                    n += 1
                    utc = utc_now()
                    body = body_path.read_bytes()
                    log.write(
                        f"{n}\t{utc}\t{full_name}\t0\t200\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\talready_landed\t\n"
                    )
                    log.flush()
                    counts["200"] += 1
                    continue
                if replace_failed or existing != "200":
                    moved = archive_quad(stem)
                    archived = ";".join(moved)

            landed = False
            last = ("000", "", b"", "no attempt")
            for attempt in range(1, MAX_TRIES + 1):
                n += 1
                utc = utc_now()
                status, headers, body, err = curl_fetch(url, stem, attempt)
                last = (status, headers, body, err)
                note = "ok" if status == "200" else "retry"
                if status == "403":
                    counts["403"] += 1
                    note = "403_wait_reset"
                    save_quad(stem, status, headers, body, err)
                    log.write(
                        f"{n}\t{utc}\t{full_name}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\t{archived}\n"
                    )
                    log.flush()
                    wait_for_reset(headers)
                    continue
                if status == "404":
                    counts["404"] += 1
                    note = "404"
                    save_quad(stem, status, headers, body, err)
                    log.write(
                        f"{n}\t{utc}\t{full_name}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\t{archived}\n"
                    )
                    log.flush()
                    landed = True
                    break
                if status == "200" and body:
                    # Require parseable JSON tree before accepting.
                    try:
                        parsed = json.loads(body)
                        if not isinstance(parsed, dict) or "tree" not in parsed:
                            raise ValueError("missing tree")
                    except Exception as e:
                        status = "000"
                        err = (err + f"\ninvalid_json: {e}").strip()
                        last = (status, headers, body, err)
                        note = "invalid_json_retry"
                    else:
                        counts["200"] += 1
                        note = "ok"
                        save_quad(stem, status, headers, body, err)
                        log.write(
                            f"{n}\t{utc}\t{full_name}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\t{archived}\n"
                        )
                        log.flush()
                        landed = True
                        break
                if status == "000":
                    counts["000"] += 1
                elif status not in ("200", "403", "404"):
                    counts["other"] += 1
                save_quad(stem, status, headers, body, err)
                log.write(
                    f"{n}\t{utc}\t{full_name}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\t{archived}\n"
                )
                log.flush()
                time.sleep(SLEEP * attempt)
            if not landed:
                status, headers, body, err = last
                save_quad(stem, status, headers, body, err)
            time.sleep(SLEEP)

    end = utc_now()
    summary = {
        "start": start,
        "end": end,
        "fetches_logged": n,
        "http_200": counts["200"],
        "http_403": counts["403"],
        "http_404": counts["404"],
        "http_000": counts["000"],
        "other": counts["other"],
        "targets": [t[0] for t in TARGETS],
    }
    (RAW / "continue-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RAW / "continue-window.txt").write_text(
        f"start={start}\nend={end}\nfetches={n}\n"
        f"http_403={counts['403']}\nhttp_404={counts['404']}\nhttp_200={counts['200']}\n"
        f"http_000={counts['000']}\nother={counts['other']}\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
