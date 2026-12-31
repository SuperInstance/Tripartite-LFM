//! ob-05 false-accept reproduction for root-lattices 0.1.2.
//!
//! Standalone audit test. Lives OUTSIDE the crate tree; uses only the
//! published crate public API plus an exact i128 oracle implemented here.
//!
//! Labels: [measured] printed by this test; [inferred] reasoned from a
//! measured value; [design] proposed remediation shape.

use root_lattices::{quantize, Lattice};

/// Exact membership oracle for points with exact integer coordinates.
fn exact_ints(lat: Lattice, x: &[i128]) -> bool {
    match lat {
        Lattice::A(_) => x.iter().sum::<i128>() == 0,
        Lattice::D(_) | Lattice::E8 => x.iter().sum::<i128>().rem_euclid(2) == 0,
    }
}

/// Exact membership oracle for rational coordinates (num/den pairs).
fn exact_rationals(lat: Lattice, p: &[(i128, i128)]) -> bool {
    let mut doubled = Vec::with_capacity(p.len());
    for &(num, den) in p {
        assert!(den != 0);
        let twice = num.checked_mul(2).unwrap();
        if twice % den != 0 {
            return false; // not on the half-integer grid
        }
        doubled.push(twice / den);
    }
    if doubled.iter().all(|&v| v % 2 == 0) {
        let ints: Vec<i128> = doubled.iter().map(|&v| v / 2).collect();
        exact_ints(lat, &ints)
    } else if doubled.iter().all(|&v| v % 2 != 0) {
        match lat {
            Lattice::E8 => {
                let halves: Vec<i128> = doubled.iter().map(|&v| (v - 1) / 2).collect();
                halves.iter().sum::<i128>().rem_euclid(2) == 0
            }
            _ => false,
        }
    } else {
        false
    }
}

/// Exact nearest D_n point (integer, even sum) and exact squared distance.
fn nearest_d_exact(x: &[i128], window: i64) -> (Vec<i128>, i128) {
    let n = x.len();
    let mut best: Option<(Vec<i128>, i128)> = None;
    let span = (2 * window + 1) as usize;
    let total = span.pow(n as u32);
    for t in 0..total {
        let mut cand = vec![0i128; n];
        let mut u = t;
        for i in 0..n {
            cand[i] = x[i] + (u % span) as i128 - window as i128;
            u /= span;
        }
        if cand.iter().sum::<i128>().rem_euclid(2) != 0 {
            continue;
        }
        let d2: i128 = cand.iter().zip(x).map(|(a, b)| (a - b) * (a - b)).sum();
        if best.as_ref().map(|(_, b)| d2 < *b).unwrap_or(true) {
            best = Some((cand, d2));
        }
    }
    best.expect("no candidate found")
}

/// Exact nearest A_n point (integer, zero sum) and exact squared distance.
fn nearest_a_exact(x: &[i128], window: i64) -> (Vec<i128>, i128) {
    let n = x.len();
    let mut best: Option<(Vec<i128>, i128)> = None;
    let span = (2 * window + 1) as usize;
    let total = span.pow(n as u32);
    for t in 0..total {
        let mut cand = vec![0i128; n];
        let mut u = t;
        for i in 0..n {
            cand[i] = x[i] + (u % span) as i128 - window as i128;
            u /= span;
        }
        if cand.iter().sum::<i128>() != 0 {
            continue;
        }
        let d2: i128 = cand.iter().zip(x).map(|(a, b)| (a - b) * (a - b)).sum();
        if best.as_ref().map(|(_, b)| d2 < *b).unwrap_or(true) {
            best = Some((cand, d2));
        }
    }
    best.expect("no candidate found")
}

const TWO53: f64 = 9_007_199_254_740_992.0; // 2^53, exactly representable
const TWO53_I: i128 = 9_007_199_254_740_992;

/// CASE A - the band the crate already documents: contains accepts a point
/// within 1e-9 of the lattice. Disclosed in README and rustdoc.
#[test]
fn case_a_documented_tolerance_band_is_a_false_accept() {
    let p = [1.0 + 5e-10, 2.0, 3.0, 4.0];
    let crate_says = Lattice::D(4).contains(&p);
    let exact = exact_rationals(
        Lattice::D(4),
        &[(2_000_000_001, 2_000_000_000), (2, 1), (3, 1), (4, 1)],
    );
    println!("CASE A [measured] D(4).contains([1+5e-10, 2, 3, 4]) = {}", crate_says);
    println!("CASE A [measured] exact rational membership = {}", exact);
    assert!(crate_says, "crate must accept (the band is disclosed)");
    assert!(!exact, "exact arithmetic must reject");
}

/// CASE B - D_2 parity. The point (2^53, 1) is exactly representable in f64,
/// but the f64 running sum loses the +1, so the parity test sees an EVEN sum.
#[test]
fn case_b_d2_parity_loss_is_an_undisclosed_false_accept() {
    let p = [TWO53, 1.0];
    let crate_says = Lattice::D(2).contains(&p);
    let exact = exact_ints(Lattice::D(2), &[TWO53_I, 1]);
    let (near, d2) = nearest_d_exact(&[TWO53_I, 1], 3);
    println!("CASE B [measured] D(2).contains([2^53, 1.0]) = {}", crate_says);
    println!("CASE B [measured] f64 running sum 2^53 + 1 = {:e}", TWO53 + 1.0);
    println!("CASE B [measured] exact integer membership = {}", exact);
    println!("CASE B [measured] exact nearest D2 point = {:?}, exact distance^2 = {}", near, d2);
    assert!(crate_says, "crate accepts the point (false accept present)");
    assert!(!exact, "exact integer parity is odd -> not a D2 point");
    assert_eq!(d2, 1, "the nearest D2 point is 1.0 away, not within 1e-9");
}

