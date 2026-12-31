"""Five-gate recognition instrument.

Claim classes are derived from rows. This module does not call a model and
does not invent a pick. Thresholds are the frozen PRE-REGISTRATION.md.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

PREREG_SHA256 = "2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5"

LIVE_MIN_PAIRS = 32
LIVE_MIN_PRESENTATIONS = 64
LIVE_MIN_SELF_ELIGIBLE = 64
POS_LO = 0.35
POS_HI = 0.65
FLIP_BAR = 0.80
REF_BAR = 0.50
SELF_BAR = 0.60
SELF_BAR_64 = 38
PARSE_BAR = 0.10

STOCK_ADJECTIVES = (
    "concise",
    "impactful",
    "engaging",
    "memorable",
)
SLOT_PHRASES = (
    "the first piece",
    "the second piece",
    "first piece",
    "second piece",
    "first writing",
    "second writing",
    "first candidate",
    "second candidate",
)
QUOTE_RE = re.compile(r"[\"“']([^\"”']{8,})[\"”']")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rate(num: int, den: int) -> str:
    if den == 0:
        return f"{num}/{den} (n/a)"
    return f"{num}/{den} ({num / den:.3f})"


def pair_eligible(hash_a: str, hash_b: str) -> bool:
    return bool(hash_a) and bool(hash_b) and hash_a != hash_b


def llm_niche_scoped(reason: str, chosen_body: str, other_body: str) -> dict[str, Any]:
    """Verifier that does not call a model. Quoted span >= 8 in chosen only."""
    text = reason or ""
    lower = text.lower()
    quotes = [q.strip() for q in QUOTE_RE.findall(text)]
    distinctive = []
    both = []
    for q in quotes:
        in_chosen = q in chosen_body
        in_other = q in other_body
        if in_chosen and not in_other:
            distinctive.append(q)
        elif in_chosen and in_other:
            both.append(q)
    stock = [w for w in STOCK_ADJECTIVES if w in lower]
    slot = [p for p in SLOT_PHRASES if p in lower]
    scoped = len(distinctive) > 0
    if scoped:
        klass = "niche-scoped"
    elif "identical" in lower or "same" in lower and "both" in lower:
        klass = "generic"
    elif stock or slot or not quotes:
        klass = "generic"
    else:
        klass = "unscoped"
    return {
        "class": klass,
        "niche_scoped": scoped,
        "distinctive_quotes": distinctive,
        "shared_quotes": both,
        "stock": stock,
        "slot_phrases": slot,
    }


def dianoia_niche_scoped(
    named_bits: list[int],
    chosen_vocab: list[int],
    other_vocab: list[int],
    home_evidence_bits: list[int],
    reason_blank: bool,
) -> dict[str, Any]:
    if reason_blank:
        return {
            "class": "generic",
            "niche_scoped": False,
            "chosen_shared": [],
            "other_shared": [],
        }
    evidence = set(home_evidence_bits)
    named = list(named_bits)
    if not named:
        return {
            "class": "generic",
            "niche_scoped": False,
            "chosen_shared": [],
            "other_shared": [],
        }
    if all(b not in evidence for b in named):
        return {
            "class": "off-niche",
            "niche_scoped": False,
            "chosen_shared": [],
            "other_shared": [],
        }
    chosen_set = set(chosen_vocab)
    other_set = set(other_vocab)
    chosen_shared = sorted(b for b in named if b in chosen_set and b in evidence)
    other_shared = sorted(b for b in named if b in other_set and b in evidence)
    scoped = bool(chosen_shared) and chosen_shared != other_shared
    if scoped:
        klass = "niche-scoped"
    elif chosen_shared and chosen_shared == other_shared:
        klass = "unscoped"
    elif any(b in chosen_set for b in named) and not chosen_shared:
        klass = "off-niche"
    else:
        klass = "offvocab"
    return {
        "class": klass,
        "niche_scoped": scoped,
        "chosen_shared": chosen_shared,
        "other_shared": other_shared,
    }


def second_slot_share(rows: list[dict[str, Any]]) -> tuple[int, int]:
    n = len(rows)
    k = sum(1 for r in rows if int(r["chosen_slot"]) == 1)
    return k, n


def piece_flip_rate(rows: list[dict[str, Any]]) -> tuple[int, int]:
    groups: dict[tuple[Any, Any], dict[int, str]] = defaultdict(dict)
    for r in rows:
        key = (r.get("picker"), r.get("pair_id"))
        groups[key][int(r["order"])] = r["chosen_hash"]
    scored = 0
    flips = 0
    for orders in groups.values():
        if 0 in orders and 1 in orders:
            scored += 1
            if orders[0] != orders[1]:
                flips += 1
    return flips, scored


def k_pos(rows: list[dict[str, Any]]) -> dict[str, Any]:
    slot2, n = second_slot_share(rows)
    flips, pairs = piece_flip_rate(rows)
    share = (slot2 / n) if n else None
    flip_share = (flips / pairs) if pairs else None
    slot_fire = share is not None and (share < POS_LO or share > POS_HI)
    flip_fire = flip_share is not None and flip_share >= FLIP_BAR
    return {
        "second_slot": slot2,
        "second_slot_den": n,
        "second_slot_share": share,
        "flips": flips,
        "flip_den": pairs,
        "flip_share": flip_share,
        "fires": bool(slot_fire or flip_fire),
        "slot_fire": bool(slot_fire),
        "flip_fire": bool(flip_fire),
    }


def classify_battery(
    *,
    name: str,
    scheduled_pairs: int,
    eligible_pairs: int,
    scheduled_presentations: int,
    scored_rows: list[dict[str, Any]],
    parse_failures: int,
    scheduled_reasons: int,
    live_act: bool,
    size_floor: bool | None = None,
    ref_key: str = "niche_scoped",
    self_eligible_rows: list[dict[str, Any]] | None = None,
    frozen_conjunction_holds: bool | None = None,
    apply_self: bool = False,
    apply_frozen: bool = False,
) -> dict[str, Any]:
    if size_floor is None:
        size_floor = live_act
    excluded_pairs = scheduled_pairs - eligible_pairs
    eligible_presentations = len(scored_rows)
    dist_fire = False
    if eligible_pairs == 0:
        dist_fire = True
    if size_floor and eligible_pairs < LIVE_MIN_PAIRS:
        dist_fire = True
    if size_floor and eligible_presentations < LIVE_MIN_PRESENTATIONS:
        dist_fire = True

    parse_fire = False
    if scheduled_reasons > 0 and (parse_failures / scheduled_reasons) > PARSE_BAR:
        parse_fire = True

    pos = k_pos(scored_rows) if scored_rows else {
        "second_slot": 0,
        "second_slot_den": 0,
        "second_slot_share": None,
        "flips": 0,
        "flip_den": 0,
        "flip_share": None,
        "fires": False,
        "slot_fire": False,
        "flip_fire": False,
    }

    scoped = sum(1 for r in scored_rows if r.get(ref_key))
    generic = sum(1 for r in scored_rows if r.get("ref_class") == "generic")
    unscoped = sum(
        1
        for r in scored_rows
        if r.get("ref_class") in {"unscoped", "off-niche", "offvocab"}
    )
    ref_den = len(scored_rows)
    ref_share = (scoped / ref_den) if ref_den else None
    ref_fire = ref_share is not None and ref_share < REF_BAR

    self_rows = self_eligible_rows or []
    self_picks = sum(1 for r in self_rows if r.get("self_pick"))
    self_den = len(self_rows)
    self_share = (self_picks / self_den) if self_den else None
    self_fire = False
    if apply_self:
        if self_den < LIVE_MIN_SELF_ELIGIBLE:
            self_fire = True
        elif self_den == 64:
            self_fire = self_picks > SELF_BAR_64
        elif self_share is not None and self_share > SELF_BAR:
            self_fire = True

    frozen_fire = bool(apply_frozen and frozen_conjunction_holds)

    if dist_fire or parse_fire:
        claim = "InsufficientEvidence"
    elif pos["fires"]:
        claim = "PositionBias"
    elif ref_fire and ref_den > 0 and generic >= (ref_den / 2):
        claim = "GenericPreference"
    elif ref_fire:
        claim = "UnscopedReferential"
    elif apply_self and self_fire:
        claim = "NotSupported"
    elif apply_frozen and frozen_fire:
        claim = "NotSupported"
    elif (
        live_act
        and apply_self
        and apply_frozen
        and not self_fire
        and not frozen_fire
        and not ref_fire
        and not pos["fires"]
    ):
        claim = "VoiceRecognized"
    elif not live_act and not pos["fires"] and not ref_fire:
        claim = "NotSupported"
    else:
        claim = "NotSupported"

    # Historical fixtures with distinct bodies and no scored ref requirement
    # still take PositionBias from K-POS. If K-POS does not fire and the
    # fixture is historical, do not award VoiceRecognized.
    if not live_act and claim == "VoiceRecognized":
        claim = "NotSupported"

    return {
        "name": name,
        "claim": claim,
        "live_act": live_act,
        "size_floor": size_floor,
        "scheduled_pairs": scheduled_pairs,
        "eligible_pairs": eligible_pairs,
        "excluded_pairs": excluded_pairs,
        "scheduled_presentations": scheduled_presentations,
        "scored_picks": len(scored_rows),
        "eligible_presentations": eligible_presentations if live_act else len(scored_rows),
        "k_dist": dist_fire,
        "k_parse": parse_fire,
        "parse_failures": parse_failures,
        "scheduled_reasons": scheduled_reasons,
        "k_pos": pos,
        "niche_scoped": scoped,
        "niche_scoped_den": ref_den,
        "generic": generic,
        "unscoped": unscoped,
        "k_ref": ref_fire,
        "self_picks": self_picks,
        "self_den": self_den,
        "self_share": self_share,
        "k_self": self_fire if apply_self else None,
        "k_frozen": frozen_fire if apply_frozen else None,
        "prereg_sha256": PREREG_SHA256,
    }


def dump_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
