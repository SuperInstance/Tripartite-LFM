//! LLL lattice reduction with checkable certificates.
//!
//! LLL (Lenstra–Lenstra–Lovász 1982) is the workhorse of lattice cryptanalysis
//! and integer-relation finding, but the maintained Rust options are stale
//! (`lll-rs` last released 2020) and none return a *receipt*: downstream code
//! must trust that the output basis really spans the same lattice and really
//! is reduced. This crate returns the unimodular transform `U` (exact
//! integers, `U * B_in = B_out`, `det U = ±1`) plus measured quality
//! (Hermite factor, orthogonality defect), and ships an independent
//! [`verify`] that re-checks size-reduction and the Lovász condition from
//! scratch. If reduction silently degraded, the certificate says so.
//!
//! # Honesty about arithmetic
//! Gram–Schmidt coefficients are computed in `f64` (standard practice;
//! exact rational GS overflows quickly). The transform and basis entries are
//! exact `i128` integers, so lattice identity is proven exactly; only the
//! *reducedness* check is floating-point, with tolerances stated in
//! [`verify`]. For cryptographic-size bases (hundreds of dimensions, huge
//! entries) use fplll; this crate targets small/medium exact work: integer
//! relations, knapsack-size cryptanalysis demos, teaching, agent tooling.

/// Row-major integer matrix.
pub type Matrix = Vec<Vec<i128>>;

#[derive(Clone, Debug)]
pub struct LllCertificate {
    /// Reduced basis (rows).
    pub basis: Matrix,
    /// Unimodular transform with U * B_in = basis.
    pub transform: Matrix,
    /// delta used for the Lovász condition.
    pub delta: f64,
    /// ||b_0|| / det(L)^{1/n}; LLL guarantees <= ((4/3)^{(n-1)/2})^{1/n}... see README.
    pub hermite_factor: f64,
    /// Product ||b_i|| / det(L); 1.0 iff orthogonal.
    pub orthogonality_defect: f64,
    pub swaps: usize,
}

fn gram_schmidt(b: &Matrix) -> (Vec<Vec<f64>>, Vec<Vec<f64>>) {
    let n = b.len();
    let bf: Vec<Vec<f64>> = b.iter().map(|r| r.iter().map(|&v| v as f64).collect()).collect();
    let mut mu = vec![vec![0.0; n]; n];
    let mut bs: Vec<Vec<f64>> = Vec::with_capacity(n);
    for i in 0..n {
        let mut v = bf[i].clone();
        for j in 0..i {
            let denom: f64 = bs[j].iter().map(|x| x * x).sum();
            mu[i][j] = if denom == 0.0 {
                0.0
            } else {
                bf[i].iter().zip(&bs[j]).map(|(a, c)| a * c).sum::<f64>() / denom
            };
            for k in 0..v.len() {
                v[k] -= mu[i][j] * bs[j][k];
            }
        }
        bs.push(v);
    }
    (mu, bs)
}

fn det_abs(b: &Matrix) -> f64 {
    // Via Gram determinant of GS vectors: det(L) = prod ||b*_i||.
    let (_, bs) = gram_schmidt(b);
    bs.iter().map(|v| v.iter().map(|x| x * x).sum::<f64>().sqrt()).product()
}

/// LLL-reduce a basis (rows, linearly independent). delta in (1/4, 1], typical 3/4 or 0.99.
pub fn lll(basis_in: &Matrix, delta: f64) -> LllCertificate {
    assert!((0.25..=1.0).contains(&delta), "delta must be in (1/4, 1]");
    let n = basis_in.len();
    let mut b = basis_in.clone();
    let mut u: Matrix = (0..n)
        .map(|i| (0..n).map(|j| if i == j { 1 } else { 0 }).collect())
        .collect();
    let mut swaps = 0usize;
    let mut k = 1usize;
    while k < n {
        // Size-reduce b_k against b_{k-1}..b_0.
        for j in (0..k).rev() {
            let (mu, _) = gram_schmidt(&b);
            let q = mu[k][j].round() as i128;
            if q != 0 {
                for c in 0..b[k].len() {
                    b[k][c] -= q * b[j][c];
                }
                for c in 0..n {
                    u[k][c] -= q * u[j][c];
                }
            }
        }
        let (mu, bs) = gram_schmidt(&b);
        let bk: f64 = bs[k].iter().map(|x| x * x).sum();
        let bk1: f64 = bs[k - 1].iter().map(|x| x * x).sum();
        if bk >= (delta - mu[k][k - 1] * mu[k][k - 1]) * bk1 {
            k += 1;
        } else {
            b.swap(k, k - 1);
            u.swap(k, k - 1);
            swaps += 1;
            k = k.saturating_sub(1).max(1);
        }
    }
    let det = det_abs(&b);
    let b0norm = b[0].iter().map(|&v| (v as f64) * (v as f64)).sum::<f64>().sqrt();
    let prod_norms: f64 = b
        .iter()
        .map(|r| r.iter().map(|&v| (v as f64) * (v as f64)).sum::<f64>().sqrt())
        .product();
    LllCertificate {
        hermite_factor: b0norm / det.powf(1.0 / n as f64),
        orthogonality_defect: prod_norms / det,
        basis: b,
        transform: u,
        delta,
        swaps,
    }
}

