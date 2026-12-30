<!-- Wide-audience copy of .research-cache/z3-sm89/design/REPORT.md (snapshot 2026-12-29 night; late additions 2026-12-29 evening).
     Evidence artifacts live under .research-cache/z3-sm89/ (a gitignored working area on this machine);
     paths inside this report are relative to it, and STATE.md there is canonical. -->

# z3-sm89 — compact external synthesis

> **Snapshot as of 2026-12-29 night, updated for the 2026-12-29 evening results** (synthetic layer
> budget, tenancy, persistent dispatcher). **STATE.md is canonical**; if anything here conflicts with
> STATE.md, STATE.md wins. Paths below are relative to `.research-cache/z3-sm89/`.
> Labels: **[proved]** exact/exhaustive finite check; **[measured]** on the RTX 4050 Laptop
> (sm_89 / AD107, 20 SMs, **24 MiB L2** per `cudaDeviceProp.l2CacheSize = 25,165,824 B`; earlier
> docs said 12 MB — corrected by synth-layer-bench; 192 GB/s, 68 W cap spec, WSL2, CUDA 13.1) under
> `flock ../.gpu.lock`; **[design]** argued or inferred, not directly measured.
> **Every latency/throughput number is stated with its clock state.**

**Clock-state vocabulary** (clock/RESULTS.md, clock-reconcile/RESULTS.md, clock-aware-bench/RESULTS.md):
**cold** ≈2.055 GHz (fresh process / short burst); **warm-boost** ≈2.70–2.715 GHz (after ~185–250 ms
pure-mma pre-warm); **heavy streaming** ≈2.04 GHz (pre-warmed full-grid single launches, each re-reading all 21 MB operands from DRAM); **sustained** ≈2.31 GHz (immediately after a ~0.5 s full-grid chunk; 2.22–2.34 across holds); **L2-resident outer-rep** 2.22–2.25 GHz.

---

## 1. Executive summary

The program built and characterized an optimal ternary ({−1,0,+1}) matmul kernel on sm_89, proved its arithmetic minimal, mapped the GPU's clock behavior, delivered a working C ABI + Rust surface with small-M support, and measured the boundary of several adjacent ideas (Hamming NN, bitsliced Z3, warp/CTA/grid consensus, persistent mailbox, PCIe transfer). Core kernel work is complete; the remaining items are integration/consumption questions, not kernel-tuning questions.

**Headline numbers — `opt_2x4_w4a_pf_ro` at 4096³ [measured]:**

| metric | value | clock state / note | source |
|---|---|---|---|
| CUDA-event median | **0.7102 ms** | **cold/base** 2.055 GHz in-kernel (2.019 GHz event-effective) | opt2/RESULTS.md |
| in-kernel span | **0.703 ms** (0.7030) | cold, dressed clock-state copy | clock-reconcile/RESULTS.md; clock-aware-bench/RESULTS.md |
| cycles/launch | **1,433,832** (mean of 4 rounds; min 1,432,281) | clock-invariant; 162 regs, 0 spills, 4 warps/blk, 12 warps/SM | opt2/RESULTS.md |
| issue efficiency | **87.8%** of 0.24985 mma/clk/SM pure-mma peak | min 1,259,047 / 1,433,832 cycles | opt2/RESULTS.md |
| throughput (cold) | **96.8 T trit-MAC/s** event-derived (98.0 T span) | 6.872e10 / 0.7102 ms | opt2/RESULTS.md; clock-aware-bench/RESULTS.md |
| warm-boost same kernel | span **0.5371 ms** / event **0.5712 ms** / **128.3 T** span (120.3 T event) | 2.705 GHz | clock-aware-bench/RESULTS.md |
| sustained (post-0.5 s chunk) | span **0.6226 ms** / event 0.6584 ms / 110.7 T span | 2.325 GHz | clock-aware-bench/RESULTS.md |
| arithmetic floor | **1,259,047 cyc** = **0.617 ms** @ 2.04 GHz = **111.3 T** | 3-pass mma issue minimum; 0.650 ms / 105.7 T if 1.937 GHz assumed | opt2/RESULTS.md; clock/RESULTS.md |

- **Key verdicts:** 3-pass b1 `and.popc` is algebraically optimal and measured fastest (2-pass impossible; 4-pass 25% suboptimal) [proved]; the kernel is near the hardware floor (12.2% cycle headroom vs theoretical, ~9.3% of it irreducible memory traffic) (design/REVIEW-2.md) [measured]; the 2.70→~2.04 GHz drop is a reproducible activity/instruction-mix power-policy effect (H1+H3), not data density or occupancy [measured], but exact wattage is unreadable (permanent caveat); INT4, FP8, cp.async/smem, 17:27-for-matmul, precomputed-NZ, prefetch.L1, early-exit and mega-kernel microVM-as-default are all killed by measurement (section 7).
- **Complementary primitives:** Hamming NN via unary lift runs a fused argmin at 0.9656 ms cold [measured]; minimal LOP3 Z3 add/mul are 4/3 gates at ~98% of 64 LOP3/clk/SM [proved]+[measured]; AVX-512 is a bit-exact oracle/fallback only [measured]; persistent control and consensus latencies are measured but narrow (sections 6–7).

## 2. Canonical results table — delivery kernels × clock states

Steady-launch medians, 3 fresh process runs per state, real ternary 4096³ (small-M: N=K=4096; Hamming: 8192×32768), from clock-aware-bench/RESULTS.md [measured]. "Dressed" opt2 copy adds rep/trace fields (166 regs vs canonical 162), hence 1.4416–1.4493e6 cycles (+0.5–1.1% vs canonical 1,433,832). T = M·N·K / time.

