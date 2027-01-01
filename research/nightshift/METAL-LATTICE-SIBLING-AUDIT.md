# METAL-LATTICE-SIBLING-AUDIT — live-r2 sibling lookups

Access date: 2026-12-30. Lane: grok2. Landed sibling window: `2026-12-31T05:32:46Z`–`05:34:45Z` (`siblings.jsonl`) and `05:38:26Z`–`05:40:14Z` (`sibling-src.jsonl`). This-pass live window: `2026-12-31T05:45:55Z`–`05:52:19Z`. Cache: `sources/converge-20261230/live-r2-sibling-unread/`. Method: landed grok2 caches first; bounded `raw.githubusercontent.com` and GitHub HTML only for names with no landed README or implementing body. User-Agent `grok-desk-research/1.0`. HTTP 403 would have stopped that URL. This pass saw zero HTTP 403s and zero status 0. No git. No clone. No `cargo test`. No GPU compile. `ESTATE-AUDIT.md` left unchanged (256 lines). One-lens evidence, not a Clay verdict.

`ESTATE-REMAIN-FAMILIES.md` and `ESTATE-AUDIT-FOLD.md` still mark func-analysis modules, fleet-math-foundations chapters, and conservation search after 58 as unread. Later named audits already cover func-analysis, DSP, relam, spectral-extra, conservation-search rest/remain/beyond58 README, and CUDA leftovers. Conservation-beyond58 source is owned by another worker. After those exclusions, the largest family with no named grok2 body audit is the 61 metal-lattice live-r2 sibling lookups.

## Verdict `[verified-by-fetch]`

None of the 61 sibling names certifies a continuum operator or a Navier–Stokes residual. The only NS objects in the 61 are the already-audited discrete `f64` teaching solvers `lau-fluid-dynamics` and `cfd-rs` (1D Burgers plus 2D projection). Twelve sibling lookups are GitHub HTTP 404, including the probe names `navier-stokes`, `lattice-boltzmann-rs`, `lbm`, `d3q19`, and `d3q27`. The previously unread sibling bodies opened this pass are symplectic integrators, Eisenstein / constraint CUDA kernels, GPU-dispatch simulations, ternary-agent engines, lattice math, Cloudflare workers, or empty scaffolds.

## HTTP counts `[measured]`

| Ledger | Rows | 200 | 404 | 403 | 0 |
|---|---|---|---|---|---|
| `live-r2/lookups/siblings.jsonl` | 61 | 49 | 12 | 0 | 0 |
| `live-r2/lookups/sibling-src.jsonl` | 50 | 35 | 15 | 0 | 0 |
| This-pass live fetch | 90 | 74 | 16 | 0 | 0 |

Sibling 404 names: `navier-stokes`, `lattice-boltzmann-rs`, `lbm`, `d3q19`, `d3q27`, `ternary-q32`, `gpu-nbody`, `nbody-cuda`, `leapfrog-integrator`, `yoshida-integrator`, `ising-model`, `potts-model`. Each landed `siblings/<name>.repo.json` is GitHub `"status": "404"` / `"Not Found"`. Those 404s are missing repositories. They are not HTTP 403 and not status 0.

Landed `sibling-src.jsonl` README 404s include `gpu-kernels` and `plato-gpu`. Those two repositories are live (sibling lookup HTTP 200). The README 404 is a missing file.

This-pass 404s are missing paths: `src/lib.rs` on Python/CUDA trees, `package.json` on Worker trees, `setup.py` on `gpu-ternary-engine`, `README.md` on `bc-thor` / `gpu-experiments`, `src/exact_check_kernel.cu` on `flux-gpu` (the kernel sits at repo root), and HTML `/src` on repos with no `src/` directory.

## Family table `[verified-by-fetch]`

Already-covered names are cited from landed bodies and prior named audits. They were not re-fetched this pass.

