//! THE GATE (CPU side): parity with the published crate 0.1.0.
//!
//! The published crate is the authority for the CPU path; this crate is an
//! independent re-implementation of the same semantics that the CUDA kernels
//! are compared against. Every assertion here is bit-for-bit.

use delta_slot_cross_hw::{
    canonical_slot, fnv1a128, project_k, project_k_exact, slot_bytes, splitmix32, tile_word,
    trit_code, Projection, Vector, C, C2, DELTA_SLOT_LEN, Q32, TRITS_PER_WORD,
};
use ternary_engine::ternary as pub_ternary;

/// Deterministic seeds for this suite (recorded in seeds.json).
const PARITY_SEED: u32 = 0xB175_EED0;

fn my_words(seed: u32, n_words: usize) -> Vec<u32> {
    (0..n_words)
        .map(|w| tile_word((w as u32) * TRITS_PER_WORD, seed))
        .collect()
}

/// The published crate's projection over the same words.
fn published_projection(words: &[u32], t: u32) -> pub_ternary::Projection {
    pub_ternary::project(words, t)
}

#[test]
fn splitmix32_matches_published() {
    for i in 0..100_000u32 {
        assert_eq!(
            splitmix32(i),
            ternary_engine::hash::splitmix32(i),
            "splitmix32 mismatch at {}",
            i
        );
    }
}

#[test]
fn tile_word_matches_published() {
    for s in 0..2_000u32 {
        let mine = my_words(s.wrapping_mul(7919), 4);
        for (w, &word) in mine.iter().enumerate() {
            assert_eq!(
                word,
                pub_ternary::tile_word((w as u32) * TRITS_PER_WORD, s.wrapping_mul(7919)),
                "tile_word mismatch"
            );
        }
    }
}

#[test]
fn trit_code_matches_published() {
    for w in 0..2_000u32 {
        let word = tile_word(w * 16, PARITY_SEED);
        for j in 0..TRITS_PER_WORD {
            assert_eq!(
                trit_code(word, j),
                pub_ternary::trit_code(word, j),
                "trit_code mismatch"
            );
            assert_eq!(
                delta_slot_cross_hw::code_to_weight(trit_code(word, j)),
                pub_ternary::code_to_weight(trit_code(word, j)),
                "code_to_weight mismatch"
            );
        }
    }
}

/// The K-limited projection must be bit-identical to the published
/// unrestricted projection whenever K is a whole number of words.
#[test]
fn project_k_matches_published_for_whole_words() {
    let mut checked = 0u32;
    for w in 1..=64usize {
        let seed = PARITY_SEED.wrapping_add(w as u32);
        let words = my_words(seed, w);
        let k = (w as u32) * TRITS_PER_WORD;
        for t in [0u32, 1, 7] {
            let mine = project_k(&words, k, t);
            let theirs = published_projection(&words, t);
            assert_eq!(mine.dot.to_bits(), theirs.dot.to_bits(), "dot mismatch");
            assert_eq!(mine.dot2.to_bits(), theirs.dot2.to_bits(), "dot2 mismatch");
            assert_eq!(mine.mag, theirs.mag, "mag mismatch");
            checked += 1;
        }
    }
    assert_eq!(checked, 192);
}

/// The K limit is real: project_k(K) must equal an INDEPENDENT
/// first-K-trits computation, for every K (not only whole words).
#[test]
fn k_limit_is_enforced() {
    let words = my_words(PARITY_SEED, 4);
    for k in 1..=64u32 {
        let mut d1 = Q32::ZERO;
        let mut d2 = Q32::ZERO;
        let mut i = 0u32;
        'w: for &word in words.iter() {
            for j in 0..TRITS_PER_WORD {
                if i >= k {
                    break 'w;
                }
                let code = trit_code(word, j);
                let base = i.wrapping_add(0u32);
                if code == 1 {
                    d1.add_frac(base.wrapping_mul(C));
                    d2.add_frac(base.wrapping_mul(C2));
                } else if code == 2 {
                    d1.sub_frac(base.wrapping_mul(C));
                    d2.sub_frac(base.wrapping_mul(C2));
                }
                i += 1;
            }
        }
        let p = project_k(&words, k, 0);
        assert_eq!(p.dot.to_bits(), d1.to_bits(), "K limit wrong at k={}", k);
        assert_eq!(p.dot2.to_bits(), d2.to_bits(), "K limit wrong at k={}", k);
    }
    // ... and truncating must actually change the projection somewhere.
    let full = project_k(&words, 64, 0);
    assert!(
        (1..=64u32).any(|k| project_k(&words, k, 0).dot.to_bits() != full.dot.to_bits()),
        "no truncation changed the projection"
    );
    // A whole-word prefix equals the published projection over that prefix.
    let short: Vec<u32> = words[..2].to_vec();
    assert_eq!(
        project_k(&words, 32, 0).dot.to_bits(),
        published_projection(&short, 0).dot.to_bits()
    );
}

