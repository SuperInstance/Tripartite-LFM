# METAL-LATTICE-AUDIT-CHECK

Access: 2026-12-31T05:47Z. Parent re-read of `METAL-LATTICE-AUDIT.md` against saved bodies under `sources/metal-lattice-20261231/` and live HEAD JSON in `live-r2/heads/` and `live-r3/heads/`. Original left unchanged. Tests were not rerun. No GPU run. No git. One-lens evidence, not a Clay verdict.

Windows on disk: first named lookup `lookups/repo-lookups.jsonl` 2026-12-31T04:33:27Z–04:35:54Z; live-r2 HEAD `live-r2/lookups/heads.jsonl` 05:29:24Z–05:29:50Z; live-r2 crates `live-r2/lookups/crates.jsonl` 05:30:22Z–05:30:54Z; sibling lookup `live-r2/lookups/siblings.jsonl` 05:32:46Z–05:34:45Z; sibling README/`src/lib.rs` `live-r2/lookups/sibling-src.jsonl` 05:38:26Z–05:40:14Z; live-r3 named HEAD reconfirm `live-r3/lookups/all.jsonl` 05:42:25Z–05:43:56Z; `live-r3/lookups/cuda-fetch.txt` 05:45:22Z `src/cuda.rs` at `f797e5419441`.

HTTP 403 is recorded as 403. crates.io 404 bodies are `crate does not exist`. No crates.io 403 appears in the live-r3 crate files.

## Named 14 HTTP, HEAD, Cargo, crates.io `[verified-by-fetch]`

All 14 named GitHub lookups are HTTP 200 in the first-window headers, live-r2 repo lookups, and live-r3 `*.headers` (`HTTP/2.0 200 OK`). Live-r3 HEAD JSON prefixes match the named-14 table.

| Repo | GitHub | HEAD prefix | Cargo / crate | crates.io live-r3 |
|---|---|---|---|---|
| `thor-metal` | 200 | `b6585b0aea9d` | no `Cargo.toml` in cache | 404 |
| `lau-gpu-compute` | 200 | `f797e5419441` | 0.1.0 | 200, max 0.1.0 |
| `ternary-engine-q32` | 200 | `247867fb7eec` | 0.2.0, lib `ternary_engine` | 200, max 0.2.0 |
| `gguf-mmap` | 200 | `2bd48e03866a` | 0.3.0 | 200, max 0.3.0 |
| `gpu-symplectic-integrator` | 200 | `75d9692b5078` | no `Cargo.toml` in cache | 404 |
| `superinstance-gpu-compute` | 200 | `e943245a2f95` | 0.1.0 | 404 |
| `unoq-node` | 200 | `edbe49d0d259` | no `Cargo.toml` in cache | 404 |
| `deadband-link-unoq` | 200 | `faf6ed72bf60` | 0.1.0 | 200, max 0.1.0 |
| `lattice-hamiltonian` | 200 | `5acbb5245547` | 0.1.0 | 404 |
| `phi-lattice` | 200 | `e211c4aa9b57` | 0.6.4 | 200, max 0.6.4 |
| `weight-lattice` | 200 | `0aa394897d3e` | 0.1.1 | 200, max 0.1.1 |
| `bare-lattice` | 200 | `d3a6b522b290` | 0.2.3 | 200, max 0.2.3 |
| `splat-lattice` | 200 | `1803d507d5db` | 0.2.1 | 200, max 0.2.1 |
| `root-lattices` | 200 | `bc4175ca714c` | 0.1.3 | 200, max 0.1.3 |

Live-r2 HEAD prefixes match the same 12-character strings. Cached `src/*/Cargo.toml` versions match the Cargo column. crates.io tarball `Cargo.toml` versions match the published named crates.

## `lau-gpu-compute` HEAD, crates.io README:31, GitHub description `[verified-by-fetch]`

