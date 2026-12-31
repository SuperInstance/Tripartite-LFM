# GPU EXPERIMENT DESIGNS (E1-E4) -- RTX 4050 / sm_89

2026-12-30 AKST, nightshift experiment-design worker.

**Bridge state observed: DOWN.** `cuInit` returns **100**, `cuDeviceGetCount`
returns **0**. Recovery is host side (`wsl --shutdown` from Windows
PowerShell, then reopen). Therefore **no device number exists yet**: every
device quantity below is **[pending]**. The offline compile status is
**[measured]** and is real: all four kernels compile for sm_89 and link into
runnable binaries without a device.

Lane lives in `breakthroughs/rnd/gpu-mma-roofline/`. The pre-registration is
`breakthroughs/rnd/gpu-mma-roofline/RUNBOOK.md`; the kill thresholds there
were written BEFORE any measurement existed and are frozen.

---

## 0. Why these four, in one paragraph

The program claims that **integer tensor-core accumulation is a determinism
island**: integer accumulation is exact, so the summation order cannot change
a bit, so a receipt computed on the GPU can be reproduced on a CPU and
reproduced again on another run. The thesis so far rests on inference plus a
P0.3 measurement on a *different* code path (the delta-slot bitplane). The
4050 gives us the chance to test the thesis where it bites -- on the tensor
cores themselves -- and to measure what those tensor cores are actually worth
in bytes and flops on this particular, bandwidth-limited consumer part.
E1 and E2 measure the machine; E3 and E4 test the claim that the claim's
justification (exactness) is a real, demonstrable difference between the
integer path and the float path. The measurements are cheap; the discipline
is the point.

---

## E1 -- INTEGER-ACCUM ROOFLINE

**Question.** Where is the knee on sm_89, and does integer MMA hit the compute
roof?

**Method.** Four reference points, one device, one clock window:

1. **memory roof** -- STREAM-like `triad_f32` (float4, 64 MiB per array).
2. **compute roof** -- register-resident `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32`
   loop, 8 independent accumulator sets. This is the tensor-core issue rate
   with no memory traffic at all.
3. **the sweep** -- R MMAs per 4 KiB of DRAM traffic, R in
   {1,2,4,8,16,32,64,128} with 8 warps per block, giving arithmetic
   intensities of exactly **16R ops/byte** (16 .. 2048). This is what makes
   the knee observable: the achieved TOPS rises with intensity and then
   flattens where the MMA issue rate, not the memory system, is the limit.
4. **anchors** -- `int_stream_accum` (the integer non-tensor path) and a
   warp-tiled DRAM-resident INT8 GEMM (intensity ~10.7 ops/byte) so the sweep
   is not read as a claim about real workloads.

The MMA stream in (2) and (3) is redundant by construction. It is labelled
`SYNTHETIC=1` in the CSV and is a machine probe, not a workload.

**Pre-registered kill (FROZEN).** "Integer MMA on sm_89 is compute-roofed" is
FALSIFIED if
* **K1a** the sweep plateau < **0.60 x** the register-resident INT8 MMA peak; or
* **K1b** the fitted knee (plateau / slope of the memory-bound points) lies
  **beyond the largest swept intensity** (2048 ops/byte) -- the compute roof is
  not reachable at any intensity this card can be driven to; or
* **K1c** validity rule V1/V2 is violated, in which case the run is
  INSTRUMENT-INVALID (not a kill) and may be repeated once with the invalid
  attempt kept on file.

The kill does not fire if the plateau is >= 0.60 x the peak AND the knee is
inside the swept range.

**What a negative means.** If K1b fires, the honest reading is the one the
GPU-DEEP-INSIGHT thesis already suspects: the 4050 is a bandwidth-limited
part, so the formulation that minimises BYTES MOVED is what wins, and
"we used the tensor cores" is not an argument on its own. If K1a fires, the
integer MMA path cannot even saturate the tensor cores when memory is idle,
and the byte-shaving argument gets stronger. Either way the program loses a
rhetorical card, not an engine.

