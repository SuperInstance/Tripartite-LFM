//! umpdelta spike — Rust translation of the UMP/JR arithmetic (zero-dep).
//!
//! Runner motion-L6-umpdelta. Proves the spike arithmetic is crate-feasible
//! with no dependencies; `cargo test` is the only gate. publish = false:
//! per PHASE2 P2-B the numbers fold into pose-band-cert's wire annex as a
//! UMP column — this is not a published crate.
//!
//! Constants mirror umpdelta.py, cited there: MMA/AMEI M2-104-UM v1.1.2
//! (§7.2.2.1/.2 JR 16-bit 32 µs ticks; Table 4 MT allocation; §7.1.8 restrict
//! declaration) and midi2-dev/bl-midi2-rs @HEAD test vectors (utility opcodes,
//! MT 0x4 CC layout). Budget constants from MIDI-BUDGET.md / PHASE2.md §2.5.

#![no_std]
#[cfg(test)]
extern crate std;

// ------------------------------------------------------------ spec constants
pub const JR_TICK_US: u32 = 32;                 // [spec §7.2.2.1] 1/31250 s
pub const JR_TICKS_PER_S: u32 = 31_250;         // [spec §7.2.2.1]
pub const JR_BITS: u32 = 16;                    // [spec §7.2.2.1/.2]
pub const JR_MASK: u16 = 0xFFFF;
pub const JR_WRAP_TICKS: u32 = 1 << JR_BITS;
pub const JR_WRAP_US: u64 = JR_WRAP_TICKS as u64 * JR_TICK_US as u64; // 2_097_152
pub const JR_CLOCK_MAX_TICKS: u32 = 250 * 1000 / JR_TICK_US; // 7812 [spec §7.2.2.1]

pub const MT_UTILITY: u32 = 0x0;                // [spec Table 4]
pub const MT_DATA64: u32 = 0x3;                 // [spec Table 4] 8-byte data
pub const MT_CV2: u32 = 0x4;                    // [spec Table 4] MIDI 2.0 CV
pub const UTIL_JR_CLOCK: u32 = 0b0001;          // [bl-midi2-rs utility.rs]
pub const UTIL_JR_TIMESTAMP: u32 = 0b0010;      // [bl-midi2-rs utility.rs]
pub const CV2_CC_STATUS: u32 = 0b1011;          // [bl-midi2-rs channel_voice2]
pub const SYSEX7_COMPLETE: u32 = 0b0000;        // [bl-midi2-rs sysex7/packet.rs]
pub const UMP_GROUP_DEFAULT: u32 = 0xF;         // [bl-midi2-rs test vectors]

// ------------------------------------------------------------ budget constants
pub const DIN_BPS: u32 = 31_250;                // [MIDI-BUDGET.md]
pub const WIRE_BITS_PER_BYTE: u32 = 10;         // [MIDI-BUDGET.md]
pub const BUDGET_BYTES_PER_SEC: u32 = DIN_BPS / WIRE_BITS_PER_BYTE; // 3125
pub const RESTRICT_MSG_BYTES: u32 = 8;          // [PHASE2.md §2.5]
pub const MAX_CV_PER_SEC: u32 = BUDGET_BYTES_PER_SEC / RESTRICT_MSG_BYTES; // 390
pub const PACKET_BYTES: u32 = 4;                // [spec Table 4]
pub const UPDATE_PACKETS: usize = 3;            // JR Timestamp + 2-packet message
pub const UPDATE_BYTES: u32 = UPDATE_PACKETS as u32 * PACKET_BYTES; // 12
pub const MAX_UPDATES_PER_SEC: u32 = BUDGET_BYTES_PER_SEC / UPDATE_BYTES; // 260

// --------------------------------------- pose-band-cert declared band ladder
pub const BAND_LADDER_EPS_Q: [i32; 4] = [0, 8192, 16384, 32768]; // eps 0,1/8,1/4,1/2

// ---------------------------------------------------------------- JR arithmetic
#[inline]
pub fn jr_delta(later: u16, earlier: u16) -> u16 {
    later.wrapping_sub(earlier)
}

#[inline]
pub fn jr_deadline(now: u16, lookahead: u16) -> u16 {
    now.wrapping_add(lookahead)
}

#[inline]
pub fn jr_remaining(deadline: u16, now: u16) -> u16 {
    deadline.wrapping_sub(now)
}

/// THE KILL COUNTEREXAMPLE: signed-16 interpretation without unwrap. Negative
/// whenever the true remaining exceeds the half-wrap (32767 ticks = 1.048576 s).
#[inline]
pub fn jr_remaining_naive_s16(deadline: u16, now: u16) -> i16 {
    deadline.wrapping_sub(now) as i16
}

