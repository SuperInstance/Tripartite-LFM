#!/usr/bin/env python3
"""Remaining-31 remain-186 recursive trees, batch r8. Stdlib only.
HTTP 403 is a rate limit, not 404: stop that host and record it.
Status 000 / IncompleteRead / unexpected EOF is neither 200 nor 404:
keep the original record and retry once.
This script does not write fetch-end.txt. Prior r5/r6/r7 scripts also
did not write fetch-end.txt. The fetch window is fetch-start.txt,
fetch-log.tsv, fetch-summary.json, and fetch-window.txt.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

RAW = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r8-20261231"
)
REMAIN = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-remain-186-20261231/names-186.tsv"
)
UNWALKED = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r7-20261231/remaining-unwalked.txt"
)
WALKED_LISTS = [
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231/sample-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-20261231/next-20-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r2-20261231/next-20-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r3-20261231/next-20-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r4-20261231/next-20-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r5-20261231/next-20-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r6-20261231/next-20-names.txt"
    ),
    Path(
        "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r7-20261231/next-20-names.txt"
    ),
]
UA = "grok-desk-research/1.0"
SLEEP_API = 1.20


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(full_name: str) -> str:
    return full_name.replace("/", "_")


def md5_hex(body: bytes) -> str:
    return hashlib.md5(body).hexdigest() if body else ""


def refuse_if_exists(path: Path) -> None:
    if path.exists():
        raise SystemExit(f"destination already exists; refusing overwrite: {path}")


def save_quad(stem: str, status: str, headers: str, body: bytes, err: str) -> None:
    for suffix in (".status", ".headers", ".body", ".err"):
        refuse_if_exists(RAW / f"{stem}{suffix}")
    (RAW / f"{stem}.status").write_text(status + "\n", encoding="utf-8")
    (RAW / f"{stem}.headers").write_text(headers, encoding="utf-8")
    (RAW / f"{stem}.body").write_bytes(body)
    (RAW / f"{stem}.err").write_text(err, encoding="utf-8")


def parse_include(stdout: bytes) -> tuple[str, str, bytes]:
    text = stdout.decode("utf-8", errors="replace")
    sep = "\r\n\r\n" if "\r\n\r\n" in text else "\n\n"
    if sep not in text:
        return "000", "", stdout
    head, body_text = text.split(sep, 1)
    blocks = [b for b in head.split(sep) if b.strip()]
    last = blocks[-1] if blocks else head
    status = "000"
    first = last.splitlines()[0] if last.splitlines() else ""
    parts = first.split()
    if len(parts) >= 2 and parts[1].isdigit():
        status = parts[1]
    headers = last + "\n"
    raw = stdout
    marker = b"\r\n\r\n" if b"\r\n\r\n" in raw else b"\n\n"
    idx = raw.find(marker)
    body = raw[idx + len(marker) :] if idx >= 0 else body_text.encode("utf-8")
    return status, headers, body


def transport_failure(status: str, err: str) -> bool:
    blob = (err or "").lower()
    if status == "000":
        return True
    needles = ("incompleteread", "unexpected eof", "unexpected_eof")
    return any(n in blob for n in needles)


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
            err = stderr or f"gh_exit_{proc.returncode}_empty_stdout"
            return "000", "", b"", err
        status, headers, body = parse_include(stdout)
        err = stderr
        if proc.returncode != 0 and status == "000":
            err = (err + f"\ngh_exit_{proc.returncode}").strip()
        if transport_failure(status, err) and status not in ("403", "404"):
            if status == "200" and body:
                try:
                    json.loads(body)
                except Exception:
                    status = "000"
                    err = (err + "\ntransport_incomplete").strip()
            elif status != "200":
                status = "000"
        return status, headers, body, err
    except subprocess.TimeoutExpired as e:
        return "000", "", b"", f"TimeoutExpired: {e}"
    except Exception as e:
        return "000", "", b"", f"{type(e).__name__}: {e}"


def looks_incomplete_tree(status: str, body: bytes, err: str) -> bool:
    if transport_failure(status, err):
        return True
    if status == "200":
        try:
            parsed = json.loads(body)
            if not isinstance(parsed, dict) or "tree" not in parsed:
                return True
        except Exception:
            return True
    return False


def load_remaining31() -> tuple[list[tuple[str, str]], list[str]]:
    remain_rows = []
    listed_branch = {}
    for i, line in enumerate(REMAIN.read_text(encoding="utf-8").splitlines()):
        if i == 0 or not line.strip():
            continue
        parts = line.split("\t")
        remain_rows.append(parts[0])
        listed_branch[parts[0]] = parts[3] if len(parts) > 3 else "main"
    remain_set = set(remain_rows)
    unwalked = [ln.strip() for ln in UNWALKED.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not unwalked or unwalked[0] != "serg-alexv/navierstokesandeuler":
        raise SystemExit(f"remaining-unwalked.txt first name unexpected: {unwalked[:1]}")
    if unwalked[-1] != "zsliu98/NavierStokesAndEuler":
        raise SystemExit(f"remaining-unwalked.txt last name unexpected: {unwalked[-1:]}")
    if len(unwalked) != 31:
        raise SystemExit(f"expected 31 remaining names, got {len(unwalked)}")
    nxt_names = list(unwalked)
    if len(nxt_names) != 31:
        raise SystemExit(f"expected 31 names, got {len(nxt_names)}")
    walked: set[str] = set()
    for path in WALKED_LISTS:
        walked.update(ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip())
    bad_remain = [n for n in nxt_names if n not in remain_set]
    bad_walked = [n for n in nxt_names if n in walked]
    if bad_remain or bad_walked:
        raise SystemExit(f"batch confirmation failed remain={bad_remain} walked={bad_walked}")
    nxt = [(n, listed_branch.get(n, "main")) for n in nxt_names]
    return nxt, unwalked


def log_row(log, n: int, utc: str, full_name: str, kind: str, attempt: int, status: str, body: bytes, url: str, stem: str, note: str) -> None:
    log.write(
        f"{n}\t{utc}\t{full_name}\t{kind}\t{attempt}\t{status}\t{len(body)}\t{md5_hex(body)}\t{url}\t{stem}\t{note}\n"
    )
    log.flush()


def fetch_once(path: str, stem: str, log, n_holder: dict, full_name: str, url: str, kind: str, attempt: int) -> tuple[str, str, bytes, str]:
    n_holder["n"] += 1
    utc = utc_now()
    status, headers, body, err = gh_include(path)
    save_quad(stem, status, headers, body, err)
    if status == "403":
        note = "403_stop_host"
    elif status == "404":
        note = "404"
    elif status == "200":
        note = "ok"
    elif status == "000" or transport_failure(status, err):
        note = "transport_000"
    else:
        note = status
    log_row(log, n_holder["n"], utc, full_name, kind, attempt, status, body, url, stem, note)
    return status, headers, body, err


def main() -> None:
    if not RAW.is_dir():
        raise SystemExit(f"r8 cache directory missing: {RAW}")
    existing = [p.name for p in RAW.iterdir() if p.name != "fetch_r8.py"]
    if existing:
        raise SystemExit(f"r8 cache already has files besides fetch_r8.py; refusing overwrite: {existing}")
    if (RAW / "fetch-end.txt").exists():
        raise SystemExit("fetch-end.txt already present; refusing second fetch")
    start_path = RAW / "fetch-start.txt"
    refuse_if_exists(start_path)
    start = utc_now()
    start_path.write_text(start + "\n", encoding="utf-8")
    nxt, unwalked_before = load_remaining31()
    for dest in (
        RAW / "remaining-31-names.txt",
        RAW / "remaining-31-index.tsv",
        RAW / "batch-confirm.txt",
        RAW / "fetch-log.tsv",
        RAW / "retry-log.tsv",
        RAW / "fetch-summary.json",
        RAW / "fetch-window.txt",
        RAW / "host-stop-403.txt",
    ):
        refuse_if_exists(dest)
    (RAW / "remaining-31-names.txt").write_text("\n".join(n for n, _ in nxt) + "\n", encoding="utf-8")
    (RAW / "remaining-31-index.tsv").write_text(
        "full_name\tlisted_default_branch\n" + "\n".join(f"{n}\t{b}" for n, b in nxt) + "\n",
        encoding="utf-8",
    )
    (RAW / "batch-confirm.txt").write_text(
        "source=raw/lean-fork-trees-next-r7-20261231/remaining-unwalked.txt\n"
        f"first={nxt[0][0]}\n"
        f"last={nxt[-1][0]}\n"
        f"count={len(nxt)}\n"
        "in_remain186=yes\n"
        "overlap_sample=0\n"
        "overlap_next20=0\n"
        "overlap_r2=0\n"
        "overlap_r3=0\n"
        "overlap_r4=0\n"
        "overlap_r5=0\n"
        "overlap_r6=0\n"
        "overlap_r7=0\n",
        encoding="utf-8",
    )

    n_holder = {"n": 0}
    tree_counts = {"200": 0, "403": 0, "404": 0, "000": 0, "other": 0}
    repo_000 = 0
    host_stopped_403 = False
    log_path = RAW / "fetch-log.tsv"
    retry_path = RAW / "retry-log.tsv"
    live_branch: dict[str, str] = {}

    with log_path.open("w", encoding="utf-8") as log, retry_path.open("w", encoding="utf-8") as retry_log:
        log.write("n\tutc\tfull_name\tkind\tattempt\thttp\tbytes\tmd5\turl\tstem\tnote\n")
        retry_log.write("utc\tfull_name\tkind\thttp\tbytes\tmd5\turl\tstem\tnote\n")

        for full_name, listed_branch in nxt:
            if host_stopped_403:
                live_branch[full_name] = listed_branch or "main"
                continue
            owner, repo = full_name.split("/", 1)
            repo_path = f"repos/{owner}/{repo}"
            repo_url = f"https://api.github.com/{repo_path}"
            repo_stem = f"{slug(full_name)}-repo"
            status, headers, body, err = fetch_once(
                repo_path, repo_stem, log, n_holder, full_name, repo_url, "repo", 1
            )
            branch = listed_branch or "main"
            if status == "403":
                host_stopped_403 = True
                refuse_if_exists(RAW / "host-stop-403.txt")
                (RAW / "host-stop-403.txt").write_text(
                    f"utc={utc_now()}\nurl={repo_url}\nfull_name={full_name}\nkind=repo\n",
                    encoding="utf-8",
                )
                live_branch[full_name] = branch
                continue
            elif status == "000" or transport_failure(status, err):
                repo_000 += 1
                time.sleep(SLEEP_API)
                retry_stem = f"{repo_stem}-retry"
                r_status, r_headers, r_body, r_err = fetch_once(
                    repo_path, retry_stem, retry_log_as_log(retry_log, log, n_holder), n_holder, full_name, repo_url, "repo-retry", 1
                )
                if r_status == "200":
                    try:
                        meta = json.loads(r_body)
                        branch = meta.get("default_branch") or branch
                    except Exception:
                        pass
                elif r_status == "403":
                    host_stopped_403 = True
                    refuse_if_exists(RAW / "host-stop-403.txt")
                    (RAW / "host-stop-403.txt").write_text(
                        f"utc={utc_now()}\nurl={repo_url}\nfull_name={full_name}\nkind=repo-retry\n",
                        encoding="utf-8",
                    )
                    live_branch[full_name] = branch
                    continue
            elif status == "200":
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
            status, headers, body, err = fetch_once(
                tree_path, tree_stem, log, n_holder, full_name, tree_url, "tree", 1
            )
            if status == "403":
                tree_counts["403"] += 1
                host_stopped_403 = True
                refuse_if_exists(RAW / "host-stop-403.txt")
                (RAW / "host-stop-403.txt").write_text(
                    f"utc={utc_now()}\nurl={tree_url}\nfull_name={full_name}\nkind=tree\n",
                    encoding="utf-8",
                )
            elif status == "404":
                tree_counts["404"] += 1
            elif status == "200" and not looks_incomplete_tree(status, body, err):
                tree_counts["200"] += 1
            elif status == "000" or looks_incomplete_tree(status, body, err):
                time.sleep(SLEEP_API)
                retry_stem = f"{tree_stem}-retry"
                n_holder["n"] += 1
                utc = utc_now()
                r_status, r_headers, r_body, r_err = gh_include(tree_path)
                save_quad(retry_stem, r_status, r_headers, r_body, r_err)
                if r_status == "403":
                    note = "403_stop_host"
                elif r_status == "200" and not looks_incomplete_tree(r_status, r_body, r_err):
                    note = "retry_ok"
                else:
                    note = f"retry_{r_status}"
                log_row(retry_log, n_holder["n"], utc, full_name, "tree-retry", 1, r_status, r_body, tree_url, retry_stem, note)
                log_row(log, n_holder["n"], utc, full_name, "tree-retry", 1, r_status, r_body, tree_url, retry_stem, note)
                if r_status == "200" and not looks_incomplete_tree(r_status, r_body, r_err):
                    tree_counts["200"] += 1
                elif r_status == "403":
                    tree_counts["403"] += 1
                    host_stopped_403 = True
                    refuse_if_exists(RAW / "host-stop-403.txt")
                    (RAW / "host-stop-403.txt").write_text(
                        f"utc={utc_now()}\nurl={tree_url}\nfull_name={full_name}\nkind=tree-retry\n",
                        encoding="utf-8",
                    )
                elif r_status == "404":
                    tree_counts["404"] += 1
                else:
                    tree_counts["000"] += 1
            else:
                tree_counts["other"] += 1
            time.sleep(SLEEP_API)

    end = utc_now()
    summary = {
        "start": start,
        "end": end,
        "fetches_logged": n_holder["n"],
        "remaining31": [n for n, _ in nxt],
        "unwalked_before": len(unwalked_before),
        "tree_http_200_after_retry": tree_counts["200"],
        "tree_http_403": tree_counts["403"],
        "tree_http_404": tree_counts["404"],
        "tree_status_000_unrecovered": tree_counts["000"],
        "tree_other": tree_counts["other"],
        "repo_status_000_original": repo_000,
        "host_stopped_403": host_stopped_403,
        "live_branch": live_branch,
        "user_agent": UA,
        "fetch_end_txt": "not_written",
        "fetch_end_txt_reason": "prior r5/r6/r7 scripts did not write fetch-end.txt; window is fetch-start.txt, fetch-log.tsv, fetch-summary.json, and fetch-window.txt",
    }
    refuse_if_exists(RAW / "fetch-summary.json")
    refuse_if_exists(RAW / "fetch-window.txt")
    (RAW / "fetch-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RAW / "fetch-window.txt").write_text(
        f"start={start}\nend={end}\nfetches={n_holder['n']}\n"
        f"tree_http_200_after_retry={tree_counts['200']}\n"
        f"tree_http_403={tree_counts['403']}\n"
        f"tree_http_404={tree_counts['404']}\n"
        f"tree_status_000_unrecovered={tree_counts['000']}\n"
        f"tree_other={tree_counts['other']}\n"
        f"repo_status_000_original={repo_000}\n"
        f"host_stopped_403={str(host_stopped_403).lower()}\n"
        "fetch_end_txt=not_written\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


class retry_log_as_log:
    """Adapter so fetch_once can write repo retries to both logs."""

    def __init__(self, retry_log, log, n_holder):
        self.retry_log = retry_log
        self.log = log
        self.n_holder = n_holder

    def write(self, s: str) -> None:
        self.retry_log.write(s)
        self.log.write(s)

    def flush(self) -> None:
        self.retry_log.flush()
        self.log.flush()


if __name__ == "__main__":
    main()
