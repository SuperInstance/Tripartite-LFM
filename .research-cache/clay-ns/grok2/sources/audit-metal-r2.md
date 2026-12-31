# Metal / GPU estate refresh — leftover r2

Access date: **2026-12-30**. UTC window: **2026-12-31T04:26:15Z** through **2026-12-31T04:32:18Z**. Method: live `gh api repos/SuperInstance/<name>`, default-branch commit, recursive git tree, and raw contents. Searches: `user:SuperInstance cuda` and `user:SuperInstance metal`, `per_page=10`. No clone. No git. No GPU code run. No cargo/nvcc re-run. Prior notes re-read: `audit-metal.md`, `estate-metal.md`. `audit-metal.md` was left unchanged.

Raw: `sources/converge-20261230/metal-r2/`.

This is one-lens file evidence. Device-vs-host statements below are from fetched trees and source bodies. Labels: `[verified-by-fetch]`.

---

## Compact table — named metal / GPU / MCU repos

| Repo | HTTP | pushed_at (UTC) | HEAD | Version | CUDA/GPU in src vs CPU fallback | RESULTS |
|---|---|---|---|---|---|---|
| `thor-metal` | 200 | 2026-12-30T09:20:31Z | `b6585b0aea9d19f0db199b59bc5435a9d409df8a` | n/a (no crate) | CUDA `.cu` in tree (9 files); cuBLASLt / CUDA runtime in fetched kernels | `RESULTS.md` 404; per-dir reports remain |
| `quilt-metal` | 200 | 2026-12-24T09:12:03Z | `c0e4133cfe0aa7e053401efdd756d3136b283067` | n/a | no `.metal` / no `src/`; README is a design essay | 404 |
| `metal-cli` | 200 | 2026-12-28T11:21:19Z | `aa15f5b466211c2338dc8fe7bcc5b367599bd266` | Cargo `0.1.0` | host CLI; no `.cu` | 404 |
| `lau-gpu-compute` | 200 | 2026-12-29T06:19:01Z | `682583be457cb5299b24331245134de020dd3e59` | Cargo `0.1.0` | CPU fallback only: `GpuDevice` impl is `CpuDevice`; `src/cuda.rs` is layout math | 404 |
| `ternary-tensor-parallel` | 200 | 2026-12-29T17:34:17Z | `e0eb27e566953ba7347e8b9959bb992b1f8e7b4f` | Cargo `0.1.0` | CPU simulation in `src/lib.rs` | 404 |
| `ternary-engine-q32` | 200 | 2026-12-31T01:15:51Z | `247867fb7eece2bbf21e782fe596d725a135a18f` | Cargo `0.2.0` | MCU `no_std` core; no CUDA | `RESULTS.md` 200 |
| `unoq-node` | 200 | 2026-10-07T05:02:28Z | `edbe49d0d259a3972d91b99100210e0e1531a079` | n/a | `bin/deploy.sh` uploads sketches to STM32U585; no GPU | 404 |
| `deadband-link-unoq` | 200 | 2026-12-28T00:24:12Z | `faf6ed72bf60f26f57340ab3c639d2341078c222` | Cargo `0.1.0`; Arduino `0.1.0` | C++ header + Rust `no_std` mirror; no CUDA | 404 |
| `nvfp4-codec` | 200 | 2026-12-30T19:50:23Z | `6b0ad81068c3e1ba666f6019e45d239c38584212` | Cargo `0.1.0` | host codec; no `.cu` | 404 |
| `gguf-mmap` | 200 | 2026-12-31T02:33:46Z | `2bd48e03866aa0d873103103d66f9b8b19391508` | Cargo `0.3.0` | host `std` reader; `/proc/<pid>/mem` path; no GPU kernel | 404 |
| `gridclaw` | 200 | 2026-12-30T00:24:56Z | `78e11d4b2699a0e76a009a353afa3362e4264817` | Cargo `0.2.1` | CPU-first `src/`; `src/lib.rs` “Nothing here needs CUDA” | 404 |
| `bare-lattice` | 200 | 2026-12-30T17:29:18Z | `d3a6b522b290ba35c70598f36d5f391ba4c35196` | Cargo `0.2.3` | `no_std` MCU/MPU lattice; no CUDA | `RESULTS.md` 200 |
| `deadband-link` | 200 | 2026-12-30T15:13:29Z | `acf2ac2f2608f216e65624c5489b7c4ecd9dbda9` | Cargo `0.1.3` | `no_std` telemetry policy; no CUDA | 404 |
| `camel-guard` | 200 | 2026-12-30T17:11:05Z | `977553eb1fa778aab5da4d170319e82e89fc4ea5` | Cargo `0.1.0` | `no_std` guard snapshot; no CUDA | 404 |
| `lau-math-cuda` | 200 | 2026-07-12T04:37:59Z | `fbdb0cc48d070c3324b59518eb4650853ef46f1a` | n/a | real CUDA in `.cu` (`laplacian_csr_kernel`, cuSPARSE); `lau_dispatch.cu` also has CPU stubs | 404 |
| `conservation-spectral-cuda` | 200 | 2026-07-12T03:52:33Z | `f477364ce814ec6088c00b714d6515c3cfa24c04` | header API 0.1.0 | real CUDA in `src/*.cu`; `cusolverDnSsyevd` | 404 |
| `cudaclaw` | 200 | 2026-12-26T05:10:21Z | `dbb3bb2acc3160a2635075ba8df905aca8602e5a` | Cargo `0.2.2` | real CUDA in `kernels/executor.cu` (`persistent_worker`); `src/lib.rs` gates GPU modules on feature `cuda` | 404 |
| `unoq-lab` | **404** | — | — | — | GitHub repo absent | — |
| `gridclaw-gpu-cuda` | **404** | — | — | — | named in `estate-metal.md` as a local leaf crate | — |

