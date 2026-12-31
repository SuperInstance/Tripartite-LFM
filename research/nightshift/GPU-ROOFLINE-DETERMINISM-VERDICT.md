# GPU ROOFLINE + DETERMINISM — FIRED VERDICTS (2026-12-31)

Bridge recovered after the host restart: cuInit 0, 1 device, NVIDIA GeForce RTX 4050 Laptop
GPU (6141 MiB). fire.sh ran E1–E4 under the pre-registered bridge gate; kills frozen in
RUNBOOK.md §4 were NOT re-tuned. Clocks: SM 2055→2715 MHz, temp 53.8→57.8 C, power
11.48→19.53 W. Logs: breakthroughs/rnd/gpu-mma-roofline/logs/. [measured]

## E1 — INTEGER-ACCUM ROOFLINE: KILL FIRES (claim falsified)
- memory roof (triad) 156.29 GB/s; compute roof (mma_peak_int) 79.689 TOPS.
- sweep plateau 13.631 TOPS; plateau/compute-roof = **0.171** (pre-registered bar 0.60).
- fitted memory-bound slope 0.220426 TOPS per op/byte; knee (fit) 61.84 ops/byte (inside
  swept range 16..2048); measured 90%-of-plateau at 512 ops/byte.
- VERDICT: compute-roofed = NO (roof hit False, knee inside range True) → K1 FIRES. The
  claim that register-resident INT8 MMA accumulation is compute-roofed on this card is
  falsified: the sweep plateaus at 17% of the MMA peak, memory-bound.

## E2 — FLOAT-ACCUM ROOFLINE: KILL FIRES (claim falsified)
- memory roof 180.87 GB/s; compute roof (mma_peak_f16) 26.947 TOPS.
- sweep plateau 6.857 TOPS; plateau/compute-roof = **0.254** (bar 0.80).
- fitted memory slope 0 (too few memory-bound points to fit); knee inf (outside range).
- E2 vs E1: int plateau 13.631, float plateau 6.857, ratio **0.503** (bar 0.80).
- VERDICT: compute-roofed = NO; float saturates like integer = NO (plateau bar False, knee
  bar False) → K2 FIRES. FP16 accum is also memory-bound here, and does NOT saturate like
  INT8 (half the plateau).

## E3 — INTEGER DETERMINISM ISLAND: HOLDS (all checks PASS)
- input digest matches CPU oracle 3725e3c1c402a365.
- ARM A reduction: 100 launches, **0 bit divergence**; GPU reduction == CPU oracle byte-for-byte
  (ffdb763b).
- ARM B INT8 MMA: inputs match oracle (A and B); INT8 MMA result == CPU integer maths
  byte-for-byte (**8d131e91d99d03b7**); 100 launches, **0 bit divergence**; self-check PASS.
- VERDICT: the integer determinism island HOLDS on this card — INT8 MMA and integer
  reduction are bit-exact reproducible across 100 launches and equal to the CPU integer
  oracle. No rounding excuse exists in the integer path.

## E4 — FLOAT NON-DETERMINISM CONTROL: CONTROL FIRES (island justified)
- D1 launch-to-launch divergent launches: 0.
- D2 order sensitivity: bits differ = 1 (ULP 2.14748e9).
- D3 relative error vs double reference: fixed 9.0935e-7, chunked 4.93898e-7.
- D4 MMA order sensitivity: bits differ 0 (ULP 0, abs err 2.04781e10).
- float reduction NOT reproducible against CPU under the SAME order (00000000c412e99c vs
  c412e99c); chunked-order does not reproduce the oracle (00000000c412e998 vs c412e998).
- VERDICT: control FIRES — float is order-sensitive and lossy on this card, which is exactly
  the justification for the integer island. (The check_determinism summary line labels the
  two float FAILs under an 'E3 KILL FIRES' header — that is the script's summary wording for
  the float control failing reproducibility; E3's integer checks all PASS as above.)

## The scientific result
On the RTX 4050: **INT8 MMA is a deterministic island** (byte-exact across launches, equal to
CPU integer math), **float is the order-sensitive/lossy control**, but **neither accumulation
path is compute-roofed** — both plateau far below the MMA peak (int 17%, float 25%), memory-
bound at the sweep. The roofline overclaim is falsified; the determinism island is confirmed.
This is the empirical anchor for an integer-island device certificate (see ideation note) and
feeds spasim-gpu / determinism-cert / polyglot-conformance cross-substrate parity.

## Honest limits
One card (RTX 4050, sm_89), one driver state. The roofline plateau is a property of this
kernel/card/driver, not of MMA in general. E2's memory-roof fit is invalid (too few points).
The island is measured for THIS kernel's integer ops, not all CUDA integer code. [measured]/[inferred]