/// Absolute-tick reconstruction from wrapping 16-bit stamps, disambiguated by
/// the spec-mandated JR Clock heartbeat (<= every 250 ms) [spec §7.2.2.1].
pub struct JrEpoch {
    epoch: u64,
    last_tick: Option<u16>,
}

impl JrEpoch {
    pub const fn new() -> Self {
        Self { epoch: 0, last_tick: None }
    }

    fn absorb(&mut self, tick: u16) -> u64 {
        let last = match self.last_tick {
            None => {
                self.last_tick = Some(tick);
                return tick as u64;
            }
            Some(l) => l,
        };
        if tick < last {
            let gap = last.wrapping_sub(tick) as u32;
            if gap <= (JR_MASK as u32 >> 1) {
                self.epoch += 1;
            } else {
                self.epoch +=
                    (((last as u32).wrapping_sub(tick as u32) + (JR_MASK as u32 >> 1)) >> JR_BITS)
                        as u64;
            }
        }
        self.last_tick = Some(tick);
        self.epoch * JR_WRAP_TICKS as u64 + tick as u64
    }

    pub fn note_clock(&mut self, tick: u16) -> u64 {
        self.absorb(tick)
    }

    pub fn note_stamp(&mut self, tick: u16) -> u64 {
        self.absorb(tick)
    }
}

// ------------------------------------------------------------- pose update
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct PoseUpdate {
    pub tick: u16,
    pub joint: u8,
    pub value: u16,
    pub band_idx: u8,
    pub seq: u16,
}

impl PoseUpdate {
    /// tick/seq ranges are enforced statically by u16; joint and band are
    /// declared-range validated (16-joint rig; 4-rung band ladder).
    pub fn new(tick: u16, joint: u8, value: u16, band_idx: u8, seq: u16) -> Result<Self, &'static str> {
        if joint > 15 {
            return Err("joint out of 16-joint rig range");
        }
        if band_idx > 3 {
            return Err("band index outside declared ladder");
        }
        Ok(Self { tick, joint, value, band_idx, seq })
    }

    pub fn band_eps_q(&self) -> i32 {
        BAND_LADDER_EPS_Q[self.band_idx as usize]
    }
}

// ------------------------------------------------------------- packet codec
pub fn jr_timestamp_packet(tick: u16) -> u32 {
    (MT_UTILITY << 28) | (UTIL_JR_TIMESTAMP << 20) | tick as u32
}

pub fn jr_clock_packet(tick: u16) -> u32 {
    (MT_UTILITY << 28) | (UTIL_JR_CLOCK << 20) | tick as u32
}

/// Carrier A: JR Timestamp + MT 0x4 MIDI 2.0 CC ('32-bit CC' data field).
/// P2 = [MT 4][group F][status B][channel=joint][control=band_idx u7][0]
/// P3 = control_change_data u32 = [value16][seq16].
pub fn encode_carrier_a(p: &PoseUpdate) -> [u32; UPDATE_PACKETS] {
    let p2 = (MT_CV2 << 28)
        | (UMP_GROUP_DEFAULT << 24)
        | (CV2_CC_STATUS << 20)
        | ((p.joint as u32) << 16)
        | ((p.band_idx as u32) << 8);
    let p3 = ((p.value as u32) << 16) | p.seq as u32;
    [jr_timestamp_packet(p.tick), p2, p3]
}

pub fn decode_carrier_a(pk: [u32; UPDATE_PACKETS]) -> Result<PoseUpdate, &'static str> {
    let [p1, p2, p3] = pk;
    if (p1 >> 28) != MT_UTILITY || ((p1 >> 20) & 0xF) != UTIL_JR_TIMESTAMP {
        return Err("packet 1 is not a JR Timestamp");
    }
    if (p2 >> 28) != MT_CV2 || ((p2 >> 20) & 0xF) != CV2_CC_STATUS {
        return Err("packet 2-3 are not a MT 0x4 Control Change message");
    }
    let joint = ((p2 >> 16) & 0xF) as u8;
    let band_idx = ((p2 >> 8) & 0x7F) as u8;
    if band_idx > 3 {
        return Err("band index outside declared ladder");
    }
    Ok(PoseUpdate {
        tick: p1 as u16,
        joint,
        value: ((p3 >> 16) & 0xFFFF) as u16,
        band_idx,
        seq: (p3 & 0xFFFF) as u16,
    })
}

