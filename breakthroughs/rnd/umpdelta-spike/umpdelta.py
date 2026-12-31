#!/usr/bin/env python3
"""umpdelta spike — MIDI 2.0 UMP carriage of pose-band-cert-style band streams.

Runner: motion-L6-umpdelta. Spike verdict artifact — not a crate, publish=false,
no git. Stdlib only (struct + integer arithmetic; no float in any decision path).

Pre-registered kills (PHASE2.md §2.5, frozen from IDEATION-GROK idea 4):
  K1  JR wrap yields a negative t-minus deadline without unwrap
  K2  64-bit CV + JR round-trip loses the delta
  K3  ledger accepts > 3,125 B/s under the restrict flag

Spec sources — MMA/AMEI M2-104-UM v1.1.2 "Universal MIDI Packet (UMP) Format and
MIDI 2.0 Protocol", fetched 2026-12-30 from the AMEI mirror:
  https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf
  local copies: refs/M2-104-UM_v1-1-2.pdf, text extract refs/M2-104-UM-text.txt
  [spec §7.2.2.1/.2, pp. 43-44] JR Clock / JR Timestamp carry "a 16-bit time
    value in clock ticks of 1/31250 of one second (32 µsec)"; the value is
    "expected to wrap around every 2.09712 seconds" (the spec's own rounding —
    the exact wrap is 65536 x 32 µs = 2.097152 s; SPIKE-RESULTS finding 2);
    the Sender "shall send a JR Clock message at least once every 250
    milliseconds"; JR time is "monotonically increasing except when it wraps".
  [spec Table 4, p. 22] MT allocation: 0x0 Utility 32b; 0x1 System Common &
    Real Time 32b; 0x2 MIDI 1.0 CV 32b; 0x3 Data Messages (incl. SysEx) 64b;
    0x4 MIDI 2.0 CV 64b; 0x5 Data 128b; 0xD Flex Data 128b; 0xF UMP Stream 128b.
  [spec §7.1.8, p. 40] Function Block Info "MIDI 1.0" field: 0x02 = "Restrict
    bandwidth to 31.25Kbps" — the restrict declaration this ledger models.
  [spec §7.2.2.2, p. 44] a JR Timestamp "is a complete message"; every
    non-JR message is timed by the most recent preceding JR Timestamp.

Code-verified constants — midi2-dev/bl-midi2-rs (Rust, no_std) @HEAD, fetched
2026-12-30 (TRENDING-WAVE-1 bucket 4); test vectors cited per constant:
  utility.rs: Utility opcodes — NOOP 0b0000, JR Clock 0b0001, JR Timestamp
    0b0010; Timestamp word = 0x0020_0000 | tick16
    (test: try_from(&[0x0020_1234]).time_data() == 0x1234).
  channel_voice2/control_change.rs: MT 0x4 CC, status 0b1011, fields
    group u4 / channel u4 / control u7 / control_change_data u32
    (test: [0x43B9_3000, 0x2468_1012] -> control 0x30, data 0x2468_1012).
  channel_voice1.rs: MT 0x2 layout [MT][group][status][channel][D1][D2]
    (test vector 0x2FD6_0900: group 0xF, status 0xD, channel 6).
  sysex7/packet.rs: MT 0x3 word0 = [MT][group][status][size<=6], status
    0b0000 Complete / 0b0001 Start / 0b0010 Continue / 0b0011 End; payload =
    7-bit septets across the two words (PayloadIterator). Payload bit placement
    inside the 8-byte data message below is a spike convention [design]; the
    canonical layout is spec Table 29 / Figure (pp. 112-113).

Budget sources (pre-registered, read not invented):
  .research-cache/camel/motion/MIDI-BUDGET.md — 31,250 bit/s ÷ 10 bit/byte =
    3,125 B/s payload; FIT = strictly under, no clock/note headroom assumed.
  PHASE2.md §2.5 — restrict-bandwidth ledger: 8 B/msg -> <= 390 CV/s on DIN.

Pose-band vocabulary (breakthroughs/rnd/pose-band-cert, SPEC.md §2/§3/§5/§7):
  bands are data, declared not fitted; eps is an exact rational in the unit;
  eps_q = eps * 2^frac_bits in Q units; declared eps ladder includes
  0, 1/8, 1/4, 1/2. Q16 is the frac_bits of the wire's normalized voice here.
"""
import struct

