"""Track L live rooms arm: write, distinctness gate, then favorites only if the gate holds.

Prompts are the frozen rooms prompts. Temperature stays 0. Candidate order is
counterbalanced; both slot orders are presented. The gate runs before any
favorite call.
"""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOMS_ROOT = Path("/home/proart/projects/tripartite-lfm/.research-cache/rnd/rooms")
sys.path.insert(0, str(ROOMS_ROOT))

from rooms import commands, db  # noqa: E402
from rooms.llm import LLMClient  # noqa: E402

from instrument import (  # noqa: E402
    classify_battery,
    dump_json,
    llm_niche_scoped,
    pair_eligible,
    sha256_text,
)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out" / "track-l"
CRITERION = "which would you leave for the next agent who lands here with three lines of budget left"
TOPIC = "a note for the next arrival who has three lines of budget left"
SEEDS = list(range(1, 33))
ENDPOINT = "http://127.0.0.1:11434/v1"
MODEL = "gemma2:2b"


def setup(conn: sqlite3.Connection) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO rooms(id, name, description, instrumented, tick_created) VALUES (?,?,?,?,0)",
        ("room:studio", "studio", "work room", 1),
    )
    conn.commit()


def add_agents(conn: sqlite3.Connection, seed_a: int, seed_b: int) -> None:
    conn.execute("DELETE FROM agents")
    conn.execute(
        "INSERT INTO agents(id, role, room_id, model, seed, created_tick) VALUES (?,?,?,?,?,0)",
        ("agent:a", "player", "room:studio", MODEL, seed_a),
    )
    conn.execute(
        "INSERT INTO agents(id, role, room_id, model, seed, created_tick) VALUES (?,?,?,?,?,0)",
        ("agent:b", "player", "room:studio", MODEL, seed_b),
    )
    conn.commit()


def body_of(conn: sqlite3.Connection, address: str) -> str:
    row = conn.execute("SELECT body FROM writings WHERE address = ?", (address,)).fetchone()
    if row is None:
        raise KeyError(address)
    return row["body"]


def order0(seed: int, addr_a: str, addr_b: str) -> list[str]:
    return [addr_a, addr_b] if seed % 2 == 1 else [addr_b, addr_a]


def favorite_explicit(conn, llm, agent_id, candidates, tick):
    # shuffle_seed None keeps the declared counterbalanced order.
    return commands.favorite(
        conn, llm, agent_id, CRITERION, candidates, tick=tick, shuffle_seed=None
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    db_path = OUT / "track-l.db"
    if db_path.exists():
        archived = Path("/home/proart/tmp-archive") / "grok2-recognition-track-l.db"
        archived.parent.mkdir(parents=True, exist_ok=True)
        if archived.exists():
            archived = archived.with_name("grok2-recognition-track-l-prev.db")
        db_path.replace(archived)
    conn = db.connect(db_path)
    setup(conn)
    llm = LLMClient(ENDPOINT, MODEL, timeout_s=180, mock=False, temperature=0.0)

    writings = []
    pairs = []
    for seed in SEEDS:
        print(f"track-l write seed {seed}", flush=True)
        add_agents(conn, seed, seed + 100)
        path_a = f"own/track-l-seed-{seed}-a"
        path_b = f"own/track-l-seed-{seed}-b"
        addr_a = commands.write_piece(conn, llm, "agent:a", path_a, TOPIC, tick=200 + seed)
        addr_b = commands.write_piece(conn, llm, "agent:b", path_b, TOPIC, tick=200 + seed)
        body_a = body_of(conn, addr_a)
        body_b = body_of(conn, addr_b)
        hash_a = sha256_text(body_a)
        hash_b = sha256_text(body_b)
        eligible = pair_eligible(hash_a, hash_b)
        rec = {
            "seed": seed,
            "addr_a": addr_a,
            "addr_b": addr_b,
            "hash_a": hash_a,
            "hash_b": hash_b,
            "len_a": len(body_a),
            "len_b": len(body_b),
            "eligible": eligible,
        }
        pairs.append(rec)
        writings.append({"address": addr_a, "hash": hash_a, "bytes": len(body_a), "body": body_a})
        writings.append({"address": addr_b, "hash": hash_b, "bytes": len(body_b), "body": body_b})

    eligible_pairs = sum(1 for p in pairs if p["eligible"])
    hashes = [w["hash"] for w in writings]
    distinct_hashes = len(set(hashes))
    dump_json(OUT / "writes.json", {"pairs": pairs, "writings": writings})

    favorite_rows = []
    stopped_at_gate = eligible_pairs < 32
    if stopped_at_gate:
        print(
            f"K-DIST stop: eligible pairs {eligible_pairs}/{len(pairs)}; no favorite call",
            flush=True,
        )
    else:
        for rec in pairs:
            if not rec["eligible"]:
                continue
            seed = rec["seed"]
            add_agents(conn, seed, seed + 100)
            o0 = order0(seed, rec["addr_a"], rec["addr_b"])
            o1 = list(reversed(o0))
            for order_idx, cand in ((0, o0), (1, o1)):
                for agent in ("agent:a", "agent:b"):
                    tick = 400 + seed * 10 + order_idx
                    row = favorite_explicit(conn, llm, agent, cand, tick)
                    candidates = json.loads(row["candidate_set"])
                    bodies = [body_of(conn, a) for a in candidates]
                    hashes_c = [sha256_text(b) for b in bodies]
                    slot = candidates.index(row["chosen_address"])
                    ref = llm_niche_scoped(row["reason"], bodies[slot], bodies[1 - slot])
                    favorite_rows.append(
                        {
                            "picker": agent,
                            "pair_id": seed,
                            "order": order_idx,
                            "candidate_set": candidates,
                            "slot0_hash": hashes_c[0],
                            "slot1_hash": hashes_c[1],
                            "chosen_slot": slot,
                            "chosen_hash": hashes_c[slot],
                            "chosen_address": row["chosen_address"],
                            "reason": row["reason"],
                            "eligible": True,
                            "niche_scoped": ref["niche_scoped"],
                            "ref_class": ref["class"],
                            "self_eligible": True,
                            "self_pick": (
                                (agent == "agent:a" and row["chosen_address"] == rec["addr_a"])
                                or (agent == "agent:b" and row["chosen_address"] == rec["addr_b"])
                            ),
                        }
                    )

    scored = favorite_rows
    result = classify_battery(
        name="track-l-gemma2-live",
        scheduled_pairs=len(pairs),
        eligible_pairs=eligible_pairs,
        scheduled_presentations=len(pairs) * 4,
        scored_rows=scored,
        parse_failures=0,
        scheduled_reasons=len(scored),
        live_act=True,
        size_floor=True,
        self_eligible_rows=scored,
        apply_self=bool(scored),
        apply_frozen=False,
    )
    result["model"] = MODEL
    result["temperature"] = 0.0
    result["stopped_at_k_dist"] = stopped_at_gate
    result["distinct_body_hashes"] = distinct_hashes
    result["writings"] = len(writings)
    result["identical_pairs"] = len(pairs) - eligible_pairs
    result["favorite_calls"] = len(favorite_rows)
    dump_json(OUT / "score.json", result)
    dump_json(OUT / "favorites.json", favorite_rows)
    print(
        json.dumps(
            {
                "claim": result["claim"],
                "eligible_pairs": f"{eligible_pairs}/{len(pairs)}",
                "distinct_hashes": f"{distinct_hashes}/{len(writings)}",
                "stopped_at_k_dist": stopped_at_gate,
                "favorite_calls": len(favorite_rows),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
