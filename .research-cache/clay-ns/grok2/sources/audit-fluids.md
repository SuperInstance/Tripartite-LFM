# SuperInstance fluid / PDE estate audit (live re-fetch)

Access: **2026-12-31T04:15:19Z** (2026-12-30 local). Method: `gh api repos/SuperInstance/<name>` for each named repo; `gh api repos/SuperInstance/<name>/commits/<default_branch>` for HEAD; recursive `git/trees/<branch>?recursive=1`; raw contents for `Cargo.toml` / `pyproject.toml` and every `src/` body listed below. No clone. No git. No README edits.

Labels: **[verified-by-fetch]** for GitHub metadata, listings, and source bodies read on this pass. Prior notes under `estate-pde-fluids.md` and `sources/audit/*.md` were re-read, then discarded as current truth; every HEAD, version, and source quote below is from this re-fetch.

One-lens evidence for a later blind re-run. This note records what the fetched trees contain. It does not certify a continuum solver.

## 3D incompressible Navier–Stokes

**No live repo in this audit implements 3D incompressible Navier–Stokes.** [verified-by-fetch]

Fetched `src/` bodies contain no `NavierStokes3D`, no `Grid3D`, no `D3Q*`, and no third spatial index `nz`. The only types named Navier–Stokes are 1D and 2D in `lau-fluid-dynamics` and `cfd-rs`. Those 2D steppers store collocated `u`, `v`, and `pressure` of length `nx * ny`. `fluid-sim` is a 2D Stam-style demo with `visc = 0.0`. Search hits `flux`, `flux-core`, `quilt-fold`, and `lau-numerical-agents` are a VM, a charter/fold toy, and 1D/2D scalar PDE helpers.

## Named lookups

All 13 named `gh api repos/SuperInstance/<name>` calls returned HTTP 200. **404 count: 0.** [verified-by-fetch]

| Name | HTTP | Default branch | Last push (UTC) |
|---|---|---|---|
| lau-fluid-dynamics | 200 | master | 2026-12-29T05:45:36Z |
| cfd-rs | 200 | master | 2026-12-27T08:22:10Z |
| fluid-sim | 200 | master | 2026-07-12T04:13:24Z |
| ksim | 200 | main | 2026-12-27T04:58:08Z |
| penrose-ks | 200 | main | 2026-12-26T01:36:46Z |
| ternary-vortex | 200 | main | 2026-07-12T04:51:59Z |
| quilt-fluidics | 200 | main | 2026-09-24T18:54:25Z |
| lau-pde-agents | 200 | main | 2026-07-12T04:39:51Z |
| lau-numerical-pde | 200 | master | 2026-12-29T20:57:59Z |
| finite-difference-pde | 200 | master | 2026-12-26T09:49:37Z |
| lattice-climate | 200 | main | 2026-06-08T23:44:00Z |
| lau-singular-spde | 200 | main | 2026-12-27T21:53:43Z |
| ternary-electromagnetism | 200 | master | 2026-12-29T19:29:28Z |

`RESULTS.md`, `results.md`, and `docs/RESULTS.md` returned **404** on every named repo. Recursive trees contain no `RESULTS.md`. [verified-by-fetch]

## Narrow searches

`gh api -X GET search/repositories -f q='user:SuperInstance fluid' -F per_page=20`  
`total_count: 7`, `incomplete_results: false`, 7 items. [verified-by-fetch]

1. SuperInstance/fluid-sim
2. SuperInstance/quilt-fluidics
3. SuperInstance/lau-fluid-dynamics
4. SuperInstance/ternary-vortex
5. SuperInstance/flux-core
6. SuperInstance/quilt-fold
7. SuperInstance/flux

`gh api -X GET search/repositories -f q='user:SuperInstance pde' -F per_page=20`  
`total_count: 5`, `incomplete_results: false`, 5 items. [verified-by-fetch]

1. SuperInstance/finite-difference-pde
2. SuperInstance/lau-numerical-pde
3. SuperInstance/lau-pde-agents
4. SuperInstance/lau-numerical-agents
5. SuperInstance/penrose-ks