| kernel | state | clock GHz | cycles | span ms | event ms | rate (span / event) |
|---|---|---:|---:|---:|---:|---|
| **opt2** `opt_2x4_w4a_pf_ro` | cold | 2.056 | 1,441,551 | 0.7030 | 0.7317 | 98.0 / 93.9 T |
| opt2 | warm-boost | 2.705 | 1,449,307 | 0.5371 | 0.5712 | 128.3 / 120.3 T (1.309× span) |
| opt2 | sustained | 2.325 | 1,443,360 | 0.6226 | 0.6584 | 110.7 / 104.4 T |
| **g2x4** `g_2x4_3p_w21` (16 warps/SM) | cold | 2.055 | 1,565,258 | 0.7634 | 0.7922 | 90.2 / 86.8 T |
| g2x4 | warm-boost | 2.707 | 1,597,792 | 0.5919 | 0.6292 | 116.4 / 109.2 T (1.290× span) |
| g2x4 | sustained | 2.325 | 1,561,764 | 0.6723 | 0.7078 | 102.4 / 97.1 T |
| **small-M** `sm_1x4_pf_ro` M=1..16 | cold | 2.055 | 10,275–10,307 | 4.97–5.03 µs | 17.3–18.4 µs (quiet 13.3) | B-bound |
| small-M | warm-boost | ~2.70 | 10,714–10,733 (+4.1–4.3%) | 3.93–3.98 µs | 11.3–12.3 µs (quiet 9.0–11.7, min 8.19) | span 1.26× |
| **Hamming fused argmin** 8192×32768 | cold | 2.055 | 1,959,970 max-SM | 0.9539 | 0.9975 | 2.81e11 / 2.69e11 pairs/s |
| Hamming | warm-boost | 2.713 | 1,961,965 max-SM | 0.7235 | 0.7598 | 3.71e11 / 3.53e11 pairs/s (1.318× span) |
| **FFI large** (opt2 in `libtritgemm.so`) single run+sync | cold | 2.056* | 1.442e6* | 0.7030* | 0.7117 (wall 0.7831) | 96.6 T event |
| FFI large single | warm-boost | 2.705* | 1.449e6* | 0.5371* | 0.5477 (wall 0.6174) | 125.5 T event (1.299×) |
| FFI large queued-20 /call | cold | 2.056* | — | — | 0.7055 (0.7035–0.7117) | 97.4 T event |
| FFI large queued-20 /call | warm-boost | 2.705* | — | — | 0.5376 (0.5345–0.5396) | 127.8 T event (1.312×) |
| **PCIe pinned H2D** (4 MiB–256 MiB) | clock-independent | — | — | — | 4 KiB 8.67 µs single; queued8 4.74 µs | **13.3–13.4 GB/s** |
| **PCIe pinned D2H** | clock-independent | — | — | — | 4 KiB 6.46 µs single | 13.1–13.2 GB/s |

\* FFI does not expose cycles/traces; starred values are the identical opt2 kernel measured in the same harness. Current FFI headline via Rust API is 4096³ sync **0.7381 ms** / queued **0.7058 ms** (ffi/RESULTS.md). Canonical Hamming headline in hamming/RESULTS.md is 0.9656 ms cold event (2.78e11 pairs/s, 7.12e13 padded bits/s); clock-aware re-measurement is +3.3% event jitter. Pageable H2D 12.3–12.9 GB/s (≥1 MiB), pageable D2H 11–12 GB/s (64–256 KiB only 2.3–5.8 GB/s) (h2d-bench/RESULTS.md).

## 3. Proved algebra [proved]

- **Boolean rank of ternary inner product = 3; 2 terms impossible** — exhaustive over all 6 Boolean functions × 36 input pairs with free row/col terms, exact rational check (ideation_dec.py, ideation_exact.py). Optimal identity: **a·w = 2·agree − nz**, i.e. `2*(popc(A+&B+) + popc(A-&B-)) − popc((A+|A-)&(B+|B-))`; the 4-pass dual-plane form is **25% suboptimal**; XOR-popc adds no power.
- **GF(3) mod-3 output still needs 3 terms** — exhaustive 49 functions × 4704 pairs (ideation_gf3c.py).
- **Unary lift:** L1(x,y) = Σ_t Hamming(1[x≥t], 1[y≥t]); **1-D OT = sorted-L1** (monotone); **circular W1 = min over cuts** (E6 verified 400/400, cutting only at data points suffices) (hamming/RESULTS.md; EXPERIMENTS.md E6; ideation_circw1.py).
- **Minimal LOP3 Z3 circuits:** **add = 4 LOP3, mul = 3 LOP3**, negate = 0 (swap P,N); no ≤3-gate add or ≤2-gate mul exists; PTX emits exactly 4/add word and 3/mul word; validated on exhaustive 9-state truth, 1500 random words, and 167.7M GPU lane-ops with 0 mismatches (z3bits/RESULTS.md).
- b1 mma m16n8k256 is native on sm_75–sm_89 (ptxas + bit-exactness + throughput); **absent on consumer Blackwell sm_120/121** (STATE.md).

## 4. Ceiling ladder and why b1 wins

| mma | MAC/clk/SM | ternary route | T at 1.937 GHz* | 4096³ floor* |
|---|---:|---|---:|---:|
| **b1 m16n8k256** | **8187** | 3-pass optimal | **105.7** (0.617 ms @ 2.04 GHz / 111.3 T) | **0.65 ms** |
| b1 m16n8k256 | 8187 | 4-pass dual-plane | 79.3 | 0.87 ms |
| s4 m16n8k64 (INT4) | 2047 | direct | 79.3 (= 4-pass b1) | 0.87 ms |
| s8 m16n8k32 | 1023 | — | — | — |
| fp8 e4m3 m16n8k32 (f32 acc) | 512 | direct | 19.8 | 3.5 ms |
| fp16 m16n8k16 | 256 | direct | 9.9 | 6.9 ms |

