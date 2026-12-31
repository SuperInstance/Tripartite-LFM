# METAL-SIBLING-REMAIN-AUDIT — unread metal / symplectic / GPU sibling names

Access date: 2026-12-30 local; fetch window `2026-12-31T05:47:12Z`–`06:14:02Z`. Lane: grok2. Cache: `sources/converge-20261230/metal-sibling-remain/`. Method: GitHub `repos/SuperInstance/<name>` and recursive trees; `raw.githubusercontent.com` bodies; User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. No GPU compile. HTTP 403 count: **0**. Status 0 count: **0**. Every live row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Prior inventory listed these names with `audit_hits=0`. This pass fetched README plus implementing source for the 24 live names, and reconfirmed the 12 prior 404 names with `repos/SuperInstance/<name>` only.

## Verdict `[verified-by-fetch]`

Live: **24 / 24** `repos/SuperInstance/<name>` HTTP 200. Dead reconfirm: **12 / 12** HTTP 404.

None of the fetched bodies certifies a continuum Navier–Stokes residual.

Case-insensitive scan of 725 fetched bodies (README, manifests, `.rs` / `.cu` / `.cuh` / `.py` / `.ts` / follow-up `.cpp` / `.hpp` / `.h`; excluding fetch logs and tree JSON):

| Token | Hits in fetched bodies |
|---|---|
| Navier | 0 |
| Stokes | 0 |
| Leray | 0 |
| incompressible | 0 |
| continuum | 0 |
| residual | 68 line hits in 26 files |

The `residual` hits are quilt-gpu-lab ML / fit / projection receipts and one `symplectic-opt` matrix-entry comment. None is an NS PDE residual.

## Dead-name reconfirm `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/<name>`. Status only. All 12 returned HTTP 404 with body `{"message":"Not Found",...}`. Window `2026-12-31T05:48:04Z`–`05:48:31Z`.

| Name | HTTP |
|---|---|
| `navier-stokes` | 404 |
| `lattice-boltzmann-rs` | 404 |
| `lbm` | 404 |
| `d3q19` | 404 |
| `d3q27` | 404 |
| `ternary-q32` | 404 |
| `gpu-nbody` | 404 |
| `nbody-cuda` | 404 |
| `leapfrog-integrator` | 404 |
| `yoshida-integrator` | 404 |
| `ising-model` | 404 |
| `potts-model` | 404 |

## Live family table `[verified-by-fetch]`

Repo and tree HTTP 200 for every live name. Per-file statuses are in `status.tsv` (786 lines including header). README 404s are recorded below.