Named repos absent from both searches: `cfd-rs`, `ksim`, `lattice-climate`, `lau-singular-spde`, `ternary-electromagnetism`. They were still fetched by name.

Search-only live repos were given the same HEAD / version / src / RESULTS pass so the 3D statement covers the search hits as well.

## Compact table — named live repos

| Repo | HEAD | Version | Dim / equation actually in src | Arithmetic | RESULTS |
|---|---|---|---|---|---|
| lau-fluid-dynamics | `061b8a2bffeabb3cc6f07215b5f9b8a2f904c952` | `lau-fluid-dynamics` 0.1.0 | 1D viscous Burgers; 2D collocated projection; 2D Euler; D2Q9 | f64 | absent |
| cfd-rs | `9ff6d7b5414cecb06511aadf66b4050e831526a3` | crate `cfd-sim` 0.2.1 | same family: 1D Burgers; 2D collocated projection; 2D Euler; D2Q9 | f64 | absent |
| fluid-sim | `9ec934e5f1e0e9fad1d8cd9e8a8f5f6a1d27fd2b` | `fluid-sim` 0.1.0 | 2D Stam grid, `N=32`, `visc=0.0`, density + `(u,v)` | f64 | absent |
| ksim | `577b2f8821849036b48bfaadcd4cbada2eaa54f0` | `ksim` 0.1.0 | 1D Kuramoto–Sivashinsky, spectral ETDRK4 | f64 / Complex64 | absent |
| penrose-ks | `1f00194d2fc60a35261a7f2e879569a03f99b793` | `penrose-ks` 0.2.1 | Swift–Hohenberg on a Penrose graph; KS not implemented | f64 | absent |
| ternary-vortex | `430d55bd718e5c5a14ed70b3885863f65c371f8a` | `ternary-vortex` 0.1.0 | 2D static ternary vorticity / divergence / Biot–Savart; no time stepper | exact i8 clamp to {-1,0,1} | absent |
| quilt-fluidics | `7d911a62902ae75130724d720162e37a9bcb3820` | pyproject 0.1.0; `__version__` 0.3.0 | no spatial PDE; Re = velocity/nu; two Lorenz ODEs | Python float | absent |
| lau-pde-agents | `4c788dca182845f4b41a3deb8f79ea69466f8c49` | `lau-pde-agents` 0.1.0 | 1D/2D heat, wave, Laplace, Poisson, Schrödinger, RD, transport, 1D Burgers | f64 | absent |
| lau-numerical-pde | `5c0e49b69743577cbbfa6e418534d04699125a35` | `lau-numerical-pde` 0.1.0 | 1D heat/wave; 2D Poisson; 1D/2D advection–diffusion | f64 | absent |
| finite-difference-pde | `8fd6df9af9fe00e3cee0b120f76e4cdfac732228` | `finite-difference-pde` 0.2.0 | same scalar family; Lax–Wendroff refused | f64 | absent |
| lattice-climate | `7c553a832fa80717c88f24ee8286254bafa30659` | `lattice-climate` 0.1.0 | 2D Ising / Potts Monte Carlo; no fluid PDE | numpy ±1 / q-state; J,T float | absent |
| lau-singular-spde | `f2bacb4c5025199e3aae2598e778b80f10ef1da1` | `lau-singular-spde` 0.1.2 | 1D periodic Laplacian + Euler–Maruyama; `∂ₜu = Lu + F(u) + ξ` | f64 | absent |
| ternary-electromagnetism | `ed81b060baaf9bbbcdeb5318bed669dfd4465c39` | `ternary-electromagnetism` 0.1.0 | 2D Yee Maxwell (`Ex,Ey,Bz`); charges i8 | Yee fields f64; charges i8 | absent |

## Compact table — search-only live repos

