# RUNBOOK -- gpu-mma-roofline (E1..E4)

**Status: STAGED, NOT FIRED.** Written 2026-12-30 AKST while the WSL2 <-> Windows
GPU bridge is down (`cuInit` returns 100, `cuDeviceGetCount` returns 0). Every
device number in this lane is **[pending]** until the run below happens. The
offline compile status is **[measured]** and is recorded in section 6.

**This file is the pre-registration.** The kills in section 4 were written
before any device measurement existed. They are frozen. If a kill fires, it
fires; if it does not, it does not. Nothing here is re-tuned after the run.
The only permitted post-run edits are: filling in **[measured]** numbers,
appending the outcome, and recording an *instrument* failure (a broken
measurement), which is not a result.

---

## 1. The bridge gate (run this FIRST, every time)

```bash
python3 -c "import ctypes; lib=ctypes.CDLL('libcuda.so.1'); r=lib.cuInit(0); n=ctypes.c_int(); lib.cuDeviceGetCount(ctypes.byref(n)); print('cuInit',r,'devices',n.value)"
```

| output | meaning | action |
|---|---|---|
| `cuInit 0 devices 1` (or more) | bridge up | proceed to section 2 |
| anything else | bridge down | STOP. Do not run the binaries. Recovery is host side. |

Recovery (HOST side, from Windows PowerShell):

```
wsl --shutdown
```

then reopen this WSL distribution and re-run the gate. If `cuInit` still
returns 100 after `wsl --shutdown`, the NVIDIA driver on the Windows host
needs a reset; nothing in this lane can work around it.

Observed state when this runbook was written: `cuInit 100 devices 0`.

---

## 2. The one-shot fire script

```bash
cd /home/proart/projects/tripartite-lfm/breakthroughs/rnd/gpu-mma-roofline
bash fire.sh
```

`fire.sh` performs, in this order, and refuses to continue past a failure:

1. **bridge gate** (section 1). If the bridge is down it prints
   `BRIDGE DOWN`, tells you how to recover, and exits **3** without touching
   the device and without taking a number.
2. **build**: `nvcc -arch=sm_89` for all four programs + `gcc` for the CPU
   oracle (this is exactly `compile_offline.sh`).
3. **clocks**: `nvidia-smi --query-gpu=name,clocks.sm,clocks.mem,temperature.gpu,power.draw,utilization.gpu`
   into `logs/clocks-before.log`.
4. **run**: E1, E2, E3, E4, each under an exclusive `flock` on the
   house GPU lock (`.research-cache/z3-sm89/.gpu.lock`) so no co-tenant
   perturbs the clock state; the CPU oracle runs unlocked.
5. **clocks after**: `logs/clocks-after.log`.
6. **verdict**: `analyze.py` (E1/E2) and `check_determinism.py` (E3/E4) into
   `logs/verdicts.txt`.

Manual equivalent (if you want to run one experiment at a time):

```bash
bash compile_offline.sh                       # build only, no device needed
flock /home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock -c \
  'timeout 900 ./build/roofline_int | tee logs/E1.csv'
flock /home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock -c \
  'timeout 900 ./build/roofline_float | tee logs/E2.csv'
flock /home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock -c \
  'timeout 900 ./build/determinism_int | tee logs/E3.txt'
flock /home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock -c \
  'timeout 900 ./build/determinism_float | tee logs/E4.txt'
./build/cpu_oracle > logs/oracle.txt
python3 analyze.py --e1 logs/E1.csv --e2 logs/E2.csv
python3 check_determinism.py --e3 logs/E3.txt --e4 logs/E4.txt --oracle logs/oracle.txt
```

---

## 3. The measurement method (FROZEN before any run)

Applies to every timed configuration in E1 and E2.

| item | frozen value |
|---|---|
| timing source | `clock64()` inside the kernel (SM cycles) **and** `cudaEvent` wall time; the two are cross-checked |
| aggregation | per launch: median over blocks of the in-kernel cycle span; over the 30 launches: median again (also min reported) |
| warmup | 3 untimed launches per configuration, discarded |
| timed reps | **N = 30** per configuration |
| grid / block | 1 block per SM, 256 threads (8 warps) for the sweep and the roofs; the GEMM anchor uses its own tiling, fixed in code |
| clocks | recorded before and after via `nvidia-smi`; no clock locking is attempted |
| seeds | fixed in code: reduction seed `0x5EED0000C0FFEE01`, int-MMA seed `0x5EED0000C0FFEE02`, float-MMA seed `0x5EED0000C0FFEE03` |
| input size | reduction: 1,048,576 elements (4 MiB int32 / 4 MiB float) |
| buffers | triad 64 MiB per array; MMA sweep stream 256 MiB; GEMM 1024^3 int8/half |
| re-runs | a run is allowed to be repeated **only** if it is an instrument failure (section 5). The invalid attempt is recorded, not deleted. |