Exact ladder: **b1 = 4× int4 = 8× int8 = 16× fp8 = 32× fp16 MAC/clk/SM** (probes/mma_peak3.cu [measured]). *Ceilings are clock-relative (~±7%): 8187 was calibrated at sustained pure-mma
**2.70 GHz** (884 TOPS in-kernel; clock/RESULTS.md). At 2.04 GHz the 3-pass floor is 0.617 ms /
111.3 T; at 2.70 GHz ~0.47 ms.

- **All mma types share one issue slot:** total ≤**0.25 inst/clk/SM** (1 mma per 4 clk, 4 SMSPs × 1 per 16 clk). Measured: b1+s4 additive (mixed/sum 0.991, total 0.2500); b1+fp16 2:1 total 0.2446; b1+fp16 1:1 9.144 clk/pair (overlap 71.7%, only 1.32× over sequential, b1 squeezed to 44.1% of solo); b1+fp8 1:1 total 0.2075 (pipes/RESULTS.md E2).
- **b1 latency 24.25 clk/link** (dependent chain, 800k links); per-warp issue interval 16.00 clk/mma. Need ≥2 independent chains/SMSP = ≥8 chains SM-wide; need **≥4 warps/SM** across 4 SMSPs to reach 0.25 (1 warp = 0.0625 = 25% of SM; 1 vs 8 warps = exactly 4.000× cycles). Winning kernels use 12–16 warps/SM (96–128 chains), hiding latency fully (pipes/RESULTS.md E3/E10).
- **INT4 direct is 1.80× slower** than optimized b1 (best tiled 1.385–1.392 ms = 49.4–49.6 T, 62.4–62.6% of its 79.3 T ceiling, vs 0.773 ms b1; ~1.95× vs opt2 0.710 ms); naive INT4 9.944 ms is 4.5× slower than naive b1 4-pass 2.222 ms (kernels/RESULTS-INT4.md). Portable fallback for sm_120/121.
- **FP8 skipped for throughput:** 19.8 T ceiling is 5.3× below 3-pass b1; FP32-acc halves the rate; fp16-acc m16n8k16 ~39.7 T still 2.7× below (STATE.md; design/REVIEW.md).

## 5. Clock model (clock/, clock-sweep/, clock-reconcile/, clock-aware-bench/)

- **States measured:** cold idle/base **2.055 GHz**; warm light/pure-mma **2.70–2.715 GHz**; full ternary kernel **~2.04 GHz** (streaming heavy state); sustained post-chunk **2.31 GHz** (2.309–2.310 in clock-reconcile, 2.325 in clock-aware-bench); **L2-resident outer-rep 2.220–2.250 GHz** (suite range 2.22–2.34). Cycles/launch are clock-invariant (~1.44e6 opt2, ~1.56e6 g2x4; Hamming 1.96e6 max-SM); ms = cycles/clock + ~7–30 µs dispatch.
- **Cold boost ramp:** fresh processes start at 2.055 GHz and step up to ~2.715 GHz after **~185–250 ms** of sustained load, on 1 or 20 SMs alike (time-based) (clock-sweep/RESULTS.md).
- **What drops the clock (H1+H3):** pure mma never drops (2.698–2.715 GHz at 1–20 SMs and 1–32 warps/SM; sustained ~0.3 s). At fixed 20 SMs × 12 warps, ~0.15–0.2 s windows: pure mma 2.698; L2 LDG 2.571; pure ALU 2.411; mma+LDG 2.446; full opt2 2.27 (steady 2.25). Long opt2 grid sweep: 1–8 SMs 2.700–2.715; 12 SMs 2.643; 16 SMs 2.504; 20 SMs 2.377; full grid settles 2.21–2.26. **H1 SUPPORTED** as total-activity control (exact 68 W unproven); **H3 SUPPORTED** (mix); **H2 (fixed time-ramp sole cause) REFUTED**; H4 external tenancy not primary, not formally excluded.
- **Staircase & duty recovery:** pre-warmed full-grid opt2 ~2.71 until ~21 ms → ~2.49–2.505 until ~100 ms → ~2.20 thereafter (stays 2.18–2.20 for 1.37 s); cold start holds 2.055 ~208 ms → jumps to ~2.20 (never visits 2.71 under full opt2). Short 0.5 ms launches read 2.707–2.716 at every grid (transient). 0.8 ms opt pulses with gaps 0.1–300 ms never trigger a drop; from induced 2.20 GHz, gaps ≤20 ms do not recover, 100 ms recovers to ~2.67 over ~47–99 ms, 300 ms returns ~2.70 by ~114–150 ms.
- **Streaming vs outer-rep reconciliation:** 2.04 GHz is the **streaming** state (each full-grid launch re-reads 21 MB operands > 24 MiB L2; `cudaDeviceProp.l2CacheSize` = **25,165,824 B** — the earlier 12 MB figure was wrong and is corrected by synth-layer-bench; the measured contrast stands; pre-warmed medians opt2 **2.040**, g2x4 **2.024**; cold-streaming opt2 2.085–2.116, g2x4 1.965–2.01; all settled 1.97–2.13). The clock-sweep 2.17–2.22 plateau is the **L2-resident outer-rep** state (wave working set 60 blocks × ~131 KB ≈ 7.9 MB << 24 MiB L2): outer-rep 2.220–2.250 vs streaming ~2.03–2.04 on same kernel/data/grid. Pre-warmed streaming steps 2.71→~2.03 at ~31 ms; cold streaming holds 2.055 for 155–233 ms.
- **Data density and occupancy are NOT the cause:** real ternary (0.333/0.333, OR 0.667) outer-rep 2.2196 vs rand32 (0.5/0.5) 2.2504 (Δ0.031 GHz); only degenerate entropy moves clock (all-ones 2.655, all-pos 2.624, zeros 2.700). Occupancy: opt2 12 warps/SM 2.2196–2.2348 vs g2x4 16 warps/SM 2.2503 (higher); streaming both ~2.02–2.04. PTX audit: 0 data-dependent branches (9 bra opt2, 7 bra g2x4, all config/counter) (clock-reconcile/RESULTS.md).
- **Refuted clock claims:** **"68 W throttle to 1.63 GHz"** — kernel is ~2.04 GHz; 1.63 GHz is only what 88.9 T implies at 100% issue. **E7 thermal recovery falsified** — cold/tight/idle 100–300–500 ms all span 0.773–0.776 ms, clock 2.053–2.055 GHz, cycles 1.58–1.59e6; event-ms inflation after idle (0.91–0.98; cold 2.78) is host→GPU dispatch outside the kernel (clock/RESULTS.md; charac/RESULTS.md).
- **Power/temperature/68 W are unreadable on this WSL2 box** — `nvidia-smi --query-gpu` segfaults 52/52 (rc=139), `nvmlInit` segfaults, `/sys/class/drm/card0` is faux. 68 W is the spec cap, not a measurement; exact policy thresholds remain unproven (**permanent caveat**).
- **Reporting convention:** quote cycles (clock-invariant) with the measured in-kernel clock state; keep cold 0.7102 ms event as headline with span 0.703 ms and warm-boost annotations; two latency views (cold and warm-boost); for tiny kernels use span/cycles, not event (WSL floor 6–13 µs); verify state by measured clock, not process/order (one nominally cold run measured 2.705 GHz after 2.5 s idle and was excluded).

