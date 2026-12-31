#!/usr/bin/env python3
"""umpdelta spike tests — the three pre-registered kills, tested.

Run: python3 test_umpdelta.py (stdlib only). Seed mirrors pose-band-cert's
campaign seed (0x504F534542414E44) so the two spikes share a corpus culture.
"""
import random
import umpdelta as U

SEED = 0x504F534542414E44
RESULTS = []

def case(name, fn):
    try:
        detail = fn()
        RESULTS.append((name, "PASS", detail or ""))
    except AssertionError as e:
        RESULTS.append((name, "FAIL", str(e)))
    except Exception as e:  # noqa: BLE001
        RESULTS.append((name, "ERROR", f"{type(e).__name__}: {e}"))

# ---------------------------------------------------------------- (a) JR wrap
WINDOW_S = 60                      # >> the 2.097152 s wrap (28.6 wraps)
EVENT_TICKS = 3125                 # 100 ms between events (integer ticks)

def a_modular_delta_exact():
    """(a1) modular 16-bit deltas are exact over a 60 s window / 28.6 wraps."""
    total_ticks = WINDOW_S * U.JR_TICKS_PER_S          # 1,875,000
    assert total_ticks // U.JR_WRAP_TICKS == 28        # 28 whole wraps + rem
    t = 0
    stamps = []
    while t < total_ticks:
        stamps.append(t & U.JR_MASK)
        t += EVENT_TICKS
    for prev, cur in zip(stamps, stamps[1:]):
        assert U.jr_delta(cur, prev) == EVENT_TICKS, (prev, cur)
    # wrap boundary itself
    assert U.jr_delta(0, U.JR_MASK) == 1
    # 65519 -> 16 across the wrap: 16 ticks up to 65535, 16 more to 16, +1 = 33
    assert U.jr_delta(16, U.JR_MASK - 16) == 33
    wraps = (len(stamps) * EVENT_TICKS) // U.JR_WRAP_TICKS
    return f"{len(stamps)} stamps over {WINDOW_S} s ({wraps} wraps), 0 delta errors"

def a_naive_negative_deadline_counterexample():
    """(a2) THE KILL COUNTEREXAMPLE: signed-16 without unwrap reports a
    negative t-minus deadline for a message 1.5 s in the future (lookahead
    46,875 ticks > half-wrap 32,767), both before and across the wrap."""
    lookahead = 46_875                                # 1.5 s in ticks
    # plain, no wrap yet
    d = U.jr_deadline(1000, lookahead)
    naive = U.jr_remaining_naive_s16(d, 1000)
    assert naive < 0, f"expected naive negative deadline, got {naive}"
    assert U.jr_remaining(d, 1000) == lookahead       # modular is exact
    # across the wrap: now near the top, deadline wrapped to a small stamp
    now = 65_500
    d2 = U.jr_deadline(now, lookahead)                # wraps to 46,375... wait:
    assert d2 == (now + lookahead) & U.JR_MASK
    naive2 = U.jr_remaining_naive_s16(d2, now)
    assert naive2 < 0
    assert U.jr_remaining(d2, now) == lookahead
    return (f"naive_s16(deadline(1000,{lookahead}),1000)={naive}; "
            f"naive_s16 across wrap={naive2}; modular exact both ways")

def a_epoch_reconstruction_exact():
    """(a3) absolute ticks reconstructed exactly from wrapping stamps when the
    spec-mandated JR Clock heartbeat (<=250 ms) is present."""
    rng = random.Random(SEED)
    epoch = U.JrEpoch()
    clock_every = 6250                                # 200 ms <= 250 ms max
    total_ticks = WINDOW_S * U.JR_TICKS_PER_S
    t = 0
    next_clock = 0
    checked = 0
    while t < total_ticks:
        tick = t & U.JR_MASK
        if t >= next_clock:
            epoch.note_clock(tick)
            next_clock = t + clock_every
        abs_tick = epoch.note_stamp(tick)
        assert abs_tick == t, (t, abs_tick)
        checked += 1
        t += EVENT_TICKS
    assert checked > 500
    return f"{checked} stamps over {WINDOW_S} s reconstructed exactly (28+ wraps)"

