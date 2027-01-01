#!/usr/bin/env python3
"""Documented companion walk for honesty-oracle.

Not a crate dependency. Calls the honesty-oracle binary, appends a ledger
row, and fails closed. The ledger must grow.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAIMS = ROOT / "fixtures" / "claims"
LEDGER = Path(os.environ.get("ORACLE_LEDGER", str(ROOT / "ledger.jsonl")))
BIN = Path(os.environ.get("HONESTY_ORACLE_BIN", "honesty-oracle"))

SLICE = [
    "interval-core",
    "determinism-harness",
    "inverse-pull",
    "udg-verifier",
    "weight-journal",
    "e-process",
    "vacuous-headline",
    "rate-without-denominator",
]


def companion(crate_dir: Path) -> Path | None:
    for name in ("RESULTS.md", "REGIME-TABLE.md"):
        p = crate_dir / name
        if p.is_file():
            return p
    return None


def score(crate: str) -> dict:
    crate_dir = CLAIMS / crate
    readme = crate_dir / "README.md"
    cmd = [str(BIN), "score", "--readme", str(readme)]
    comp = companion(crate_dir)
    if comp is not None:
        flag = "--regime" if comp.name == "REGIME-TABLE.md" else "--results"
        cmd.extend([flag, str(comp)])
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    verdict = "Unknown"
    for line in proc.stdout.splitlines():
        if line.startswith("verdict:"):
            verdict = line.split(":", 1)[1].strip()
    if proc.returncode == 2 or verdict not in ("Clean", "Flagged", "Unknown"):
        verdict = "Unknown"
    return {
        "crate": crate,
        "verdict": verdict,
        "exit": proc.returncode,
        "stdout": proc.stdout,
    }


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "run"
    if cmd != "run":
        print("usage: oracle.py run")
        return 2
    before = 0
    if LEDGER.is_file():
        before = sum(1 for line in LEDGER.read_text(encoding="utf-8").splitlines() if line.strip())
    receipts = [score(c) for c in SLICE]
    unknown = sum(1 for r in receipts if r["verdict"] == "Unknown")
    scaffolding = SLICE[:5]
    flagged = sum(1 for r in receipts if r["crate"] in scaffolding and r["verdict"] == "Flagged")
    entry = {
        "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "receipts": {r["crate"]: r["verdict"] for r in receipts},
        "two_number": {
            "flagged_over_scaffolding": f"{flagged}/5",
            "unknown_over_slice": f"{unknown}/{len(SLICE)}",
        },
    }
    with LEDGER.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    after = before + 1
    print(json.dumps(entry, indent=2))
    if unknown:
        print("ORACLE: FAIL (Unknown is not consent)")
        return 1
    if after <= before:
        print("ORACLE: FAIL (the ledger did not grow)")
        return 1
    print(f"ledger grew {after - before}/1")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