## 6. Delivery surface

- **FFI — C ABI + Rust [measured]:** self-contained `libtritgemm.so` (static cudart, no libcudart dep) + zero-dependency `trit-gemm-sys` crate. Current kernel = opt2 (162 regs, 0 spills, 4 warps/blk, 3 blk/SM); ABI signatures unchanged; padding **M→64, N→64, K→256** (large path), **M→16/32, N→32, K→256** (small-M); K ≤ 2^30−1 enforced; handle not thread-safe; buffers caller-owned. Checks: old large **10/10** + Rust small **18/18** (28/28) + C probe **30/30**, all bit-exact vs int64 (incl. golden TRNPK001, odd tails, misalignment/invalid rejects); packer self-test 9/9. 4096³ **sync 0.7381 ms / queued 0.7058 ms** current (pre-integration 0.7383/0.7104); queued matches kernel-only 0.7102, sync adds ~28–30 µs. Host pack dominates per-call cost: **14.2–15.3 ms** at 4096³. Launch: 7.10 µs event-single / 18.39 µs wall-single, 8.29/8.69 µs queued; pinned mapped ping **1.54 µs** median (1.26–2.06); CUDA graph replay no material gain (ffi/RESULTS.md).
- **Small-M / decode [measured]:** additive `trit_gemm_small_*` API (same handle/stream/errors): M≤16 → `sm_1x4_pf_ro` (1×4, 1 warp/blk, **116 regs**, 0 spills); 17≤M≤32 → `sm_2x4_pf_ro` (2×4, **168 regs** in FFI, 166 in smalld); M>32 returns INVALID_ARGUMENT; large-M unchanged (no auto-dispatch). M≤16 event **10.2–12.2 µs** / M=17–32 10.2–12.3 µs (vs large path 20.3–21.5). Source kernel: **11.26 µs event / 5.01 µs span (10,276 cyc)**; now **B-bandwidth bound** (4.194 MB packed B at ~837 GB/s vs measured __ldg uint4 ceiling 818 GB/s; mma floor 2.40 µs, eff 0.48). Cold-weight DRAM decode win shrinks to ~1.1× (26 µs span / ~33 µs event); warm-boost span 3.93–3.98 µs (≈3.95); guarded M×N store worth ~14% cycles at M≤32; split-K slightly worse (smalld/RESULTS.md; ffi/RESULTS.md).
- **PCIe host↔device [measured]:** sustained one-way **pinned H2D 13.3–13.4 GB/s**, pinned D2H 13.1–13.2 GB/s; pageable H2D 12.3–12.9 GB/s at ≥1 MiB, pageable D2H 11–12 GB/s. Host-streaming the 4.194 MB packed-B decode layer costs **~0.32–0.37 ms/call** vs **5.01 µs span / 11.26 µs warm event** GPU-resident → **10–30× worse by event, 12–65× worse by span**; break-even only **~63–144 KiB warm / ~327–419 KiB cold** (asymptotic; the ~6 µs fixed transfer floor removes warm-span break-even). Pinned-mapped zero-copy read is no escape (~13 GB/s, PCIe-bound). 1.588-bit packing saves ~21% transfer (~66–67 µs on 4 MiB) but does not change the verdict (h2d-bench/RESULTS.md).
- **Hamming fused argmin [measured]:** unary lift verified 100% (CPU 2000/2000 queries × 3 dims, GPU 512/512 × 3 dims; 0 mismatches in 2,097,152 entries/dim); fused argmin **0.9656 ms cold** (8192×32768, k=256 padded, 110 useful bits) = 7.12e13 padded bits/s = 2.78e11 pair-dist/s, ~190× optimized C popcount baseline (183.2 ms), ~2000× Python; matmul-with-store 5.7088 ms is 1 GiB C write-bound at 188 GB/s ≈ 98% of 192 GB/s spec. Warm event 0.7598 ms (3.53e11 pairs/s). Lift cost scales with range (B=11 → 2.75× raw 4-bit; ~18× at MIDI B=127); ties ~50% require deterministic smallest-index tie-break (hamming/RESULTS.md; clock-aware-bench/RESULTS.md).
- **Warp/CTA/grid consensus [measured]:** intra-warp any/all 7.7 ns (20.8 cyc), full vote 18.5 ns (50.3 cyc), ternary majority 30.0 ns (81.5 cyc); CTA `__syncthreads_count` 30–56 ns (81–151 cyc), general reduction+broadcast 85–140 ns; warp handoff 22.2 ns/hop (named barrier); 20-block grid barrier 469 ns, grid consensus **0.90 µs** (2453 cyc). Light-load clock 2.7149–2.7150 GHz; under the 2.04 GHz matmul clock ns scale by 1.33×, cycles unchanged (consensus/RESULTS.md).
- **Persistent-warp mailbox [measured]:** bare ping **1.42 µs**, full command **~2.4 µs** (2.39 ACK; 3.02 µs incl. 32 B mapped payload popcount); 6–8× faster than launch for tiny commands; wins **1.90× at 13.1 µs** 4-warp work, ties (0.98×) at 44.2 µs, break-even **~44 µs**, ≤2% at 0.71 ms; 20-block naive polling loses 1.76× (38.2 vs 21.7 µs) to launch (persistent/RESULTS.md).
- **MicroVM verdict [design]:** not the default architecture; viable only for narrow small dependent chains. Launch is <1.2% of 0.71 ms; CUDA graph gives no single-kernel gain; a mega-kernel's register union/occupancy penalty attacks the winning path; the persistent mailbox alone is the useful control-plane piece (ffi/RESULTS.md; design/MICROVM.md; design/REVIEW.md).
- **AVX-512 CPU = oracle/validation only [measured]:** Ryzen AI 9 HX 370, 12 physical cores/24 SMT; all kernels bit-exact (0 mismatches). Hamming 8192×32768: 24.66 ms 12-thr (min 19.45) vs GPU 0.966 ms → ~25.5× median / 20.1× best rep / 57.9× vs 1 core. Ternary: 1024³ 1 thr 4.345 ms (247.1 G trit-MAC/s), 12 thr 1.218 ms (881.9 G), K=4096 12 thr **1.084 T** (min-derived 1.386 T) vs GPU 88.9 T → ~82× full-chip / ~347× per core. Z3 reg-resident 12-thr 2380/3131 G vs GPU 26,923/35,495 G (11×); update iters=64 2542/2914 G vs canonical GPU 22,795/28,436 G (9.0–9.8×; avx512 quotes older GPU rows 21,774/24,528 → 8.5×); N=2^24 streaming CPU ~0.56–0.57× of canonical GPU (not the 0.88–0.92× near-tie from stale rows); DRAM N=2^26 GPU ~3×. CPU wins only latency/small-state/no-copy (avx512/RESULTS.md; STATE.md).
- **CHEW essay claims (design/chew/CHEW.md + post-review updates):** **supported** — multiplier-free ternary, memory-wall framing (pack dominates; "orders of magnitude" is 1–1.5 decades); **qualified** — claim 1.3 "warp-level consensus at hardware clock speeds" (true intra-warp 7.7–30 ns; CTA 30–140 ns; grid 0.9 µs); **contradicted** — "ms latency" per tick, "zero host round-trips", "sub-microsecond launch/reflexes", "immune to jitter"; **mechanism corrected** — implementation is tensor-core b1 `and.popc`, not scalar add/sub or zero-skipping; 17:27 dead for matmul; b1 absent on sm_120/121; **untestable here** — holonomy/conservation/fluxvm/sheaf/CRDT/agent-preference claims.

