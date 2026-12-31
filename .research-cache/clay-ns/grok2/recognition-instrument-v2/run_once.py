#!/usr/bin/env python3
"""One recorded re-score and one live probe after the v2 hash."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import instrument_v2 as inst

ROOT = Path(__file__).resolve().parent
PREREG = ROOT / "PRE-REGISTRATION.md"
PREREG_HASH_FILE = ROOT / "PRE-REGISTRATION.sha256"
OUT = ROOT / "out"
PROTO = ROOT / "proto"
RECORDED_CANDIDATES = [
    ROOT.parents[3] / "rnd" / "dianoia-rooms-bridge" / "out" / "rows.jsonl",
    Path("/home/proart/projects/tripartite-lfm/.research-cache/rnd/dianoia-rooms-bridge/out/rows.jsonl"),
]


def die(msg: str, code: int = 2) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def find_recorded() -> Path:
    for p in RECORDED_CANDIDATES:
        if p.is_file():
            return p
    die("recorded bridge rows not found")
    raise AssertionError


def cargo_bin() -> Path:
    target = Path(os.environ.get("CARGO_TARGET_DIR", "/home/proart/tmp/recognition-instrument-v2-target"))
    return target / "release" / "recognition-v2"


def build() -> Path:
    env = os.environ.copy()
    env["TMPDIR"] = "/home/proart/tmp"
    env["CARGO_TARGET_DIR"] = str(
        Path(os.environ.get("CARGO_TARGET_DIR", "/home/proart/tmp/recognition-instrument-v2-target"))
    )
    subprocess.run(
        ["cargo", "build", "--release", "--offline"],
        cwd=PROTO,
        env=env,
        check=True,
    )
    binary = cargo_bin()
    if not binary.is_file():
        die(f"missing binary {binary}")
    return binary


def run_bin(binary: Path, mode: str, log_path: Path) -> None:
    env = os.environ.copy()
    env["TMPDIR"] = "/home/proart/tmp"
    with log_path.open("w", encoding="utf-8") as log:
        proc = subprocess.run(
            [str(binary), mode, "--prereg", str(PREREG), "--out", str(OUT)],
            cwd=ROOT,
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
    text = log_path.read_text(encoding="utf-8")
    print(text)
    if proc.returncode != 0:
        die(f"{mode} failed with {proc.returncode}")
    if inst.PREREG_SHA256 not in text:
        die(f"{mode} did not print the frozen prereg hash")


def main() -> None:
    os.environ["TMPDIR"] = "/home/proart/tmp"
    got = inst.sha256_file(PREREG)
    frozen = PREREG_HASH_FILE.read_text(encoding="utf-8").strip()
    if got != inst.PREREG_SHA256 or frozen != inst.PREREG_SHA256:
        die(f"prereg hash mismatch got={got} frozen={frozen} expected={inst.PREREG_SHA256}")
    print(f"prereg-sha256 {got}")

    recorded_path = find_recorded()
    recorded_hash = inst.sha256_file(recorded_path)
    if recorded_hash != inst.BRIDGE_ROWS_SHA256:
        die(f"recorded rows hash mismatch {recorded_hash}")
    print(f"recorded-rows-sha256 {recorded_hash} path {recorded_path}")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "replay").mkdir(parents=True, exist_ok=True)
    (OUT / "live").mkdir(parents=True, exist_ok=True)
    recorded_copy = OUT / "recorded-rows.jsonl"
    if recorded_copy.exists():
        die(f"{recorded_copy} already exists; archive before a continued run")
    shutil.copy2(recorded_path, recorded_copy)

    binary = build()
    run_bin(binary, "replay", OUT / "replay" / "run.txt")

    minds = inst.load_jsonl(OUT / "replay" / "minds.jsonl")
    writings = inst.load_jsonl(OUT / "replay" / "writings.jsonl")
    ident = inst.check_identities(minds)
    inst.dump_json(OUT / "replay" / "identity-check.json", ident)
    if not ident["ok"]:
        inst.dump_json(
            OUT / "score.json",
            {"claim": "InsufficientEvidence", "reason": "replay identity mismatch", "identity": ident},
        )
        die("InsufficientEvidence: replay identity prefixes do not match the recorded bridge")

    recorded = inst.load_jsonl(recorded_copy)
    replay_picks = inst.load_jsonl(OUT / "replay" / "replay-picks.jsonl")
    pick_check = inst.compare_replay_picks(recorded, replay_picks)
    inst.dump_json(OUT / "replay" / "pick-check.json", pick_check)
    print("replay-pick-check", json.dumps(pick_check, sort_keys=True))
    if not pick_check["ok"]:
        inst.dump_json(
            OUT / "score.json",
            {
                "claim": "InsufficientEvidence",
                "reason": "replay picks do not match recorded rows",
                "identity": ident,
                "pick_check": pick_check,
            },
        )
        die("InsufficientEvidence: replay did not reproduce recorded picks")

    rec = inst.score_recorded(recorded, minds, writings)
    annotated = rec.pop("annotated")
    inst.dump_json(OUT / "recorded-score.json", rec)
    with (OUT / "recorded-annotated.jsonl").open("w", encoding="utf-8") as fh:
        for row in annotated:
            fh.write(json.dumps(row, sort_keys=True) + "\n")

    print("## recorded re-score")
    for name, cell in rec["matrix"].items():
        print(
            f"{name} REF-v2 {inst.rate(cell['ref_v2'], cell['den'])} "
            f"v1-scoped {inst.rate(cell['v1_scoped'], cell['den'])} classes {cell['classes']}"
        )
    print(
        f"recorded separates {rec['separates']} "
        f"I-SAME-act1 {rec['i_same_act1']} I-SAME-all {rec['i_same_all']} I-FOREIGN {rec['i_foreign']}"
    )

    run_bin(binary, "live", OUT / "live" / "run.txt")
    live_rows = inst.load_jsonl(OUT / "live" / "rows.jsonl")
    live_writings = inst.load_jsonl(OUT / "live" / "writings.jsonl")
    live = inst.score_live(live_rows, live_writings)
    live_annotated = live.pop("annotated")
    inst.dump_json(OUT / "live-score.json", live)
    with (OUT / "live-annotated.jsonl").open("w", encoding="utf-8") as fh:
        for row in live_annotated:
            fh.write(json.dumps(row, sort_keys=True) + "\n")

    print("## live probe")
    print(
        f"eligible pairs {live['eligible_pairs']}/{live['scheduled_pairs']} "
        f"excluded {live['excluded_pairs']}/{live['scheduled_pairs']}"
    )
    print(
        f"I-SAME {inst.rate(live['same']['ref_v2'], live['same']['den'])} "
        f"v1 {inst.rate(live['same']['v1_scoped'], live['same']['den'])} "
        f"classes {live['same']['classes']}"
    )
    print(
        f"I-FOREIGN {inst.rate(live['foreign']['ref_v2'], live['foreign']['den'])} "
        f"v1 {inst.rate(live['foreign']['v1_scoped'], live['foreign']['den'])} "
        f"classes {live['foreign']['classes']}"
    )
    print(
        f"FROZEN-AUTHOR {inst.rate(live['frozen']['ref_v2'], live['frozen']['den'])} "
        f"classes {live['frozen']['classes']}"
    )
    print(
        f"live separates {live['separates']} dist_ok {live['dist_ok']} "
        f"I-SAME {live['i_same']} I-FOREIGN {live['i_foreign']}"
    )

    separates = bool(rec["separates"] and live["separates"])
    verdict = {
        "prereg_sha256": inst.PREREG_SHA256,
        "recorded_rows_sha256": recorded_hash,
        "identity": ident,
        "pick_check": pick_check,
        "recorded": rec,
        "live": live,
        "separates_both": separates,
        "claim": "SEPARATES" if separates else "DOES-NOT-SEPARATE",
    }
    inst.dump_json(OUT / "score.json", verdict)
    print("VERDICT", verdict["claim"])


if __name__ == "__main__":
    main()