| Name | Branch / lang | What fetched source actually computes |
|---|---|---|
| `gpu-ternary-engine` | main / Python | Ternary-strategy agent sim. `src/gpu_ternary_engine/gpu_ternary.py:77-79` sets fitness to `(strategies @ payoff_matrix).sum(axis=1)`. CUDA path is PyTorch tensors (`:159-165`) with NumPy fallback (`:150-157`). `pyproject.toml` 0.1.0. No `.cu` in the tree. |
| `lau-symplectic-geometry` | master / Rust | Host symplectic geometry: forms, Sp(2n), Hamiltonian fields, Euler / Störmer–Verlet (`src/lib.rs:1-15`, `src/integrators.rs:1-19`). Cargo 0.1.0. nalgebra f64. |
| `symplectic-geometry` | main / Rust | Zero-dep f64 symplectic matrices and quadratic Hamiltonians (`src/lib.rs:1-8`, `:314-323`). `src/main.rs:1-2` prints library-only. Cargo 0.1.0. |
| `ternary-hamiltonian` | master / Rust | Z₃ modular Hamiltonian steps on `{-1,0,+1}` (`src/lib.rs:1-24`, `:231-247`). Cargo 0.1.0. Discrete ternary dynamics, not a continuum PDE. |
| `splat-room` | main / Python | Glyph-grid experiments over room stills (`experiments/glyph_grid.py:1-8`). README:13 still says `scaffold, no code yet`. No Cargo / pyproject. No splat optimizer in the fetched `.py` set. |
| `quilt-gpu-lab` | main / Python | RTX 4050 ML experiment loop. `runner.py:1-7` claims QUEUE items; `guard.py:1-13` polls `nvidia-smi`. 526 `.py` bodies fetched HTTP 200. No root Cargo / pyproject. Residuals here are fit / ML / projection receipts. |
| `quilt-gpu-lab-witness` | main / null | Process-failure record only. Tree blobs: `LICENSE`, `README.md`. README:5-8 records a deleted local `play/quilt-gpu-lab` clone. |
| `gpu-kernels` | main / Cuda | FLUX INT8 constraint kernels. README.md HTTP 404 on main and master. `flux_production_v2.cu:1-16` is a WCET-bounded constraint engine. `exp52_temporal_constraints.cu:1-8` checks rate / deadband / persistence. |
| `gpu-accelerator` | master / Rust | CUDA Graph / DPX wrappers whose fetched engine returns constants. `src/engine.rs:30` `Processing stream (mock)`; `:51-64` `run_vad_graph` returns `speech_probability: 0.85` and `run_sentiment_graph` returns `valence: 0.3`. Cargo 0.1.0. |
| `async-gpu-dispatch` | master / Rust | Simulated GPU command queue. `src/lib.rs:1-4`, `:69-78` `execute_one` assigns canned microsecond times by priority. README:16 calls it a simulation. Cargo 0.1.0. |
| `constraint-gpu-kernels` | main / Cuda | Eisenstein norms and range checks. `src/norm_kernel.cu:3-12` computes `a² + ab + b²`. `src/check_kernel.cu:3-19` tests `val` in `[lo, hi]`. `src/drift_kernel.cu:4-7` iterates `value = value * factor + offset`. README:3 claims 341B constraints/s; kernels were not run. |
| `metal-profile` | master / TypeScript | Cloudflare Worker storing in-memory hardware profiles (`src/worker.ts:1-38`, `:52-53`). README:3 names bare-metal vessel profiling. No GPU code. |
| `metal-sentinel` | master / TypeScript | Cloudflare Worker with hardcoded device health (`src/worker.ts:1-8`, `:30-39`). README:3 names predictive maintenance. |
| `flux-isa-thor` | main / null | Empty of source. Tree blobs: `.gitignore`, `LICENSE`. README.md HTTP 404 on main and master. |
| `bc-thor` | main / null | Bridge Command 5.0 ship simulator (README:1-5). Follow-up fetched C++ water / ship bodies HTTP 200. `src/Water.cpp:17-18` uses an Irrlicht water scene node. `src/FFTWave.cpp:469-483` evaluates an FFT ocean height field. `src/Ship.cpp:70-75` estimates displacement from draught × beam × length × 1024 × 0.87. First-pass `.py` hits were vendored jsoncpp tests. |
| `context-lattice` | master / TypeScript | Cloudflare Worker KV context graph (`README.md:1-9`; `src/worker.ts:1-28` `ContextNode` / `Link` / join-meet traversal). |
| `lau-symplectic-agent` | main / Rust | Agents as Hamiltonian systems (`src/lib.rs:1-10`; `src/integrator.rs:1`). Cargo 0.1.0. `src/lib.rs:17-19` declares `contact`, `generating`, `reduction`; those three files are absent from the tree. |
| `lau-symplectic-topology` | master / Rust | Finite-dimensional capacities, Lagrangians, moment maps (`src/lib.rs:1-12`; `src/capacity.rs:1-7`). `src/floer.rs:1-5` says the crate does not solve Floer's equation. Cargo 0.1.1. |
| `symplectic-opt` | main / Rust | Symplectic / Hamiltonian training helpers. Cargo 0.1.3. `src/conservation.rs:37` default energy tolerance `0.01`. `src/symplectic.rs:57-60` comments matrix-entry residual for `M^T J M = J`. |
| `symplectic-opt-rs` | main / Rust | Same crate name `symplectic-opt` at Cargo 0.1.0 (`Cargo.toml:2-3`; `src/lib.rs:1-16`). nalgebra. Package-name collision with live `symplectic-opt` 0.1.3. |
| `gpu-experiments` | main / Cuda | FLUX constraint CUDA experiments. README.md HTTP 404 on main and master. `exp01_warp_shuffle.cu:1-16` warp-reduces `value < threshold`. `exp20_production_kernel.cu:1-7` packs INT8 bounds. `exp39_nuclear_constraints.cu:1-14` maps reactor bounds into INT8 range checks. |
| `plato-gpu` | main / Cuda | Multi-agent room sim. README.md HTTP 404. `plato-gpu.cu:1-3` `PLATO-GPU v2: Fixed Balance`. `:192-210` `sim_step` runs scripted agent actions in rooms. |
| `flux-gpu` | master / Cuda | FLUX constraint CUDA micro-kernels. `exact_check_kernel.cu:1-3` writes a 1-byte error mask per value. `batch_check_kernel.cu:1-4` maps fracture batches to CUDA blocks. `hyperbolic_kernel.cu:1-3` does Poincaré-ball distances. README:3 names RTX 4050 experiments; kernels were not run. |
| `flux-vm-gpu` | master / Rust | CPU FLUX constraint VM. Cargo 0.1.0 claims CUDA batching. Tree has `cuda/eisenstein.cuh` and no `.cu`. `src/batch.rs:3-4`: `This is the CPU simulation of what the CUDA kernel does`. `src/vm.rs:1-4` is a stack interpreter designed to map 1:1 to a CUDA thread. |

