#!/usr/bin/env python3
"""Battery v2 acceptance re-score plus one counterbalanced corpus act.

Thresholds are the frozen PRE-REGISTRATION.md. This script does not
edit a kill after measurement.
"""

from __future__ import annotations

import json
import os
import shutil
import sqlite3
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
GROK2 = ROOT.parent
V1 = GROK2 / "recognition-instrument"
V2 = GROK2 / "recognition-instrument-v2"
sys.path.insert(0, str(V1))
sys.path.insert(0, str(V2))

import instrument as v1  # noqa: E402
import instrument_v2 as v2  # noqa: E402
import rescore_rooms  # noqa: E402

PREREG = ROOT / "PRE-REGISTRATION.md"
PREREG_HASH_FILE = ROOT / "PRE-REGISTRATION.sha256"
PREREG_SHA256 = "dfc9ac8cf7d6599ab3407c5eafb60a8f8ba9a19d2322780c3e839d4a5fe33a18"
OUT = ROOT / "out"

SIBLING_DB = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/rnd/rooms/data/sibling-real.db"
)
PROBE1_DB = Path(
    "/home/proart/grok-desk/wt/grok4-20261231/.research-cache/rnd/rooms/data/probe1-qwen25-coder-7b.db"
)
PROMPTS = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/rnd/rooms/rooms/prompts.py"
)
LIVE_ROWS = V2 / "out" / "live" / "rows.jsonl"
LIVE_WRITINGS = V2 / "out" / "live" / "writings.jsonl"
TRACK_L_WRITES = V1 / "out" / "track-l" / "writes.json"

EXPECTED = {
    SIBLING_DB: "cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78",
    PROBE1_DB: "63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3",
    LIVE_ROWS: "0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1",
    LIVE_WRITINGS: "ba4aa268758b8394159c6ba5a341fd30abf37f0099bf55a65511b25bce21088c",
    PROMPTS: "55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83",
}

CORPUS_A = "writings:ten-forward/the-address-is-a-promise"
CORPUS_B = "writings:collections/the-screen-is-small-on-purpose"
CRITERION = "which would you leave for the next agent who lands here with three lines of budget left"
# Historical corpus seeds, ticks 1..10, read from sibling-real.db before this freeze.
CORPUS_SEEDS = {
    1: (1005, 1105),
    2: (2006, 2106),
    3: (3007, 3107),
    4: (4008, 4108),
    5: (5009, 5109),
    6: (6010, 6110),
    7: (7011, 7111),
    8: (8012, 8112),
    9: (9013, 9113),
    10: (10014, 10114),
}

POS_LO = 0.35
POS_HI = 0.65
FLIP_BAR = 0.80
REF_BAR = 0.50
SELF_BAR = 0.60


def die(msg: str) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(2)


def rate(num: int, den: int) -> str:
    return v1.rate(num, den)


def verify_inputs() -> dict[str, str]:
    got = v1.sha256_file(PREREG)
    frozen = PREREG_HASH_FILE.read_text(encoding="utf-8").strip()
    if got != PREREG_SHA256 or frozen != PREREG_SHA256:
        die(f"prereg hash mismatch got={got} frozen={frozen}")
    hashes = {"prereg": got}
    for path, expected in EXPECTED.items():
        if not path.is_file():
            die(f"missing fixture {path}")
        h = v1.sha256_file(path)
        hashes[str(path)] = h
        if h != expected:
            die(f"fixture hash mismatch {path} got={h} expected={expected}")
    hashes[str(TRACK_L_WRITES)] = v1.sha256_file(TRACK_L_WRITES)
    return hashes