- Live-r3 HEAD JSON sha is `f797e5419441a4d48fc0718332b3cca17cd0fdcd`. Commit date `2026-12-31T05:02:14Z`. Parent sha `682583be457cb5299b24331245134de020dd3e59`. Message drops the “deploy on GPU” claim and states CPU-only execution. `sources/audit-metal.md` recorded the older HEAD `682583be457c`.
- Live-r3 repo JSON description: `GPU-shaped compute abstractions in Rust — tensors, kernels, work groups, and launch layouts, all executed on the CPU (no GPU backend ships here)`.
- Live-r2 `README.md:3` names CPU execution. `README.md:23` says nothing here talks to a GPU and every kernel runs through `Kernel::execute_cpu`. Live-r2 `src/lib.rs:3-6` matches. Live-r2 `src/device.rs:61-62` calls `kernel.execute_cpu`. Live-r2 `Cargo.toml:7` still says `GPU compute abstractions — tensor operations designed for parallel execution with CPU fallback`.
- crates.io 0.1.0 tarball `README.md:31`: `**Develop on CPU, deploy on GPU** — write and test kernels on CPU, then swap in a real GPU device`. First-window `src/lau-gpu-compute/README.md:31` is the same pre-remediation sentence.
- Live-r3 `src/cuda.rs:18-19` `linear` returns `self.x + self.y + self.z`. `flat_index` at `:28-29` is the block-linear index.

The live GitHub description and live README state CPU-only execution. The published 0.1.0 README still says deploy on GPU.

## Panic cites `[verified-by-fetch]`

| Cite in the note | Saved body |
|---|---|
| `lau-gpu-compute` `src/primitives.rs:12` production `panic!` | First-window, live-r2, and crates.io 0.1.0 copies all have `_ => panic!("Unknown reduce op: {}", op)` on line 12. |
| `ternary-engine-q32` `src/ring.rs:347`, `:399`, `:414` | All three are `panic!("unexpected {:?}", other)` inside `#[cfg(test)]` that starts at `src/ring.rs:271`. |
| `bare-lattice` `tests/router.rs:34`; `tests/cts.rs:88,94,103` | `router.rs:34` `panic!("slot 2 must be Max")`. `cts.rs:88`, `:94`, `:103` are test `unwrap_or_else` panics. |

`gguf-mmap` test panics at `tests/repack_real.rs:45`, `tests/repack.rs:190`, `tests/fixtures.rs:22,30` also match. Search of cached named `src/` for `TODO`, `FIXME`, `unimplemented!`, and `todo!` returned no hits. `gpu-symplectic-integrator` cached sources contain none of those tokens and no `panic!`.

## Honesty grades, as far as cached README/source support them

Scale used by the note: A names the object and limits and source matches; B core object is real with leftover README, version, description, or API drift; C opening claim does not match source. Grades below are source-read grades. Tests were not compiled.

