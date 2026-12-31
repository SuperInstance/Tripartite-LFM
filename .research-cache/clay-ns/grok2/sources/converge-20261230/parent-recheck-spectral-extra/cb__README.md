# coboundary-core

One operator **L = δᵀδ**. Graph Laplacian, sheaf Laplacian, and connection
Laplacian are one construction with three stalk choices — this crate builds
the coboundary δ once and treats everything else as readings:

| reading | formula |
|---|---|
| cohomology H⁰ | `ker L` — `kernel_dim()` |
| coherence / disagreement | `‖δx‖² = xᵀLx` — `energy()` |
| spectrum / spectral gap | eigenvalues of L — `spectrum()`, `spectral_gap()` |
| diffusion | `e^(−tL)` exact (`heat()`), `x ← x − dt·Lx` (`diffuse()`) |

```rust
use coboundary_core::Coboundary;

// Graph stalks (scalar, restriction √w)
let g = Coboundary::cycle(256);
assert!((g.spectral_gap().unwrap() - 0.0006023626).abs() < 1e-9);

// Connection stalks (ℝ², rotation transport): holonomy frustrates
// consensus — ker L = {0}, λ₁ > 0 where the graph Laplacian has 0.
let th = 0.7f64;
let c = Coboundary::connection(3, 2, &[
    (0, 1, vec![1.0, 0.0, 0.0, 1.0]),
    (1, 2, vec![1.0, 0.0, 0.0, 1.0]),
    (2, 0, vec![th.cos(), -th.sin(), th.sin(), th.cos()]),
]);
assert_eq!(c.kernel_dim(1e-9), 0);
```

Sheaf stalks (arbitrary dimensions + linear restriction maps, including
scalar per-edge gains) are the general constructor `Coboundary::sheaf`;
`graph` and `connection` are specialisations of it.

## Install

```toml
[dependencies]
coboundary-core = "0.1"
```

## Why this exists (synergy reinvention #3)

Seventeen narrow crates — sheaf-{agents,coherence,cohomology,gossip,
spectral}, lau-sheaf-{cohomology,spectrum}, evolving/persistent-sheaf,
spectral-{conservation,est,fingerprint,fleet,graph-v2,intelligence,
prosody}, conservation-spectral-{core,topology,v2}, conservation-sheaf-flow
— each re-derived the same operator from its own point of view: Betti
numbers here, belief alignment there, diffusion somewhere else. The
question none of them asked: *what is the operator, independent of what
the stalks mean?* The answer is δ, and L = δᵀδ. Cohomology is ker L,
coherence is ‖δx‖², diffusion is e^(−tL), the gap is λ₂. One operator,
readings as methods. The narrow crates stay published and undeleted; this
core earns its place by parity tests against their proving-ground numbers
(path-256 gap 0.0001505963, cycle-256 gap 0.0006023626, K128 gap exactly
128 — see `tests/parity.rs`), not by replacing them on faith.

Design record: [SuperInstance/synergy-brainstorming COMBINATIONS.md #3](https://github.com/SuperInstance/synergy-brainstorming/blob/main/COMBINATIONS.md).
Proving ground: [`docs/PROVING-GROUND.md`](docs/PROVING-GROUND.md).

## Honest costs

Zero dependencies. L is dense; the eigensolver is hand-rolled cyclic
Jacobi: O(n³) time, O(n²) memory in total stalk dimension n. Right for n
up to a few hundred; wrong for sparse 10⁵-vertex graphs (use Lanczos).
Explicit-Euler diffusion is stable only for `dt < 2/λ_max`; `heat()` is
exact. Transport orthogonality in `connection` is assumed, not checked.

MIT. Part of the SuperInstance synergy reinventions (conservation-core #1,
entropy-codec #2, coboundary-core #3).

## References

- Hansen, J. & Ghrist, R. (2019). Toward a spectral theory of cellular
  sheaves. *Journal of Applied and Computational Topology* 3, 315–358.
  (Sheaf Laplacian L = δᵀδ, H⁰ = ker L.)
- Singer, A. & Wu, H.-T. (2012). Vector diffusion maps and the connection
  Laplacian. *Communications on Pure and Applied Mathematics* 65(8),
  1067–1144. (Connection Laplacian, holonomy frustration.)
- Chung, F. R. K. (1997). *Spectral Graph Theory.* AMS. (Graph case, λ₂.)
- Golub, G. H. & Van Loan, C. F. (2013). *Matrix Computations*, 4th ed.
  Johns Hopkins. (Cyclic Jacobi eigensolver.)

## Not this? Look next

- Need budgets/ledgers/drift audit of conserved quantities? Use [conservation-core](https://github.com/SuperInstance/conservation-core). This crate is the operator L=δᵀδ and its readings (ker L, energy ‖δx‖², spectrum, heat/diffusion); it keeps no ledger.
- Need Cayley-graph spectra from permutation generators with closed forms? Use [spectral-cayley](https://github.com/SuperInstance/spectral-cayley); need a *certified* λ₂ enclosure? [certified-spectral-gap](https://github.com/SuperInstance/certified-spectral-gap). `spectrum()`/`spectral_gap()` here are dense Jacobi readings, not certificates.
- Sparse 10⁵-vertex work? Dense O(n³)/O(n²) in total stalk dimension — wrong tool. Transport orthogonality in `connection` is assumed, not checked.

## Goes with

Recipe: build `Coboundary` (graph / sheaf / connection stalks) → `kernel_dim()` for H⁰, `energy()` for disagreement, `heat()` exact e^(−tL) vs `diffuse()` explicit Euler (dt<2/λ_max) → hand conserved totals to [conservation-core](https://github.com/SuperInstance/conservation-core) `Audit`. Scalar-stalk case is exactly conservation-core's graph Laplacian; parity numbers (path-256 gap 0.0001505963, cycle-256 0.0006023626, K128 gap 128) are pinned in `tests/parity.rs`.

## Help improve / expand

- Sparse δ with iterative eigensolver preserving reading semantics: done when parity gaps above reproduce within stated tolerance.
- Checked transport orthogonality returning a typed error instead of assuming it.
- A stalk configuration where ker L dimension disagrees with components/holonomy prediction — submit the edges.
