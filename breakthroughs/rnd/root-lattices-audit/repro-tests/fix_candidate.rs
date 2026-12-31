//! FIX candidate: exact-integer parity/sum path for the f64 API,
//! implemented as a STANDALONE PROOF OF CONCEPT in the audit dir.
//! It is NOT a patch to the crate; the crate tree is untouched.
//!
//! Design [design]: keep the f64 public API and its 1e-9 coordinate
//! tolerance, but replace the two lattice-defining decisions that currently
//! run through an f64 running sum
//!   - D_n / E8 parity:  (sum as f64).round() as i64, modulo 2
//!   - A_n zero-sum:     sum as f64, absolute value below 1e-9
//! with an EXACT integer sum over the already-rounded integer coordinates.
//!
//! Why this is exact:
//!   - contains already establishes that every coordinate is within 1e-9 of an
//!     integer, so the intended integer coordinate is v.round().
//!   - v.round() for a coordinate within 1e-9 of an integer is that integer,
//!     EXACTLY representable in f64 whenever abs(v) < 2^53 (which is exactly
//!     the regime where the f64 running sum is safe anyway).
//!   - Summing those integers in i128 is exact, so parity and the A_n
//!     zero-sum test are decided exactly, with no f64 rounding at all.
//!   - Above 2^53 the coordinate is not an integer any more in f64, so the
//!     coordinate is genuinely ambiguous: the fix must then REJECT (fall back
//!     to unknown), not guess.
//!
//! The fallback is the safety property that matters: an ambiguous input must
//! never produce a "member" answer.

use root_lattices::Lattice;

const LIMIT: f64 = 9_007_199_254_740_992.0; // 2^53

/// Exact integer coordinate of v, or None when v is not within 1e-9 of an
/// integer that is exactly representable in f64.
fn exact_int_coord(v: f64) -> Option<i128> {
    let r = v.round();
    if (v - r).abs() >= 1e-9 {
        return None;
    }
    if r.abs() >= LIMIT {
        return None;
    }
    Some(r as i128)
}

/// Exact sum of the integer coordinates, or None when any coordinate is
/// ambiguous or the sum overflows.
fn exact_coord_sum(xs: &[f64]) -> Option<i128> {
    let mut acc: i128 = 0;
    for &v in xs {
        let i = exact_int_coord(v)?;
        acc = acc.checked_add(i)?;
    }
    Some(acc)
}

/// Candidate FIX for Lattice::contains: same 1e-9 coordinate tolerance,
/// exact lattice-defining arithmetic, and a REJECT on ambiguity.
pub fn contains_fixed(lat: Lattice, x: &[f64]) -> bool {
    if x.len() != lat.dim() {
        return false;
    }
    match lat {
        Lattice::A(_) => match exact_coord_sum(x) {
            Some(s) => s == 0,
            None => false,
        },
        Lattice::D(_) => match exact_coord_sum(x) {
            Some(s) => s.rem_euclid(2) == 0,
            None => false,
        },
        Lattice::E8 => {
            if let Some(s) = exact_coord_sum(x) {
                if s.rem_euclid(2) == 0 {
                    return true;
                }
            }
            let half_sum = x.iter().try_fold(0i128, |acc, &v| {
                let m = v - 0.5;
                let r = m.round();
                if (m - r).abs() >= 1e-9 || r.abs() >= LIMIT {
                    return None;
                }
                acc.checked_add(r as i128)
            });
            match half_sum {
                Some(s) => s.rem_euclid(2) == 0,
                None => false,
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use root_lattices::quantize;

    const T53: f64 = 9_007_199_254_740_992.0;

    #[test]
    fn fix_rejects_the_ob05_false_accepts() {
        assert!(Lattice::D(2).contains(&[T53, 1.0]));
        assert!(!contains_fixed(Lattice::D(2), &[T53, 1.0]));
        assert!(Lattice::A(2).contains(&[T53, 1.0, -T53]));
        assert!(!contains_fixed(Lattice::A(2), &[T53, 1.0, -T53]));
        let mut e8 = [0.0f64; 8];
        e8[0] = T53;
        e8[1] = 1.0;
        assert!(Lattice::E8.contains(&e8));
        assert!(!contains_fixed(Lattice::E8, &e8));
        let mut e8b = [1_200_000_000_000_000.0f64; 8];
        e8b[7] += 1.0;
        assert!(Lattice::E8.contains(&e8b));
        assert!(!contains_fixed(Lattice::E8, &e8b));
        println!("FIX [measured] all magnitude false accepts are rejected by the exact path");
    }

    #[test]
    fn fix_preserves_genuine_membership() {
        assert!(contains_fixed(Lattice::D(4), &[1.0, 2.0, 3.0, 4.0]));
        assert!(!contains_fixed(Lattice::D(4), &[1.0, 2.0, 3.0, 5.0]));
        assert!(contains_fixed(Lattice::A(2), &[1.0, -1.0, 0.0]));
        assert!(contains_fixed(Lattice::E8, &[0.5; 8]));
        assert!(!contains_fixed(Lattice::E8, &[1.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]));
        assert!(contains_fixed(Lattice::D(4), &[1.0 + 5e-10, 2.0, 3.0, 4.0]));
        println!("FIX [measured] genuine membership preserved and the documented 1e-9 band kept");
    }

    #[test]
    fn fix_matches_exact_api_on_a_grid() {
        let mut checked = 0u32;
        for a in -1i128..=1 {
            for b in -1i128..=1 {
                for c in -1i128..=1 {
                    let p = [a, b, c];
                    let f: Vec<f64> = p.iter().map(|v| *v as f64).collect();
                    assert_eq!(
                        contains_fixed(Lattice::D(3), &f),
                        Lattice::D(3).contains_exact(&p),
                        "D3 {:?}",
                        p
                    );
                    assert_eq!(
                        contains_fixed(Lattice::A(2), &f),
                        Lattice::A(2).contains_exact(&p),
                        "A2 {:?}",
                        p
                    );
                    checked += 2;
                }
            }
        }
        println!("FIX [measured] exact path agrees with contains_exact on {} integer cases", checked);
    }

    #[test]
    fn fix_blocks_the_false_certificate() {
        let q = [T53, 1.0];
        let cert = quantize(Lattice::D(2), &q);
        assert!(cert.verify(&q));
        assert!(!contains_fixed(Lattice::D(2), &cert.point));
        println!("FIX [measured] the false certificate certified point is rejected by the exact path");
    }
}