## 6.1 Late additions (2026-12-29 evening) [measured unless marked]

- **Synthetic layer-mix budget (synth-layer-bench) — bounded, no real weights [design scope]:** synthetic random ternary weights/activations; layer = 7 ternary GEMMs (Q/K/V/O d×d, gate/up d×4d, down 4d×d; 16·d² MAC/token) + 6 fp16 non-matmul ops (2 RMSNorm, 2 residual, SwiGLU, softmax proxy) = 13 launches; pre-packed resident weights; d=2048/dff=8192 primary (+ d=4096 decode). Attention fp16 matmuls excluded; not production BitNet numbers. **Prefill d=2048 M=1024 cold:** layer **1.675 ms** (611k tok/s; 1.64 µs/token) — GEMM 0.850 ms (50.8%) · non-matmul 0.585 ms (35.0%) · launch/gap 0.239 ms (14.3%); warm 2.73 GHz **1.386 ms** (739k tok/s; only 1.21× faster — C stores + non-matmul memory-bound). **Prefill M=4096 cold:** layer **6.616 ms** (619k tok/s) — GEMM 3.434 ms (51.9%) · non-matmul 3.196 ms (48.3%) · gap ≈0; non-matmul share doubles as M×d buffers exceed L2 (warm 5.582 ms). **Decode d=2048 M=1 cold:** normal 13-launch stream **0.121 ms/layer** (8.26k tok/s; 75.4% dispatch gap, GEMM 18.5%, non-matmul 6.1%) vs **CUDA-graph replay 0.056 ms** (17.8k tok/s; warm 0.100 / 0.044 ms); graph M=1/8/16/32 = 0.056/0.063/0.062/0.083 ms → **M=16 258k tok/s** (3.9 µs/token) — decode is dispatch-bound at d=2048. **Decode d=4096 M=1 (67.1 MB weights > L2):** **0.469 ms cold / 0.405 ms warm** (2.13k/2.47k tok/s); **GEMM 88% (0.413 ms ≈ 162 GB/s DRAM)**, non-matmul 2.6%, gap 9.4%; graph no benefit (0.467 ms) → weight-DRAM-bound once weights exceed L2. **Mix penalty (E2 confirmed):** instruction-level 1:1 b1+fp16 9.186 clk/pair = **1.307× max mix win** (2:1 1.306×; cycles clock-invariant); stream-level concurrency serializes (0.989–1.021×) — no hidden 2× overlap, ≤~1.31× on a fused fraction. **Transfer/pack dominate per-call:** layer weights **16.78 MB (d=2048) / 67.11 MB (d=4096)**; pinned H2D **13.37–13.39 GB/s → 1.255 / 5.013 ms per layer** (1.588-bit 0.996 / 3.98 ms) ≥ entire prefill layer and 10–25× resident decode; host scalar pack **232 ms/layer (d=2048) / 1033 ms (d=4096)** (ffi-rate extrapolation 29.6 / 118.4 ms); per-call A pack 33.5 ms (M=1024) / 140.7 ms (M=4096). **L2 size finding:** `cudaDeviceProp.l2CacheSize` = **25,165,824 B = 24 MiB**, not 12 MB as earlier docs said; explains d=2048 weights (16.78 MB) L2-hot at decode vs d=4096 DRAM streaming. Clock-state labels updated to 24 MiB; measured streaming-vs-outer-rep contrast unchanged.
- **Shared-GPU tenancy, temporal spread, host load (tenancy-bench):** **controlled cross-process co-tenancy ≈ 2.05× victim cost (time-slicing, not SM partitioning [inference]):** victim opt2 4096³ warm-boost (solo cycles 1.446–1.448e6, span 0.533 ms, 2.71 GHz) with a background full-grid pure-mma CUDA process at **20 SMs or 4 SMs** → **cycles ×2.05, span ×2.05**, clock stays ~2.71 GHz; event ×2.39–2.57. **With a sustained heavy opt2-like co-tenant, clock also drops:** victim launched 400 ms into 40 opt2 chunks → clock **2.706 → 2.309 GHz (×0.854)**, cycles **×1.945**, span ×2.282, event ×2.795 → cycles are NOT invariant under contention (only under pure clock-state change with no contention). **Same-context stream concurrency is asymmetric/order-sensitive:** mma probe first + opt2 on second stream → probe +0.35%, opt2 **cycles ×3.64 / span ×3.62** (effectively starved; 0.15% overlap); ALU probe first + opt2 → mutual slowdown but real overlap, combined completion **1.28× shorter** than serial; two opt2 streams **serialize** (1.1% overlap; −2.6% combined rate). **Temporal spread under flock discipline is tiny on kernel metrics:** 10 fresh processes over ~2 min — warm cycles CV **0.09%**, span CV 0.30%, clock CV 0.26%, event CV **1.38%**; cold cycles CV 0.09%, span 0.14%, clock 0.03%, event 0.87%. **Host 24-thread CPU load hits dispatch/event only:** dispatch median 0.0148 → **0.1172 ms (×7.9, max 4.13 ms, 53/90 > 0.10 ms)**, event median +18.8%, while cycles −0.02%, span +0.2%, clock −0.25%. **Verdict:** flock is sufficient for cooperating sibling workers' GPU tenancy (residual kernel spread ≤0.3% CV) but not host CPU contention or non-cooperating GPU users; **report cycles + measured clock + span** as primary, event separately with median+range, and note concurrent GPU contexts / host CPU load.
- **Persistent dispatcher microVM prototype (persistent-dispatch):** 128-block resident grid (1 warp/block) + one mapped-memory poller block + device-memory epoch broadcast + last-block atomic completion/ack + host ring queue executing the real `sm_1x4_pf_ro` / `sm_2x4_pf_ro` small-M ternary GEMM (M=1..32, N=K=4096): **command→ack 9.18–10.40 µs warm / 11.20–12.97 µs cold** vs direct launch+sync **21.95–41.40 µs warm** (FFI small-M 21.77–40.24 µs) → **2.14–3.98× vs launch wall (2.29–3.98× vs FFI wall), 1.01–1.46× vs launch event**; queued ring (64 commands) **7.53 µs/cmd warm / 9.46 µs cold** (**132.9k cmds/s** warm; **1.56×** queued launches warm). One designated poller is essential: **all-block mapped polling 265–278 µs/ping (~58× slower)**; bare 1-block ping 1.43 µs warm. **16/16 output slots bit-exact** vs CPU int64; persistent **124/174 regs**, 0 spills (launch 120/174); per-M device cycles invariant cold/warm; clean shutdown + watchdog. **Verdict:** persistent control pays strongly at small-M decode scale (work ~5–12 µs < launch overhead); full layer decode in synth-layer-bench is launch-bound, so this is the relevant architecture for small-M service / dependent chains; not a default for large-M.
- **Attention extension (synth-attn-bench):** in flight / not in this snapshot — directory has build + raw results.json only, no RESULTS.md landed; no numbers claimed here.

