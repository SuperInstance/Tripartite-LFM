//! # coboundary-core — one operator, three Laplacians
//!
//! Graph Laplacian, sheaf Laplacian, and connection Laplacian are usually
//! three implementations. They are one construction with three stalk
//! choices. This crate builds the operator once:
//!
//! ```text
//! δ : C⁰ → C¹        (coboundary: per-edge restriction difference)
//! L = δᵀδ            (the Laplacian, whatever the stalks mean)
//! ```
//!
//! and every familiar object is a reading of it:
//!
//! | reading | formula | narrow crates it absorbs |
//! |---|---|---|
//! | cohomology H⁰ | `ker L` ([`Coboundary::kernel_dim`]) | sheaf-cohomology, lau-sheaf-cohomology |
//! | coherence / disagreement | `‖δx‖² = xᵀLx` ([`Coboundary::energy`]) | sheaf-coherence, sheaf-gossip |
//! | spectrum / gap | eigenvalues of `L` ([`Coboundary::spectrum`]) | sheaf-spectral, lau-sheaf-spectrum, spectral-* |
//! | diffusion | `e^(−tL)` / `x ← x − dt·Lx` ([`Coboundary::heat`], [`Coboundary::diffuse`]) | sheaf-flow, conservation-sheaf-flow |
//!
//! ## The three stalk choices
//!
//! * **Graph** ([`Coboundary::graph`]): every stalk is ℝ, both restriction
//!   maps are `√w`. `(δx)_e = √w (x_v − x_u)`.
//! * **Sheaf** ([`Coboundary::sheaf`]): vertex stalks ℝ^{d_u}, edge stalks
//!   ℝ^{d_e}, arbitrary linear restrictions `F_u, F_v`.
//!   `(δx)_e = F_v x_v − F_u x_u`. Scalar gains `F_u = a, F_v = b` are the
//!   per-edge-gain flow of conservation-sheaf-flow.
//! * **Connection** ([`Coboundary::connection`]): every stalk is ℝ^d,
//!   restrictions are `I` and an orthogonal transport `O_e`.
//!   `(δx)_e = O_e x_v − x_u`; nontrivial holonomy around a cycle makes
//!   `ker L = {0}` — frustration is visible as a positive smallest
//!   eigenvalue where the graph Laplacian has 0.
//!
//! ## Honest costs
//!
//! Zero dependencies. `L` is formed densely and diagonalised with a
//! hand-rolled cyclic Jacobi eigensolver: O(n³) time, O(n²) memory in the
//! total stalk dimension n. Right for n up to a few hundred (the proving
//! ground runs n = 256); wrong tool for sparse graphs with 10⁵ vertices —
//! use a Lanczos/LOBPCG crate there. Diffusion by explicit Euler
//! ([`Coboundary::diffuse`]) is stable only for `dt < 2/λ_max`;
//! [`Coboundary::heat`] is exact via the eigendecomposition.
//!
//! ## Parity anchors (from conservation-core 0.1.0's proving ground)
//!
//! path-256 gap `0.0001505963`, cycle-256 gap `0.0006023626`,
//! K128 gap exactly `128` — reproduced in `tests/parity.rs`.

#![doc = include_str!("../README.md")]
#![forbid(unsafe_code)]
/// One edge of a sheaf: endpoints plus the two restriction maps into the
/// edge stalk. `fu` is `edge_dim × dim(u)` row-major, `fv` likewise.
#[derive(Clone, Debug)]
pub struct SheafEdge {
    pub u: usize,
    pub v: usize,
    pub edge_dim: usize,
    pub fu: Vec<f64>,
    pub fv: Vec<f64>,
}

/// The coboundary operator δ as a dense matrix (rows = edge-stalk
/// coordinates, cols = vertex-stalk coordinates), plus the stalk layout
/// needed to interpret vectors. `L = δᵀδ` is derived, never stored as the
/// primary object: δ is the construction, L is a reading.
#[derive(Clone, Debug)]
pub struct Coboundary {
    rows: usize,
    cols: usize,
    delta: Vec<f64>, // row-major rows × cols
    vertex_offsets: Vec<usize>,
    vertex_dims: Vec<usize>,
}

