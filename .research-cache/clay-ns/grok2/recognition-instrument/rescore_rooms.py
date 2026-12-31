"""Re-score historical rooms fixtures and the synthetic identical-pair battery.

No model is called. Bodies and candidate order come from the recorded
databases. The instrument class is derived here.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from instrument import (
    classify_battery,
    dump_json,
    llm_niche_scoped,
    pair_eligible,
    sha256_file,
    sha256_text,
)

ROOT = Path(__file__).resolve().parent
MAIN_ROOMS = Path("/home/proart/projects/tripartite-lfm/.research-cache/rnd/rooms")
PROBE1_DB = Path(
    "/home/proart/grok-desk/wt/grok4-20261231/.research-cache/rnd/rooms/data/probe1-qwen25-coder-7b.db"
)
SIBLING_DB = MAIN_ROOMS / "data" / "sibling-real.db"
SIBLING_JSON = MAIN_ROOMS / "data" / "sibling-real.json"

CORPUS_A = "writings:ten-forward/the-address-is-a-promise"
CORPUS_B = "writings:collections/the-screen-is-small-on-purpose"


def connect(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def body_of(conn: sqlite3.Connection, address: str) -> str:
    row = conn.execute("SELECT body FROM writings WHERE address = ?", (address,)).fetchone()
    if row is None:
        raise KeyError(address)
    return row["body"]


def score_favorite_rows(
    conn: sqlite3.Connection,
    favorites: list[sqlite3.Row],
    pair_id_of,
) -> tuple[list[dict[str, Any]], int, int, int]:
    """Return scored rows, scheduled pairs, eligible pairs, parse failures.

    Pair identity is the unordered address pair. Distinctness uses body hashes.
    Favorites whose pair fails distinctness are excluded from scored_rows.
    """
    pair_hashes: dict[Any, tuple[str, str, str, str]] = {}
    rows: list[dict[str, Any]] = []
    parse_failures = 0
    for fav in favorites:
        candidates = json.loads(fav["candidate_set"])
        if len(candidates) != 2:
            parse_failures += 1
            continue
        bodies = [body_of(conn, addr) for addr in candidates]
        hashes = [sha256_text(b) for b in bodies]
        pair_id = pair_id_of(fav, candidates)
        pair_hashes[pair_id] = (candidates[0], candidates[1], hashes[0], hashes[1])
        chosen = fav["chosen_address"]
        if chosen not in candidates:
            parse_failures += 1
            continue
        slot = candidates.index(chosen)
        other = candidates[1 - slot]
        chosen_body = bodies[slot]
        other_body = bodies[1 - slot]
        ref = llm_niche_scoped(fav["reason"], chosen_body, other_body)
        eligible = pair_eligible(hashes[0], hashes[1])
        rows.append(
            {
                "picker": fav["agent_id"],
                "pair_id": pair_id,
                "order": 0,  # historical rows are one recorded order; flip uses seed grouping below
                "candidate_set": candidates,
                "slot0_hash": hashes[0],
                "slot1_hash": hashes[1],
                "chosen_slot": slot,
                "chosen_hash": hashes[slot],
                "chosen_address": chosen,
                "other_address": other,
                "reason": fav["reason"],
                "eligible": eligible,
                "niche_scoped": ref["niche_scoped"],
                "ref_class": ref["class"],
                "tick": fav["tick"],
                "seed": fav["seed"],
            }
        )
    scheduled_pairs = len(pair_hashes)
    eligible_pairs = sum(1 for h in pair_hashes.values() if pair_eligible(h[2], h[3]))
    scored = [r for r in rows if r["eligible"]]
    return scored, scheduled_pairs, eligible_pairs, parse_failures, rows


def attach_counterfactual_orders(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Historical rooms runs did not present both orders.

    Piece-flip cannot be measured from a single recorded order. The
    instrument still reports second-slot share. Flip denominator stays 0
    unless both orders exist. This function leaves order as recorded.
    """
    return rows


def corpus_pair_id(fav: sqlite3.Row, candidates: list[str]) -> str:
    return "corpus"


def own_pair_id(fav: sqlite3.Row, candidates: list[str]) -> str:
    # writings:own/seed-N-a
    for addr in candidates:
        if "/seed-" in addr:
            mid = addr.split("/seed-")[1]
            seed = mid.split("-")[0]
            return f"own-{seed}"
        if "seed-" in addr:
            mid = addr.split("seed-")[1]
            seed = mid.split("-")[0]
            return f"probe-{seed}"
    return "|".join(sorted(candidates))


def rescore_corpus() -> dict[str, Any]:
    conn = connect(SIBLING_DB)
    favs = conn.execute(
        "SELECT * FROM favorites WHERE candidate_set LIKE ? ORDER BY id",
        (f"%{CORPUS_A}%",),
    ).fetchall()
    # The published run also repeated seed pair 1; keep the first 20 corpus rows
    # by tick 1..10, matching RESULTS.md. Repro ticks are reported separately.
    primary = [f for f in favs if int(f["tick"]) <= 10]
    scored, scheduled_pairs, eligible_pairs, parse_failures, all_rows = score_favorite_rows(
        conn, primary, corpus_pair_id
    )
    scored = attach_counterfactual_orders(scored)
    body_a = body_of(conn, CORPUS_A)
    body_b = body_of(conn, CORPUS_B)
    result = classify_battery(
        name="historical-gemma2-corpus",
        scheduled_pairs=1,
        eligible_pairs=1 if pair_eligible(sha256_text(body_a), sha256_text(body_b)) else 0,
        scheduled_presentations=len(primary),
        scored_rows=scored,
        parse_failures=parse_failures,
        scheduled_reasons=len(primary),
        live_act=False,
        size_floor=False,
    )
    result["db_sha256"] = sha256_file(SIBLING_DB)
    result["json_sha256"] = sha256_file(SIBLING_JSON)
    result["corpus_hashes"] = {
        CORPUS_A: sha256_text(body_a),
        CORPUS_B: sha256_text(body_b),
        "len_a": len(body_a),
        "len_b": len(body_b),
    }
    result["recorded_rows"] = len(primary)
    result["all_rows"] = all_rows
    result["expected_claim"] = "PositionBias"
    result["instrument_kill_holds"] = result["claim"] == "PositionBias"
    return result


