//! The 48-byte gridclaw-wire DELTA_SLOT (tag 11) layout and its receipt.
//!
//! Field layout (all little-endian), identical to the published crate's
//! delta_slot module:
//!
//! ```text
//! cmd_type:u32 @ 0, id:u32 @ 4, timestamp:u64 @ 8, data_a:u64 @ 16,
//! data_b:u64 @ 24, result:u64 @ 32, batch_data:u64 @ 40
//! ```
//!
//! For a DELTA_SLOT the payload semantics are the two Q32.32 projections:
//! data_a = dot, data_b = dot2, batch_data = (tie << 32) | replica.
//!
//! # The receipt is a fingerprint, not a proof
//!
//! fnv1a128 is the FNV-1a 128-bit digest computed on 32-bit limbs
//! (prime 2^88 + 0x13b, no u128/i128). FNV-1a is a multiply-xor chain: it is
//! non-cryptographic, trivially collidable, and it is a *reproducibility
//! receipt* - evidence that two devices produced the same bytes - NOT a proof
//! of correctness and NOT a MAC. It is also a *sequential* chain: it cannot be
//! warp-reduced, so it is computed by a single thread over the 48 slot bytes.

/// Length of a DELTA_SLOT in bytes.
pub const DELTA_SLOT_LEN: usize = 48;
/// DELTA_SLOT command type (gridclaw-wire tag 11).
pub const CMD_DELTA_SLOT: u32 = 11;

/// FNV-1a 128-bit offset basis (standard), as four little-endian limbs.
const FNV128_OFFSET: [u32; 4] = [0x6295_c58d, 0x62b8_2175, 0x07bb_0142, 0x6c62_272e];
/// Low 32 bits of the FNV 128-bit prime 2^88 + 0x13b.
const FNV128_PRIME_LOW: u32 = 0x0000_013b;

/// Build the 48-byte little-endian wire encoding of a DELTA_SLOT.
pub fn slot_bytes(
    cell: u32,
    clock: u64,
    data_a: u64,
    data_b: u64,
    tie: u32,
    replica: u32,
) -> [u8; DELTA_SLOT_LEN] {
    let mut out = [0u8; DELTA_SLOT_LEN];
    out[0..4].copy_from_slice(&CMD_DELTA_SLOT.to_le_bytes());
    out[4..8].copy_from_slice(&cell.to_le_bytes());
    out[8..16].copy_from_slice(&clock.to_le_bytes());
    out[16..24].copy_from_slice(&data_a.to_le_bytes());
    out[24..32].copy_from_slice(&data_b.to_le_bytes());
    out[32..40].copy_from_slice(&0u64.to_le_bytes());
    out[40..48].copy_from_slice(&(((tie as u64) << 32) | replica as u64).to_le_bytes());
    out
}

/// FNV-1a 128-bit hasher on 32-bit limbs (non-cryptographic).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Fnv1a128 {
    l0: u32,
    l1: u32,
    l2: u32,
    l3: u32,
}

impl Default for Fnv1a128 {
    fn default() -> Self {
        Self::new()
    }
}

impl Fnv1a128 {
    /// A fresh hasher at the standard offset basis.
    pub const fn new() -> Self {
        Self {
            l0: FNV128_OFFSET[0],
            l1: FNV128_OFFSET[1],
            l2: FNV128_OFFSET[2],
            l3: FNV128_OFFSET[3],
        }
    }

    /// Feed raw bytes, one at a time (sequential chain).
    #[inline(never)]
    pub fn update(&mut self, bytes: &[u8]) {
        for &b in bytes {
            self.l0 ^= b as u32;
            self.mul_prime();
        }
    }

    /// h *= prime where prime = 2^88 + 0x13b, on 32-bit limbs.
    fn mul_prime(&mut self) {
        let (h0, h1, h2, h3) = (self.l0, self.l1, self.l2, self.l3);
        let mut t = (h0 as u64) * (FNV128_PRIME_LOW as u64);
        let r0 = t as u32;
        let mut carry = t >> 32;
        t = (h1 as u64) * (FNV128_PRIME_LOW as u64) + carry;
        let r1 = t as u32;
        carry = t >> 32;
        t = (h2 as u64) * (FNV128_PRIME_LOW as u64) + carry;
        let r2 = t as u32;
        carry = t >> 32;
        t = (h3 as u64) * (FNV128_PRIME_LOW as u64) + carry;
        let r3 = t as u32;
        // h << 88 contributes (h0 & 0xff) << 24 to limb 2 and (h0 >> 8 | (h1 & 0xff) << 24) to limb 3.
        let s2 = (h0 & 0xFF) << 24;
        let s3 = (h0 >> 8) | ((h1 & 0xFF) << 24);
        let a2 = r2.wrapping_add(s2);
        let cy = (a2 < r2) as u32;
        let a3 = r3.wrapping_add(s3).wrapping_add(cy);
        self.l0 = r0;
        self.l1 = r1;
        self.l2 = a2;
        self.l3 = a3;
    }

    /// The 128-bit digest as 16 big-endian bytes (most significant first).
    pub fn finish(self) -> [u8; 16] {
        let mut out = [0u8; 16];
        out[0..4].copy_from_slice(&self.l3.to_be_bytes());
        out[4..8].copy_from_slice(&self.l2.to_be_bytes());
        out[8..12].copy_from_slice(&self.l1.to_be_bytes());
        out[12..16].copy_from_slice(&self.l0.to_be_bytes());
        out
    }

    /// The digest as four limbs, most-significant-first.
    pub fn limbs_msb(self) -> [u32; 4] {
        [self.l3, self.l2, self.l1, self.l0]
    }
}

/// One-shot FNV-1a 128 digest as 16 big-endian bytes. Non-cryptographic.
pub fn fnv1a128(bytes: &[u8]) -> [u8; 16] {
    let mut h = Fnv1a128::new();
    h.update(bytes);
    h.finish()
}