/// Carrier B: JR Timestamp + MT 0x3 8-byte data message. Header fields
/// code-verified [bl-midi2-rs sysex7/packet.rs]; payload placement is a spike
/// convention [design]: [joint:4][band:2][00:2][value:16][seq:16][tag:8].
pub fn encode_carrier_b(p: &PoseUpdate) -> [u32; UPDATE_PACKETS] {
    let payload: u64 = ((p.joint as u64) << 44)
        | ((p.band_idx as u64) << 42)
        | ((p.value as u64) << 24)
        | ((p.seq as u64) << 8)
        | 0xCD;
    let p2 = (MT_DATA64 << 28)
        | (UMP_GROUP_DEFAULT << 24)
        | (SYSEX7_COMPLETE << 20)
        | (6 << 16)
        | ((payload >> 32) & 0xFFFF) as u32;
    let p3 = (payload & 0xFFFF_FFFF) as u32;
    [jr_timestamp_packet(p.tick), p2, p3]
}

pub fn decode_carrier_b(pk: [u32; UPDATE_PACKETS]) -> Result<PoseUpdate, &'static str> {
    let [p1, p2, p3] = pk;
    if (p1 >> 28) != MT_UTILITY || ((p1 >> 20) & 0xF) != UTIL_JR_TIMESTAMP {
        return Err("packet 1 is not a JR Timestamp");
    }
    if (p2 >> 28) != MT_DATA64 || ((p2 >> 20) & 0xF) != SYSEX7_COMPLETE {
        return Err("packet 2-3 are not a MT 0x3 Complete data message");
    }
    if (p3 & 0xFF) != 0xCD {
        return Err("carrier B tag mismatch");
    }
    let payload = ((p2 & 0xFFFF) as u64) << 32 | p3 as u64;
    let joint = ((payload >> 44) & 0xF) as u8;
    let band_idx = ((payload >> 42) & 0x3) as u8;
    if band_idx > 3 {
        return Err("band index outside declared ladder");
    }
    Ok(PoseUpdate {
        tick: p1 as u16,
        joint,
        value: ((payload >> 24) & 0xFFFF) as u16,
        band_idx,
        seq: ((payload >> 8) & 0xFFFF) as u16,
    })
}

/// Big-endian wire bytes; 4 B per packet [spec Table 4].
pub fn to_wire_bytes(pk: [u32; UPDATE_PACKETS]) -> [u8; UPDATE_PACKETS * 4] {
    let mut out = [0u8; UPDATE_PACKETS * 4];
    let mut i = 0;
    while i < pk.len() {
        out[i * 4] = (pk[i] >> 24) as u8;
        out[i * 4 + 1] = (pk[i] >> 16) as u8;
        out[i * 4 + 2] = (pk[i] >> 8) as u8;
        out[i * 4 + 3] = pk[i] as u8;
        i += 1;
    }
    out
}

// ------------------------------------------------------------- restrict ledger
/// Worst-case wire ledger under 'Restrict bandwidth to 31.25Kbps'
/// [spec §7.1.8]: 8 B/msg -> at most 390 CV/s [PHASE2.md §2.5]. K3: refuses
/// any stream exceeding 3,125 B/s under restrict.
pub struct RestrictLedger {
    pub restrict: bool,
}

impl RestrictLedger {
    pub const fn new(restrict: bool) -> Self {
        Self { restrict }
    }

