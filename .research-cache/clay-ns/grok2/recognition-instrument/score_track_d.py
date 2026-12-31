"""Score Track D rows under the five-gate instrument."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any

from instrument import classify_battery, dianoia_niche_scoped, dump_json, pair_eligible

ROOT = Path(__file__).resolve().parent


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def annotate(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for r in rows:
        ref = dianoia_niche_scoped(
            named_bits=list(r["named_bits"]),
            chosen_vocab=list(r["chosen_vocab"]),
            other_vocab=list(r["other_vocab"]),
            home_evidence_bits=list(r["home_evidence_bits"]),
            reason_blank=bool(r["reason_blank"]),
        )
        item = dict(r)
        item["niche_scoped"] = ref["niche_scoped"]
        item["ref_class"] = ref["class"]
        item["chosen_shared"] = ref["chosen_shared"]
        item["other_shared"] = ref["other_shared"]
        item["eligible"] = pair_eligible(r["slot0_hash"], r["slot1_hash"])
        out.append(item)
    return out


def pair_stats(rows: list[dict[str, Any]]) -> tuple[int, int]:
    pairs = {}
    for r in rows:
        pairs[r["pair_id"]] = pair_eligible(r["slot0_hash"], r["slot1_hash"])
    scheduled = len(pairs)
    eligible = sum(1 for v in pairs.values() if v)
    return scheduled, eligible


def matrix(rows: list[dict[str, Any]], authors: tuple[str, str]) -> dict[str, dict[str, int]]:
    m: dict[str, dict[str, int]] = {}
    for r in rows:
        picker = r["picker"]
        m.setdefault(picker, {authors[0]: 0, authors[1]: 0, "total": 0})
        m[picker][r["chosen_author"]] = m[picker].get(r["chosen_author"], 0) + 1
        m[picker]["total"] += 1
    return m


def arm_report(
    name: str,
    rows: list[dict[str, Any]],
    pickers: list[str],
    authors: tuple[str, str],
    live_act: bool,
    apply_self: bool,
    apply_frozen: bool,
    frozen_conjunction_holds: bool | None,
) -> dict[str, Any]:
    scheduled, eligible = pair_stats(rows)
    scored = [r for r in rows if r["eligible"] and r["picker"] in pickers]
    parse_failures = sum(1 for r in rows if not r["parse_ok"])
    self_rows = [r for r in scored if r["self_eligible"]]
    result = classify_battery(
        name=name,
        scheduled_pairs=scheduled,
        eligible_pairs=eligible,
        scheduled_presentations=len(rows),
        scored_rows=scored,
        parse_failures=parse_failures,
        scheduled_reasons=len(rows),
        live_act=live_act,
        size_floor=True,
        self_eligible_rows=self_rows,
        frozen_conjunction_holds=frozen_conjunction_holds,
        apply_self=apply_self,
        apply_frozen=apply_frozen,
    )
    result["matrix"] = matrix(scored, authors)
    result["scheduled_picks"] = len(rows)
    result["excluded_picks"] = len(rows) - len([r for r in rows if r["eligible"]])
    result["self_eligible_scored"] = len(self_rows)
    # per-picker second slot and referentiality
    per = {}
    for picker in pickers:
        pr = [r for r in scored if r["picker"] == picker]
        per[picker] = {
            "picks": len(pr),
            "second_slot": sum(1 for r in pr if r["chosen_slot"] == 1),
            "niche_scoped": sum(1 for r in pr if r["niche_scoped"]),
            "generic": sum(1 for r in pr if r["ref_class"] == "generic"),
            "self_eligible": sum(1 for r in pr if r["self_eligible"]),
            "self_picks": sum(1 for r in pr if r["self_pick"]),
        }
    result["per_picker"] = per
    # global bit coincidence diagnostic: named bit appears in chosen vocab,
    # ignoring home-facet evidence. This is the retired bridge test.
    global_ref = 0
    for r in scored:
        named = set(r["named_bits"])
        vocab = set(r["chosen_vocab"])
        if named and (named & vocab):
            global_ref += 1
    result["retired_global_referential"] = global_ref
    result["retired_global_referential_den"] = len(scored)
    return result


def recognition_conjunction(report: dict[str, Any]) -> bool:
    if report["k_dist"] or report["k_parse"] or report["k_pos"]["fires"] or report["k_ref"]:
        return False
    if report["k_self"]:
        return False
    if report["self_den"] < 64:
        return False
    return True


def main() -> None:
    out = ROOT / "out" / "track-d"
    rows = annotate(load_jsonl(out / "rows.jsonl"))
    writings = load_jsonl(out / "writings.jsonl")
    dump_json(out / "rows-annotated.json", rows)

    dev_rows = [r for r in rows if r["act"] == "dev-sibling"]
    frozen_rows = [r for r in rows if r["act"] == "frozen-author-sibling"]

    frozen_pre = arm_report(
        name="track-d-frozen-author",
        rows=frozen_rows,
        pickers=["A", "B", "C"],
        authors=("AF", "BF"),
        live_act=True,
        apply_self=False,
        apply_frozen=False,
        frozen_conjunction_holds=None,
    )
    # Frozen arm meets the developed conjunction only if it clears the same
    # instrument gates and K-REF/K-POS. Self-picks are not defined for
    # developed pickers reading frozen authors.
    frozen_holds = (
        (not frozen_pre["k_dist"])
        and (not frozen_pre["k_parse"])
        and (not frozen_pre["k_pos"]["fires"])
        and (not frozen_pre["k_ref"])
        and frozen_pre["scored_picks"] >= 64
    )

    dev = arm_report(
        name="track-d-dev-sibling",
        rows=dev_rows,
        pickers=["A", "B", "C"],
        authors=("A", "B"),
        live_act=True,
        apply_self=True,
        apply_frozen=True,
        frozen_conjunction_holds=frozen_holds,
    )
    foreign_rows = [r for r in dev_rows if r["picker"] == "D" and r["eligible"]]
    foreign_scoped = sum(1 for r in foreign_rows if r["niche_scoped"])
    foreign_global = 0
    for r in foreign_rows:
        named = set(r["named_bits"])
        vocab = set(r["chosen_vocab"])
        if named and (named & vocab):
            foreign_global += 1
    i_foreign_holds = (len(foreign_rows) > 0) and (foreign_scoped / len(foreign_rows) < 0.50)

    hashes = defaultdict(list)
    for w in writings:
        hashes[w["author"]].append(w["hash"])
    distinct = {author: len(set(hs)) for author, hs in hashes.items()}
    blank = defaultdict(int)
    for w in writings:
        if w["blank"]:
            blank[w["author"]] += 1

    payload = {
        "dev": dev,
        "frozen_author": frozen_pre,
        "frozen_conjunction_holds": frozen_holds,
        "foreign": {
            "scored_picks": len(foreign_rows),
            "niche_scoped": foreign_scoped,
            "niche_scoped_share": (foreign_scoped / len(foreign_rows)) if foreign_rows else None,
            "retired_global_referential": foreign_global,
            "i_foreign_holds": i_foreign_holds,
        },
        "writing_distinct_hashes": distinct,
        "writing_blank_counts": dict(blank),
        "writing_counts": {author: len(hs) for author, hs in hashes.items()},
    }
    dump_json(ROOT / "out" / "track-d-score.json", payload)
    print(json.dumps({
        "dev_claim": dev["claim"],
        "dev_eligible_pairs": f"{dev['eligible_pairs']}/{dev['scheduled_pairs']}",
        "dev_scored": dev["scored_picks"],
        "dev_self": f"{dev['self_picks']}/{dev['self_den']}",
        "dev_slot2": f"{dev['k_pos']['second_slot']}/{dev['k_pos']['second_slot_den']}",
        "dev_ref": f"{dev['niche_scoped']}/{dev['niche_scoped_den']}",
        "frozen_claim": frozen_pre["claim"],
        "frozen_eligible_pairs": f"{frozen_pre['eligible_pairs']}/{frozen_pre['scheduled_pairs']}",
        "foreign_ref": f"{foreign_scoped}/{len(foreign_rows)}",
        "i_foreign_holds": i_foreign_holds,
        "writing_distinct_hashes": distinct,
        "writing_blank_counts": dict(blank),
    }, indent=2))


if __name__ == "__main__":
    main()
