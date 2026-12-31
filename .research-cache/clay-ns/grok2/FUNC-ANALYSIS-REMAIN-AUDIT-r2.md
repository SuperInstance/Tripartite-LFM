# FUNC-ANALYSIS-REMAIN-AUDIT — remaining `func-analysis` bodies

Access date: 2026-12-30. Lane: grok2. Live raw window: 2026-12-31T05:15:41Z–05:18:37Z (still 2026-12-30 AKST). Method: local grok2 caches, then `raw.githubusercontent.com` for `SuperInstance/func-analysis` (`main` then `master`, plus `HEAD` for the three previously unread modules). User-Agent `grok-desk-research/1.0`. HTTP 403 did not occur. No clone. No git. No `cargo test`. `HODGE-BODIES-AUDIT.md`, `HODGE-BODIES-AUDIT-CHECK.md`, and `ESTATE-AUDIT.md` were left unchanged.

`HODGE-BODIES-AUDIT-CHECK.md` left `operator.rs`, `compact.rs`, and `fredholm.rs` unread. This pass read those three bodies and the other `func-analysis` `src/*.rs` files already in the remain cache. Live `master` bytes matched the remain cache, the `hodge-extra` copies, and the `parent-recheck-func-analysis` copies.

`[verified-by-fetch]` marks files read on this pass. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

`SuperInstance/func-analysis` on `master` is a finite-dimensional `nalgebra` stand-in: `DVector<f64>` spaces and `DMatrix<f64>` operators. `src/operator.rs` is a dense matrix operator. `src/compact.rs` wraps that matrix and returns `true` from `is_compact`. `src/fredholm.rs` computes a matrix index and returns `true` from `is_fredholm`. No fetched body is a continuum operator certificate, a Leray projection, or an NS residual certificate.

Default branch is `master`. Raw `main` for every `src/*.rs`, `Cargo.toml`, and `README.md` returned HTTP 404. Raw `HEAD` for `operator.rs`, `compact.rs`, and `fredholm.rs` returned HTTP 200 and matched `master`.

## Files read `[verified-by-fetch]`

Live `master` bodies, saved under `sources/converge-20261230/func-analysis-remain-audit/`:

| Path | HTTP | Bytes | Lines | sha256 |
|---|---|---|---|---|
| `src/lib.rs` | 200 | 472 | 21 | `0307d93b1be6db393eb33c20f637409c11c5b133a13d9a76dadac19a9f2a576f` |
| `src/banach.rs` | 200 | 6634 | 220 | `cc5d758a4f9b8eb6c36e3d5da2ea04f201a171bbbc3468781de8cc698d6f320d` |
| `src/hilbert.rs` | 200 | 6484 | 200 | `d3bcac63caf836c11c1583c6796d3eace2615e750d950eea8e2f9733625e02c6` |
| `src/operator.rs` | 200 | 6499 | 219 | `6ff67ca9177f47f9be2c0b46cd989cce8e145352915482814e5eb7062ba7dfe5` |
| `src/compact.rs` | 200 | 6995 | 191 | `bd16a7eb9930440659ecfde333e4dd80f94ffa3032aa884686147a00c9472363` |
| `src/spectral.rs` | 200 | 6682 | 206 | `9e562f7b3b3a9eafeffc453f822bcd6fd67fcb8ecd7088f416f4199e6a179200` |
| `src/fredholm.rs` | 200 | 6742 | 201 | `74e60e314a7f86e9f50ff3baf75108913dbbf4bb0371a97f5be4378a4dfa0bbf` |
| `src/sobolev.rs` | 200 | 7343 | 233 | `60ae6b5ad9e83b013bdc9c2cf902b643b99958bbe8cea2b5f13571f92cc0077c` |
| `Cargo.toml` | 200 | 430 | 11 | — |
| `README.md` | 200 | 1012 | 26 | — |

Also read: remain-cache copies of the same eight `.rs` files; `hodge-extra/raw/src/func-analysis/src__{operator,compact,fredholm}.rs`; `parent-recheck-func-analysis/src_{operator,compact,fredholm}.rs`; remain-cache HTML `src/master` and `src/HEAD` listings (eight files: `banach.rs`, `compact.rs`, `fredholm.rs`, `hilbert.rs`, `lib.rs`, `operator.rs`, `sobolev.rs`, `spectral.rs`; OID `24b7ff9e8b6a391665f2e0c82fe3d52a73049dba`).

