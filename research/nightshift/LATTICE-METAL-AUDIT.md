# LATTICE-METAL-AUDIT — lattices, MCU, GPU claims

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:22:35Z–04:24:56Z and 04:25:52Z–04:26:41Z. Method: `gh api` metadata, contents, and `cudaclaw` recursive tree; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Dead-name 404s for `lattice-phase`, `aperiodic-kernel`, and `unoq-lab` were reconfirmed in the earlier parent window 04:19:51Z–04:22:54Z.

Prior uncommitted draft moved to `/home/proart/tmp-archive/grok2-20261230/LATTICE-METAL-AUDIT.md.uncommitted-pre-ptx`.

## Verdict `[verified-by-fetch]`

Live lattice crates are host math. `thor-metal` is an on-device measurement tree. `lau-gpu-compute` is a CPU/simulated device. `quilt-metal` is a design essay with no Metal code. `cudaclaw` `include_bytes!` four PTX paths; the recursive tree has 9 `.cu`/`.cuh` files and zero `.ptx` files. `kernels/executor.ptx` returned HTTP 404.

## Family table `[verified-by-fetch]`

| Repo | Status | Version | What source implements | no_std | Metal vs simulation |
|---|---|---|---|---|---|
| `phi-lattice` | live | GitHub and crates.io 0.6.4 | A4/`Z[φ]` lattice, pentagon window, P3, spectrum modules (`src/lib.rs`) | no | host lattice math |
| `root-lattices` | live | crates.io 0.1.3 | CVP certificate; see SPECTRAL-AUDIT.md | no | host CVP math |
| `eisenstein` | live | GitHub and crates.io 0.4.3 | Eisenstein integers / hex arithmetic | yes, `#![no_std]` | host hex arithmetic |
| `lattice-phase` | dead | — | — | — | HTTP 404 |
| `aperiodic-kernel` | dead | — | — | — | HTTP 404 |
| `gridclaw` | live | GitHub and crates.io 0.2.1 | `src/lib.rs:1` CPU-first command queue and cell-grid core | no | CPU host core |
| `cudaclaw` | live | GitHub and crates.io 0.2.2 | GPU modules behind `feature = "cuda"` (`src/lib.rs:3-6`) | no | CUDA sources present; named PTX files absent |
| `thor-metal` | live | no crate | README: on-metal Jetson Thor experiments, CUDA 13.5 | n/a | metal measurement tree |
| `lau-gpu-compute` | live | GitHub and crates.io 0.1.0 | CPU fallback (`src/lib.rs:4`); `CpuDevice` and `SimulatedGpu` (`src/device.rs:23-81`) | no | simulation / CPU fallback |
| `deadband-link-unoq` | live | 0.1.0 | Rust mirror `#![no_std]` | yes | MCU remake |
| `ternary-engine-q32` | live | GitHub and crates.io 0.2.0 | Q32.32 ternary kernel | yes, `#![no_std]` | MCU-targeted; RESULTS.md says nothing flashed |
| `unoq-lab` | dead | — | — | — | HTTP 404 |
| `quilt-metal` | live | no crate | README:5 `this repo is a design essay. There is no Metal code here yet` | n/a | essay |

## Drift and metal gaps `[verified-by-fetch]`

- `phi-lattice` README now pins 0.6.4, matching Cargo and crates.io. Earlier estate notes listed 0.6.3.
- `eisenstein` Cargo and crates.io are 0.4.3. README still says `cargo add eisenstein@0.4.2` and `Latest release: 0.4.2`.
- `cudaclaw` `src/cuda_claw.rs:175-180` `include_bytes!` `kernels/executor.ptx`, `executor_l1_pref.ptx`, `executor_shmem_pref.ptx`, and `executor_l1_equal.ptx`. Recursive tree listing returned 122 paths, 9 CUDA sources, 0 PTX files.
- `ternary-engine-q32` `RESULTS.md:5` says nothing was uploaded, flashed, or executed on hardware.
- `lau-gpu-compute` `CpuDevice::execute` calls `kernel.execute_cpu` (`src/device.rs:62`).

## Gaps

- Tests were not re-run.
- The CUDA feature build was not attempted.
- No crate in this set emits an NS residual band.

## Seams

1. A metal-step replay demo can target `thor-metal` logs or `ternary-engine-q32` host traces; `determinism-cert` `E070` still applies to `f32`/`f64` abs claims.
2. `cudaclaw` CUDA feature cannot load the named PTX files from the fetched tree; `quilt-metal` and `lau-gpu-compute` cannot be cited as running GPU kernels from the fetched source.
