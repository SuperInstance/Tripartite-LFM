# METAL-LATTICE-AUDIT — metal runtimes, MCU remakes, lattice crates

Access date: 2026-12-30. Lane: grok2. Live recheck windows: 2026-12-31T04:33:27Z–04:35:54Z (first named lookup), 05:26:57Z–05:40:15Z (HEAD, crates.io, sibling lookup, sibling README/`src/lib.rs`), and 05:42:22Z–05:45:22Z (named HEAD reconfirm plus `lau-gpu-compute` `src/cuda.rs` at `f797e5419441`). Method: `gh api repos/SuperInstance/<name>` exact lookup, default-branch commit, and contents. crates.io API and static tarballs with User-Agent `grok-desk-research/1.0`. No clones. No git. No `cargo test`. No `nvcc`. No GPU run. One-lens evidence, not a Clay verdict.

`[verified-by-fetch]` marks files read in this pass from the cache under `sources/metal-lattice-20261231/`. Test counts are `#[test]` attributes in that cache, not a rerun.

Prior notes already on disk, read so this file does not repeat them as a first look: `ESTATE-AUDIT.md`, `sources/audit-metal.md`, `HODGE-AUDIT.md`, `SPECTRAL-AUDIT.md`, `ENCLOSURE-AUDIT.md`, `LATTICE-METAL-AUDIT.md`, `LATTICE-REMAIN-AUDIT.md`, `CUDA-METAL-EXTRA-AUDIT.md`, `ESTATE-HONESTY.md`. The delta here is the symplectic / `lattice-hamiltonian` / `superinstance-gpu-compute` honesty pass, plus the `lau-gpu-compute` README remediation at 2026-12-31T05:02:14Z.

## Verdict `[verified-by-fetch]`

All 14 named repos returned HTTP 200. None implements 3D incompressible Navier–Stokes on \(\mathbb{R}^3\) or \(\mathbb{T}^3\). The family is GPU measurement, CPU/GPU harnesses, MCU remakes, host lattice math, CRDT join state, or a quantization certificate. `gpu-symplectic-integrator` is a CUDA N-body gravity runtime on `float3`. `root-lattices` is a CVP certificate. `splat-lattice` emits a snap bound `delta/√2`. `thor-metal` records measured ULP and thermal envelopes and writes `"PROVED": []`.

NS-consumable: **no**.

## Honesty scale

Same A/B/C scale as `ESTATE-HONESTY.md`. A: README names the object and its limits, and source matches. B: the core object is real, with leftover README, version, description, or API drift. C: the opening claim does not match the source. Tests were not rerun, so grades are source-read grades.

## Named 14 `[verified-by-fetch]`

Live HEAD reconfirm 2026-12-31T05:42:25Z–05:43:19Z. crates.io 05:43:20Z–05:43:56Z.

| Repo | GitHub | HEAD | Cargo / crate | crates.io | Honesty | Arithmetic | Certificate or runtime | 3D NS |
|---|---|---|---|---|---|---|---|---|
| `thor-metal` | 200 | `b6585b0aea9d` | no crate | 404 | A | CUDA FP16/FP32/NVFP4/FP8; host FP64 anchors | GPU measurement tree; ULP/thermal envelopes | no |
| `lau-gpu-compute` | 200 | `f797e5419441` | 0.1.0 | 0.1.0 | B | host `f32` tensors | CPU executor; GPU-shaped layouts | no |
| `ternary-engine-q32` | 200 | `247867fb7eec` | 0.2.0, lib `ternary_engine` | 0.2.0 | B | Q32.32 on 32-bit limbs | MCU-targeted inference core; M33 runtime unverified | no |
| `gguf-mmap` | 200 | `2bd48e03866a` | 0.3.0 | 0.3.0 | B | host bytes, f16/bf16 decode | host GGUF reader / journal / `/proc` live-edit | no |
| `gpu-symplectic-integrator` | 200 | `75d9692b5078` | no crate | 404 | C | CUDA `float` / `float3` | GPU N-body runtime | no |
| `superinstance-gpu-compute` | 200 | `e943245a2f95` | 0.1.0 | 404 | B | `f32`/`f64` buffers | CUDA harness behind feature `gpu` | no |
| `unoq-node` | 200 | `edbe49d0d259` | no crate | 404 | B | shell / Arduino | MCU deploy scripts | no |
| `deadband-link-unoq` | 200 | `faf6ed72bf60` | 0.1.0 | 0.1.0 | B | integer telemetry | C++ header + `no_std` Rust mirror | no |
| `lattice-hamiltonian` | 200 | `5acbb5245547` | 0.1.0 | 404 | C | host `f64` | 2D Ising/Potts toy | no |
| `phi-lattice` | 200 | `e211c4aa9b57` | 0.6.4 | 0.6.4 | B | host `f64` + exact \(\mathbb{Z}[\varphi]\) | host quasicrystal math | no |
| `weight-lattice` | 200 | `0aa394897d3e` | 0.1.1 | 0.1.1 | B | CRDT join cells | weight-observation lattice | no |
| `bare-lattice` | 200 | `d3a6b522b290` | 0.2.3 | 0.2.3 | B | `u32` join cells | `no_std` CRDT / CAN-FD | no |
| `splat-lattice` | 200 | `1803d507d5db` | 0.2.1 | 0.2.1 | A | host `f64` | A₂ quantizer; snap certificate `delta/√2` | no |
| `root-lattices` | 200 | `bc4175ca714c` | 0.1.3 | 0.1.3 | A | `f64` coords; `i128` membership | CVP certificate | no |

