# Metal / GPU estate audit — grok2

Access window: **2026-12-31T04:15:22Z** through **2026-12-31T04:19:38Z**. Method: live `gh api repos/SuperInstance/<name>`, default-branch commit, recursive git tree, and raw contents. No clone. No GPU code run. No cargo/nvcc re-run. Prior notes re-read: `estate-metal.md`, `sweep-A2-spectral-metal.md`.

This is one-lens file evidence. Device-vs-host statements below are from fetched source and reports, not from a live board or GPU run.

Labels: `[verified-by-fetch]` for this pass; crate-internal labels quoted as written.

---

## Compact table

| Repo | HTTP | HEAD | Version | Device | Host | Cert / determinism report | RESULTS |
|---|---|---|---|---|---|---|---|
| `thor-metal` | 200 | `b6585b0aea9d19f0db199b59bc5435a9d409df8a` | n/a (no crate) | CUDA `.cu` on Thor sm_110a | Python analysis, CPU exact witness, UNO Q Linux exact witness | yes: `ulp-certificate/certificate.json`, `thermal-determinism/REPORT.md`, `consensus-voting/certificates.json`, `cross-hardware-witness/REPORT.md` | `RESULTS.md` absent; per-dir `REPORT.md` and `results/` present |
| `quilt-metal` | 200 | `c0e4133cfe0aa7e053401efdd756d3136b283067` | n/a | none in tree | none in tree | absent | absent |
| `metal-cli` | 200 | `aa15f5b466211c2338dc8fe7bcc5b367599bd266` | Cargo `0.1.0` | none | host CLI over math crates | absent | absent |
| `lau-gpu-compute` | 200 | `682583be457cb5299b24331245134de020dd3e59` | Cargo `0.1.0` | none; `CpuDevice` only | CPU tensor/kernel/layout | README claims deterministic CPU simulation; no cert file | absent |
| `ternary-tensor-parallel` | 200 | `e0eb27e566953ba7347e8b9959bb992b1f8e7b4f` | Cargo `0.1.0` | none | CPU simulation of TP splits | README claims exact integer recombine; no cert file | absent |
| `ternary-engine-q32` | 200 | `247867fb7eece2bbf21e782fe596d725a135a18f` | Cargo `0.2.0` | M33 compile-only; sketches for Uno Q | host tests + goldens | goldens + FNV receipts; M33 runtime `[unverified]` in README | `RESULTS.md` present |
| `unoq-node` | 200 | `edbe49d0d259a3972d91b99100210e0e1531a079` | n/a | `bin/deploy.sh` uploads sketches to STM32U585 | Debian A53 tick/onboard scripts | deploy receipt text in `docs/DEPLOY.md`; no cert file | absent |
| `deadband-link-unoq` | 200 | `faf6ed72bf60f26f57340ab3c639d2341078c222` | Cargo `0.1.0`; Arduino `0.1.0` | C++ header + bench for STM32U5 | Rust `no_std` mirror + host bench table | `CONTRACT.md` pin; no cert file | absent |
| `nvfp4-codec` | 200 | `6b0ad81068c3e1ba666f6019e45d239c38584212` | Cargo `0.1.0` | `no_std` core compile claimed on `thumbv7em`; no CUDA launch | host codec + `std` JSON report | `PROVENANCE.md` KAT outcomes; no `RESULTS.md` | absent |
| `gguf-mmap` | 200 | `2bd48e03866aa0d873103103d66f9b8b19391508` | Cargo `0.3.0` | Linux `/proc/<pid>/mem` live-edit path | host GGUF reader/repack/journal | journal SHA-256 witness; no cert file | absent |

Named-lookup 404s this pass: **none**. All ten `gh api repos/SuperInstance/<name>` calls returned HTTP 200.

---

## 404 record