| Name | GitHub | Body read this family pass | What the body shows | NS residual |
|---|---|---|---|---|
| `gpu-ternary-engine` | 200 | README + `gpu_ternary.py` | ternary agents; PyTorch CUDA optional (`gpu_ternary.py:27-31`) | no |
| `constraint-hamiltonian` | 200 | README + `src/lib.rs` | augmented Hamiltonian, Störmer-Verlet (`lib.rs:3-6`) | no |
| `hnf-lattice` | 200 | `src/lib.rs` | exact i128 HNF (`lib.rs:1-3`) | no |
| `lau-symplectic-geometry` | 200 | README + `src/lib.rs` | modules `symplectic_form` … `integrators` (`lib.rs:17-25`) | no |
| `symplectic-physics` | 200 | README + `conservation.f90` | Fortran energy drift (`conservation.f90:26-27`) | no |
| `symplectic-geometry` | 200 | `src/lib.rs` | f64 `is_symplectic` (`:271`); `symplectic_euler` (`:391`) | no |
| `ternary-hamiltonian` | 200 | `src/lib.rs` | Z3 modular dynamics (`lib.rs:15-19`) | no |
| `ternary-lattice` | 200 | `src/lib.rs` | Z3 linear algebra (`lib.rs:1-3`) | no |
| `base60-lattice` | 200 | `src/lattice.ts` | bisection / trisection angles (`lattice.ts:1-4`) | no |
| `crystal-lattice` | 200 | `src/lib.rs` | Bravais / Miller structures (`lib.rs:1-3`) | no |
| `hex-lattice-explorer` | 200 | README | A2 Eisenstein canvas (`README.md:1-3`) | no |
| `jev-lattice` | 200 | README | go/no-go evidence gates (`README.md:1-3`) | no |
| `syzygy-lattice` | 200 | README | ASCII orientation encoding (`README.md:1-3`) | no |
| `splat-room` | 200 | README + HTML tree | scaffold, no code (`README.md:13-14`); tree is markdown only | no |
| `quilt-gpu-lab` | 200 | README + `guard.py` | RTX 4050 experiment loop; VRAM watchdog (`guard.py:1-3`) | no |
| `quilt-gpu-lab-witness` | 200 | README | deletion witness note (`README.md:1-3`); tree is LICENSE+README | no |
| `gpu-kernels` | 200 | HTML tree + two `.cu` | README 404; FLUX production / constraint benches | no |
| `gpu-accelerator` | 200 | README + `src/lib.rs` | CUDA Graph / DPX wrappers (`lib.rs:1-3`); lookup description still says WebGPU | no |
| `async-gpu-dispatch` | 200 | README + `src/lib.rs` | simulated GPU queue (`lib.rs:33-34`) | no |
| `conservation-spectral-webgpu` | 200 | README | WebGPU graph Laplacian SDK (`README.md:1-3`) | no |
| `constraint-gpu-kernels` | 200 | README + two kernels | Eisenstein norm / range check CUDA (`norm_kernel.cu:3`; `check_kernel.cu:5-8`) | no |
| `gpu-sheaf-laplacian` | 200 | README + `laplacian.cu` | host dense Laplacian for `N ≤ 256` (`laplacian.cu:3-5`) | no |
| `metal-integration` | 200 | `src/lib.rs` | two-line version harness (`lib.rs:1-2`) | no |
| `metal-lathe` | 200 | README | research-wheel essay (`README.md:1`) | no |
| `metal-profile` | 200 | README + `src/worker.ts` | Cloudflare hardware profiler (`worker.ts:1-3`) | no |
| `metal-sentinel` | 200 | README + `src/worker.ts` | hardware health worker (`README.md:1-3`) | no |
| `orations-metal` | 200 | README | design orations (`README.md:1`) | no |
| `flux-isa-thor` | 200 | followup tree | tree is `.gitignore` + `LICENSE` only; README API 404 | no |
| `bc-thor` | 200 | `README` + `src/AIS.cpp` | Bridge Command ship sim (`AIS.cpp:1-2`) | no |
| `lattice-crypto` | 200 | `src/lib.rs` | LLL / LWE primitives (`lib.rs:1-4`) | no |
| `penrose-lattice` | 200 | README + `src/main.rs` | Penrose substitution (`main.rs:1-3`); `src/lib.rs` 404 | no |
| `memory-lattice` | 200 | `src/lib.rs` | CRDT agent memory (`lib.rs:1-3`) | no |
| `slackwater-lattice` | 200 | `__init__.py` | Eisenstein A2 geometry (`__init__.py:2`) | no |
| `context-lattice` | 200 | README + `src/worker.ts` | Cloudflare context worker (`README.md:1-3`) | no |
| `lau-symplectic-agent` | 200 | README + `src/lib.rs` + `integrator.rs` | agents as Hamiltonian systems (`lib.rs:1-4`) | no |
| `lau-symplectic-topology` | 200 | README + `floer.rs` | finite Z/2 Floer-style complex; does not solve Floer's equation (`floer.rs:1-5`) | no |
| `symplectic-opt` | 200 | README + `conservation.rs` | EnergyTracker tolerance `0.01` (`conservation.rs:37`) | no |
| `symplectic-opt-rs` | 200 | README + `src/lib.rs` | Cargo name is `symplectic-opt` 0.1.0 (`Cargo.toml:2-3`); sibling `symplectic-opt` Cargo is 0.1.3 | no |
| `gpu-experiments` | 200 | HTML tree + `exp01_warp_shuffle.cu` | README 404; warp-shuffle constraint reduction (`exp01:1-3`) | no |
| `plato-gpu` | 200 | `plato-gpu.cu` | README 404; agent-room CUDA sim (`plato-gpu.cu:192`) | no |
| `flux-gpu` | 200 | README + `exact_check_kernel.cu` | constraint-check kernel (`exact_check_kernel.cu:18-20`) | no |
| `flux-vm-gpu` | 200 | README + `vm.rs` + `batch.rs` + `cuda/eisenstein.cuh` | CPU VM mapped toward CUDA (`vm.rs:1-4`); batch is rayon CPU sim (`batch.rs:3-4`) | no |
| `conservation-spectral-topology-c` | 200 | README + `spectral.c` | graph Laplacian `L = D - A` (`spectral.c:17-18`) | no |
| `lau-fluid-dynamics` | 200 | landed `navier_stokes.rs` | 1D Burgers (`:9-11`); 2D projection (`:115-120`) | discrete 1D/2D toy |
| `cfd-rs` | 200 | landed `navier_stokes.rs` | same 1D/2D teaching solvers (`:1-4`, `:122-127`) | discrete 1D/2D toy |
| `navier-stokes` | 404 | repo JSON | missing repository | dead name |
| `lattice-boltzmann-rs` | 404 | repo JSON | missing repository | dead name |
| `lbm` | 404 | repo JSON | missing repository | dead name |
| `d3q19` | 404 | repo JSON | missing repository | dead name |
| `d3q27` | 404 | repo JSON | missing repository | dead name |
| `ternary-q32` | 404 | repo JSON | missing repository | dead name |
| `lattice-climate` | 200 | README + `ising.py` | Ising `H = -J Σ s_i s_j - h Σ s_i` (`ising.py:12`) | no |
| `lau-penrose-growth` | 200 | `src/lib.rs` | Penrose / golden growth (`lib.rs:1-3`) | no |
| `quilt-cuda` | 200 | `quilt_graph.cu` | `STATUS: written, UNCOMPILED` (`:13`) | no |
| `cudaclaw-bridge` | 200 | `src/lib.rs` | PTX deploy types (`lib.rs:1-3`) | no |
| `gpu-nbody` | 404 | repo JSON | missing repository | dead name |
| `nbody-cuda` | 404 | repo JSON | missing repository | dead name |
| `leapfrog-integrator` | 404 | repo JSON | missing repository | dead name |
| `yoshida-integrator` | 404 | repo JSON | missing repository | dead name |
| `ising-model` | 404 | repo JSON | missing repository | dead name |
| `potts-model` | 404 | repo JSON | missing repository | dead name |

