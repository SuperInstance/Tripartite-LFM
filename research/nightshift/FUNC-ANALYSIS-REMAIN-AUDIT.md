# FUNC-ANALYSIS-REMAIN-AUDIT — parent re-fetch of unread func-analysis modules

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T05:15:37Z–05:16:20Z, crates.io at 2026-12-31T05:16:53Z. Method: GitHub HTML, `raw.githubusercontent.com` `master` bodies, and crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Earlier Hodge notes left `func-analysis` `operator.rs`, `compact.rs`, and `fredholm.rs` unread. This file records the parent re-fetch of every `src/*.rs` body on `master`. `ESTATE-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

`func-analysis` is a finite-dimensional `nalgebra` stand-in. The live HTML ref is `master` at OID `24b7ff9e8b6a391665f2e0c82fe3d52a73049dba`. Raw `main/src/operator.rs` returned HTTP 404. The eight `master` modules are Banach/Hilbert vectors, matrix operators, compact/Fredholm wrappers, 1D Sobolev grids, and `symmetric_eigen`. None of the fetched bodies contains `Navier`, `Stokes`, or `Leray`. None certifies a continuum operator or an NS residual.

## Module table `[verified-by-fetch]`

| Path | What the fetched body shows |
|---|---|
| `Cargo.toml` | `name = "func-analysis"`, `version = "0.1.0"`. Depends on `nalgebra` 0.33 and `serde`. crates.io `func-analysis` and `func_analysis` both HTTP 404. |
| `src/lib.rs` | Re-exports `banach`, `hilbert`, `operator`, `compact`, `spectral`, `fredholm`, `sobolev` (`:7-21`). |
| `src/banach.rs` | `NormedSpace` backed by `DVector<f64>` (`:6-8`). p-norm on a finite vector (`:30-33`). `verify_completeness` returns `true` when `sequence.len() < 2`, otherwise checks consecutive tail diffs against `0.1` (`:100-113`). |
| `src/hilbert.rs` | Finite-dimensional Hilbert space with standard inner product (`:6-9`, `:18-20`). Gram-Schmidt (`:38-52`) and orthogonal projection (`:55-62`) on `DVector<f64>`. |
| `src/operator.rs` | `BoundedLinearOperator` is a `DMatrix<f64>` (`:7-10`). Apply is matrix-vector multiply (`:34-36`). Operator norm is the largest SVD singular value (`:38-42`). Adjoint is transpose (`:50-52`). `is_bounded` tests that the SVD norm is finite (`:62-65`). Rank/nullity count SVD values against `1e-10` (`:87-96`). |
| `src/compact.rs` | Comment: finite-dimensional operators are compact; infinite dimensions are future work (`:7-9`). Rank-k approximation is SVD truncation (`:45-59`). Eigenvalues call `symmetric_eigen` (`:69-72`). `is_compact` returns `true` (`:102-104`). |
| `src/fredholm.rs` | Index is `nullity - (m - rank)` of a matrix (`:20-27`). `is_fredholm` returns `true` (`:30-33`). Alternative tests whether `I - A` has SVD nullity 0 (`:45-56`). `solve_fredholm_equation` SVD-solves `(I - A)x = y` at `1e-10` (`:60-68`). |
| `src/spectral.rs` | `decompose` asserts self-adjointness then calls `symmetric_eigen` (`:19-25`). |
| `src/sobolev.rs` | Discrete `H^k` on `[0,1]` with `n` grid points (`:6-8`). `is_in_h1` tests that the discrete derivative L2 square is finite (`:91-95`). `verify_embedding` checks `h1 >= l2 - 1e-10` (`:100-104`). |

Named probes `src/navier.rs`, `src/navier_stokes.rs`, `src/ns.rs`, `src/pde.rs`, `src/stokes.rs`, `src/leray.rs`, and `src/residual.rs` returned HTTP 404 on `master`.

## Honesty notes `[verified-by-fetch]`

- README `:16` lists contraction mappings under **banach**. Fetched `src/*.rs` bodies have no `contraction` token.
- `banach.rs:97-99` comments that completeness shows the limit is in the space. The body never names a limit vector.
- `operator.rs:62` comments that boundedness is always true in finite dimension, then tests `operator_norm().is_finite()`.
- `compact.rs:102-104` `is_compact` returns `true`.
- `fredholm.rs:30-33` `is_fredholm` returns `true`.
- Sobolev remains a 1D `[0,1]` grid. Spectral remains `symmetric_eigen`.

## Gaps

- Tests were not re-run.
- `memory/`, `.github/workflows`, `AGENT.md`, and `Cargo.lock` were listed on the HTML tree and not fetched.
- The HTML `src/` tree listing was not re-fetched as a separate page. Module existence is from the eight successful `master` raw fetches plus the seven 404 probes.

## Seams

1. A functional-analysis receipt that cites `func-analysis` has to name the finite `DMatrix<f64>` stand-in and the always-true compact/Fredholm predicates.
2. A Sobolev receipt still has to name the 1D `[0,1]` grid.
