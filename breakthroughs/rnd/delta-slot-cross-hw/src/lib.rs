//! # delta-slot-cross-hw — spike P0.3
//!
//! CPU-side reference for the **48-byte DELTA_SLOT receipt**: the layout, the
//! Q32.32 two-limb accumulate, and the FNV-1a128 fingerprint that the CUDA
//! kernels in `cuda/delta_gpu.cu` must reproduce byte-for-byte.
//!
//! This crate is the *CPU half* of the cross-hardware exactness experiment. It
//! re-implements the published `ternary-engine-q32` 0.1.0 semantics
//! (projection, DELTA_SLOT layout, limb FNV-1a128) with **zero runtime
//! dependencies** so that the CPU and GPU halves can be compared without
//! either side borrowing the other's arithmetic.
//!
//! ## What is certified vs measured
//!
//! * `[proved]` The two-limb add/sub is exact **modulo 2^64**, hence
//!   associative and commutative: the reduction order cannot change the bits.
//!   See the README section "The ORDER lemma".
//! * `[proved]` The FNV-1a128 fingerprint is a **receipt**, not a proof and
//!   not a MAC. It is non-cryptographic (a 128-bit multiply-xor chain).
//! * `[measured]` CPU-vs-GPU bit-identity of the receipt: see
//!   `RESULTS-P03.md`.
//!
//! ## Safety
//!
//! `#![no_std]`, no allocation in the core, `#![forbid(unsafe_code)]`, all
//! arithmetic integer.

#![no_std]
#![forbid(unsafe_code)]
#![deny(missing_docs)]

pub mod q32;
pub mod slot;
pub mod ternary;

pub use q32::Q32;
pub use slot::{fnv1a128, slot_bytes, DELTA_SLOT_LEN};
pub use ternary::{
    code_to_weight, project_k, project_k_exact, splitmix32, tile_word, trit_code, Projection, C,
    C2, TRITS_PER_WORD,
};

/// A test vector fed to both the CPU reference and the GPU kernels.
///
/// `seed` selects the packed ternary tile, `k` is the number of trits that
/// participate in the projection (the **K** of the K-bound discussion), and
/// `t` is the projection step (the chirp offset).
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Vector {
    /// Ternary tile seed.
    pub seed: u32,
    /// Number of trits in the projection (`K`).
    pub k: u32,
    /// Projection step `t` (chirp offset).
    pub t: u32,
}

impl Vector {
    /// Build a vector descriptor.
    pub const fn new(seed: u32, k: u32, t: u32) -> Self {
        Self { seed, k, t }
    }

    /// Number of packed words needed to hold `k` trits.
    pub const fn words_for(&self) -> usize {
        // ceil(k / 16)
        ((self.k + TRITS_PER_WORD - 1) / TRITS_PER_WORD) as usize
    }

    /// Fill `out` with the packed ternary words of this vector.
    ///
    /// `out` must be at least `words_for()` long. The words are exactly the
    /// published crate's `tile_word(w * 16, seed)` sequence, so the CPU and
    /// the CUDA kernels derive byte-identical inputs from the seed alone.
    pub fn fill_words(&self, out: &mut [u32]) {
        for (w, slot) in out.iter_mut().enumerate() {
            *slot = tile_word((w as u32) * TRITS_PER_WORD, self.seed);
        }
    }
}

/// The canonical DELTA_SLOT for a vector: `id = seed`, `timestamp = t`,
/// `tie = 0`, `replica = 1`.
///
/// For `seed = 0xDE03`, `k = 1024`, `t = 0` this is byte-for-byte the
/// published `golden/delta_slot_48_ternary.bin`.
pub fn canonical_slot(v: &Vector, dot: u64, dot2: u64) -> [u8; DELTA_SLOT_LEN] {
    slot_bytes(v.seed, v.t as u64, dot, dot2, 0, 1)
}
