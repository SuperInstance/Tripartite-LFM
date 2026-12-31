//! Exact integer linear algebra: Smith and Hermite normal forms,
//! integer kernel, Bareiss determinant, Diophantine solving.
//!
//! Float linear algebra answers "approximately". Integer questions
//! — is this system solvable *in integers*, what is the torsion in
//! this homology, what is the exact kernel lattice — are not
//! approximate questions, and rounding a float answer is how wrong
//! torsion gets published. The scouting report (SuperInstance,
//! 2026-12-27) found the Rust cupboard nearly bare: `neco-linear-
//! exact` at 437 downloads, Smith normal form surfacing only inside
//! a symbolic CAS. This crate is the missing layer, and it unlocks
//! exact ℤ-cohomology for sheaf/Hodge work: torsion is invisible
//! over ℝ and decisive over ℤ.
//!
//! Everything is exact `i128` arithmetic, zero dependencies:
//!
//! * [`smith_normal_form`]: `U·A·V = S`, `U`,`V` unimodular,
//!   `S` diagonal with `s₁ | s₂ | … | sᵣ` (invariant factors);
//! * [`hermite_normal_form`]: `U·A = H`, row-style HNF;
//! * [`integer_kernel`]: a ℤ-basis for `{x ∈ ℤⁿ : Ax = 0}`;
//! * [`solve_integer`]: one integer solution of `Ax = b`, or a
//!   proof-by-normal-form that none exists;
//! * [`determinant_bareiss`]: fraction-free determinant;
//! * [`cokernel`]: free rank + torsion invariant factors of
//!   `ℤᵐ / Aℤⁿ` — homology of a presented group, exactly.
//!
//! # Example
//!
//! ```
//! use exact_int_linalg::{cokernel, integer_kernel, matmul, smith_normal_form};
//!
//! // Presentation matrix of Z/2 (e.g. H_1 of RP^2 from a cell complex).
//! let a = vec![vec![2]];
//! let c = cokernel(&a);
//! assert_eq!(c.free_rank, 0);
//! assert_eq!(c.torsion, vec![2]);
//!
//! let a = vec![vec![2, 4], vec![6, 8]];
//! let snf = smith_normal_form(&a);
//! assert_eq!(snf.diagonal, vec![2, 4]); // 2 | 4
//! assert_eq!(matmul(&matmul(&snf.u, &a), &snf.v), snf.s);
//!
//! // Kernel of [2 4; 6 8] is trivial; kernel of [1 2] is span{(−2,1)}.
//! assert!(integer_kernel(&a).is_empty());
//! let k = integer_kernel(&vec![vec![1, 2]]);
//! assert_eq!(k.len(), 1);
//! assert_eq!(k[0][0] + 2 * k[0][1], 0);
//! ```
#![doc = include_str!("../README.md")]
#![forbid(unsafe_code)]

/// Dense integer matrix, row-major. Entries are `i128`; algorithms
/// are exact and panic on overflow rather than wrapping (inputs
/// with huge entries need a bignum backend — see limitations).
pub type Matrix = Vec<Vec<i128>>;

fn dims(a: &Matrix) -> (usize, usize) {
    let m = a.len();
    let n = if m == 0 { 0 } else { a[0].len() };
    assert!(a.iter().all(|r| r.len() == n), "ragged matrix");
    (m, n)
}

pub fn identity(n: usize) -> Matrix {
    (0..n)
        .map(|i| (0..n).map(|j| if i == j { 1 } else { 0 }).collect())
        .collect()
}

pub fn matmul(a: &Matrix, b: &Matrix) -> Matrix {
    let (m, k) = dims(a);
    let (k2, n) = dims(b);
    assert_eq!(k, k2, "matmul dimension mismatch");
    let mut c = vec![vec![0i128; n]; m];
    for i in 0..m {
        for t in 0..k {
            if a[i][t] != 0 {
                for j in 0..n {
                    c[i][j] = c[i][j]
                        .checked_add(
                            a[i][t]
                                .checked_mul(b[t][j])
                                .expect("i128 overflow in matmul"),
                        )
                        .expect("i128 overflow in matmul");
                }
            }
        }
    }
    c
}

