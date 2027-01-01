# HODGE-EXTRA-AUDIT — torus forms, HodgeRank, FA, Stokes helpers

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:33:47Z–04:35:29Z and raw GitHub follow-up 04:39Z. Method: `gh api` / raw GitHub contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`HODGE-AUDIT.md` covered hodge-exact, sheaf-laplacian, graph-spectral, wave-conservation, plato-spectral, and si-hodge-consensus-demo. This file covers the extra Hodge / functional-analysis / differential-topology names.

## Verdict `[verified-by-fetch]`

Five live crates compute constant torus forms, graph HodgeRank, finite-dimensional functional-analysis stand-ins, or numerical Stokes helpers. Arithmetic is `f64`. None is a 3D Leray projection or an NS residual certificate. `RESULTS.md` returned HTTP 404 on all five.

## Family table `[verified-by-fetch]`

| Crate | GitHub / crates.io | What source computes | Verify / honesty |
|---|---|---|---|
| `lau-hodge-theory` | 0.2.2 / 0.2.2 | constant forms on the flat n-torus; `MAX_DIM = 12` (`src/lib.rs:3-4,20`) | `hodge_decompose` sets exact and coexact to zero and harmonic to the input form (`src/lib.rs:407-419`); `verify` checks the three parts sum to the original within `tol` (`src/lib.rs:397-404`) |
| `hodge-consensus` | 0.2.1 / 0.2.1 | HodgeRank split of pairwise comparisons into gradient / curl / harmonic (`src/lib.rs:3-7`) | docs: describes comparisons; does not predict agreement |
| `lau-functional-analysis` | 0.1.0 / 0.1.0 | Banach / Hilbert / operator / Sobolev modules (`src/lib.rs:3-5`) | `SobolevSpace` is a 1D grid on `[0,1]` with `DVector` values (`src/sobolev.rs:1-15`) |
| `lau-differential-topology` | 0.1.1 / 0.1.1 | manifolds, forms, Stokes helpers, degree, Euler (`src/lib.rs:4-12`) | README lines 33-35: not a certified prover; every `verify_*` compares numbers with a tolerance |
| `difftop-rs` | 0.3.2 / 0.3.2 | same module list as the lau sibling (`src/lib.rs:3-5`) | `src/stokes.rs:19-20` midpoint-rule quadrature |

## Honesty notes `[verified-by-fetch]`

- `lau-hodge-theory` lib comment matches the fetched decompose body: on constant forms the exact and co-exact parts are zero. A README operator inventory that names a fuller `d` / `delta` / Laplacian has to be read against that body.
- `lau-differential-topology` `src/stokes.rs:3-5`: Stokes is the mathematics the tools let a caller check numerically; nothing here proves it.
- `lau-functional-analysis` Sobolev stand-in is one interval, not a 3D NS energy space.

## Gaps

- Tests were not re-run.
- `hodge-consensus-rs`, `func-analysis`, `lau-hodge-decomposition-agents`, and `hodge-theory` were not re-fetched in this parent pass.
- No crate in this set is a 3D Leray projection.

## Seams

1. `lau-hodge-theory` can illustrate a torus Hodge split today; the receipt has to say the forms are constant.
2. Stokes helpers can check a numerical identity on a parametrized cell; the README “not a certified prover” sentence has to stay on that receipt.
