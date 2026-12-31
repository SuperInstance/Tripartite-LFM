#!/usr/bin/env python3
"""Census remaining user:SuperInstance conservation hits and fetch README.md."""
from __future__ import annotations

import json
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/conservation-search-remain"
)
GROK2 = Path("/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2")
RAW = ROOT / "raw"
README_DIR = ROOT / "readme"
UA = "grok-desk-research/1.0"
TIMEOUT = 30
LOG = ROOT / "fetch-log.jsonl"
QUERY = "user:SuperInstance conservation"
PER_PAGE = 20

PAGE1 = (
    GROK2
    / "sources/converge-20261230/conservation/live-audit-20261230/search-conservation.json"
)
REST_PLAN = (
    GROK2 / "sources/converge-20261230/bodies-conservation-rest/fetch-plan.json"
)


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(rec: dict) -> None:
    rec = {"t": utc_now(), **rec}
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def gh_search(page: int) -> tuple[str, bytes, str]:
    out = RAW / f"search-page-{page}.json"
    headers_path = RAW / f"search-page-{page}.json.headers+body"
    err_path = RAW / f"search-page-{page}.json.err"
    cmd = [
        "gh",
        "api",
        "-i",
        "-X",
        "GET",
        "search/repositories",
        "-f",
        f"q={QUERY}",
        "-F",
        f"per_page={PER_PAGE}",
        "-F",
        f"page={page}",
    ]
    proc = subprocess.run(cmd, capture_output=True, timeout=60)
    raw = proc.stdout
    err = proc.stderr.decode("utf-8", errors="replace")
    headers_path.write_bytes(raw)
    if err:
        err_path.write_text(err, encoding="utf-8")
    status = "0"
    body = b""
    text = raw.decode("utf-8", errors="replace")
    if text.startswith("HTTP/"):
        first = text.splitlines()[0]
        parts = first.split()
        if len(parts) >= 2:
            status = parts[1]
        sep = "\r\n\r\n" if "\r\n\r\n" in text else "\n\n"
        if sep in text:
            body = text.split(sep, 1)[1].encode("utf-8")
    elif proc.returncode != 0:
        status = "0"
        body = raw
        if not err:
            err_path.write_text(f"gh exit {proc.returncode}\n", encoding="utf-8")
    else:
        status = "200"
        body = raw
    out.write_bytes(body)
    (RAW / f"search-page-{page}.json.status").write_text(status + "\n", encoding="utf-8")
    return status, body, err