pub fn matvec(a: &Matrix, x: &[i128]) -> Vec<i128> {
    let (_, n) = dims(a);
    assert_eq!(n, x.len());
    a.iter()
        .map(|row| row.iter().zip(x).map(|(a, b)| a * b).sum())
        .collect()
}

fn swap_rows(a: &mut Matrix, i: usize, j: usize) {
    a.swap(i, j);
}
fn swap_cols(a: &mut Matrix, i: usize, j: usize) {
    for row in a.iter_mut() {
        row.swap(i, j);
    }
}
/// row_i += q * row_t
fn add_row_multiple(a: &mut Matrix, i: usize, t: usize, q: i128) {
    if q == 0 {
        return;
    }
    let (lo, hi) = if i < t { (i, t) } else { (t, i) };
    let (first, second) = a.split_at_mut(hi);
    let (row_i, row_t) = if i < t {
        (&mut first[lo], &second[0])
    } else {
        (&mut second[0], &first[lo])
    };
    for (x, y) in row_i.iter_mut().zip(row_t.iter()) {
        *x = x
            .checked_add(q.checked_mul(*y).expect("i128 overflow"))
            .expect("i128 overflow");
    }
}
/// col_j += q * col_t
fn add_col_multiple(a: &mut Matrix, j: usize, t: usize, q: i128) {
    if q == 0 {
        return;
    }
    for row in a.iter_mut() {
        row[j] = row[j]
            .checked_add(q.checked_mul(row[t]).expect("i128 overflow"))
            .expect("i128 overflow");
    }
}
fn negate_row(a: &mut Matrix, i: usize) {
    for x in a[i].iter_mut() {
        *x = -*x;
    }
}

/// Result of [`smith_normal_form`]: `u · a · v = s`.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct SmithNormalForm {
    pub s: Matrix,
    pub u: Matrix,
    pub v: Matrix,
    /// Nonzero diagonal entries `s₁ | s₂ | … | sᵣ`, all positive.
    pub diagonal: Vec<i128>,
    pub rank: usize,
}

/// Smith normal form over ℤ. Classical algorithm: at each pivot,
/// Euclidean reduction of its row/column (each remainder swap
/// strictly shrinks |pivot|), then a divisibility step — if the
/// pivot fails to divide some submatrix entry, that row is added
/// to the pivot row and reduction resumes, forcing the pivot down
/// to a gcd. Termination is by descent on |pivot|.
pub fn smith_normal_form(a: &Matrix) -> SmithNormalForm {
    let (m, n) = dims(a);
    let mut s = a.clone();
    let mut u = identity(m);
    let mut v = identity(n);
    let steps = m.min(n);
    for t in 0..steps {
        // Find a nonzero entry in the remaining submatrix.
        let mut found = None;
        'search: for i in t..m {
            for j in t..n {
                if s[i][j] != 0 {
                    found = Some((i, j));
                    break 'search;
                }
            }
        }
        let Some((fi, fj)) = found else { break };
        if fi != t {
            swap_rows(&mut s, fi, t);
            swap_rows(&mut u, fi, t);
        }
        if fj != t {
            swap_cols(&mut s, fj, t);
            swap_cols(&mut v, fj, t);
        }

        for _guard in 0..100_000 {
            // Reduce column t and row t to the pivot alone.
            loop {
                let mut progress = false;
                for i in (t + 1)..m {
                    if s[i][t] != 0 {
                        let q = s[i][t].div_euclid(s[t][t]);
                        add_row_multiple(&mut s, i, t, -q);
                        add_row_multiple(&mut u, i, t, -q);
                        if s[i][t] != 0 {
                            swap_rows(&mut s, i, t);
                            swap_rows(&mut u, i, t);
                        }
                        progress = true;
                    }
                }
                for j in (t + 1)..n {
                    if s[t][j] != 0 {
                        let q = s[t][j].div_euclid(s[t][t]);
                        add_col_multiple(&mut s, j, t, -q);
                        add_col_multiple(&mut v, j, t, -q);
                        if s[t][j] != 0 {
                            swap_cols(&mut s, j, t);
                            swap_cols(&mut v, j, t);
                        }
                        progress = true;
                    }
                }
                let col_clean = (t + 1..m).all(|i| s[i][t] == 0);
                let row_clean = (t + 1..n).all(|j| s[t][j] == 0);
                if col_clean && row_clean {
                    break;
                }
                assert!(progress, "SNF reduction stalled");
            }
            // Divisibility: pivot must divide the whole submatrix.
            let pivot = s[t][t];
            let mut bad = None;
            'scan: for i in (t + 1)..m {
                for j in (t + 1)..n {
                    if s[i][j] % pivot != 0 {
                        bad = Some(i);
                        break 'scan;
                    }
                }
            }
            match bad {
                None => break,
                Some(i) => {
                    // Add offending row to pivot row; reduction
                    // will now shrink the pivot to a proper gcd.
                    add_row_multiple(&mut s, t, i, 1);
                    add_row_multiple(&mut u, t, i, 1);
                }
            }
        }
        if s[t][t] < 0 {
            negate_row(&mut s, t);
            negate_row(&mut u, t);
        }
    }
    let diagonal: Vec<i128> = (0..steps).map(|i| s[i][i]).filter(|&x| x != 0).collect();
    let rank = diagonal.len();
    SmithNormalForm {
        s,
        u,
        v,
        diagonal,
        rank,
    }
}

