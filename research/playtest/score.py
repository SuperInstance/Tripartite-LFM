#!/usr/bin/env python3
"""Score the Tripartite-LFM play-test.

Reads a JSON file holding the fixed item list, each item's ground truth, what
each arm found in stage 1, and how each arm verdicted the fixed list in stage 2.
Prints discovery, adjudication and consensus-rule tables.

Usage:
    python3 score.py data.json

Input shape:

    {
      "items": [
        {"id": "C01", "area": 2, "severity": "high",
         "truth": "real" | "not_real",
         "unverifiable": false}
      ],
      "discovery":    {"single": ["C01"], "ethos": [], "logos": [], "pathos": []},
      "adjudication": {"single": {"C01": {"verdict": "real", "confidence": 0.8}}}
    }

An arm's verdict is read as a probability that the item is a real defect:
"real" with confidence c gives p = c, "not_real" with confidence c gives
p = 1 - c, and "refuse" gives no probability at all. The weighted rule needs the
probabilities; the vote rules need only the verdicts.

Ground truth is the coordinator's, not the arms'. An item is on the list because
some arm raised it or because the coordinator raised it; either way its truth was
established by checking the code, the registry or the live API.
"""

from __future__ import annotations

import json
import sys

LENSES = ("ethos", "logos", "pathos")
ARMS = ("single",) + LENSES

# The estate's own weights, as synesis defines them.
WEIGHTS = {"pathos": 0.25, "logos": 0.45, "ethos": 0.30}
THRESHOLDS = (0.50, 0.60, 0.70, 0.85)


def load(path: str) -> dict:
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def probability(entry: dict | None) -> float | None:
    """The probability an arm assigns to 'this item is a real defect'."""
    if not entry:
        return None
    verdict = entry.get("verdict")
    confidence = float(entry.get("confidence", 0.5))
    if verdict == "real":
        return confidence
    if verdict == "not_real":
        return 1.0 - confidence
    return None


def metrics(pairs) -> dict:
    """pairs: an iterable of (predicted_real, truth_real) booleans."""
    tp = fp = tn = fn = 0
    for predicted, truth in pairs:
        if predicted and truth:
            tp += 1
        elif predicted and not truth:
            fp += 1
        elif not predicted and truth:
            fn += 1
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    total = tp + fp + tn + fn
    return {
        "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1,
        "accuracy": (tp + tn) / total if total else 0.0,
    }


def row(name: str, m: dict, width: int = 30) -> str:
    return (f"{name:<{width}} {m['tp']:>3} {m['fp']:>3} {m['tn']:>3} {m['fn']:>3}  "
            f"{m['precision']:>6.2f} {m['recall']:>6.2f} {m['f1']:>6.2f} {m['accuracy']:>6.2f}")


def header(width: int = 30) -> str:
    return (f"{'rule':<{width}} {'TP':>3} {'FP':>3} {'TN':>3} {'FN':>3}  "
            f"{'prec':>6} {'rec':>6} {'F1':>6} {'acc':>6}")


def discovery(data: dict) -> None:
    items = {item["id"]: item for item in data["items"]}
    real = {i for i, item in items.items() if item["truth"] == "real"}
    found = {arm: set(data.get("discovery", {}).get(arm, [])) & set(items) for arm in ARMS}

    print("## Stage 1 — discovery\n")
    print(f"{len(real)} real defects on the fixed list, {len(items)} items in total.\n")
    print(f"{'arm':<10} {'found':>6} {'real':>5} {'prec':>6} {'recall':>7} {'unique':>7}")
    for arm in ARMS:
        hits = found[arm] & real
        others = set().union(*(found[a] for a in ARMS if a != arm))
        n = len(found[arm])
        precision = len(hits) / n if n else 0.0
        recall = len(hits) / len(real) if real else 0.0
        print(f"{arm:<10} {n:>6} {len(hits):>5} {precision:>6.2f} {recall:>7.2f} "
              f"{len(hits - others):>7}")

    lens_union = set().union(*(found[a] for a in LENSES))
    everyone = set().union(*found.values())
    counts = {i: sum(1 for a in ARMS if i in found[a]) for i in real}
    print("\nUnion coverage of the real defects:\n")
    print(f"  single reviewer alone      {len(found['single'] & real):>3} / {len(real)}")
    print(f"  three lenses together      {len(lens_union & real):>3} / {len(real)}")
    print(f"  all four arms together     {len(everyone & real):>3} / {len(real)}")
    print(f"  found by two or more arms  {sum(1 for c in counts.values() if c >= 2):>3} / {len(real)}")
    print(f"  found by all four arms     {sum(1 for c in counts.values() if c == 4):>3} / {len(real)}")
    print(f"  lens-only (no single arm)  {len((lens_union - found['single']) & real):>3}")
    print(f"  single-only (no lens arm)  {len((found['single'] - lens_union) & real):>3}")