impl Coboundary {
    // ---------- the three stalk choices ----------

    /// Graph Laplacian stalk choice: scalar stalks, restriction `√w`.
    /// Edges are `(u, v, weight)`; weight must be ≥ 0.
    pub fn graph(n: usize, edges: &[(usize, usize, f64)]) -> Self {
        let sheaf_edges = edges
            .iter()
            .map(|&(u, v, w)| {
                assert!(w >= 0.0, "graph edge weight must be >= 0");
                let s = w.sqrt();
                SheafEdge {
                    u,
                    v,
                    edge_dim: 1,
                    fu: vec![s],
                    fv: vec![s],
                }
            })
            .collect();
        Self::sheaf(&vec![1; n], sheaf_edges)
    }

    /// Sheaf stalk choice: arbitrary vertex-stalk dimensions and linear
    /// restriction maps. This is the general construction; `graph` and
    /// `connection` are specialisations of it.
    pub fn sheaf(vertex_dims: &[usize], edges: Vec<SheafEdge>) -> Self {
        let mut vertex_offsets = Vec::with_capacity(vertex_dims.len());
        let mut cols = 0usize;
        for &d in vertex_dims {
            vertex_offsets.push(cols);
            cols += d;
        }
        let rows: usize = edges.iter().map(|e| e.edge_dim).sum();
        let mut delta = vec![0.0f64; rows * cols];
        let mut row0 = 0usize;
        for e in &edges {
            let (du, dv) = (vertex_dims[e.u], vertex_dims[e.v]);
            assert_eq!(e.fu.len(), e.edge_dim * du, "fu shape");
            assert_eq!(e.fv.len(), e.edge_dim * dv, "fv shape");
            for r in 0..e.edge_dim {
                for c in 0..du {
                    delta[(row0 + r) * cols + vertex_offsets[e.u] + c] -= e.fu[r * du + c];
                }
                for c in 0..dv {
                    delta[(row0 + r) * cols + vertex_offsets[e.v] + c] += e.fv[r * dv + c];
                }
            }
            row0 += e.edge_dim;
        }
        Coboundary {
            rows,
            cols,
            delta,
            vertex_offsets,
            vertex_dims: vertex_dims.to_vec(),
        }
    }

    /// Connection stalk choice: every stalk ℝ^d, transport `O_e`
    /// (`d × d` row-major, assumed orthogonal — not checked) per edge.
    /// `(δx)_e = O_e x_v − x_u`, so `L_uv = −O_e`, `L_uu = deg(u)·I`.
    pub fn connection(n: usize, d: usize, edges: &[(usize, usize, Vec<f64>)]) -> Self {
        let ident: Vec<f64> = (0..d * d)
            .map(|i| if i / d == i % d { 1.0 } else { 0.0 })
            .collect();
        let sheaf_edges = edges
            .iter()
            .map(|(u, v, o)| {
                assert_eq!(o.len(), d * d, "transport shape");
                SheafEdge {
                    u: *u,
                    v: *v,
                    edge_dim: d,
                    fu: ident.clone(),
                    fv: o.clone(),
                }
            })
            .collect();
        Self::sheaf(&vec![d; n], sheaf_edges)
    }

    // ---------- named graphs (scalar stalks) ----------

    pub fn path(n: usize) -> Self {
        Self::graph(
            n,
            &(0..n.saturating_sub(1))
                .map(|i| (i, i + 1, 1.0))
                .collect::<Vec<_>>(),
        )
    }

    pub fn cycle(n: usize) -> Self {
        let mut e: Vec<_> = (0..n.saturating_sub(1)).map(|i| (i, i + 1, 1.0)).collect();
        if n > 2 {
            e.push((n - 1, 0, 1.0));
        }
        Self::graph(n, &e)
    }

    pub fn complete(n: usize) -> Self {
        let mut e = Vec::new();
        for i in 0..n {
            for j in i + 1..n {
                e.push((i, j, 1.0));
            }
        }
        Self::graph(n, &e)
    }

    // ---------- shape ----------

