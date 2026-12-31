# Leftover lattice / spectral estate audit

Access date: **2026-12-30** (host local AKST). Live fetch window: **2026-12-31T04:26:08Z** through **2026-12-31T04:34:01Z**. Lane: grok2. Method: live `gh api repos/SuperInstance/<name>`, `commits/<default>`, recursive `git/trees`, `contents/RESULTS.md`, and raw source bodies. Search: `gh api -X GET search/repositories -f q='user:SuperInstance lattice' -F per_page=20` (zero AND/OR/NOT operators). No clone. No git. No `cargo test`. No README edits. Raw cache: `sources/converge-20261230/lattice-leftover/`.

This note covers lattice / spectral leftovers that the certificate-family `ESTATE-AUDIT.md` did not fully cover. `root-lattices` is re-fetched only to confirm the version already in that audit. One-lens file evidence. Tests were not re-run. RESULTS numbers stay crate self-reports.

Labels: every factual row below is **[verified-by-fetch]**.

## Verdict [verified-by-fetch]

No leftover lattice crate fetched in this pass certifies a continuum operator. The named leftovers compute discrete quasilattice fields and graph Laplacians (`phi-lattice` 0.6.4), 1-D `f64` power spectra (`spectral-est`), CRDT join cells (`bare-lattice`, `weight-lattice`), exact Gaussian/Eisenstein factorization (`gaussian-eisenstein`), finite-dimensional `f64` tensor calculus (`lau-tensor-analysis`), and stochastic simulators (`lau-stochastic-processes`). Search-page leftovers add HNF receipts, A₂ splat quantization, Ising/Potts models, crystallography, and CRDT memory. Graph Laplacians in `phi-lattice` and `penrose-lattice` are discrete adjacency operators. `lau-tensor-analysis` evaluates Christoffel, Riemann, and Ricci formulae from caller-supplied derivatives in `f64`; the source does not emit a continuum residual certificate. `root-lattices` remains a CVP certificate at live version **0.1.3**, matching `ESTATE-AUDIT.md`.

## Named leftover table [verified-by-fetch]

| Repo | HTTP | pushed_at (UTC) | HEAD | Manifest | RESULTS.md | What `src` computes | Numeric |
|---|---|---|---|---|---|---|---|
| `phi-lattice` | 200 | 2026-12-31T03:08:21Z | `e211c4aa9b573b6c9c7484a20ca74d5f4416e557` | Cargo 0.6.4 | absent (404) | A₄ / Penrose P3 cut-and-project, ℤ[φ], graph Laplacian, Lanczos Ritz values | split: `PhiInt` exact `i64`; windows, Laplacian, Lanczos `f64` |
| `spectral-est` | 200 | 2026-12-27T15:22:44Z | `7cc0bb6be31b27d3f6b9c7a0ff8df783e116cc54` | Cargo 0.2.2 | absent (404) | periodogram, Welch, Bartlett, Yule–Walker PSD of a 1-D series | all `f64`; typed `Error` |
| `bare-lattice` | 200 | 2026-12-30T17:29:18Z | `d3a6b522b290ba35c70598f36d5f391ba4c35196` | Cargo 0.2.3 | **present** (200) | `no_std` CRDT join cells, 64-byte CAN-FD codec, seqlock snapshot | integer / bit cells; `AtomicMaxF32` is `f32` bits |
| `weight-lattice` | 200 | 2026-12-30T16:42:29Z | `0aa394897d3e366cd91048c7701f6bf6c2ef7099` | Cargo 0.1.1 | **present** (200) | product join lattice over tensor digests, kinds, actor counts | integer / byte cells; no float lattice |
| `lattice-phase` | **404** | — | — | — | — | repo lookup `{"message":"Not Found","status":"404"}` | — |
| `aperiodic-kernel` | **404** | — | — | — | — | repo lookup `{"message":"Not Found","status":"404"}` | — |
| `gaussian-eisenstein` | 200 | 2026-12-27T17:34:56Z | `3f8c966975c852a9df034b5cc69ec435eb515ed2` | Cargo 0.1.2 | absent (404) | exact ℤ[i] / ℤ[ω] arithmetic and UFD factorization | `i64` / `i128` norms; `f64` sqrt only as a search seed |
| `root-lattices` | 200 | 2026-12-31T00:41:12Z | `bc4175ca714cfab433a1b44a2e3288d362793da5` | Cargo **0.1.3** | absent (404) | version confirm only: A_n / D_n / E8 CVP | matches estate audit 0.1.3 |
| `lau-tensor-analysis` | 200 | 2026-12-28T09:18:47Z | `67f44b5383f4041efc609faacb1557228a1bf066` | Cargo 0.1.0 | absent (404) | metric, Christoffel, covariant derivative, Riemann, Ricci, Lie | all `f64`; `nalgebra` |
| `lau-stochastic-processes` | 200 | 2026-12-27T16:18:45Z | `590d94067af349ed62bd182cb7a72caebb3cb973` | Cargo 0.1.1 | absent (404) | random walk, Brownian, Poisson, Markov, martingale, Itô, OU | all `f64` |