/// Result of [`hermite_normal_form`]: `u · a = h`, `u` unimodular.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct HermiteNormalForm {
    pub h: Matrix,
    pub u: Matrix,
    /// Pivot column of each nonzero row.
    pub pivot_cols: Vec<usize>,
}

/// Row-style Hermite normal form: echelon form with positive
/// pivots and entries above each pivot reduced into `[0, pivot)`.
/// The HNF of a lattice basis is unique — two bases generate the
/// same lattice iff their HNFs agree, which is the decision
/// procedure lattice questions usually want.
pub fn hermite_normal_form(a: &Matrix) -> HermiteNormalForm {
    let (m, n) = dims(a);
    let mut h = a.clone();
    let mut u = identity(m);
    let mut pivot_cols = Vec::new();
    let mut r = 0usize;
    for c in 0..n {
        if r >= m {
            break;
        }
        // Euclidean reduction of column c in rows r..m.
        loop {
            // Move smallest nonzero |entry| to row r.
            let mut best: Option<usize> = None;
            for i in r..m {
                if h[i][c] != 0 && best.map_or(true, |b| h[i][c].abs() < h[b][c].abs()) {
                    best = Some(i);
                }
            }
            let Some(bi) = best else { break };
            if bi != r {
                swap_rows(&mut h, bi, r);
                swap_rows(&mut u, bi, r);
            }
            let mut any = false;
            for i in (r + 1)..m {
                if h[i][c] != 0 {
                    let q = h[i][c].div_euclid(h[r][c]);
                    add_row_multiple(&mut h, i, r, -q);
                    add_row_multiple(&mut u, i, r, -q);
                    if h[i][c] != 0 {
                        any = true;
                    }
                }
            }
            if !any {
                break;
            }
        }
        if h[r][c] != 0 {
            if h[r][c] < 0 {
                negate_row(&mut h, r);
                negate_row(&mut u, r);
            }
            pivot_cols.push(c);
            r += 1;
        }
    }
    // Reduce entries above pivots into [0, pivot).
    for (i, &c) in pivot_cols.iter().enumerate() {
        for k in 0..i {
            if h[k][c] != 0 {
                let q = h[k][c].div_euclid(h[i][c]);
                add_row_multiple(&mut h, k, i, -q);
                add_row_multiple(&mut u, k, i, -q);
            }
        }
    }
    HermiteNormalForm { h, u, pivot_cols }
}

/// Rank over ℚ (= over ℤ), exactly, via Smith normal form.
pub fn rank(a: &Matrix) -> usize {
    smith_normal_form(a).rank
}