`lau-gpu-compute` HEAD moved during this audit from `682583be457c` (recorded in `sources/audit-metal.md`) to `f797e5419441` at 2026-12-31T05:02:14Z. Commit subject: honest README remediation, drop the “deploy on GPU” claim, state CPU-only execution. GitHub description at the 05:42Z reconfirm: “all executed on the CPU (no GPU backend ships here)”. The crates.io 0.1.0 tarball README still says “Develop on CPU, deploy on GPU” (`crates-src/lau-gpu-compute-0.1.0/.../README.md:31`). The older cache `src/lau-gpu-compute/README.md` is that pre-remediation text.

## Panic / TODO / unimplemented `[verified-by-fetch]`

Search of the cached named sources for `TODO`, `FIXME`, `unimplemented!`, `todo!`, and `panic!`:

| Location | Kind | Notes |
|---|---|---|
| `lau-gpu-compute` `src/primitives.rs:12` | production `panic!` | `_ => panic!("Unknown reduce op: {}", op)`. Still present at live HEAD `f797e5419441`. |
| `ternary-engine-q32` `src/ring.rs:347`, `:399`, `:414` | `panic!` | Inside `#[cfg(test)]` starting at `src/ring.rs:271`. |
| `bare-lattice` `tests/router.rs:34`; `tests/cts.rs:88,94,103` | test `panic!` | Test failure paths. |
| `gguf-mmap` `tests/repack_real.rs:45`; `tests/repack.rs:190`; `tests/fixtures.rs:22,30` | test `panic!` | Test failure paths. |

No `TODO`, `FIXME`, `unimplemented!`, or `todo!` in the fetched named sources. `gpu-symplectic-integrator` sources contain none of those tokens. `lattice-hamiltonian` `src/ising.rs:99-100` binds `_e` and then asserts `e.is_finite()`, which is an unbound name in the fetched test. Tests were not compiled this pass.

## What tests assert `[verified-by-fetch]`

Counts are `#[test]` in the cached tree. CUDA tests in `gpu-symplectic-integrator` are `TEST(...)` macros, not Rust `#[test]`. None of these suites was rerun.

