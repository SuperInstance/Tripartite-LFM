# SPECTRAL-EXTRA-AUDIT — heat, transport, fleet gap, integer linalg, coboundary

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:33:47Z–04:35:29Z and raw GitHub follow-up 04:39Z. Method: `gh api` / raw GitHub contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

Five live crates compute graph heat, graph transport, fleet λ₂, integer linear algebra, or a coboundary Laplacian. `exact-int-linalg` is the only exact-arithmetic member. None is a continuum Navier–Stokes certificate. `RESULTS.md` returned HTTP 404 on all five.

## Family table `[verified-by-fetch]`

| Crate | GitHub / crates.io | What source computes | Arithmetic | Limit / gap note |
|---|---|---|---|---|
| `heat-spectral` | 0.2.1 / 0.2.1 | unnormalized `L = D − A` (`src/laplacian.rs:3-4`); Fiedler via spectrum (`src/fiedler.rs:8-14`) | f64 | `MAX_NODES = 1000` (`src/eigen.rs:6`); disconnected λ₂ returned as 0 (`src/eigen.rs:71-74`) |
| `spectral-transport` | 0.1.0 / 0.1.0 | MFPT, effective resistance, Kirchhoff index, diffusion distance (`src/lib.rs:4-11`) | f64 Jacobi on normalized Laplacian | graph transport, not NS |
| `si-spectral-gap` | 0.1.0 / 0.1.0 | dense fleet Laplacian; Jacobi eigenvalues; `spectral_gap` returns `sorted[1]` (`src/lib.rs:51-59`); `mixing_time ≈ 1/λ₂` (`src/lib.rs:62-65`) | f64 | no residual certificate |
| `exact-int-linalg` | 0.1.1 / 0.1.1 | Smith / Hermite, integer kernel, Bareiss, cokernel torsion (`src/lib.rs:15-26`) | exact `i128`; overflow panics (`src/lib.rs:52-55`) | dense integer matrices |
| `coboundary-core` | 0.1.4 / 0.1.4 | `L = δᵀδ` for graph / sheaf / connection stalks (`src/lib.rs:6-9`) | f64 | `spectral_gap` is smallest eigenvalue above `1e-9` (`src/lib.rs:271-276`) |

## Honesty notes `[verified-by-fetch]`

- `si-spectral-gap` docs name λ₂ and implement Jacobi plus a sort. There is no residual enclosure and no `CannotCertify` path in the fetched `src/lib.rs`.
- `heat-spectral` returns λ₂ = 0 for a disconnected graph rather than a typed refusal (`src/eigen.rs:71-74`).
- `coboundary-core` `diffuse` is explicit Euler `x ← x − dt·Lx` (`src/lib.rs:279-281`).
- `exact-int-linalg` docs name torsion / homology of a presented group. That is integer linear algebra, not a PDE residual.

## Gaps

- Tests were not re-run.
- No crate in this set emits an NS residual band.

## Seams

1. `heat-spectral` / `si-spectral-gap` can give a mesh-graph λ₂ today; the receipt is a graph eigenvalue, and `si-spectral-gap` has no residual check.
2. `exact-int-linalg` is the integer kernel a later discrete Hodge / torsion demo can call.
