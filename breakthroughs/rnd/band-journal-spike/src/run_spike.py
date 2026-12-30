#!/usr/bin/env python3
"""band-journal spike - orchestrator (stdlib only).

For each corpus repo: extract revision history -> dimension vectors, build
naive per-revision snapshots, M-lossless-except-values journals at every
rung of the declared ladder, and one M-exact-events hash-chained journal.
Measure bytes + records + replay integrity + wire-annex event cuts.
Writes results/spike_results.json.
"""
import json
import os
import sys
from fractions import Fraction

from extract import build_history
from journal import (LADDER, scan_changes, lossless_journal, exact_journal,
                     exact_replay, wire_annex_event_cuts)
from common import state_bytes, state_digest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CLONES = os.path.join(ROOT, "corpus", "clones")
RESULTS = os.path.join(ROOT, "results")

REPOS = [
    {"name": "cq_warehouse", "url": "https://github.com/gumyr/cq_warehouse"},
    {"name": "bd_warehouse", "url": "https://github.com/build123d/bd_warehouse"},
    {"name": "gridfinity_build123d", "url": "https://github.com/Ruudjhuu/gridfinity_build123d"},
]

def measure_repo(repo_path, scope):
    history = build_history(repo_path, scope=scope)
    per_rev = scan_changes(history)
    R = len(history)
    naive_bytes = sum(len(state_bytes(r["state"])) for r in history)
    value_records = sum(len(r["state"]) for r in history)
    revs_with_change = sum(1 for recs in per_rev if recs)
    distinct_keys = len({k for r in history for k in r["state"]})
    raw_events = sum(len(recs) for recs in per_rev)
    src_chain = [state_digest(r["state"]) for r in history]

    exact = exact_journal(per_rev)
    replay = exact_replay(history, per_rev)

    rungs = []
    for k in LADDER:
        lj = lossless_journal(history, per_rev, k, "static")
        wire = wire_annex_event_cuts(history, per_rev, k)
        decorative = lj["events_out_of_band"] == 0
        rungs.append({
            "rung": str(k),
            "rung_float": float(k),
            "naive_bytes": naive_bytes,
            "lossless_bytes": lj["journal_bytes"],
            "bytes_ratio_naive_over_lossless": (naive_bytes / lj["journal_bytes"]) if lj["journal_bytes"] else None,
            "value_records_naive": value_records,
            "records_total_lossless": lj["records_total"],
            "records_ratio_naive_over_lossless": (value_records / lj["records_total"]) if lj["records_total"] else None,
            "decl_records": lj["decl_records"],
            "event_records": lj["event_records"],
            "range_records": lj["range_records"],
            "raw_change_events": lj["raw_change_events"],
            "violations": lj["violations"],
            "exact_reproductions": lj["exact_reproductions"],
            "interval_reproductions": lj["interval_reproductions"],
            "decorative_vacuous": decorative,
            "wire": wire,
        })

    return {
        "scope": scope,
        "revisions": R,
        "revisions_with_change": revs_with_change,
        "revisions_zero_change": R - revs_with_change,
        "distinct_keys": distinct_keys,
        "raw_events": raw_events,
        "first_date": history[0]["date"] if history else None,
        "last_date": history[-1]["date"] if history else None,
        "naive_bytes": naive_bytes,
        "value_records": value_records,
        "source_chain_head": src_chain[-1] if src_chain else None,
        "exact": {**{k2: v for k2, v in exact.items() if k2 != "record_digests"},
                  "head_digest": exact["record_digests"][-1] if exact["record_digests"] else None},
        "exact_replay": replay,
        "naive_bytes_over_exact_bytes": (naive_bytes / exact["journal_bytes"]) if exact["journal_bytes"] else None,
        "rungs": rungs,
    }

def main():
    os.makedirs(RESULTS, exist_ok=True)
    out = {"pre_registered": {
        "ladder": [str(k) for k in LADDER],
        "band_rule": "half-width = rung * |anchor|, exact Fractions; anchor 0 -> width 0; no tuned epsilon",
        "anchor_modes": {"static": "anchor = first-appearance value, band fixed",
                          "running": "anchor = last event value (wire-annex deadband math)"},
        "kill": "stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)",
    }, "repos": []}
    for spec in REPOS:
        path = os.path.join(CLONES, spec["name"] + ".git")
        if not os.path.isdir(path):
            print(f"SKIP {spec['name']}: no clone", file=sys.stderr)
            continue
        entry = {"name": spec["name"], "url": spec["url"]}
        for scope in ("S2", "S1"):
            m = measure_repo(path, scope)
            entry[scope] = m
            print(f"{spec['name']} [{scope}]: revs={m['revisions']} "
                  f"changed={m['revisions_with_change']} keys={m['distinct_keys']} "
                  f"raw_events={m['raw_events']} naive={m['naive_bytes']}B "
                  f"exact={m['exact']['journal_bytes']}B mismatches={m['exact_replay']['digest_mismatches']}")
            for rg in m["rungs"]:
                br = rg["bytes_ratio_naive_over_lossless"]
                print(f"  rung {rg['rung']:>6}: lossless={rg['lossless_bytes']}B "
                      f"ratio={'None' if br is None else round(br,2)} "
                      f"events={rg['event_records']} viol={rg['violations']} "
                      f"decorative={rg['decorative_vacuous']} "
                      f"wire_cut_static={rg['wire']['cut_static']} "
                      f"wire_cut_running={rg['wire']['cut_running']}")
        out["repos"].append(entry)
    dest = os.path.join(RESULTS, "spike_results.json")
    with open(dest, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {dest}")

if __name__ == "__main__":
    main()
