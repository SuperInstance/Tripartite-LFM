# HODGE-BODIES-AUDIT — implementing modules for remaining Hodge names

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:47:26Z–04:53:00Z. Method: raw GitHub file fetches. `lau-hodge-decomposition-agents` and `hodge-consensus-rs` bodies are on `main`. `func-analysis` bodies are on `master` (`main` returned HTTP 404). No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`HODGE-REMAIN-AUDIT.md` left the `lau-hodge-decomposition-agents` module bodies unread. This file reads those bodies.

## Verdict `[verified-by-fetch]`

The nine implementing modules of `lau-hodge-decomposition-agents` compute a discrete f64 Hodge split on a simplicial complex. The coexact part is a remainder. The 3D Hodge star is a boundary proxy. `func-analysis` Sobolev code is a 1D `[0,1]` grid. `hodge-consensus-rs` `src/lib.rs` is still a 34-byte comment. None of these bodies is a 3D Leray projection or an NS residual certificate.

## Family table `[verified-by-fetch]`

| Name | Branch | What fetched source shows |
|---|---|---|
| `lau-hodge-decomposition-agents` | main | nine modules besides `lib.rs`; f64 cochains, SVD rank, remainder coexact |
| `func-analysis` | master | `SobolevSpace` on `[0,1]` (`src/sobolev.rs:6-8`); spectral `symmetric_eigen` (`src/spectral.rs:19-25`) |
| `hodge-consensus-rs` | main | `src/lib.rs` is `// Hodge consensus implementation` (34 bytes) |

## Honesty notes `[verified-by-fetch]`

- `src/decomposition.rs:97-98`: `// Coexact = remainder = non_harmonic - exact`. `HodgeDecomposition::verify` only checks the three-way sum (`src/decomposition.rs:28-31`).
- `src/hodge_star.rs:129-131`: 3D 1-form star uses `d2.transpose()` as a duality proxy. `codifferential_matrix` builds unused star matrices, then uses signed `d^T` (`src/hodge_star.rs:224-238`).
- `src/hodge_star.rs:260`: `verify_adjoint_property` starts with `apply_hodge_star` marked `placeholder, actual adjoint check`.
- `src/betti.rs:26-31` computes harmonic dimension and returns cohomology dimension instead.
- `src/serre.rs:65-67`: `verify_poincare_duality` always returns `true`. `verify_harmonic_preservation` ends at `true` after a skipped failure path (`src/serre.rs:41-46`).
- `src/forms.rs:324-335`: `torus_small` writes all-zero `d1` and `d2`.
- `src/spectral.rs:21-28`: `spectral_gap` is the first Hodge-Laplacian eigenvalue with `|λ| ≥ 1e-8`.
- `src/agent.rs:40-52` labels exact / coexact / harmonic as exploration / exploitation / prior.
- `func-analysis` `src/sobolev.rs:91-95`: `is_in_h1` only tests that the discrete derivative L2 square is finite. `verify_embedding` checks `h1 >= l2 - 1e-10` (`src/sobolev.rs:100-104`).

## Gaps

- Tests were not re-run.
- `func-analysis` `banach.rs` and `hilbert.rs` were fetched; `operator.rs`, `compact.rs`, and `fredholm.rs` were not.
- No crate in this set emits an NS residual band.

## Seams

1. A discrete Hodge demo can call `lau-hodge-decomposition-agents`; the remainder-as-coexact line and the 3D star proxy have to travel with that receipt.
2. `hodge-consensus-rs` still cannot be cited as a HodgeRank implementation from `src/lib.rs`.