**Validity rules (instrument, not results):**

* **V1** if the wall time and the clock64-derived time disagree by more than
  10%, the configuration is INVALID (clocks moved under the measurement) --
  record it, do not interpret it.
* **V2** if no point in the MMA sweep reaches 80% of the triad bandwidth, the
  sweep's memory axis is not calibrated and the knee is not interpretable.
* **V3** if the SM clock in `clocks-after.log` differs from
  `clocks-before.log` by more than 5%, the whole run is CLOCK-CONTAMINATED:
  record it as such, and the run may be repeated once with the contaminated
  attempt kept on file.
* **V4** if `GEMM_SELFCHECK=FAIL`, the GEMM anchor's numbers are not
  interpretable; the sweep and the roofs are unaffected.

---

## 4. The four experiments and their pre-registered kills (FROZEN)

### E1 -- INTEGER-ACCUM ROOFLINE (`roofline_int.cu`)

**Question.** Where is the knee on sm_89, and does integer MMA hit the compute
roof?

**What is measured.** (1) the memory roof: a STREAM-like `triad_f32`; (2)
the compute roof: a register-resident INT8 MMA loop
(`mma.m16n8k32.s32.s8.s8.s32`); (3) the sweep: R MMAs per 4 KiB of DRAM
traffic for R in {1,2,4,8,16,32,64,128}, giving arithmetic intensities of
16R ops/byte; (4) the integer non-tensor path (`int_stream_accum`); (5) a
real INT8 GEMM anchor (warp-tiled, DRAM resident, intensity ~10.7 ops/byte).

The MMA stream in (2) and (3) is redundant by construction: it isolates the
tensor-core issue rate from the memory system. It is labelled `SYNTHETIC=1` in
the CSV and must not be quoted as a real workload's throughput. (5) is the
real-workload anchor.

**KILL E1 (the claim "integer MMA on sm_89 is compute-roofed" is FALSIFIED)**
if ANY of:

* **K1a** the sweep plateau (max achieved TOPS over the sweep) is
  **< 0.60 x** the register-resident INT8 MMA peak -- the MMA path never
  reaches the compute roof.
* **K1b** no plateau exists inside the swept range: the fitted knee intensity
  (`plateau / slope_of_memory_bound_points`) is **> the largest swept
  intensity** (2048 ops/byte) -- the compute roof is not reachable at any
  intensity this card can be driven to.
* **K1c** (validity) V1 or V2 is violated, in which case the run is
  INSTRUMENT-INVALID rather than a kill, and must be repeated once.

The KILL DOES NOT FIRE (claim survives) if the plateau is >= 0.60 x the peak
AND the fitted knee lies inside the swept range.

### E2 -- FLOAT-ACCUM ROOFLINE (`roofline_float.cu`)

**Question.** Does float accumulation saturate differently from integer
accumulation -- in throughput, and in where the knee sits?

**What is measured.** The identical structure to E1 with
`mma.m16n8k16.f32.f16.f16.f32` instead of the INT8 MMA, the identical triad
kernel, the identical sweep ladder (same arithmetic intensities, so the two
rooflines are directly comparable), the float non-tensor path, and a real FP16
GEMM anchor.

**KILL E2 (the claim "float and integer MMA saturate the same way" is
FALSIFIED)** if ANY of:

* **K2a** the float sweep plateau is **< 0.80 x** the integer sweep plateau.
* **K2b** the two fitted knees differ by **> 25%** in relative terms:
  `|knee_float - knee_int| / knee_int > 0.25`.

The KILL DOES NOT FIRE if neither holds.

### E3 -- INTEGER DETERMINISM ISLAND (`determinism_int.cu`)

**Question.** Is the integer path on this card a determinism island -- bit
identical across launches and byte identical to a CPU reference?

**What is measured.** Two arms, both over the same seeded 1,048,576-element
int32 input:

* **ARM A** -- integer reduction, 1 block x 256 threads, **100 launches**.
  Reduction order (documented, fixed, no atomics): thread `tid` sums indices
  `tid, tid+256, tid+512, ...` in ascending order; within a warp an XOR
  butterfly over offsets 16, 8, 4, 2, 1 folds the 32 lane partials; across
  warps thread 0 adds the 8 warp totals in ascending warp order.