/// CASE C - A_2 zero-sum check. The f64 running sum cancels to exactly 0,
/// while the exact integer sum is 1.
#[test]
fn case_c_a2_zero_sum_cancellation_is_an_undisclosed_false_accept() {
    let p = [TWO53, 1.0, -TWO53];
    let crate_says = Lattice::A(2).contains(&p);
    let exact = exact_ints(Lattice::A(2), &[TWO53_I, 1, -TWO53_I]);
    let (near, d2) = nearest_a_exact(&[TWO53_I, 1, -TWO53_I], 3);
    println!("CASE C [measured] A(2).contains([2^53, 1, -2^53]) = {}", crate_says);
    println!("CASE C [measured] exact integer membership = {}", exact);
    println!("CASE C [measured] exact nearest A2 point = {:?}, exact distance^2 = {}", near, d2);
    assert!(crate_says, "crate accepts the point (false accept present)");
    assert!(!exact, "exact integer sum is 1 -> not an A2 point");
    assert_eq!(d2, 1, "the nearest A2 point is 1.0 away, not within 1e-9");
}

/// CASE D - E_8 inherits the D_8 parity loss through Lattice::contains.
#[test]
fn case_d_e8_inherits_the_parity_loss() {
    let p = [TWO53, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0];
    let crate_says = Lattice::E8.contains(&p);
    let exact = exact_ints(Lattice::E8, &[TWO53_I, 1, 0, 0, 0, 0, 0, 0]);
    println!("CASE D [measured] E8.contains([2^53, 1, 0...0]) = {}", crate_says);
    println!("CASE D [measured] exact integer membership = {}", exact);
    assert!(crate_says, "crate accepts the point (false accept present)");
    assert!(!exact, "exact integer parity is odd -> not an E8 point");
}

/// CASE E - the false accept reaches the CERTIFICATE path: quantize returns
/// a point that is not in the lattice, and verify accepts the certificate.
#[test]
fn case_e_false_certificate_via_quantize_and_verify() {
    let q = [TWO53, 1.0];
    let cert = quantize(Lattice::D(2), &q);
    let verifies = cert.verify(&q);
    let point_ints: Vec<i128> = cert.point.iter().map(|v| *v as i128).collect();
    let point_exact = exact_ints(Lattice::D(2), &point_ints);
    let (near, d2) = nearest_d_exact(&[TWO53_I, 1], 3);
    println!("CASE E [measured] quantize(D(2), [2^53, 1.0]).point = {:?}", cert.point);
    println!("CASE E [measured] certificate dist2 = {}", cert.dist2);
    println!("CASE E [measured] certificate.verify(query) = {}", verifies);
    println!("CASE E [measured] exact membership of certified point = {}", point_exact);
    println!("CASE E [measured] true nearest D2 point = {:?}, exact distance^2 = {}", near, d2);
    assert!(verifies, "the certificate verifies");
    assert!(!point_exact, "the certified point is NOT in D2");
    assert_eq!(cert.dist2, 0.0, "the certificate claims distance 0");
    assert_eq!(d2, 1, "the true nearest lattice point is 1.0 away");
}

/// CASE F - control: the crate own exact API gets the same points right,
/// which localises the defect to the f64 path, not to the lattice model.
#[test]
fn case_f_exact_api_agrees_with_the_oracle() {
    assert!(!Lattice::D(2).contains_exact(&[TWO53_I, 1]));
    assert!(!Lattice::A(2).contains_exact(&[TWO53_I, 1, -TWO53_I]));
    assert!(!Lattice::E8.contains_exact(&[TWO53_I, 1, 0, 0, 0, 0, 0, 0]));
    println!("CASE F [measured] contains_exact rejects all three points (exact API is sound)");
}

/// CASE G - dimension amplification: the f64 running sum only needs to
/// exceed 2^53, so many MODERATE coordinates trigger the same loss without
/// any single coordinate being large.
#[test]
fn case_g_dimension_amplified_sum_loss() {
    // 20000 coordinates of 1.0e12 (each well below 2^53) plus one odd
    // coordinate: the exact sum is odd, the f64 running sum rounds to even.
    let n = 20_000usize;
    let mut p: Vec<f64> = vec![1.0e12; n];
    p[n - 1] = 1.0e12 + 1.0;
    let crate_says = Lattice::D(n).contains(&p);
    let exact_int_sum: i128 = (0..n).map(|i| 1_000_000_000_000i128 + if i == n - 1 { 1 } else { 0 }).sum();
    let exact = exact_int_sum.rem_euclid(2) == 0;
    let f64_sum: f64 = p.iter().sum();
    println!("CASE G [measured] D({}).contains(20001 coords around 1e12) = {}", n, crate_says);
    println!("CASE G [measured] exact integer sum = {} (parity {})", exact_int_sum, exact_int_sum.rem_euclid(2));
    println!("CASE G [measured] f64 running sum = {:e}", f64_sum);
    assert!(crate_says, "crate accepts the point (false accept present)");
    assert!(!exact, "exact integer parity is odd -> not a D_n point");
}