| Lookup | Result | Timestamp (UTC) |
|---|---|---|
| `repos/SuperInstance/thor-metal` | 200 | 2026-12-31T04:15:22Z window |
| `repos/SuperInstance/quilt-metal` | 200 | same |
| `repos/SuperInstance/metal-cli` | 200 | same |
| `repos/SuperInstance/lau-gpu-compute` | 200 | same |
| `repos/SuperInstance/ternary-tensor-parallel` | 200 | same |
| `repos/SuperInstance/ternary-engine-q32` | 200 | same |
| `repos/SuperInstance/unoq-node` | 200 | same |
| `repos/SuperInstance/deadband-link-unoq` | 200 | same |
| `repos/SuperInstance/nvfp4-codec` | 200 | same |
| `repos/SuperInstance/gguf-mmap` | 200 | same |
| `repos/SuperInstance/thor-metal/contents/RESULTS.md` | **404** | 2026-12-31T04:19:38Z |
| `repos/SuperInstance/nvfp4-codec/contents/RESULTS.md` | **404** | 2026-12-31T04:19:38Z |
| `repos/SuperInstance/gguf-mmap/contents/RESULTS.md` | **404** | 2026-12-31T04:19:38Z |
| `repos/SuperInstance/quilt-metal/contents/RESULTS.md` | **404** | 2026-12-31T04:19:38Z |

Tree walks also show `RESULTS.md` absent from `metal-cli`, `lau-gpu-compute`, `ternary-tensor-parallel`, `unoq-node`, and `deadband-link-unoq`.

---

## Search `user:SuperInstance metal` per_page 20

`gh api "search/repositories?q=user:SuperInstance+metal&per_page=20"` at 2026-12-31T04:15:43Z: `total_count` **21**, `incomplete_results` false, **20** items returned. [verified-by-fetch]

| # | Repo | Language | Pushed (UTC) | In named list |
|---:|---|---|---|---|
| 1 | `quilt-metal` | null | 2026-12-24T09:12:03Z | yes |
| 2 | `orations-metal` | null | 2026-07-12T04:53:51Z | no |
| 3 | `thor-metal` | Python | 2026-12-30T09:20:31Z | yes |
| 4 | `metal-cli` | Rust | 2026-12-28T11:21:19Z | yes |
| 5 | `metal-lathe` | Python | 2026-06-10T11:47:27Z | no |
| 6 | `metal-integration` | Rust | 2026-07-12T04:49:14Z | no |
| 7 | `bare-metal-plato` | C | 2026-09-02T22:29:56Z | no |
| 8 | `plato-engine-block-c` | C | 2026-08-21T17:25:50Z | no |
| 9 | `quilt-c` | C | 2026-12-26T09:48:55Z | no |
| 10 | `fleet-agent-core` | Rust | 2026-07-13T05:10:31Z | no |
| 11 | `conservation-spectral-topology-c` | C | 2026-07-12T03:53:12Z | no |
| 12 | `cocapn-runtime` | Shell | 2026-06-08T10:18:59Z | no |
| 13 | `constraint-theory-rust-python` | Rust | 2026-07-12T03:54:52Z | no |
| 14 | `plato-runtime-kernel` | Rust | 2026-12-27T08:37:54Z | no |
| 15 | `cocapn-zig` | Zig | 2026-07-13T05:10:53Z | no |
| 16 | `cocapn-c` | C | 2026-07-12T03:01:56Z | no |
| 17 | `quilt-vm-c` | C | 2026-12-21T22:09:51Z | no |
| 18 | `cocapn-forth` | Forth | 2026-07-12T03:48:36Z | no |
| 19 | `exocortex-embed-mojo` | Mojo | 2026-10-01T08:55:32Z | no |
| 20 | `monge-fleet-test` | Python | 2026-05-18T23:18:12Z | no |

The 21st hit was outside `per_page=20` and was not fetched. Search extras were recorded from search JSON only.

Named GPU/MCU repos **absent** from this search page: `lau-gpu-compute`, `ternary-tensor-parallel`, `ternary-engine-q32`, `unoq-node`, `deadband-link-unoq`, `nvfp4-codec`, `gguf-mmap`.

Prior sweep note: `user:SuperInstance metal` `total_count` 21 at 2026-12-30T23:39:16Z. This pass still sees 21.

---

## 1. `SuperInstance/thor-metal`

**Repo.** Public, default `main`, language Python, license null, description null, stars 0, size 2477, pushed 2026-12-30T09:20:31Z. HEAD `b6585b0aea9d19f0db199b59bc5435a9d409df8a` (2026-12-30T09:20:24Z). Recursive tree: 151 blobs, not truncated. [verified-by-fetch]

**Version.** No `Cargo.toml`, no crate version.