    pub fn verdict(&self, bytes_per_sec: u64) -> &'static str {
        if !self.restrict {
            return "UNRESTRICTED";
        }
        if bytes_per_sec < BUDGET_BYTES_PER_SEC as u64 {
            "FIT"
        } else {
            "OVER"
        }
    }

    pub fn check_cv_stream(&self, cv_msgs_per_sec: u32) -> (u64, &'static str, bool) {
        let rate = if self.restrict {
            cv_msgs_per_sec as u64 * RESTRICT_MSG_BYTES as u64
        } else {
            0
        };
        (rate, self.verdict(rate), cv_msgs_per_sec <= MAX_CV_PER_SEC)
    }

    pub fn check_update_stream(&self, updates_per_sec: u32) -> (u64, &'static str, bool) {
        let rate = if self.restrict {
            updates_per_sec as u64 * UPDATE_BYTES as u64
        } else {
            0
        };
        (rate, self.verdict(rate), updates_per_sec <= MAX_UPDATES_PER_SEC)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn wrap_constants_are_exact() {
        assert_eq!(JR_WRAP_US, 2_097_152); // exact; spec prose says 2.09712
        assert_eq!(JR_CLOCK_MAX_TICKS, 7_812);
        assert_eq!(jr_delta(0, JR_MASK), 1);
        assert_eq!(jr_delta(16, JR_MASK - 16), 33);
        assert_eq!(jr_deadline(JR_MASK, 1), 0);
    }

    #[test]
    fn naive_signed16_negative_deadline_counterexample() {
        // K1: a 1.5 s lookahead (46,875 ticks > half-wrap) reads as negative
        // without unwrap — a 'negative t-minus deadline' for a future message.
        let d = jr_deadline(1000, 46_875);
        assert!(jr_remaining_naive_s16(d, 1000) < 0);
        assert_eq!(jr_remaining(d, 1000), 46_875);
        let now = 65_500;
        let d2 = jr_deadline(now, 46_875);
        assert!(jr_remaining_naive_s16(d2, now) < 0);
        assert_eq!(jr_remaining(d2, now), 46_875);
    }

    #[test]
    fn epoch_reconstruction_exact_over_60s() {
        // (a) 60 s window = 28.6 wraps; heartbeat 200 ms <= spec max 250 ms.
        let mut ep = JrEpoch::new();
        let total = 60u64 * JR_TICKS_PER_S as u64;
        let mut t = 0u64;
        let mut next_clock = 0u64;
        let mut n = 0u32;
        while t < total {
            let tick = (t & (JR_MASK as u64)) as u16; // 0xFFFF mask, not the wrap value
            if t >= next_clock {
                ep.note_clock(tick);
                next_clock = t + 6_250;
            }
            assert_eq!(ep.note_stamp(tick), t);
            n += 1;
            t += 3_125;
        }
        assert!(n > 500);
    }

    #[test]
    fn carrier_roundtrip_batteries() {
        // (b) boundary battery x both carriers: zero losses, bands exact.
        let values = [0u16, 1, 32_767, 32_768, 65_534, 65_535];
        let seqs = [0u16, 1, 32_768, 65_535];
        let ticks = [0u16, 1, 32_767, 32_768, 65_534, 65_535];
        let mut cases = 0u32;
        for joint in 0..16u8 {
            for &value in &values {
                for band in 0..4u8 {
                    for &seq in &seqs {
                        for &tick in &ticks {
                            let p = PoseUpdate::new(tick, joint, value, band, seq).unwrap();
                            let pk = encode_carrier_a(&p);
                            assert_eq!(pk.len(), UPDATE_PACKETS);
                            assert_eq!(to_wire_bytes(pk).len(), 12);
                            assert_eq!(decode_carrier_a(pk).unwrap(), p);
                            assert_eq!(
                                decode_carrier_a(pk).unwrap().band_eps_q(),
                                BAND_LADDER_EPS_Q[band as usize]
                            );
                            let pk2 = encode_carrier_b(&p);
                            assert_eq!(decode_carrier_b(pk2).unwrap(), p);
                            cases += 1;
                        }
                    }
                }
            }
        }
        assert!(cases >= 3_000);
    }

    #[test]
    fn packet_structure_matches_cited_vectors() {
        let p = PoseUpdate::new(0x1234, 5, 0xABCD, 2, 0x00FF).unwrap();
        let pk = encode_carrier_a(&p);
        assert_eq!(pk[0], 0x0020_1234); // bl-midi2-rs Timestamp vector shape
        assert_eq!(pk[1], 0x4FB5_0200);
        assert_eq!(pk[2], (0xABCDu32 << 16) | 0x00FF);
        assert_eq!(jr_clock_packet(0x1234), 0x0010_1234);
        assert!(decode_carrier_a([0x0000_0000, pk[1], pk[2]]).is_err());
        // corrupted carrier-B tag byte (0xCD -> 0x32) is refused
        assert!(decode_carrier_b([pk[0], pk[1], pk[2] ^ 0x0000_00FF]).is_err());
    }

    #[test]
    fn ledger_boundaries_and_k3() {
        // (c) pre-registered regime, exact integers; K3: >3,125 B/s refused.
        let led = RestrictLedger::new(true);
        assert_eq!(led.check_cv_stream(390), (3_120, "FIT", true));
        assert_eq!(led.check_cv_stream(391), (3_128, "OVER", false));
        assert_eq!(led.check_cv_stream(500), (4_000, "OVER", false));
        assert_eq!(led.check_update_stream(260), (3_120, "FIT", true));
        assert_eq!(led.check_update_stream(261), (3_132, "OVER", false));
        assert_eq!(BUDGET_BYTES_PER_SEC, 3_125);
        assert_eq!(MAX_CV_PER_SEC, 390);
        assert_eq!(MAX_UPDATES_PER_SEC, 260);
        assert_eq!(RestrictLedger::new(false).verdict(100_000), "UNRESTRICTED");
    }

    #[test]
    fn wire_bytes_big_endian() {
        let pk = [0x0020_1234u32, 0, 0];
        assert_eq!(
            to_wire_bytes(pk),
            [0x00, 0x20, 0x12, 0x34, 0, 0, 0, 0, 0, 0, 0, 0]
        );
    }
}