- `thor-metal` A holds. README:3 names on-metal Thor measurements. `ulp-certificate/README.md:19` reports a half-ULP FP16 envelope. Same file `:147` says `PROVED: none`. `ulp-certificate/certificate.json:1072` is `"PROVED": []`. `thermal-determinism/REPORT.md:11-16` records 1,144 NVFP4 GEMM runs and 0 bit flips across Tj 45.06–73.25 °C at 1575 MHz; `:19-22` leaves the cross-clock question OPEN.
- `lau-gpu-compute` B holds. Live README and `src/lib.rs` state CPU-only execution. Cargo description, crates.io README:31, and `src/primitives.rs:12` remain.
- `ternary-engine-q32` B holds. README:11-13 still says `cargo add ternary-engine` and `31 tests`. Cargo name is `ternary-engine-q32` 0.2.0. Cached `#[test]` count is 60. RESULTS.md:3-6 is host-only. RESULTS.md:25 still says `31 tests pass`. README:30 says M33 runtime is unverified. `src/lib.rs:35-36` is `#![no_std]` and `#![forbid(unsafe_code)]`.
- `gguf-mmap` B holds. README:3 and `src/lib.rs:3-8` name the host GGUF reader, journal, and `/proc` live-edit. Cargo 0.3.0. README Validation still says 15 tests. README still headers `Scope (v0.1)`. crates.io 0.3.0 tarball README carries the same 15-test and v0.1 lines.
- `gpu-symplectic-integrator` C holds. README:3 sells CUDA symplectic N-body integrators with conservation tracking. README:25 calls `launch_batch_verlet_step`. Header `:61` exports `launch_batch_integrate`. `src/batch_integrate.cu:116-122` falls Yoshida batch back to Verlet. `src/stormer_verlet.cu:50-57` writes positions, `__syncthreads()`, then rereads other bodies. Launch at `:70-74` uses 256-thread blocks. `src/yoshida4.cu:125-134` states `__syncthreads` is block-local, then launches the same 256-thread grid. CI `:12` is the stub echo. Arithmetic is `float` / `float3`. `include/symplectic.cuh:8` is `G_CONST 1.0f`. Makefile:3 is `-arch=sm_89`. GitHub description and `AGENT.md:7` name leapfrog. The only `leapfrog` hit in the cached tree is `AGENT.md:7`. Last push `2026-06-08T23:44:12Z`.
- `superinstance-gpu-compute` B holds. README:3 says internal crate, not published. README:95 says `gpu` is disabled by default. Cargo.toml:19-20 `default = []`, `gpu = ["cudarc"]`. `src/kernel.rs:47`, `:51`, `:114` construct `GpuError::Kernel(...)`. `src/lib.rs:59-64` defines `KernelLoad` and `KernelLaunch`. Default `tests/buffer_tests.rs:16-23` asserts `NotAvailable`. crates.io 404.
- `unoq-node` B holds. README:3 names STM32U585 on Zephyr. `bin/deploy.sh:2` says compile + upload to the STM32U585. `bin/deploy.sh:8` default FQBN is `STMicroelectronics:stm32:GenG0`.
- `deadband-link-unoq` B holds. README:35-40 host table is naive 520 / 1,200 vs deadband 325 / 0. README:49-58 names serial 577674802 and `Not yet captured: the serial metrics.` `src/lib.rs:43` is `#![no_std]`. `tests/crosscheck.rs` pins 14 scripted decisions.
- `lattice-hamiltonian` C holds. README:3 names Ising and Potts on custom lattices. README:9 names triangular, hexagonal, and random topologies. `src/ising.rs:1-3` is a 2D square model. `src/potts.rs:16` is `size * size`. Grep of the cached tree for triangular / hexagonal / random hits the README, plus `monte_carlo.rs:67` `pseudo-random number generator`. `src/monte_carlo.rs:12-16` ignores the `new` temperature argument and sets `temperature: 1.0` and `steps_per_sweep: 0`. `src/ising.rs:97-100` binds `_e` then asserts `e.is_finite()`. `tests/integration.rs:27-31` only asserts `de.is_finite()`. CI runs `cargo test`. crates.io 404.
- `phi-lattice` B holds. README:18 pins 0.6.4, matching Cargo and crates.io. CHANGELOG 0.6.4 records the closed pentagon window. `src/window.rs:100-108` is a closed half-plane test with tolerance `1e-12 * max(1, radius)`. `src/window.rs:140-141` names Stokes’ theorem for the 2D window-indicator formula. Live GitHub description still carries `Loop-Breaking Attention & Memory`.
- `weight-lattice` B holds. `src/lib.rs:1-10` is a product lattice of weight observations. `src/lib.rs:82-83` is `#![no_std]` and `#![forbid(unsafe_code)]`. Cargo 0.1.1. README:145 still headers `Limits of 0.1.0`. RESULTS header is 0.1.0. CHANGELOG latest heading is 0.1.0. crates.io tarball README keeps `Limits of 0.1.0`. `tests/laws.rs:24-28` runs 5,000 rounds.
- `bare-lattice` B holds. README:3-8 matches the `no_std` CRDT / CAN-FD / seqlock kernel. `src/lib.rs:105-106` is `#![no_std]` and `#![forbid(unsafe_code)]`. Cargo 0.2.3. RESULTS.md:1 still headers `bare-lattice prototype`; RESULTS.md:3 still headers `0.2.0`.
- `splat-lattice` A holds. README:3-6 names A₂ quantization, conservation-budget pruning, and a snap trigger with certificate. `src/lib.rs:283-284` `certificate()` returns `self.delta / std::f64::consts::SQRT_2`. `snap_certificate_exact` at `src/lib.rs:516-525` checks `certificate() == delta/√2` and 10,000 snap distances `<= certificate + 1e-9`.
- `root-lattices` A holds. README:3-4 names checkable CVP certificates. README:13-16 states `i128` membership, f64 checks at `1e-9`, and fail-closed at 2^53. `src/lib.rs:1-4` matches. `CvpCertificate::verify` at `src/lib.rs:317`; scale guard `9_007_199_254_740_992.0` at `:325-327`. CHANGELOG 0.1.3 discloses the old f64 running-sum unsoundness.

