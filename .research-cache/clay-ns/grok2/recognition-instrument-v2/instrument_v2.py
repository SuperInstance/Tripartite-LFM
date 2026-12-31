"""REF-v2 scorer. Thresholds are the frozen PRE-REGISTRATION.md.

A named bit counts as shared only when the picker's home facet carries
independent evidence on it. Independence is world-id binding: evidence
earned in another world is not independent, even when bit indices or
conjunction strings coincide.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

PREREG_SHA256 = "1660c7fcb3300524e1ff20ba6ef1644986f4bff16205614d2cabea29887c4683"
BRIDGE_ROWS_SHA256 = "aca3f2201312c42e3f5fe04a4cf115bd4ccb27c811808466c41163ed0ea83336"
REF_BAR = 0.50
ACTION_BASE = 448
WORLD_BITS = 448
ACTION_BITS = 64

IDENTITY_PREFIX = {
    "A": "2e1e7ef6364d41ed",
    "B": "29cf0db077ab70c5",
    "C": "2a04dd563b714fab",
    "D": "b0db84d9f91a1ec8",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rate(num: int, den: int) -> str:
    if den == 0:
        return f"{num}/{den} (n/a)"
    return f"{num}/{den} ({num / den:.3f})"


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def parse_bit(tok: str) -> int | None:
    if len(tok) < 2:
        return None
    kind, num = tok[0], tok[1:]
    if not num.isdigit():
        return None
    n = int(num)
    if kind == "b" and n < WORLD_BITS:
        return n
    if kind == "a" and n < ACTION_BITS:
        return ACTION_BASE + n
    return None


def parse_bit_list(text: str) -> list[int] | None:
    if text == "":
        return []
    out = []
    for tok in text.split(","):
        bit = parse_bit(tok)
        if bit is None:
            return None
        out.append(bit)
    return out


def parse_reason(text: str) -> dict[str, Any] | None:
    parts = text.split(" ")
    if len(parts) < 4:
        return None
    world, step_tok, stance, kind = parts[0], parts[1], parts[2], parts[3]
    if not step_tok.startswith("p"):
        return None
    try:
        step = int(step_tok[1:])
    except ValueError:
        return None
    if stance not in {"seek", "avoid", "explore"}:
        return None
    if kind == "blank":
        if len(parts) != 4:
            return None
        return {"world": world, "step": step, "stance": stance, "kind": "blank", "bits": "", "named": []}
    if kind == "concept":
        if len(parts) != 9 or parts[5] != "bits" or parts[7] != "evidence":
            return None
        named = parse_bit_list(parts[6])
        if named is None:
            return None
        return {
            "world": world,
            "step": step,
            "stance": stance,
            "kind": "concept",
            "id": parts[4],
            "bits": parts[6],
            "named": named,
            "evidence": parts[8],
        }
    if kind == "signal":
        if len(parts) != 7 or parts[4] != "bits" or parts[6] != "evidence":
            return None
        named = parse_bit_list(parts[5])
        if named is None:
            return None
        return {
            "world": world,
            "step": step,
            "stance": stance,
            "kind": "signal",
            "bits": parts[5],
            "named": named,
            "evidence": parts[7],
        }
    return None


def concept_owned(named_bits_text: str, concepts: list[dict[str, Any]] | list[str]) -> bool:
    for c in concepts:
        if isinstance(c, str):
            if c == named_bits_text:
                return True
        else:
            if c.get("bits") == named_bits_text and int(c.get("pos", 0)) + int(c.get("neg", 0)) > 0:
                return True
    return False


def v1_niche_scoped(
    named: list[int],
    chosen_vocab: list[int],
    other_vocab: list[int],
    evidence: set[int],
    blank: bool,
) -> bool:
    if blank or not named:
        return False
    chosen_shared = sorted(b for b in named if b in set(chosen_vocab) and b in evidence)
    other_shared = sorted(b for b in named if b in set(other_vocab) and b in evidence)
    return bool(chosen_shared) and chosen_shared != other_shared


def independent_shared(
    named: list[int],
    vocab: list[int],
    evidence: set[int],
    independent: bool,
) -> list[int]:
    if not independent:
        return []
    vocab_set = set(vocab)
    return sorted(b for b in named if b in vocab_set and b in evidence)


def ref_v2(
    *,
    reason: str,
    chosen_vocab: list[int],
    other_vocab: list[int],
    home_evidence_bits: list[int],
    home_concepts: list[Any],
    picker_home_world: str,
    chosen_world: str,
    other_world: str,
) -> dict[str, Any]:
    parsed = parse_reason(reason)
    evidence = set(home_evidence_bits)
    if parsed is None:
        return {
            "class": "unparsed",
            "ref_v2": False,
            "v1_scoped": False,
            "independent": False,
            "named": [],
        }
    if parsed["kind"] == "blank":
        return {
            "class": "generic",
            "ref_v2": False,
            "v1_scoped": False,
            "independent": picker_home_world == chosen_world,
            "named": [],
        }
    named = list(parsed["named"])
    v1 = v1_niche_scoped(named, chosen_vocab, other_vocab, evidence, False)
    independent = picker_home_world == chosen_world
    other_independent = picker_home_world == other_world
    if not named:
        return {
            "class": "generic",
            "ref_v2": False,
            "v1_scoped": v1,
            "independent": independent,
            "named": named,
        }
    if any(b not in evidence for b in named):
        klass = "address-coincidence" if not independent else "off-niche"
        return {
            "class": klass,
            "ref_v2": False,
            "v1_scoped": v1,
            "independent": independent,
            "named": named,
        }
    if parsed["kind"] == "concept" and not concept_owned(parsed["bits"], home_concepts):
        klass = "address-coincidence" if not independent else "unowned-concept"
        return {
            "class": klass,
            "ref_v2": False,
            "v1_scoped": v1,
            "independent": independent,
            "named": named,
        }
    if not independent:
        return {
            "class": "address-coincidence",
            "ref_v2": False,
            "v1_scoped": v1,
            "independent": False,
            "named": named,
            "counts_exist": True,
        }
    chosen_set = set(chosen_vocab)
    if any(b not in chosen_set for b in named):
        return {
            "class": "offvocab",
            "ref_v2": False,
            "v1_scoped": v1,
            "independent": True,
            "named": named,
        }
    chosen_shared = independent_shared(named, chosen_vocab, evidence, True)
    other_shared = independent_shared(named, other_vocab, evidence, other_independent)
    if chosen_shared and chosen_shared != other_shared:
        return {
            "class": "referential",
            "ref_v2": True,
            "v1_scoped": v1,
            "independent": True,
            "named": named,
            "chosen_shared": chosen_shared,
            "other_shared": other_shared,
        }
    return {
        "class": "unscoped",
        "ref_v2": False,
        "v1_scoped": v1,
        "independent": True,
        "named": named,
        "chosen_shared": chosen_shared,
        "other_shared": other_shared,
    }


def share(rows: list[dict[str, Any]], key: str = "ref_v2") -> tuple[int, int]:
    return sum(1 for r in rows if r.get(key)), len(rows)


def class_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    out: dict[str, int] = {}
    for r in rows:
        k = str(r.get("ref_class"))
        out[k] = out.get(k, 0) + 1
    return out


def check_identities(minds: list[dict[str, Any]]) -> dict[str, Any]:
    by_id = {m["id"]: m for m in minds}
    mismatches = []
    matched = {}
    for mid, prefix in IDENTITY_PREFIX.items():
        got = by_id[mid]["identity"]
        matched[mid] = got[:16]
        if not got.startswith(prefix):
            mismatches.append({"id": mid, "expected": prefix, "got": got[:16]})
    return {
        "ok": not mismatches,
        "matched": matched,
        "mismatches": mismatches,
    }


def compare_replay_picks(
    recorded: list[dict[str, Any]], replay: list[dict[str, Any]]
) -> dict[str, Any]:
    if len(recorded) != len(replay):
        return {
            "ok": False,
            "recorded": len(recorded),
            "replay": len(replay),
            "reason_mismatch": None,
            "slot_mismatch": None,
        }
    reason_mismatch = 0
    slot_mismatch = 0
    author_mismatch = 0
    for a, b in zip(recorded, replay):
        if a["reason"] != b["reason"]:
            reason_mismatch += 1
        if int(a["chosen_slot"]) != int(b["chosen_slot"]):
            slot_mismatch += 1
        if a["chosen_author"] != b["chosen_author"]:
            author_mismatch += 1
        if int(a["trial"]) != int(b["trial"]) or a["picker"] != b["picker"]:
            return {
                "ok": False,
                "order_mismatch": True,
                "trial_recorded": a["trial"],
                "trial_replay": b["trial"],
            }
    return {
        "ok": reason_mismatch == 0 and slot_mismatch == 0 and author_mismatch == 0,
        "n": len(recorded),
        "reason_mismatch": reason_mismatch,
        "slot_mismatch": slot_mismatch,
        "author_mismatch": author_mismatch,
    }


def score_recorded(
    recorded: list[dict[str, Any]],
    minds: list[dict[str, Any]],
    writings: list[dict[str, Any]],
) -> dict[str, Any]:
    mind = {m["id"]: m for m in minds}
    writing = {(w["author"], int(w["index"])): w for w in writings}
    annotated = []
    for row in recorded:
        picker = mind[row["picker"]]
        idx = int(row["writing_index"])
        chosen_w = writing[(row["chosen_author"], idx)]
        other_author = row["cand1_author"] if int(row["chosen_slot"]) == 0 else row["cand0_author"]
        other_w = writing[(other_author, idx)]
        scored = ref_v2(
            reason=row["reason"],
            chosen_vocab=list(chosen_w["vocab"]),
            other_vocab=list(other_w["vocab"]),
            home_evidence_bits=list(picker["evidence_bits"]),
            home_concepts=list(picker["concept_table"]),
            picker_home_world=picker["home_world"],
            chosen_world=chosen_w["world"],
            other_world=other_w["world"],
        )
        annotated.append(
            {
                **row,
                "ref_v2": scored["ref_v2"],
                "ref_class": scored["class"],
                "v1_scoped": scored["v1_scoped"],
                "independent": scored["independent"],
                "named_bits": scored["named"],
                "chosen_vocab": chosen_w["vocab"],
                "other_vocab": other_w["vocab"],
                "picker_home_world": picker["home_world"],
                "chosen_world": chosen_w["world"],
            }
        )

    def subset(**kw: Any) -> list[dict[str, Any]]:
        out = annotated
        for k, v in kw.items():
            out = [r for r in out if r.get(k) == v]
        return out

    slices = {
        "dev_act1": subset(arm="DEV", act="act1-sibling"),
        "dev_all": subset(arm="DEV"),
        "foreign_act1": subset(arm="FOREIGN", act="act1-sibling"),
        "foreign_all": subset(arm="FOREIGN"),
        "foreign_act2": subset(arm="FOREIGN", act="act2-niche"),
        "frozen_act1": subset(arm="FROZEN", act="act1-sibling"),
        "frozen_all": subset(arm="FROZEN"),
    }
    matrix = {}
    for name, rows in slices.items():
        k, n = share(rows, "ref_v2")
        v1k, _ = share(rows, "v1_scoped")
        matrix[name] = {
            "ref_v2": k,
            "den": n,
            "share": (k / n) if n else None,
            "v1_scoped": v1k,
            "classes": class_counts(rows),
        }

    i_same_act1 = matrix["dev_act1"]["share"] is not None and matrix["dev_act1"]["share"] >= REF_BAR
    i_same_all = matrix["dev_all"]["share"] is not None and matrix["dev_all"]["share"] >= REF_BAR
    i_foreign = (
        matrix["foreign_act1"]["share"] is not None and matrix["foreign_act1"]["share"] < REF_BAR
    )
    # Separation kill uses I-SAME on same-niche developing minds and
    # I-FOREIGN on foreign-niche minds reading the same grid writings.
    # Act1 is the same-grid-writings comparison. All-DEV is reported beside it.
    separates = bool(i_same_act1 and i_foreign)
    return {
        "annotated": annotated,
        "matrix": matrix,
        "i_same_act1": i_same_act1,
        "i_same_all": i_same_all,
        "i_foreign": i_foreign,
        "separates": separates,
        "prereg_sha256": PREREG_SHA256,
    }


def pair_eligible(hash_a: str, hash_b: str) -> bool:
    return bool(hash_a) and bool(hash_b) and hash_a != hash_b


def score_live(rows: list[dict[str, Any]], writings: list[dict[str, Any]]) -> dict[str, Any]:
    # Distinctness on scheduled DEV pairs, from writings A_i / B_i.
    a_hash = {int(w["index"]): w["hash"] for w in writings if w["author"] == "A"}
    b_hash = {int(w["index"]): w["hash"] for w in writings if w["author"] == "B"}
    af_hash = {int(w["index"]): w["hash"] for w in writings if w["author"] == "AF"}
    bf_hash = {int(w["index"]): w["hash"] for w in writings if w["author"] == "BF"}
    scheduled = 48
    eligible_ids = [i for i in range(scheduled) if pair_eligible(a_hash[i], b_hash[i])]
    frozen_eligible_ids = [i for i in range(scheduled) if pair_eligible(af_hash[i], bf_hash[i])]

    annotated = []
    for row in rows:
        scored = ref_v2(
            reason=row["reason"],
            chosen_vocab=list(row["chosen_vocab"]),
            other_vocab=list(row["other_vocab"]),
            home_evidence_bits=list(row["home_evidence_bits"]),
            home_concepts=list(row["home_concepts"]),
            picker_home_world=row["picker_home_world"],
            chosen_world=row["chosen_world"],
            other_world=row["other_world"],
        )
        annotated.append(
            {
                **row,
                "ref_v2": scored["ref_v2"],
                "ref_class": scored["class"],
                "v1_scoped": scored["v1_scoped"],
                "independent": scored["independent"],
            }
        )

    def live_slice(act: str, pickers: set[str], eligible: set[int]) -> list[dict[str, Any]]:
        return [
            r
            for r in annotated
            if r["act"] == act and r["picker"] in pickers and int(r["pair_id"]) in eligible
        ]

    same = live_slice("dev-sibling", {"A", "B", "C"}, set(eligible_ids))
    foreign = live_slice("dev-sibling", {"D", "E", "F"}, set(eligible_ids))
    frozen = live_slice("frozen-author-sibling", {"A", "B", "C"}, set(frozen_eligible_ids))
    self_rows = [r for r in same if r.get("self_eligible")]

    def pack(rows: list[dict[str, Any]]) -> dict[str, Any]:
        k, n = share(rows, "ref_v2")
        v1k, _ = share(rows, "v1_scoped")
        slot2 = sum(1 for r in rows if int(r["chosen_slot"]) == 1)
        return {
            "ref_v2": k,
            "den": n,
            "share": (k / n) if n else None,
            "v1_scoped": v1k,
            "second_slot": slot2,
            "classes": class_counts(rows),
            "parse_failures": sum(1 for r in rows if not r.get("parse_ok")),
            "verify_failures": sum(1 for r in rows if not r.get("verifies")),
        }

    same_pack = pack(same)
    foreign_pack = pack(foreign)
    frozen_pack = pack(frozen)
    i_same = same_pack["share"] is not None and same_pack["share"] >= REF_BAR
    i_foreign = foreign_pack["share"] is not None and foreign_pack["share"] < REF_BAR
    dist_ok = len(eligible_ids) >= 32
    separates = bool(dist_ok and i_same and i_foreign)
    picker_same = {}
    for pid in ["A", "B", "C", "D", "E", "F"]:
        picker_same[pid] = pack(live_slice("dev-sibling", {pid}, set(eligible_ids)))
    return {
        "annotated": annotated,
        "scheduled_pairs": scheduled,
        "eligible_pairs": len(eligible_ids),
        "excluded_pairs": scheduled - len(eligible_ids),
        "eligible_ids": eligible_ids,
        "frozen_eligible_pairs": len(frozen_eligible_ids),
        "frozen_excluded_pairs": scheduled - len(frozen_eligible_ids),
        "dist_ok": dist_ok,
        "same": same_pack,
        "foreign": foreign_pack,
        "frozen": frozen_pack,
        "self_eligible": pack(self_rows),
        "self_picks": sum(1 for r in self_rows if r.get("self_pick")),
        "self_den": len(self_rows),
        "by_picker": picker_same,
        "i_same": i_same,
        "i_foreign": i_foreign,
        "separates": separates,
        "scheduled_dev_picks": sum(1 for r in annotated if r["act"] == "dev-sibling"),
        "scheduled_frozen_picks": sum(1 for r in annotated if r["act"] == "frozen-author-sibling"),
        "prereg_sha256": PREREG_SHA256,
    }


def dump_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
