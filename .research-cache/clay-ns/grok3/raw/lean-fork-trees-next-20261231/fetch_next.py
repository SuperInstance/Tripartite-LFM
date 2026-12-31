#!/usr/bin/env python3
"""Next-20 remain-186 fork trees and pin files. Stdlib only.
HTTP 403 is not 404. Status 000 / IncompleteRead is neither 200 nor 404.
On 403: wait and retry. On tree 000/IncompleteRead: retry once, save retry separately.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAW = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-20261231")
REMAIN = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-remain-186-20261231/names-186.tsv")
SAMPLE = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231/sample-names.txt")
UA = "grok-desk-research/1.0"
SLEEP_API = 1.10
SLEEP_RAW = 0.35
SLEEP_403 = 60.0
MAX_403_TRIES = 4

PIN_FILES = [
    ("lean-toolchain", "lean-toolchain"),
    ("lakefile.toml", "lakefile-toml"),
    ("lake-manifest.json", "lake-manifest"),
]


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(full_name: str) -> str:
    return full_name.replace("/", "_")


def md5_hex(body: bytes) -> str:
    return hashlib.md5(body).hexdigest() if body else ""


def save_quad(stem: str, status: str, headers: str, body: bytes, err: str) -> None:
    (RAW / f"{stem}.status").write_text(status + "\n", encoding="utf-8")
    (RAW / f"{stem}.headers").write_text(headers, encoding="utf-8")
    (RAW / f"{stem}.body").write_bytes(body)
    (RAW / f"{stem}.err").write_text(err, encoding="utf-8")


def header_value(headers: str, name: str) -> str:
    want = name.lower() + ":"
    for line in headers.splitlines():
        if line.lower().startswith(want):
            return line.split(":", 1)[1].strip()
    return ""


def parse_include(stdout: bytes) -> tuple[str, str, bytes]:
    text = stdout.decode("utf-8", errors="replace")
    # gh --include prints HTTP status line, headers, blank line, body.
    sep = "\r\n\r\n" if "\r\n\r\n" in text else "\n\n"
    if sep not in text:
        return "000", "", stdout
    head, body_text = text.split(sep, 1)
    # Keep last header block if redirects produced more than one.
    blocks = [b for b in head.split(sep) if b.strip()]
    last = blocks[-1] if blocks else head
    status = "000"
    first = last.splitlines()[0] if last.splitlines() else ""
    parts = first.split()
    if len(parts) >= 2 and parts[1].isdigit():
        status = parts[1]
    headers = last + "\n"
    # Body is the remainder of the original bytes after the last header separator.
    raw = stdout
    marker = b"\r\n\r\n" if b"\r\n\r\n" in raw else b"\n\n"
    idx = raw.find(marker)
    body = raw[idx + len(marker) :] if idx >= 0 else body_text.encode("utf-8")
    return status, headers, body


def gh_include(path: str) -> tuple[str, str, bytes, str]:
    cmd = [
        "gh",
        "api",
        "--include",
        "-H",
        "Accept: application/vnd.github+json",
        "-H",
        f"User-Agent: {UA}",
        path,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, timeout=180)
        stdout = proc.stdout or b""
        stderr = (proc.stderr or b"").decode("utf-8", errors="replace")
        if not stdout:
            status = "000"
            err = stderr or f"gh_exit_{proc.returncode}_empty_stdout"
            if "IncompleteRead" in err:
                err = f"IncompleteRead: {err}"
            return status, "", b"", err
        status, headers, body = parse_include(stdout)
        err = stderr
        if proc.returncode != 0 and status == "000":
            err = (err + f"\ngh_exit_{proc.returncode}").strip()
        if "IncompleteRead" in err or "IncompleteRead" in stderr:
            if status == "200" and body:
                # Keep 200 only if JSON parses; otherwise treat as transport failure.
                try:
                    json.loads(body)
                except Exception:
                    status = "000"
                    err = (err + "\nIncompleteRead").strip()
            elif status not in ("403", "404"):
                status = "000"
                err = (err + "\nIncompleteRead").strip()
        return status, headers, body, err
    except subprocess.TimeoutExpired as e:
        return "000", "", b"", f"TimeoutExpired: {e}"
    except Exception as e:
        name = type(e).__name__
        msg = f"{name}: {e}"
        if "IncompleteRead" in msg:
            return "000", "", b"", f"IncompleteRead: {msg}"
        return "000", "", b"", msg


def raw_fetch(url: str) -> tuple[str, str, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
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
        msg = f"{type(e).__name__}: {e}"
        if "IncompleteRead" in msg:
            return "000", "", b"", f"IncompleteRead: {msg}"
        return "000", "", b"", msg


def wait_for_403(headers: str) -> float:
    reset = header_value(headers, "X-RateLimit-Reset")
    retry_after = header_value(headers, "Retry-After")
    now = time.time()
    wait_s = SLEEP_403
    if retry_after.isdigit():
        wait_s = max(wait_s, float(retry_after) + 2)
    elif reset.isdigit():
        wait_s = max(5.0, float(reset) - now + 3)
    print(f"{utc_now()} HTTP 403; waiting {wait_s:.0f}s (403 is not 404)", flush=True)
    time.sleep(wait_s)
    return wait_s


def looks_incomplete(status: str, body: bytes, err: str) -> bool:
    if status == "000":
        return True
    if "IncompleteRead" in (err or ""):
        return True
    if status == "200":
        try:
            parsed = json.loads(body)
            if not isinstance(parsed, dict) or "tree" not in parsed:
                return True
        except Exception:
            return True
    return False


def load_next20() -> list[tuple[str, str]]:
    remain_rows = []
    for i, line in enumerate(REMAIN.read_text(encoding="utf-8").splitlines()):
        if i == 0 or not line.strip():
            continue
        parts = line.split("\t")
        remain_rows.append((parts[0], parts[3] if len(parts) > 3 else "main"))
    sample = {ln.strip() for ln in SAMPLE.read_text(encoding="utf-8").splitlines() if ln.strip()}
    nxt = [(n, b) for n, b in remain_rows if n not in sample][:20]
    if len(nxt) != 20:
        raise SystemExit(f"expected 20 names, got {len(nxt)}")
    return nxt


def fetch_with_403(kind: str, fetch_fn, stem: str, log, n_holder: dict, full_name: str, url: str) -> tuple[str, str, bytes, str]:
    last = ("000", "", b"", "no attempt")
    for attempt in range(1, MAX_403_TRIES + 1):
        n_holder["n"] += 1
        utc = utc_now()
        status, headers, body, err = fetch_fn()
        last = (status, headers, body, err)
        note = "ok" if status == "200" else status
        if status == "403":
            save_quad(f"{stem}-403-attempt{attempt}", status, headers, body, err)
            log.write(
                f"{n_holder['n']}\t{utc}\t{full_name}\t{kind}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}-403-attempt{attempt}\t403_wait_retry\n"
            )
            log.flush()
            if attempt < MAX_403_TRIES:
                wait_for_403(headers)
                continue
            note = "403_unrecovered"
            save_quad(stem, status, headers, body, err)
            log.write(
                f"{n_holder['n']}\t{utc}\t{full_name}\t{kind}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\n"
            )
            log.flush()
            return last
        save_quad(stem, status, headers, body, err)
        log.write(
            f"{n_holder['n']}\t{utc}\t{full_name}\t{kind}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\n"
        )
        log.flush()
        return last
    return last


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    start = utc_now()
    (RAW / "fetch-start.txt").write_text(start + "\n", encoding="utf-8")
    nxt = load_next20()
    (RAW / "next-20-names.txt").write_text("\n".join(n for n, _ in nxt) + "\n", encoding="utf-8")
    (RAW / "next-20-index.tsv").write_text(
        "full_name\tlisted_default_branch\n" + "\n".join(f"{n}\t{b}" for n, b in nxt) + "\n",
        encoding="utf-8",
    )

    n_holder = {"n": 0}
    counts = {"200": 0, "403": 0, "404": 0, "000": 0, "other": 0, "403_unrecovered": 0}
    log_path = RAW / "fetch-log.tsv"

    with log_path.open("w", encoding="utf-8") as log:
        log.write("n\tutc\tfull_name\tkind\tattempt\thttp\tbytes\tmd5\turl\tstem\tnote\n")

        # Current OpenAI HEAD pin files, this window.
        for path, kind in PIN_FILES:
            url = f"https://raw.githubusercontent.com/openai/NavierStokesAndEuler/HEAD/{path}"
            stem = f"openai_NavierStokesAndEuler-{kind}"
            fetch_with_403(
                f"openai-{kind}",
                lambda url=url: raw_fetch(url),
                stem,
                log,
                n_holder,
                "openai/NavierStokesAndEuler",
                url,
            )
            time.sleep(SLEEP_RAW)

        live_branch = {}
        for full_name, listed_branch in nxt:
            owner, repo = full_name.split("/", 1)
            # Live default branch.
            repo_path = f"repos/{owner}/{repo}"
            repo_url = f"https://api.github.com/{repo_path}"
            repo_stem = f"{slug(full_name)}-repo"
            status, headers, body, err = fetch_with_403(
                "repo",
                lambda repo_path=repo_path: gh_include(repo_path),
                repo_stem,
                log,
                n_holder,
                full_name,
                repo_url,
            )
            branch = listed_branch or "main"
            if status == "200":
                try:
                    meta = json.loads(body)
                    branch = meta.get("default_branch") or branch
                except Exception:
                    pass
            live_branch[full_name] = branch
            time.sleep(SLEEP_API)

            tree_path = f"repos/{owner}/{repo}/git/trees/{branch}?recursive=1"
            tree_url = f"https://api.github.com/{tree_path}"
            tree_stem = f"{slug(full_name)}-tree-recursive"
            status, headers, body, err = fetch_with_403(
                "tree",
                lambda tree_path=tree_path: gh_include(tree_path),
                tree_stem,
                log,
                n_holder,
                full_name,
                tree_url,
            )
            if status == "200":
                counts["200"] += 1
            elif status == "403":
                counts["403"] += 1
                counts["403_unrecovered"] += 1
            elif status == "404":
                counts["404"] += 1
            elif status == "000" or looks_incomplete(status, body, err):
                counts["000"] += 1
                # Retry once; save retry separately. Do not treat first failure as 404.
                time.sleep(SLEEP_API)
                retry_stem = f"{tree_stem}-retry"
                n_holder["n"] += 1
                utc = utc_now()
                r_status, r_headers, r_body, r_err = gh_include(tree_path)
                # 403 on retry: wait and retry the retry stem, still saving separately from original.
                if r_status == "403":
                    save_quad(retry_stem, r_status, r_headers, r_body, r_err)
                    log.write(
                        f"{n_holder['n']}\t{utc}\t{full_name}\ttree-retry\t1\t{r_status}\t{len(r_body)}\t{md5_hex(r_body)}\t{tree_url}\t{retry_stem}\t403_wait_retry\n"
                    )
                    log.flush()
                    wait_for_403(r_headers)
                    n_holder["n"] += 1
                    utc = utc_now()
                    r_status, r_headers, r_body, r_err = gh_include(tree_path)
                save_quad(retry_stem, r_status, r_headers, r_body, r_err)
                note = "retry_ok" if r_status == "200" else f"retry_{r_status}"
                log.write(
                    f"{n_holder['n']}\t{utc}\t{full_name}\ttree-retry\t1\t{r_status}\t{len(r_body)}\t{md5_hex(r_body)}\t{tree_url}\t{retry_stem}\t{note}\n"
                )
                log.flush()
                if r_status == "200":
                    counts["200"] += 1
                    counts["000"] -= 1
                elif r_status == "403":
                    counts["403"] += 1
                    counts["403_unrecovered"] += 1
                elif r_status == "404":
                    counts["404"] += 1
            else:
                counts["other"] += 1
            time.sleep(SLEEP_API)

        for full_name, _listed in nxt:
            owner, repo = full_name.split("/", 1)
            branch = live_branch.get(full_name, "main")
            for path, kind in PIN_FILES:
                url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}"
                stem = f"{slug(full_name)}-{kind}"
                fetch_with_403(
                    kind,
                    lambda url=url: raw_fetch(url),
                    stem,
                    log,
                    n_holder,
                    full_name,
                    url,
                )
                time.sleep(SLEEP_RAW)

    end = utc_now()
    summary = {
        "start": start,
        "end": end,
        "fetches_logged": n_holder["n"],
        "next20": [n for n, _ in nxt],
        "tree_http_200_after_retry": counts["200"],
        "tree_http_403_unrecovered": counts["403_unrecovered"],
        "tree_http_404": counts["404"],
        "tree_status_000_unrecovered": counts["000"],
        "tree_other": counts["other"],
        "live_branch": live_branch,
    }
    (RAW / "fetch-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RAW / "fetch-window.txt").write_text(
        f"start={start}\nend={end}\nfetches={n_holder['n']}\n"
        f"tree_http_200_after_retry={counts['200']}\n"
        f"tree_http_403_unrecovered={counts['403_unrecovered']}\n"
        f"tree_http_404={counts['404']}\n"
        f"tree_status_000_unrecovered={counts['000']}\n"
        f"tree_other={counts['other']}\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