**Device vs host.**
- Device: CUDA sources built for Thor. `README.md`: “On-metal experiments on the Jetson Thor (Blackwell sm_110a, 122 GiB unified memory, CUDA 13.5).” Build line: `nvcc -O3 -arch=sm_110a`. Paths: `nvfp4-gemm-dory2/dory2_gemm.cu`, `ulp-certificate/ulp_cert.cu`, `thermal-determinism/thermal_gemm.cu`, `corruption-probe/corruption_probe.cu`, `unified-mem/unified_mem_probe.cu`, `fp6-via-fp8/fp6_gemm.cu`, `consensus-voting/gpu_nvfp4_validate.cu`.
- Host: Python drivers and reports (`consensus-voting/*.py`, `sequential-quantized/*.py`, `corruption-probe/run_probe.py`). `sequential-quantized/REPORT.md`: “CPU-only”.
- Cross-hardware: `cross-hardware-witness/REPORT.md` names Thor GPU GEMM, Thor CPU exact integer/Fraction check, and “Arduino UNO Q #1 (4× Kryo-V2 …)” exact reference. That board path is UNO Q **Linux**, not the STM32 MCU.

**Certificate / determinism report.** Present.
- `ulp-certificate/README.md` title: “The determinism ULP certificate”.
- `ulp-certificate/certificate.json` schema `"ulp-envelope-certificate/v1"`.
- `thermal-determinism/REPORT.md` contains `"certificate": "THERMAL_DETERMINISM_ENVELOPE"` and `"verdict": "INVARIANT"`. Also `thermal-determinism/envelope.json`, `thermal-determinism/envelope_combined.json`.
- `consensus-voting/report.md`: fragility certificate per claim; `consensus-voting/certificates.json`, `consensus-voting/certificates.csv`.
- `cross-hardware-witness/REPORT.md`: “envelope certificate for this shape”; tape `cross-hardware-witness/tape/xhw-tape.jsonl`.
- `nvfp4-gemm-dory2/REPORT.md`: batch-invariance / run-to-run determinism language.
- `corruption-probe/REPORT.md` §5: “corruption-detection boundary (certificate form)”.

**RESULTS.** `RESULTS.md` HTTP 404. Experiment reports and result dirs exist:
- `nvfp4-gemm-dory2/REPORT.md`
- `corruption-probe/REPORT.md`, `corruption-probe/results/results.csv`, `corruption-probe/results/results.json`
- `ulp-certificate/certificate.json`, `ulp-certificate/ulp_table.csv`
- `thermal-determinism/REPORT.md`
- `sequential-quantized/REPORT.md`, `sequential-quantized/results/`
- `consensus-voting/report.md`
- `fp6-via-fp8/report.md`, `fp6-via-fp8/results_summary.json`
- `cross-hardware-witness/REPORT.md`

**README vs tree.** Fetched `README.md` covers `nvfp4-gemm-dory2/`, `unified-mem/`, `corruption-probe/`. Tree also has `ulp-certificate/`, `thermal-determinism/`, `consensus-voting/`, `sequential-quantized/`, `fp6-via-fp8/`, `cross-hardware-witness/`.

**Prior notes.** HEAD still `b6585b0aea9d`. Matches `estate-metal.md` and `sweep-A2-spectral-metal.md`.

---

## 2. `SuperInstance/quilt-metal`

**Repo.** Public, default `main`, language null, Apache-2.0, stars 0, size 3260, pushed 2026-12-24T09:12:03Z. HEAD `c0e4133cfe0aa7e053401efdd756d3136b283067`. Tree blobs: `LICENSE`, `README.md`, `assets/splash.png`. [verified-by-fetch]

**Version.** None.

**Device vs host.** Neither. `README.md`: “this repo is a design essay. There is no Metal code here yet, only the sketches below, and they have not been compiled or run.” Inline sketches in `README.md` show Metal kernels and a host `MTLCommandBuffer` snippet; those sketches are documentation, not files.

**Certificate / determinism.** Absent.

**RESULTS.** `RESULTS.md` HTTP 404.

**Prior notes.** `sweep-A2` already recorded LICENSE/README/assets only. Unchanged.

---

## 3. `SuperInstance/metal-cli`

**Repo.** Public, default `master`, Rust, MIT, stars 0, size 17, pushed 2026-12-28T11:21:19Z. HEAD `aa15f5b466211c2338dc8fe7bcc5b367599bd266`. [verified-by-fetch]

**Version.** `Cargo.toml` `name = "metal-cli"`, `version = "0.1.0"`.

