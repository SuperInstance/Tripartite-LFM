//! Property tests: the ORDER lemma and the mod-2^64 lemma.
//!
//! These two lemmas are what make the cross-hardware claim hold at all:
//!
//! * **ORDER lemma.** The Q32.32 add/sub of a 32-bit fractional addend is
//!   exact modulo 2^64, hence associative and commutative. The GPU kernel
//!   partitions the trits over 32 lanes and folds them with a butterfly, while
//!   the CPU walks them sequentially: the two orders must produce the SAME
//!   64 bits. This is a property of the arithmetic, not of luck.
//!
//! * **mod-2^64 lemma.** The two-limb add/sub equals a plain wrapping u64
//!   oracle, limb for limb.

use delta_slot_cross_hw::{
    project_k, project_k_exact, splitmix32, tile_word, trit_code, C, C2, Q32, TRITS_PER_WORD,
};

/// xorshift32 generator (the published suite's own generator family).
struct Rng(u32);

impl Rng {
    fn next(&mut self) -> u32 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 17;
        self.0 ^= self.0 << 5;
        self.0
    }
}

/// The projection terms: (trit index, weight) for the first k trits.
fn terms(words: &[u32], k: u32) -> Vec<(u32, i32)> {
    let mut out = Vec::new();
    let mut i = 0u32;
    'w: for &word in words {
        for j in 0..TRITS_PER_WORD {
            if i >= k {
                break 'w;
            }
            let w = match trit_code(word, j) {
                1 => 1i32,
                2 => -1i32,
                _ => 0i32,
            };
            out.push((i, w));
            i += 1;
        }
    }
    out
}

/// Accumulate the terms in an arbitrary order, with the two-limb arithmetic.
fn accumulate(terms: &[(u32, i32)], order: &[usize], t: u32) -> (u64, u64) {
    let mut d1 = Q32::ZERO;
    let mut d2 = Q32::ZERO;
    for &idx in order {
        let (i, w) = terms[idx];
        if w == 0 {
            continue;
        }
        let base = i.wrapping_add(t);
        let x1 = base.wrapping_mul(C);
        let x2 = base.wrapping_mul(C2);
        if w > 0 {
            d1.add_frac(x1);
            d2.add_frac(x2);
        } else {
            d1.sub_frac(x1);
            d2.sub_frac(x2);
        }
    }
    (d1.to_bits(), d2.to_bits())
}

/// The ORDER lemma: any accumulation order gives the same 64 bits.
#[test]
fn order_lemma_any_permutation_is_identical() {
    let mut rng = Rng(0x11DE_7EE5);
    for case in 0..600 {
        let n_words = 1 + (case % 40) as usize;
        let seed = splitmix32(case as u32);
        let k = (n_words as u32) * TRITS_PER_WORD;
        let words: Vec<u32> = (0..n_words)
            .map(|w| tile_word((w as u32) * TRITS_PER_WORD, seed))
            .collect();
        let ts = terms(&words, k);
        let reference = project_k(&words, k, 0);
        let mut order: Vec<usize> = (0..ts.len()).collect();
        for _ in 0..8 {
            // Fisher-Yates with the seeded generator.
            for i in (1..order.len()).rev() {
                let j = (rng.next() as usize) % (i + 1);
                order.swap(i, j);
            }
            let (a, b) = accumulate(&ts, &order, 0);
            assert_eq!(
                a,
                reference.dot.to_bits(),
                "ORDER LEMMA VIOLATED (dot) at case {}",
                case
            );
            assert_eq!(
                b,
                reference.dot2.to_bits(),
                "ORDER LEMMA VIOLATED (dot2) at case {}",
                case
            );
        }
        // Reversed order too.
        order.reverse();
        let (a, b) = accumulate(&ts, &order, 0);
        assert_eq!(a, reference.dot.to_bits());
        assert_eq!(b, reference.dot2.to_bits());
    }
}

/// The mod-2^64 lemma: the two-limb arithmetic equals a u64 wrapping oracle.
#[test]
fn mod_2_64_lemma_matches_u64_oracle() {
    let mut rng = Rng(0x0ACC_0001);
    for _ in 0..200_000 {
        let mut q = Q32::ZERO;
        let mut oracle: u64 = 0;
        for _ in 0..8 {
            let f = rng.next();
            if rng.next() & 1 == 0 {
                q.add_frac(f);
                oracle = oracle.wrapping_add(f as u64);
            } else {
                q.sub_frac(f);
                oracle = oracle.wrapping_sub(f as u64);
            }
        }
        assert_eq!(q.to_bits(), oracle, "mod-2^64 lemma violated");
    }
}

/// The ORDER lemma must also survive the wrapping regime (the sum crosses
/// 2^64), which is where a float reduction would break.
#[test]
fn order_lemma_holds_across_the_2_64_boundary() {
    let mut rng = Rng(0x0ACC_0002);
    for _ in 0..20_000 {
        let mut q = Q32::ZERO;
        let mut oracle: u64 = 0;
        let mut terms: Vec<(bool, u32)> = Vec::new();
        for _ in 0..16 {
            let f = rng.next();
            let add = rng.next() & 1 == 0;
            terms.push((add, f));
        }
        for &(add, f) in &terms {
            if add {
                q.add_frac(f);
                oracle = oracle.wrapping_add(f as u64);
            } else {
                q.sub_frac(f);
                oracle = oracle.wrapping_sub(f as u64);
            }
        }
        let mut order: Vec<usize> = (0..terms.len()).collect();
        for i in (1..order.len()).rev() {
            let j = (rng.next() as usize) % (i + 1);
            order.swap(i, j);
        }
        let mut q2 = Q32::ZERO;
        for &idx in &order {
            let (add, f) = terms[idx];
            if add {
                q2.add_frac(f);
            } else {
                q2.sub_frac(f);
            }
        }
        assert_eq!(q.to_bits(), oracle);
        assert_eq!(q2.to_bits(), oracle, "order changes the bits across 2^64");
    }
}

/// The exact i64 oracle and the wrapping path agree whenever the sum fits.
#[test]
fn exact_oracle_agrees_with_wrapping_path() {
    let mut rng = Rng(0x0ACC_0003);
    for case in 0..2_000 {
        let n_words = 1 + (case % 16) as usize;
        let seed = rng.next();
        let k = (n_words as u32) * TRITS_PER_WORD;
        let words: Vec<u32> = (0..n_words)
            .map(|w| tile_word((w as u32) * TRITS_PER_WORD, seed))
            .collect();
        let a = project_k(&words, k, 0);
        let b = project_k_exact(&words, k, 0).expect("no overflow");
        assert_eq!(a.dot.to_bits(), b.dot.to_bits());
        assert_eq!(a.dot2.to_bits(), b.dot2.to_bits());
    }
}
