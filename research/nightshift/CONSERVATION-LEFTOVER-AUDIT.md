# CONSERVATION-LEFTOVER-AUDIT — unread conservation crates

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:31:48Z–04:33:00Z. Method: `gh api repos/SuperInstance/<name>` and contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`CONSERVATION-AUDIT.md` left `conservation-spectral-v2`, `lau-conservation-spectral`, and `conservation-sheaf-flow-rs` unread. This file is the parent re-fetch of those three plus the non-`-rs` sibling `conservation-spectral-topology`. `conservation-spectral-topology-rs` was reconfirmed for the Cargo-name collision. PyPI `statement-fidelity` and `statement_fidelity` both returned HTTP 404 in the same window; that Lean fact belongs with LEAN-AUDIT.md.

## Verdict `[verified-by-fetch]`

All five names are live on GitHub. None implements a continuum conservation law, a 3D Leray projection, or a Navier–Stokes residual. Arithmetic is `f64`. `RESULTS.md` returned HTTP 404 on all five. Two crates publish a function named `spectral_gap` that is not λ₂.

## Family table `[verified-by-fetch]`

| Name | GitHub Cargo | crates.io | What source implements | Gap / topology note | Limit |
|---|---|---|---|---|---|
| `conservation-spectral-v2` | 0.2.0 | 0.2.0 | column-major Laplacian; Lanczos / power iteration; alignment `α = λ₂/CR` | `EigenResult::spectral_gap` is `λ₃ − λ₂` (`src/eigen.rs:63-69`); Cheeger stored as `λ₂/2` (`src/conservation.rs:116-121`) | dense `n×n` f64 |
| `lau-conservation-spectral` | 0.1.0 | 0.1.0 | `L = D − A`; nalgebra eigen; T1–T5 f64 checks; heat step `du/dt = −L u` | `spectral_gap` stored as `eigenvalues[1]` (`src/eigen.rs:72`); wave speed `√λ₂` (`src/wave.rs:50-51`) | dense f64 |
| `conservation-sheaf-flow-rs` | package `conservation-sheaf-flow` 0.2.3 | repo name 404; package `conservation-sheaf-flow` 0.2.3 | sheaf Laplacian; Euler `dq/dt = −L q`; `verify_conservation_at_vertex` | `spectral_gap` is the smallest non-zero eigenvalue (`src/lib.rs:518-521`) | `MAX_DIM = 1024` (`src/lib.rs:23`); `MAX_STEPS = 100_000` (`src/lib.rs:25`) |
| `conservation-spectral-topology` | 0.1.0 | 0.1.0 | graph Laplacian eigen; Cheeger sweep; `betti_numbers` | `spectral_gap` is the largest consecutive eigenvalue gap (`src/lib.rs:404-417`); Betti is union-find `β₀` and `β₁ = E − V + β₀` (`src/lib.rs:458-498`) | dense f64 |
| `conservation-spectral-topology-rs` | package name `conservation-spectral-topology` 0.1.0 | name `-rs` 404 | nalgebra `SymmetricEigen`; sweep-cut Cheeger | GitHub description names mod-2 homology; fetched `src/lib.rs` has neither `homology` nor `Betti` | dense f64 |

crates.io `conservation-sheaf-flow` 0.2.3 repository field is `https://github.com/SuperInstance/conservation-sheaf-flow-rs`. crates.io `conservation-spectral-topology` 0.1.0 repository field is `https://github.com/SuperInstance/conservation-spectral-topology`, so the `-rs` tree’s Cargo package name collides with the published sibling.

## Honesty notes `[verified-by-fetch]`

- `conservation-spectral-v2` README line 18: `Target: 10× faster than v1 on 1000+ node graphs.` `RESULTS.md` is HTTP 404. The 10× sentence is a target, not a published measurement.
- Same crate `src/eigen.rs:63-64` documents `Spectral gap: λ₃ - λ₂.` Analysis copies that value into `ConservationReport.spectral_gap` (`src/conservation.rs:113-114`) while storing `λ₂/2` as `cheeger_constant`. A reader who treats `spectral_gap` as λ₂ will misread the receipt.
- `conservation-spectral-v2` `src/laplacian.rs:108-124` does implement `wide::f64x4` matvec and x86 prefetch. SIMD presence was fetched; the 10× claim was not re-measured.
- `lau-conservation-spectral` T2 (`src/conservation.rs:100-118`) checks that `λ₂/λₙ` lies in `[0,1]`. It does not apply a similarity transform. T5 (`src/conservation.rs:189-210`) names Cartesian-product conservation, then for `n < 2` returns `satisfied: true` as vacuously true, and otherwise inspects eigenvalue ratios of the input graph.
- `conservation-sheaf-flow-rs` README lines 3-8: the crate is deliberately not a general cellular sheaf; one restriction map per edge is shared by both endpoints. Lib docs lines 7-16: the static non-decreasing-gap theorem is trivial because the Laplacian is fixed; evolving sheaves are experimental.
- `conservation-spectral-topology` `src/lib.rs:404` comment: `Compute the spectral gap (largest gap between consecutive eigenvalues).` That definition disagrees with the usual λ₂ gap used by `lau-conservation-spectral` and `conservation-sheaf-flow-rs`.
- `conservation-spectral-topology-rs` GitHub description still says `mod-2 homology`. Parent re-read of fetched `src/lib.rs` found neither `homology` nor `Betti`.

## Gaps

- Tests were not re-run. The 10× v2 target was not benchmarked.
- `conservation-sheaf-flow-rs` `src/lib.rs` is 51102 bytes; this pass read the public constants, conservation checks, and spectral-gap path.
- No crate in this set emits an NS residual band.

## Seams

1. A graph diagnostic can call `lau-conservation-spectral` T1/T3 today; T2 and T5 have to be named as range / ratio checks, not transform theorems.
2. Any receipt that prints `spectral_gap` from `conservation-spectral-v2` or `conservation-spectral-topology` has to carry that crate’s definition, because those two functions are not λ₂.