def a_deadline_across_wrap_scheduler():
    """(a4) scheduler + receiver over 60 s with 1.5 s lookaheads: absolute-tick
    tracking delivers every message on time; a naive signed-16 receiver flags
    100% of them 'overdue' (the kill counterexample, at scale)."""
    epoch = U.JrEpoch()
    clock_every = 6250                                # 200 ms heartbeat
    lookahead = 46_875                                # 1.5 s = 15 x EVENT_TICKS
    total_ticks = WINDOW_S * U.JR_TICKS_PER_S
    t = 0
    next_clock = 0
    pending = []
    emitted = delivered = naive_false_overdue = 0
    while t < total_ticks or pending:
        tick = t & U.JR_MASK
        if t < total_ticks and t >= next_clock:
            epoch.note_clock(tick)
            next_clock = t + clock_every
        now_abs = epoch.note_stamp(tick)
        if t < total_ticks:
            pending.append(t + lookahead)
            emitted += 1
            # naive device: signed-16 'remaining' on the raw stamps
            if U.jr_remaining_naive_s16((t + lookahead) & U.JR_MASK, tick) < 0:
                naive_false_overdue += 1
        still = []
        for d in pending:
            if now_abs >= d:
                delivered += 1
            else:
                still.append(d)
        pending = still
        t += EVENT_TICKS
    assert not pending, "undelivered messages remain"
    assert delivered == emitted, (delivered, emitted)
    assert naive_false_overdue == emitted, (naive_false_overdue, emitted)
    return (f"{emitted} messages / {delivered} delivered on time across 28+ wraps; "
            f"naive signed-16 flags {naive_false_overdue} (100%) false overdue")

# ---------------------------------------------------------- (b) 3-packet round-trip
def _battery():
    rng = random.Random(SEED)
    cases = []
    joints = (0, 1, 7, 8, 14, 15)
    values = (0, 1, 32_767, 32_768, 65_534, 65_535)
    bands = (0, 1, 2, 3)
    seqs = (0, 1, 32_768, 65_535)
    ticks = (0, 1, 32_767, 32_768, 65_534, 65_535)
    for j in joints:
        for v in values:
            for b in bands:
                for s in seqs:
                    for tk in ticks:
                        cases.append(U.PoseUpdate(tk, j, v, b, s))
    # wrap-adjacent tick pairs
    for tk in (65_530, 65_535, 0, 5):
        cases.append(U.PoseUpdate(tk, 3, 12_345, 1, 777))
    for _ in range(10_000):
        cases.append(U.PoseUpdate(rng.randrange(1 << 16), rng.randrange(16),
                                  rng.randrange(1 << 16), rng.randrange(4),
                                  rng.randrange(1 << 16)))
    return cases

def _roundtrip(carrier_enc, carrier_dec, name):
    cases = _battery()
    for p in cases:
        packets = carrier_enc(p)
        assert len(packets) == U.UPDATE_PACKETS, f"{name}: not 3 packets"
        assert len(U.to_wire_bytes(packets)) == 12, f"{name}: not 12 wire bytes"
        q = carrier_dec(packets)
        assert q == p, f"{name}: round-trip lost {p.key()} -> {q.key()}"
        # band preserved as data: the declared eps_q comes back exactly
        assert q.band_eps_q == U.BAND_LADDER_EPS_Q[p.band_idx], f"{name}: band drift"
        assert U.BAND_LADDER_EPS[p.band_idx][1] != 0 or p.band_idx == 0
    return f"{len(cases)} cases x {name}: 0 losses, bands exact"

def b_carrier_a_roundtrip():
    return _roundtrip(U.encode_carrier_a, U.decode_carrier_a, "carrier A (MT 0x4 CC)")

def b_carrier_b_roundtrip():
    return _roundtrip(U.encode_carrier_b, U.decode_carrier_b, "carrier B (MT 0x3 data)")