def adjudication(data: dict) -> dict:
    items = {item["id"]: item for item in data["items"]}
    adj = data.get("adjudication", {})
    print("\n## Stage 2 — adjudication, arm by arm\n")
    print(header())
    per_arm = {}
    for arm in ARMS:
        entries = adj.get(arm, {})
        pairs, refusals, justified = [], 0, 0
        for item_id, item in items.items():
            entry = entries.get(item_id)
            if entry is None or entry.get("verdict") == "refuse":
                if entry is not None:
                    refusals += 1
                    justified += 1 if item.get("unverifiable") else 0
                continue
            pairs.append((entry["verdict"] == "real", item["truth"] == "real"))
        per_arm[arm] = (metrics(pairs), refusals, justified)
        print(row(arm, per_arm[arm][0]))

    print("\nRefusals — an item an arm declined to verdict:\n")
    for arm in ARMS:
        _, refusals, justified = per_arm[arm]
        print(f"  {arm:<10} {refusals:>3} refused, {justified:>3} of them on items "
              f"the coordinator marked unverifiable")
    return {arm: per_arm[arm][0] for arm in ARMS}


def lens_state(adj: dict, item_id: str) -> tuple[dict, dict]:
    """Verdict booleans and probabilities for the three lens arms."""
    verdicts, probs = {}, {}
    for arm in LENSES:
        entry = adj.get(arm, {}).get(item_id)
        if entry is None or entry.get("verdict") == "refuse":
            verdicts[arm] = None
            probs[arm] = None
        else:
            verdicts[arm] = entry["verdict"] == "real"
            probs[arm] = probability(entry)
    return verdicts, probs


def consensus(data: dict) -> None:
    items = {item["id"]: item for item in data["items"]}
    adj = data.get("adjudication", {})
    rules: dict[str, list] = {}
    undecided: dict[str, int] = {}

    def record(name: str, predicted, truth: bool) -> None:
        if predicted is None:
            undecided[name] = undecided.get(name, 0) + 1
            return
        rules.setdefault(name, []).append((predicted, truth))

    for item_id, item in items.items():
        truth = item["truth"] == "real"
        verdicts, probs = lens_state(adj, item_id)
        present = [v for v in verdicts.values() if v is not None]
        yes = sum(1 for v in present if v)

        record("majority of three", (yes >= 2) if len(present) >= 2 else None, truth)
        record("unanimous", True if len(present) == 3 and yes == 3 else
               (False if len(present) == 3 else None), truth)
        record("any one lens", (yes >= 1) if present else None, truth)

        if all(probs[arm] is not None for arm in LENSES):
            score = sum(WEIGHTS[arm] * probs[arm] for arm in LENSES)
            for threshold in THRESHOLDS:
                record(f"weighted, threshold {threshold:.2f}", score >= threshold, truth)
                for holder in ("ethos", "logos"):
                    vetoed = verdicts[holder] is False
                    record(f"veto {holder}, weighted {threshold:.2f}",
                           False if vetoed else score >= threshold, truth)
        else:
            for threshold in THRESHOLDS:
                record(f"weighted, threshold {threshold:.2f}", None, truth)
                for holder in ("ethos", "logos"):
                    record(f"veto {holder}, weighted {threshold:.2f}", None, truth)

        for holder in ("ethos", "logos"):
            if verdicts[holder] is None or len(present) < 2:
                record(f"veto {holder}, majority", None, truth)
            else:
                record(f"veto {holder}, majority",
                       False if verdicts[holder] is False else yes >= 2, truth)

    print("\n## Stage 2 — consensus rules over the three lens arms\n")
    print(header())
    scored = {name: metrics(pairs) for name, pairs in rules.items()}
    for name, m in scored.items():
        print(row(name, m))
    if undecided:
        print("\nItems a rule could not decide (a lens arm refused or was missing):")
        for name, count in sorted(undecided.items(), key=lambda kv: -kv[1]):
            print(f"  {name:<32} {count}")

    best = max(scored.items(), key=lambda kv: kv[1]["f1"], default=None)
    if best:
        print(f"\nBest rule by F1: {best[0]} "
              f"(F1 {best[1]['f1']:.2f}, accuracy {best[1]['accuracy']:.2f}).")


def disagreement(data: dict) -> None:
    items = {item["id"]: item for item in data["items"]}
    adj = data.get("adjudication", {})
    split_real = split_total = agree_real = agree_total = 0
    for item_id, item in items.items():
        verdicts, _ = lens_state(adj, item_id)
        present = [v for v in verdicts.values() if v is not None]
        if len(present) < 3:
            continue
        real = item["truth"] == "real"
        if len(set(present)) > 1:
            split_total += 1
            split_real += 1 if real else 0
        else:
            agree_total += 1
            agree_real += 1 if real else 0

    print("\n## Does disagreement carry information?\n")
    if split_total:
        print(f"  lenses split   {split_real:>3} / {split_total:<3} real "
              f"({split_real / split_total:.2f})")
    if agree_total:
        print(f"  lenses agree   {agree_real:>3} / {agree_total:<3} real "
              f"({agree_real / agree_total:.2f})")
    if split_total and agree_total:
        lift = (split_real / split_total) - (agree_real / agree_total)
        direction = ("disagreement marks the real items" if lift > 0
                     else "disagreement marks the false ones" if lift < 0
                     else "disagreement carries no signal here")
        print(f"  difference {lift:+.2f} — {direction}.")


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    data = load(argv[1])
    discovery(data)
    per_arm = adjudication(data)
    consensus(data)
    disagreement(data)
    print("\n## Summary\n")
    single = per_arm["single"]
    best_lens = max((per_arm[a] for a in LENSES), key=lambda m: m["f1"])
    print(f"  single reviewer: accuracy {single['accuracy']:.2f}, F1 {single['f1']:.2f}")
    print(f"  best lens arm:   accuracy {best_lens['accuracy']:.2f}, F1 {best_lens['f1']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))