/// Independent verification: exact lattice identity + reducedness within tol.
/// Returns Err(reason) naming the first failed check — a checker that only
/// says "false" is not a certificate.
pub fn verify(basis_in: &Matrix, cert: &LllCertificate) -> Result<(), String> {
    let n = basis_in.len();
    if cert.basis.len() != n || cert.transform.len() != n {
        return Err("dimension mismatch".into());
    }
    // Exact: U * B_in == B_out.
    for i in 0..n {
        for c in 0..basis_in[0].len() {
            let s: i128 = (0..n).map(|j| cert.transform[i][j] * basis_in[j][c]).sum();
            if s != cert.basis[i][c] {
                return Err(format!("transform mismatch at ({i},{c}): {s} != {}", cert.basis[i][c]));
            }
        }
    }
    // Exact: det U = ±1 (Bareiss fraction-free elimination).
    if bareiss_det(&cert.transform).abs() != 1 {
        return Err("transform not unimodular".into());
    }
    // Reducedness (float, tol 1e-6 relative).
    let (mu, bs) = gram_schmidt(&cert.basis);
    for i in 0..n {
        for j in 0..i {
            if mu[i][j].abs() > 0.5 + 1e-6 {
                return Err(format!("not size-reduced: mu[{i}][{j}]={}", mu[i][j]));
            }
        }
    }
    for i in 1..n {
        let bk: f64 = bs[i].iter().map(|x| x * x).sum();
        let bk1: f64 = bs[i - 1].iter().map(|x| x * x).sum();
        if bk < (cert.delta - mu[i][i - 1] * mu[i][i - 1]) * bk1 * (1.0 - 1e-6) {
            return Err(format!("Lovasz fails at {i}"));
        }
    }
    Ok(())
}

/// Exact integer determinant (Bareiss algorithm).
pub fn bareiss_det(m: &Matrix) -> i128 {
    let n = m.len();
    if n == 0 {
        return 1;
    }
    let mut a = m.clone();
    let mut sign = 1i128;
    let mut prev = 1i128;
    for k in 0..n - 1 {
        if a[k][k] == 0 {
            match (k + 1..n).find(|&i| a[i][k] != 0) {
                Some(i) => {
                    a.swap(i, k);
                    sign = -sign;
                }
                None => return 0,
            }
        }
        for i in (k + 1)..n {
            for j in (k + 1)..n {
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) / prev;
            }
        }
        prev = a[k][k];
        for i in (k + 1)..n {
            a[i][k] = 0;
        }
    }
    sign * a[n - 1][n - 1]
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn classic_example() {
        // Standard textbook basis; shortest vector should emerge.
        let b = vec![vec![1, 1, 1], vec![-1, 0, 2], vec![3, 5, 6]];
        let c = lll(&b, 0.75);
        verify(&b, &c).unwrap();
        let n0: i128 = c.basis[0].iter().map(|v| v * v).sum();
        assert!(n0 <= 6, "b0 norm^2 = {n0}");
    }
    #[test]
    fn knapsack_style() {
        // Basis with a planted short vector.
        let b = vec![
            vec![1000, 0, 0, 0],
            vec![999, 1, 0, 0],
            vec![998, 0, 1, 0],
            vec![997, 0, 0, 1],
        ];
        let c = lll(&b, 0.99);
        verify(&b, &c).unwrap();
        assert!(c.hermite_factor < 1.2, "hermite {}", c.hermite_factor);
    }
    #[test]
    fn random_bases_verify() {
        let mut s = 0xabcdefu64;
        let mut next = move || {
            s ^= s << 13;
            s ^= s >> 7;
            s ^= s << 17;
            (s % 201) as i128 - 100
        };
        for n in 2..=8 {
            for _ in 0..20 {
                // Diagonally dominant => independent.
                let b: Matrix = (0..n)
                    .map(|i| {
                        (0..n)
                            .map(|j| next() + if i == j { 500 } else { 0 })
                            .collect()
                    })
                    .collect();
                let c = lll(&b, 0.75);
                verify(&b, &c).unwrap();
                assert_eq!(bareiss_det(&b).abs(), bareiss_det(&c.basis).abs());
            }
        }
    }
    #[test]
    fn verify_rejects_tampering() {
        let b = vec![vec![10, 0], vec![9, 1]];
        let mut c = lll(&b, 0.75);
        c.basis[0][0] += 1;
        assert!(verify(&b, &c).is_err());
    }
    #[test]
    fn det_exact() {
        assert_eq!(bareiss_det(&vec![vec![2, 0], vec![0, 3]]), 6);
        assert_eq!(bareiss_det(&vec![vec![1, 2], vec![3, 4]]), -2);
    }
}