Named 404 list: `lattice-phase`, `aperiodic-kernel`. Named live count: 8. Search-page lookups: 16 additional names, all HTTP 200.

`phi-lattice` live version is **0.6.4**. The earlier lattice inventory `sources/estate-lattice-spectral.md` recorded 0.6.3 and push `2026-12-27T15:14:58Z`. HEAD message: closed pentagon-window boundary, half-plane test, tol `1e-12*max(1,r)`.

## 1. phi-lattice [verified-by-fetch]

- URL: https://github.com/SuperInstance/phi-lattice — public, Rust, default `main`, 0 stars.
- Tree: 27 blobs, not truncated. `src/`: `anyon.rs`, `coord.rs`, `exact.rs`, `field.rs`, `layered.rs`, `lib.rs`, `operator.rs`, `p3.rs`, `spectrum.rs`, `substitution.rs`, `window.rs`.
- Cargo 0.6.4 depends on `phi-address = "0.2"`. `RESULTS.md` HTTP 404.
- `src` computes sparse fields on an aperiodic lattice, graph adjacency / Laplacian, window diffraction, substitution counts, and Lanczos Ritz values of that Laplacian.

Exact vs `f64`:

```10:13:src/exact.rs
//! `f64` rounding near a window boundary can flip a point in or out.
//! `PhiInt` arithmetic and comparison are exact (within `i64`). Note that
//! the window tests in [`crate::window`] and [`crate::layered`] still use
//! `f64`; only window radii are stored in ℤ\[φ\].
```

Closed-window acceptance is an `f64` half-plane test. A NaN distance fails closed:

```108:131:src/window.rs
    pub fn accepts(&self, coord: InternalCoord) -> bool {
        let verts = self.vertices();
        let (x, y) = (coord.x, coord.y);
        let tol = 1e-12 * self.radius.max(1.0);
        // ...
            match (cross / edge_len).partial_cmp(&-tol) {
                Some(std::cmp::Ordering::Less) | None => return false,
                _ => {}
            }
```

Layered window membership is documented as an `f64` test:

```117:121:src/layered.rs
    /// Whether a point (x, y) in internal space is inside this pentagon.
    ///
    /// This is an `f64` test: only the radius is stored exactly. Keep
    /// lattice points away from boundaries with a generic window offset.
    pub fn contains(&self, x: f64, y: f64) -> bool {
```

The Laplacian is a discrete graph operator on the patch:

```1:7:src/operator.rs
//! Sparse linear operators on lattice fields.
//!
//! The adjacency and Laplacian operators are built from the tiling's
//! natural neighbor structure. Because the lattice is aperiodic there
//! is no translation-invariant convolution theorem — the operator is
//! stored explicitly as a sparse matrix. This is honest: the
//! aperiodic structure IS the operator.
```

Lanczos returns approximate eigenvalues. There is no residual certificate and no `verify`:

```371:382:src/spectrum.rs
/// Compute the m smallest Ritz values (approximate eigenvalues) of
/// a symmetric lattice operator via Lanczos + tridiagonal solve.
pub fn smallest_eigenvalues(
    op: &LatticeOperator,
    k: usize,
    lanczos_steps: usize,
    seed: u64,
) -> Vec<f64> {
    let (alphas, betas) = lanczos(op, lanczos_steps, seed);
    let mut eigs = tridiagonal_eigenvalues(&alphas, &betas);
    eigs.truncate(k.min(eigs.len()));
    eigs
}
```

This crate does not certify a continuum operator. The source names a finite-patch graph Laplacian.

## 2. spectral-est [verified-by-fetch]

- URL: https://github.com/SuperInstance/spectral-est — public, Rust, default `master`, 1 star.
- Tree: 21 blobs. `src/`: `ar.rs`, `bartlett.rs`, `lib.rs`, `periodogram.rs`, `welch.rs`, `window.rs`.
- Cargo 0.2.2, no `[dependencies]` table. `#![forbid(unsafe_code)]` in `src/lib.rs`. `RESULTS.md` HTTP 404.
- `src` computes 1-D PSD: direct DFT, periodogram, Welch, Bartlett, Yule–Walker. `MAX_LEN = 1 << 16`.

Refusal path is a typed `Error`, not a certificate:

```50:66:src/lib.rs
/// Why no estimate could be made.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Error {
    /// The input is empty.
    Empty,
    /// The input holds a NaN or an infinity.
    NotFinite,
    /// A length is above [`MAX_LEN`].
    TooLong,
    /// The signal is too short for the segment length or order.
    TooShort,
    /// A parameter is outside its range.
    BadParameter,
    /// The autocorrelation has no power or is not positive definite.
    Degenerate,
    /// The result does not fit in an `f64`.
    Overflow,
}
```

Welch is `f64` throughout:

```13:16:src/welch.rs
pub fn welch_psd(signal: &[f64], segment_length: usize, overlap: usize) -> Result<Vec<f64>, Error> {
    crate::check_input(signal)?;
    if segment_length == 0 || overlap >= segment_length {
        return Err(Error::BadParameter);
```

This is a time-series estimator. The source does not claim a spatial PDE spectrum.

## 3. bare-lattice [verified-by-fetch]

- URL: https://github.com/SuperInstance/bare-lattice — public, Rust, default `main`.
- Tree: 25 blobs. `src/`: `cell.rs`, `cts.rs`, `frame.rs`, `lib.rs`, `router.rs`, `snapshot.rs`. `RESULTS.md` present.
- Cargo 0.2.3, `rust-version = "1.79"`, zero default dependencies. `#![no_std]` and `#![forbid(unsafe_code)]` at `src/lib.rs:105-106`.
- `src` computes CRDT join cells, a CAN-FD frame codec, a fixed-capacity router, and a seqlock snapshot. The word “lattice” here is the join-semilattice of CRDT cells.

Decode refusal:

```256:266:src/frame.rs
/// Decode exactly one frame with a rich error. Checks magic, version, payload
/// length, exact frame length, and CRC-16 (big-endian trailer).
pub fn decode_checked(buf: &[u8]) -> Result<Decoded<'_>, DecodeError> {
    if buf.len() < HEADER_LEN + TRAILER_LEN {
        return Err(DecodeError::TooShort { len: buf.len() });
    }
    if buf[0] != FRAME_MAGIC {
        return Err(DecodeError::BadMagic(buf[0]));
    }
    if buf[1] != FRAME_VERSION {
        return Err(DecodeError::BadVersion(buf[1]));
    }
```

Snapshot refusal returns `None` when no stable read lands inside the retry budget (`src/snapshot.rs:129-137`). `try_publish` returns `PublishError::Busy` (`src/snapshot.rs:113-116`).

`RESULTS.md` header still says **0.2.0** (`RESULTS.md:3`) while live Cargo is **0.2.3**. The file reports host `cargo test` counts from the crate’s own run; this pass did not re-run them.

## 4. weight-lattice [verified-by-fetch]

