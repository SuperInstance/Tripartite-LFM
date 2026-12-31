# RESULTS -- gpu-mma-roofline (E1..E4)

**FIRED 2026-12-31 (bridge recovered after host restart: cuInit 0, 1 device, RTX 4050 6GB).** Device numbers measured below; the [pending] tables are filled by the fired-verdicts section at the end. Pre-registered kills unchanged.

Written 2026-12-30 AKST. The bridge gate reported `cuInit 100 devices 0`
(WSL2 <-> Windows GPU bridge down); recovery is host side (`wsl --shutdown`,
then reopen). Nothing in this lane has run on the device.

---

## [measured] Offline compile verification (no device required)

Toolkit: `nvcc` 13.1.115 (`/usr/local/cuda/bin/nvcc`), `gcc` 15.2.0.
Command: `bash compile_offline.sh` -- exit 0.

| file | `-arch=sm_89 -cubin` | link | PTX MMA instructions |
|---|---|---|---|
| `roofline_int.cu` | OK (67,944 B) | OK | 17x `mma.m16n8k32.s32.s8.s8.s32` |
| `roofline_float.cu` | OK (75,560 B) | OK | 19x `mma.m16n8k16.f32.f16.f16.f32` |
| `determinism_int.cu` | OK (24,800 B) | OK | 1x `mma.m16n8k32.s32.s8.s8.s32` |
| `determinism_float.cu` | OK (32,672 B) | OK | 1x `mma.m16n8k16.f32.f16.f16.f32`, 2x `mma.m16n8k8.f32.f16.f16.f32` |
| `cpu_oracle.c` | OK (`gcc -O2 -std=c11 -Wall`) | OK | n/a |
| `analyze.py`, `check_determinism.py` | OK (parse) | n/a | n/a |

The bridge gate itself was exercised: `bash fire.sh` prints
`BRIDGE DOWN (cuInit=100 devices=0)` and exits 3 without running anything.

---

## [measured] CPU-oracle side of E4 (CPU only -- NOT a GPU result)

`cpu_oracle` (pure C11, no GPU) already exhibits the float non-associativity
the E4 control is designed to expose, on the same seeded 1,048,576-element
input the GPU program uses:

| quantity | value |
|---|---|
| fixed-order float sum (bits) | `c412e99c` |
| chunked-order float sum (bits) | `c412e998` |
| the two orders differ in bits | **yes** (last two hex digits) |
| relative error vs the double reference, fixed order | 9.0935e-07 |
| relative error vs the double reference, chunked order | 4.9390e-07 |
| double reference sum | -587.64961210498586 |
| integer reduction (same order emulation), exact | -2,394,565 (no int32 overflow) |

This is a CPU measurement and it is a **prediction** for the GPU, not a GPU
result: E4 is expected to reproduce a bit difference between the two orders
on the device. If the GPU shows no difference, that disagreement between the
oracle and the device is itself the finding.

---

## [pending] E1 -- INTEGER-ACCUM ROOFLINE

| quantity | value |
|---|---|
| memory roof (triad, GB/s) | [pending] |
| compute roof (register-resident INT8 MMA, TOPS) | [pending] |
| sweep plateau (TOPS) | [pending] |
| plateau / compute roof | [pending] |
| fitted knee (ops/byte) | [pending] |
| INT8 GEMM anchor (TOPS at ~10.7 ops/byte) | [pending] |
| **KILL E1 (K1a/K1b/K1c)** | [pending] |

## [pending] E2 -- FLOAT-ACCUM ROOFLINE

| quantity | value |
|---|---|
| memory roof (same kernel as E1, GB/s) | [pending] |
| compute roof (register-resident FP16 MMA, TOPS) | [pending] |
| sweep plateau (TOPS) | [pending] |
| float / integer plateau ratio | [pending] |
| fitted knee (ops/byte) | [pending] |
| **KILL E2 (K2a/K2b)** | [pending] |

## [pending] E3 -- INTEGER DETERMINISM ISLAND

| quantity | value |
|---|---|
| ARM A: divergent launches of 100 | [pending] |
| ARM A: GPU result == CPU oracle | [pending] |
| ARM B: divergent launches of 100 | [pending] |
| ARM B: GPU MMA result == CPU integer maths | [pending] |
| MMA self-check | [pending] |
| **KILL E3 (K3a..K3d)** | [pending] |

## [pending] E4 -- FLOAT NON-DETERMINISM CONTROL

| quantity | value |
|---|---|
| D1 launch-to-launch divergent launches | [pending] |
| D2 order sensitivity (bits differ / ULP) | [pending] |
| D3 relative error vs the double reference (fixed / chunked) | [pending] |
| D4 MMA order sensitivity (bits differ / ULP) | [pending] |
| **CONTROL FIRES / DOES NOT FIRE** | [pending] |

---

## [measured] FIRED VERDICTS (2026-12-31, RTX 4050 sm_89, bridge up after host restart)

The [pending] tables above are filled by these fired numbers. Kills frozen in RUNBOOK §4,
not re-tuned. Full record: research/nightshift/GPU-ROOFLINE-DETERMINISM-VERDICT.md.

| experiment | key numbers | verdict |
|---|---|---|
| E1 int roofline | mem roof 156.29 GB/s; compute roof 79.689 TOPS; plateau 13.631 TOPS; plateau/roof 0.171 (bar 0.60); knee 61.84 ops/byte in range | **KILL FIRES** — not compute-roofed (memory-bound at 17% of MMA peak) |
| E2 float roofline | mem roof 180.87 GB/s; compute roof 26.947 TOPS; plateau 6.857 TOPS; plateau/roof 0.254 (bar 0.80); float/int plateau 0.503 (bar 0.80); knee inf | **KILL FIRES** — not compute-roofed; float does not saturate like int |
| E3 integer island | reduction 100 launches 0 divergence, GPU==CPU ffdb763b; INT8 MMA 100 launches 0 divergence, GPU==CPU 8d131e91d99d03b7; self-check PASS | **HOLDS** — integer determinism island confirmed |
| E4 float control | D1 0; D2 order-sensitive ULP 2.147e9; D3 rel err fixed 9.09e-7 / chunked 4.94e-7; float reduction not reproducible vs CPU same order | **CONTROL FIRES** — float order-sensitive/lossy, justifies the island |

Clocks SM 2055→2715 MHz, temp 53.8→57.8 C, power 11.48→19.53 W. One card, one driver state;
the roofline plateau is a property of this kernel/card, not MMA in general. E2 memory-roof fit
invalid (too few points). [measured]/[inferred]