def b_packet_structure_and_rejection():
    p = U.PoseUpdate(0x1234, 5, 0xABCD, 2, 0x00FF)
    pa = U.encode_carrier_a(p)
    assert (pa[0] >> 28) == U.MT_UTILITY and ((pa[0] >> 20) & 0xF) == U.UTIL_JR_TIMESTAMP
    assert pa[0] == 0x0020_1234, hex(pa[0])           # matches crate test vector shape
    assert (pa[1] >> 28) == U.MT_CV2 and ((pa[1] >> 20) & 0xF) == U.CV2_CC_STATUS
    assert ((pa[1] >> 16) & 0xF) == 5                 # joint in channel nibble
    assert ((pa[1] >> 8) & 0x7F) == 2                 # band idx in control u7
    assert pa[2] == (0xABCD << 16) | 0x00FF           # 32-bit CC data = value|seq
    pb = U.encode_carrier_b(p)
    assert (pb[1] >> 28) == U.MT_DATA64 and ((pb[1] >> 20) & 0xF) == U.SYSEX7_COMPLETE
    # rejections
    for bad in ([pa[0], pa[1]], pa + [0], [pa[1], pa[2], pa[0]]):
        try:
            U.decode_carrier_a(bad)
            raise AssertionError("accepted a malformed update")
        except ValueError:
            pass
    # JR clock packet shape
    assert U.jr_clock_packet(0x1234) == 0x0010_1234
    return "structures match cited vectors; malformed inputs refused"

def b_wrap_adjacent_ticks():
    """(b) ticks straddling the wrap survive the round-trip bit-exact."""
    a = U.PoseUpdate(65_535, 2, 40_000, 1, 9)
    b = U.PoseUpdate(0, 2, 40_000, 1, 10)
    da, db = U.decode_carrier_a(U.encode_carrier_a(a)), U.decode_carrier_a(U.encode_carrier_a(b))
    assert da.tick == 65_535 and db.tick == 0
    assert U.jr_delta(db.tick, da.tick) == 1          # one tick apart across wrap
    return "65535 -> 0 preserved; delta across wrap = 1"

# --------------------------------------------------------- (c) restrict ledger
def c_budget_regime_match():
    """(c1) the ledger reproduces MIDI-BUDGET.md's regime exactly."""
    assert U.BUDGET_BYTES_PER_SEC == 3_125 == 31_250 // 10
    assert U.MAX_CV_PER_SEC == 390
    assert 390 * 8 == 3_120 < 3_125 and 391 * 8 == 3_128 > 3_125
    assert U.MAX_UPDATES_PER_SEC == 260
    assert 260 * 12 == 3_120 < 3_125 and 261 * 12 == 3_132 > 3_125
    return "3125 B/s; 8 B/msg -> 390 CV/s; 12 B/update -> 260 upd/s (all exact)"

def c_ledger_verdicts():
    """(c2) FIT/OVER verdicts at the boundary; K3: >3,125 B/s is refused."""
    led = U.RestrictLedger(restrict=True)
    r390, v390, ok390 = led.check_cv_stream(390)
    r391, v391, ok391 = led.check_cv_stream(391)
    r500, v500, ok500 = led.check_cv_stream(500)
    assert (r390, v390, ok390) == (3_120, "FIT", True)
    assert (r391, v391, ok391) == (3_128, "OVER", False)
    assert (r500, v500, ok500) == (4_000, "OVER", False)   # K3: not accepted
    u260, vu260, oku260 = led.check_update_stream(260)
    u261, vu261, oku261 = led.check_update_stream(261)
    assert (u260, vu260) == (3_120, "FIT") and oku260
    assert (u261, vu261) == (3_132, "OVER") and not oku261
    unrestricted = U.RestrictLedger(restrict=False)
    assert unrestricted.verdict(100_000) == "UNRESTRICTED"
    return "390 FIT / 391 OVER / 500 refused; 260 FIT / 261 OVER; K3 holds"

