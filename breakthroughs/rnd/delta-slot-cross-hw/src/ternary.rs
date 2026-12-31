//! Packed ternary tiles and the Q32.32 projection.
//!
//! Packing follows the z3-sm89 / ternary-slot convention: 2 bits per trit, 16
//! trits per `u32` word, little-endian trit order (trit `j` in bits
//! `[2j+1 : 2j]`). Codes: `00 = 0`, `01 = +1`, `10 = -1`, `11 = reserved`
//! (never emitted by [`tile_word`], treated as 0).
//!
//! The projection is the two chirp projections `dot`/`dot2` of the published
//! crate, with the addition of a **K limit**: only the first `k` trits of the
//! tile participate. When `k` is a multiple of 16 the result is bit-identical
//! to the published `project()`.

use crate::q32::Q32;

/// Chirp constant for the primary projection (golden-ratio).
pub const C: u32 = 0x9E37_79B9;
/// Independent second chirp constant.
pub const C2: u32 = 0x85EB_CA6B;
/// Number of trits packed in one `u32` word.
pub const TRITS_PER_WORD: u32 = 16;

/// The splitmix32 finalizer (deterministic 32-bit mixer).
#[inline]
pub fn splitmix32(x: u32) -> u32 {
    let mut x = x.wrapping_add(0x9e37_79b9);
    x = (x ^ (x >> 16)).wrapping_mul(0x21f0_aaad);
    x = (x ^ (x >> 15)).wrapping_mul(0x735a_2d97);
    x ^ (x >> 15)
}

/// Generate one packed word (16 trits) deterministically.
///
/// Trit `j` uses `splitmix32(base + j + seed) & 3`; code 3 -> 0 (reserved is
/// never emitted). Byte-identical to the published crate's `tile_word`.
#[inline]
pub fn tile_word(base: u32, seed: u32) -> u32 {
    let mut w = 0u32;
    let mut j = 0u32;
    while j < TRITS_PER_WORD {
        let code = splitmix32(base.wrapping_add(j).wrapping_add(seed)) & 3;
        let c = if code == 3 { 0 } else { code };
        w |= (c & 3) << (2 * j);
        j += 1;
    }
    w
}

/// Trit code (0..3) at position `j` (little-endian) within a word.
#[inline]
pub const fn trit_code(word: u32, j: u32) -> u32 {
    (word >> (2 * j)) & 3
}

/// Trit weight for a 2-bit code (11 -> 0, reserved).
#[inline]
pub const fn code_to_weight(code: u32) -> i32 {
    match code & 3 {
        1 => 1,
        2 => -1,
        _ => 0,
    }
}

/// The two Q32.32 projections plus the nonzero-weight count.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Projection {
    /// Primary chirp projection, as Q32.32 limbs.
    pub dot: Q32,
    /// Secondary chirp projection, as Q32.32 limbs.
    pub dot2: Q32,
    /// Number of nonzero trit codes among the first `k` trits.
    pub mag: u64,
}

/// Reduce the first `k` trits of a packed tile into the two projections.
///
/// **Wrapping** two-limb arithmetic, exactly as the published crate: the result
/// is `(sum of +/- x) mod 2^64`, so the reduction order is irrelevant (see the
/// ORDER lemma in the README).
///
/// `x` for trit `i` is `(i + t) * chirp mod 2^32`, matching the published
/// `reduce_word_limb` (`base = w * 16 + t`, `x = (base + j) * c`).
pub fn project_k(words: &[u32], k: u32, t: u32) -> Projection {
    let mut d1 = Q32::ZERO;
    let mut d2 = Q32::ZERO;
    let mut m = 0u64;
    let mut i = 0u32;
    'word: for &word in words.iter() {
        let mut j = 0u32;
        while j < TRITS_PER_WORD {
            if i >= k {
                break 'word;
            }
            let code = trit_code(word, j);
            if code != 0 {
                m += 1;
                let base = i.wrapping_add(t);
                if code == 1 {
                    d1.add_frac(base.wrapping_mul(C));
                    d2.add_frac(base.wrapping_mul(C2));
                } else if code == 2 {
                    d1.sub_frac(base.wrapping_mul(C));
                    d2.sub_frac(base.wrapping_mul(C2));
                }
            }
            i += 1;
            j += 1;
        }
    }
    Projection {
        dot: d1,
        dot2: d2,
        mag: m,
    }
}

/// The same reduction carried in a **checked `i64`** of Q32.32 fractional units.
///
/// Returns `None` if the exact sum does not fit in `i64` (never happens for
/// the `K` values in this spike: `|sum| < K * 2^32`). When it fits, the
/// limbs are bit-identical to [`project_k`] — the two paths are independent
/// implementations of the same integer sum.
pub fn project_k_exact(words: &[u32], k: u32, t: u32) -> Option<Projection> {
    let mut s1: i64 = 0;
    let mut s2: i64 = 0;
    let mut m = 0u64;
    let mut i = 0u32;
    'word: for &word in words.iter() {
        let mut j = 0u32;
        while j < TRITS_PER_WORD {
            if i >= k {
                break 'word;
            }
            let code = trit_code(word, j);
            if code != 0 {
                m += 1;
                let base = i.wrapping_add(t);
                let x1 = base.wrapping_mul(C) as i64;
                let x2 = base.wrapping_mul(C2) as i64;
                if code == 1 {
                    s1 = s1.checked_add(x1)?;
                    s2 = s2.checked_add(x2)?;
                } else if code == 2 {
                    s1 = s1.checked_sub(x1)?;
                    s2 = s2.checked_sub(x2)?;
                }
            }
            i += 1;
            j += 1;
        }
    }
    Some(Projection {
        dot: Q32::from_bits(s1 as u64),
        dot2: Q32::from_bits(s2 as u64),
        mag: m,
    })
}