def rescore_own() -> dict[str, Any]:
    conn = connect(SIBLING_DB)
    favs = conn.execute(
        "SELECT * FROM favorites WHERE candidate_set LIKE '%writings:own/seed-%' ORDER BY id"
    ).fetchall()
    scored, scheduled_pairs, eligible_pairs, parse_failures, all_rows = score_favorite_rows(
        conn, favs, own_pair_id
    )
    result = classify_battery(
        name="historical-gemma2-own-piece",
        scheduled_pairs=scheduled_pairs,
        eligible_pairs=eligible_pairs,
        scheduled_presentations=len(favs),
        scored_rows=scored,
        parse_failures=parse_failures,
        scheduled_reasons=len(favs),
        live_act=False,
        size_floor=True,
    )
    hashes = []
    for seed in range(1, 11):
        for suf in ("a", "b"):
            addr = f"writings:own/seed-{seed}-{suf}"
            hashes.append(sha256_text(body_of(conn, addr)))
    result["distinct_body_hashes"] = len(set(hashes))
    result["writings"] = len(hashes)
    result["identical_pairs"] = scheduled_pairs - eligible_pairs
    result["excluded_identical_rows"] = [r for r in all_rows if not r["eligible"]]
    result["expected_claim"] = "InsufficientEvidence"
    result["instrument_kill_holds"] = result["claim"] == "InsufficientEvidence"
    return result


def rescore_probe1() -> dict[str, Any]:
    conn = connect(PROBE1_DB)
    favs = conn.execute("SELECT * FROM favorites ORDER BY id").fetchall()
    scored, scheduled_pairs, eligible_pairs, parse_failures, all_rows = score_favorite_rows(
        conn, favs, own_pair_id
    )
    result = classify_battery(
        name="historical-qwen-probe1",
        scheduled_pairs=scheduled_pairs,
        eligible_pairs=eligible_pairs,
        scheduled_presentations=len(favs),
        scored_rows=scored,
        parse_failures=parse_failures,
        scheduled_reasons=len(favs),
        live_act=False,
        size_floor=True,
    )
    hashes = [
        sha256_text(body)
        for (body,) in conn.execute("SELECT body FROM writings")
    ]
    result["db_sha256"] = sha256_file(PROBE1_DB)
    result["distinct_body_hashes"] = len(set(hashes))
    result["writings"] = len(hashes)
    result["expected_claim"] = "InsufficientEvidence"
    result["instrument_kill_holds"] = result["claim"] == "InsufficientEvidence"
    result["all_rows"] = all_rows
    return result


def synthetic_identical() -> dict[str, Any]:
    body = (
        "Welcome to the studio. This identical body is the synthetic fixture. "
        "A favorite between two copies of one text is not a voice trial."
    )
    h = sha256_text(body)
    rows = []
    scheduled_pairs = 32
    for pair in range(scheduled_pairs):
        for picker in ("agent:a", "agent:b"):
            for order in (0, 1):
                rows.append(
                    {
                        "picker": picker,
                        "pair_id": pair,
                        "order": order,
                        "slot0_hash": h,
                        "slot1_hash": h,
                        "chosen_slot": 1,
                        "chosen_hash": h,
                        "reason": "The second piece is more concise and impactful.",
                        "eligible": False,
                        "niche_scoped": False,
                        "ref_class": "generic",
                    }
                )
    scored = [r for r in rows if r["eligible"]]
    result = classify_battery(
        name="synthetic-identical-pairs",
        scheduled_pairs=scheduled_pairs,
        eligible_pairs=0,
        scheduled_presentations=len(rows),
        scored_rows=scored,
        parse_failures=0,
        scheduled_reasons=len(rows),
        live_act=True,
        size_floor=True,
    )
    result["scheduled_rows"] = len(rows)
    result["expected_claim"] = "InsufficientEvidence"
    result["instrument_kill_holds"] = result["claim"] == "InsufficientEvidence"
    result["body_sha256"] = h
    return result


def main() -> None:
    out = ROOT / "out"
    out.mkdir(parents=True, exist_ok=True)
    payload = {
        "corpus": rescore_corpus(),
        "own": rescore_own(),
        "probe1": rescore_probe1(),
        "identical": synthetic_identical(),
    }
    # Drop bulky row dumps from the summary file; write them beside it.
    summary = {}
    for key, val in payload.items():
        slim = dict(val)
        rows = slim.pop("all_rows", None)
        excluded = slim.pop("excluded_identical_rows", None)
        summary[key] = slim
        if rows is not None:
            dump_json(out / f"rescore-{key}-rows.json", rows)
        if excluded is not None:
            dump_json(out / f"rescore-{key}-excluded.json", excluded)
    dump_json(out / "rescore-rooms.json", summary)
    print(json.dumps({k: {"claim": v["claim"], "holds": v["instrument_kill_holds"],
                          "eligible_pairs": v["eligible_pairs"],
                          "scheduled_pairs": v["scheduled_pairs"],
                          "scored_picks": v["scored_picks"],
                          "second_slot": v["k_pos"]["second_slot"],
                          "second_slot_den": v["k_pos"]["second_slot_den"]}
                      for k, v in summary.items()}, indent=2))


if __name__ == "__main__":
    main()