- URL: https://github.com/SuperInstance/weight-lattice — public, Rust, default `main`.
- Tree: 18 blobs. `src/`: `cell.rs`, `encoding.rs`, `lib.rs`, `state.rs`. `RESULTS.md` present.
- Cargo 0.1.1, `rust-version = "1.70"`, zero dependencies. `#![no_std]` plus `alloc`, `#![forbid(unsafe_code)]` (`src/lib.rs:82-83`).
- `src` joins concurrent observations of weight state: digest LWW, kind OR, per-actor edit counts, seen-actor counts. Digests are opaque 32-byte values.

Decode refusal:

```157:172:src/encoding.rs
    /// Decode a canonical `WLAT`/v1 state.
    ///
    /// Rejects: bad magic, an unsupported version, a non-zero reserved flags
    /// byte, a truncated body, trailing bytes and ids that are not in
    /// strictly ascending order.
    pub fn from_bytes(bytes: &[u8]) -> Result<Self, DecodeError> {
        if bytes.len() < HEADER_LEN {
            return Err(DecodeError::ShortInput {
                needed: HEADER_LEN,
                got: bytes.len(),
            });
        }
        if bytes[..4] != MAGIC {
            return Err(DecodeError::BadMagic);
        }
        if bytes[4] != VERSION {
            return Err(DecodeError::BadVersion);
```

`RESULTS.md` header still says **0.1.0** (`RESULTS.md:1`) while live Cargo is **0.1.1**. Self-reported ACI gates: 5,000 rounds × 5 ops, 0 violations (`RESULTS.md:30-35`). This pass did not re-run those tests.

## 5. gaussian-eisenstein [verified-by-fetch]

- URL: https://github.com/SuperInstance/gaussian-eisenstein — public, Rust, default `main`. GitHub description is null.
- Tree: 8 blobs. `src/lib.rs` only. No `tests/` directory. `RESULTS.md` HTTP 404.
- Cargo 0.1.2, zero dependencies. `#![forbid(unsafe_code)]`.
- `src` computes exact Gaussian and Eisenstein arithmetic, primality, and factorization.

The crate docs name a norm certificate as multiply-back plus prime-norm checks. There is no public `verify` function; the checks live in unit tests.

```1:5:src/lib.rs
//! Exact arithmetic and prime factorization in ℤ[i] (Gaussian) and ℤ[ω]
//! (Eisenstein, ω = e^{2πi/3} = (−1+√−3)/2). Both are Euclidean domains, hence
//! UFDs: factorization is unique up to units and order, and every factorization
//! here carries a *norm certificate* — multiply the factors back and compare,
//! and check each factor's norm is a rational prime or the square of an inert
```

```150:152:src/lib.rs
    /// Factorize into Gaussian primes (canonical associates). Certificate:
    /// product of factors is an associate of self; each factor `is_prime`.
    pub fn factorize(self) -> Vec<Self> {
```

`f64` appears as a search seed, then an integer check:

```191:196:src/lib.rs
    while (b as u64) * (b as u64) < p {
        let a2 = p - (b as u64) * (b as u64);
        let a = (a2 as f64).sqrt() as i64;
        for aa in [a - 1, a, a + 1] {
            if aa > 0 && (aa * aa + b * b) as u64 == p {
                return vec![Gaussian::new(aa, b), Gaussian::new(aa, -b)];
```

Test certificates sweep Gaussian `|re|,|im| ≤ 30` and Eisenstein `|a|,|b| ≤ 20` (`src/lib.rs:331-360`). This is ring factorization, not a continuum operator.

## 6. root-lattices — version confirm only [verified-by-fetch]

Already in the certificate-family estate audit at **0.1.3**. This leftover pass re-fetched GitHub only.

- HTTP 200. pushed_at `2026-12-31T00:41:12Z`. HEAD `bc4175ca714cfab433a1b44a2e3288d362793da5`.
- Live `Cargo.toml` version **0.1.3**. Matches `ESTATE-AUDIT.md` family table and the spectral fold.
- `RESULTS.md` HTTP 404.
- HEAD message: exact i128 membership, fail-closed scale guard in `verify`.