**Device vs host.** Host CLI. `src/main.rs`: “Unified CLI for all SuperInstance metal library crates.” Subcommands include Cheeger, Fiedler, Hodge. `Cargo.toml` git deps: `sheaf-agents`, `hodge-belief`, `spectral-graph-agent`, `ergodic-transport`, `evolving-sheaf`, `renormalization-learning`, `free-probability`, plus `nalgebra`, `clap`, `serde`. Comment: `# conservation-spectral-topology — 404 at runtime, stub for now`. No `.cu`, no MCU sources.

**Certificate / determinism.** Absent.

**RESULTS.** Absent. `README.md` proving-ground note: “cargo test on ProArt … 20 passed, 0 failed.” That note is not a `RESULTS.md`.

**Prior notes.** `sweep-A2` recorded 0.1.0 and the stale 404 comment. Unchanged this pass. Live lookup of `conservation-spectral-topology` was not repeated here.

---

## 4. `SuperInstance/lau-gpu-compute`

**Repo.** Public, default `master`, Rust, MIT, stars 0, size 30, pushed 2026-12-29T06:19:01Z. HEAD `682583be457cb5299b24331245134de020dd3e59`. [verified-by-fetch]

**Version.** `Cargo.toml` `version = "0.1.0"`. Deps: `serde`, `nalgebra`.

**Device vs host.** Host CPU. `src/lib.rs`: “CPU fallback implementations and trait-based GPU device abstraction.” `src/device.rs`: `impl GpuDevice for CpuDevice` with `kernel.execute_cpu(input)`. `ComputeDevice::SimulatedGpu` stores name/memory/compute_units and is not a `GpuDevice` impl in that file. `src/cuda.rs`: “CUDA kernel layout patterns”; `CudaThread::linear` is `self.x + self.y + self.z`. `README.md`: “Everything compiles without CUDA/Vulkan installed.”

**Certificate / determinism.** No certificate file. `README.md` claims “Deterministic CPU simulation”.

**RESULTS.** Absent.

**Prior notes.** HEAD `682583be457c` matches both prior notes.

---

## 5. `SuperInstance/ternary-tensor-parallel`

**Repo.** Public, default `master`, Rust, MIT, stars 0, size 16, pushed 2026-12-29T17:34:17Z. HEAD `e0eb27e566953ba7347e8b9959bb992b1f8e7b4f`. Tree: `src/lib.rs` only under `src/`. [verified-by-fetch]

**Version.** `Cargo.toml` `version = "0.1.0"`. Zero `[dependencies]`. License field `MIT OR Apache-2.0`.

**Device vs host.** Host CPU. `src/lib.rs`: “This is a CPU-side simulation with no actual multi-device communication.” `README.md`: “This crate simulates that entire flow on CPU — no GPUs needed.”

**Certificate / determinism.** No certificate file. README claims integer-add recombine is exact for ternary weights.

**RESULTS.** Absent.

**Prior notes.** HEAD `e0eb27e56695` matches.

---

## 6. `SuperInstance/ternary-engine-q32`

**Repo.** Public, default `main`, Rust, Apache-2.0 on GitHub API, stars 0, size 73, pushed 2026-12-31T01:15:51Z. HEAD `247867fb7eece2bbf21e782fe596d725a135a18f`. Commit subject: “ternary-engine-q32 0.2.0: additive wire contract (56B LE AlgebraSpec, no usize)”. [verified-by-fetch]

**Version.** `Cargo.toml` `version = "0.2.0"`, lib name `ternary_engine`, `rust-version = "1.70"`. `Cargo.toml.orig` present.

**Device vs host.**
- Host: `RESULTS.md` “All numbers below were measured on the host”; “Nothing was uploaded, flashed, or executed on hardware.” Tests under `tests/`. Goldens under `golden/`.
- Device compile path: `scripts/footprint.sh`, `scripts/mcu_compile.sh`, `sketches/ternary_engine_bench/`, `sketches/unoq_hello_baseline/`. `src/lib.rs`: `#![no_std]`, `#![forbid(unsafe_code)]`. `src/q32.rs` described in README as Cortex-M33-mirroring core.
- README: “Runtime on the physical UNO Q M33 silicon is **unverified** (board offline; no qemu).”
- 0.2.0 modules in tree: `src/wire.rs`, `src/ring.rs`, `src/pull.rs`, `tests/fnv_negative_control.rs`.