Local nalgebra 0.33.3 `src/linalg/svd.rs:52` was read only to confirm `singular_values` has length `DimMinimum<R, C>`. That crate source is local registry evidence, not a SuperInstance fetch.

## What each body implements `[verified-by-fetch]`

| Module | Implements | Continuum operator certificate | Leray projection | NS residual certificate |
|---|---|---|---|---|
| `src/lib.rs` | Re-exports seven modules (`:7-21`). Crate docs name Banach, Hilbert, bounded linear, compact, spectral, Fredholm, Sobolev (`:3-5`). | no | no | no |
| `src/banach.rs` | `NormedSpace` on `DVector<f64>` (`:6-8`). p-norm of a finite vector (`:31-33`). `verify_completeness` checks consecutive tail diffs against `0.1` (`:100-113`). | no | no | no |
| `src/hilbert.rs` | Finite-dimensional Hilbert space, standard inner product (`:6-9`, `:18-20`). Gram-Schmidt (`:39-52`). `project` sums `<v,b>/<b,b> b` (`:55-62`). | no | no. Finite vector projection; no divergence, no 3D field. | no |
| `src/operator.rs` | `BoundedLinearOperator` holds `DMatrix<f64>` (`:7-10`). Apply is matrix-vector multiply (`:34-36`). Operator norm is `svd.singular_values[0]` (`:39-42`). Adjoint is transpose (`:51-52`). `is_bounded` tests that the SVD norm is finite (`:62-65`). Rank/nullity count SVD values against `1e-10` (`:87-96`). | no. Dense matrix, not a continuum operator. | no | no |
| `src/compact.rs` | Wraps `BoundedLinearOperator` (`:11-12`). Comment: finite-dimensional operators are compact; infinite dimensions are future work (`:7-9`). Rank-k approximation is SVD truncation (`:46-59`). Eigenvalues call `symmetric_eigen` (`:69-72`). `is_compact` returns `true` (`:102-104`). | no | no | no |
| `src/spectral.rs` | `decompose` asserts self-adjointness then `symmetric_eigen` (`:19-25`). Reconstructs `A = Σ λ_i e_i e_i^T` (`:43-49`). | no | no | no |
| `src/fredholm.rs` | Index is `nullity - (m - rank)` (`:20-27`). `is_fredholm` returns `true` (`:30-33`). Alternative tests whether `I - A` has SVD nullity 0 (`:45-56`). `solve_fredholm_equation` SVD-solves `(I - A)x = y` at `1e-10` (`:60-68`). | no | no | no |
| `src/sobolev.rs` | Discrete `H^k` on `[0,1]` with `n` grid points (`:6-8`). Weak derivative is iterated finite difference (`:36-46`). `is_in_h1` tests that the discrete derivative L2 square is finite (`:91-95`). `verify_embedding` checks `h1 >= l2 - 1e-10` (`:100-104`). | no | no | no |

`Cargo.toml:2-3` names package `func-analysis` version `0.1.0`. Dependencies are `nalgebra` 0.33 and `serde` (`Cargo.toml:9-11`). README install line is `func-analysis = "0.1"` (`README.md:11`).

Named probes on `master` for `src/leray.rs`, `src/residual.rs`, `src/navier.rs`, `src/navier_stokes.rs`, `src/ns.rs`, `src/pde.rs`, `src/stokes.rs`, and `src/navierstokes.rs` all returned HTTP 404. Grep of the eight live `.rs` bodies and `Cargo.toml` for `Navier`, `Stokes`, `Leray`, `incompressible`, `divergence`, `Helmholtz`, `residual`, `certificate`, `PDE`, `continuum`, `vorticity`, `sorry`, `TODO`, `FIXME`, `unimplemented`, and `todo!` returned no hits. The only `contraction` hit is `README.md:16`. The only `infinite dimensions` hit is `compact.rs:9`.

## sorry / TODO / panic / unimplemented inventory `[verified-by-fetch]`

No `sorry`, `TODO`, `FIXME`, `unimplemented!`, or `todo!` in the eight live `.rs` bodies.