| Repo | Count | What the fetched tests assert |
|---|---|---|
| `thor-metal` | 0 Rust tests | Experiment reports and JSON certificates, not a unit suite. |
| `lau-gpu-compute` | 69 | Tensor ops, CPU device availability, simulated-GPU name/units, kernel map/reduce, buffers, prefix sum, radix sort, SIMD, SPIR-V builder, CUDA layout IDs, agent softmax. README proving-ground note: 69 passed on 2026-12-29. |
| `ternary-engine-q32` | 60 | Q32 oracle, ternary matvec, golden DELTA_SLOT bytes, FNV negative controls, wire/ring/pull. README and RESULTS still say 31 tests. |
| `gguf-mmap` | 38 | Golden parse, f16 round-trip, journal patch/undo, repack gates. README Validation still says 15 tests. |
| `gpu-symplectic-integrator` | 10 CUDA tests in `tests/test_correctness.cu` | Kepler radius within 10% (`:100-101`); Verlet energy drift `< 1e-4`; Yoshida drift `< 1e-5`; 3-body `r < 100`; angular-momentum relative `< 1e-5`; reversibility error `< 1e-3`; batch no NaN; bound-system `E < 0`; 1000 bodies / 100 steps `< 100 ms`; force max error `< 1e-4`. These are numerical thresholds, not a symplectic proof. |
| `superinstance-gpu-compute` | 13 | Default build: `GpuBuffer::alloc` returns `NotAvailable` (`tests/buffer_tests.rs:16-23`); zero-length buffer is `InvalidArgument`. GPU round-trips are `#[cfg(feature = "gpu")]` and skip when no device is present. |
| `unoq-node` | 0 | Shell deploy package. |
| `deadband-link-unoq` | 1 | `tests/crosscheck.rs` pins 14 scripted decisions of the Rust mirror to the C++ header. |
| `lattice-hamiltonian` | 29 | Several tests assert finiteness or magnetization bounds. `tests/integration.rs:27-31` `test_ising_delta_energy_symmetric` only asserts `de.is_finite()`. CI workflow runs `cargo test`. |
| `phi-lattice` | 143 | Window, P3 tiling, invariants, parity. |
| `weight-lattice` | 13 | `tests/laws.rs` runs 5,000 rounds of byte-level join laws plus digest monotony and count monotony. |
| `bare-lattice` | 57 | Exhaustive join-semilattice laws over a 12-value `u32` domain, frame codec, seqlock snapshot. |
| `splat-lattice` | 10 | `snap_certificate_exact` (`src/lib.rs:516-525`) checks `certificate() == delta/√2` and 10,000 snap distances `<= certificate + 1e-9`. |
| `root-lattices` | 16 | CVP agreement, E8 deep hole, and `tests/p253_cert_soundness.rs` pins the old f64-sum membership bug at 2^53. |

## Per-repo README vs source

### `thor-metal` — honesty A `[verified-by-fetch]`

README:3: “On-metal experiments on the Jetson Thor (Blackwell sm_110a, 122 GiB unified memory, CUDA 13.5). … every claim here is a measurement with its raw log.” `ulp-certificate/README.md:19` reports a half-ULP FP16 arithmetic envelope. Same file `:147`: “**PROVED:** none (everything below is measured on one box/stack/shape; no theorem claimed).” `ulp-certificate/certificate.json` schema `ulp-envelope-certificate/v1`; `:1072` `"PROVED": []`. `thermal-determinism/REPORT.md:11-16` records 1,144 NVFP4 GEMM runs and 0 bit flips across Tj 45.06–73.25 °C, with GPU clocks fixed at 1575 MHz; `:19-22` leaves the cross-clock question OPEN. `RESULTS.md` is absent; reports live per directory. GPU measurement tree, not a crate, not 3D NS. `sources/audit-metal.md` already recorded this HEAD.

### `lau-gpu-compute` — honesty B `[verified-by-fetch]`

Live README:3: “GPU-shaped compute abstractions — tensors, kernels, work groups, and launch layouts, all executed on the CPU.” README:23: “nothing here talks to a GPU: every kernel runs on the CPU through `Kernel::execute_cpu`.” `src/lib.rs:3-6` matches. `src/device.rs:61-62` `CpuDevice::execute` calls `kernel.execute_cpu(input)`. `ComputeDevice::SimulatedGpu` stores name/memory/compute_units and is not a `GpuDevice` impl (`src/device.rs:69-86`). Live `src/cuda.rs:18-19` `CudaThread::linear` returns `self.x + self.y + self.z`; `flat_index` at `:28-29` is the block-linear index. Cargo description still reads “GPU compute abstractions — tensor operations designed for parallel execution with CPU fallback” (`Cargo.toml:7`). crates.io 0.1.0 README:31 still says “Develop on CPU, deploy on GPU”. Production panic at `src/primitives.rs:12`. Host `f32` CPU runtime. Not a certificate. Not 3D NS.

