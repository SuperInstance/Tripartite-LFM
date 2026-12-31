#!/usr/bin/env python3
"""Record the society writing-distinctness favorite graph into a rooms SQLite database.

Instrumented favorites go through rooms.judge.record_favorite.
Tap rows (instrumented=0) cannot attach a criterion in a non-instrumented
room, so they are inserted by direct SQL after a measured refusal fixture.
Writing bodies are the reconstructed transcripts whose hashes matched
out/writings.jsonl.
"""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

ROOMS_ROOT = Path(__file__).resolve().parents[1] / "rooms"
sys.path.insert(0, str(ROOMS_ROOT))

from rooms import addresses, db, judge, writings  # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
DB_PATH = OUT / "rooms.sqlite"


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def main() -> int:
    bodies = load_jsonl(OUT / "writings-bodies.jsonl")
    hashes = load_jsonl(OUT / "writings.jsonl")
    favs = load_jsonl(OUT / "socfav.jsonl")
    visits = load_jsonl(OUT / "visits.jsonl")
    if len(bodies) != len(hashes):
        raise SystemExit(f"body/hash count mismatch {len(bodies)}/{len(hashes)}")
    for body, meta in zip(bodies, hashes):
        if body["addr"] != meta["addr"] or body["hash"] != meta["hash"]:
            raise SystemExit(f"body hash mismatch {body['addr']}")

    if DB_PATH.exists():
        raise SystemExit(f"refusing to overwrite existing {DB_PATH}")

    conn = db.connect(DB_PATH)
    rooms = [
        ("room:niche:grid", "grid", 1),
        ("room:niche:bandit", "bandit", 1),
        ("room:niche:sequence", "sequence", 1),
        ("room:niche:ttt", "ttt", 1),
        ("room:tap", "tap", 0),
    ]
    for room_id, name, instrumented in rooms:
        addresses.room(room_id)
        conn.execute(
            "INSERT INTO rooms(id, name, description, instrumented, tick_created) VALUES (?, ?, ?, ?, 0)",
            (room_id, name, f"SOCIETY-WRITING-DISTINCTNESS {name}", instrumented),
        )

    minds = [
        (1, "grid", False),
        (2, "grid", False),
        (3, "grid", False),
        (101, "grid", True),
        (4, "bandit", False),
        (5, "bandit", False),
        (6, "bandit", False),
        (102, "bandit", True),
        (7, "sequence", False),
        (8, "sequence", False),
        (9, "sequence", False),
        (103, "sequence", True),
        (104, "ttt", True),
    ]
    for seed, niche, frozen in minds:
        agent_id = addresses.agent(f"seed-{seed}")
        conn.execute(
            "INSERT INTO agents(id, role, room_id, model, seed, created_tick) VALUES (?, ?, ?, ?, ?, 0)",
            (agent_id, "frozen" if frozen else "developing", f"room:niche:{niche}", "dianoia", seed),
        )
    conn.commit()

    stored = 0
    for body in bodies:
        path = body["addr"].split(":", 1)[1]
        room_id = f"room:niche:{body['niche']}"
        addr = writings.store_writing(
            conn,
            path,
            body["body"] + "\n",
            tick=0,
            author_agent=addresses.agent(f"seed-{body['seed']}"),
            room_id=room_id,
            title=path,
        )
        addresses.validate(addr)
        if not addresses.exists(addr, conn):
            raise SystemExit(f"writing missing after store: {addr}")
        stored += 1

    visit_ok = 0
    for visit, fav_ab in zip(visits, favs[0::2]):
        if fav_ab["picker"] != visit["seed"] or fav_ab["landing"] != visit["niche"]:
            raise SystemExit(f"visit/favorite mismatch seq {visit['seq']}")
        target = addresses.room(visit["niche"])
        judge.record_visit(
            conn,
            agent_id=f"seed-{visit['seed']}",
            target_address=target,
            response=f"visit {visit['niche']} before favorite pair {visit['seq']}",
            tick=visit["seq"],
            seed=visit["seed"],
        )
        visit_ok += 1

    instrumented_ok = 0
    tap_rows = []
    for fav in favs:
        candidate_set = [fav["writing_a"], fav["writing_b"]]
        if fav["order"] == "BA":
            candidate_set = [fav["writing_b"], fav["writing_a"]]
        if fav["instrumented"]:
            judge.record_favorite(
                conn,
                agent_id=f"seed-{fav['picker']}",
                criterion=fav["criterion"],
                candidate_set=candidate_set,
                chosen_address=fav["chosen"],
                reason=fav["reason"] if fav["reason"].strip() else "blank-reason",
                tick=fav["trial"],
                seed=fav["picker"],
            )
            instrumented_ok += 1
        else:
            tap_rows.append((fav, candidate_set))

    # Tap fixture: a writing in the non-instrumented tap room must refuse a criterion.
    tap_addr = writings.store_writing(
        conn,
        "tap/fixture",
        "tap fixture body\n",
        tick=0,
        author_agent=None,
        room_id="room:tap",
        title="tap-fixture",
    )
    tap_refused = False
    tap_error = ""
    try:
        judge.record_favorite(
            conn,
            agent_id="seed-1",
            criterion="familiar",
            candidate_set=[tap_addr, bodies[0]["addr"]],
            chosen_address=tap_addr,
            reason="tap fixture",
            tick=0,
            seed=1,
        )
    except judge.JudgeError as exc:
        tap_refused = True
        tap_error = str(exc)

    tap_sql = 0
    for fav, candidate_set in tap_rows:
        cleaned = [addresses.validate(a) for a in candidate_set]
        chosen = addresses.validate(fav["chosen"])
        conn.execute(
            """INSERT INTO favorites(agent_id, criterion, candidate_set, chosen_address, reason, tick, seed)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                addresses.agent(f"seed-{fav['picker']}"),
                f"tap:{fav['criterion']}",
                json.dumps(cleaned),
                chosen,
                fav["reason"] if fav["reason"].strip() else "tap",
                fav["trial"],
                fav["picker"],
            ),
        )
        tap_sql += 1
    conn.commit()

    n_fav = conn.execute("SELECT COUNT(*) FROM favorites").fetchone()[0]
    n_vis = conn.execute("SELECT COUNT(*) FROM visits").fetchone()[0]
    n_wr = conn.execute("SELECT COUNT(*) FROM writings").fetchone()[0]
    n_ag = conn.execute("SELECT COUNT(*) FROM agents").fetchone()[0]
    n_rm = conn.execute("SELECT COUNT(*) FROM rooms").fetchone()[0]
    tap_room = conn.execute("SELECT instrumented FROM rooms WHERE id = 'room:tap'").fetchone()[0]
    conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    conn.close()

    report = OUT / "rooms-record.txt"
    report.write_text(
        "\n".join(
            [
                "# SOCIETY-WRITING-DISTINCTNESS rooms recording",
                f"db {DB_PATH}",
                f"writings_stored {stored}/{len(bodies)}",
                f"visits_recorded {visit_ok}/{len(visits)}",
                f"instrumented_favorites_via_judge {instrumented_ok}/{sum(1 for f in favs if f['instrumented'])}",
                f"tap_favorites_via_sql {tap_sql}/{sum(1 for f in favs if not f['instrumented'])}",
                f"tap_room_instrumented {tap_room}",
                f"tap_judge_refused {str(tap_refused).lower()}",
                f"tap_judge_error {tap_error}",
                f"rooms_rows {n_rm}/5",
                f"agents_rows {n_ag}/13",
                f"writings_rows {n_wr}/{stored + 1}",
                f"visits_rows {n_vis}/{len(visits)}",
                f"favorites_rows {n_fav}/{len(favs)}",
                "",
            ]
        ),
        encoding="utf-8",
    )
    print(report.read_text(encoding="utf-8"))
    if not (
        stored == len(bodies)
        and visit_ok == len(visits)
        and instrumented_ok == sum(1 for f in favs if f["instrumented"])
        and tap_sql == sum(1 for f in favs if not f["instrumented"])
        and tap_refused
        and n_fav == len(favs)
        and n_vis == len(visits)
    ):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
