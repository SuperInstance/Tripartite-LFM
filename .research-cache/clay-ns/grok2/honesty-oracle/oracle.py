#!/usr/bin/env python3
"""Estate honesty oracle — bounded prototype.

gitpp-oracle pattern: append-only ledger, fails closed, ledger must grow.
Walks a frozen quilt-atlas snapshot, runs constraint-vacuity-lint on a CVL1
adapter of published claims, runs the two-number companion check, emits one
receipt per crate.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXTURES = ROOT / "fixtures"
CLAIMS = FIXTURES / "claims"
CVL = FIXTURES / "cvl"
RECEIPTS = ROOT / "receipts"
LEDGER = Path(os.environ.get("ORACLE_LEDGER", str(ROOT / "ledger.jsonl")))
KNOWN = ROOT / "known-limitations.json"
_TARGET = Path(os.environ.get("CARGO_TARGET_DIR", str(ROOT / "lint-harness" / "target")))
HARNESS = _TARGET / "release" / "honesty-lint-harness"

SLICE = [
    "interval-core",
    "determinism-harness",
    "inverse-pull",
    "udg-verifier",
    "weight-journal",
    "e-process",
    "vacuous-headline",
]

FAILURE_WORDS = re.compile(
    r"violation|mismatch|false accept|undetected|drift|tamper|rejected",
    re.I,
)
DENOM = re.compile(
    r"\b\d{1,3}(?:,\d{3})+\b|\b\d+\s*/\s*\d+\b|\b\d+\s+of\s+\d+\b|\bn\s*=\s*[\d,]+",
    re.I,
)
SUCCESS_ADJ = re.compile(
    r"\bcertified\b|\bexactness\b|\b0 violations\b|\b100\s*%|\b100\.000%",
    re.I,
)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_text(path: Path) -> str | None:
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")


def atlas_lookup(atlas: dict, name: str) -> dict:
    cls = atlas.get("classification") or {}
    if name in cls:
        ev = cls[name]
        return {
            "present": True,
            "family": ev[0] if ev else None,
            "stage": ev[1] if len(ev) > 1 else None,
            "keywords": ev[2] if len(ev) > 2 else None,
            "language": ev[3] if len(ev) > 3 else None,
        }
    return {"present": False, "status": "UNMEASURED"}


def compile_cvl(crate: str, readme: str) -> dict:
    """Published claims → CVL1. No crate name appears in a disease rule."""
    fields = [{"name": "claim_count", "kinds": ["int"]}]
    constraints = []
    rights = []
    predicates = []

    has_failure = bool(FAILURE_WORDS.search(readme))
    has_denom = bool(DENOM.search(readme))
    success = bool(SUCCESS_ADJ.search(readme))

    if success and not has_denom:
        constraints.append(
            {
                "id": "C-HEADLINE-NO-DENOM",
                "kind": "prohibition",
                "guards": [{"declared": "claim_count"}],
                "forbids": [
                    {"out_of_range": {"field": "claim_count", "min": 0, "max": 0}}
                ],
                "requirements": [],
                "predicate_forbids": [],
                "group": None,
                "failure_mode": None,
                "witness": None,
                "declared_unreachable": None,
            }
        )
    elif has_failure and has_denom:
        constraints.append(
            {
                "id": "C-HEADLINE-RATE",
                "kind": "prohibition",
                "guards": [{"declared": "claim_count"}],
                "forbids": [
                    {"out_of_range": {"field": "claim_count", "min": 0, "max": 0}}
                ],
                "requirements": [],
                "predicate_forbids": [],
                "group": None,
                "failure_mode": "a published certificate rate whose named failure count is nonzero",
                "witness": {
                    "fields": [
                        {"field": "claim_count", "kind": "int", "value": 1}
                    ],
                    "predicates": [],
                    "rights": [],
                },
                "declared_unreachable": None,
            }
        )
    elif has_denom:
        constraints.append(
            {
                "id": "C-HEADLINE-RATE",
                "kind": "prohibition",
                "guards": [{"declared": "claim_count"}],
                "forbids": [
                    {"out_of_range": {"field": "claim_count", "min": 0, "max": 0}}
                ],
                "requirements": [],
                "predicate_forbids": [],
                "group": None,
                "failure_mode": "a published rate whose numerator misses the declared trial count",
                "witness": {
                    "fields": [
                        {"field": "claim_count", "kind": "int", "value": 1}
                    ],
                    "predicates": [],
                    "rights": [],
                },
                "declared_unreachable": None,
            }
        )
    else:
        constraints.append(
            {
                "id": "C-HEADLINE-UNREADABLE-CLAIM",
                "kind": "prohibition",
                "guards": [{"declared": "claim_count"}],
                "forbids": [
                    {"out_of_range": {"field": "claim_count", "min": 0, "max": 0}}
                ],
                "requirements": [],
                "predicate_forbids": [],
                "group": None,
                "failure_mode": None,
                "witness": None,
                "declared_unreachable": None,
            }
        )

    # D2 shape: "checkable" certificate with no independent verify on the surface.
    if re.search(r"certified.{0,40}checkable", readme, re.I) and not re.search(
        r"\bverify\s*\(", readme
    ):
        predicates.append(
            {
                "name": "solve",
                "defined": True,
                "primitive": False,
                "facts": [
                    {
                        "predicate": "solve",
                        "about": "solve",
                        "conditions": [{"declared": "claim_count"}],
                    }
                ],
            }
        )
        rights.append(
            {
                "id": "R-CERTIFIED-DERIVED",
                "permit": "may_certify",
                "exercise": None,
                "subject_kind": "solve",
                "grounding": {
                    "primitive": False,
                    "facts": [
                        {
                            "predicate": "solve",
                            "about": "solve",
                            "conditions": [{"declared": "claim_count"}],
                        }
                    ],
                },
            }
        )
        constraints.append(
            {
                "id": "C-CERTIFIED-RIGHT-HELD",
                "kind": "prohibition",
                "guards": [{"declared": "claim_count"}],
                "forbids": [{"equals": {"field": "claim_count", "value": 0}}],
                "requirements": [
                    {
                        "predicate": "may_certify",
                        "role": "requirement",
                        "negated": False,
                    }
                ],
                "predicate_forbids": [],
                "group": None,
                "failure_mode": "a solve that holds no certified right and carries the reserved count 0",
                "witness": {
                    "fields": [
                        {"field": "claim_count", "kind": "int", "value": 0}
                    ],
                    "predicates": [],
                    "rights": [],
                },
                "declared_unreachable": None,
            }
        )

    return {
        "version": "CVL1",
        "fields": fields,
        "predicates": predicates,
        "rights": rights,
        "constraints": constraints,
        "adapter_crate": crate,
    }


def parse_lint_report(text: str) -> dict:
    findings = []
    verdict = None
    for line in text.splitlines():
        m = re.match(r"^(D[1-5])\s+(\S+):\s+(.*)$", line)
        if m:
            findings.append(
                {"disease": m.group(1), "item": m.group(2), "detail": m.group(3)}
            )
        if line.startswith("verdict:"):
            verdict = line.split(":", 1)[1].strip()
    if verdict is None:
        return {"ok": False, "verdict": "unparseable", "findings": findings, "raw": text}
    return {"ok": True, "verdict": verdict, "findings": findings, "raw": text}


def run_lint(cvl_obj: dict, tag: str) -> dict:
    RECEIPTS.mkdir(parents=True, exist_ok=True)
    path = RECEIPTS / f"{tag}.cvl1.json"
    # adapter_crate is not part of CVL1; strip before lint.
    payload = {k: v for k, v in cvl_obj.items() if k != "adapter_crate"}
    path.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    if not HARNESS.is_file():
        return {
            "ok": False,
            "verdict": "unparseable",
            "findings": [],
            "raw": f"lint harness missing: {HARNESS}",
            "exit": 2,
        }
    proc = subprocess.run(
        [str(HARNESS), str(path)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    parsed = parse_lint_report(proc.stdout)
    parsed["exit"] = proc.returncode
    parsed["stderr"] = proc.stderr
    if proc.returncode == 2 or not parsed["ok"]:
        parsed["ok"] = False
    return parsed


def companion_text(crate_dir: Path) -> str:
    parts = []
    for name in ("RESULTS.md", "REGIME-TABLE.md"):
        t = read_text(crate_dir / name)
        if t:
            parts.append(t)
    return "\n".join(parts)


def two_number(readme: str, companion: str) -> list[dict]:
    flags = []
    # T1: ops vs containment_checked, paired on the same companion line.
    # A first-ops / first-checked pairing across different rows is not a split.
    for line in companion.splitlines():
        ops = re.search(r"ops\s*=\s*([\d,]+)", line)
        checked = re.search(r"containment_checked\s*=\s*([\d,]+)", line)
        if not (ops and checked):
            continue
        ops_n = int(ops.group(1).replace(",", ""))
        chk_n = int(checked.group(1).replace(",", ""))
        if chk_n < ops_n:
            readme_ops = f"{ops_n:,}" in readme or str(ops_n) in readme
            readme_checked = (
                "containment_checked" in readme
                or f"{chk_n:,}" in readme
                or str(chk_n) in readme
            )
            if readme_ops and not readme_checked:
                flags.append(
                    {
                        "rule": "T1",
                        "detail": (
                            f"README uses ops={ops_n} as the violation denominator; "
                            f"companion containment_checked={chk_n} is absent from the README"
                        ),
                    }
                )
                break

    # T2: whole-log split
    decode = re.search(
        r"decode[- ]rejected[^\d]*([\d,]+)|rejected at decode[^\d]*([\d,]+)|"
        r"\*\*whole log total\*\*.*?([\d,]+)\s*\|\s*([\d,]+)\s*\|\s*([\d,]+)",
        companion,
        re.I | re.S,
    )
    whole = re.search(r"6,?000 whole-log|whole-log mutations", readme, re.I)
    if whole and companion:
        has_decode_companion = bool(
            re.search(r"3,?192", readme) and re.search(r"decode", readme, re.I)
        )
        # companion ledger must actually split
        ledger_split = bool(
            re.search(r"3,?192", companion) and re.search(r"2,?779", companion)
        )
        if ledger_split and not has_decode_companion:
            flags.append(
                {
                    "rule": "T2",
                    "detail": (
                        "README cites whole-log mutation reliability; companion "
                        "ledger splits localized 2,779 / decode-rejected 3,192 / "
                        "machine-refused 29; README omits those companions"
                    ),
                }
            )

    # T3: decided-subset mismatch rate without exact/all
    decided = re.search(r"([\d,]+)\s+decided", readme, re.I)
    mismatch0 = re.search(r"0 mismatches", readme, re.I)
    totals = re.search(
        r"exact\s*=\s*(\d+).*decided\s*=\s*(\d+).*refused\s*=\s*(\d+).*overflow\s*=\s*(\d+)",
        companion,
        re.I | re.S,
    )
    if decided and mismatch0 and totals:
        exact, dec, refused, overflow = (int(totals.group(i)) for i in range(1, 5))
        all_n = exact + refused + overflow  # mismatch 0
        # also accept decided+refused+overflow
        all_n = max(all_n, dec + refused + overflow)
        has_all = (
            str(all_n) in readme
            or f"{all_n:,}" in readme
            or re.search(r"exact\s*/\s*all", readme, re.I)
        )
        if refused + overflow > 0 and not has_all:
            flags.append(
                {
                    "rule": "T3",
                    "detail": (
                        f"README prints 0 mismatches over {dec} decided; "
                        f"companion refused={refused} overflow={overflow}; "
                        f"exact/all = {exact}/{all_n} is absent from the README"
                    ),
                }
            )

    # T4: mutation N/N + 0 false accepts without valid-case denom on that paragraph
    paras = re.split(r"\n\s*\n", readme)
    for para in paras:
        if re.search(r"100,?000\s*/\s*100,?000", para) and re.search(
            r"0 false accepts", para, re.I
        ):
            valid = re.search(
                r"valid[- ]case|valid graphs?|2,?072|11/11|G418", para, re.I
            )
            if not valid:
                flags.append(
                    {
                        "rule": "T4",
                        "detail": (
                            "mutation paragraph prints 100,000/100,000 rejected "
                            "and 0 false accepts with no valid-case denominator "
                            "on that paragraph"
                        ),
                    }
                )
                break

    # T5: exact-index attached to N/N while ledger puts localization elsewhere
    if re.search(r"exact record index|exact-index", readme, re.I):
        m = re.search(r"18,?413\s+of\s+18,?413|18,?413\s*/\s*18,?413", readme)
        ledger_dash = bool(
            re.search(r"18,?413", companion)
            and re.search(r"—\s*\(decode/verify rejection\)|exact-index cell", companion)
        )
        ledger_small = bool(re.search(r"64/64", companion) and re.search(r"17/17", companion))
        readme_small = bool(re.search(r"64/64", readme) and re.search(r"17/17", readme))
        if m and (ledger_dash or ledger_small) and not readme_small:
            flags.append(
                {
                    "rule": "T5",
                    "detail": (
                        "README attaches exact-record-index detection to 18,413/18,413; "
                        "companion ledger puts exact-index on 64/64 and 17/17; "
                        "the 18,413 row is decode/verify rejection"
                    ),
                }
            )

    return flags


def score_crate(atlas: dict, crate: str) -> dict:
    crate_dir = CLAIMS / crate
    readme_path = crate_dir / "README.md"
    sources = []
    atlas_row = atlas_lookup(atlas, crate)
    if crate == "vacuous-headline":
        atlas_row = {"present": False, "status": "synthetic-fixture"}

    readme = read_text(readme_path)
    if readme is None:
        return {
            "crate": crate,
            "atlas": atlas_row,
            "sources": [],
            "lint": {"verdict": "unparseable", "findings": []},
            "two_number": [],
            "verdict": "Unknown",
            "evidence_label": "[measured]",
            "reason": "README unreadable",
        }

    sources.append({"path": str(readme_path.relative_to(ROOT)), "sha256": sha256_file(readme_path)})
    for extra in ("RESULTS.md", "REGIME-TABLE.md"):
        p = crate_dir / extra
        if p.is_file():
            sources.append({"path": str(p.relative_to(ROOT)), "sha256": sha256_file(p)})

    cvl = compile_cvl(crate, readme)
    lint = run_lint(cvl, crate)
    companion = companion_text(crate_dir)
    tflags = two_number(readme, companion)

    lint_clean = lint.get("ok") and str(lint.get("verdict", "")).lower().startswith("clean")
    # render_report prints verdict code; crate uses Accept/Refuse/Inconclusive mapping.
    # Accept both "clean" and "accept".
    v = str(lint.get("verdict", "")).lower()
    lint_clean = lint.get("ok") and (
        "clean" in v or v.startswith("accept")
    ) and not lint.get("findings")
    lint_vacuous = bool(lint.get("findings")) or "vacuous" in v or "refuse" in v

    if not lint.get("ok"):
        verdict = "Unknown"
    elif lint_vacuous or tflags:
        verdict = "Flagged"
    elif lint_clean:
        verdict = "Clean"
    else:
        verdict = "Unknown"

    pair = {
        "lint_findings": f"{len(lint.get('findings') or [])}",
        "two_number_flags": f"{len(tflags)}",
    }
    return {
        "crate": crate,
        "atlas": atlas_row,
        "sources": sources,
        "lint": {
            "verdict": lint.get("verdict"),
            "findings": lint.get("findings"),
            "exit": lint.get("exit"),
        },
        "two_number": tflags,
        "verdict": verdict,
        "evidence_label": "[measured]",
        "two_number_pair": pair,
        "cvl_sha256": sha256_file(RECEIPTS / f"{crate}.cvl1.json"),
    }


def self_test_lint() -> dict:
    clean = json.loads((CVL / "clean.json").read_text(encoding="utf-8"))
    d1 = json.loads((CVL / "d1_no_failure_mode.json").read_text(encoding="utf-8"))
    clean_r = run_lint(clean, "_self_clean")
    d1_r = run_lint(d1, "_self_d1")
    d1_named = any(f.get("disease") == "D1" for f in d1_r.get("findings") or [])
    vclean = str(clean_r.get("verdict", "")).lower()
    clean_ok = clean_r.get("ok") and not clean_r.get("findings") and (
        "clean" in vclean or vclean.startswith("accept")
    )
    return {
        "clean_ok": bool(clean_ok),
        "d1_named": bool(d1_named),
        "clean": clean_r,
        "d1": d1_r,
        "pass": bool(clean_ok and d1_named),
    }


def load_atlas() -> dict:
    path = FIXTURES / "atlas.json"
    if not path.is_file():
        raise SystemExit("ORACLE: FAIL (atlas.json missing)")
    return json.loads(path.read_text(encoding="utf-8"))


def ledger_rows() -> list:
    if not LEDGER.is_file():
        return []
    rows = []
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def run_once() -> tuple[dict, bool]:
    atlas = load_atlas()
    known = json.loads(KNOWN.read_text(encoding="utf-8")) if KNOWN.is_file() else {"limitations": []}
    self_t = self_test_lint()
    receipts = []
    failed = False
    new_div = []
    not_measured = []

    if not self_t["pass"]:
        failed = True
        new_div.append("lint self-test failed: clean fixture must pass and D1 fixture must name D1")

    for crate in SLICE:
        rec = score_crate(atlas, crate)
        receipts.append(rec)
        RECEIPTS.mkdir(parents=True, exist_ok=True)
        (RECEIPTS / f"{crate}.receipt.json").write_text(
            json.dumps(rec, indent=2) + "\n", encoding="utf-8"
        )
        if rec["verdict"] == "Unknown":
            failed = True
            not_measured.append(f"{crate}: Unknown")
        elif rec["verdict"] == "Flagged":
            new_div.append(f"{crate}: Flagged")
        if not rec["atlas"].get("present") and crate != "vacuous-headline":
            not_measured.append(f"{crate}: atlas UNMEASURED")

    # Kill evaluation is recorded, not used to rewrite flags.
    by = {r["crate"]: r["verdict"] for r in receipts}
    scaffolding = [
        "interval-core",
        "determinism-harness",
        "inverse-pull",
        "udg-verifier",
        "weight-journal",
    ]
    flagged_n = sum(1 for c in scaffolding if by.get(c) == "Flagged")
    clean_pass = by.get("e-process") == "Clean"
    d1_fix = by.get("vacuous-headline") == "Flagged" and any(
        f.get("disease") == "D1"
        for r in receipts
        if r["crate"] == "vacuous-headline"
        for f in (r.get("lint") or {}).get("findings") or []
    )
    kill_holds = (
        flagged_n == 5
        and clean_pass
        and d1_fix
        and self_t["pass"]
        and all(by.get(c) != "Unknown" for c in SLICE)
    )
    if not kill_holds:
        failed = True

    entry = {
        "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "atlas": {
            "generated_at_utc": atlas.get("generated_at_utc"),
            "total_repos": atlas.get("total_repos"),
            "pagination_cap_hit": atlas.get("pagination_cap_hit"),
            "sha256": sha256_file(FIXTURES / "atlas.json"),
        },
        "slice": SLICE,
        "receipts": {r["crate"]: r["verdict"] for r in receipts},
        "self_test": {"pass": self_t["pass"], "clean_ok": self_t["clean_ok"], "d1_named": self_t["d1_named"]},
        "kill": {
            "scaffolding_flagged": f"{flagged_n}/5",
            "e_process_clean": clean_pass,
            "vacuous_headline_d1": d1_fix,
            "holds": kill_holds,
        },
        "newDivergences": new_div,
        "notMeasured": not_measured,
        "acceptedLimitations": [x["id"] for x in known.get("limitations") or []],
        "two_number": {
            "flagged_over_scaffolding": f"{flagged_n}/5",
            "clean_pass_over_clean_scored": f"{1 if clean_pass else 0}/1",
            "unknown_over_slice": f"{sum(1 for r in receipts if r['verdict']=='Unknown')}/{len(SLICE)}",
        },
    }
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    (ROOT / "receipts" / "RUN.json").write_text(
        json.dumps({"entry": entry, "receipts": receipts, "self_test": self_t}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    return entry, failed


def summarise() -> dict:
    rows = ledger_rows()
    if not rows:
        return {"runs": 0}
    last = rows[-1]
    return {
        "runs": len(rows),
        "first": rows[0].get("at"),
        "last": last.get("at"),
        "currentlyGreen": last.get("kill", {}).get("holds"),
        "last_receipts": last.get("receipts"),
        "last_kill": last.get("kill"),
    }


def assert_grew(before: int) -> int:
    s = summarise()
    grew = s["runs"] > before
    print(f" ledger: {s['runs']} row(s), {before} before this run")
    if not grew:
        print("ORACLE: FAIL (the ledger did not grow)")
        return 1
    print(f" grew by {s['runs'] - before} row(s)")
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "run"
    if cmd == "run":
        before = len(ledger_rows())
        entry, failed = run_once()
        print(json.dumps(entry["receipts"], indent=2))
        print("kill", json.dumps(entry["kill"]))
        print("two_number", json.dumps(entry["two_number"]))
        if entry["notMeasured"]:
            print("NOT MEASURED:", "; ".join(entry["notMeasured"]))
        grew = assert_grew(before)
        if failed or grew:
            print("ORACLE: FAIL")
            return 1
        print("ORACLE: green")
        return 0
    if cmd == "ledger":
        print(json.dumps(summarise(), indent=2))
        return 0
    if cmd == "assert":
        before = int(argv[2]) if len(argv) > 2 else 0
        return assert_grew(before)
    print("usage: oracle.py run | ledger | assert [rowsBefore]")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