* **ARM B** -- INT8 tensor-core matmul `mma.m16n8k32.s32.s8.s8.s32`
  (16x32 by 32x8, s32 accumulator), **100 launches**.
* **CROSS-CHECK** -- the CPU oracle (`cpu_oracle.c`, pure C11, independent of
  CUDA) re-derives the same inputs from the same seeds and computes the same
  results under the same order. `check_determinism.py` compares.

**KILL E3 (the island is FALSIFIED for these paths) if ANY of:**

* **K3a** any launch in ARM A differs bitwise from launch 1.
* **K3b** any launch in ARM B differs bitwise from launch 1.
* **K3c** the GPU ARM A result differs from the CPU oracle's result
  (`E3_INT_FIRST != ORACLE_INT_FIXED`).
* **K3d** the GPU ARM B result differs from the CPU's plain-integer
  mathematics (`MMA_C_DIGEST != ORACLE_MMA_INT_REF_DIGEST`).

**Instrument rules, not kills:** a digest mismatch on the *inputs*
(`INPUT_DIGEST_INT`, `MMA_A_DIGEST`, `MMA_B_DIGEST`) means the two sides
generated different data -- an instrument failure, reported as such, never as a
determinism failure. `E3_MMA_SELFCHECK=FAIL` (GPU vs host mathematics) is
also an instrument failure. The integer input cannot overflow int32
(|value| <= 500, |sum| <= 5.0e8 < 2^31), so the island test is about
determinism and not about wrap-around.

### E4 -- FLOAT NON-DETERMINISM CONTROL (`determinism_float.cu`)

**Question.** Does the float path actually behave differently from the
integer path -- and can we show WHY the island matters?

**This arm is a control: it is allowed to come out either way, and the
outcome is recorded as it comes out.**

**What is measured.** Over the same seeded 1,048,576-element float32 input
(1 in 8 elements is 2^-20 scale, all exactly representable):

* **ARM C** -- float reduction, fixed order, **100 launches**.
* **ARM D** -- float reduction, order-varying: thread `tid` owns a
  *contiguous chunk* instead of a strided slice, so the summation tree
  changes.
* **ARM E** -- the same FP16 matmul computed two ways: one `m16n8k16` MMA
  versus two `m16n8k8` MMA steps. Same mathematics, different accumulation
  granularity inside the tensor core.

**Pre-registered divergence metrics:**

* **D1** = number of the 100 ARM C launches whose result bits differ from
  launch 1 (launch-to-launch instability).
* **D2** = bit-difference flag plus ULP distance between ARM C (fixed order)
  and ARM D (chunked order) -- the ORDER SENSITIVITY metric.
* **D3** = relative error of ARM C and ARM D against a double-precision
  reference sum.
* **D4** = bit-difference flag plus ULP distance between the `m16n8k16` and
  `m16n8k8` MMA orderings -- ORDER SENSITIVITY AT THE TENSOR-CORE LEVEL.

