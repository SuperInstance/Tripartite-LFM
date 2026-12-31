//! ob-05 reachability study: at what coordinate magnitude does the
//! defect become reachable? Standalone, outside the crate tree.
//!
//! Labels: [measured] printed here; [inferred] reasoned from a measured value.

use root_lattices::{quantize, Lattice};

fn exact_ints(lat: Lattice, x: &[i128]) -> bool {
    match lat {
        Lattice::A(_) => x.iter().sum::<i128>() == 0,
        Lattice::D(_) | Lattice::E8 => x.iter().sum::<i128>().rem_euclid(2) == 0,
    }
}

/// EIGHT coordinates around 1.2e15 - an entirely ordinary f64 magnitude -
/// whose exact sum is odd. The f64 running sum crosses 2^53 and loses the
/// low bit, so E8's D8 branch sees an even sum.
#[test]
fn e8_eight_ordinary_magnitude_coordinates() {
    let base: i128 = 1_200_000_000_000_000;
    let mut ints = vec![base; 8];
    ints[7] = base + 1;
    let f: Vec<f64> = ints.iter().map(|v| *v as f64).collect();
    let crate_says = Lattice::E8.contains(&f);
    let exact = exact_ints(Lattice::E8, &ints);
    let f64_sum: f64 = f.iter().sum();
    println!("E8-ORD [measured] 8 coords of 1.2e15 (one +1), exact sum = {}", ints.iter().sum::<i128>());
    println!("E8-ORD [measured] f64 running sum = {:e}", f64_sum);
    println!("E8-ORD [measured] E8.contains = {}", crate_says);
    println!("E8-ORD [measured] exact membership = {}", exact);
    assert!(crate_says, "false accept present at ordinary magnitudes");
    assert!(!exact);
}

/// The A_n nearest-point procedure is affected too: its zero-sum correction
/// also runs through an f64 running sum.
#[test]
fn a2_false_certificate_via_quantize() {
    let q = vec![9_007_199_254_740_992.0_f64, 1.0, -9_007_199_254_740_992.0];
    let cert = quantize(Lattice::A(2), &q);
    let verifies = cert.verify(&q);
    let point_ints: Vec<i128> = cert.point.iter().map(|v| *v as i128).collect();
    let point_exact = exact_ints(Lattice::A(2), &point_ints);
    println!("A2-CERT [measured] quantize(A(2), q).point = {:?}", cert.point);
    println!("A2-CERT [measured] cert.dist2 = {}", cert.dist2);
    println!("A2-CERT [measured] cert.verify(q) = {}", verifies);
    println!("A2-CERT [measured] exact membership of certified point = {}", point_exact);
    println!("A2-CERT [measured] exact sum of certified point = {}", point_ints.iter().sum::<i128>());
    assert!(verifies);
    assert!(!point_exact, "the certified point is NOT in A2");
}

/// Boundary: the smallest m for which (m as f64) + 1.0 == m as f64, found by
/// binary search over [2^52, 2^53]. f64 spacing at 2^52 is 1 (so m+1 is
/// representable) and at 2^53 it is 2 (so m+1 rounds back to m).
#[test]
fn boundary_d2() {
    let mut lo: i128 = 1;
    let mut hi: i128 = 9_007_199_254_740_992;
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        if (mid as f64) + 1.0 == mid as f64 {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    println!("BOUNDARY [measured] smallest m with (m as f64) + 1.0 == (m as f64) = {}", lo);
    println!("BOUNDARY [measured] 2^53 = {}", 9_007_199_254_740_992i128);
    assert_eq!(lo, 9_007_199_254_740_992, "measured boundary is 2^53");
    // One below the boundary the f64 path still agrees with exact arithmetic.
    let m = 9_007_199_254_740_991i128;
    let ints = vec![m, 1];
    let f: Vec<f64> = ints.iter().map(|v| *v as f64).collect();
    println!(
        "BOUNDARY [measured] D(2).contains([2^53-1, 1.0]) = {}, exact = {}",
        Lattice::D(2).contains(&f),
        exact_ints(Lattice::D(2), &ints)
    );
    assert_eq!(
        Lattice::D(2).contains(&f),
        exact_ints(Lattice::D(2), &ints)
    );
}
