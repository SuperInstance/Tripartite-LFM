//! Compatibility + divergence check for the FIX candidate.
//! Ports the published crate's own ob05_findings.rs expectations onto the
//! candidate exact path, and probes the A_n tolerance-band semantics.

use root_lattices::Lattice;

const LIMIT: f64 = 9_007_199_254_740_992.0;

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

fn exact_coord_sum(xs: &[f64]) -> Option<i128> {
    let mut acc: i128 = 0;
    for &v in xs {
        acc = acc.checked_add(exact_int_coord(v)?)?;
    }
    Some(acc)
}

pub fn contains_fixed(lat: Lattice, x: &[f64]) -> bool {
    if x.len() != lat.dim() {
        return false;
    }
    match lat {
        Lattice::A(_) => exact_coord_sum(x) == Some(0),
        Lattice::D(_) => exact_coord_sum(x).map(|s| s.rem_euclid(2) == 0).unwrap_or(false),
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
            half_sum.map(|s| s.rem_euclid(2) == 0).unwrap_or(false)
        }
    }
}

/// Every expectation pinned by the PUBLISHED crate's own tests/ob05_findings.rs
/// must still hold under the candidate path.
#[test]
fn fix_preserves_the_published_crate_test_expectations() {
    // ob05_f7_contains_accepts_points_within_the_1e_9_tolerance
    assert!(contains_fixed(Lattice::D(4), &[1.0 + 5e-10, 2.0, 3.0, 4.0]));
    // ob05_f7_contains_rejects_points_beyond_the_tolerance
    assert!(!contains_fixed(Lattice::D(4), &[1.0 + 1e-6, 2.0, 3.0, 4.0]));
    assert!(!contains_fixed(Lattice::D(4), &[1.5, 2.0, 3.0, 4.0]));
    assert!(!contains_fixed(Lattice::D(4), &[1.0, 2.0, 3.0, 5.0]));
    // ob05_f7_exact_membership_disagrees_with_the_f64_path (integer grids)
    let mut checked = 0u32;
    for a in -1i128..=1 {
        for b in -1i128..=1 {
            for c in -1i128..=1 {
                let p = [a, b, c];
                let f: Vec<f64> = p.iter().map(|v| *v as f64).collect();
                assert_eq!(contains_fixed(Lattice::A(2), &f), Lattice::A(2).contains_exact(&p));
                assert_eq!(contains_fixed(Lattice::D(3), &f), Lattice::D(3).contains_exact(&p));
                checked += 2;
            }
        }
    }
    // E8 half-coset
    for m in 0u8..=1 {
        let mut p = [0i128; 8];
        p[0] = m as i128;
        let f: Vec<f64> = p.iter().map(|v| *v as f64 + 0.5).collect();
        assert_eq!(contains_fixed(Lattice::E8, &f), Lattice::E8.contains_exact_half(&p));
        checked += 1;
    }
    println!("COMPAT [measured] all published ob05_findings expectations hold under the candidate ({} cases)", checked);
}

/// Divergence probe: does the candidate change the A_n tolerance-band
/// semantics relative to the published f64 sum?
#[test]
fn divergence_probe_a_n_tolerance_band() {
    // Coordinates each 5e-10 above an integer whose ROUNDED sum is zero.
    let p = [1.0 + 5e-10, -1.0 + 5e-10];
    let crate_says = Lattice::A(1).contains(&p);
    let fixed_says = contains_fixed(Lattice::A(1), &p);
    println!("DIVERGE [measured] A(1).contains([1+5e-10, -1+5e-10]) crate={} candidate={}", crate_says, fixed_says);
    println!("DIVERGE [measured] f64 running sum = {:e}", p.iter().sum::<f64>());
    println!("DIVERGE [measured] exact rounded sum = {}", 1 + (-1));
    // The reverse case: rounded sum zero but the f64 sum is off.
    let q = [1.0 + 5e-10, -1.0 - 5e-10];
    println!(
        "DIVERGE [measured] A(1).contains([1+5e-10, -1-5e-10]) crate={} candidate={}",
        Lattice::A(1).contains(&q),
        contains_fixed(Lattice::A(1), &q)
    );
}

/// Does the published crate's own "points farther away are rejected" claim
/// (README / rustdoc) hold at magnitude?
#[test]
fn documented_rejection_claim_falsified_at_magnitude() {
    let p = [9_007_199_254_740_992.0, 1.0];
    // exact distance to the nearest D2 point is 1.0, i.e. 1e9 times the
    // documented 1e-9 tolerance, yet contains() accepts it.
    let crate_says = Lattice::D(2).contains(&p);
    let nearest = [9_007_199_254_740_992.0, 0.0];
    let d = ((p[0] - nearest[0]).powi(2) + (p[1] - nearest[1]).powi(2)).sqrt();
    println!("CLAIM [measured] D(2).contains([2^53, 1.0]) = {}", crate_says);
    println!("CLAIM [measured] distance to the nearest D2 point = {}", d);
    println!("CLAIM [measured] documented tolerance = 1e-9 ; ratio = {:e}", d / 1e-9);
    assert!(crate_says);
    assert!(d > 1e-9);
}