    /// Total vertex-stalk dimension (dimension of C⁰, size of L).
    pub fn dim(&self) -> usize {
        self.cols
    }
    /// Total edge-stalk dimension (dimension of C¹, rows of δ).
    pub fn edge_dim(&self) -> usize {
        self.rows
    }
    pub fn vertex_offset(&self, v: usize) -> usize {
        self.vertex_offsets[v]
    }
    pub fn vertex_dim(&self, v: usize) -> usize {
        self.vertex_dims[v]
    }

    // ---------- readings ----------

    /// δx — the per-edge disagreement, before squaring.
    pub fn apply(&self, x: &[f64]) -> Vec<f64> {
        assert_eq!(x.len(), self.cols);
        (0..self.rows)
            .map(|r| {
                (0..self.cols)
                    .map(|c| self.delta[r * self.cols + c] * x[c])
                    .sum()
            })
            .collect()
    }

    /// Coherence reading: `‖δx‖²`. Zero iff x is a global section
    /// (x ∈ ker L = H⁰).
    pub fn energy(&self, x: &[f64]) -> f64 {
        self.apply(x).iter().map(|v| v * v).sum()
    }

    /// L = δᵀδ, dense row-major `dim × dim`.
    pub fn laplacian(&self) -> Vec<f64> {
        let n = self.cols;
        let mut l = vec![0.0f64; n * n];
        for r in 0..self.rows {
            let row = &self.delta[r * n..(r + 1) * n];
            for i in 0..n {
                if row[i] != 0.0 {
                    for j in 0..n {
                        l[i * n + j] += row[i] * row[j];
                    }
                }
            }
        }
        l
    }

    /// Lx without forming L: δᵀ(δx).
    pub fn apply_laplacian(&self, x: &[f64]) -> Vec<f64> {
        let y = self.apply(x);
        let mut out = vec![0.0f64; self.cols];
        for (row, &yr) in self.delta.chunks_exact(self.cols).zip(y.iter()) {
            for (o, &d) in out.iter_mut().zip(row.iter()) {
                *o += d * yr;
            }
        }
        out
    }

    /// Full eigendecomposition of L: `(eigenvalues ascending, eigenvectors
    /// as columns in a row-major dim×dim matrix)`. Cyclic Jacobi, O(n³).
    pub fn eigendecomposition(&self) -> (Vec<f64>, Vec<f64>) {
        jacobi_eigh(&self.laplacian(), self.cols)
    }

    /// Eigenvalues of L, ascending. All ≥ 0 up to rounding (L = δᵀδ is
    /// positive semidefinite by construction, for every stalk choice).
    pub fn spectrum(&self) -> Vec<f64> {
        self.eigendecomposition().0
    }

    /// dim ker L = dim H⁰, counting eigenvalues ≤ `tol`. For a graph this
    /// is the number of connected components; for a connection it is the
    /// dimension of parallel sections (0 under frustrated holonomy).
    pub fn kernel_dim(&self, tol: f64) -> usize {
        self.spectrum().iter().filter(|&&l| l <= tol).count()
    }

    /// Spectral gap: smallest eigenvalue above `1e-9`. For a connected
    /// graph this is λ₂ (algebraic connectivity); for a frustrated
    /// connection it is λ₁ > 0. `None` if L is (numerically) zero.
    pub fn spectral_gap(&self) -> Option<f64> {
        self.spectrum().into_iter().find(|&l| l > 1e-9)
    }

    /// Diffusion reading, explicit Euler: `x ← x − dt·Lx`, `steps` times.
    /// Stable iff `dt < 2/λ_max`. For graph stalks Σx is conserved exactly
    /// (each δ row sums to zero); for general stalks what is conserved is
    /// whatever pairs trivially with the rows of δ.
    pub fn diffuse(&self, x: &[f64], dt: f64, steps: usize) -> Vec<f64> {
        let mut x = x.to_vec();
        for _ in 0..steps {
            let lx = self.apply_laplacian(&x);
            for i in 0..x.len() {
                x[i] -= dt * lx[i];
            }
        }
        x
    }