---

## E2 -- FLOAT-ACCUM ROOFLINE

**Question.** Does float accumulation saturate differently from integer
accumulation -- in throughput and in where the knee sits?

**Method.** The identical structure with `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32`
(FP16 operands, FP32 accumulate) instead of the INT8 MMA, the identical triad
kernel, the identical intensity ladder (16R ops/byte, so the two rooflines
are directly comparable), a float streaming-accumulation anchor, and a real
FP16 GEMM anchor (tolerance-based self-check against a double reference,
because the FP32 accumulation order inside the MMA is implementation defined).

**Pre-registered kill (FROZEN).** "Float and integer MMA saturate the same
way" is FALSIFIED if
* **K2a** the float sweep plateau < **0.80 x** the integer sweep plateau; or
* **K2b** the two fitted knees differ by **> 25%** relative.

**What a negative means.** Float and integer are then two different machines
for two different reasons, and the trade cannot be made in one sentence:
float buys throughput (or not) and pays in reproducibility; integer buys
reproducibility and pays in bytes and flops. The receipt standard must stay
on the integer side either way, because its justification is exactness, not
speed.

---

## E3 -- INTEGER DETERMINISM ISLAND

**Question.** Is the integer path on this card bit-identical across launches
and byte-identical to a CPU reference?

**Method.** Two arms over the same seeded 1,048,576-element int32 input
(`|value| <= 500`, so no int32 overflow -- the test is about determinism, not
about wrap-around):

* **ARM A** -- integer reduction, 1 block x 256 threads, **100 launches**.
  Fixed documented order, no atomics: thread `tid` sums `tid, tid+256, ...`
  ascending; within a warp an XOR butterfly (16, 8, 4, 2, 1); across warps
  thread 0 adds the 8 warp totals ascending.
* **ARM B** -- INT8 MMA matmul `m16n8k32.s32.s8.s8.s32` (16x32 by 32x8, s32
  accumulator), **100 launches**.
* **CROSS-CHECK** -- `cpu_oracle.c` (pure C11, no CUDA) re-derives the same
  inputs from the same seeds and evaluates the same order, so the GPU and the
  CPU are compared on identical bytes. Input digests are printed on both
  sides, so a generation mismatch is separable from a determinism failure.
  The oracle also computes the plain-integer matmul, which the GPU's MMA
  result must match byte for byte.

**Pre-registered kill (FROZEN).** The island is FALSIFIED for these paths if
* **K3a** any ARM A launch differs bitwise from launch 1; or
* **K3b** any ARM B launch differs bitwise from launch 1; or
* **K3c** the GPU ARM A result differs from the CPU oracle; or
* **K3d** the GPU ARM B result differs from the CPU's plain-integer maths.

Digest mismatches on the INPUTS, or a failed MMA self-check, are INSTRUMENT
failures and are reported as such -- never as a determinism failure.

**What a negative means.** This is the expensive negative in the lane: the
receipt standard rides the integer island, so K3a-K3d would mean the island
does not hold on this card for these paths, and the certification service
would have to certify something weaker than bit-identity. It would be scoped
to THIS card and THESE paths, not to the general thesis.

---

## E4 -- FLOAT NON-DETERMINISM CONTROL

**Question.** Can we show *why* the integer island matters, by measuring the
float path's order sensitivity on the same card?

**Method.** The same seeded 1,048,576-element float32 input (all values
exactly representable; 1 in 8 is 2^-20 scale, so a float32 sum loses or keeps
them depending on order):

* **ARM C** -- float reduction, fixed order, **100 launches**.
* **ARM D** -- float reduction, order-varying (contiguous chunks per thread
  instead of strided slices): same mathematical sum, different summation tree.
