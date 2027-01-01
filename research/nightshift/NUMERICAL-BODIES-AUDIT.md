# NUMERICAL-BODIES-AUDIT — PDE, ODE, DSP, covariant bodies

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:51:03Z–04:53:00Z. Method: raw GitHub file fetches on `master` after `main` returned HTTP 404. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`CONTINUUM-LANG-AUDIT.md` left the `lau-numerical-agents` PDE module bodies unread. This file reads those bodies.

## Verdict `[verified-by-fetch]`

`lau-numerical-agents` PDE code is 1D heat, 1D wave, and 2D Laplace in f64. ODE code integrates a caller-supplied `y' = f(t, y)`. Linear solvers report an algebraic residual `||Ax − b||`. None of the fetched bodies implements 3D Navier–Stokes or an NS residual certificate.

## Family table `[verified-by-fetch]`

| Name | GitHub Cargo | What fetched source shows |
|---|---|---|
| `lau-numerical-agents` | 0.1.0 | `src/pde.rs:1` heat / wave / Laplace; `heat_1d` (`:13-31`); `laplace_2d` 5-point average (`:34-51`); `wave_1d` (`:54-81`) |
| `lau-numerical-agents` ODE | 0.1.0 | `src/ode.rs:1` Euler, Midpoint, RK4, Adaptive RK45; `euler` steps a boxed `Fn(f64, &DVector<f64>)` (`:14-27`) |
| `lau-numerical-agents` solvers | 0.1.0 | `src/linear_solvers.rs:33-38` Jacobi residual `(a * &x - b).norm()` |
| `lau-signal-processing` | 0.1.1 | `src/lib.rs` is 469 bytes and names adaptive / convolution / correlation / filters / frequency_response / linear_prediction / resampling / telemetry / timefreq |
| `lau-tensor-analysis` | 0.1.0 | `src/covariant.rs:26-29` still multiplies gamma by `dt.get1(j)` and comments that this is not right; sibling `covariant_derivative` uses `v.get1(j)` (`:59`) |

## Honesty notes `[verified-by-fetch]`

- Default branch for these three repos is `master`. Raw `main` URLs for the implementing files returned HTTP 404.
- `lau-numerical-agents` README residual language is the algebraic solver residual in `src/linear_solvers.rs`, not an NS residual.
- `lau-signal-processing` README mentions LPC-residual anomaly flags. That residual is a DSP leftover, not a fluid residual.
- `lau-tensor-analysis` `covariant_derivative_vector` comment at `src/covariant.rs:26-29` is unchanged on this master fetch.

## Gaps

- Tests were not re-run.
- DSP module bodies besides `src/lib.rs` were not parent-refetched this pass.
- No crate in this set emits an NS residual band.

## Seams

1. A 1D heat / 2D Laplace demo can call `lau-numerical-agents`; the receipt has to say the PDE set stops at those three solvers.
2. Continuum-language receipts that cite `lau-tensor-analysis` still have to carry the `covariant_derivative_vector` comment.