### `ternary-engine-q32` — honesty B `[verified-by-fetch]`

README:11-13 still says `cargo add ternary-engine` and “31 tests”. Cargo name is `ternary-engine-q32` version 0.2.0. Fetched `#[test]` count is 60. RESULTS.md:3-6: host-only; “Nothing was uploaded, flashed, or executed on hardware.” RESULTS.md:25 still says “31 tests pass”. README:30: “Runtime on the physical UNO Q M33 silicon is **unverified** (board offline; no qemu).” `src/lib.rs:35-36`: `#![no_std]`, `#![forbid(unsafe_code)]`. Q32.32 on 32-bit limbs. `i128` appears in `src/` only inside `#[cfg(test)]` oracles (`src/pull.rs:587`, `:620-624`). MCU-targeted inference core, not a GPU runtime, not a PDE certificate, not 3D NS.

### `gguf-mmap` — honesty B `[verified-by-fetch]`

README:3: host GGUF reader, witnessed undo journal, live-edit of a running llama.cpp process. `src/lib.rs:3-8` matches, including `/proc/<pid>/maps` and `/proc/<pid>/mem`. Cargo 0.3.0. README:197 still says “15 tests”. README:208 still headers “Scope (v0.1)” while 0.3.0 adds a validated repack writer (README:17-19). crates.io 0.3.0 tarball README carries the same 15-test and v0.1 scope lines. Host `std` crate. Not a GPU kernel. Not 3D NS.

### `gpu-symplectic-integrator` — honesty C `[verified-by-fetch]`

See the overstated-claim section. CUDA N-body gravity on `float3`, `G_CONST 1.0f` (`include/symplectic.cuh:8`). Makefile:3 `-arch=sm_89`. GitHub description: “Verlet, leapfrog, and higher-order methods on GPU”. `AGENT.md:7` repeats leapfrog. The only `leapfrog` hit in the fetched tree is `AGENT.md:7`. Source exports Euler, Störmer-Verlet, Yoshida-4, and batch integrate. GPU runtime. crates.io 404. Not a certificate. Not 3D NS. Last push 2026-06-08T23:44:12Z.

### `superinstance-gpu-compute` — honesty B `[verified-by-fetch]`

README:3: “Internal crate, not published to crates.io.” README:95: `gpu` feature disabled by default; GPU ops return `NotAvailable`. Cargo.toml:19-20 `default = []`, `gpu = ["cudarc"]`. `src/fallback.rs` returns status strings, not a CPU compute path. `src/kernel.rs:47`, `:51`, and `:114` construct `GpuError::Kernel(...)`. `src/lib.rs:59-64` defines `KernelLoad` and `KernelLaunch`; there is no `Kernel` variant. A `--features gpu` build of the fetched `kernel.rs` would not compile against that enum. Default tests assert `NotAvailable`. CUDA harness. crates.io 404. Not 3D NS.

### `unoq-node` — honesty B `[verified-by-fetch]`

README:3 names STM32U585 on Zephyr. `bin/deploy.sh:2` says compile + upload to the STM32U585. `bin/deploy.sh:8` default FQBN is `STMicroelectronics:stm32:GenG0`, with the comment “adjust per board variant”. Shell deploy package. crates.io 404. Not 3D NS.

### `deadband-link-unoq` — honesty B `[verified-by-fetch]`

README:35-40 publishes a host table (naive 520 packets / 1,200 dropped vs deadband 325 / 0). README:49-58: bench flashed on Uno Q serial 577674802; “**Not yet captured: the serial metrics.**” `src/lib.rs:43` `#![no_std]`. `tests/crosscheck.rs:11-40` pins 14 scripted decisions. MCU remake of a telemetry queue. Not 3D NS.

### `lattice-hamiltonian` — honesty C `[verified-by-fetch]`