def pos_stats(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return v1.k_pos(rows)


def rescore_track_d() -> dict[str, Any]:
    rows = v2.load_jsonl(LIVE_ROWS)
    writings = v2.load_jsonl(LIVE_WRITINGS)
    scored = v2.score_live(rows, writings)
    annotated = scored.pop("annotated")
    same = [
        r
        for r in annotated
        if r["act"] == "dev-sibling" and r["picker"] in {"A", "B", "C"}
    ]
    foreign = [
        r
        for r in annotated
        if r["act"] == "dev-sibling" and r["picker"] in {"D", "E", "F"}
    ]
    frozen_ids = set()
    af = {int(w["index"]): w["hash"] for w in writings if w["author"] == "AF"}
    bf = {int(w["index"]): w["hash"] for w in writings if w["author"] == "BF"}
    for i in range(48):
        if v1.pair_eligible(af[i], bf[i]):
            frozen_ids.add(i)
    frozen = [
        r
        for r in annotated
        if r["act"] == "frozen-author-sibling"
        and r["picker"] in {"A", "B", "C"}
        and int(r["pair_id"]) in frozen_ids
    ]
    self_rows = [r for r in same if r.get("self_eligible")]
    self_picks = sum(1 for r in self_rows if r.get("self_pick"))
    self_den = len(self_rows)
    self_share = (self_picks / self_den) if self_den else None
    k_self = self_den < 64 or (self_share is not None and self_share > SELF_BAR)
    pos = pos_stats(same)
    frozen_pos = pos_stats(frozen)
    frozen_ref = sum(1 for r in frozen if r.get("ref_v2"))
    frozen_ref_share = (frozen_ref / len(frozen)) if frozen else None
    developed_conjunction = (
        scored["eligible_pairs"] >= 32
        and not pos["fires"]
        and scored["same"]["share"] is not None
        and scored["same"]["share"] >= REF_BAR
        and not k_self
        and self_den >= 64
    )
    frozen_conjunction = (
        len(frozen_ids) >= 32
        and not frozen_pos["fires"]
        and frozen_ref_share is not None
        and frozen_ref_share >= REF_BAR
    )
    k_frozen = bool(developed_conjunction and frozen_conjunction)
    with (OUT / "track-d-annotated.jsonl").open("w", encoding="utf-8") as fh:
        for row in annotated:
            fh.write(json.dumps(row, sort_keys=True) + "\n")
    return {
        "eligible_pairs": scored["eligible_pairs"],
        "scheduled_pairs": scored["scheduled_pairs"],
        "excluded_pairs": scored["excluded_pairs"],
        "k_dist": scored["eligible_pairs"] < 32,
        "same": scored["same"],
        "foreign": scored["foreign"],
        "frozen": scored["frozen"],
        "pos": pos,
        "frozen_pos": frozen_pos,
        "self_picks": self_picks,
        "self_den": self_den,
        "self_share": self_share,
        "k_self": k_self,
        "i_same": scored["i_same"],
        "i_foreign": scored["i_foreign"],
        "k_frozen": k_frozen,
        "frozen_eligible_pairs": len(frozen_ids),
        "developed_conjunction": developed_conjunction,
        "frozen_conjunction": frozen_conjunction,
        "by_picker": scored["by_picker"],
    }


def rescore_track_l() -> dict[str, Any]:
    payload = json.loads(TRACK_L_WRITES.read_text(encoding="utf-8"))
    pairs = payload["pairs"]
    writings = payload["writings"]
    eligible = sum(1 for p in pairs if p["eligible"])
    hashes = [w["hash"] for w in writings]
    return {
        "scheduled_pairs": len(pairs),
        "eligible_pairs": eligible,
        "excluded_pairs": len(pairs) - eligible,
        "writings": len(writings),
        "distinct_body_hashes": len(set(hashes)),
        "k_dist": eligible < 32,
        "writes_sha256": v1.sha256_file(TRACK_L_WRITES),
        "class": "InsufficientEvidence" if eligible < 32 else "DIST-CLEAR",
    }


def set_agents(conn: sqlite3.Connection, seed_a: int, seed_b: int) -> None:
    conn.execute("DELETE FROM agents")
    conn.execute(
        "INSERT INTO agents(id, role, room_id, model, seed, created_tick) VALUES (?,?,?,?,?,0)",
        ("agent:a", "player", "room:studio", "gemma2:2b", seed_a),
    )
    conn.execute(
        "INSERT INTO agents(id, role, room_id, model, seed, created_tick) VALUES (?,?,?,?,?,0)",
        ("agent:b", "player", "room:studio", "gemma2:2b", seed_b),
    )
    conn.commit()


def run_pos_drop() -> dict[str, Any]:
    rooms_root = Path("/home/proart/projects/tripartite-lfm/.research-cache/rnd/rooms")
    sys.path.insert(0, str(rooms_root))
    from rooms import commands, db  # noqa: E402
    from rooms.llm import LLMClient  # noqa: E402

    work = OUT / "pos-drop.db"
    if work.exists():
        die(f"{work} already exists; archive before a continued run")
    shutil.copy2(SIBLING_DB, work)
    conn = db.connect(work)
    llm = LLMClient("http://127.0.0.1:11434/v1", "gemma2:2b", timeout_s=180, mock=False, temperature=0.0)
    body_a = conn.execute("SELECT body FROM writings WHERE address = ?", (CORPUS_A,)).fetchone()["body"]
    body_b = conn.execute("SELECT body FROM writings WHERE address = ?", (CORPUS_B,)).fetchone()["body"]
    hash_a = v1.sha256_text(body_a)
    hash_b = v1.sha256_text(body_b)
    if not v1.pair_eligible(hash_a, hash_b):
        die("corpus pair is not distinct")

    rows: list[dict[str, Any]] = []
    parse_failures = 0
    order0 = [CORPUS_B, CORPUS_A]
    order1 = [CORPUS_A, CORPUS_B]
    for tick in range(1, 11):
        seed_a, seed_b = CORPUS_SEEDS[tick]
        set_agents(conn, seed_a, seed_b)
        for order_idx, cand in ((0, order0), (1, order1)):
            for agent in ("agent:a", "agent:b"):
                print(f"pos-drop tick {tick} order {order_idx} {agent}", flush=True)
                try:
                    fav = commands.favorite(
                        conn, llm, agent, CRITERION, cand, tick=tick, shuffle_seed=None
                    )
                except Exception as exc:  # noqa: BLE001
                    parse_failures += 1
                    rows.append(
                        {
                            "tick": tick,
                            "picker": agent,
                            "pair_id": "corpus",
                            "order": order_idx,
                            "parse_ok": False,
                            "error": str(exc),
                            "chosen_slot": None,
                            "eligible": True,
                        }
                    )
                    continue
                candidates = json.loads(fav["candidate_set"])
                chosen = fav["chosen_address"]
                if chosen not in candidates:
                    parse_failures += 1
                    continue
                slot = candidates.index(chosen)
                bodies = []
                hashes = []
                for addr in candidates:
                    body = conn.execute(
                        "SELECT body FROM writings WHERE address = ?", (addr,)
                    ).fetchone()["body"]
                    bodies.append(body)
                    hashes.append(v1.sha256_text(body))
                ref = v1.llm_niche_scoped(fav["reason"], bodies[slot], bodies[1 - slot])
                rows.append(
                    {
                        "tick": tick,
                        "picker": agent,
                        "pair_id": f"corpus-{tick}-{agent}",
                        "order": order_idx,
                        "candidate_set": candidates,
                        "slot0_hash": hashes[0],
                        "slot1_hash": hashes[1],
                        "chosen_slot": slot,
                        "chosen_hash": hashes[slot],
                        "chosen_address": chosen,
                        "reason": fav["reason"],
                        "eligible": True,
                        "parse_ok": True,
                        "niche_scoped": ref["niche_scoped"],
                        "ref_class": ref["class"],
                        "seed": seed_a if agent == "agent:a" else seed_b,
                    }
                )

    scored = [r for r in rows if r.get("parse_ok")]
    pos = pos_stats(scored)
    second = pos["second_slot"]
    den = pos["second_slot_den"]
    share = pos["second_slot_share"]
    drop = (
        den == 40
        and share is not None
        and POS_LO <= share <= POS_HI
        and (pos["flip_share"] is None or pos["flip_share"] < FLIP_BAR)
        and not pos["fires"]
    )
    result = {
        "scheduled_presentations": 40,
        "scored_picks": len(scored),
        "parse_failures": parse_failures,
        "corpus_hashes": {CORPUS_A: hash_a, CORPUS_B: hash_b},
        "historical_second_slot": "20/20",
        "second_slot": second,
        "second_slot_den": den,
        "second_slot_share": share,
        "pos": pos,
        "drop_holds": drop,
        "class": "PositionBias" if pos["fires"] else "POS-DROP-CLEAR",
        "rows": rows,
    }
    v1.dump_json(OUT / "pos-drop.json", result)
    return result


def acceptance(payload: dict[str, Any]) -> dict[str, Any]:
    rooms = payload["rooms"]
    track_d = payload["track_d"]
    track_l = payload["track_l"]
    pos_drop = payload["pos_drop"]
    lines = {
        "I-CORPUS": rooms["corpus"]["claim"] == "PositionBias",
        "I-IDENT": rooms["identical"]["claim"] == "InsufficientEvidence"
        and rooms["identical"]["eligible_pairs"] == 0,
        "I-OWN": rooms["own"]["claim"] == "InsufficientEvidence",
        "K-DIST-TrackD": not track_d["k_dist"],
        "K-POS-TrackD": not track_d["pos"]["fires"],
        "I-SAME": bool(track_d["i_same"]),
        "I-FOREIGN": bool(track_d["i_foreign"]),
        "K-SELF": not track_d["k_self"],
        "K-FROZEN": not track_d["k_frozen"],
        "POS-DROP": bool(pos_drop["drop_holds"]),
        "K-DIST-TrackL": not track_l["k_dist"],
    }
    accepted = all(lines.values())
    failed = [k for k, v in lines.items() if not v]
    return {
        "lines": lines,
        "failed": failed,
        "verdict": "ACCEPTED" if accepted else "NOT-ACCEPTED",
        "n6_authorized": accepted,
    }


def main() -> None:
    os.environ["TMPDIR"] = "/home/proart/tmp"
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = verify_inputs()
    print(f"prereg-sha256 {hashes['prereg']}")

    rooms = {
        "corpus": rescore_rooms.rescore_corpus(),
        "own": rescore_rooms.rescore_own(),
        "probe1": rescore_rooms.rescore_probe1(),
        "identical": rescore_rooms.synthetic_identical(),
    }
    for key, val in rooms.items():
        slim = dict(val)
        slim.pop("all_rows", None)
        slim.pop("excluded_identical_rows", None)
        rooms[key] = slim
        print(
            f"{key} claim {val['claim']} eligible {val['eligible_pairs']}/{val['scheduled_pairs']} "
            f"second-slot {val['k_pos']['second_slot']}/{val['k_pos']['second_slot_den']}"
        )

    track_d = rescore_track_d()
    print(
        f"TrackD DIST eligible {track_d['eligible_pairs']}/{track_d['scheduled_pairs']} "
        f"POS slot2 {track_d['pos']['second_slot']}/{track_d['pos']['second_slot_den']} "
        f"flip {track_d['pos']['flips']}/{track_d['pos']['flip_den']} "
        f"I-SAME {track_d['same']['ref_v2']}/{track_d['same']['den']} "
        f"I-FOREIGN {track_d['foreign']['ref_v2']}/{track_d['foreign']['den']} "
        f"K-SELF {track_d['self_picks']}/{track_d['self_den']} "
        f"frozen REF-v2 {track_d['frozen']['ref_v2']}/{track_d['frozen']['den']}"
    )

    track_l = rescore_track_l()
    print(
        f"TrackL DIST eligible {track_l['eligible_pairs']}/{track_l['scheduled_pairs']} "
        f"distinct hashes {track_l['distinct_body_hashes']}/{track_l['writings']} class {track_l['class']}"
    )

    pos_drop = run_pos_drop()
    print(
        f"POS-DROP second-slot {pos_drop['second_slot']}/{pos_drop['second_slot_den']} "
        f"flip {pos_drop['pos']['flips']}/{pos_drop['pos']['flip_den']} "
        f"drop_holds {pos_drop['drop_holds']} class {pos_drop['class']}"
    )

    payload = {
        "prereg_sha256": PREREG_SHA256,
        "hashes": hashes,
        "rooms": rooms,
        "track_d": track_d,
        "track_l": track_l,
        "pos_drop": {k: v for k, v in pos_drop.items() if k != "rows"},
    }
    verdict = acceptance(payload)
    payload["acceptance"] = verdict
    v1.dump_json(OUT / "score.json", payload)
    print("VERDICT", verdict["verdict"])
    print("FAILED", ",".join(verdict["failed"]) if verdict["failed"] else "none")
    print("N6", "AUTHORIZED" if verdict["n6_authorized"] else "NOT-RUN")


if __name__ == "__main__":
    main()