/// A ℤ-basis for the integer kernel `{x ∈ ℤⁿ : A x = 0}`.
/// From `U A V = S`: `A x = 0 ⟺ S (V⁻¹x) = 0`, so free coordinates
/// are those past the rank, and the basis is the corresponding
/// columns of `V`. Basis vectors are primitive (extendable to a
/// basis of ℤⁿ) because `V` is unimodular.
pub fn integer_kernel(a: &Matrix) -> Vec<Vec<i128>> {
    let (_, n) = dims(a);
    let snf = smith_normal_form(a);
    (snf.rank..n)
        .map(|j| (0..n).map(|i| snf.v[i][j]).collect())
        .collect()
}

/// One integer solution of `A x = b`, or `None` if none exists —
/// decided exactly: with `c = U b`, solvability is `sᵢ | cᵢ` for
/// `i ≤ rank` and `cᵢ = 0` beyond. Free variables are set to 0;
/// add kernel basis vectors for the general solution.
pub fn solve_integer(a: &Matrix, b: &[i128]) -> Option<Vec<i128>> {
    let (m, n) = dims(a);
    assert_eq!(b.len(), m);
    let snf = smith_normal_form(a);
    let c = matvec(&snf.u, b);
    let mut y = vec![0i128; n];
    for i in 0..m {
        if i < snf.rank {
            let s = snf.s[i][i];
            if c[i] % s != 0 {
                return None;
            }
            y[i] = c[i] / s;
        } else if c[i] != 0 {
            return None;
        }
    }
    Some(matvec(&snf.v, &y))
}

/// Structure of the cokernel `ℤᵐ / A ℤⁿ` (finitely generated
/// abelian group): `ℤ^free_rank ⊕ ⊕ ℤ/torsionᵢ`.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Cokernel {
    pub free_rank: usize,
    /// Invariant factors > 1, each dividing the next.
    pub torsion: Vec<i128>,
}

/// Cokernel structure via Smith normal form. For a boundary matrix
/// in a chain complex this is the homology: free rank = Betti
/// number contribution, torsion = the part float methods erase.
pub fn cokernel(a: &Matrix) -> Cokernel {
    let (m, _) = dims(a);
    let snf = smith_normal_form(a);
    Cokernel {
        free_rank: m - snf.rank,
        torsion: snf.diagonal.iter().copied().filter(|&d| d > 1).collect(),
    }
}

/// Determinant by the Bareiss fraction-free algorithm: exact
/// division at every step keeps intermediates bounded by minors
/// of the input (Hadamard), instead of the exponential blow-up of
/// naive fraction-free elimination.
pub fn determinant_bareiss(a: &Matrix) -> i128 {
    let (m, n) = dims(a);
    assert_eq!(m, n, "determinant needs a square matrix");
    if n == 0 {
        return 1;
    }
    let mut mtx = a.clone();
    let mut sign = 1i128;
    let mut prev = 1i128;
    for k in 0..n - 1 {
        if mtx[k][k] == 0 {
            // Find a row swap to rescue the pivot.
            let swap = (k + 1..n).find(|&i| mtx[i][k] != 0);
            match swap {
                Some(i) => {
                    swap_rows(&mut mtx, i, k);
                    sign = -sign;
                }
                None => return 0,
            }
        }
        for i in (k + 1)..n {
            for j in (k + 1)..n {
                mtx[i][j] = (mtx[i][j] * mtx[k][k] - mtx[i][k] * mtx[k][j]) / prev;
            }
        }
        prev = mtx[k][k];
        for i in (k + 1)..n {
            mtx[i][k] = 0;
        }
    }
    sign * mtx[n - 1][n - 1]
}

/// Is `a` unimodular (integer matrix with determinant ±1, i.e.
/// invertible over ℤ)? The transformation matrices in SNF/HNF
/// must be; tests assert it.
pub fn is_unimodular(a: &Matrix) -> bool {
    let (m, n) = dims(a);
    m == n && determinant_bareiss(a).abs() == 1
}