**Certificate / determinism.** No file named certificate. Determinism evidence is golden-byte match and FNV-1a128 receipts in `README.md` / `RESULTS.md` / `golden/delta_slot_48_ternary.{hex,bin}`. `CHANGELOG.md` 0.2.0: pull kernel “REFUSE outside the certified band”.

**RESULTS.** `RESULTS.md` present. Header still reports **31 tests**. README still says `cargo test # 31 tests`. `CHANGELOG.md` 0.2.0 adds `tests/fnv_negative_control.rs` and says 0.1.0 test files still pass. `RESULTS.md` does not mention 0.2.0. `RESULTS.md` cites `logs/…`; recursive tree has **no** `logs/` path.

**Prior notes.** `estate-metal.md` listed this HEAD as **0.1.0**. Live `Cargo.toml` is **0.2.0**. `sweep-A2` already recorded 0.2.0 at the same HEAD.

---

## 7. `SuperInstance/unoq-node`

**Repo.** Public, default `main`, Shell, license null, stars 0, size 8, pushed 2026-10-07T05:02:28Z. HEAD `edbe49d0d259a3972d91b99100210e0e1531a079`. No `Cargo.toml`. [verified-by-fetch]

**Version.** None.

**Device vs host.**
- Host/board Linux: `README.md` “Qualcomm Dragonwing QRB2210: Debian on A53, STM32U585 on Zephyr”. `onboard.sh` installs git/jq/curl/cron and arduino-cli on Debian. `bin/tick.sh` is the heartbeat.
- Device: `bin/deploy.sh` “compile + upload a sketch to the STM32U585”; `arduino-cli compile` then `arduino-cli upload`. Default FQBN in that script: `STMicroelectronics:stm32:GenG0`. Template sketch: `bodies/_TEMPLATE/sketches/blink/blink.ino`.
- `docs/DEPLOY.md`: deploy receipt at `done/<task>/result.md`. No committed receipt files in the tree.

**Certificate / determinism.** Absent. Deploy receipt is described, not stored.

**RESULTS.** Absent.

**Prior notes.** `sweep-A2` recorded this repo as live Shell, not a numeric crate. Unchanged.

---

## 8. `SuperInstance/deadband-link-unoq`

**Repo.** Public, default `main`, C++, MIT, stars 0, size 16, pushed 2026-12-28T00:24:12Z. HEAD `faf6ed72bf60f26f57340ab3c639d2341078c222`. [verified-by-fetch]

**Version.** `Cargo.toml` `0.1.0`. `arduino/library.properties` `version=0.1.0`.

**Device vs host.**
- Device: `arduino/src/deadband_link_unoq.h` “header-only C++ port … written for the Arduino Uno Q (STM32U5)”. `arduino/examples/UnoQQueueBench/UnoQQueueBench.ino`, `arduino/src/bench.h`.
- Host: `src/lib.rs` `#![no_std]` Rust mirror. `tests/crosscheck.rs` pins Rust to C++ decisions. `README.md` host table dated 2026-12-27: naive 520 packets / 1,200 dropped vs deadband 325 / 0.
- README on-device: flashed on Uno Q serial **577674802**; “Not yet captured: the serial metrics.”

**Certificate / determinism.** `CONTRACT.md` is a dual-implementation semantics pin, not a numeric certificate. No determinism report file.

**RESULTS.** Absent. Measured numbers live in `README.md`.

**Prior notes.** HEAD `faf6ed72bf60` matches.

---

## 9. `SuperInstance/nvfp4-codec`

**Repo.** Public, default `main`, Rust, Apache-2.0, description null, stars 0, size 44, pushed 2026-12-30T19:50:23Z. HEAD `6b0ad81068c3e1ba666f6019e45d239c38584212`. [verified-by-fetch]

**Version.** `Cargo.toml` `0.1.0`, `rust-version = "1.74"`. Default feature `std`. Categories include `no-std`.

**Device vs host.** Host codec. `src/lib.rs`: `#![cfg_attr(not(feature = "std"), no_std)]`. No `.cu` in tree. Formats described as those “Jetson Thor tensor cores actually read”; encode/decode is Rust bit-twiddling. `CHANGELOG.md`: “`#![no_std]` core (verified on `thumbv7em-none-eabihf`)”. `std` feature adds `src/report.rs` JSON reports. Real-tensor KATs are fixture-gated (`tests/kat_real_data.rs`, `NVFP4_FIXTURE_DIR`); fixtures are not in the GitHub tree (`PROVENANCE.md`: “NOT shipped in the crate”).