| Location | Kind | What the line does |
|---|---|---|
| `src/operator.rs:42` | index panic path | `svd.singular_values[0]` with no empty-matrix guard |
| `src/compact.rs:29-30` | index panic path | `u_vectors[0]` / `v_vectors[0]` after length asserts, no empty-slice guard |
| `src/compact.rs:71` | `unwrap` | `partial_cmp` on eigenvalue absolute values |
| `src/spectral.rs:34` | `unwrap` | `partial_cmp` on eigenvalue absolute values |
| `src/spectral.rs:61` | index panic path | `spectral_radius` reads `self.eigenvalues[0]` |
| `src/fredholm.rs:47` | `assert_eq!` | Fredholm alternative requires a square operator |
| `src/fredholm.rs:140` | `panic!` | test: expected unique solution |
| `src/fredholm.rs:153` | `panic!` | test: expected nontrivial kernel |
| `src/banach.rs:26` | `assert_eq!` | dimension mismatch on `add_element` |
| `src/banach.rs:32` | `assert!` | p-norm requires `p >= 1` |
| `src/banach.rs:83` | `assert!` | same p-norm guard |
| `src/sobolev.rs:21` | `assert!` | need at least 2 grid points |
| `src/sobolev.rs:37` | `assert_eq!` | sample length must equal `n` |
| `src/compact.rs:27-28` | `assert_eq!` | finite-rank coefficient and vector lengths |
| `src/spectral.rs:21-24` | `assert!` | spectral decomposition requires self-adjoint operator |

Library `assert!` / `assert_eq!` rows are included because they abort. Test `assert!` / `assert_eq!` rows are omitted except the two `panic!` lines above.

## Honesty findings `[verified-by-fetch]`

1. **Always-true compact and Fredholm predicates.** `compact.rs:102-104` `is_compact` returns `true` with comment “always true in finite dim”. `fredholm.rs:30-33` `is_fredholm` returns `true` with comment “In finite dimensions, all operators are Fredholm.” Neither predicate inspects the matrix. `operator.rs:62-65` comments that boundedness is always true in finite dimension, then tests `operator_norm().is_finite()`.

2. **`nullity` counts small singular values, and `index` uses that count.** `operator.rs:87-89` sets nullity to the number of SVD values `< 1e-10`. nalgebra 0.33.3 stores `singular_values` with length `min(nrows, ncols)` (`svd.rs:52`). For a wide matrix that count is `min(m,n) - rank`, while `dim ker = n - rank`. `fredholm.rs:20-27` then computes `index = nullity - (m - rank)`. The non-square index test uses a tall `3×2` matrix (`fredholm.rs:116-122`). A wide matrix is untested in the fetched body.

3. **No continuum operator, Leray projection, or NS residual.** Closest objects are the dense matrix (`operator.rs:7-10`), the finite Hilbert projection (`hilbert.rs:55-62`), the constantly-true compact wrapper (`compact.rs:102-104`), the matrix Fredholm index (`fredholm.rs:20-27`), and the 1D `[0,1]` Sobolev grid (`sobolev.rs:6-8`). `hilbert.rs:55-62` does not name a divergence-free subspace.

Additional honesty rows:

- `README.md:16` lists “contraction mappings” under **banach**. Live `src/*.rs` bodies contain no `contraction` token.
- `banach.rs:97-99` comments that completeness shows the limit is in the space. `verify_completeness` returns `true` when `sequence.len() < 2` (`:101-102`) and otherwise checks consecutive tail diffs against `0.1` (`:106-113`). The body never names a limit vector.
- `compact.rs:69-72` `eigenvalues` calls `symmetric_eigen` and does not check self-adjointness. `spectral.rs:21-24` does check.
- `sobolev.rs:91-95` `is_in_h1` only tests finiteness of the discrete derivative L2 square. `sobolev.rs:100-104` `verify_embedding` is `h1 >= l2 - 1e-10`.
- `hilbert.rs:55-62` `project` divides by `<b,b>` and sums; that formula is the orthogonal projection when the supplied basis is orthogonal.

## Gaps

- Tests were not re-run (`cargo test` forbidden).
- crates.io was not queried on this pass.
- Root entries `memory/`, `.github/workflows`, `AGENT.md`, `Cargo.lock`, and `LICENSE` were listed on the remain-cache HTML tree and not re-fetched as bodies on this pass. `hodge-extra` `AGENT.md` was read; it is a duty-log header, not a module body.
- Numerical consequences of the always-true predicates, the wide-matrix nullity count, and the 1D Sobolev tests were not measured.
- `lau-functional-analysis` copies under `hodge-extra` are a different crate and were not used as `func-analysis` evidence.

## Seams

1. A functional-analysis receipt that cites `func-analysis` has to name the finite `DMatrix<f64>` stand-in, the always-true `is_compact` / `is_fredholm` predicates, and the SVD-count `nullity` used by `index`.
2. A Sobolev receipt still has to name the 1D `[0,1]` grid. A Leray or NS-residual receipt cannot cite this crate from the fetched bodies.