[verified-by-fetch]

---

## 404 record

Named `gh api repos/SuperInstance/<name>` lookups that returned HTTP 404:

| Lookup | HTTP | Timestamp (UTC) |
|---|---|---|
| `repos/SuperInstance/unoq-lab` | 404 | 2026-12-31T04:26:32Z |
| `repos/SuperInstance/spectral-graph-agent` | 404 | 2026-12-31T04:26:43Z |
| `repos/SuperInstance/ergodic-transport` | 404 | 2026-12-31T04:26:45Z |
| `repos/SuperInstance/evolving-sheaf` | 404 | 2026-12-31T04:26:45Z |
| `repos/SuperInstance/renormalization-learning` | 404 | 2026-12-31T04:26:46Z |
| `repos/SuperInstance/gridclaw-gpu-cuda` | 404 | 2026-12-31T04:26:46Z |

`contents/RESULTS.md` returned 404 on every live named repo except `ternary-engine-q32` and `bare-lattice`. Thor `RESULTS.md` 404 at 2026-12-31T04:31:09Z. [verified-by-fetch]

Live `metal-cli` `Cargo.toml` git URLs use `-rs` suffixes. Those eight `-rs` repos returned HTTP 200 this pass (`sheaf-agents-rs`, `hodge-belief-rs`, `spectral-graph-agent-rs`, `ergodic-transport-rs`, `evolving-sheaf-rs`, `renormalization-learning-rs`, `free-probability-rs`, `conservation-spectral-topology-rs`). The unsuffixed names in `audit-metal.md` are the 404s above, plus live `sheaf-agents`, `hodge-belief`, and `free-probability`. [verified-by-fetch]

---

## Searches

### `user:SuperInstance cuda` `per_page=10`

`gh api -X GET search/repositories -f q='user:SuperInstance cuda' -F per_page=10` at 2026-12-31T04:26:50Z: HTTP 200, `total_count` **110**, `incomplete_results` false, **10** items. Zero AND/OR/NOT operators. [verified-by-fetch]