def fetch_raw(url: str) -> tuple[int, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return int(resp.status), resp.read(), ""
    except urllib.error.HTTPError as e:
        body = e.read() if e.fp else b""
        return int(e.code), body, str(e)
    except Exception as e:
        return 0, b"", f"{type(e).__name__}: {e}"


def fetch_readme(name: str) -> dict:
    dest = README_DIR / name
    dest.mkdir(parents=True, exist_ok=True)
    attempts = []
    landed = None
    for ref in ("HEAD", "main", "master"):
        url = f"https://raw.githubusercontent.com/SuperInstance/{name}/{ref}/README.md"
        status, body, err = fetch_raw(url)
        rec = {
            "name": name,
            "ref": ref,
            "url": url,
            "status": status,
            "bytes": len(body),
            "err": err,
        }
        attempts.append(rec)
        (dest / f"{ref}.status").write_text(str(status) + "\n", encoding="utf-8")
        (dest / f"{ref}.url").write_text(url + "\n", encoding="utf-8")
        if status == 200:
            (dest / "README.md").write_bytes(body)
            (dest / "README.md.status").write_text("200\n", encoding="utf-8")
            (dest / "README.md.ref").write_text(ref + "\n", encoding="utf-8")
            (dest / "README.md.url").write_text(url + "\n", encoding="utf-8")
            landed = rec
            log({"kind": "readme", **rec})
            break
        if status == 403:
            (dest / f"{ref}.body").write_bytes(body)
            log({"kind": "readme", **rec})
            # 403 is not 404; still try other refs in case of branch mismatch,
            # but record the 403.
            time.sleep(1.0)
            continue
        if status == 404:
            log({"kind": "readme", **rec})
            time.sleep(0.15)
            continue
        (dest / f"{ref}.err").write_text(err + "\n", encoding="utf-8")
        if body:
            (dest / f"{ref}.body").write_bytes(body)
        log({"kind": "readme", **rec})
        time.sleep(0.4)
    summary = {
        "name": name,
        "landed": bool(landed),
        "landed_ref": landed["ref"] if landed else None,
        "landed_url": landed["url"] if landed else None,
        "attempts": attempts,
        "final_status": landed["status"] if landed else (attempts[-1]["status"] if attempts else 0),
        "saw_403": any(a["status"] == 403 for a in attempts),
        "saw_404": any(a["status"] == 404 for a in attempts),
        "all_404": all(a["status"] == 404 for a in attempts) if attempts else False,
    }
    (dest / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def load_covered() -> dict:
    p1 = json.loads(PAGE1.read_text(encoding="utf-8"))
    plan = json.loads(REST_PLAN.read_text(encoding="utf-8"))
    page1 = [it["name"] for it in p1.get("items") or []]
    rest = list(plan.get("names") or [])
    skipped = ["lau-conservation-laws", "conservation-spectral-core"]
    covered = []
    seen = set()
    for n in page1 + rest + skipped:
        if n not in seen:
            covered.append(n)
            seen.add(n)
    return {
        "page1": page1,
        "rest58": rest,
        "skipped_already_fetched": skipped,
        "covered": covered,
        "covered_set": seen,
    }


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    README_DIR.mkdir(parents=True, exist_ok=True)
    start = utc_now()
    (ROOT / "fetch-start.txt").write_text(start + "\n", encoding="utf-8")
    log({"kind": "start", "query": QUERY, "per_page": PER_PAGE})

    pages = []
    names: list[str] = []
    last_page = 11
    for page in range(1, last_page + 1):
        status, body, err = gh_search(page)
        rec = {"page": page, "status": status, "err": err}
        if status == "200":
            obj = json.loads(body.decode("utf-8"))
            rec["total_count"] = obj.get("total_count")
            rec["incomplete_results"] = obj.get("incomplete_results")
            rec["item_count"] = len(obj.get("items") or [])
            rec["names"] = [it.get("name") for it in obj.get("items") or []]
            names.extend(rec["names"])
            tc = rec["total_count"] or 0
            last_page = max(last_page, (tc + PER_PAGE - 1) // PER_PAGE)
        pages.append(rec)
        (RAW / f"search-page-{page}.summary.json").write_text(
            json.dumps(rec, indent=2) + "\n", encoding="utf-8"
        )
        log({"kind": "search", **{k: rec[k] for k in rec if k != "err"}, "err": err})
        if status == "403":
            time.sleep(8.0)
            status, body, err = gh_search(page)
            rec = {"page": page, "status": status, "err": err, "retry": True}
            if status == "200":
                obj = json.loads(body.decode("utf-8"))
                rec["total_count"] = obj.get("total_count")
                rec["incomplete_results"] = obj.get("incomplete_results")
                rec["item_count"] = len(obj.get("items") or [])
                rec["names"] = [it.get("name") for it in obj.get("items") or []]
                names.extend(rec["names"])
            pages[-1] = rec
            (RAW / f"search-page-{page}.summary.json").write_text(
                json.dumps(rec, indent=2) + "\n", encoding="utf-8"
            )
            log({"kind": "search-retry", **{k: rec[k] for k in rec if k != "err"}, "err": err})
        time.sleep(2.1)

    # If total_count implies more pages than 11, fetch them.
    extra_start = 12
    while extra_start <= last_page:
        page = extra_start
        status, body, err = gh_search(page)
        rec = {"page": page, "status": status, "err": err}
        if status == "200":
            obj = json.loads(body.decode("utf-8"))
            rec["total_count"] = obj.get("total_count")
            rec["incomplete_results"] = obj.get("incomplete_results")
            rec["item_count"] = len(obj.get("items") or [])
            rec["names"] = [it.get("name") for it in obj.get("items") or []]
            names.extend(rec["names"])
        pages.append(rec)
        (RAW / f"search-page-{page}.summary.json").write_text(
            json.dumps(rec, indent=2) + "\n", encoding="utf-8"
        )
        log({"kind": "search", **{k: rec[k] for k in rec if k != "err"}, "err": err})
        extra_start += 1
        time.sleep(2.1)

    unique = []
    seen = set()
    dups = []
    for n in names:
        if n in seen:
            dups.append(n)
        else:
            unique.append(n)
            seen.add(n)

    covered_info = load_covered()
    covered_set = covered_info["covered_set"]
    remaining = [n for n in unique if n not in covered_set]
    remaining_not_in_live = sorted(covered_set - seen)

    census = {
        "query": QUERY,
        "per_page": PER_PAGE,
        "pages": pages,
        "live_item_count": len(names),
        "live_unique_count": len(unique),
        "duplicate_names": dups,
        "names": unique,
        "covered": covered_info["covered"],
        "remaining": remaining,
        "remaining_count": len(remaining),
        "covered_missing_from_live": remaining_not_in_live,
        "saved_204_list_existed": False,
        "saved_pages_1_to_4_unique": 80,
    }
    (ROOT / "census.json").write_text(json.dumps(census, indent=2) + "\n", encoding="utf-8")
    (ROOT / "remaining-names.json").write_text(
        json.dumps({"count": len(remaining), "names": remaining}, indent=2) + "\n",
        encoding="utf-8",
    )
    (ROOT / "search-pages-summary.json").write_text(
        json.dumps({"pages": pages, "names": unique}, indent=2) + "\n", encoding="utf-8"
    )

    readme_summaries = []
    for i, name in enumerate(remaining, 1):
        summary = fetch_readme(name)
        readme_summaries.append(summary)
        print(f"{i}/{len(remaining)} {name} landed={summary['landed']} status={summary['final_status']}", flush=True)
        time.sleep(0.2)

    (ROOT / "readme-index.json").write_text(
        json.dumps(readme_summaries, indent=2) + "\n", encoding="utf-8"
    )
    end = utc_now()
    (ROOT / "fetch-end.txt").write_text(end + "\n", encoding="utf-8")
    log({"kind": "end", "remaining": len(remaining), "readme_landed": sum(1 for s in readme_summaries if s["landed"])})
    print(json.dumps({
        "start": start,
        "end": end,
        "live_unique": len(unique),
        "remaining": len(remaining),
        "readme_landed": sum(1 for s in readme_summaries if s["landed"]),
        "search_403": sum(1 for p in pages if str(p.get("status")) == "403"),
        "search_fail": [p["page"] for p in pages if str(p.get("status")) != "200"],
    }))


if __name__ == "__main__":
    main()
