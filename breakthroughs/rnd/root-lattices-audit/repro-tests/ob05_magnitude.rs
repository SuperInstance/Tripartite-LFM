//! ob-05 magnitude study: how far from "obvious nonsense" is the false
//! accept? Standalone, outside the crate tree.
//!
//! Labels: [measured] printed here; [inferred] reasoned from a measured value.

use root_lattices::{quantize, Lattice};

/// Exact integer membership (i128 only).
fn exact_ints(lat: Lattice, x: &[i128]) -> bool {
    match lat {
        Lattice::A(_) => x.iter().sum::<i128>() == 0,
        Lattice::D(_) | Lattice::E8 => x.iter().sum::<i128>().rem_euclid(2) == 0,
    }
}

/// Exact nearest D_n point and exact squared distance (windowed brute force).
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
    best.expect("no candidate")
}

/// Realistic-magnitude case: dimension 4, coordinates around 2.3e15. Every
/// coordinate is an exactly representable integer and the point is 1.0 away
/// from the lattice - the parity bit is lost because the f64 RUNNING SUM
/// crosses 2^53, not because any coordinate is huge.
#[test]
fn magnitude_d4_two_point_three_e15() {
    let base: i128 = 2_300_000_000_000_000;
    let ints = vec![base, base, base, base + 1];
    let f: Vec<f64> = ints.iter().map(|v| *v as f64).collect();
    let crate_says = Lattice::D(4).contains(&f);
    let exact = exact_ints(Lattice::D(4), &ints);
    let (near, d2) = nearest_d_exact(&ints, 2);
    println!("M-D4 [measured] D(4).contains([2.3e15, 2.3e15, 2.3e15, 2.3e15+1]) = {}", crate_says);
    println!("M-D4 [measured] exact integer membership = {} (sum {})", exact, ints.iter().sum::<i128>());
    println!("M-D4 [measured] exact nearest D4 point = {:?}, exact distance^2 = {}", near, d2);
    println!("M-D4 [measured] f64 running sum = {:e}", f.iter().sum::<f64>());
    assert!(crate_says);
    assert!(!exact);
    assert_eq!(d2, 1);
}

/// The certificate path at the same realistic magnitude: quantize returns a
/// point that is NOT in D4, and verify() accepts the certificate.
#[test]
fn magnitude_d4_false_certificate() {
    let base: i128 = 2_300_000_000_000_000;
    let ints = vec![base, base, base, base + 1];
    let f: Vec<f64> = ints.iter().map(|v| *v as f64).collect();
    let cert = quantize(Lattice::D(4), &f);
    let verifies = cert.verify(&f);
    let point_ints: Vec<i128> = cert.point.iter().map(|v| *v as i128).collect();
    let point_exact = exact_ints(Lattice::D(4), &point_ints);
    let (near, d2) = nearest_d_exact(&ints, 2);
    println!("M-CERT [measured] quantize(D(4), q).point = {:?}", cert.point);
    println!("M-CERT [measured] cert.dist2 = {}", cert.dist2);
    println!("M-CERT [measured] cert.verify(q) = {}", verifies);
    println!("M-CERT [measured] exact membership of certified point = {}", point_exact);
    println!("M-CERT [measured] true nearest D4 point = {:?}, exact distance^2 = {}", near, d2);
    assert!(verifies);
    assert!(!point_exact);
    assert_eq!(cert.dist2, 0.0);
}

/// Control: below the 2^53 sum threshold the f64 path and exact arithmetic
/// agree on every parity case, so the defect is a magnitude threshold, not a
/// systematic parity error.
#[test]
fn magnitude_below_threshold_agrees() {
    let mut checked = 0u32;
    for &m in &[1_000_000_000_000i128, 999_999_999_999i128, 4_000_000_000_000i128] {
        for &odd in &[0i128, 1] {
            let ints = vec![m, m + odd];
            let f: Vec<f64> = ints.iter().map(|v| *v as f64).collect();
            assert_eq!(
                Lattice::D(2).contains(&f),
                exact_ints(Lattice::D(2), &ints),
                "D2 point {:?}",
                ints
            );
            checked += 1;
        }
    }
    println!("M-CTRL [measured] {} parity cases below the 2^53 sum threshold: f64 and exact agree", checked);
}