| # | Repo | Language | pushed_at (UTC) | In prior metal notes |
|---:|---|---|---|---|
| 1 | `cudaclaw` | Rust | 2026-12-26T05:10:21Z | named in `estate-metal.md` |
| 2 | `plato-tile-spec-c` | C | 2026-04-26T17:05:55Z | no |
| 3 | `cudaclaw-bridge` | Rust | 2026-06-09T18:04:57Z | no |
| 4 | `eisenstein-cuda` | Cuda | 2026-07-12T03:59:25Z | no |
| 5 | `flx-cuda` | C++ | 2026-09-15T01:38:37Z | no |
| 6 | `tile-cuda` | Cuda | 2026-06-13T08:49:37Z | no |
| 7 | `snapkit-cuda` | Cuda | 2026-05-22T18:57:58Z | no |
| 8 | `flux-cuda` | Cuda | 2026-05-05T03:37:50Z | no |
| 9 | `holodeck-cuda` | Cuda | 2026-04-18T18:12:32Z | no |
| 10 | `quilt-cuda` | Cuda | 2026-08-28T06:12:36Z | no |

`lau-math-cuda`, `conservation-spectral-cuda`, `thor-metal`, and `lau-gpu-compute` are absent from this first page.

### `user:SuperInstance metal` `per_page=10`

`gh api -X GET search/repositories -f q='user:SuperInstance metal' -F per_page=10` at 2026-12-31T04:26:53Z: HTTP 200, `total_count` **21**, `incomplete_results` false, **10** items. [verified-by-fetch]

| # | Repo | Language | pushed_at (UTC) |
|---:|---|---|---|
| 1 | `quilt-metal` | null | 2026-12-24T09:12:03Z |
| 2 | `orations-metal` | null | 2026-07-12T04:53:51Z |
| 3 | `thor-metal` | Python | 2026-12-30T09:20:31Z |
| 4 | `metal-cli` | Rust | 2026-12-28T11:21:19Z |
| 5 | `metal-lathe` | Python | 2026-06-10T11:47:27Z |
| 6 | `metal-integration` | Rust | 2026-07-12T04:49:14Z |
| 7 | `bare-metal-plato` | C | 2026-09-02T22:29:56Z |
| 8 | `plato-engine-block-c` | C | 2026-08-21T17:25:50Z |
| 9 | `quilt-c` | C | 2026-12-26T09:48:55Z |
| 10 | `fleet-agent-core` | Rust | 2026-07-13T05:10:31Z |

Prior leftover `audit-metal.md` recorded `total_count` 21 with `per_page=20`. This pass still sees 21. Hits 11–21 were outside `per_page=10`; the prior leftover already named those extras, and this pass re-fetched them by name (all HTTP 200).

---

## Search-hit GPU vs CPU (first page)

| Repo | HTTP | HEAD | Version | CUDA/GPU in src vs CPU fallback | RESULTS |
|---|---|---|---|---|---|
| `cudaclaw` | 200 | `dbb3bb2acc3160a2635075ba8df905aca8602e5a` | 0.2.2 | `kernels/executor.cu` has `__global__ persistent_worker`; crate builds host path without feature `cuda` | 404 |
| `plato-tile-spec-c` | 200 | `044f76b8fccea637a9fadfd50f9fef7472a4d2ea` | n/a | `src/tile.c` is host C; tree has no `.cu` | 404 |
| `cudaclaw-bridge` | 200 | `ab4c5cab227d7692c1f134767633892ce7cfeced` | 0.1.0 | `src/lib.rs` stores PTX metadata; no `.cu`; no `cudaMalloc` / launch in fetched body | 404 |
| `eisenstein-cuda` | 200 | `a1357243412cfe3960206b386a50207f38a8b312` | n/a | `__global__` kernels in `include/eisenstein.cuh`; `test_eisenstein.cu` launches `<<<1,1>>>` | 404 |
| `flx-cuda` | 200 | `c227894cecac649e15ae4c5bec2ac55f2ca0a8d6` | Rust binding `0.1.0` | `src/flx_cuda.cu` launches `submit_kernel` / `dispatch_kernel`; `src/flx_cuda_cpu.hpp` is the CPU harness | 404 |
| `tile-cuda` | 200 | `e2abdbf278dbdf90af46a303f0a0d61aebd9c964` | n/a | `src/embed_kernel.cu` `__global__ embed_kernel` plus launch | 404 |
| `snapkit-cuda` | 200 | `f528121b8aca8e314c731e8f838afb6646974eb6` | n/a | `src/*.cu` launches snap kernels | 404 |
| `flux-cuda` | 200 | `37580430882616c7145403e7ddb8d9e1d424bba4` | n/a | `src/flux_cuda.cu` `__global__ flux_cuda_batch` | 404 |
| `holodeck-cuda` | 200 | `342f12bc2bd1b50a917bf07e9306e1b935fc414b` | n/a | `kernels/holodeck_kernels.cu` six `__global__` entry points | 404 |
| `quilt-cuda` | 200 | `c3510376ac0b9198981f8d03117f46850650be88` | n/a | `src/quilt_cells.cu` `__global__` cell kernels and `<<<>>>` launches | 404 |