## 7. Killed / refuted (one line each)

- **Throttle to 1.63 GHz at 68 W** — kernel clock ~2.04 GHz; 1.63 was a 100%-issue assumption (clock/RESULTS.md; EXPERIMENTS.md E1).
- **E7 thermal/boost recovery on 0.1–0.5 s** — cold/tight/idle spans 0.773–0.776 ms, clocks 2.053–2.055 GHz, cycles 1.58–1.59e6 identical (charac/RESULTS.md; EXPERIMENTS.md E7).
- **3-pass neutral** — true only on naive loader (2.230 vs 2.222 ms); fixed loader: 3-pass 0.773 vs best 4-pass 0.986 ms (kernels/RESULTS-OPT.md; STATE.md).
- **INT4 direct as competitor** — best tiled 1.385–1.392 ms = 49.4–49.6 T, 1.80× slower than optimized b1; ceiling 79.3 T ties 4-pass; portable fallback only (kernels/RESULTS-INT4.md).
- **17:27 packing for matmul** — kernel is issue/clock-bound; LUT decode adds ALU; alive only for PCIe/storage/CPU/INT4 transfer (design/REVIEW.md; h2d-bench/RESULTS.md).
- **cp.async + smem pipeline** — best smem 0.921 ms vs global 0.773 ms; deeper stages ~1% gain; extra barriers/smem traffic lose; final kernel has 0 barriers/0 smem (kernels/RESULTS-OPT.md).
- **Precomputed NZ planes** — +20% cycles at 16 warps (1,784k vs 1,490k; +50% global bytes > 16 ORs ~18k = 1.1%) (opt2/RESULTS.md).
- **`prefetch.global.L1`** — +13% cycles (1,644k/1,660k); at 16 warps spills collapse (2.05–3.02e6 cycles) (opt2/RESULTS.md).
- **E5 early-exit top-1 argmax** — DEAD as GPU optimization: **0% early certification** on random, sparse, BitNet, clustered and low-rank data (median block 16/16, work saved 0.000); L1 bound O(K−bB) vs O(√K) gaps; only planted distinct-prototype data certifies (100% rows, median fraction 0.688–0.938, 8–21% precomp / 6.5–25% free-A-nnz saving); top-k 0% early (e5-early-exit/RESULTS.md).
- **Mega-kernel microVM as default** — launch <1.2% of 0.71 ms; register union/occupancy penalty; only narrow small dependent chains justify persistent control (ffi/RESULTS.md; design/MICROVM.md).
- **FP8 for throughput on sm_89** — ceiling 19.8 T, 5.3× below 3-pass b1; FP32-acc halves rate (STATE.md; design/REVIEW.md).
- **External-model claims** — 2.5-term cross-K identity, sparse 2-term collapse, GF(3) rank 1/2, mma.sp 2:4 fits ternary, circular "closed lift", "128 µs = 0.006% arithmetic" (actually 5.8%), 4-warp occupancy arithmetic: tested false/absent (STATE.md; design/REVIEW.md; ideation_*.py).
- **Data density / occupancy as clock explanation** — 1/3 vs 1/2 density Δ0.031 GHz; 16 vs 12 warps/SM is slightly higher; only degenerate entropy moves clock; 0 data-dependent PTX branches (clock-reconcile/RESULTS.md).
- **Swizzle/ldmatrix for b1** — fragment-ordered planes are bank-conflict-free by construction; ldmatrix is b16-only and cannot transpose bitplanes (kernels/RESULTS-OPT.md).
- **Per-block `%globaltimer` short-span clock estimates** — tick 1024 ns; ~32% of short-spin blocks read a stale entry timer; use per-SM whole-kernel spans (clock/RESULTS.md).