* **ARM E** -- the same FP16 matmul computed as one `m16n8k16` MMA versus
  two `m16n8k8` MMA steps: same mathematics, different accumulation
  granularity inside the tensor core.

**Pre-registered divergence metrics (FROZEN).**
* **D1** -- ARM C launches (of 100) whose bits differ from launch 1.
* **D2** -- bit-difference flag and ULP distance between ARM C and ARM D.
* **D3** -- relative error of ARM C and ARM D against a double-precision
  reference sum.
* **D4** -- bit-difference flag and ULP distance between the `m16n8k16` and
  `m16n8k8` MMA orderings.

**Control rule (FROZEN).** The CONTROL FIRES iff **(D2 differs OR D4
differs) AND** at least one float path shows a non-zero error against the
double reference. Otherwise the CONTROL DOES NOT FIRE, and the honest
negative is published: on this card and this dataset the float path was
order-insensitive, so this dataset does not demonstrate the island's
necessity.

**A control that fires does NOT show run-to-run non-determinism.** D1 is
reported separately and may well be 0 on a single card; the island argument
rests on exactness and order-independence, not on run-to-run wobble.

**[measured, CPU only] a prediction already on record.** `cpu_oracle` -- no
GPU involved -- already shows the float non-associativity on exactly the
input the GPU program will use: fixed-order sum bits `c412e99c` vs
chunked-order sum bits `c412e998` (they differ), with relative errors
9.0935e-07 and 4.9390e-07 against the double reference (-587.64961210498586).
E4 is expected to reproduce a bit difference on the device; if the GPU shows
none, the disagreement between oracle and device is itself the finding.

---

## Offline compile status [measured] (2026-12-30 AKST)

`nvcc` 13.1.115, `gcc` 15.2.0, `bash compile_offline.sh` -> exit 0.

| file | `-arch=sm_89 -cubin` | link | PTX MMA instructions |
|---|---|---|---|
| `roofline_int.cu` | OK (67,944 B) | OK | 17x `mma.m16n8k32.s32.s8.s8.s32` |
| `roofline_float.cu` | OK (75,560 B) | OK | 19x `mma.m16n8k16.f32.f16.f16.f32` |
| `determinism_int.cu` | OK (24,800 B) | OK | 1x `mma.m16n8k32.s32.s8.s8.s32` |
| `determinism_float.cu` | OK (32,672 B) | OK | 1x `mma.m16n8k16...`, 2x `mma.m16n8k8...` |
| `cpu_oracle.c` | OK (`gcc -O2 -std=c11 -Wall`) | OK | n/a |
| `analyze.py`, `check_determinism.py` | OK (parse) | n/a | n/a |

The bridge gate was exercised end to end: `bash fire.sh` prints
`BRIDGE DOWN (cuInit=100 devices=0)` and exits **3** without running
anything.

---

## Recovery procedure (root fires it)

```bash
# 0. host side (Windows PowerShell): wsl --shutdown      <-- OUTSIDE this shell
# 1. reopen WSL, then:
cd /home/proart/projects/tripartite-lfm/breakthroughs/rnd/gpu-mma-roofline
python3 -c "import ctypes; lib=ctypes.CDLL('libcuda.so.1'); r=lib.cuInit(0); n=ctypes.c_int(); lib.cuDeviceGetCount(ctypes.byref(n)); print('cuInit',r,'devices',n.value)"
#    expect: cuInit 0 devices 1     (otherwise stop; nothing to do here)
bash fire.sh
```

`fire.sh` builds, records clocks before and after, runs E1..E4 under the
house `flock` on the GPU lock, runs the CPU oracle, and prints the verdicts
from `analyze.py` and `check_determinism.py`. Then copy the verdicts into
`breakthroughs/rnd/gpu-mma-roofline/RESULTS.md` under `[measured]`, and
update this file with the same numbers and the same labels.

**Never re-tune a threshold.** A kill that fires fires. A new hypothesis
needs a new pre-registration.