Adjacent landed tree, not one of the 61 lookups: `gpu-symplectic-integrator` CUDA N-body energy kernel (`conservation.cu:4-9`). That tree is N-body Hamiltonian mechanics, not NS.

## NS / continuum grep `[measured]`

Tokens: `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`. Case-insensitive.

- This-pass cache `live-r2-sibling-unread/`: **0** hits.
- Landed `live-r2/sibling-src/`: **0** hits.
- Beyond58 symplectic / Hamiltonian / `conservation-spectral-topology-c` bodies: **0** hits.
- `lattice-climate`, `quilt-cuda`, `gpu-sheaf-laplacian`: **0** hits.
- `Leray`: **0** hits in `lau-fluid-dynamics` and `cfd-rs`.

Hits sit only in the two already-audited fluid siblings:

```1:4:sources/audit/src/lau-fluid-dynamics/src/navier_stokes.rs
//! 1D and 2D Navier-Stokes equation solvers.
//!
//! Implements finite-difference discretization of the incompressible
//! Navier-Stokes equations for viscous fluid flow.
```

```115:120:sources/audit/src/lau-fluid-dynamics/src/navier_stokes.rs
/// 2D Navier-Stokes solver for incompressible flow on a staggered grid.
///
/// Uses the projection method (fractional step):
/// 1. Predict velocity (advection + diffusion)
/// 2. Solve pressure Poisson equation
/// 3. Correct velocity to be divergence-free
```

