#!/usr/bin/env python3
"""Check docs/PUBLICATIONS.md against the crates.io registry.

Every row of the ledger's summary table names a crate, its newest
version, and the list of published versions. This script asks crates.io
what is actually there and compares. A mismatch means the ledger has
drifted from what is published.

Exit status: 0 when the ledger agrees with the registry, 1 otherwise.

    python3 scripts/check_ledger.py            # check every row
    python3 scripts/check_ledger.py --quiet    # only report problems
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.request

LEDGER = "docs/PUBLICATIONS.md"
ROW = re.compile(
    r"^\| `([a-z0-9_-]+)` \| \*\*([0-9][0-9A-Za-z.+-]*)\*\* \| ([^|]+?) \|"
)
# The PyPI row carries a URL in the versions cell; it is not a crates.io row.
IS_URL = re.compile(r"^https?://")
USER_AGENT = "tripartite-lfm-ledger-check (crates.io ledger verification)"


YANKED = re.compile(r"^(.*?)\s*\(yanked\)$")


def ledger_rows(path: str) -> list[tuple[str, str, list[str], list[str]]]:
    """Rows of (crate, newest version, live versions, yanked versions).

    A version written as "1.0.0 (yanked)" is one the registry has
    yanked; the ledger has to say so, because a yanked version and a
    version that never existed are different facts.
    """
    rows = []
    for line in open(path, encoding="utf-8").read().splitlines():
        m = ROW.match(line)
        if m:
            entries = [v.strip() for v in m.group(3).split(",") if v.strip()]
            if IS_URL.match(entries[0] if entries else ""):
                continue
            live, yanked = [], []
            for entry in entries:
                y = YANKED.match(entry)
                if y:
                    yanked.append(y.group(1).strip())
                else:
                    live.append(entry)
            rows.append((m.group(1), m.group(2), live, yanked))
    return rows


def registry_versions(name: str) -> tuple[list[str], list[str], str]:
    """Return (live versions, yanked versions, newest version)."""
    url = "https://crates.io/api/v1/crates/" + name
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    live_versions = sorted(v["num"] for v in data["versions"] if not v.get("yanked"))
    yanked_versions = sorted(v["num"] for v in data["versions"] if v.get("yanked"))
    return live_versions, yanked_versions, data["crate"]["newest_version"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true", help="only report problems")
    parser.add_argument("--delay", type=float, default=0.4, help="seconds between registry calls")
    args = parser.parse_args()

    rows = ledger_rows(LEDGER)
    if not rows:
        print("no ledger rows found in " + LEDGER, file=sys.stderr)
        return 1

    problems = []
    for name, newest, versions, yanked in rows:
        try:
            live, registry_yanked, registry_newest = registry_versions(name)
        except Exception as error:  # noqa: BLE001 - report, do not crash the sweep
            problems.append(f"{name}: registry lookup failed: {error}")
            continue

        if sorted(versions) != live:
            missing = [v for v in live if v not in versions]
            extra = [v for v in versions if v not in live]
            problems.append(
                f"{name}: ledger live versions {sorted(versions)} != registry {live}"
                + (f" (missing {missing})" if missing else "")
                + (f" (extra {extra})" if extra else "")
            )
        if sorted(yanked) != registry_yanked:
            problems.append(
                f"{name}: ledger yanked versions {sorted(yanked)} != registry {registry_yanked}"
            )
        if newest != registry_newest:
            problems.append(
                f"{name}: ledger max version {newest} != registry newest {registry_newest}"
            )
        if not args.quiet:
            note = f" (+{len(yanked)} yanked)" if yanked else ""
            print(f"{name}: ledger {newest} ({len(versions)} live versions{note}) matches the registry")
        time.sleep(args.delay)

    if problems:
        print("", file=sys.stderr)
        print(f"{len(problems)} problem(s):", file=sys.stderr)
        for problem in problems:
            print("  " + problem, file=sys.stderr)
        return 1

    print(f"{len(rows)} ledger rows match the crates.io registry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