| Repo | HEAD | Version | Dim / equation actually in src | Arithmetic | RESULTS |
|---|---|---|---|---|---|
| flux-core | `16dd4ed4faaa2aace1081ddbd9d45211e576e10e` | crate `fluxvm` 0.1.2 | bytecode VM; no PDE | n/a (VM) | absent |
| quilt-fold | `89ef161df67edd7c1d40213a8388d3a1ba9210c8` | `__version__` 0.1.0; no pyproject | Frame/Fold/Cycle/Rain; `three_d_from_two_eyes` stereo helper | Python | absent |
| flux | `5c5dede1fa0c3128ddcdb3dacf53c80fcb777c6a` | workspace 0.1.0 | bytecode VM / SSA / parser | n/a (VM) | absent |
| lau-numerical-agents | `f01bf3eb203daf79bd5b38a16d353d81d8c5fb05` | `lau-numerical-agents` 0.1.0 | `heat_1d`, `wave_1d`, `laplace_2d` | f64 | absent |

---

## 1. lau-fluid-dynamics

- HEAD `061b8a2bffeabb3cc6f07215b5f9b8a2f904c952` (`chore: crates.io metadata + proving-ground note`, 2026-12-29T05:45:34Z) [verified-by-fetch]
- `Cargo.toml`: `name = "lau-fluid-dynamics"`, `version = "0.1.0"` [verified-by-fetch]
- Tree blobs: 19, `truncated: false`. `src/`: `advection_diffusion.rs`, `agent_flow.rs`, `cavity.rs`, `euler.rs`, `flow_regime.rs`, `lattice_boltzmann.rs`, `lib.rs`, `navier_stokes.rs`, `potential.rs`, `vortex.rs` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

`src/lib.rs` exports only 1D and 2D NS types:

```17:17:src/lib.rs
pub use navier_stokes::{NavierStokes1D, NavierStokes2D};
```

1D is viscous Burgers, f64:

```9:15:src/navier_stokes.rs
/// 1D Navier-Stokes solver (Burgers' equation as simplified model).
///
/// Solves ∂u/∂t + u·∂u/∂x = ν·∂²u/∂x²
#[derive(Clone, Serialize, Deserialize)]
pub struct NavierStokes1D {
    /// Velocity field on a uniform 1D grid
    pub velocity: DVector<f64>,
```

2D comment says staggered; storage is collocated `ny * nx` f64 vectors:

```115:128:src/navier_stokes.rs
/// 2D Navier-Stokes solver for incompressible flow on a staggered grid.
///
/// Uses the projection method (fractional step):
/// 1. Predict velocity (advection + diffusion)
/// 2. Solve pressure Poisson equation
/// 3. Correct velocity to be divergence-free
#[derive(Clone, Serialize, Deserialize)]
pub struct NavierStokes2D {
    /// u-velocity (horizontal), stored as flat vector row-major [ny * nx]
    pub u: DVector<f64>,
    /// v-velocity (vertical), stored as flat vector row-major [ny * nx]
    pub v: DVector<f64>,
    /// Pressure field
    pub pressure: DVector<f64>,
```

Implemented 2D update (interior only):

```299:300:src/navier_stokes.rs
                u_star[k] = u_ij + dt * (-u_ij * dudx - v_ij * dudy + nu * lap_u);
                v_star[k] = v_ij + dt * (-u_ij * dvdx - v_ij * dvdy + nu * lap_v);
```

```329:330:src/navier_stokes.rs
                self.u[k] = u_star[k] - dt * dpdx;
                self.v[k] = v_star[k] - dt * dpdy;
```

Also present: `EulerSolver` “2D Euler equation solver for compressible inviscid flow” (`src/euler.rs:11-15`, fields `DVector<f64>`); `LatticeBoltzmannD2Q9` (`src/lattice_boltzmann.rs:1-3`); `LidDrivenCavity` wrapping `NavierStokes2D` (`src/cavity.rs:6-13`); 2D point vortices (`src/vortex.rs:8-15`). No 3D type.

## 2. cfd-rs