Cached `#[test]` counts match the note: `lau-gpu-compute` 69 in first-window `src/`; `ternary-engine-q32` 60; `gguf-mmap` 38; `superinstance-gpu-compute` 13; `deadband-link-unoq` 1; `lattice-hamiltonian` 29; `phi-lattice` 143; `weight-lattice` 13; `bare-lattice` 57; `splat-lattice` 10; `root-lattices` 16; `thor-metal` 0; `unoq-node` 0. `gpu-symplectic-integrator` `tests/test_correctness.cu` has 10 `TEST(...)` macros. Kepler 10% band is `:100-101`. Verlet drift `< 1e-4` is `:142`. Yoshida drift `< 1e-5` is the `:146` title. 3-body `r > 100` fail is `:213`. Angular-momentum relative `< 1e-5` is `:261`. Reversibility `< 1e-3` is `:309`. Batch NaN check is `:341`. Bound-system `E < 0` is `:366`. 1000 bodies / 100 steps `< 100 ms` is `:414`. Force max error `< 1e-4` is `:446`.

## NS-consumable `[verified-by-fetch]`

NS-consumable: **no**.

None of the 14 named cached trees implements 3D incompressible Navier–Stokes on \(\mathbb{R}^3\) or \(\mathbb{T}^3\). Search of named cached sources for `NavierStokes3D`, `Grid3D`, `D3Q19`, and `incompressible` returned no hits. `root-lattices` is a CVP certificate. `splat-lattice` emits snap bound `delta/√2`. `thor-metal` writes `"PROVED": []`. Sibling `lau-fluid-dynamics` and `cfd-rs` returned HTTP 200 at 05:34Z and name Navier–Stokes in the GitHub description; the note leaves them in the fluids family and does not re-audit them here.

## Sibling section, HTTP 200 versus 404

The sibling section is present. Names below are exact lookups.

Live-r2 window 05:32:46Z–05:34:45Z, HTTP 200: `gpu-ternary-engine`, `constraint-hamiltonian`, `hnf-lattice`, `lau-symplectic-geometry`, `symplectic-physics`, `symplectic-geometry`, `ternary-hamiltonian`, `ternary-lattice`, `base60-lattice`, `crystal-lattice`, `hex-lattice-explorer`, `jev-lattice`, `syzygy-lattice`, `splat-room`, `quilt-gpu-lab`, `quilt-gpu-lab-witness`, `gpu-kernels`, `gpu-accelerator`, `async-gpu-dispatch`, `conservation-spectral-webgpu`, `constraint-gpu-kernels`, `gpu-sheaf-laplacian`, `metal-integration`, `metal-lathe`, `metal-profile`, `metal-sentinel`, `orations-metal`, `flux-isa-thor`, `bc-thor`, `lattice-crypto`, `penrose-lattice`, `memory-lattice`, `slackwater-lattice`, `context-lattice`, `lau-symplectic-agent`, `lau-symplectic-topology`, `symplectic-opt`, `symplectic-opt-rs`, `gpu-experiments`, `plato-gpu`, `flux-gpu`, `flux-vm-gpu`, `conservation-spectral-topology-c`, `lau-fluid-dynamics`, `cfd-rs`, `lattice-climate`, `lau-penrose-growth`, `quilt-cuda`, `cudaclaw-bridge`. Saved 200 JSON bodies carry repo metadata. `memory-lattice` `pushed_at` is `2026-12-31T03:41:52Z`. `cfd-rs` `pushed_at` is `2026-12-31T05:07:01Z`.