# ---------------------------------------------------------------- spec constants
JR_TICK_US = 32                    # [spec §7.2.2.1] 1/31250 s per tick
JR_TICKS_PER_S = 31_250            # [spec §7.2.2.1] clock ticks per second
JR_BITS = 16                       # [spec §7.2.2.1/.2] 16-bit time field
JR_MASK = (1 << JR_BITS) - 1       # 0xFFFF
JR_WRAP_TICKS = 1 << JR_BITS       # 65536 ticks per wrap
JR_WRAP_US = JR_WRAP_TICKS * JR_TICK_US        # 2_097_152 µs (exact)
JR_CLOCK_MAX_MS = 250              # [spec §7.2.2.1] JR Clock at least every 250 ms
JR_CLOCK_MAX_TICKS = JR_CLOCK_MAX_MS * 1000 // JR_TICK_US  # 7812 ticks (floor)

MT_UTILITY = 0x0                   # [spec Table 4]
MT_SYSCOMMON = 0x1                 # [spec Table 4]
MT_CV1 = 0x2                       # [spec Table 4] MIDI 1.0 Channel Voice
MT_DATA64 = 0x3                    # [spec Table 4] 8-byte Data Messages (SysEx)
MT_CV2 = 0x4                       # [spec Table 4] MIDI 2.0 Channel Voice
UTIL_NOOP = 0b0000                 # [bl-midi2-rs utility.rs]
UTIL_JR_CLOCK = 0b0001             # [bl-midi2-rs utility.rs]
UTIL_JR_TIMESTAMP = 0b0010         # [bl-midi2-rs utility.rs]
CV2_CC_STATUS = 0b1011             # [bl-midi2-rs channel_voice2/control_change.rs]
SYSEX7_COMPLETE = 0b0000           # [bl-midi2-rs sysex7/packet.rs]
UMP_GROUP_DEFAULT = 0xF            # [bl-midi2-rs test vectors: group nibble 0xF]

# ------------------------------------------------------------- budget constants
DIN_BPS = 31_250                   # [MIDI-BUDGET.md] MIDI 1.0 cable rate
WIRE_BITS_PER_BYTE = 10            # [MIDI-BUDGET.md] 10 bits per byte on the wire
BUDGET_BYTES_PER_SEC = DIN_BPS // WIRE_BITS_PER_BYTE   # 3125 B/s
RESTRICT_MSG_BYTES = 8             # [PHASE2.md §2.5] 8 B/msg under restrict
MAX_CV_PER_SEC = BUDGET_BYTES_PER_SEC // RESTRICT_MSG_BYTES  # 390 CV/s
PACKET_BYTES = 4                   # [spec Table 4] every UMP packet is 32 bits
UPDATE_PACKETS = 3                 # JR Timestamp + 2-packet message
UPDATE_BYTES = UPDATE_PACKETS * PACKET_BYTES           # 12 B all-in
MAX_UPDATES_PER_SEC = BUDGET_BYTES_PER_SEC // UPDATE_BYTES  # 260 all-in

# ------------------------------------------- pose-band-cert declared band ladder
# eps_q = eps * 2^16 [pose-band-cert SPEC §5]; ladder mirrors SPEC §7's declared
# table restricted to what a 16-bit Q16 band field can carry exactly.
BAND_LADDER_EPS_Q = (0, 8192, 16384, 32768)   # eps = 0, 1/8, 1/4, 1/2 units
BAND_LADDER_EPS = {0: (0, 1), 1: (1, 8), 2: (1, 4), 3: (1, 2)}  # exact rationals

# ------------------------------------------------------------------ JR arithmetic
def jr_delta(later: int, earlier: int) -> int:
    """Wrap-safe elapsed ticks between two 16-bit JR stamps (K1 arithmetic)."""
    return (later - earlier) & JR_MASK

def jr_deadline(now: int, lookahead_ticks: int) -> int:
    """The stamp at which a message lookahead_ticks away must render."""
    return (now + lookahead_ticks) & JR_MASK

def jr_remaining(deadline: int, now: int) -> int:
    """Unsigned ticks until the deadline; exact while remaining <= JR_MASK/2,
    and unambiguous with epoch tracking beyond that (see JrEpoch)."""
    return (deadline - now) & JR_MASK