## 8. Open questions & honest blockers

- **End-to-end model integration (q4) — bounded synthetic measured (synth-layer-bench):** prefill layer 1.675 ms (M=1024) / 6.616 ms (M=4096) with GEMM ~51%, non-matmul 35–48%; decode d=2048 M=1 0.121 ms normal / 0.056 ms CUDA-graph (dispatch-bound); d=4096 0.469 ms cold (GEMM 88% DRAM, 162 GB/s); E2 mix ceiling confirmed 1.307×; pack/transfer dominate per-call. **No real BitNet weights locally; attention fp16 matmuls are being added in synth-attn-bench (in flight / not in this snapshot); no production BitNet throughput claim** (STATE q4; design/REVIEW-2.md; pipes/RESULTS.md).
- **Circular W1 on GPU:** min-over-cuts verified 400/400 on CPU; GPU cost of ≤n lifts **untested** (EXPERIMENTS.md E6; STATE.md).
- **Shared-GPU tenancy (q7) — measured (tenancy-bench):** controlled cross-process co-tenancy ≈ 2.05× victim cycles/span (time-slicing; 20 or 4 SMs); heavy sustained co-tenant drops clock 2.706→2.309 GHz (×0.854) with cycles ×1.945; same-context streams asymmetric (mma-first starves opt2 ×3.64; ALU-first 1.28× combined win; opt2+opt2 serialize); temporal spread under flock cycles CV 0.09%, span 0.30%, clock 0.26%, event 1.38%; host 24-thread CPU load dispatch ×7.9 (0.0148→0.1172 ms), event +18.8%, cycles unchanged. **flock suffices for cooperating sibling GPU work (≤0.3% kernel CV), not host CPU contention or non-cooperating users; report cycles + measured clock + span** (tenancy-bench/RESULTS.md). Power/temperature still unreadable — **permanent caveat**.
- **Persistent dispatch microVM:** prototype pays at decode scale — small-M GEMM command→ack **9.18–10.40 µs warm / 11.20–12.97 µs cold** vs launch 21.95–41.40 µs warm (2.14–3.98× wall; 1.01–1.46× event); queued ring 7.53 µs/cmd warm (132.9k cmds/s); all-block polling 265–278 µs/ping (~58× slower); 16/16 bit-exact. Relevant for small-M service / dependent chains; not a default for large-M (persistent-dispatch/RESULTS.md).
- **H2D decode streaming not competitive:** host-streamed 4.194 MB weights ~0.32–0.37 ms/call vs 5.01 µs span / 11.26 µs warm event; use GPU-resident weights; if VRAM is short, pinned-host cache + prefetch pipeline only hides latency, remains transfer-bound; 1.588-bit packing does not close the gap (h2d-bench/RESULTS.md).
- **FFI / small-M limits:** ABI exposes no kernel cycles/span (event/wall only; FFI wall includes ~50–70 µs host sync); cold-L2 decode not re-run through ABI; M≥33 stays on unguarded 64-row path (smalld guarded variant 1.2–1.3× better at M=64..128, out of scope); small-M and large-M packed buffers are not interchangeable; per-call B repack costs ~6.9 ms (ffi/RESULTS.md).
- **WSL µs-scale event floor 6–13 µs** (empty-kernel event-single 7.10 µs; first-launch dispatch 2–5 ms); µs event headlines carry this floor caveat; span/cycles are the stable primaries (clock-aware-bench/RESULTS.md; design/REVIEW-2.md).

