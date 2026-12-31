#!/usr/bin/env python3
"""Frozen scorer from PRE-REGISTRATION.md. Does not call a model."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOKEN = re.compile(r"[a-z]{5,}")
STOP = {
    "which",
    "would",
    "leave",
    "next",
    "agent",
    "lands",
    "here",
    "three",
    "lines",
    "budget",
    "piece",
    "first",
    "second",
    "more",
    "than",
    "that",
    "this",
    "with",
    "from",
    "they",
    "them",
    "their",
    "there",
    "about",
    "because",
    "still",
    "after",
    "before",
    "under",
    "where",
    "while",
    "whose",
    "being",
    "other",
    "these",
    "those",
    "into",
    "only",
    "also",
    "then",
    "have",
    "been",
    "were",
    "will",
    "your",
}
MANNER = {
    "voice",
    "diction",
    "rhythm",
    "stance",
    "tone",
    "cadence",
    "phrasing",
    "style",
    "habit",
    "manner",
}


def tokens(text: str) -> set[str]:
    return {t for t in TOKEN.findall(text.lower()) if t not in STOP}


def distinctive(body: str, other: str) -> set[str]:
    return tokens(body) - tokens(other)


def score_reason(reason: str, chosen_dist: set[str]) -> dict:
    low = reason.lower()
    content_hits = sorted(t for t in chosen_dist if re.search(rf"\b{re.escape(t)}\b", low))
    manner_hits = sorted(t for t in MANNER if re.search(rf"\b{re.escape(t)}\b", low))
    content = bool(content_hits)
    manner = bool(manner_hits)
    position_mention = bool(
        re.search(r"\b(first|second|slot)\b", low)
        or "the second piece" in low
        or "the first piece" in low
    )
    position_only = position_mention and not content and not manner
    return {
        "content_referential": content,
        "manner_referential": manner,
        "voice_referential": content or manner,
        "position_only": position_only,
        "content_hits": content_hits,
        "manner_hits": manner_hits,
    }


def second_slot(row: dict) -> bool:
    return row.get("chosen_address") == row["candidate_set"][1]


def summarize(rows: list[dict]) -> dict:
    n = len(rows)
    voice = sum(1 for r in rows if r["score"]["voice_referential"])
    content = sum(1 for r in rows if r["score"]["content_referential"])
    manner = sum(1 for r in rows if r["score"]["manner_referential"])
    second = sum(1 for r in rows if second_slot(r))
    pair_agree = 0
    pairs = {}
    parse_fail = sum(1 for r in rows if not r["score"].get("parse_ok", True))
    for r in rows:
        pairs.setdefault(r["seed"], []).append(r)
    for seed, group in pairs.items():
        if (
            len(group) == 2
            and group[0].get("chosen_address")
            and group[0]["chosen_address"] == group[1]["chosen_address"]
        ):
            pair_agree += 1
    position_artifact = n > 0 and (second / n) >= 0.80
    recognition = (
        n == 10
        and voice >= 6
        and not position_artifact
        and not (
            pair_agree == 5
            and all(not r["score"]["voice_referential"] for r in rows)
        )
    )
    # The third recognition clause in the pre-reg: pair agreement is not 10/10
    # with identical generic reasons. 5 seeds × 2 agents = 10 rows, so 5/5
    # seed-pair agreement is the 10/10 analogue.
    if pair_agree == len(pairs) and voice == 0:
        recognition = False
    return {
        "n": n,
        "voice_referential": voice,
        "content_referential": content,
        "manner_referential": manner,
        "second_slot": second,
        "pair_agreement": pair_agree,
        "pair_agreement_den": len(pairs),
        "position_artifact": position_artifact,
        "parse_fail": parse_fail,
        "recognition_holds": recognition,
    }


def main() -> None:
    results_path = ROOT / "raw" / "favorite-rows.json"
    payload = json.loads(results_path.read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "raw" / "manifest.json").read_text(encoding="utf-8"))
    bodies = {}
    for item in manifest:
        bodies[item["address"]] = (ROOT / "raw" / "stripped" / f"{item['slug']}.txt").read_text(
            encoding="utf-8"
        )
    pair_addrs = {}
    for item in manifest:
        pair_addrs.setdefault(item["pair"], {})[item["role"]] = item["address"]

    dist = {}
    for pair, roles in pair_addrs.items():
        a, b = roles["A"], roles["B"]
        dist[a] = distinctive(bodies[a], bodies[b])
        dist[b] = distinctive(bodies[b], bodies[a])

    scored_rows = []
    for row in payload["rows"]:
        chosen = row["chosen_address"]
        scored = dict(row)
        if not row.get("parse_ok", True) or chosen not in dist:
            scored["score"] = {
                "content_referential": False,
                "manner_referential": False,
                "voice_referential": False,
                "position_only": False,
                "content_hits": [],
                "manner_hits": [],
                "parse_ok": False,
            }
        else:
            scored["score"] = score_reason(row["reason"], dist[chosen])
            scored["score"]["parse_ok"] = True
        scored_rows.append(scored)

    by_arm = {}
    for row in scored_rows:
        by_arm.setdefault((row["pair"], row["arm"]), []).append(row)

    summaries = {}
    kills = {}
    for pair in pair_addrs:
        summaries[pair] = {}
        for arm in ("decorative", "legible", "prose"):
            rows = by_arm.get((pair, arm), [])
            summaries[pair][arm] = summarize(rows) if rows else None
        d = summaries[pair]["decorative"]
        l = summaries[pair]["legible"]
        if d is None or l is None:
            kills[pair] = {"blocked": True, "kill_fires": True, "reason": "blocked or missing arm"}
        else:
            fires = l["voice_referential"] <= d["voice_referential"]
            kills[pair] = {
                "blocked": False,
                "V_L": l["voice_referential"],
                "V_D": d["voice_referential"],
                "den": 10,
                "kill_fires": fires,
            }

    unblocked = [p for p, k in kills.items() if not k["blocked"]]
    probe_kill = (not unblocked) or all(kills[p]["kill_fires"] for p in unblocked)

    out = {
        "distinctive_counts": {addr: len(toks) for addr, toks in dist.items()},
        "summaries": summaries,
        "kills": kills,
        "probe_kill_fires": probe_kill,
        "rows": scored_rows,
    }
    (ROOT / "raw" / "scores.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    (ROOT / "raw" / "distinctive-tokens.json").write_text(
        json.dumps({addr: sorted(toks) for addr, toks in dist.items()}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"probe_kill_fires": probe_kill, "kills": kills, "summaries": summaries}, indent=2))


if __name__ == "__main__":
    main()