def _regime_truths(rng, step_lo, step_hi, osc_mul):
    """Synthetic 16-joint 100 Hz stream [design]: integer random walk plus a
    deterministic oscillation term. Two regimes: busy and calm."""
    hz = 100
    seconds = 10
    truths = []
    state = [rng.randrange(65_536) for _ in range(16)]
    for f in range(hz * seconds):
        t_us = f * (1_000_000 // hz)
        for j in range(16):
            step = rng.randrange(step_lo, step_hi + 1)
            state[j] = (state[j] + step) & 0xFFFF
            v = (state[j] + (f * osc_mul * (j + 1)) % 65_536) & 0xFFFF
            truths.append((t_us, j, v))
    return truths

def c_deadband_stream_ump_column():
    """(c3) synthetic 16-joint streams (busy + calm regimes) through the
    deadband gate, measured under both accountings — wire-annex 'UMP column'.
    Honest data: at busy motion energy even the widest band stays OVER, which
    is MIDI-BUDGET §2's finding (feasibility = f(band, motion energy)) again."""
    regimes = (("busy", -3_000, 3_000, 997), ("calm", -50, 50, 97))
    rows = []
    for name, lo, hi, osc in regimes:
        rng = random.Random(SEED)
        truths = _regime_truths(rng, lo, hi, osc)
        for eps_idx in (0, 1, 2, 3):
            eps_q = U.BAND_LADDER_EPS_Q[eps_idx]
            events = U.deadband_stream(truths, eps_q)
            raw = len(truths)
            reduction = raw / len(events) if events else 0.0
            upd_rate, upd_verdict, _ = U.RestrictLedger().check_update_stream(len(events) // 10)
            # internal consistency: verdict must match the charged rate
            assert (upd_verdict == "FIT") == (upd_rate < U.BUDGET_BYTES_PER_SEC)
            rows.append((name, eps_idx, len(events), reduction, upd_verdict, upd_rate))
    fit_rows = [r for r in rows if r[4] == "FIT"]
    over_rows = [r for r in rows if r[4] == "OVER"]
    assert fit_rows and over_rows, "ledger should discriminate both ways"
    detail = "; ".join(f"{r[0]}/eps={U.BAND_LADDER_EPS[r[1]]}: ev={r[2]} "
                       f"red={r[3]:.1f}x {r[5]}B/s {r[4]}" for r in rows)
    return detail

# ----------------------------------------------------------------------- run
if __name__ == "__main__":
    U._selfcheck()
    case("a1 modular JR delta exact over 60 s window", a_modular_delta_exact)
    case("a2 naive signed-16 negative-deadline counterexample", a_naive_negative_deadline_counterexample)
    case("a3 epoch reconstruction exact with JR Clock heartbeat", a_epoch_reconstruction_exact)
    case("a4 scheduler delivers across wraps, naive flags false overdue", a_deadline_across_wrap_scheduler)
    case("b1 carrier A (JR + MT 0x4 CC) 3-packet round-trip", b_carrier_a_roundtrip)
    case("b2 carrier B (JR + MT 0x3 data) 3-packet round-trip", b_carrier_b_roundtrip)
    case("b3 packet structure + malformed rejection", b_packet_structure_and_rejection)
    case("b4 wrap-adjacent ticks round-trip", b_wrap_adjacent_ticks)
    case("c1 budget regime match (3125 B/s, 390 CV/s)", c_budget_regime_match)
    case("c2 ledger verdicts + K3 refusal", c_ledger_verdicts)
    case("c3 deadband stream UMP column", c_deadband_stream_ump_column)
    width = max(len(n) for n, _, _ in RESULTS)
    fails = 0
    for name, status, detail in RESULTS:
        print(f"{name.ljust(width)}  {status}  {detail}")
        if status != "PASS":
            fails += 1
    print(f"\n{len(RESULTS) - fails}/{len(RESULTS)} passed")
    raise SystemExit(1 if fails else 0)