`cfd-rs` `src/navier_stokes.rs:1-4` and `:122-127` carry the same 1D/2D teaching text. Those files store discrete `f64` grids. They do not emit a continuum residual certificate.

## Sharpest cites `[verified-by-fetch]`

1. **Dead NS / LBM probe names.** `siblings.jsonl:46` is `navier-stokes` HTTP 404. Lines 47-50 are `lattice-boltzmann-rs`, `lbm`, `d3q19`, `d3q27`, all 404.
2. **Closest live NS objects remain the two fluid crates.** `lau-fluid-dynamics` `src/navier_stokes.rs:115-120` is a 2D staggered-grid projection stepper.
3. **Symplectic siblings are finite-dimensional Hamiltonian toys.** `symplectic-geometry` `src/lib.rs:8` stores `Vec<Vec<f64>>`. `:271` checks `Mᵀ J M = J`. `:391` is symplectic Euler.
4. **`lau-symplectic-topology` README:11 says the crate does not compute Floer homology of an actual Hamiltonian.** `src/floer.rs:3-5` repeats that generators are caller-supplied.
5. **Conservation trackers are trajectory energy drift.** `symplectic-opt` `src/conservation.rs:37` sets `tolerance: 0.01`. `symplectic-physics` `conservation.f90:27` records relative `|H-H0|/|H0|`.
6. **CUDA constraint kernels check integer ranges and Eisenstein norms.** `constraint-gpu-kernels` `src/check_kernel.cu:5-8` is `check_i8_kernel`. `src/norm_kernel.cu:3` states `N(a,b) = a² + ab + b²`. `flux-gpu` `exact_check_kernel.cu:18-20` checks `N` values against `M` constraints.
7. **Several GPU names are simulations or host wrappers.** `async-gpu-dispatch` `src/lib.rs:33` is `A simulated GPU`. `flux-vm-gpu` `src/batch.rs:3-4` is `the CPU simulation of what the CUDA kernel does`. `gpu-ternary-engine` `gpu_ternary.py:27-31` falls back unless PyTorch and CUDA are ready. `quilt-cuda` `src/quilt_graph.cu:13` is `UNCOMPILED`.
8. **`gpu-accelerator` lookup description disagrees with the live crate.** `siblings.jsonl` description is WebGPU / compute shaders. Live `Cargo.toml:6` and `src/lib.rs:1` say CUDA Graph and DPX wrappers.
9. **Eisenstein norm signs disagree across sibling CUDA files.** `constraint-gpu-kernels` uses `a² + ab + b²`. `flux-vm-gpu` `cuda/eisenstein.cuh:5` and `:41` use `a² - ab + b²`.
10. **`splat-room` README:13-14 says scaffold, no code yet.** The live HTML tree lists markdown only.

## Honesty notes `[verified-by-fetch]`

- `gpu-kernels` and `plato-gpu` README.md HTTP 404 sit beside live CUDA trees. Classification used the `.cu` files, not a missing README.
- `flux-isa-thor` is a live repository whose landed tree has no source files.
- `symplectic-opt-rs` Cargo name/version `symplectic-opt` 0.1.0 is a different crate identity from `SuperInstance/symplectic-opt` 0.1.3.
- CUDA / PTX kernels named above were not compiled or run. Throughput numbers in READMEs stay crate self-reports.
- `gpu-accelerator` `src/lib.rs` is a module re-export surface. `graph.rs` / `dpx.rs` were not fetched.

## Gaps

- `ESTATE-AUDIT.md` was not edited. It remains 256 lines.
- Tests were not re-run. GPU kernels were not compiled.
- `lau-symplectic-geometry` implementing modules other than `src/lib.rs` remain unread.
- `constraint-gpu-kernels` `drift_kernel.cu`, `eisenstein_kernel.cu`, and the other tree kernels besides `check_kernel.cu` / `norm_kernel.cu` remain unread.
- `flux-gpu` `sediment_kernel.cu` and `hyperbolic_kernel.cu` remain unread.
- `gpu-accelerator` CUDA wrapper modules remain unread.
- `gpu-experiments` `RESULTS.md` was listed on the live tree and not fetched.
- `bc-thor` remaining `src/*.cpp` files beyond `AIS.cpp` and `Angles.cpp` remain unread.
- Adjacent `gpu-symplectic-integrator` is cited from the landed metal-lattice tree and is outside the 61-name lookup set.
- Conservation-beyond58 source remains owned by the other worker. Spectral-extra was not reopened.