Same window, HTTP 404: `navier-stokes`, `lattice-boltzmann-rs`, `lbm`, `d3q19`, `d3q27`, `ternary-q32`, `gpu-nbody`, `nbody-cuda`, `leapfrog-integrator`, `yoshida-integrator`, `ising-model`, `potts-model`. Saved JSON is `"status": "404"`.

Earlier 04:33Z–04:35Z window, HTTP 200 and still used for names not re-queried at 05:32Z: `quilt-metal`, `metal-cli`, `ternary-tensor-parallel`, `nvfp4-codec`, `cudaclaw`, `gridclaw`, `eisenstein`, `deadband-link`, `lau-math-cuda`, `conservation-spectral-cuda`, `phi-address`, `weight-journal`, `bare-metal-plato`, `ternary-engine`, `fleet-cert`, `fidelity-cert`, `determinism-cert`. First-window headers for those names are `HTTP/2.0 200 OK`. Later sibling-src fetches of README for `quilt-metal`, `metal-cli`, `cudaclaw`, `lau-math-cuda`, `conservation-spectral-cuda`, `nvfp4-codec`, `ternary-tensor-parallel`, `eisenstein`, and `phi-address` returned 200.

Earlier 04:33Z–04:35Z window, HTTP 404, first-window headers `HTTP/2.0 404 Not Found`: `lattice-phase`, `aperiodic-kernel`, `unoq-lab`, `gpu-compute`, `symplectic-integrator`, `hamiltonian-lattice`, `lattice-boltzmann`, `splat-weave`, `gpu-symplectic`, `superinstance-gpu`, `metal-gpu`, `thor-gpu`, `unoq`, `lattice-boltzmann-3d`, `hamiltonian`, `splat-lattice-rs`, `weight-lattice-rs`, `gpu-compute-rs`, `lau-gpu`, `symplectic`, `lattice-hamiltonian-rs`, `nvfp4-gemm`, `gpu-navier-stokes`, `navier-stokes-gpu`, `lattice-ns`, `ns-lattice`, `metal-ns`, `gpu-fluid`, `lau-gpu-fluid`, `symplectic-gpu`, `gpu-integrator`, `hamiltonian-gpu`, `lattice-gpu`, `splat-gpu`, `weight-gpu`, `bare-lattice-rs`, `root-lattice`, `root-lattices-rs`, `phi-lattice-rs`, `ternary-engine-q16`, `gguf-mmap-rs`. `ternary-q32` first returned ERR at 04:35:39Z; the 05:34:26Z retry returned 404.

The 04:38:07Z–04:39:06Z `lookups/sibling-lookups.jsonl` pass recorded HTTP 403 for the later sibling names, including `navier-stokes`, `d3q19`, and `gpu-ternary-engine`. First-window `repos/*.headers` for those 50 names are `HTTP/2.0 403 Forbidden`. Those 403s are rate-limit or forbidden responses. The later live-r2 window is the 200/404 record the note uses.