README:3: “Ising and Potts models on custom lattices”. README:9: “define arbitrary lattice topologies (2D grid, triangular, hexagonal, random)”. `src/ising.rs:1-3` is a 2D square Ising model, `size * size` spins. `src/potts.rs:16` is the same square `size * size`. `src/transfer.rs:3-4` is a 1D Ising transfer matrix. Grep of the fetched tree for triangular / hexagonal / random lattice hits only the README. `src/monte_carlo.rs:12-16` `MetropolisSampler::new(temperature)` ignores the argument and sets `temperature: 1.0` and `steps_per_sweep: 0`; temperature is applied only by `with_temperature`. `src/ising.rs:97-100` `test_energy` binds `_e` then asserts `e.is_finite()`. CI runs `cargo test`. crates.io 404. Stat-mech toy. `LATTICE-REMAIN-AUDIT.md` already classified it as an Ising/Potts toy. Not 3D NS.

### `phi-lattice` — honesty B `[verified-by-fetch]`

README:18 pins 0.6.4, matching Cargo and crates.io. CHANGELOG 0.6.4 records the closed pentagon window. `src/window.rs:100-108` is a closed half-plane test with tolerance `1e-12 * max(1, radius)`. `src/window.rs:140-141` mentions Stokes’ theorem for the 2D window-indicator Fourier formula; that is a polygon integral in \(\mathbb{R}^2\), not Navier–Stokes. GitHub description still carries “Loop-Breaking Attention & Memory” slogans. Host lattice math. `LATTICE-METAL-AUDIT.md` already recorded 0.6.4. Not 3D NS.

### `weight-lattice` — honesty B `[verified-by-fetch]`

`src/lib.rs:1-10` is a product lattice of weight observations. `src/lib.rs:82-83` `#![no_std]`, `#![forbid(unsafe_code)]`. Cargo 0.1.1. README:145 still headers “Limits of 0.1.0”. RESULTS header is 0.1.0. CHANGELOG latest heading is 0.1.0. crates.io tarball README keeps “Limits of 0.1.0”. `tests/laws.rs:24-28` runs 5,000 rounds. CRDT join of observations. `LATTICE-REMAIN-AUDIT.md` already noted the 0.1.0 limits header. Not 3D NS.

### `bare-lattice` — honesty B `[verified-by-fetch]`

README:3-8 matches the `no_std` CRDT / CAN-FD / seqlock kernel. `src/lib.rs:105-106` `#![no_std]`, `#![forbid(unsafe_code)]`. Cargo 0.2.3. RESULTS.md:1 still headers “bare-lattice prototype”; RESULTS.md:3 still headers “0.2.0”. Join-semilattice MCU kernel. `LATTICE-REMAIN-AUDIT.md` already recorded 0.2.3. Not 3D NS.

### `splat-lattice` — honesty A `[verified-by-fetch]`

README:3-6 names A₂ quantization, conservation-budget pruning, and a snap trigger with certificate. README:47 discloses that a hard budget breaks the bound. `src/lib.rs:283-284` `certificate()` returns `self.delta / std::f64::consts::SQRT_2`. Host `f64`. Quantization / snap certificate for Gaussian-splat updates. Not a GPU runtime. Not 3D NS.

### `root-lattices` — honesty A `[verified-by-fetch]`

README:3-4 names checkable CVP certificates. README:13-16 states `i128` membership, f64 checks at `1e-9`, and fail-closed at 2^53. `src/lib.rs:1-4` matches. `CvpCertificate::verify` at `src/lib.rs:317`; scale guard `9_007_199_254_740_992.0` at `:325-327`. CHANGELOG 0.1.3 discloses the old f64 running-sum unsoundness. `SPECTRAL-AUDIT.md` and `ESTATE-AUDIT.md` already recorded this crate as a lattice CVP checker, not an NS certificate. Not 3D NS.

## Single most overstated claim `[verified-by-fetch]`

`gpu-symplectic-integrator` README.md:3:

> CUDA symplectic integrators for N-body gravitational systems — Euler, Störmer-Verlet, and 4th-order Yoshida with energy and angular momentum conservation tracking.

Against the fetched source:

- README.md:25 calls `launch_batch_verlet_step(...)`. `include/symplectic.cuh:61` exports `launch_batch_integrate`. The quick-start name is absent from the header.
- `src/batch_integrate.cu:116-122`: `INTEGRATOR_YOSHIDA` falls back to `batch_verlet_kernel`, with the comment “Yoshida for batch not implemented in single-kernel form”.
- `src/stormer_verlet.cu:50-57` writes each body’s new position, then `__syncthreads()`, then rereads other bodies’ positions. `launch_stormer_verlet_step` (`:70-74`) uses `blockSize = 256` and `gridSize = (N + blockSize - 1) / blockSize`. `__syncthreads` synchronizes one block.
- `src/yoshida4.cu:125-134` states that `__syncthreads` only syncs within a block and that multi-block correctness needs cooperative groups, then launches `yoshida4_step_kernel<<<gridSize, blockSize>>>` with the same 256-thread grid. The kernel itself `__syncthreads` after each drift (`:77`, `:84`, `:91`, `:98`, `:105`, `:112`) and then reads other bodies’ positions.
- `.github/workflows/ci.yml:12` is `echo "No CI configured — customize per project requirements"`.
- Arithmetic is `float` / `float3`. Tests in `tests/test_correctness.cu` assert a 10% Kepler radius band, energy-drift thresholds, and force agreement within `1e-4`. They do not check a symplectic form.
- GitHub description and `AGENT.md:7` name leapfrog. The fetched `.cu` / `.cuh` sources contain no leapfrog integrator.

The opening sentence sells a symplectic conservation runtime. The fetched kernels race across blocks, the advertised batch entry point is missing, batch Yoshida is Verlet, and CI does not compile or run the tests.

## Live / 404 table

### Named 14 — GitHub 200, crates.io as listed

| Name | GitHub | crates.io | Recheck UTC |
|---|---|---|---|
| `thor-metal` | 200 | 404 | 2026-12-31T05:42:25Z / 05:43:20Z |
| `lau-gpu-compute` | 200 | 200, 0.1.0 | 05:42:30Z / 05:43:22Z |
| `ternary-engine-q32` | 200 | 200, 0.2.0 | 05:42:35Z / 05:43:23Z |
| `gguf-mmap` | 200 | 200, 0.3.0 | 05:42:41Z / 05:43:24Z |
| `gpu-symplectic-integrator` | 200 | 404 | 05:42:46Z / 05:43:26Z |
| `superinstance-gpu-compute` | 200 | 404 | 05:42:48Z / 05:43:27Z |
| `unoq-node` | 200 | 404 | 05:42:54Z / 05:43:28Z |
| `deadband-link-unoq` | 200 | 200, 0.1.0 | 05:42:56Z / 05:43:29Z |
| `lattice-hamiltonian` | 200 | 404 | 05:43:00Z / 05:43:29Z |
| `phi-lattice` | 200 | 200, 0.6.4 | 05:43:02Z / 05:43:30Z |
| `weight-lattice` | 200 | 200, 0.1.1 | 05:43:05Z / 05:43:32Z |
| `bare-lattice` | 200 | 200, 0.2.3 | 05:43:10Z / 05:43:33Z |
| `splat-lattice` | 200 | 200, 0.2.1 | 05:43:15Z / 05:43:35Z |
| `root-lattices` | 200 | 200, 0.1.3 | 05:43:18Z / 05:43:56Z |

Named GitHub 404s this pass: none.

### Exact sibling lookups, HTTP 200

Window 2026-12-31T05:32:46Z–05:34:34Z unless noted. Metadata only unless a README or `src/lib.rs` was fetched into `live-r2/sibling-src/`. Unread sibling bodies are not `[verified-by-fetch]` source grades.