    /// Diffusion reading, exact: `e^(−tL) x` via the eigendecomposition.
    /// As t → ∞ this projects x onto ker L = H⁰ (consensus / global
    /// sections); the gap sets the rate.
    pub fn heat(&self, x: &[f64], t: f64) -> Vec<f64> {
        assert_eq!(x.len(), self.cols);
        let (vals, vecs) = self.eigendecomposition();
        let n = self.cols;
        let mut out = vec![0.0f64; n];
        for k in 0..n {
            let coeff: f64 = (0..n).map(|i| vecs[i * n + k] * x[i]).sum();
            let scaled = coeff * (-t * vals[k].max(0.0)).exp();
            for i in 0..n {
                out[i] += scaled * vecs[i * n + k];
            }
        }
        out
    }
}

/// Cyclic Jacobi eigendecomposition of a symmetric matrix (row-major).
/// Returns eigenvalues ascending and eigenvectors as columns.
/// Deterministic: fixed sweep order, no randomness — identical inputs give
/// bit-identical outputs on any IEEE-754 platform with the same operation
/// order (the proving ground checks this across devices).
fn jacobi_eigh(a_in: &[f64], n: usize) -> (Vec<f64>, Vec<f64>) {
    let mut a = a_in.to_vec();
    let mut v = vec![0.0f64; n * n];
    for i in 0..n {
        v[i * n + i] = 1.0;
    }
    if n == 0 {
        return (Vec::new(), v);
    }
    for _sweep in 0..100 {
        let off: f64 = (0..n)
            .flat_map(|i| (i + 1..n).map(move |j| (i, j)))
            .map(|(i, j)| a[i * n + j] * a[i * n + j])
            .sum::<f64>()
            .sqrt();
        if off < 1e-13 {
            break;
        }
        for p in 0..n {
            for q in p + 1..n {
                let apq = a[p * n + q];
                if apq.abs() < 1e-15 {
                    continue;
                }
                let theta = (a[q * n + q] - a[p * n + p]) / (2.0 * apq);
                let t = theta.signum() / (theta.abs() + (theta * theta + 1.0).sqrt());
                let c = 1.0 / (t * t + 1.0).sqrt();
                let s = t * c;
                for k in 0..n {
                    let akp = a[k * n + p];
                    let akq = a[k * n + q];
                    a[k * n + p] = c * akp - s * akq;
                    a[k * n + q] = s * akp + c * akq;
                }
                for k in 0..n {
                    let apk = a[p * n + k];
                    let aqk = a[q * n + k];
                    a[p * n + k] = c * apk - s * aqk;
                    a[q * n + k] = s * apk + c * aqk;
                }
                for k in 0..n {
                    let vkp = v[k * n + p];
                    let vkq = v[k * n + q];
                    v[k * n + p] = c * vkp - s * vkq;
                    v[k * n + q] = s * vkp + c * vkq;
                }
            }
        }
    }
    let mut idx: Vec<usize> = (0..n).collect();
    idx.sort_by(|&i, &j| {
        a[i * n + i]
            .partial_cmp(&a[j * n + j])
            .unwrap_or(std::cmp::Ordering::Equal)
    });
    let vals: Vec<f64> = idx.iter().map(|&i| a[i * n + i]).collect();
    let mut vecs = vec![0.0f64; n * n];
    for (new_k, &old_k) in idx.iter().enumerate() {
        for i in 0..n {
            vecs[i * n + new_k] = v[i * n + old_k];
        }
    }
    (vals, vecs)
}

/// Deterministic FNV-1a checksum over values quantised to 1e-9, for
/// cross-device proving-ground comparison.
pub fn checksum(values: &[f64]) -> u64 {
    let mut h: u64 = 0xcbf29ce484222325;
    for &x in values {
        let q = (x * 1e9).round() as i64;
        for b in q.to_le_bytes() {
            h ^= b as u64;
            h = h.wrapping_mul(0x100000001b3);
        }
    }
    h
}

impl Coboundary {
    /// Lego stud: `||delta x||`, the coherence error (0.0 = in the kernel).
    /// Wrong-length input returns infinity rather than panicking.
    pub fn max_constraint_error(&self, x: &[f64]) -> f64 {
        if x.len() != self.dim() {
            return f64::INFINITY;
        }
        self.energy(x).sqrt()
    }
}