Certificate / refusal path, quoted only to confirm the estate row still matches live source:

```317:327:src/lib.rs
    pub fn verify(&self, query: &[f64]) -> bool {
        if !self.lattice.contains(&self.point) {
            return false;
        }
        // Scale guard: at coordinate magnitudes at or above 2^53 an f64
        // cannot represent +-1 steps, so root-neighbor adds collapse onto
        // the point itself and local optimality is not decidable from the
        // f64 data. Such certificates fail closed rather than pretend.
        let too_big = |v: &f64| v.abs() >= 9_007_199_254_740_992.0;
        if self.point.iter().any(too_big) || query.iter().any(too_big) {
            return false;
        }
```

The estate audit already classified this as quantization, not NS. This leftover pass does not reopen that row beyond the version confirm.

## 7. lau-tensor-analysis [verified-by-fetch]

- URL: https://github.com/SuperInstance/lau-tensor-analysis — public, Rust, default `master`.
- Tree: 18 blobs. `src/`: `agent_field.rs`, `christoffel.rs`, `covariant.rs`, `lib.rs`, `lie.rs`, `metric.rs`, `ricci.rs`, `riemann.rs`, `tensor.rs`.
- Cargo 0.1.0. Dependencies: `nalgebra 0.33`, `serde`. `RESULTS.md` HTTP 404.
- Crate docs and Cargo description name “general relativity and continuum mechanics.” `src` evaluates tensor formulae at a point from caller-supplied arrays and derivatives.

All stored components are `f64` (`src/tensor.rs:26`). Metric inversion panics on a singular matrix:

```32:34:src/metric.rs
    pub fn from_matrix(dim: usize, matrix: DMatrix<f64>, signature: MetricSignature) -> Self {
        let g = Tensor::from_matrix(dim, [IndexType::Covariant, IndexType::Covariant], &matrix);
        let inv = matrix.clone().try_inverse().expect("Metric must be invertible");
```

Christoffel symbols are the textbook `f64` combination of `dg`:

```21:34:src/christoffel.rs
    pub fn from_metric_derivatives(metric: &MetricTensor, dg: &Tensor) -> Self {
        let dim = metric.dim;
        // ...
                    let val = 0.5 * (
                        dg.get3(j, k, i) + dg.get3(i, k, j) - dg.get3(k, i, j)
                    );
                    first_kind.set3(k, i, j, val);
```

Riemann is assembled from Christoffel values and a caller-supplied `dgamma` (`src/riemann.rs:24-48`). Bianchi is a tolerance check, not a certificate object:

```161:169:src/riemann.rs
    /// Check the first Bianchi identity: R^i_{jkl} + R^i_{klj} + R^i_{ljk} = 0
    pub fn satisfies_bianchi_identity(&self, tol: f64) -> bool {
        for i in 0..self.dim {
            for j in 0..self.dim {
                for k in 0..self.dim {
                    for l in 0..self.dim {
                        let sum = self.get(i, j, k, l) + self.get(i, k, l, j) + self.get(i, l, j, k);
                        if sum.abs() > tol {
                            return false;
```

Ricci is a contraction of Riemann (`src/ricci.rs:19-29`). There is no Navier–Stokes residual, no interval enclosure, and no `verify` of a continuum operator. The source computes pointwise differential-geometry formulae in `f64`.

## 8. lau-stochastic-processes [verified-by-fetch]

- URL: https://github.com/SuperInstance/lau-stochastic-processes — public, Rust, default `master`.
- Tree: 18 blobs. `src/`: `agent.rs`, `brownian.rs`, `ito.rs`, `lib.rs`, `markov_chain.rs`, `martingale.rs`, `ornstein_uhlenbeck.rs`, `poisson.rs`, `random_walk.rs`.
- Cargo 0.1.1. Dependencies: `serde`, `nalgebra`, `rand`, `rand_distr`. `RESULTS.md` HTTP 404.
- `src` simulates random walks, Brownian paths, Poisson processes, finite Markov chains, Itô sums, and Ornstein–Uhlenbeck paths. All path values are `f64`.