| Name | Language | Note |
|---|---|---|
| `gpu-ternary-engine` | Python | README fetched. GitHub description: GPU-accelerated ternary agent backend. |
| `constraint-hamiltonian` | Rust | README and `src/lib.rs` fetched. README:3-5 sells Störmer-Verlet constraint dynamics. `src/lib.rs:3-6` repeats the conserved-Hamiltonian claim. Host f64 closures. Not 3D NS. crates.io tarball 0.2.0 was already cached. |
| `hnf-lattice` | Rust | README and `src/lib.rs` fetched. Exact HNF with `verify`; `i128`. Certificate crate. Not 3D NS. crates.io tarball 0.1.0 already cached. |
| `lau-symplectic-geometry` | Rust | README and `src/lib.rs` fetched. |
| `symplectic-physics` | Fortran | metadata only. |
| `symplectic-geometry` | Rust | README and `src/lib.rs` fetched. Host `f64` symplectic matrices and integrators. Not CUDA. Not 3D NS. |
| `ternary-hamiltonian` | Rust | metadata only. |
| `ternary-lattice` | Rust | README and `src/lib.rs` fetched. |
| `base60-lattice` | TypeScript | metadata only. |
| `crystal-lattice` | Rust | README and `src/lib.rs` fetched. |
| `hex-lattice-explorer` | HTML | metadata only. |
| `jev-lattice` | JavaScript | metadata only. |
| `syzygy-lattice` | JavaScript | metadata only. |
| `splat-room` | Python | metadata only. 3DGS room demo, not a lattice crate. |
| `quilt-gpu-lab` | Python | metadata only. |
| `quilt-gpu-lab-witness` | null | metadata only. |
| `gpu-kernels` | Cuda | README 404; `src/lib.rs` 404. Description: preserved workspace artifact. |
| `gpu-accelerator` | Rust | metadata only. WebGPU. |
| `async-gpu-dispatch` | Rust | metadata only. |
| `conservation-spectral-webgpu` | HTML | metadata only. |
| `constraint-gpu-kernels` | Cuda | README fetched. Description claims 341B constr/s on RTX 4050. Kernels not run. |
| `gpu-sheaf-laplacian` | Cuda | README fetched. CUDA sheaf Laplacian from point clouds. Linked from the symplectic README. Not 3D NS. |
| `metal-integration` | Rust | metadata only. Description: all 12 Rust metal libraries. |
| `metal-lathe` | Python | metadata only. |
| `metal-profile` | TypeScript | metadata only. |
| `metal-sentinel` | TypeScript | metadata only. |
| `orations-metal` | null | metadata only. |
| `flux-isa-thor` | null | metadata only. |
| `bc-thor` | null | metadata only. |
| `lattice-crypto` | Rust | metadata only. |
| `penrose-lattice` | Rust | README fetched; `src/lib.rs` 404. `LATTICE-REMAIN-AUDIT.md` already recorded the missing `src/lib.rs`. |
| `memory-lattice` | Rust | README and `src/lib.rs` fetched. Pushed 2026-12-31T03:41:52Z. |
| `slackwater-lattice` | Python | metadata only. |
| `context-lattice` | TypeScript | metadata only. |
| `lau-symplectic-agent` | Rust | metadata only. |
| `lau-symplectic-topology` | Rust | metadata only. |
| `symplectic-opt` | Rust | metadata only. |
| `symplectic-opt-rs` | Rust | metadata only. |
| `gpu-experiments` | Cuda | metadata only. |
| `plato-gpu` | Cuda | README 404; `src/lib.rs` 404. |
| `flux-gpu` | Cuda | README fetched. Description claims 24.9B checks/sec on RTX 4050. |
| `flux-vm-gpu` | Rust | metadata only. |
| `conservation-spectral-topology-c` | C | metadata only. |
| `lau-fluid-dynamics` | Rust | metadata only this pass. Description names Navier–Stokes, Euler, D2Q9. Fluids family; `ESTATE-HONESTY.md` already graded C. Not re-audited here. |
| `cfd-rs` | Rust | metadata only. Pushed 2026-12-31T05:07:01Z. Description: Navier–Stokes to Lattice Boltzmann. Fluids family. |
| `lattice-climate` | Python | README fetched. `LATTICE-REMAIN-AUDIT.md` already graded the climate map as a temperature threshold. |
| `lau-penrose-growth` | Rust | metadata only. |
| `quilt-cuda` | Cuda | README fetched. CUDA-graph / quilt opcode essay. |
| `cudaclaw-bridge` | Rust | metadata only. |
| `quilt-metal` | null | README fetched this sibling pass. `LATTICE-METAL-AUDIT.md` already recorded the design essay. |
| `metal-cli` | Rust | README fetched. `CUDA-METAL-EXTRA-AUDIT.md` already recorded the host CLI. |
| `cudaclaw` | Rust | README and `src/lib.rs` fetched. `LATTICE-METAL-AUDIT.md` already recorded missing PTX. |
| `lau-math-cuda` | — | README fetched; `src/lib.rs` 404. CUDA sources were cited in `CUDA-METAL-EXTRA-AUDIT.md`. |
| `conservation-spectral-cuda` | — | README fetched; `src/lib.rs` 404. Same prior CUDA note. |
| `nvfp4-codec` | Rust | README and `src/lib.rs` fetched. `sources/audit-metal.md` already covered it. |
| `ternary-tensor-parallel` | Rust | README and `src/lib.rs` fetched. Prior metal notes already recorded the CPU simulation. |
| `eisenstein` | Rust | README and `src/lib.rs` fetched. `LATTICE-METAL-AUDIT.md` already recorded 0.4.3. |
| `phi-address` | Rust | README and `src/lib.rs` fetched. `LATTICE-REMAIN-AUDIT.md` already recorded 0.2.0. |