[verified-by-fetch]

---

## Named-repo notes (this fetch)

### `thor-metal`

Public, default `main`, Python, pushed 2026-12-30T09:20:31Z. HEAD unchanged vs `audit-metal.md`. Recursive tree: 151 blobs. Nine `.cu` files, including `nvfp4-gemm-dory2/dory2_gemm.cu` (cuBLASLt FP4, `nvcc -O3 -arch=sm_110a`) and `ulp-certificate/ulp_cert.cu`. README: “On-metal experiments on the Jetson Thor (Blackwell sm_110a, 122 GiB unified memory, CUDA 13.5).” No `Cargo.toml`. `RESULTS.md` 404. [verified-by-fetch]

### `quilt-metal`

HEAD `c0e4133cfe0a…`. Tree blobs: `LICENSE`, `README.md`, `assets/splash.png`. README: “this repo is a design essay. There is no Metal code here yet”. [verified-by-fetch]

### `lau-gpu-compute`

`src/lib.rs`: “Provides CPU fallback implementations and trait-based GPU device abstraction.” `src/device.rs`: `impl GpuDevice for CpuDevice` calls `kernel.execute_cpu(input)`. `src/cuda.rs`: `CudaThread::linear` is `self.x + self.y + self.z`. Tree has no `.cu`. [verified-by-fetch]

### `ternary-tensor-parallel`

`src/lib.rs`: “This is a CPU-side simulation with no actual multi-device communication.” [verified-by-fetch]

### `gridclaw`

`src/lib.rs`: “a pure-Rust, CPU-first command queue”; “Nothing here needs CUDA, a GPU, a build script or a non-Rust dependency.” `src/machine.rs`: “`Machine` is the CPU reference implementation”. Tree has no `.cu`. GitHub `gridclaw-gpu-cuda` is 404. [verified-by-fetch]

### `ternary-engine-q32`

Cargo **0.2.0** at the same HEAD as `audit-metal.md`. `src/lib.rs` is `no_std` Q32.32 MCU core. `RESULTS.md` still says numbers were measured on the host and “31 tests pass”. [verified-by-fetch]

### `lau-math-cuda` / `conservation-spectral-cuda`

Both HEADs match `estate-metal.md`. `lau-math-cuda` fetched `lau_laplacian_cuda.cu` contains `laplacian_csr_kernel` and CUDA launches; `lau_dispatch.cu` routes to CUDA or CPU stubs. `conservation-spectral-cuda` `src/laplacian.cu` and `src/eigen.cu` contain `__global__` kernels and `cusolverDnSsyevd`. [verified-by-fetch]

### MCU / host adjacent

`deadband-link-unoq`, `bare-lattice`, `deadband-link`, `camel-guard`, `unoq-node`, `nvfp4-codec`, and `gguf-mmap` HEADs and versions match the prior leftover / estate note. None of those trees contain `.cu` or `.metal`. `gguf-mmap` `src/proc.rs` edits a running process through `/proc/<pid>/mem`. [verified-by-fetch]

### Search extras named in `audit-metal.md`