Itô is a left-endpoint sum:

```29:46:src/ito.rs
    /// Approximate the Itô integral ∫₀ᵗ f(s) dw(s) for a deterministic function f.
    /// `f` is evaluated at the left endpoint (Itô convention).
    pub fn approximate<F: Fn(f64) -> f64>(
        dt: f64,
        total_time: f64,
        f: F,
        rng: &mut impl Rng,
    ) -> Self {
        // ...
            let f_val = f(t);
            let dw = normal.sample(rng) * dt.sqrt();
            integral += f_val * dw;
```

Markov row-sum check is an `f64` tolerance, not a mixing certificate:

```21:26:src/markov_chain.rs
    /// Validate that each row sums to 1.
    pub fn is_valid_transition_matrix(&self) -> bool {
        for row in &self.transition_matrix {
            let sum: f64 = row.iter().sum();
            if (sum - 1.0).abs() > 1e-10 {
                return false;
```

Martingale “verification” is a mean-increment tolerance:

```16:24:src/martingale.rs
    /// Check if the process is approximately a martingale by testing that
    /// the average increment is close to zero.
    pub fn is_martingale(&self, tolerance: f64) -> bool {
        if self.values.len() < 2 {
            return true;
        }
        let increments: Vec<f64> = self.values.windows(2).map(|w| w[1] - w[0]).collect();
        let mean = increments.iter().sum::<f64>() / increments.len() as f64;
        mean.abs() < tolerance
    }
```

The source does not certify a continuum generator or an NS residual.

## Search `user:SuperInstance lattice` [verified-by-fetch]

HTTP 200. `total_count: 60`, `incomplete_results: false`, **20 items returned** (`per_page=20`). Forty further hits were not listed on this page.

Returned names, in search order:

1. `lattice-crypto-rs`
2. `lattice-climate`
3. `slackwater-lattice`
4. `ternary-lattice`
5. `lattice-crypto`
6. `phi-lattice` (named leftover, already audited above)
7. `lattice-hamiltonian`
8. `splat-lattice`
9. `hnf-lattice`
10. `weight-lattice` (named leftover)
11. `penrose-lattice`
12. `crystal-lattice`
13. `syzygy-lattice`
14. `bare-lattice` (named leftover)
15. `jev-lattice`
16. `root-lattices` (version confirm)
17. `memory-lattice`
18. `ternary-lattice-gc`
19. `hex-lattice-explorer`
20. `base60-lattice`

Named leftovers absent from this 20-item page: `spectral-est`, `gaussian-eisenstein`, `lau-tensor-analysis`, `lau-stochastic-processes`. The two 404 names are also absent. Those names were still fetched by direct repo lookup.

## Search-page leftovers not in the named list [verified-by-fetch]

Each of these 16 repo lookups returned HTTP 200. Recursive trees were not truncated. `RESULTS.md` is present only on `memory-lattice`.