Earlier 04:33Z–04:35Z window, still used for names not re-queried at 05:32Z: `gridclaw`, `deadband-link`, `weight-journal`, `bare-metal-plato`, `ternary-engine`, `fleet-cert`, `fidelity-cert`, `determinism-cert` returned 200.

### Exact sibling lookups, HTTP 404

This 05:32Z–05:34Z window: `navier-stokes`, `lattice-boltzmann-rs`, `lbm`, `d3q19`, `d3q27`, `ternary-q32`, `gpu-nbody`, `nbody-cuda`, `leapfrog-integrator`, `yoshida-integrator`, `ising-model`, `potts-model`.

Earlier 04:33Z–04:35Z window: `lattice-phase`, `aperiodic-kernel`, `unoq-lab`, `gpu-compute`, `symplectic-integrator`, `hamiltonian-lattice`, `lattice-boltzmann`, `splat-weave`, `gpu-symplectic`, `superinstance-gpu`, `metal-gpu`, `thor-gpu`, `unoq`, `lattice-boltzmann-3d`, `hamiltonian`, `splat-lattice-rs`, `weight-lattice-rs`, `gpu-compute-rs`, `lau-gpu`, `symplectic`, `lattice-hamiltonian-rs`, `nvfp4-gemm`, `gpu-navier-stokes`, `navier-stokes-gpu`, `lattice-ns`, `ns-lattice`, `metal-ns`, `gpu-fluid`, `lau-gpu-fluid`, `symplectic-gpu`, `gpu-integrator`, `hamiltonian-gpu`, `lattice-gpu`, `splat-gpu`, `weight-gpu`, `bare-lattice-rs`, `root-lattice`, `root-lattices-rs`, `phi-lattice-rs`, `ternary-engine-q16`, `gguf-mmap-rs`. `ternary-q32` first returned ERR at 04:35:39Z; the 05:34:26Z retry returned 404.

Dead-name 404s already in `dead-github-links.md` and `LATTICE-METAL-AUDIT.md`: `lattice-phase`, `aperiodic-kernel`, `unoq-lab`.

## Gaps

- Tests were not rerun. Counts above are `#[test]` attributes, plus the 10 CUDA `TEST` macros.
- CUDA / MCU binaries were not built or flashed.
- crates.io tarball READMEs were compared for the published named crates. GitHub HEAD `lau-gpu-compute` README is newer than the 0.1.0 tarball.
- Sibling source reads stop at README and `src/lib.rs` where those paths exist. CUDA siblings without `src/lib.rs` were not kernel-audited in this file.
- `lau-fluid-dynamics` and `cfd-rs` are live and name Navier–Stokes in the GitHub description. They belong to the fluids family and were not re-opened here.
- No named repo in this set emits a 3D NS residual, a Leray projection, or a continuum regularity certificate.

## Seams

1. A metal-step replay demo can cite `thor-metal` ULP/thermal envelopes; the receipt has to keep `"PROVED": []` and the fixed-clock caveat.
2. Lattice quantization for a later residual pipeline is `root-lattices` CVP plus `splat-lattice` snap, both host math. Neither is an NS certificate.
3. `gpu-symplectic-integrator` cannot be cited as a working symplectic GPU runtime until the missing batch entry point, the cross-block `__syncthreads` race, the Yoshida-to-Verlet fallback, and the stub CI are named.
4. `lau-gpu-compute` GitHub HEAD is now CPU-only in README and `src/lib.rs`. The published crates.io 0.1.0 README still says “deploy on GPU”.

NS-consumable: **no**.