Sibling file fetches that the note records as 404 match `live-r2/lookups/sibling-src.jsonl`: `gpu-kernels` README 404 and `src/lib.rs` 404; `plato-gpu` README 404 and `src/lib.rs` 404; `penrose-lattice` `src/lib.rs` 404; `lau-math-cuda` `src/lib.rs` 404; `conservation-spectral-cuda` `src/lib.rs` 404. Cached 404 bodies are the two-byte or short `404` files.

Fetched sibling README/`src/lib.rs` openings used by the note: `constraint-hamiltonian` README:3-5 sells Störmer-Verlet constraint dynamics; `src/lib.rs:3-6` repeats the conserved-Hamiltonian claim. `hnf-lattice` README names exact HNF with `i128`. `gpu-ternary-engine` GitHub description is `GPU-accelerated backend for ternary agent simulation`. `constraint-gpu-kernels` description claims `341B constr/s on RTX 4050`. `flux-gpu` description claims `24.9B checks/sec on RTX 4050`.

## Disagreements, unsmoothed

- The note cites `gguf-mmap` `README:197` for `15 tests`. Saved `src/gguf-mmap/README.md:197` is blank. Line 196 is `## Validation`. Line 198 is `- 15 tests: golden in-memory GGUF construction/parsing, exhaustive f16↔f32`.
- The note cites `splat-lattice` `README:47` for the hard-budget disclosure. Saved `README.md:47` is `exact certificate \`delta/√2\` (speed/budget-independent *when every`. The hard-budget sentence is line 48: `crossing is served*; a hard budget breaks it). Snap loses mean PSNR at`.
- The note cites `lattice-hamiltonian` `src/transfer.rs:3-4` as a 1D Ising transfer matrix. Saved line 3 is `/// Transfer matrix for the 1D Ising model.` Line 4 is blank. Line 5 is the `T_{s_i, s_{i+1}}` formula. File line 1 still says `1D/2D lattices`.
- The note says `i128` appears in `ternary-engine-q32` `src/` only inside `#[cfg(test)]` oracles and cites `src/pull.rs:587`, `:620-624`. Saved `pull.rs:587` is `#[cfg(test)]`. The i128 oracle comment and types are `:620-624`, and i128 also appears at `:646` and `:648` inside the same test module. The token `i128` also appears in non-test comments at `src/q32.rs:1`, `src/q32.rs:19`, `src/lib.rs:5`, and `src/hash.rs:6`.
- Live-r2 re-saved only `lau-gpu-compute` `README.md`, `Cargo.toml`, `src/lib.rs`, `src/device.rs`, and `src/primitives.rs`. Those five files contain 17 `#[test]` attributes. The note’s count of 69 matches first-window `src/lau-gpu-compute/` and live-r2 README:490 / `:520`. The live-r2 cache does not re-save the other seven source modules.
- Live-r3 HTTP `Date` headers for five named repos sit one second earlier than the jsonl / note recheck clocks: `ternary-engine-q32` header `05:42:34 GMT` versus jsonl `05:42:35Z`; `gguf-mmap` `05:42:40` versus `05:42:41Z`; `unoq-node` `05:42:53` versus `05:42:54Z`; `bare-lattice` `05:43:09` versus `05:43:10Z`; `root-lattices` `05:43:17` versus `05:43:18Z`. Status remains 200. HEAD prefixes remain the table values.

## Verdict

The named-14 HTTP 200 record, live-r3 HEAD prefixes, Cargo versions, and crates.io versions hold. `lau-gpu-compute` HEAD `f797e5419441` holds. crates.io 0.1.0 README:31 still says deploy on GPU, against the live GitHub CPU-only description. The three requested panic cites hold. Honesty grades A/B/C hold as far as the cached README and source support them. NS-consumable remains no. Sibling HTTP 200 versus 404 names hold on the later windows; the earlier 403 sibling pass is 403. The off-by-one README and `transfer.rs` cites, the `i128` token/range cite, the incomplete live-r2 `lau-gpu-compute` source save, and the one-second Date skew stay on this check. The original note was not edited.

commit-safe: no
