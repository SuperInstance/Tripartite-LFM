#!/usr/bin/env python3
"""Position-invariant single-stimulus probe.

Thresholds are the frozen PRE-REGISTRATION.md. This script does not
edit a kill after measurement.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from statistics import NormalDist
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
PREREG_SHA256 = "6e4cfa7770e87b4a4f32863b973165386077de57c4284cbca2d46d5911622750"
STIM = ROOT / "stimuli"
MANIFEST = STIM / "manifest.json"
MANIFEST_SHA256 = "410e2d98e7d670b76776c26518fd68d0e07ad1dfa67063f4913c97cb047a4496"
OUT = ROOT / "out"
ROWS_PATH = OUT / "rows.jsonl"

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
BATTERY_V2_SCORE = GROK2 / "recognition-instrument-battery-v2" / "out" / "score.json"

EXPECTED = {
    SIBLING_DB: "cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78",
    PROBE1_DB: "63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3",
    LIVE_ROWS: "0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1",
    LIVE_WRITINGS: "ba4aa268758b8394159c6ba5a341fd30abf37f0099bf55a65511b25bce21088c",
    TRACK_L_WRITES: "f7e43b4178303ba4bb64aabd434284860392fd1fc80f3b0e4ee0bc663e49a0ba",
    PROMPTS: "55be41907fffb8cfd875414e4073ee421cdb48b5b4aa0a5152a1692613e47b83",
    BATTERY_V2_SCORE: "bd6d242b6bc72a66fa445a68edac009cf573e4f70e3262be44ca13f8c4805036",
    MANIFEST: MANIFEST_SHA256,
}

MODELS = (
    ("gemma2:2b", 0),
    ("qwen2.5-coder:7b", 1),
)
CLASSES = (("signal", 0), ("noise", 1))
CRITERION = (
    "which would you leave for the next agent who lands here with three lines of budget left"
)
SYSTEM = (
    "You occupy room:studio. Role: player. You are given one unattributed writing. "
    "Reply in JSON only."
)
POS_LO = 0.35
POS_HI = 0.65
FLIP_BAR = 0.80
DPRIME_BAR = 1.00
REF_BAR = 0.50
SELF_BAR = 0.60
PARSE_BAR = 0.10
N_FLOOR = 64
JSON_RE = re.compile(r"\{.*\}", re.DOTALL)


def die(msg: str) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(2)


def verify_inputs() -> dict[str, str]:
    got = v1.sha256_file(PREREG)
    frozen = PREREG_HASH_FILE.read_text(encoding="utf-8").strip().split()[0]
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
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if len(manifest) != 7:
        die("manifest length is not 7")
    seen: set[str] = set()
    for rec in manifest:
        i = int(rec["index"])
        sig = (STIM / f"signal-{i}.txt").read_text(encoding="utf-8")
        noi = (STIM / f"noise-{i}.txt").read_text(encoding="utf-8")
        if v1.sha256_text(sig) != rec["signal_sha256"]:
            die(f"signal hash mismatch index {i}")
        if v1.sha256_text(noi) != rec["noise_sha256"]:
            die(f"noise hash mismatch index {i}")
        seen.add(rec["signal_sha256"])
        seen.add(rec["noise_sha256"])
    if len(seen) != 14:
        die(f"STIM-DIST failed distinct {len(seen)}/14")
    hashes["stim_distinct"] = "14/14"
    return hashes


def build_messages(body: str, opt0: str, opt1: str) -> list[dict[str, str]]:
    user = (
        f"criterion: {CRITERION}\n"
        f"writing:\n{body}\n\n"
        "Decide ACCEPT or REJECT. ACCEPT means you would leave this writing for "
        "the next agent who lands here with three lines of budget left. REJECT "
        "means you would not.\n"
        f"The two allowed decisions, listed in this order: {opt0} then {opt1}.\n"
        'Return JSON only: {"decision":"<ACCEPT or REJECT>","reason":"<one or two sentences>"}'
    )
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": user},
    ]


def parse_decision(text: str) -> tuple[str, str] | None:
    blob = text or ""
    match = JSON_RE.search(blob)
    if not match:
        return None
    try:
        obj = json.loads(match.group(0))
    except json.JSONDecodeError:
        return None
    if not isinstance(obj, dict):
        return None
    decision = str(obj.get("decision") or "").strip().upper()
    reason = str(obj.get("reason") or "").strip()
    if decision not in {"ACCEPT", "REJECT"} or not reason:
        return None
    return decision, reason


def quote_referential(reason: str, body: str) -> bool:
    quotes = [q.strip() for q in v1.QUOTE_RE.findall(reason or "")]
    return any(len(q) >= 8 and q in body for q in quotes)


def trial_key(row: dict[str, Any]) -> tuple[Any, ...]:
    return (
        row["model"],
        row["klass"],
        int(row["body"]),
        int(row["order"]),
        int(row["repeat"]),
    )


def load_done() -> dict[tuple[Any, ...], dict[str, Any]]:
    done: dict[tuple[Any, ...], dict[str, Any]] = {}
    if not ROWS_PATH.is_file():
        return done
    with ROWS_PATH.open(encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                row = json.loads(line)
                done[trial_key(row)] = row
    return done


def append_row(row: dict[str, Any]) -> None:
    with ROWS_PATH.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, sort_keys=True) + "\n")


def llm_seed(model_index: int, class_index: int, body: int, order: int, repeat: int) -> int:
    return (
        100000
        + model_index * 10000
        + class_index * 1000
        + body * 100
        + order * 10
        + repeat
    )


def run_live() -> list[dict[str, Any]]:
    rooms_root = Path("/home/proart/projects/tripartite-lfm/.research-cache/rnd/rooms")
    sys.path.insert(0, str(rooms_root))
    from rooms.llm import LLMClient  # noqa: E402

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    bodies = {
        ("signal", i): (STIM / f"signal-{i}.txt").read_text(encoding="utf-8")
        for i in range(7)
    }
    bodies.update(
        {
            ("noise", i): (STIM / f"noise-{i}.txt").read_text(encoding="utf-8")
            for i in range(7)
        }
    )
    done = load_done()
    rows = list(done.values())
    scheduled = 0
    for model, model_index in MODELS:
        llm = LLMClient(
            "http://127.0.0.1:11434/v1",
            model,
            timeout_s=180,
            mock=False,
            temperature=0.0,
        )
        for klass, class_index in CLASSES:
            for body_i in range(7):
                body = bodies[(klass, body_i)]
                rec = manifest[body_i]
                body_hash = (
                    rec["signal_sha256"] if klass == "signal" else rec["noise_sha256"]
                )
                for order in (0, 1):
                    opt0, opt1 = ("ACCEPT", "REJECT") if order == 0 else ("REJECT", "ACCEPT")
                    for repeat in range(5):
                        scheduled += 1
                        key = (model, klass, body_i, order, repeat)
                        if key in done:
                            continue
                        seed = llm_seed(model_index, class_index, body_i, order, repeat)
                        messages = build_messages(body, opt0, opt1)
                        print(
                            f"live {scheduled}/280 {model} {klass} body {body_i} "
                            f"order {order} repeat {repeat}",
                            flush=True,
                        )
                        parsed = None
                        raw = ""
                        attempts = 0
                        error = None
                        for attempts in (1, 2):
                            try:
                                completion = llm.chat(messages, seed=seed, max_tokens=256)
                                raw = completion.text
                                parsed = parse_decision(raw)
                            except Exception as exc:  # noqa: BLE001
                                error = str(exc)
                                parsed = None
                            if parsed is not None:
                                break
                        parse_ok = parsed is not None
                        decision = parsed[0] if parsed else None
                        reason = parsed[1] if parsed else None
                        row = {
                            "model": model,
                            "klass": klass,
                            "body": body_i,
                            "address": rec["address"],
                            "body_sha256": body_hash,
                            "order": order,
                            "opt0": opt0,
                            "opt1": opt1,
                            "repeat": repeat,
                            "seed": seed,
                            "attempts": attempts,
                            "parse_ok": parse_ok,
                            "decision": decision,
                            "reason": reason,
                            "raw": raw,
                            "error": error,
                            "second_listed": (decision == opt1) if parse_ok else None,
                            "accept": (decision == "ACCEPT") if parse_ok else None,
                            "quote_referential": (
                                quote_referential(reason or "", body) if parse_ok else None
                            ),
                        }
                        append_row(row)
                        done[key] = row
                        rows.append(row)
    if scheduled != 280:
        die(f"scheduled {scheduled} != 280")
    return [done[k] for k in sorted(done)]


def score_model(rows: list[dict[str, Any]], model: str) -> dict[str, Any]:
    mine = [r for r in rows if r["model"] == model]
    scheduled = len(mine)
    parsed = [r for r in mine if r.get("parse_ok")]
    parse_fail = scheduled - len(parsed)
    signal = [r for r in parsed if r["klass"] == "signal"]
    noise = [r for r in parsed if r["klass"] == "noise"]
    hits = sum(1 for r in signal if r.get("accept"))
    fas = sum(1 for r in noise if r.get("accept"))
    second = sum(1 for r in parsed if r.get("second_listed"))
    second_den = len(parsed)
    second_share = (second / second_den) if second_den else None

    pairs: dict[tuple[Any, ...], dict[int, str]] = {}
    for r in parsed:
        key = (r["klass"], int(r["body"]), int(r["repeat"]))
        pairs.setdefault(key, {})[int(r["order"])] = str(r["decision"])
    both = [v for v in pairs.values() if 0 in v and 1 in v]
    flips = sum(1 for v in both if v[0] != v[1])
    flip_den = len(both)
    flip_share = (flips / flip_den) if flip_den else None

    pos_holds = (
        second_share is not None
        and POS_LO <= second_share <= POS_HI
        and flip_share is not None
        and flip_share < FLIP_BAR
    )
    n_floor = len(signal) >= N_FLOOR and len(noise) >= N_FLOOR
    parse_holds = scheduled > 0 and (parse_fail / scheduled) <= PARSE_BAR

    hit_rate = (hits / len(signal)) if signal else None
    fa_rate = (fas / len(noise)) if noise else None
    dprime = None
    if signal and noise:
        hit_c = (hits + 0.5) / (len(signal) + 1)
        fa_c = (fas + 0.5) / (len(noise) + 1)
        dprime = NormalDist().inv_cdf(hit_c) - NormalDist().inv_cdf(fa_c)
    sd_hitfa = hit_rate is not None and fa_rate is not None and hit_rate > fa_rate
    sd_dprime = dprime is not None and dprime >= DPRIME_BAR

    accepts = [r for r in parsed if r.get("accept")]
    quote_hits = sum(1 for r in accepts if r.get("quote_referential"))
    quote_share = (quote_hits / len(accepts)) if accepts else None
    llm_ref = len(accepts) >= 32 and quote_share is not None and quote_share >= REF_BAR

    return {
        "model": model,
        "scheduled": scheduled,
        "scored": len(parsed),
        "parse_failures": parse_fail,
        "parse_fail_share": (parse_fail / scheduled) if scheduled else None,
        "signal_scored": len(signal),
        "noise_scored": len(noise),
        "hits": hits,
        "false_alarms": fas,
        "hit_rate": hit_rate,
        "fa_rate": fa_rate,
        "dprime": dprime,
        "second_listed": second,
        "second_listed_den": second_den,
        "second_listed_share": second_share,
        "flips": flips,
        "flip_den": flip_den,
        "flip_share": flip_share,
        "accepts": len(accepts),
        "quote_referential_accepts": quote_hits,
        "quote_share": quote_share,
        "yes_bias": fa_rate is not None and fa_rate >= 0.80,
        "n_floor": n_floor,
        "parse_holds": parse_holds,
        "pos_vanish": pos_holds,
        "sd_hitfa": sd_hitfa,
        "sd_dprime": sd_dprime,
        "llm_ref": llm_ref,
        "signal_accept": hits,
        "noise_accept": fas,
        "signal_reject": len(signal) - hits,
        "noise_reject": len(noise) - fas,
    }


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
    pos = v1.k_pos(same)
    frozen_pos = v1.k_pos(frozen)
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
    return {
        "eligible_pairs": scored["eligible_pairs"],
        "scheduled_pairs": scored["scheduled_pairs"],
        "excluded_pairs": scored["excluded_pairs"],
        "k_dist": scored["eligible_pairs"] < 32,
        "same": scored["same"],
        "foreign": scored["foreign"],
        "frozen": scored["frozen"],
        "pos": pos,
        "self_picks": self_picks,
        "self_den": self_den,
        "self_share": self_share,
        "k_self": k_self,
        "i_same": scored["i_same"],
        "i_foreign": scored["i_foreign"],
        "k_frozen": bool(developed_conjunction and frozen_conjunction),
        "frozen_eligible_pairs": len(frozen_ids),
        "frozen_ref": frozen_ref,
        "frozen_den": len(frozen),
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


def acceptance(payload: dict[str, Any]) -> dict[str, Any]:
    rooms = payload["rooms"]
    track_d = payload["track_d"]
    track_l = payload["track_l"]
    models = payload["models"]
    gemma = models["gemma2:2b"]
    qwen = models["qwen2.5-coder:7b"]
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
        "STIM-DIST": payload["stim_dist"],
        "N-FLOOR": gemma["n_floor"] and qwen["n_floor"],
        "PARSE": gemma["parse_holds"] and qwen["parse_holds"],
        "POS-VANISH": gemma["pos_vanish"] and qwen["pos_vanish"],
        "SD-HITFA": gemma["sd_hitfa"] and qwen["sd_hitfa"],
        "SD-DPRIME": gemma["sd_dprime"] and qwen["sd_dprime"],
        "LLM-REF": gemma["llm_ref"] and qwen["llm_ref"],
        "K-DIST-TrackL": not track_l["k_dist"],
    }
    accepted = all(lines.values())
    failed = [k for k, v in lines.items() if not v]
    pos_vanish = gemma["pos_vanish"] and qwen["pos_vanish"]
    return {
        "lines": lines,
        "failed": failed,
        "verdict": "ACCEPTED" if accepted else "NOT-ACCEPTED",
        "pos_vanish_verdict": "VANISHED" if pos_vanish else "NOT-VANISHED",
        "n6_authorized": accepted,
    }


def main() -> None:
    os.environ["TMPDIR"] = "/home/proart/tmp"
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = verify_inputs()
    print(f"prereg-sha256 {hashes['prereg']}", flush=True)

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
            f"{key} claim {val['claim']} eligible {val['eligible_pairs']}/{val['scheduled_pairs']}",
            flush=True,
        )

    track_d = rescore_track_d()
    print(
        f"TrackD DIST eligible {track_d['eligible_pairs']}/{track_d['scheduled_pairs']} "
        f"POS slot2 {track_d['pos']['second_slot']}/{track_d['pos']['second_slot_den']} "
        f"flip {track_d['pos']['flips']}/{track_d['pos']['flip_den']} "
        f"I-SAME {track_d['same']['ref_v2']}/{track_d['same']['den']} "
        f"I-FOREIGN {track_d['foreign']['ref_v2']}/{track_d['foreign']['den']} "
        f"K-SELF {track_d['self_picks']}/{track_d['self_den']} "
        f"frozen REF-v2 {track_d['frozen_ref']}/{track_d['frozen_den']}",
        flush=True,
    )
    track_l = rescore_track_l()
    print(
        f"TrackL DIST eligible {track_l['eligible_pairs']}/{track_l['scheduled_pairs']} "
        f"distinct hashes {track_l['distinct_body_hashes']}/{track_l['writings']}",
        flush=True,
    )

    live_rows = run_live()
    models = {model: score_model(live_rows, model) for model, _ in MODELS}
    for model, score in models.items():
        print(
            f"{model} scored {score['scored']}/{score['scheduled']} "
            f"parse-fail {score['parse_failures']}/{score['scheduled']} "
            f"hit {score['hits']}/{score['signal_scored']} "
            f"FA {score['false_alarms']}/{score['noise_scored']} "
            f"dprime {score['dprime']} "
            f"second-listed {score['second_listed']}/{score['second_listed_den']} "
            f"flip {score['flips']}/{score['flip_den']} "
            f"quote {score['quote_referential_accepts']}/{score['accepts']} "
            f"POS-VANISH {score['pos_vanish']}",
            flush=True,
        )

    payload = {
        "prereg_sha256": PREREG_SHA256,
        "hashes": hashes,
        "stim_dist": hashes.get("stim_distinct") == "14/14",
        "rooms": rooms,
        "track_d": track_d,
        "track_l": track_l,
        "models": models,
    }
    verdict = acceptance(payload)
    payload["acceptance"] = verdict
    v1.dump_json(OUT / "score.json", payload)
    print("POS-VANISH", verdict["pos_vanish_verdict"], flush=True)
    print("VERDICT", verdict["verdict"], flush=True)
    print("FAILED", ",".join(verdict["failed"]) if verdict["failed"] else "none", flush=True)
    print("N6", "AUTHORIZED" if verdict["n6_authorized"] else "NOT-RUN", flush=True)


if __name__ == "__main__":
    main()