/// The wrapping two-limb path and the checked i64 oracle must agree.
#[test]
fn wrapping_path_matches_exact_oracle() {
    for w in 1..=40usize {
        let seed = PARITY_SEED.wrapping_mul(3).wrapping_add(w as u32);
        let words = my_words(seed, w);
        let k = (w as u32) * TRITS_PER_WORD;
        let a = project_k(&words, k, 0);
        let b: Projection = project_k_exact(&words, k, 0).expect("no overflow");
        assert_eq!(a.dot.to_bits(), b.dot.to_bits());
        assert_eq!(a.dot2.to_bits(), b.dot2.to_bits());
    }
}

/// The 48-byte slot layout and its receipt must match the published crate.
#[test]
fn delta_slot_layout_and_receipt_match_published() {
    let (golden_bytes, golden_dot, golden_dot2, _mag) = ternary_engine::delta_slot::golden_slot();
    let v = Vector::new(0xDE03, 1024, 0);
    let words = my_words(0xDE03, 64);
    let p = project_k(&words, 1024, 0);
    assert_eq!(p.dot.to_bits(), golden_dot.to_bits());
    assert_eq!(p.dot2.to_bits(), golden_dot2.to_bits());

    let mine = canonical_slot(&v, p.dot.to_bits(), p.dot2.to_bits());
    assert_eq!(mine.len(), DELTA_SLOT_LEN);
    assert_eq!(&mine[..], &golden_bytes[..], "48-byte slot differs");
    assert_eq!(
        fnv1a128(&mine),
        ternary_engine::hash::fnv1a128(&golden_bytes),
        "FNV-1a128 receipt differs"
    );
    assert_eq!(
        hex(&fnv1a128(&mine)),
        "da03cefe48c8a8ec22b27d60cccdee1a",
        "published golden digest"
    );
}

/// The shipped golden FILE must equal our recomputed slot.
#[test]
fn shipped_golden_file_matches_recompute() {
    let bytes = std::fs::read("goldens/delta_slot_48_ternary.bin").expect("golden file");
    assert_eq!(bytes.len(), DELTA_SLOT_LEN);
    let v = Vector::new(0xDE03, 1024, 0);
    let words = my_words(0xDE03, 64);
    let p = project_k(&words, 1024, 0);
    let mine = canonical_slot(&v, p.dot.to_bits(), p.dot2.to_bits());
    assert_eq!(&bytes[..], &mine[..]);
}

/// The chirp constants must be the published ones.
#[test]
fn chirp_constants_match_published() {
    assert_eq!(C, pub_ternary::C);
    assert_eq!(C2, pub_ternary::C2);
}

/// The FNV-1a128 receipt must agree with the published implementation on
/// arbitrary payloads (not only the 48-byte slot).
#[test]
fn fnv1a128_matches_published_on_random_payloads() {
    let mut state = 0x1234_5678u32;
    for n in 0..2_000usize {
        let mut payload = Vec::with_capacity(n);
        for _ in 0..n {
            state = state.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
            payload.push((state >> 16) as u8);
        }
        assert_eq!(
            fnv1a128(&payload),
            ternary_engine::hash::fnv1a128(&payload),
            "fnv mismatch at len {}",
            n
        );
    }
}

/// The slot helper must lay the fields out at the published offsets.
#[test]
fn slot_field_offsets_are_canonical() {
    let s = slot_bytes(
        0xDE03,
        0,
        0x1122_3344_5566_7788,
        0x99AA_BBCC_DDEE_FF00,
        7,
        9,
    );
    assert_eq!(&s[0..4], &11u32.to_le_bytes());
    assert_eq!(&s[4..8], &0xDE03u32.to_le_bytes());
    assert_eq!(&s[8..16], &0u64.to_le_bytes());
    assert_eq!(&s[16..24], &0x1122_3344_5566_7788u64.to_le_bytes());
    assert_eq!(&s[24..32], &0x99AA_BBCC_DDEE_FF00u64.to_le_bytes());
    assert_eq!(&s[32..40], &0u64.to_le_bytes());
    assert_eq!(&s[40..48], &(((7u64) << 32) | 9u64).to_le_bytes());
}

fn hex(b: &[u8]) -> String {
    let mut s = String::with_capacity(b.len() * 2);
    for x in b {
        s.push_str(&format!("{:02x}", x));
    }
    s
}
