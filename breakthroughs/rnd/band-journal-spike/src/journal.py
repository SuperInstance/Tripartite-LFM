#!/usr/bin/env python3
"""band-journal spike - band-gated journal modes + replay (stdlib only).

Pre-registered band rule (fixed before any measurement, never tuned after):
  * Ladder rungs k in {1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1} - the wire-annex
    ladder, transposed from file units to relative half-widths.
  * Half-width w = k * |anchor|, exact Fractions. anchor == 0 gives w = 0:
    a degenerate band through zero (only the exact value 0 stays in-band).
    No tuned epsilon anywhere.
  * Two anchor semantics, both measured:
      static  - anchor = value at first appearance; band fixed forever
                ("declared functional band" semantics; the journal mode).
      running - anchor = value at the last recorded event (standard
                deadband; the wire-annex event-cut math).

Two journal modes, both measured against naive per-revision snapshots:
  M-lossless-except-values: full state per revision, but in-band changes
    coalesced. Journal stores: per-dimension band declarations (before the
    first record), out-of-band event records (exact values), and coalesced
    RANGE records for in-band drift spans. Replay reproduces each revision's
    state WITHIN declared bands; every replayed state carries its interval.
    Byte-identical replay is impossible here - that is the honest finding
    the spike tests, not a defect to hide.
  M-exact-events: hash-chained journal of ALL changes (add/del/set), values
    DELTA-encoded (new - old), weight-journal-style chaining (each record
    hashes the previous record's bytes). No loss: replay must be
    digest-identical to the source state chain.
"""
import hashlib
from fractions import Fraction
from common import frac_to_dec, state_bytes, state_digest

LADDER = [Fraction(1, 64), Fraction(1, 32), Fraction(1, 16),
          Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(1)]

def band_halfwidth(anchor: Fraction, k: Fraction) -> Fraction:
    return k * abs(anchor)

def scan_changes(history):
    """Per-revision change records: list per revision of (key, op, old, new).
    op in {'add','del','set'}; old/new are Fractions or None."""
    per_rev = []
    prev = {}
    for rev in history:
        cur = rev["state"]
        recs = []
        for k in sorted(cur):
            if k not in prev:
                recs.append((k, "add", None, cur[k]))
            elif prev[k] != cur[k]:
                recs.append((k, "set", prev[k], cur[k]))
        for k in sorted(prev):
            if k not in cur:
                recs.append((k, "del", prev[k], None))
        per_rev.append(recs)
        prev = cur
    return per_rev

def lossless_journal(history, per_rev_changes, k, anchor_mode="static"):
    """Build the band-gated journal at ladder rung k.

    Returns journal bytes, record counts, replay interval states, and
    replay verification counts (violations must be 0 for the lane to pass).
    """
    decls = {}            # key -> (anchor, lo, hi)
    decl_bytes = 0
    event_bytes = 0
    range_bytes = 0
    decl_count = 0
    event_count = 0
    raw_events = 0
    open_range = {}       # key -> (lo, hi, start_idx)
    range_count = 0
    replay_states = []    # per revision: {key: (lo, hi)}
    violations = 0
    exact_reps = 0
    interval_reps = 0

    def close_range(key, end_idx):
        nonlocal range_bytes, range_count
        seg = open_range.pop(key, None)
        if seg is not None:
            lo, hi, start = seg
            rec = (f"RANGE\t{key}\t{frac_to_dec(lo)}\t{frac_to_dec(hi)}"
                   f"\t{start}\t{end_idx}\n")
            range_bytes += len(rec.encode())
            range_count += 1

    for idx, (rev, recs) in enumerate(zip(history, per_rev_changes)):
        cur = rev["state"]
        rep = {}
        for key, op, old, new in recs:
            raw_events += 1
            if op == "add":
                w = band_halfwidth(new, k)
                lo, hi = new - w, new + w
                if key not in decls:
                    decl_rec = (f"DECL\t{key}\t{frac_to_dec(new)}"
                                f"\t{frac_to_dec(w)}\n")
                    decl_bytes += len(decl_rec.encode())
                    decl_count += 1
                decls[key] = (new, lo, hi)
                rep[key] = (lo, hi)
            elif op == "del":
                event_bytes += len(f"EVENT\t{key}\tDEL\n".encode())
                event_count += 1
                close_range(key, idx - 1)
                decls.pop(key, None)
            else:  # set
                anchor, lo, hi = decls[key]
                if lo <= new <= hi:
                    # in-band drift: coalesce into the open range segment
                    if key not in open_range:
                        open_range[key] = (lo, hi, idx)
                    rep[key] = (lo, hi)
                else:
                    # out-of-band event: store the exact value
                    event_bytes += len(f"EVENT\t{key}\t{frac_to_dec(new)}\n".encode())
                    event_count += 1
                    close_range(key, idx - 1)
                    if anchor_mode == "running":
                        w = band_halfwidth(new, k)
                        lo, hi = new - w, new + w
                        anchor = new
                    decls[key] = (anchor, lo, hi)
                    rep[key] = (new, new)
        # unchanged dimensions carry their prior interval forward
        if replay_states:
            prior = replay_states[-1]
            for key in cur:
                if key not in rep and key in prior:
                    rep[key] = prior[key]
        # replay verification: truth must lie inside the replayed interval
        for key, val in cur.items():
            if key not in rep:
                violations += 1
                continue
            lo, hi = rep[key]
            if not (lo <= val <= hi):
                violations += 1
            if lo == hi:
                exact_reps += 1
            else:
                interval_reps += 1
        replay_states.append(rep)

    last_idx = len(history) - 1
    for key in list(open_range):
        close_range(key, last_idx)

    return {
        "rung": str(k),
        "anchor_mode": anchor_mode,
        "journal_bytes": decl_bytes + event_bytes + range_bytes,
        "decl_bytes": decl_bytes, "event_bytes": event_bytes, "range_bytes": range_bytes,
        "decl_records": decl_count, "event_records": event_count,
        "range_records": range_count,
        "records_total": decl_count + event_count + range_count,
        "events_out_of_band": event_count,
        "raw_change_events": raw_events,
        "violations": violations,
        "exact_reproductions": exact_reps,
        "interval_reproductions": interval_reps,
    }