| Repo | Lang | pushed_at | HEAD | Manifest | What fetched source computes | Numeric |
|---|---|---|---|---|---|---|
| `lattice-crypto-rs` | Rust | 2026-07-12T04:29:15Z | `51d1de79b7cf8e00f1f587f3ec41ce7a7c64076f` | 0.1.0 | LWE / Ring-LWE / NTRU, discrete Gaussian, LLL | `i64` plus `f64` sigma / Gram–Schmidt |
| `lattice-climate` | Python | 2026-06-08T23:44:00Z | `7c553a832fa80717c88f24ee8286254bafa30659` | pyproject 0.1.0 | 2-D lattice, Ising/Potts climate mapping | numpy floats; `Lattice` docstring says 2D (`lattice.py:10`) |
| `slackwater-lattice` | Python | 2026-10-02T22:19:27Z | `697da52abb4b11291009b87871c28a4092e73807` | pyproject 0.1.1 | Eisenstein hex geometry, pathfinding, placement | integer Eisenstein (`geometry.py:1-5`) |
| `ternary-lattice` | Rust | 2026-12-27T16:00:52Z | `3e97c9cfc2efb4544cbd20c005dcef3d605775f0` | 0.1.5 | ℤ₃ linear algebra; noiseless LWE-shaped teaching sample | integer ternary |
| `lattice-crypto` | Rust | 2026-12-29T16:16:26Z | `1f267f9b61e1fa25d5e18ebef64aa2801a527ba4` | 0.1.0 | LLL, approximate SVP, LWE | `i64` points; Gram–Schmidt `f64` (`src/lib.rs:101`) |
| `lattice-hamiltonian` | Rust | 2026-07-12T04:29:18Z | `5acbb524554727793bbe253a99389c7e007a47aa` | 0.1.0 | 2-D Ising / Potts, transfer matrix, Metropolis | `f64` couplings |
| `splat-lattice` | Rust | 2026-12-27T11:04:59Z | `1803d507d5db876ab52fa249f91781cd07b0e0d8` | 0.2.1 | A₂ / A₂×ℤ splat quantization, mass prune, snap trigger | `f64` coordinates; integer codes |
| `hnf-lattice` | Rust | 2026-12-27T15:13:45Z | `e95cb80d393670cb7ad02d7ec6dd619f36f77316` | 0.1.0 | square HNF, unimodular `U`, independent `verify` | exact `i128` |
| `penrose-lattice` | Rust | 2026-07-12T05:02:02Z | `4ba17c105c8db3e2aca3d067f50000457c69ea32` | 0.1.0 | binary demo: substitution, Penrose graph Laplacian, Jacobi eigenvalues | all `f64` |
| `crystal-lattice` | Rust | 2026-12-27T08:23:52Z | `8f82268eb150723f6eb791b13e6b0ceae29631bb` | 0.2.1 | unit cells, Bravais types, Miller indices, defects, symmetry | `f64`; cubic test `1e-10` |
| `syzygy-lattice` | JavaScript | 2026-09-30T05:56:31Z | `37011894c09e9fcf8f2f4c11c9d3ff9d9b300cb2` | no Cargo/pyproject | ASCII image codec / orientation-keyed glyphs | text codec |
| `jev-lattice` | JavaScript | 2026-12-26T04:11:01Z | `4c6ca7c3a3f1960032e91011132d296a3feeba2c` | package.json 0.11.0 | GO / OPEN / REFUTED / CONFLICT decision gates | software-decision lattice, not geometry |
| `memory-lattice` | Rust | 2026-12-31T03:41:52Z | `f395e2815cc53c43b81f2f754d834f42df7dd411` | 0.1.0 | CRDT agent memory composing `weight-lattice`; merge receipts | integer / digest cells |
| `ternary-lattice-gc` | Rust | 2026-12-29T06:08:01Z | `f688a6e7dcaefbd7567b54d9f1ea1873b8df5a6f` | 0.1.0 | ternary liveness join-semilattice for GPU object graphs | ternary values |
| `hex-lattice-explorer` | HTML | 2026-07-12T04:25:36Z | `2c5b729c8312b04421c1c4106eff85864289a111` | none | canvas visualization of A₂ | browser demo |
| `base60-lattice` | TypeScript | 2026-08-21T05:01:25Z | `1ff5842ecee1b0ab757e0d7276c6fc6d1eb0f1fa` | package.json 1.0.0 | bisection/trisection angle lattice nodes | JS numbers |

### Certificate or refusal quotes on search leftovers

`hnf-lattice` is the exact integer certificate on this page. Overflow is refused:

```43:46:src/lib.rs
    /// Intermediate values exceeded i128 — input too large for exact
    /// arithmetic here; refused rather than wrapped.
    Overflow,
```

```203:207:src/lib.rs
/// Independent certificate check: `U*A == H`, `det U = ±1`, `H` upper
/// triangular with positive diagonal and reduced above-diagonal
/// entries. Trusts nothing about how `(H, U)` was produced.
pub fn verify(a: &Matrix, h: &Matrix, u: &Matrix) -> bool {
    let n = a.len();
```

That certificate is integer lattice identity. The source does not mention a continuum operator.

`splat-lattice` names a snap “certificate” as a cell-center distance in `f64`. The same docs say the bound holds only when every cell crossing is served:

```278:284:src/lib.rs
    /// Worst-case distance from a point to its cell center, `delta/√2`:
    /// exact, speed- and budget-independent — the snap certificate.
    /// (Hybrid exact-value sending doubles the reachable error to
    /// ~`delta·√2` before the next crossing; cell-center holding is
    /// what carries this bound.)
    pub fn certificate(&self) -> f64 {
        self.delta / std::f64::consts::SQRT_2
```

```22:27:src/lib.rs
//! Honest limitations: A₂ gain is real but small (0.167 dB theory); it does
//! not touch the dominant real-time costs (sorting, rasterization overdraw,
//! SH bandwidth). Quantization is an encode/storage win — decode once at
//! load, never per frame. Mass ranking is a heuristic score, not a
//! certificate; trained scenes with fine-tuning recover more than any
//! post-hoc ranking.
```

`memory-lattice` refuses malformed encodings. `RESULTS.md` is present; header `memory-lattice 0.1.0 — Stage 1 RESULTS`; the RESULTS text says `publish = false` while live Cargo has `publish = true`.

```172:180:src/encoding.rs
    /// canonical-order invariant is enforced, so a hand-reordered or
    /// truncated image is refused with a typed error rather than guessed.
    pub fn from_bytes(bytes: &[u8]) -> Result<MemoryStore, DecodeError> {
        let mut cur = Cursor::new(bytes);
        if cur.take(4)? != MAGIC {
            return Err(DecodeError::BadMagic);
        }
        if cur.u8()? != VERSION {
            return Err(DecodeError::BadVersion);
```

`penrose-lattice` builds a dense graph Laplacian and reads Jacobi eigenvalues in `f64` (`src/main.rs:172-205`). There is no residual enclosure.

`lattice-hamiltonian` is a 2-D Ising Hamiltonian on `±1` spins (`src/ising.rs:3-12`) with `f64` couplings. `lattice-climate` maps temperatures to `±1` spins (`climate.py:12-14`) on a 2-D `Lattice`.

`crystal-lattice` stores cell parameters as `f64` and tests cubicity at `1e-10` (`src/lib.rs:128-132`).

None of these search-page sources certifies a continuum operator.

## Drift against earlier notes [verified-by-fetch]

- `phi-lattice` live Cargo is 0.6.4, push 2026-12-31T03:08:21Z. `estate-lattice-spectral.md` recorded 0.6.3 and 2026-12-27T15:14:58Z.
- `root-lattices` live Cargo is 0.1.3, matching `ESTATE-AUDIT.md`. The older lattice inventory still says 0.1.2.
- `bare-lattice` RESULTS header 0.2.0 vs Cargo 0.2.3.
- `weight-lattice` RESULTS header 0.1.0 vs Cargo 0.1.1.
- `memory-lattice` RESULTS says `publish = false`; live Cargo `publish = true`.
- `spectral-est` HEAD commit message still says “unpublished 0.2.2”. This pass did not query crates.io.

## Gaps [verified-by-fetch]

- Tests were not re-run.
- crates.io was not queried on this leftover pass.
- Search returned 20 of 60 `user:SuperInstance lattice` hits. The other 40 names were not fetched.
- `lattice-phase` and `aperiodic-kernel` exist as local research-cache trees in earlier estate notes; GitHub `repos/SuperInstance/<name>` returned 404 on this pass. Those local trees were not used as live GitHub evidence.
- `lau-tensor-analysis` `src/covariant.rs:26` comments that one index expression “isn't right”; this pass records the comment and does not execute the function.
- Continuum-operator verdict is from fetched source bodies. It is one-lens evidence for a later blind re-run.

## Still true after this leftover pass

The certificate-family estate already held graph λ₂ receipts, integer interval enclosure, and a `root-lattices` CVP check. The leftovers add discrete quasicrystal Laplacians, 1-D PSD, CRDT join lattices, exact HNF, and `f64` tensor formulae. No fetched leftover source certifies a continuum operator, a Navier–Stokes residual, or a regularity statement.