## HTTP notes `[verified-by-fetch]`

- Live repo lookups: 24 × HTTP 200. Live recursive trees: 24 × HTTP 200, `truncated=false` on every tree.
- README HTTP 404 (main, then master): `gpu-kernels`, `flux-isa-thor`, `gpu-experiments`, `plato-gpu`.
- `bc-thor` root README is the extensionless file `README` (HTTP 200).
- Follow-up `bc-thor` C++ / header fetches: 10 × HTTP 200, `2026-12-31T06:13:47Z`–`06:14:02Z`.
- No fetch in this pass returned HTTP 403 or status 0.

## Sharp cites `[verified-by-fetch]`

| Cite | What the line shows |
|---|---|
| `gpu-ternary-engine/src/gpu_ternary_engine/gpu_ternary.py:79` | Fitness is a payoff-matrix row sum, not a PDE residual. |
| `gpu-ternary-engine/src/gpu_ternary_engine/gpu_ternary.py:162-164` | Optional CUDA path is `torch.tensor(..., device="cuda")` matmul. |
| `ternary-hamiltonian/src/lib.rs:226-227` | Euler step is `p -= α·q (mod 3)`, `q += β·p (mod 3)`. |
| `splat-room/README.md:13` | README still says `scaffold, no code yet` while `experiments/glyph_grid.py` is present. |
| `quilt-gpu-lab/tools/proj_lattice.py:19-22` | Residual means `render + residual == genome`, a projection receipt. |
| `quilt-gpu-lab/experiments/qg1_residual.py:2` | `QG1-residual` localizes 28/1920 anchor misses. |
| `gpu-accelerator/src/engine.rs:59-64` | Sentiment graph returns the constants `0.3`, `0.6`, `0.4`. |
| `async-gpu-dispatch/src/lib.rs:73-78` | Simulated execute times are 50 / 100 / 200 / 500 µs by priority. |
| `constraint-gpu-kernels/src/norm_kernel.cu:11` | `out[idx] = av * av + av * bv + bv * bv`. |
| `flux-isa-thor` tree | Only `.gitignore` and `LICENSE`. |
| `bc-thor/src/Water.cpp:17-18` | Water surface is an Irrlicht scene node, not a fluid solver. |
| `bc-thor/src/FFTWave.cpp:469` | `cOcean::evaluateWavesFFT` builds an FFT height field. |
| `lau-symplectic-agent/src/lib.rs:17-19` | `pub mod contact/generating/reduction` with no matching tree files. |
| `lau-symplectic-topology/src/floer.rs:3-5` | Floer module does not solve Floer's equation. |
| `symplectic-opt/src/symplectic.rs:59` | Residual comment is matrix-entry tolerance for symplecticity. |
| `symplectic-opt-rs/Cargo.toml:2` | Package name `symplectic-opt`, version `0.1.0`. |
| `flux-vm-gpu/src/batch.rs:3-4` | Batch path is a CPU rayon simulation of a CUDA kernel. |
| `plato-gpu/plato-gpu.cu:192-194` | CUDA kernel steps agents in rooms. |
| `flux-gpu/exact_check_kernel.cu:2-3` | Each thread checks one value against constraints. |

## Gaps

- CUDA / GPU kernels were fetched and not compiled or run.
- `quilt-gpu-lab` `RESULTS.md`, `QUEUE.md`, and non-`.py` experiment artifacts were not fetched.
- `gpu-experiments/RESULTS.md` and `gpu-kernels/flux_embedded.h` were not fetched.
- `bc-thor` remaining C++ translation units beyond the water / ship follow-up set were not fetched.
- `lau-symplectic-agent` modules named in `src/lib.rs` but missing from the tree cannot be graded from source.
- Tests were not re-run.

## Seams

1. Constraint / FLUX CUDA names (`gpu-kernels`, `constraint-gpu-kernels`, `flux-gpu`, `gpu-experiments`) compute INT8 / Eisenstein / range checks. Receipts that cite them need a not-run note.
2. `flux-vm-gpu` and `gpu-accelerator` README / Cargo GPU language is stronger than the fetched implementing source: CPU rayon VM, and mock sentiment constants.
3. `bc-thor` water code is an Irrlicht / FFT ocean display for a ship simulator. It is the only live tree in this set with a water surface, and the fetched bodies contain none of the six NS tokens.