def jr_remaining_naive_s16(deadline: int, now: int) -> int:
    """THE KILL COUNTEREXAMPLE: signed-16 interpretation of the raw difference,
    i.e. what a 16-bit device without unwrap computes. Negative whenever the
    true remaining exceeds the half-wrap (32767 ticks = 1.048576 s) — a
    'negative t-minus deadline' for a message still in the future."""
    d = (deadline - now) & JR_MASK
    return d - (1 << JR_BITS) if d > (JR_MASK >> 1) else d

class JrEpoch:
    """Absolute-tick reconstruction from wrapping 16-bit stamps, disambiguated
    by the spec-mandated JR Clock heartbeat (<= every 250 ms). This is the
    spec's own answer to the wrap ambiguity [spec §7.2.2.1]."""

    def __init__(self):
        self.epoch = 0
        self.last_tick = None

    def _absorb(self, tick: int) -> int:
        if self.last_tick is None:
            self.last_tick = tick
            return tick
        if tick < self.last_tick:
            gap = (self.last_tick - tick) & JR_MASK
            if gap <= (JR_MASK >> 1):
                self.epoch += 1
            else:
                self.epoch += (self.last_tick - tick + (JR_MASK >> 1)) >> JR_BITS
            self.last_tick = tick
        else:
            self.last_tick = tick
        return self.epoch * JR_WRAP_TICKS + self.last_tick

    def note_clock(self, tick: int) -> int:
        """JR Clock message seen: re-anchor the absolute clock."""
        return self._absorb(tick)

    def note_stamp(self, tick: int) -> int:
        """JR Timestamp (or message time reference) seen."""
        return self._absorb(tick)

# --------------------------------------------------------------- pose update model
class PoseUpdate:
    """One deadband-gated joint correction: joint j moves to normalized value
    v (16-bit Q16-style voice) under declared band ladder index b, stamped at
    JR tick t, sequence s. Bands stay data: only the declared ladder index
    travels; eps_q is recovered exactly from the declared table."""
    __slots__ = ("tick", "joint", "value", "band_idx", "seq")

    def __init__(self, tick, joint, value, band_idx, seq):
        if not 0 <= joint <= 15:
            raise ValueError("joint out of 16-joint rig range")
        if not 0 <= value <= 0xFFFF:
            raise ValueError("value out of 16-bit normalized range")
        if band_idx not in BAND_LADDER_EPS:
            raise ValueError("band index outside declared ladder")
        if not 0 <= tick <= JR_MASK:
            raise ValueError("tick out of 16-bit JR range")
        if not 0 <= seq <= 0xFFFF:
            raise ValueError("seq out of 16-bit range")
        self.tick, self.joint, self.value, self.band_idx, self.seq = (
            tick, joint, value, band_idx, seq)

    @property
    def band_eps_q(self):
        return BAND_LADDER_EPS_Q[self.band_idx]

    def key(self):
        return (self.tick, self.joint, self.value, self.band_idx, self.seq)

    def __eq__(self, other):
        return isinstance(other, PoseUpdate) and self.key() == other.key()

    def __repr__(self):
        return (f"PoseUpdate(tick={self.tick}, joint={self.joint}, "
                f"value={self.value}, band={self.band_idx}, seq={self.seq})")

# ------------------------------------------------------------ packet pack/unpack
def jr_timestamp_packet(tick: int) -> int:
    """MT 0x0 Utility, opcode JR Timestamp: 0x0020_0000 | tick16
    [bl-midi2-rs utility.rs test vector 0x0020_1234]."""
    return (MT_UTILITY << 28) | (UTIL_JR_TIMESTAMP << 20) | (tick & JR_MASK)

def jr_clock_packet(tick: int) -> int:
    """MT 0x0 Utility, opcode JR Clock: 0x0010_0000 | tick16."""
    return (MT_UTILITY << 28) | (UTIL_JR_CLOCK << 20) | (tick & JR_MASK)

def _mt_of(word: int) -> int:
    return (word >> 28) & 0xF

def _nibble(word: int, k: int) -> int:
    return (word >> (28 - 4 * k)) & 0xF

def encode_carrier_a(p: PoseUpdate):
    """3-packet pose update, carrier A: JR Timestamp + MT 0x4 MIDI 2.0 CC.
    P2 = [MT 4][group F][status B][channel=joint][control=band_idx][0]
    P3 = control_change_data u32 = [value16][seq16]  ('32-bit CC' data field)."""
    p2 = ((MT_CV2 << 28) | (UMP_GROUP_DEFAULT << 24) | (CV2_CC_STATUS << 20)
          | (p.joint << 16) | (p.band_idx << 8))
    p3 = ((p.value & 0xFFFF) << 16) | (p.seq & 0xFFFF)
    return [jr_timestamp_packet(p.tick), p2, p3]