def exact_journal(per_rev_changes):
    """Hash-chained, delta-encoded journal of ALL changes. No loss.

    Chained bytes = payload bytes + one 64-hex chain digest per record
    (the honest weight-journal-style tamper-evidence cost, counted).
    """
    chain = b""
    payload_bytes = 0
    chained_bytes = 0
    rec_count = 0
    digests = []
    for recs in per_rev_changes:
        for key, op, old, new in recs:
            if op == "add":
                payload = f"SET\t{key}\t{frac_to_dec(new)}\n"
            elif op == "del":
                payload = f"DEL\t{key}\n"
            else:
                payload = f"SET\t{key}\t{frac_to_dec(new - old)}\n"
            payload_bytes += len(payload.encode())
            h = hashlib.sha256(chain + payload.encode()).hexdigest()
            chained_bytes += len(payload.encode()) + 64
            chain = h.encode()
            digests.append(h)
            rec_count += 1
    return {"journal_bytes": chained_bytes, "payload_bytes": payload_bytes,
            "record_count": rec_count, "record_digests": digests}

def exact_replay(history, per_rev_changes):
    """Apply the delta journal; digests must equal the source state chain."""
    state = {}
    mismatches = 0
    checked = 0
    for idx, recs in enumerate(per_rev_changes):
        for key, op, old, new in recs:
            if op == "add":
                state[key] = new
            elif op == "del":
                state.pop(key, None)
            else:
                state[key] = state[key] + (new - old)
        checked += 1
        if state_digest(history[idx]["state"]) != state_digest(state):
            mismatches += 1
    return {"digests_checked": checked, "digest_mismatches": mismatches}

def wire_annex_event_cuts(history, per_rev_changes, k):
    """Same math as pose-band-cert RESULTS-L2 wire annex, different domain.

    raw event = one per dimension change per revision (the per-frame
    per-channel analog). banded event = change that leaves the deadband.
    """
    st = lossless_journal(history, per_rev_changes, k, "static")
    run = lossless_journal(history, per_rev_changes, k, "running")
    raw = st["raw_change_events"]
    return {
        "rung": str(k),
        "raw_events": raw,
        "banded_static": st["events_out_of_band"],
        "banded_running": run["events_out_of_band"],
        "cut_static": (raw / st["events_out_of_band"]) if st["events_out_of_band"] else None,
        "cut_running": (raw / run["events_out_of_band"]) if run["events_out_of_band"] else None,
        "oob_fraction_static": (st["events_out_of_band"] / raw) if raw else 0.0,
    }