- HEAD `9ff6d7b5414cecb06511aadf66b4050e831526a3` (2026-12-27T08:22:08Z) [verified-by-fetch]
- `Cargo.toml`: `name = "cfd-sim"`, `version = "0.2.1"` [verified-by-fetch]
- Tree blobs: 23. `src/` has the same solver files as lau-fluid-dynamics minus `agent_flow.rs` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```1:4:src/navier_stokes.rs
//! 1D and 2D Navier-Stokes equation solvers.
//!
//! Implements finite-difference discretization of the incompressible
//! Navier-Stokes equations for viscous fluid flow.
```

```9:11:src/navier_stokes.rs
/// 1D Navier-Stokes solver (Burgers' equation as simplified model).
///
/// Solves ∂u/∂t + u·∂u/∂x = ν·∂²u/∂x²
```

```122:133:src/navier_stokes.rs
/// 2D Navier-Stokes solver for incompressible flow on a staggered grid.
///
/// Uses the projection method (fractional step):
/// 1. Predict velocity (advection + diffusion)
/// 2. Solve pressure Poisson equation
/// 3. Correct velocity to be divergence-free
#[derive(Clone, Serialize, Deserialize)]
pub struct NavierStokes2D {
    /// u-velocity (horizontal), stored as flat vector row-major [ny * nx]
    pub u: DVector<f64>,
    /// v-velocity (vertical), stored as flat vector row-major [ny * nx]
    pub v: DVector<f64>,
```

2D step body matches the lau-fluid-dynamics projection sketch (`src/navier_stokes.rs:320-349`). `EulerSolver` is 2D (`src/euler.rs:11`). LBM is D2Q9 (`src/lattice_boltzmann.rs:1-3`). Cavity wraps `NavierStokes2D` (`src/cavity.rs:6-13`). Arithmetic is f64. No 3D type.

## 3. fluid-sim

- HEAD `9ec934e5f1e0e9fad1d8cd9e8a8f5f6a1d27fd2b` (2026-07-12T04:13:22Z) [verified-by-fetch]
- `Cargo.toml`: `name = "fluid-sim"`, `version = "0.1.0"`; `repository = "https://github.com/casey-digennaro/fluid-sim"` [verified-by-fetch]
- Only `.rs` file: `src/main.rs` (binary). No `src/lib.rs` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```1:5:src/main.rs
/// Simplified 2D fluid simulation using a grid-based approach (Eulerian)
/// Implements basic advection and diffusion on a density field

const N: usize = 32;
const SIZE: usize = (N + 2) * (N + 2);
```

```91:94:src/main.rs
fn main() {
    let dt = 0.1;
    let diff = 0.0001;
    let visc = 0.0;
```

Arrays are `[f64; SIZE]`. Operators: `diffuse`, `advect`, `project`, `set_bnd` on a 2D index `ix(i,j)`. Demo viscosity is zero. No 3D grid.

## 4. ksim