All HTTP 200. None of `orations-metal`, `metal-lathe`, `metal-integration`, `bare-metal-plato`, `plato-engine-block-c`, `quilt-c`, `fleet-agent-core`, `conservation-spectral-topology-c`, `cocapn-runtime`, `constraint-theory-rust-python`, `plato-runtime-kernel`, `cocapn-zig`, `cocapn-c`, `quilt-vm-c`, `cocapn-forth`, `exocortex-embed-mojo`, `monge-fleet-test` contain `.cu` or `.metal`. `metal-integration` Cargo `0.1.0`. `quilt-c` pyproject `0.1.0`. `fleet-agent-core` Cargo `1.0.0`. `plato-runtime-kernel` Cargo `0.2.1`. `RESULTS.md` 404 on each. [verified-by-fetch]

---

## Prior-note deltas

| Item | Prior note | This pass |
|---|---|---|
| `thor-metal` HEAD | `b6585b0aea9d` | same |
| `quilt-metal` HEAD | `c0e4133cfe0a` | same |
| `metal-cli` HEAD / ver | `aa15f5b46621` / 0.1.0 | same |
| `lau-gpu-compute` HEAD / ver | `682583be457c` / 0.1.0 | same; still `CpuDevice` only |
| `ternary-tensor-parallel` HEAD / ver | `e0eb27e56695` / 0.1.0 | same; still CPU simulation |
| `ternary-engine-q32` HEAD / ver | `247867fb7eec` / 0.2.0 in `audit-metal.md` | same HEAD, Cargo **0.2.0** |
| `ternary-engine-q32` version | `estate-metal.md`: 0.1.0 | live Cargo **0.2.0** (already recorded in `audit-metal.md`) |
| `gridclaw` HEAD / ver | `78e11d4b2699` / 0.2.1 | same; still CPU `src/` |
| `bare-lattice` HEAD / ver | `d3a6b522b290` / 0.2.3 | same |
| `deadband-link` HEAD / ver | `acf2ac2f2608` / 0.1.3 | same |
| `camel-guard` HEAD / ver | `977553eb1fa7` / 0.1.0 | same |
| `deadband-link-unoq` HEAD / ver | `faf6ed72bf60` / 0.1.0 | same |
| `nvfp4-codec` / `gguf-mmap` | 0.1.0 / 0.3.0 | same |
| `lau-math-cuda` HEAD | `fbdb0cc48d07` | same; CUDA kernels still in tree |
| `conservation-spectral-cuda` HEAD | `f477364ce814` | same; CUDA kernels still in tree |
| `unoq-lab` | 404 | 404 |
| search `user:SuperInstance metal` | total_count 21 | total_count 21 |
| crate added since prior leftover | — | **none** |
| GPU kernel added since prior leftover | — | **none** |

No named metal repo moved HEAD. No named metal repo added a `Cargo.toml` that was absent before. No named metal repo added a `.cu` or `.metal` file that the prior leftover recorded as absent. `lau-gpu-compute`, `ternary-tensor-parallel`, `gridclaw`, and `quilt-metal` remain CPU-only or essay-only. Real CUDA kernels remain in `thor-metal`, `lau-math-cuda`, `conservation-spectral-cuda`, and the cuda-search hits listed above; those kernels were already present at the recorded HEADs. [verified-by-fetch]

---

## Seams (one-lens)

1. On-metal CUDA measurements still live in `thor-metal` at HEAD `b6585b0aea9d`. `RESULTS.md` is still absent there.
2. `lau-gpu-compute` still executes on `CpuDevice`. `quilt-metal` still has no `.metal` files. `gridclaw` GitHub tree is still CPU `std`.
3. CUDA search `total_count` 110; first page includes real kernels (`quilt-cuda`, `tile-cuda`, `snapkit-cuda`, …) and two hits whose fetched `src/` is host-only (`plato-tile-spec-c`, `cudaclaw-bridge`).
4. `metal-cli` Cargo.toml still comments `conservation-spectral-topology` as a 404 stub, while live lookup of `conservation-spectral-topology` and `conservation-spectral-topology-rs` both return 200. Unsuffixed `spectral-graph-agent`, `ergodic-transport`, `evolving-sheaf`, and `renormalization-learning` return 404; the `-rs` names in the live Cargo.toml return 200.