**CONTROL FIRES** (the island's justification is demonstrated on this card) iff
**(D2 bits differ OR D4 bits differ) AND** at least one float path shows a
non-zero error against the double reference.

**CONTROL DOES NOT FIRE** (honest negative) if neither ordering differs in
bits and every float path is exact against the double reference: on this card
and this data the float path happened to be order-insensitive, so **this
dataset does not demonstrate the island's necessity**. That is a legitimate
result to publish; it is not a failure of the experiment.

**What the control does NOT claim.** A control that fires does not show that
float MMA is *non-deterministic run to run* on this card -- the launch-to-
launch metric D1 is reported separately for exactly that reason, and may well
be 0 on a single card. The island argument rests on order-independence and
exactness, not on run-to-run wobble.

**Offline prediction already on record (CPU only, [measured] on the CPU):**
`cpu_oracle` computes the fixed-order and chunked-order float sums on the
CPU and they already differ in the last bits
(`ORACLE_FLOAT_FIXED=c412e99c` vs `ORACLE_FLOAT_CHUNKED=c412e998`, relative
error vs the double reference 9.09e-07 and 4.94e-07). E4 on the GPU is
therefore expected to reproduce a bit difference between the two orders. If
the GPU shows NO difference, that disagreement between the CPU oracle and the
GPU is itself the finding and must be reported as such.

---

## 5. What a negative means (each kill, read out loud)

* **K1a fires** -- "integer MMA is compute-roofed on this card" is FALSE. The
  integer MMA path reaches at most 60% of the tensor-core issue rate even
  when it is the only thing running. For this program that means the
  integer-tensor-core formulation cannot be justified by "it uses the compute
  roof"; it must be justified by bytes moved (the bitplane argument) or not
  at all.
* **K1b fires** -- the compute roof is not reachable at any intensity the
  4050 can be driven to (the fitted knee is beyond 2048 ops/byte). This is the
  expected shape for a bandwidth-limited consumer part and is the *deep
  question* of the lane: on this card, at realistic LLM tile shapes, the
  workload is memory-bound and the formulation that minimizes bytes moved
  wins. A K1b with a K1a PASS means "the MMA path can reach the compute roof
  in isolation, but only at intensities no real workload has".
* **K2a / K2b fire** -- float accumulation does NOT saturate like integer
  accumulation on this card: either the float tensor path issues fewer
  operations per second (throughput), or the two paths cross the roof at
  different intensities (knee). Either way, "pick float because it is
  faster" and "pick integer because it is reproducible" are separate
  arguments and cannot be traded against each other without re-deriving the
  trade.
* **K3a..K3d fire** -- the integer determinism island is FALSIFIED for the
  paths tested. This is the expensive negative in the lane: it would mean the
  receipts standard (which rides the integer island) cannot rely on this card.
  Note the scope: it falsifies the island for THESE paths on THIS card, not
  the general thesis.
* **The E4 control does not fire** -- the float path was order-insensitive on
  this card and dataset. That does NOT rescue the island's thesis, it only
  means this particular dataset does not exhibit the failure mode that
  motivates it. The island still rests on exactness (an integer sum has no
  rounding to lose); it just means order-sensitivity was not demonstrated
  here. Publish it as such.

---

## 6. Offline compile status [measured] (2026-12-30 AKST, no device needed)

Toolkit: `nvcc` 13.1.115 at `/usr/local/cuda/bin/nvcc`; host compiler
`gcc` 15.2.0 (Ubuntu 26.04). Command: `bash compile_offline.sh`.

| file | `-arch=sm_89 -cubin` | link | PTX MMA instructions present |
|---|---|---|---|
| `roofline_int.cu` | **OK** (67,944 B cubin) | OK | 17x `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32` |
| `roofline_float.cu` | **OK** (75,560 B cubin) | OK | 19x `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32` |
| `determinism_int.cu` | **OK** (24,800 B cubin) | OK | 1x `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32` |
| `determinism_float.cu` | **OK** (32,672 B cubin) | OK | 1x `mma.sync.aligned.m16n8k16...`, 2x `mma.sync.aligned.m16n8k8...` |
| `cpu_oracle.c` | **OK** (`gcc -O2 -std=c11 -Wall`) | OK | n/a |
| `analyze.py`, `check_determinism.py` | **OK** (parse) | n/a | n/a |

All four CUDA programs link into runnable binaries WITHOUT a device. The
bridge gate was exercised: `bash fire.sh` prints `BRIDGE DOWN (cuInit=100
devices=0)` and exits **3** without running anything.

**Not yet measured (all [pending]):** every device number in this lane.

---

## 7. Recording the run

When the bridge recovers:

1. Run `bash fire.sh`. Keep every file in `logs/`.
2. Copy the console verdicts into `RESULTS.md` under a **"[measured]"**
   heading, with the date, the device string from `clocks-before.log`, and
   the SM clock used.
3. Append the outcome of each kill as FIRES / DOES NOT FIRE, verbatim from
   `logs/verdicts.txt`. Do not paraphrase a kill into a softer claim.
4. Label everything: `[measured]` for device numbers, `[design]` for the
   method, `[pending]` for anything not taken, `[inferred]` for reasoning.
5. If a kill fired, do NOT re-tune the threshold. The threshold stays as it
   is; the finding stands. A new hypothesis needs a new pre-registration.
6. Update `research/nightshift/GPU-EXPERIMENT-DESIGNS.md` with the same
   numbers and the same labels.

Files produced by a run:

| file | what |
|---|---|
| `logs/E1.csv` | integer roofline sweep (CSV, one row per configuration) |
| `logs/E2.csv` | float roofline sweep |
| `logs/E3.txt` | integer island: digests, divergence counts, self-check |
| `logs/E4.txt` | float control: D1..D4 metrics |
| `logs/oracle.txt` | the CPU oracle's independent results |
| `logs/clocks-before.log`, `logs/clocks-after.log` | clock/thermal evidence |
| `logs/verdicts.txt` | the mechanical verdicts from both checkers |
