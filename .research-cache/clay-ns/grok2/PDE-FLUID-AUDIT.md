# PDE-FLUID-AUDIT — scalar PDE, 2D toys, discrete Hodge

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:19:51Z–04:22:54Z and 04:22:35Z–04:24:56Z. Method: `gh api repos/SuperInstance/<name>` and contents. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

All eleven requested names exist. Previously dead names `lattice-phase`, `aperiodic-kernel`, and `unoq-lab` still returned HTTP 404. No fetched equation file implements 3D Navier–Stokes, a 3D grid, or interval arithmetic. The closest incompressible NS object is a 2D f64 projection toy.

## Family table `[verified-by-fetch]`

| Name | Version | Equation / object (source quote) | Dim | Arithmetic | NS role |
|---|---|---|---|---|---|
| `lau-numerical-pde` | 0.1.0 | `src/heat.rs:1` `u_t = α u_xx`; lib modules heat/wave/Poisson/advection-diffusion | 1D heat; other modules present | f64 | scalar FD substrate |
| `finite-difference-pde` | 0.2.0 | same heat/wave/Poisson family; `src/wave.rs:3` `Lax-Wendroff is not implemented.` | 1D wave named | f64 | hardened scalar FD |
| `lau-fluid-dynamics` | 0.1.0 | `src/navier_stokes.rs:9-11` 1D Burgers `∂u/∂t + u·∂u/∂x = ν·∂²u/∂x²`; lines 115-120 2D incompressible projection | 1D + 2D | f64 | closest 2D NS toy |
| `cfd-rs` (crate `cfd-sim`) | 0.2.1 | same Burgers 1D comment; `src/navier_stokes.rs:122-127` 2D projection | 1D + 2D | f64 | repaired sibling of `lau-fluid-dynamics` |
| `ksim` | 0.1.0 | `src/lib.rs:1` 1D Kuramoto–Sivashinsky; line 208 `lin = k² − ν k⁴`; line 261 `-0.5i*k*fft(u^2)` | 1D | f64 / Complex64 | 1D KS analog, not NS |
| `penrose-ks` | 0.2.1 | `src/lib.rs:24` Swift–Hohenberg; line 30 `The KS equation itself is not implemented.` | graph | f64 | aperiodic pattern PDE; KS absent |
| `lau-pde-agents` | 0.1.0 | lib table includes Burgers, heat, wave, Laplace, Poisson, Schrödinger | 1D teaching PDEs + 2D heat/Laplace named in modules | f64 | teaching PDEs + Burgers |
| `fluid-sim` | 0.1.0 | `src/main.rs:1-4` simplified 2D, `N = 32`; `diffuse`/`advect`/`project`; line 94 `visc = 0.0` | 2D 32² | f64 | toy binary; `src/lib.rs` HTTP 404 |
| `ternary-vortex` | 0.1.0 | `src/lib.rs:54` `ω = ∂vy/∂x - ∂vx/∂y` on `{-1,0,1}` | 2D | i8 ternary | vortex diagnostics, not NS |
| `hodge-exact` | 0.1.0 | `src/lib.rs:1-5` exact Hodge split over Q with i128 rationals | simplicial 1-skeleton | exact i128 | discrete Helmholtz projector |
| `sheaf-laplacian` | 0.1.0 | `src/lib.rs:222` `L₁ = δᵀδ`; Hodge via 100 gradient-descent steps (`src/lib.rs:311`) | graph / sheaf | f64 | approximate sheaf Hodge split |

## Dead names `[verified-by-fetch]`

| Name | This pass |
|---|---|
| `lattice-phase` | HTTP 404 |
| `aperiodic-kernel` | HTTP 404 |
| `unoq-lab` | HTTP 404 |
| `fluid-sim` `src/lib.rs` | HTTP 404; tree is a binary |

## Honesty notes already visible in source `[verified-by-fetch]`

- `lau-fluid-dynamics` and `cfd-rs` both file the 1D solver as Navier–Stokes in the module header, then immediately name Burgers.
- `lau-numerical-pde` `src/wave.rs:121-137` uses leapfrog plus `eps_diss = 0.01` under a Lax-Wendroff label.
- `penrose-ks` source states KS is not implemented.
- `fluid-sim` runs with `visc = 0.0`.

## Gaps

- Tests were not re-run.
- Extra Hodge names (`graph-spectral`, `wave-conservation`, `plato-spectral`, `si-hodge-consensus-demo`) are in a later parent pass, not this table.
- No crate in this set emits an NS residual certificate.

## Seams

1. A 2D snapshot residual can be computed from `lau-fluid-dynamics` / `cfd-rs` `NavierStokes2D` today; the enclosure would still have to come from `interval-core` after integer scaling.
2. `hodge-exact` is the only exact discrete projector in this set; it is a 2-complex 1-skeleton object, not a 3D Leray projection.