**Certificate / determinism.** No certificate file. `src/lib.rs` “Rounding stance (read this before writing certificates)”. `CHANGELOG.md` / `PROVENANCE.md` name a determinism anchor `blocked_q_proj_L0.u8` stored in fleet data, not in this repo. `PROVENANCE.md` § “Measured KAT outcomes (this box, 2026-12-30)”.

**RESULTS.** `RESULTS.md` HTTP 404. Measured KAT text is in `PROVENANCE.md`. Report schema lives in `src/report.rs` (`nvfp4-codec/v1`); no committed report JSON in the tree.

**Prior notes.** Not in `estate-metal.md` compact table. Not opened as file evidence in `sweep-A2`.

---

## 10. `SuperInstance/gguf-mmap`

**Repo.** Public, default `main`, Rust, Apache-2.0, description null, stars 0, size 11770, pushed 2026-12-31T02:33:46Z. HEAD `2bd48e03866aa0d873103103d66f9b8b19391508`. Commit subject: “v0.3.0 fixup: crates.io keyword cap (5)”. Recursive tree: 28 blobs. [verified-by-fetch]

**Version.** `Cargo.toml` `0.3.0`. Default feature `proc`. `CHANGELOG.md` top section `0.3.0 — 2026-12-30`.

**Device vs host.** Host `std` crate. `src/lib.rs`: “Zero dependencies · `std` only”. No CUDA/Metal sources. Device-adjacent path is Linux process memory: `src/proc.rs` via `/proc/<pid>/maps` and `/proc/<pid>/mem` (`README.md` live-edit section). That path edits a running llama.cpp process on the host OS; it is not a GPU kernel. `PROVENANCE.md`: written on a Jetson Thor.

**Certificate / determinism.** No certificate file. Witness path is `Journal` SHA-256 before/after plus undo (`src/patch.rs`, README). CHANGELOG 0.3.0: `gguf-inspect --no-banner` so two inspections compare byte-identical.

**RESULTS.** `RESULTS.md` HTTP 404. README “Validation” claims 15 tests plus real-model integration; CHANGELOG 0.3.0 adds further tests. Those counts were not re-run.

**Prior notes.** Not in the two prior metal notes as a named lookup.

---

## Prior-note deltas (re-fetch)

| Item | Prior note | This pass |
|---|---|---|
| `thor-metal` HEAD | `b6585b0aea9d` | same |
| `lau-gpu-compute` HEAD / ver | `682583be457c` / 0.1.0 | same |
| `ternary-tensor-parallel` HEAD / ver | `e0eb27e56695` / 0.1.0 | same |
| `deadband-link-unoq` HEAD / ver | `faf6ed72bf60` / 0.1.0 | same |
| `ternary-engine-q32` version | `estate-metal.md`: 0.1.0 at HEAD `247867fb7eec` | live Cargo **0.2.0** at same HEAD |
| `ternary-engine-q32` version | `sweep-A2`: 0.2.0 | confirmed 0.2.0 |
| `quilt-metal` / `metal-cli` | sweep extras, metadata/partial | full named lookup this pass |
| `nvfp4-codec` / `gguf-mmap` | not in those two notes | live 200, versions 0.1.0 / 0.3.0 |
| search `user:SuperInstance metal` | total_count 21 | total_count 21, per_page 20 |

---

## Seams (one-lens)

1. On-metal GPU measurements with committed certificates live in `thor-metal` (`ulp-certificate/`, `thermal-determinism/`, `consensus-voting/`, `cross-hardware-witness/`). `RESULTS.md` is absent there; reports are per directory.
2. `quilt-metal` is a design essay with no `.metal` files. `lau-gpu-compute` executes on `CpuDevice`. `ternary-tensor-parallel` is a CPU simulation.
3. MCU path: `deadband-link-unoq` README records a flash with serial metrics still uncaptured. `ternary-engine-q32` 0.2.0 is compile-only for M33; `RESULTS.md` still reports 31 tests and host-only measurement. `unoq-node` is deploy scripts.
4. `nvfp4-codec` and `gguf-mmap` are host codecs/readers adjacent to Thor GGUF/NVFP4 work. Neither tree contains `RESULTS.md` or a GPU launch.