def decode_carrier_a(packets):
    if len(packets) != UPDATE_PACKETS:
        raise ValueError(f"pose update must be {UPDATE_PACKETS} packets, got {len(packets)}")
    p1, p2, p3 = packets
    if _mt_of(p1) != MT_UTILITY or _nibble(p1, 2) != UTIL_JR_TIMESTAMP:
        raise ValueError("packet 1 is not a JR Timestamp (MT 0x0, opcode 0b0010)")
    if _mt_of(p2) != MT_CV2 or _nibble(p2, 2) != CV2_CC_STATUS:
        raise ValueError("packet 2-3 are not a MT 0x4 Control Change message")
    tick = p1 & JR_MASK
    joint = _nibble(p2, 3)
    band_idx = (p2 >> 8) & 0x7F          # control u7 lives at bits [14:8]
    if band_idx not in BAND_LADDER_EPS:
        raise ValueError("band index outside declared ladder")
    value = (p3 >> 16) & 0xFFFF
    seq = p3 & 0xFFFF
    return PoseUpdate(tick, joint, value, band_idx, seq)

def encode_carrier_b(p: PoseUpdate):
    """3-packet pose update, carrier B: JR Timestamp + MT 0x3 8-byte data
    message ('SysEx-style binary framing', PHASE2 item iv). Header fields are
    code-verified [bl-midi2-rs sysex7/packet.rs]; the 48-bit payload placement
    below is a spike convention [design]: [joint:4][band:2][00:2][value:16]
    [seq:16][tag:8] packed big-endian into word0[15:0] and word1[31:0]."""
    payload = ((p.joint & 0xF) << 44) | ((p.band_idx & 0x3) << 42) | (0 << 40) \
        | ((p.value & 0xFFFF) << 24) | ((p.seq & 0xFFFF) << 8) | 0xCD
    p2 = ((MT_DATA64 << 28) | (UMP_GROUP_DEFAULT << 24)
          | (SYSEX7_COMPLETE << 20) | (6 << 16) | ((payload >> 32) & 0xFFFF))
    p3 = payload & 0xFFFFFFFF
    return [jr_timestamp_packet(p.tick), p2, p3]

def decode_carrier_b(packets):
    if len(packets) != UPDATE_PACKETS:
        raise ValueError(f"pose update must be {UPDATE_PACKETS} packets, got {len(packets)}")
    p1, p2, p3 = packets
    if _mt_of(p1) != MT_UTILITY or _nibble(p1, 2) != UTIL_JR_TIMESTAMP:
        raise ValueError("packet 1 is not a JR Timestamp")
    if _mt_of(p2) != MT_DATA64 or _nibble(p2, 2) != SYSEX7_COMPLETE:
        raise ValueError("packet 2-3 are not a MT 0x3 Complete data message")
    if (p3 & 0xFF) != 0xCD:
        raise ValueError("carrier B tag mismatch (spike convention)")
    payload = (((p2 & 0xFFFF) << 32) | p3) & ((1 << 48) - 1)
    joint = (payload >> 44) & 0xF
    band_idx = (payload >> 42) & 0x3
    if band_idx not in BAND_LADDER_EPS:
        raise ValueError("band index outside declared ladder")
    value = (payload >> 24) & 0xFFFF
    seq = (payload >> 8) & 0xFFFF
    return PoseUpdate(p1 & JR_MASK, joint, value, band_idx, seq)

def to_wire_bytes(packets):
    """Big-endian wire bytes [struct pack]; 4 B per packet [spec Table 4]."""
    return b"".join(struct.pack(">I", w) for w in packets)