- HEAD `577b2f8821849036b48bfaadcd4cbada2eaa54f0` (commit date 2026-12-23T23:11:09Z; repo `pushed_at` 2026-12-27T04:58:08Z) [verified-by-fetch]
- `Cargo.toml`: `name = "ksim"`, `version = "0.1.0"` [verified-by-fetch]
- `src/lib.rs` only among library sources [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```1:1:src/lib.rs
//! ksim — 1D Kuramoto–Sivashinsky spectral simulator.
```

```85:90:src/lib.rs
/// 1D Kuramoto–Sivashinsky simulator.
pub struct KsSim {
    pub l: f64,
    pub n: usize,
    pub h: f64,
    pub nu: f64,
```

```207:208:src/lib.rs
            self.lin[i] = self.k[i] * self.k[i] - self.nu * self.k[i].powi(4);
```

```261:262:src/lib.rs
    /// Nonlinearity: `-0.5i*k*fft(u^2)` with `u = ifft(v).real`.
    fn nonlin(&self, v: &[Complex64]) -> Vec<Complex64> {
```

State is `Vec<Complex64>` / `f64`. Equation is 1D KS. No Navier–Stokes token in `src/lib.rs`.

## 5. penrose-ks

- HEAD `1f00194d2fc60a35261a7f2e879569a03f99b793` (2026-12-26T01:36:45Z) [verified-by-fetch]
- `Cargo.toml`: `name = "penrose-ks"`, `version = "0.2.1"`; description: `Swift-Hohenberg pattern formation on Penrose tiling graphs (Kuramoto-Sivashinsky not yet implemented)` [verified-by-fetch]
- `src/lib.rs` only [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```23:31:src/lib.rs
//! - **Swift-Hohenberg equation**: ∂u/∂t = εu − (q₀² + ∇²)²u − u³, stepped
//!   with RK4. From noise, a sign-changing pattern grows whose Rayleigh
//!   quotient sits near q₀².
//!
//! ## What is not here
//!
//! - **The KS equation itself is not implemented.** u·∇u on a graph needs a
//!   directional derivative; on the tiling that means reconstructing a
//!   gradient at each vertex from edges in five directions.
```

```235:241:src/lib.rs
/// The Swift-Hohenberg equation on a Penrose tiling graph.
///
/// ∂u/∂t = εu − (q₀² + ∇²)²u − u³
///
/// In terms of the graph Laplacian L (where −∇² → L):
/// ∂u/∂t = εu − (q₀²I − L)²u − u³
///       = εu − q₀⁴u + 2q₀²Lu − L²u − u³
```

Fields are `f64`. Domain is a finite Penrose graph, not a 3D fluid grid. GitHub description still names Kuramoto–Sivashinsky; source says KS is not implemented.

## 6. ternary-vortex

- HEAD `430d55bd718e5c5a14ed70b3885863f65c371f8a` (2026-07-12T04:51:59Z) [verified-by-fetch]
- `Cargo.toml`: `name = "ternary-vortex"`, `version = "0.1.0"` [verified-by-fetch]
- `src/lib.rs` only; `#![no_std]` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```24:31:src/lib.rs
/// A 2D velocity field on a ternary grid
/// Each cell stores (vx, vy) where each component is {-1, 0, 1}
#[derive(Debug, Clone)]
pub struct VelocityField {
    pub width: usize,
    pub height: usize,
    pub vx: Vec<i8>,
    pub vy: Vec<i8>,
```

```48:51:src/lib.rs
    pub fn set(&mut self, x: usize, y: usize, vx: i8, vy: i8) {
        let idx = y * self.width + x;
        self.vx[idx] = vx.clamp(-1, 1);
        self.vy[idx] = vy.clamp(-1, 1);
```

```54:55:src/lib.rs
    /// Compute vorticity (curl in 2D) at each point: ω = ∂vy/∂x - ∂vx/∂y
    pub fn vorticity(&self) -> Vec<i8> {
```

No time integrator, viscosity, or pressure in `src/lib.rs`. Arithmetic is exact integer `i8` with clamp. Not Navier–Stokes.

## 7. quilt-fluidics

- HEAD `7d911a62902ae75130724d720162e37a9bcb3820` (2026-09-24T18:54:24Z) [verified-by-fetch]
- `pyproject.toml`: `name = "quilt-fluidics"`, `version = "0.1.0"`; `src/quilt_fluidics/__init__.py:26` `__version__ = "0.3.0"` [verified-by-fetch]
- Python package; no `.rs` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```127:137:src/quilt_fluidics/charter.py
def reynolds_number(ferre: Ferre, filter_: Filter) -> float:
    """Compute the Reynolds number for the current flow.

    Re = (ρ * u * L) / μ
    In our abstraction:
      ρ (density) ∝ 1.0 (normalized)
      u (velocity) = ferre.velocity
      L (characteristic length) = 1.0 (normalized)
      μ (dynamic viscosity) = filter_.nu
    """
    return (1.0 * ferre.velocity * 1.0) / max(filter_.nu, 1e-6)
```

```166:170:src/quilt_fluidics/charter.py
    The classic Lorenz system:
      dx/dt = σ(y - x)
      dy/dt = x(ρ - z) - y
      dz/dt = xy - βz
```

No spatial grid and no Navier–Stokes residual. Arithmetic is Python `float`.

## 8. lau-pde-agents

- HEAD `4c788dca182845f4b41a3deb8f79ea69466f8c49` (2026-07-12T04:39:48Z) [verified-by-fetch]
- `Cargo.toml`: `name = "lau-pde-agents"`, `version = "0.1.0"` [verified-by-fetch]
- `src/`: heat, wave, laplace, poisson, schrodinger, reaction_diffusion, transport, burgers, plus helpers [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]
- Grep of fetched `src/*.rs`: no `Navier` token [verified-by-fetch]

```1:1:src/burgers.rs
//! Burgers' equation: ∂u/∂t + u·∂u/∂x = ν·∂²u/∂x²
```

```9:13:src/burgers.rs
/// Solver for Burgers' equation in 1D.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct BurgersSolver {
    pub grid: Grid1D,
    /// Viscosity ν ≥ 0.
```

```1:1:src/heat.rs
//! Heat equation: ∂u/∂t = α·Δu
```

```108:111:src/heat.rs
/// 2D heat solver.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct HeatSolver2D {
    pub grid: Grid2D,
```

`src/lib.rs` defines `Grid1D` and `Grid2D` only (`:49-88`). Closest fluid equation is 1D Burgers. Fields are f64.

## 9. lau-numerical-pde

- HEAD `5c0e49b69743577cbbfa6e418534d04699125a35` (2026-12-29T20:57:58Z) [verified-by-fetch]
- `Cargo.toml`: `name = "lau-numerical-pde"`, `version = "0.1.0"` [verified-by-fetch]
- `src/`: finite_diff, boundary, heat, wave, poisson, advection_diffusion, error_analysis, agent_field [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]
- No Navier–Stokes module [verified-by-fetch]

```1:2:src/heat.rs
//! Heat equation solver: u_t = α u_xx
```

```18:19:src/heat.rs
pub struct HeatSolver {
    pub grid: Grid1D,
```

```1:2:src/wave.rs
//! Wave equation solver: u_tt = c² u_xx
```

```1:2:src/poisson.rs
//! Poisson equation solver: -∇²u = f
```

```25:26:src/poisson.rs
pub struct PoissonSolver {
    pub grid: Grid2D,
```

```103:105:src/advection_diffusion.rs
    /// Solve 2D advection-diffusion: u_t + vx*ux + vy*uy = D*(uxx + uyy).
    pub fn solve_2d(
        grid: &crate::finite_diff::Grid2D,
```

`Grid1D` / `Grid2D` only (`src/finite_diff.rs:7-8`, `:40-41`). Arithmetic is f64.

## 10. finite-difference-pde

- HEAD `8fd6df9af9fe00e3cee0b120f76e4cdfac732228` (2026-12-26T09:49:37Z) [verified-by-fetch]
- `Cargo.toml`: `name = "finite-difference-pde"`, `version = "0.2.0"` [verified-by-fetch]
- Same scalar PDE family as lau-numerical-pde [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]
- No Navier–Stokes module [verified-by-fetch]

```1:2:src/heat.rs
//! Heat equation solver: u_t = α u_xx
```

```1:3:src/wave.rs
//! Wave equation solver: u_tt = c² u_xx
//!
//! Leapfrog (central in time and space). Lax-Wendroff is not implemented.
```

```1:2:src/poisson.rs
//! Poisson equation solver: -∇²u = f
```

```29:30:src/poisson.rs
pub struct PoissonSolver {
    pub grid: Grid2D,
```

```113:116:src/advection_diffusion.rs
    /// Solve 2D advection-diffusion: u_t + vx*ux + vy*uy = D*(uxx + uyy).
    #[allow(clippy::too_many_arguments)]
    pub fn solve_2d(
        grid: &crate::finite_diff::Grid2D,
```

Arithmetic is f64. Max spatial dimension in fetched solvers is 2.

## 11. lattice-climate

- HEAD `7c553a832fa80717c88f24ee8286254bafa30659` (commit date 2026-06-08T11:12:09Z; repo `pushed_at` 2026-06-08T23:44:00Z) [verified-by-fetch]
- `pyproject.toml`: `name = "lattice-climate"`, `version = "0.1.0"`; `__init__.py:20` `__version__ = "0.1.0"` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```1:1:src/lattice_climate/lattice.py
"""2D/3D lattice with configurable boundary conditions."""
```

```10:10:src/lattice_climate/lattice.py
    """2D lattice with configurable boundary conditions.
```

```22:22:src/lattice_climate/lattice.py
    def __init__(self, rows: int, cols: int, boundary: str = "periodic"):
```

```12:12:src/lattice_climate/ising.py
    H = -J Σ_{<i,j>} s_i s_j  - h Σ_i s_i
```

```12:12:src/lattice_climate/potts.py
    H = -J Σ_{<i,j>} δ(s_i, s_j)
```

Implemented lattice is 2D `(rows, cols)`. Hamiltonian is Ising/Potts. No fluid PDE. Spins are discrete; couplings `J` and temperature `T` are Python floats. GitHub description “spectral conservation for climate simulation” is not what `src/` implements.

## 12. lau-singular-spde

- HEAD `f2bacb4c5025199e3aae2598e778b80f10ef1da1` (2026-12-27T21:53:42Z) [verified-by-fetch]
- `Cargo.toml`: `name = "lau-singular-spde"`, `version = "0.1.2"` [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]
- No Navier–Stokes token in fetched `src/spde/mod.rs` [verified-by-fetch]

```3:6:src/spde/mod.rs
//! Models agent belief evolution as solutions to SPDEs of the form:
//!   ∂ₜu = Lu + F(u) + ξ
//! where L is a linear differential operator, F is a nonlinearity,
//! and ξ is space-time white noise.
```

```351:355:src/spde/mod.rs
pub fn discrete_laplacian(n: usize, dx: f64) -> DMatrix<f64> {
    let mut mat = DMatrix::zeros(n, n);
    let coeff = 1.0 / (dx * dx);
    for i in 0..n {
        mat[(i, i)] = -2.0 * coeff;
```

The Laplacian is a 1D periodic three-point stencil (`(i+1)%n`, `(i+n-1)%n`). Solver step:

```392:397:src/spde/mod.rs
    // ∂ₜu = Δu - m²u + F(u) + σξ
    let linear = laplacian * state - spde.mass * state;
    let nonlinear = apply_nonlinearity(state, spde.nonlinearity, spde.coupling);
    let stochastic = spde.noise_intensity * &noise.values * dt.sqrt();

    state + (linear + nonlinear) * dt + stochastic
```

`spatial_dim` is a classifier parameter (`src/spde/mod.rs:228-241`); the grid operator is 1D. Arithmetic is f64.

## 13. ternary-electromagnetism

- HEAD `ed81b060baaf9bbbcdeb5318bed669dfd4465c39` (2026-12-29T19:29:27Z) [verified-by-fetch]
- `Cargo.toml`: `name = "ternary-electromagnetism"`, `version = "0.1.0"` [verified-by-fetch]
- `src/lib.rs` only [verified-by-fetch]
- RESULTS: absent [verified-by-fetch]

```23:25:src/lib.rs
pub struct ElectricField {
    pub charges: Vec<i8>,
    pub positions: Vec<(f64, f64)>,
```

```167:176:src/lib.rs
/// Discrete Maxwell's equations on an N×N Yee lattice.
///
/// The Yee scheme staggeres E and B fields in both space and time,
/// giving second-order accuracy and exact discrete charge conservation.
/// Ex is located at cell-edge x-faces, Ey at y-faces, Bz at cell centers.
#[derive(Debug, Clone)]
pub struct YeeLattice {
    pub ex: Vec<Vec<f64>>,
    pub ey: Vec<Vec<f64>>,
    pub bz: Vec<Vec<f64>>,
```

Equation is 2D discrete Maxwell (`Ex`, `Ey`, `Bz`). Charges/currents are `i8` in `{-1,0,1}`; Yee fields are f64. Not a fluid solver.

## Search-only repos (src quotes)

**flux-core** HEAD `16dd4ed4faaa2aace1081ddbd9d45211e576e10e`, crate `fluxvm` 0.1.2. `src/lib.rs:1-3`: `FLUX bytecode runtime — Fluid Language Universal eXecution.` VM, not a PDE. RESULTS absent.

**flux** HEAD `5c5dede1fa0c3128ddcdb3dacf53c80fcb777c6a`, workspace 0.1.0. `src/lib.rs:1-2`: `FLUX — Fluid Language Universal eXecution`. Re-exports bytecode/VM/FIR/parser. RESULTS absent.

**quilt-fold** HEAD `89ef161df67edd7c1d40213a8388d3a1ba9210c8`, `__version__ = "0.1.0"`. `src/quilt_fold/__init__.py:1-12` Frame/Fold/Cycle/Rain. `fold.py` has `three_d_from_two_eyes` stereo helper, not a fluid grid. No `pyproject.toml` in the tree. RESULTS absent.

**lau-numerical-agents** HEAD `f01bf3eb203daf79bd5b38a16d353d81d8c5fb05`, crate 0.1.0.

```1:1:src/pde.rs
//! PDE solvers: finite differences for heat, wave, and Laplace equations
```

```13:13:src/pde.rs
pub fn heat_1d<IC: Fn(f64) -> f64>(
```

```34:34:src/pde.rs
pub fn laplace_2d<B: Fn(usize, usize, usize, usize) -> f64>(
```

```54:54:src/pde.rs
pub fn wave_1d<IC: Fn(f64) -> f64, VEL: Fn(f64) -> f64>(
```

f64. RESULTS absent.

## Prior-note check against this re-fetch

| Prior note | Live result |
|---|---|
| lau-fluid-dynamics 0.1.0, NavierStokes1D/2D, f64 | Confirmed. HEAD `061b8a2…`. 1D is Burgers; 2D is collocated projection. |
| cfd-rs crate `cfd-sim` 0.2.1, HEAD `9ff6d7b…` | Confirmed. |
| fluid-sim Stam 2D `N=32`, 0.1.0, HEAD `9ec934e…` | Confirmed. `visc = 0.0`. |
| ksim 1D KS ETDRK4, 0.1.0 | Confirmed. HEAD `577b2f8…`. |
| penrose-ks 0.2.1, KS not implemented | Confirmed from `src/lib.rs:30-32` and Cargo description. |
| ternary-vortex clamps to {-1,0,+1} | Confirmed. i8, 2D, no stepper. |
| quilt-fluidics Lorenz/charter | Confirmed. pyproject 0.1.0 vs `__version__` 0.3.0. |
| lau-pde-agents closest fluid equation is Burgers | Confirmed. No `Navier` in fetched src. |
| lau-numerical-pde heat/wave/Poisson/advection-diffusion | Confirmed. HEAD `5c0e49b…`. |
| finite-difference-pde 0.2.0, HEAD `8fd6df9…` | Confirmed. |
| lattice-climate Ising/Potts | Confirmed. Lattice constructor is 2D. |
| lau-singular-spde 0.1.2, 1D Euler–Maruyama | Confirmed. HEAD `f2bacb4…`. |
| ternary-electromagnetism Yee f64, HEAD `ed81b06…` | Confirmed. |
| No 3D NS in the earlier PDE family audit | Still true on this live re-fetch, including the four search-only hits. |

## Fetch failures

- Named `repos/SuperInstance/<name>`: **no 404**.
- `RESULTS.md` / `results.md` / `docs/RESULTS.md`: **404 on every named and search-only repo**.
- Recursive trees: all `truncated: false`.

`cargo test` was not run. crates.io was not queried. Version numbers above are from fetched `Cargo.toml`, `pyproject.toml`, or `__version__`.
