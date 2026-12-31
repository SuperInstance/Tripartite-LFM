# fluid-sim

Version: 0.1.0

A small 2D Eulerian fluid demo written as a single Rust binary. It follows the operator layout of Stam’s 1999 Stable Fluids method: add sources, diffuse, project the velocity, advect, then repeat on a density field. The grid size, timestep, and source pattern are hardcoded.

This crate builds a binary program. The tree contains `src/main.rs` and no `src/lib.rs`.

## What the program computes

Each step updates a 2D velocity `(u, v)` and a scalar density on a uniform grid with `N = 32` interior cells. Ghost cells pad the arrays to `(N+2)² = 1156` values.

The file header describes “basic advection and diffusion on a density field.” The same file also diffuses, advects, and projects the velocity. The demo viscosity is `visc = 0.0`, so the velocity diffusion coefficient is zero. Density uses `diff = 0.0001`.

The operators in `src/main.rs` are:

1. **`add_source`** — `x[i] += dt * s[i]` on every cell.
2. **`diffuse`** — 20 Gauss–Seidel sweeps of
   `x[i,j] = (x0[i,j] + a * (left + right + down + up)) / (1 + 4a)`
   with `a = dt * diff * N²`.
3. **`advect`** — semi-Lagrangian backtrace with `dt0 = dt * N`, clamp to `[0.5, N+0.5]`, then bilinear interpolation.
4. **`project`** — build a divergence field
   `div = -0.5 * h * (u[i+1,j] - u[i-1,j] + v[i,j+1] - v[i,j-1])`
   with `h = 1/N`, solve for `p` with 20 Gauss–Seidel sweeps of
   `p[i,j] = (div + p_neighbors) / 4`, then subtract the centered pressure gradient from `u` and `v`.
5. **`set_bnd`** — fill ghost cells. If `b == 1`, left and right ghosts take the negated neighboring `u`. If `b == 2`, bottom and top ghosts take the negated neighboring `v`. Other fields copy the neighboring interior value. Corners average the two adjacent edge ghosts.

The projection right-hand side is Stam’s signed `-0.5 * h` central difference. The boundary rule copies tangential velocity from the neighboring interior cell, which is a free-slip continuation.

## Running it

```bash
cargo run
```

The program injects a 5×5 block in the interior (`i,j` from 14 through 18) for the first 5 of 20 steps: density source `100.0`, `u` source `5.0`, `v` source `2.0`. After each step it prints the maximum density.

Running `cargo run` prints:

```
Step  0: max density = 9.9994
Step  1: max density = 19.9951
Step  2: max density = 29.7351
Step  3: max density = 34.8953
Step  4: max density = 33.9507
Step  5: max density = 32.4854
Step  6: max density = 31.9260
Step  7: max density = 30.9442
Step  8: max density = 27.4669
Step  9: max density = 25.6394
Step 10: max density = 23.2573
Step 11: max density = 20.3746
Step 12: max density = 18.2325
Step 13: max density = 17.3067
Step 14: max density = 16.3409
Step 15: max density = 15.3599
Step 16: max density = 14.7246
Step 17: max density = 14.1406
Step 18: max density = 13.5730
Step 19: max density = 12.9852
Fluid sim complete.
```

Step 0 is near 10 because `add_source` adds `dt * 100.0` with `dt = 0.1`, then density is diffused.

## API

All of these functions are private to `src/main.rs`. There is no public library API.

| Function | Signature | Role |
|---|---|---|
| `add_source` | `(&mut [f64; SIZE], &[f64; SIZE], f64)` | Add `dt` times a source field |
| `set_bnd` | `(i32, &mut [f64; SIZE])` | Fill ghost cells |
| `diffuse` | `(i32, &mut [f64; SIZE], &[f64; SIZE], f64, f64)` | 20 Gauss–Seidel diffusion sweeps |
| `advect` | `(i32, &mut [f64; SIZE], &[f64; SIZE], &[f64; SIZE], &[f64; SIZE], f64)` | Semi-Lagrangian advection |
| `project` | `(&mut [f64; SIZE], &mut [f64; SIZE], &mut [f64; SIZE], &mut [f64; SIZE])` | Divergence, pressure solve, velocity correction |

`SIZE` is `(N+2)*(N+2)` with `N = 32`.

## Hardcoded parameters

| Parameter | Value | Where |
|---|---|---|
| `N` | 32 | interior cells |
| array length | 1156 | `(N+2)²` |
| `dt` | 0.1 | timestep |
| `diff` | 0.0001 | density diffusion |
| `visc` | 0.0 | velocity viscosity |
| Gauss–Seidel iterations | 20 | in both `diffuse` and `project` |
| printed steps | 20 | `for step in 0..20` |

Runtime dependencies: none. `Cargo.toml` has an empty `[dependencies]` table.

## Limits

- The program is a fixed 32×32 demo. Grid size, sources, and step count are constants in `main`.
- There is no 3D solver, no mesh I/O, no residual check after projection, and no public API.
- Velocity viscosity is `0.0`. Density is the only field with a nonzero diffusion coefficient.
- `src/main.rs` contains 0 test functions. The crate has no `tests/` directory, so the tree defines 0 tests.
- Printed maxima are a diagnostic, not a checked invariant.
- `Cargo.toml` describes the package as “A Rust library for Fluid Sim” and sets `repository` to `https://github.com/casey-digennaro/fluid-sim`. The source tree is a binary.
- `Cargo.toml` license is `MIT OR Apache-2.0`. The `LICENSE` file is the MIT license, copyright 2025 SuperInstance. No Apache-2.0 text is in the tree.

## References

- Stam, J. (1999). *Stable Fluids*. Proceedings of SIGGRAPH '99, pp. 121–128.

## License

MIT, as stated in `LICENSE`. See the Limits section for the `Cargo.toml` license field.
