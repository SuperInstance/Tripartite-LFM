# NUMERICAL-BODIES-AUDIT-CHECK — parent re-read of saved PDE, ODE, DSP, and covariant bodies

Access date 2026-12-30. Parent re-read window 2026-12-31T04:59Z–05:00Z. `NUMERICAL-BODIES-AUDIT.md` was left unchanged. No cargo test. One-lens evidence, not a Clay verdict.

This note landed inside grok2 commit `8c381d4` with two other already-staged sibling audits.

## Saved-body disagreement, left unsmoothed

`sources/converge-20261230/parent-recheck-bodies/numerical/lau-numerical-agents__src_pde.rs` is a 14-byte `404: Not Found` body. That copy cannot confirm the PDE line cites.

The master-retry copy `sources/converge-20261230/parent-recheck-bodies/master-retry/lau-numerical-agents__src_pde.rs` is the live `master` body. The note says default branch is `master` and raw `main` URLs returned HTTP 404. The 404 copy is consistent with that branch seam. The cites below were checked against the master-retry copies, not against the 404 body.

## Cites that matched the master-retry bodies

- `pde.rs:1` names heat, wave, and Laplace. `heat_1d` is `:13-31`. `laplace_2d` 5-point average is `:34-51`. `wave_1d` is `:54-81`.
- `ode.rs:1` names Euler, Midpoint, RK4, Adaptive RK45. `euler` steps a boxed `Fn(f64, &DVector<f64>)` at `:14-27`.
- `linear_solvers.rs:33-38` computes Jacobi residual `(a * &x - b).norm()` on both the converged and the max-iter paths.
- `lau-signal-processing` `src/lib.rs` is 469 bytes and names adaptive / convolution / correlation / filters / frequency_response / linear_prediction / resampling / telemetry / timefreq.
- `lau-tensor-analysis` `covariant.rs:26-29` multiplies gamma by `dt.get1(j)` and comments that this is not right. Sibling `covariant_derivative` uses `v.get1(j)` at `:59`.

## Verdict

The master-retry bodies match the note. The fetched PDE set is 1D heat, 1D wave, and 2D Laplace in f64. None of the fetched bodies implements 3D Navier–Stokes or an NS residual certificate. The 404 PDE copy stays recorded beside the note. Tests were not re-run. DSP module bodies besides `src/lib.rs` were not parent-refetched.