# ------------------------------------------------------------- restrict ledger
class RestrictLedger:
    """Worst-case wire ledger under the 'Restrict bandwidth to 31.25Kbps'
    declaration [spec §7.1.8 MIDI 1.0 field 0x02]. Pre-registered accounting:
    8 B/msg -> at most 390 CV/s [PHASE2.md §2.5; MIDI-BUDGET.md regime].
    K3: this ledger must REFUSE any stream exceeding 3,125 B/s under restrict."""

    def __init__(self, restrict: bool = True):
        self.restrict = restrict

    def cv_rate_bps(self, cv_msgs_per_sec: int) -> int:
        """Charged bytes/s for a stream of CV messages at 8 B/msg."""
        return cv_msgs_per_sec * RESTRICT_MSG_BYTES if self.restrict else 0

    def verdict(self, bytes_per_sec: int) -> str:
        # MIDI-BUDGET verdict rule: FIT only when strictly under 3,125 B/s.
        if not self.restrict:
            return "UNRESTRICTED"
        return "FIT" if bytes_per_sec < BUDGET_BYTES_PER_SEC else "OVER"

    def check_cv_stream(self, cv_msgs_per_sec: int):
        rate = self.cv_rate_bps(cv_msgs_per_sec)
        return (rate, self.verdict(rate), cv_msgs_per_sec <= MAX_CV_PER_SEC)

    def check_update_stream(self, updates_per_sec: int):
        """All-in accounting: every 3-packet update costs UPDATE_BYTES on the
        wire (12 B), charged at actual UMP packet size."""
        rate = updates_per_sec * UPDATE_BYTES if self.restrict else 0
        return (rate, self.verdict(rate), updates_per_sec <= MAX_UPDATES_PER_SEC)

# ------------------------------------------------- deadband-gated stream (mini)
def deadband_stream(truths, held_band_eps_q):
    """pose-band-cert annex semantics (src/annex.rs): emit an event only when
    the receiver's held value can no longer stay within the declared band of
    the true value. truths: list of (tick_us, joint, value). Returns events."""
    held = {}
    events = []
    for t_us, joint, value in truths:
        if joint not in held:
            # first sample of a joint seeds the receiver's hold and must be
            # sent: a receiver holding nothing is in no band of anything.
            held[joint] = value
            events.append((t_us, joint, value))
            continue
        cur = held[joint]
        if abs(value - cur) > held_band_eps_q:
            events.append((t_us, joint, value))
            held[joint] = value
    return events

# ------------------------------------------------------------------ self-check
def _selfcheck():
    # (c) budget regime match, exact integers
    assert DIN_BPS == 31_250 and WIRE_BITS_PER_BYTE == 10
    assert BUDGET_BYTES_PER_SEC == 3_125
    assert MAX_CV_PER_SEC == 390, MAX_CV_PER_SEC
    assert 390 * RESTRICT_MSG_BYTES <= BUDGET_BYTES_PER_SEC          # 3120 <= 3125
    assert 391 * RESTRICT_MSG_BYTES > BUDGET_BYTES_PER_SEC           # 3128 > 3125
    assert MAX_UPDATES_PER_SEC == 260
    assert 260 * UPDATE_BYTES <= BUDGET_BYTES_PER_SEC                # 3120 <= 3125
    assert 261 * UPDATE_BYTES > BUDGET_BYTES_PER_SEC                 # 3132 > 3125
    # (a) wrap arithmetic identities
    assert JR_WRAP_US == 2_097_152                                   # exact
    assert jr_delta(0, 1) == JR_MASK                                 # wrap delta
    assert jr_deadline(JR_MASK, 1) == 0                              # wrap deadline
    assert jr_remaining_naive_s16(jr_deadline(0, 40_000), 0) < 0     # kill demo
    # (b) round-trip identity on a boundary case
    p = PoseUpdate(JR_MASK, 15, 0xFFFF, 3, 0xFFFF)
    assert decode_carrier_a(encode_carrier_a(p)) == p
    assert decode_carrier_b(encode_carrier_b(p)) == p
    assert len(to_wire_bytes(encode_carrier_a(p))) == 12

if __name__ == "__main__":
    _selfcheck()
    print("umpdelta self-check OK")
    print(f"  JR wrap: {JR_WRAP_US} µs = {JR_WRAP_US / 1_000_000:.6f} s (exact; spec prose says 2.09712)")
    print(f"  budget: {DIN_BPS} bps / {WIRE_BITS_PER_BYTE} = {BUDGET_BYTES_PER_SEC} B/s; "
          f"8 B/msg -> {MAX_CV_PER_SEC} CV/s; 3-packet update -> {MAX_UPDATES_PER_SEC}/s")
    led = RestrictLedger()
    for n in (390, 391, 500):
        rate, verdict, ok = led.check_cv_stream(n)
        print(f"  ledger CV {n}/s -> {rate} B/s {verdict} (within ceiling: {ok})")