## 9. Evidence index, reproduce, README/HANDOFF

| claim | primary file(s) |
|---|---|
| opt2 0.7102 ms / 1,433,832 cyc / 87.8% / 162 regs / 238 checks | opt2/RESULTS.md |
| g2x4 0.773 ms / 88.9 T / 118 regs / all optimized variants | kernels/RESULTS-OPT.md |
| INT4 direct baseline / 1.80× slower / ceiling 79.3 | kernels/RESULTS-INT4.md |
| ceiling ladder / E2 sharing / E3 latency / E10 warps | probes/mma_peak3.cu; pipes/RESULTS.md |
| cold/warm/sustained table, Hamming/FFI/small-M/empty | clock-aware-bench/RESULTS.md |
| clock drop mechanism, staircase, duty, H1–H4 | clock-sweep/RESULTS.md |
| streaming vs outer-rep; density/occupancy controls | clock-reconcile/RESULTS.md |
| kernel ~2.04 GHz, 1.63 refuted, telemetry unreadable | clock/RESULTS.md |
| FFI API/checks/padding/queued 0.7058; small-M integration | ffi/RESULTS.md |
| small-M kernel 11.26 µs event / 5.01 µs span / B-bound | smalld/RESULTS.md |
| PCIe 13.3–13.4 GB/s; decode break-even ≤144 KiB | h2d-bench/RESULTS.md |
| synthetic layer budget (prefill/decode splits, graph decode, pack/transfer, 24 MiB L2) | synth-layer-bench/RESULTS.md |
| shared-GPU tenancy (co-tenancy ×2, clock drop, streams, temporal CV, host CPU) | tenancy-bench/RESULTS.md |
| persistent dispatcher microVM (9.18–10.40 µs cmd→ack; 7.53 µs/cmd queued) | persistent-dispatch/RESULTS.md |
| Hamming lift/fused argmin 0.9656 ms / ~190× C | hamming/RESULTS.md; avx512/RESULTS.md |
| Z3 LOP3 add 4 / mul 3; ~98% peak; streaming/update | z3bits/RESULTS.md; z3bits/circuits.md |
| consensus latencies (7.7–30 ns / 30–140 ns / 0.9 µs) | consensus/RESULTS.md |
| mailbox 1.42 µs ping / ~2.4 µs command / ~44 µs break-even | persistent/RESULTS.md |
| E5 dead (0% early certification) | e5-early-exit/RESULTS.md |
| essay claim audit and qualification | design/chew/CHEW.md |
| audit of canonical numbers + R1–R6 | design/REVIEW-2.md; design/REVIEW.md |
| canonical one-page state / verdicts / open questions | STATE.md |

**Reproduce (GPU timing only under the lock; ≤20 s/hold):**

```bash
cd /home/proart/projects/tripartite-lfm/.research-cache/z3-sm89
flock .gpu.lock -c 'timeout 19s <cmd>'            # wrap every timing run
# compiler: /usr/local/cuda/bin/nvcc -O3 -arch=sm_89 -std=c++17 -Xptxas -v
cd opt2 && ./build_opt2.sh && ./run_opt2.sh check && ./run_opt2.sh bench -r 12
cd ffi && ./build.sh && ./run_checks.sh && ./run_bench.sh
cd smalld && ./build_smalld.sh && ./run_smalld.sh check && ./run_smalld.sh bench
cd clock-aware-bench && ./run_all.sh               # master clock-state table
cd h2d-bench && ./run_all.sh                       # PCIe curves
cd hamming && ./build_run.sh --bench
cd z3bits && python3 synth.py && ./build.sh && ./run.sh
cd avx512 && ./build_run.sh                        # CPU oracle, no GPU needed
cd consensus && ./build.sh && LOG=$PWD/run_rep1.log ./run.sh
cd persistent && ./build.sh && LOG=$PWD/run_rep1.log ./run.sh
```

**README/HANDOFF:** `README.md` is the tree index (note: its h2d-bench row still says "running, no
RESULTS.md yet", stale — h2d-bench/RESULTS.md exists and is summarized in STATE.md). There is **no HANDOFF file** in z3-sm89/; handoff state lives in `STATE.md` (canonical) and `METHODS.md` (process, tools, gotchas, open queue). `STATE.md` remains the single source of truth.
