# FLUIDS-EXTRA-AUDIT — SPDE bookkeeping, Yee Maxwell, quilt-fluidics

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:33:47Z–04:39:27Z. Method: `gh api` / raw GitHub contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`PDE-FLUID-AUDIT.md` covered the named 1D/2D PDE and fluid toys. This file covers three extra names. `ternary-electromagnetism` GitHub `pushed_at` at lookup time was `2026-12-31T04:34:32Z`.

## Verdict `[verified-by-fetch]`

None of the three implements 3D incompressible Navier–Stokes or a Leray projection. `lau-singular-spde` is 1D periodic bookkeeping. `ternary-electromagnetism` is a 2D Yee lattice. `quilt-fluidics` is a Python charter / Lorenz demo.

## Family table `[verified-by-fetch]`

| Name | Version | Equation / object | Dim | Arithmetic |
|---|---|---|---|---|
| `lau-singular-spde` | GitHub and crates.io 0.1.2 | README lines 26-28: not a PDE solver; only spatial operator is the periodic centred-difference Laplacian; only integrator is explicit Euler–Maruyama. `src/spde/mod.rs:336-365` builds `L = (1/dx²)(S + Sᵀ − 2I)`. Lines 368-372: `u ← u + dt (L u − m² u + F(u)) + σ √dt ξ` | 1D periodic grid | f64 |
| `ternary-electromagnetism` | GitHub and crates.io 0.1.0 | `YeeLattice` stores `ex`, `ey`, `bz` as `Vec<Vec<f64>>` on an `N×N` lattice (`src/lib.rs:173-183`) | 2D | sources `i8` in `{-1,0,+1}`; fields f64 |
| `quilt-fluidics` | pyproject 0.1.0; crates.io 404 | README: Ferre / Filter / State charter, Reynolds rider `Re ≈ 2300`, dual Lorenz attractors. Line 238: v0.1.0, 24/24 tests pass | ODE / charter | Python |

## Honesty notes `[verified-by-fetch]`

- `lau-singular-spde` README lines 30-32: not an implementation of Hairer’s regularity structures.
- `ternary-electromagnetism` README lines 10-15: fields stay continuous `f64`; only sources and a few discrete states are ternary. Lib comment line 175 says the Yee scheme gives “exact discrete charge conservation”; that sentence was read, not re-derived.
- `quilt-fluidics` README frames a Reynolds rider and Lorenz coupling. No spatial Navier–Stokes operator was named in the fetched README or pyproject.

## Gaps

- Tests were not re-run. The quilt `24/24` sentence is a README self-report.
- Extra names `relam`, `lau-tensor-analysis`, `lau-stochastic-processes`, `lattice-climate`, `spasim-matrix`, `flux`, and `flux-core` were not parent-refetched in this pass.
- No crate in this set emits an NS residual band.

## Seams

1. `lau-singular-spde` can price a 1D singular SPDE classification today; the receipt has to say it is not a 3D NS solver.
2. `ternary-electromagnetism` is a 2D Maxwell toy; it is not a fluid projector.
