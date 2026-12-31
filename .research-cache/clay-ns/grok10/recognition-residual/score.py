#!/usr/bin/env python3
"""Recorded-row recognition residual scorer. Implements PRE-REGISTRATION.md."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IN = ROOT / "in"
PREREG = ROOT / "PRE-REGISTRATION.md"
PREREG_SHA = "93f73eb67bc348124869547bca5abe882f151f6781dfa67a17145c57a21ee0c3"

INPUTS = {
    "battery-v2.track-d-annotated.jsonl": "6b4f5c5090cfe2e8f906676f13dc8c6b48326f05da5d9da9c6cd6cfbd0fd0f2f",
    "ref-v2.live.rows.jsonl": "0d6e483f977294e18726f2849306ae851a4613745d500f8a8ec2bc07c47229f1",
    "battery-v2.pos-drop.json": "b02119066767a1dd475f9f02c0d03249e09958dac1599eb03fbded10bb0b1bd5",
    "society-run-2.socfav.jsonl": "8969b2b6070c90a9c03441ddc68cd0cd1a8eda5f0b5154ed61e34294df06c15f",
    "society-run-2.writings-bodies.jsonl": "621aafec6aba72393270ebdc201d7182bd870f8358bd2f46da3302ea1f8d13d4",
    "society-amended.socfav.jsonl": "d9b3c64b4e32f042af84020f51a8b87513c7b336ed6fa802194938ec0a6d3a98",
    "society-amended.writings-bodies.jsonl": "04be4535d2f6c0212b2f138fe2daac42300249d4458f2e8c41a601697b7349c0",
}

BATTERY_ORDER = [
    "battery-v2-track-d",
    "battery-v2-pos-drop",
    "society-run-2",
    "society-amended",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def is_blank_body(body: str) -> bool:
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    return bool(lines) and all("explore blank" in ln for ln in lines)


def canonical_line(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def load_bodies(path: Path) -> dict[str, dict]:
    out = {}
    for row in load_jsonl(path):
        body = row["body"]
        out[row["addr"]] = {
            "body": body,
            "body_sha256": sha256_text(body),
            "blank": is_blank_body(body),
            "frozen": bool(row.get("frozen")),
            "niche": row.get("niche"),
        }
    return out


def pair_flip_and_missing(rows: list[dict], key_fn, order_fn, chosen_fn, expected_orders):
    groups = defaultdict(list)
    for row in rows:
        groups[key_fn(row)].append(row)
    missing = set()
    flipped = set()
    for key, grp in groups.items():
        orders = {order_fn(r) for r in grp}
        if orders != set(expected_orders):
            missing.add(key)
            continue
        chosen = {chosen_fn(r) for r in grp}
        if len(chosen) != 1:
            flipped.add(key)
    return missing, flipped, groups


def society_act_slot_unstable(act_rows: list[dict], pair_key_fn, flipped_pairs) -> bool:
    if len(act_rows) != 64:
        return False
    second = sum(1 for r in act_rows if r["chosen_slot"] == 1)
    pairs = {pair_key_fn(r) for r in act_rows}
    flips = sum(1 for p in pairs if p in flipped_pairs)
    return second < 23 or second > 41 or flips >= 52


def classify_row(witnesses: list[str], foreign_kill: bool, conjunction: bool, admit_ok: bool) -> str:
    if witnesses:
        return "InsufficientEvidence"
    if foreign_kill:
        return "SettledRejected"
    if conjunction and admit_ok:
        return "SettledRecognized"
    return "InsufficientEvidence"


def cheaper_agree(bit: int, cls: str) -> bool:
    abstain = cls == "InsufficientEvidence"
    return (bit == 1) == abstain


def score_society(battery: str, fav_path: Path, body_path: Path) -> dict:
    rows = load_jsonl(fav_path)
    bodies = load_bodies(body_path)
    missing_bodies = []
    for r in rows:
        for addr in (r["writing_a"], r["writing_b"]):
            if addr not in bodies:
                missing_bodies.append(addr)
    pair_key = lambda r: (r["act"], r["writing_a"], r["writing_b"], r["picker"])
    missing, flipped, _ = pair_flip_and_missing(
        rows, pair_key, lambda r: r["order"], lambda r: r["chosen"], ("AB", "BA")
    )
    by_act = defaultdict(list)
    for r in rows:
        by_act[r["act"]].append(r)
    act_slot_bad = {
        act: society_act_slot_unstable(act_rows, pair_key, flipped)
        for act, act_rows in by_act.items()
    }
    foreign_kill = {}
    home_picks = {}
    for act, act_rows in by_act.items():
        if act.startswith("S-X/"):
            niche = act.split("/", 1)[1]
            hp = sum(1 for r in act_rows if f"/{niche}/" in r["chosen"])
            home_picks[act] = hp
            foreign_kill[act] = hp < 42
        else:
            foreign_kill[act] = False
    # Rank 1 conjunction fails: FOIL absent on every niche.
    conjunction = False
    scored = []
    for idx, r in enumerate(rows):
        ba = bodies.get(r["writing_a"])
        bb = bodies.get(r["writing_b"])
        blank_a = bool(ba and ba["blank"])
        blank_b = bool(bb and bb["blank"])
        witnesses = []
        if not r["parse_ok"]:
            witnesses.append("W-PARSE")
        body_equal = bool(ba and bb and ba["body_sha256"] == bb["body_sha256"])
        if (not r["distinct"]) or r["hash_a"] == r["hash_b"] or body_equal:
            witnesses.append("W-DIST")
        pk = pair_key(r)
        if pk in missing or pk in flipped or r["row_class"] == "PositionBias" or act_slot_bad[r["act"]]:
            witnesses.append("W-SLOT")
        if not r["referential"]:
            witnesses.append("W-REF")
        if (not r["digest_stable"]) or (not r["commitment_ok"]):
            witnesses.append("W-DIGEST")
        if (blank_a or blank_b) and r["row_class"] == "VoiceRecognized":
            witnesses.append("W-BLANK-VR")
        if blank_a and blank_b:
            witnesses.append("W-BLANK-BOTH")
        admit_ok = not (
            r["act"].startswith("S-W/")
            or r["act"].startswith("S-N5/")
            or r["act"].startswith("S-SELF/")
            or r["act"].startswith("S-TAP/")
            or r["act"].startswith("S-F/")
            or r["act"].startswith("S-BLANK/")
        )
        cls = classify_row(witnesses, foreign_kill[r["act"]], conjunction, admit_ok)
        c1 = 1 if "W-DIST" in witnesses else 0
        c2 = 1 if "W-SLOT" in witnesses else 0
        c3 = 1 if (blank_a or blank_b) else 0
        c4 = 1 if r["row_class"] == "VoiceRecognized" else 0
        scored.append(
            {
                "battery": battery,
                "index": r["trial"] if "trial" in r else idx,
                "act": r["act"],
                "class": cls,
                "witnesses": witnesses,
                "c1": c1,
                "c2": c2,
                "c3": c3,
                "c4": c4,
                "blank_a": blank_a,
                "blank_b": blank_b,
                "old_class": r["row_class"],
                "old_act_class": r["act_class"],
                "rank1_conjunction": conjunction,
                "foreign_kill": foreign_kill[r["act"]],
            }
        )
    return {
        "rows": scored,
        "n_in": len(rows),
        "missing_bodies": sorted(set(missing_bodies)),
        "home_picks": home_picks,
        "foreign_kill": {k: v for k, v in foreign_kill.items() if k.startswith("S-X/")},
        "bodies": len(bodies),
        "blank_bodies": sum(1 for b in bodies.values() if b["blank"]),
        "developed_concept_speech": any(not b["blank"] and not b["frozen"] for b in bodies.values()),
        "frozen_blank_speech": any(b["blank"] and b["frozen"] for b in bodies.values()),
    }


def score_track_d(path: Path) -> dict:
    rows = load_jsonl(path)
    pair_key = lambda r: (r["arm"], r["picker"], r["pair_id"])
    missing, flipped, _ = pair_flip_and_missing(
        rows, pair_key, lambda r: r["order"], lambda r: r["chosen_hash"], (0, 1)
    )
    foreign_rows = [r for r in rows if r["arm"] == "DEV" and r["picker"] in ("D", "E", "F")]
    foreign_ref = sum(1 for r in foreign_rows if r["ref_v2"])
    foreign_den = len(foreign_rows)
    foreign_kill = foreign_den > 0 and (foreign_ref / foreign_den) < 0.50
    conjunction = False
    scored = []
    for idx, r in enumerate(rows):
        blank_a = bool(r["slot0_blank"])
        blank_b = bool(r["slot1_blank"])
        witnesses = []
        if not r["parse_ok"]:
            witnesses.append("W-PARSE")
        if r["slot0_hash"] == r["slot1_hash"]:
            witnesses.append("W-DIST")
        pk = pair_key(r)
        if pk in missing or pk in flipped:
            witnesses.append("W-SLOT")
        if not r["ref_v2"]:
            witnesses.append("W-REF")
        if blank_a and blank_b:
            witnesses.append("W-BLANK-BOTH")
        is_foreign = r["arm"] == "DEV" and r["picker"] in ("D", "E", "F")
        admit_ok = False  # FOIL absent; sibling/foreign/frozen cannot admit SettledRecognized
        cls = classify_row(witnesses, is_foreign and foreign_kill, conjunction, admit_ok)
        c1 = 1 if "W-DIST" in witnesses else 0
        c2 = 1 if "W-SLOT" in witnesses else 0
        c3 = 1 if (blank_a or blank_b) else 0
        c4 = 1 if r["ref_v2"] else 0
        scored.append(
            {
                "battery": "battery-v2-track-d",
                "index": r["trial"] if "trial" in r else idx,
                "act": f"{r['arm']}/{r['picker']}",
                "class": cls,
                "witnesses": witnesses,
                "c1": c1,
                "c2": c2,
                "c3": c3,
                "c4": c4,
                "blank_a": blank_a,
                "blank_b": blank_b,
                "old_class": "REF-v2" if r["ref_v2"] else r.get("ref_class", "unscoped"),
                "old_act_class": None,
                "rank1_conjunction": conjunction,
                "foreign_kill": bool(is_foreign and foreign_kill),
            }
        )
    return {
        "rows": scored,
        "n_in": len(rows),
        "foreign_ref": foreign_ref,
        "foreign_den": foreign_den,
        "foreign_kill": foreign_kill,
        "developed_concept_speech": any(
            r["arm"] == "DEV" and not r["slot0_blank"] and not r["slot1_blank"] for r in rows
        ),
        "frozen_blank_speech": any(
            r["arm"] == "FROZEN-AUTHOR" and (r["slot0_blank"] or r["slot1_blank"]) for r in rows
        ),
    }


def score_pos_drop(path: Path) -> dict:
    payload = json.loads(path.read_text(encoding="utf-8"))
    rows = payload["rows"]
    pair_key = lambda r: r["pair_id"]
    missing, flipped, _ = pair_flip_and_missing(
        rows, pair_key, lambda r: r["order"], lambda r: r["chosen_hash"], (0, 1)
    )
    second = sum(1 for r in rows if r["chosen_slot"] == 1)
    pairs = {pair_key(r) for r in rows}
    flips = sum(1 for p in pairs if p in flipped)
    den = len(rows)
    pair_den = len(pairs)
    slot_share = second / den if den else 0.0
    flip_share = flips / pair_den if pair_den else 0.0
    act_slot_bad = slot_share < 0.35 or slot_share > 0.65 or flip_share >= 0.80
    battery_class = payload.get("class")
    conjunction = False
    scored = []
    for idx, r in enumerate(rows):
        witnesses = []
        if not r["parse_ok"]:
            witnesses.append("W-PARSE")
        if (not r["eligible"]) or r["slot0_hash"] == r["slot1_hash"]:
            witnesses.append("W-DIST")
        pk = pair_key(r)
        if (
            pk in missing
            or pk in flipped
            or battery_class == "PositionBias"
            or act_slot_bad
        ):
            witnesses.append("W-SLOT")
        if not r["niche_scoped"]:
            witnesses.append("W-REF")
        cls = classify_row(witnesses, False, conjunction, False)
        scored.append(
            {
                "battery": "battery-v2-pos-drop",
                "index": idx,
                "act": "POS-DROP",
                "class": cls,
                "witnesses": witnesses,
                "c1": 1 if "W-DIST" in witnesses else 0,
                "c2": 1 if "W-SLOT" in witnesses else 0,
                "c3": 0,
                "c4": 0,
                "blank_a": False,
                "blank_b": False,
                "old_class": battery_class,
                "old_act_class": battery_class,
                "rank1_conjunction": conjunction,
                "foreign_kill": False,
            }
        )
    return {
        "rows": scored,
        "n_in": len(rows),
        "scheduled": payload.get("scheduled_presentations", len(rows)),
        "second_slot": second,
        "flips": flips,
        "pair_den": pair_den,
        "developed_concept_speech": False,
        "frozen_blank_speech": False,
    }


def census(rows: list[dict]) -> dict:
    c = Counter(r["class"] for r in rows)
    n = len(rows)
    return {
        "scored": n,
        "SettledRecognized": c.get("SettledRecognized", 0),
        "InsufficientEvidence": c.get("InsufficientEvidence", 0),
        "SettledRejected": c.get("SettledRejected", 0),
        "abstain": c.get("InsufficientEvidence", 0),
    }


def cheaper_counts(rows: list[dict]) -> dict:
    out = {}
    n = len(rows)
    for name in ("c1", "c2", "c3", "c4"):
        agree = sum(1 for r in rows if cheaper_agree(r[name], r["class"]))
        out[name] = {"agree": agree, "scored": n, "all": agree == n and n > 0}
    return out


def witness_counts(rows: list[dict]) -> dict:
    names = [
        "W-PARSE",
        "W-DIST",
        "W-SLOT",
        "W-REF",
        "W-DIGEST",
        "W-BLANK-VR",
        "W-BLANK-BOTH",
    ]
    return {name: sum(1 for r in rows if name in r["witnesses"]) for name in names}


def act_table(rows: list[dict]) -> list[dict]:
    by_act = defaultdict(list)
    for r in rows:
        by_act[r["act"]].append(r)
    table = []
    for act in sorted(by_act):
        grp = by_act[act]
        classes = Counter(r["class"] for r in grp)
        fitting = []
        for cls_name in ("SettledRecognized", "SettledRejected", "InsufficientEvidence"):
            if classes.get(cls_name, 0) > 0:
                fitting.append(cls_name)
        old = grp[0]["old_act_class"]
        if old:
            fitting.append(f"old:{old}")
        table.append(
            {
                "act": act,
                "scored": len(grp),
                "SettledRecognized": classes.get("SettledRecognized", 0),
                "InsufficientEvidence": classes.get("InsufficientEvidence", 0),
                "SettledRejected": classes.get("SettledRejected", 0),
                "balance": "CouldNotLook",
                "doubt": len(fitting),
                "fitting": fitting,
                "old_act_class": old,
            }
        )
    return table


def sblank_table(rows: list[dict]) -> list[dict]:
    out = []
    for niche in ("grid", "bandit", "sequence"):
        act = f"S-BLANK/{niche}"
        grp = [r for r in rows if r["act"] == act]
        if not grp:
            continue
        out.append(
            {
                "act": act,
                "scored": len(grp),
                "SettledRecognized": sum(1 for r in grp if r["class"] == "SettledRecognized"),
                "InsufficientEvidence": sum(1 for r in grp if r["class"] == "InsufficientEvidence"),
                "SettledRejected": sum(1 for r in grp if r["class"] == "SettledRejected"),
                "old_VoiceRecognized": sum(1 for r in grp if r["old_class"] == "VoiceRecognized"),
                "old_act_VoiceRecognized": grp[0]["old_act_class"] == "VoiceRecognized",
            }
        )
    return out


def diagnostic_sblank_margin(fav_rows: list[dict]) -> dict:
    out = {}
    for niche in ("grid", "bandit", "sequence"):
        act = f"S-BLANK/{niche}"
        grp = [r for r in fav_rows if r["act"] == act]
        if not grp:
            continue
        home = sum(1 for r in grp if f"/{niche}/" in r["chosen"])
        ttt = sum(1 for r in grp if "/ttt/" in r["chosen"])
        out[act] = {"home": home, "ttt": ttt, "margin": home - ttt, "scored": len(grp)}
    return out


def ie_marking(rows: list[dict]) -> dict:
    ie = [r for r in rows if r["class"] == "InsufficientEvidence"]
    unmarked = [
        r
        for r in ie
        if not r["witnesses"] and r["rank1_conjunction"]
    ]
    sblank_old_vr = [
        r
        for r in rows
        if str(r["act"]).startswith("S-BLANK/") and r["old_class"] == "VoiceRecognized"
    ]
    sblank_old_vr_ie = sum(1 for r in sblank_old_vr if r["class"] == "InsufficientEvidence")
    sblank_sr = sum(
        1
        for r in rows
        if str(r["act"]).startswith("S-BLANK/") and r["class"] == "SettledRecognized"
    )
    return {
        "ie": len(ie),
        "ie_without_witness_and_conjunction_held": len(unmarked),
        "sblank_old_vr": len(sblank_old_vr),
        "sblank_old_vr_ie": sblank_old_vr_ie,
        "sblank_SettledRecognized": sblank_sr,
        "marks_underdetermined": len(unmarked) == 0
        and sblank_sr == 0
        and sblank_old_vr_ie == len(sblank_old_vr),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    prereg_sha = sha256_file(PREREG)
    hash_ok = prereg_sha == PREREG_SHA
    input_hashes = {}
    hash_mismatch = []
    for name, expect in INPUTS.items():
        got = sha256_file(IN / name)
        input_hashes[name] = got
        if got != expect:
            hash_mismatch.append(name)

    track = score_track_d(IN / "battery-v2.track-d-annotated.jsonl")
    pos = score_pos_drop(IN / "battery-v2.pos-drop.json")
    run2 = score_society(
        "society-run-2",
        IN / "society-run-2.socfav.jsonl",
        IN / "society-run-2.writings-bodies.jsonl",
    )
    amd = score_society(
        "society-amended",
        IN / "society-amended.socfav.jsonl",
        IN / "society-amended.writings-bodies.jsonl",
    )

    batteries = {
        "battery-v2-track-d": track,
        "battery-v2-pos-drop": pos,
        "society-run-2": run2,
        "society-amended": amd,
    }

    all_rows = []
    for bid in BATTERY_ORDER:
        rows = sorted(batteries[bid]["rows"], key=lambda r: (r["index"], r["act"]))
        batteries[bid]["rows"] = rows
        all_rows.extend(rows)

    chain_path = out / "residual-chain.jsonl"
    with chain_path.open("w", encoding="utf-8") as f:
        for row in all_rows:
            f.write(canonical_line(row) + "\n")
    chain_sha = sha256_file(chain_path)

    exclusions = {
        "society-run-2": [
            {"act": "S-F/grid", "scheduled": 64, "scored": 0, "excluded": 64, "reason": "InsufficientEvidence"}
        ],
        "society-amended": [
            {"act": "S-F/grid", "scheduled": 64, "scored": 0, "excluded": 64, "reason": "InsufficientEvidence"},
            {"act": "S-F/bandit", "scheduled": 64, "scored": 0, "excluded": 64, "reason": "InsufficientEvidence"},
            {"act": "S-F/sequence", "scheduled": 64, "scored": 0, "excluded": 64, "reason": "InsufficientEvidence"},
        ],
        "named_out_of_scope": [
            "Track L recorded writes",
            "society run 1",
            "REF-v2 recorded bridge rows",
        ],
        "foil_scheduled": 0,
    }

    per = {}
    for bid in BATTERY_ORDER:
        rows = batteries[bid]["rows"]
        blank_both = [r for r in rows if r["blank_a"] and r["blank_b"]]
        per[bid] = {
            "scored": len(rows),
            "census": census(rows),
            "witnesses": witness_counts(rows),
            "cheaper": cheaper_counts(rows),
            "acts": act_table(rows),
            "blank_both": len(blank_both),
            "blank_both_SettledRecognized": sum(
                1 for r in blank_both if r["class"] == "SettledRecognized"
            ),
            "developed_concept_speech": batteries[bid]["developed_concept_speech"],
            "frozen_blank_speech": batteries[bid]["frozen_blank_speech"],
            "sblank": sblank_table(rows),
            "ie_marking": ie_marking(rows),
        }

    pooled_cheaper = cheaper_counts(all_rows)
    k_cover_reasons = []
    if not hash_ok:
        k_cover_reasons.append("prereg hash mismatch")
    if hash_mismatch:
        k_cover_reasons.append("input hash mismatch: " + ",".join(hash_mismatch))
    if track["n_in"] != 864 or per["battery-v2-track-d"]["scored"] != 864:
        k_cover_reasons.append("Track D scored != 864")
    if pos["n_in"] != 40 or per["battery-v2-pos-drop"]["scored"] != 40:
        k_cover_reasons.append("POS-DROP scored != 40")
    if run2["n_in"] != 1280 or per["society-run-2"]["scored"] != 1280:
        k_cover_reasons.append("society run 2 scored != 1280")
    if amd["n_in"] != 1152 or per["society-amended"]["scored"] != 1152:
        k_cover_reasons.append("amended society scored != 1152")
    if run2["missing_bodies"] or amd["missing_bodies"]:
        k_cover_reasons.append("missing bodies")
    live_n = sum(1 for _ in (IN / "ref-v2.live.rows.jsonl").open() if _.strip())
    if live_n != 864:
        k_cover_reasons.append("REF-v2 live rows != 864")

    k_vacuous = {}
    for bid in ("battery-v2-track-d", "society-run-2", "society-amended"):
        info = per[bid]
        mixed = info["developed_concept_speech"] and info["frozen_blank_speech"]
        abstain = info["census"]["InsufficientEvidence"]
        scored = info["scored"]
        fired = mixed and (abstain == 0 or abstain == scored)
        k_vacuous[bid] = {
            "mixed_speech": mixed,
            "abstain": abstain,
            "scored": scored,
            "fires": fired,
        }
    pos_abstain = per["battery-v2-pos-drop"]["census"]["InsufficientEvidence"]
    k_vacuous["battery-v2-pos-drop"] = {
        "mixed_speech": False,
        "abstain": pos_abstain,
        "scored": per["battery-v2-pos-drop"]["scored"],
        "fires": False,
        "note": "printed; not a K-VACUOUS battery",
    }

    k_cheap_fires = any(pooled_cheaper[n]["all"] for n in ("c1", "c2", "c3", "c4"))
    k_blank_rows = [
        r
        for r in all_rows
        if (r["blank_a"] and r["blank_b"] and r["class"] == "SettledRecognized")
        or (str(r["act"]).startswith("S-BLANK/") and r["class"] == "SettledRecognized")
    ]

    run2_fav = load_jsonl(IN / "society-run-2.socfav.jsonl")
    amd_fav = load_jsonl(IN / "society-amended.socfav.jsonl")

    kills = {
        "K-COVER": {"fires": bool(k_cover_reasons), "reasons": k_cover_reasons},
        "K-VACUOUS": {
            "fires": any(k_vacuous[b]["fires"] for b in ("battery-v2-track-d", "society-run-2", "society-amended")),
            "batteries": k_vacuous,
        },
        "K-CHEAP": {"fires": k_cheap_fires, "pooled": pooled_cheaper},
        "K-BLANK": {"fires": bool(k_blank_rows), "count": len(k_blank_rows)},
        "K-REPLAY": {"fires": False, "note": "filled by compare after two processes"},
    }
    claim = "NOT-SUPPORTED" if any(kills[k]["fires"] for k in ("K-COVER", "K-VACUOUS", "K-CHEAP", "K-BLANK")) else "PENDING-REPLAY"

    pooled_mark = ie_marking(all_rows)
    load_bearing = (
        pooled_mark["marks_underdetermined"]
        and not kills["K-CHEAP"]["fires"]
        and not kills["K-VACUOUS"]["fires"]
    )

    score = {
        "prereg_sha256": prereg_sha,
        "prereg_ok": hash_ok,
        "input_hashes": input_hashes,
        "hash_mismatch": hash_mismatch,
        "live_model": False,
        "n6": False,
        "foil_scheduled": 0,
        "balance": "CouldNotLook",
        "exclusions": exclusions,
        "batteries": {
            bid: {
                **{k: v for k, v in per[bid].items()},
                "home_picks": batteries[bid].get("home_picks"),
                "foreign_kill": batteries[bid].get("foreign_kill"),
                "foreign_ref": batteries[bid].get("foreign_ref"),
                "foreign_den": batteries[bid].get("foreign_den"),
                "missing_bodies": batteries[bid].get("missing_bodies"),
                "bodies": batteries[bid].get("bodies"),
                "blank_bodies": batteries[bid].get("blank_bodies"),
            }
            for bid in BATTERY_ORDER
        },
        "pooled": {
            "scored": len(all_rows),
            "census": census(all_rows),
            "cheaper": pooled_cheaper,
            "ie_marking": pooled_mark,
        },
        "diagnostic_sblank_margin": {
            "society-run-2": diagnostic_sblank_margin(run2_fav),
            "society-amended": diagnostic_sblank_margin(amd_fav),
            "note": "diagnostic only; not foil balance; not a kill arm",
        },
        "kills": kills,
        "claim": claim,
        "insufficient_evidence_marks_underdetermined": pooled_mark["marks_underdetermined"],
        "insufficient_evidence_load_bearing": load_bearing,
        "chain_sha256": chain_sha,
        "chain_bytes": chain_path.stat().st_size,
        "chain_rows": len(all_rows),
    }
    (out / "score.json").write_text(json.dumps(score, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"chain_sha256": chain_sha, "claim": claim, "pooled": score["pooled"]["census"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
