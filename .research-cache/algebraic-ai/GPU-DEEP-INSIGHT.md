# GPU DEEP INSIGHT — what the RTX cards are really doing, and how we exploit it

2026-12-30 17:5x, root qwen4-max. Grounded in OUR measured P0.3 (delta-slot-cross-hw,
100,085/100,085 CPU<->GPU bit-identical receipts on RTX 4050 sm_89) + P0.1 bitplane +
fresh 2026 literature. GPU currently UNAVAILABLE (WSL2 bridge dxgk create_process -75);
experiment below is prepared to fire on recovery.

## 1. The deep principle (the thing the cards are telling us)

A tensor core is NOT a generic FLOPS engine. It is a fixed datapath whose ACCUMULATION
microarchitecture — accumulation order, accumulator width, rounding — is
IMPLEMENTATION-DEFINED and differs across GPU architectures. Two consequences, both measured
in the wild this month:

- **Integer MMA is the deterministic island.** Our P0.3 ternary {-1,0,+1} -> two bitplanes ->
  INT8 `mma.m16n8k16` with an s32 accumulator is bit-exact and cross-hardware reproducible
  (100,085/100,085, clock-invariant). WHY: integer accumulation is exact — no rounding, so order
  and width don't change the result (until the s32 wrap boundary we measured at K~133,144).
  Our verification-first identity receipts are POSSIBLE precisely because we chose integer /
  fixed-point operands. [measured P0.3]

- **Float/MX MMA breaks reproducibility.** arXiv 2612.26952 "Not All Dot Products Are Equal"
  (Dec 2026): the SAME LLM in the SAME MX format gives DIFFERENT inference scores on Hopper vs
  Blackwell, and the MMA accumulation microarchitecture ALONE (left implementation-defined by
  the OCP MX spec) is the SOLE source. Emulating one arch's MMA on another's hardware reproduces
  bit-exact log-probs. So low-precision float inference is NOT reproducible across platforms
  unless you pin the MMA microarchitecture. [verified-by-fetch abstract]

SYNTHESIS: the recent low-precision speedup wave is secretly about RECLAIMING control of
accumulation by decomposing float into integer limbs on the tensor cores:
- ZenMargin (2611.39144): TWO-LIMB FP4 attention — exactly our P0.3 two-limb add.cc/addc kernel.
- BiTonic (2612.13790): NVFP4 KV cache run on FP8 tensor cores (our nvfp4-codec format).
- APT-LLM (2508.19087): arbitrary-precision tensor-core computing.
- MMA design-space paper (2612.26952): the accumulation microarchitecture is the hidden variable.
All four are rediscovering that to get precision/determinism you must control the LIMB
DECOMPOSITION and ACCUMULATION — which is what our integer two-limb kernel does explicitly and
verifiably. We are not behind this wave; our verification-first integer substrate is the
principled version of what they are groping toward.

## 2. The leverage is the FORMULATION, not the FLOPS (P0.3 K-bound, generalized)

P0.3 measured: the K-bound (where the s32 accumulator wraps) is a property of the FORMULATION
(tile count x per-tile magnitude), not the hardware. The MMA design-space paper generalizes:
the mapping of your arithmetic onto the MMA datapath (limb split, K-tiling to m16n8k16,
accumulator width, sign correction) determines both the SPEED and the REPRODUCIBILITY. Raw
tensor-core TOPS is marketing; the realized speedup lives in the mapping.

For our bitplane ternary matvec: dot = popcount(pos&x) - popcount(neg&x) = a DIFFERENCE of two
unsigned INT8 accumulations. On the 4050's 4th-gen tensor cores this maps to INT8 MMA, but the
speedup depends on K-alignment to the tile, the accumulator overflow bound, and the sign
correction (the ORDER lemma P0.3 proved). P0.1 got 1.6-2.1x on CPU SWAR; the GPU MMA throughput
was NEVER measured (te-review flagged it). That gap is the experiment.

## 3. The 4050 specifically (sm_89 Ada, AD107)

RTX 4050 Laptop: 2560 CUDA cores, 80 tensor cores (4th gen), 6 GB GDDR6, 96-bit bus, ~192 GB/s
bandwidth. It is a BANDWIDTH-LIMITED part for most LLM workloads (the Silicon Showdown paper
2605.00519 and the FLUNG 5090 blog both show consumer cards are memory-bound, not compute-bound).
The deep question for us: is the bitplane ternary matvec compute-bound (tensor cores idle,
formulation wins) or bandwidth-bound (feeding the cores is the ceiling)? The 4050's modest
bandwidth means the MMA formulation that MINIMIZES bytes moved per useful op wins — which favors
our compact bitplane representation (2 bits/trit packed) over float. [inferred from architecture]

Concrete recent consumer speedups (FLUNG 8B on RTX 5090, 72->695 tok/s = 9.6x, njannasch.dev):
precompute/fold 2.62B adaLN weights into 48 MB, fused Triton kernels, NVFP4. The transferable
lessons: (a) precompute/fold weights to cut bytes moved, (b) fuse kernels to cut memory
round-trips, (c) low-precision formats to cut bandwidth. All three are bandwidth plays, confirming
the consumer-card ceiling is memory, and our compact integer representation is the right lever.

## 4. PREPARED EXPERIMENT (fires when the 4050 bridge recovers)

GPU blocker: WSL2 dxgk dxgvmb_send_create_process failed -75 (host bridge down). Recovery is
HOST-SIDE: `wsl --shutdown` from Windows PowerShell then reopen, or reset the NVIDIA driver on
Windows. nvcc 13.1.115 present at /usr/local/cuda/bin/nvcc; /dev/dxg exists; libcuda at
/usr/lib/wsl/lib. Once cuInit returns 0 and cuDeviceGetCount>=1:

- E1 THROUGHPUT: INT8-MMA bitplane ternary matvec vs CPU SWAR vs naive, K in {32,64,256,1024,
  4096,16384}, fixed seeds, release. Measure GOPS + ns/op; find the K where MMA overtakes SWAR
  (the GPU amortization crossover, analog of P0.2's CPU g=2 crossover). Pre-registered kill:
  if MMA never beats SWAR at any K<=16384 on the 4050, the GPU-MMA claim for this card DIES
  (honest negative — bandwidth ceiling too low).
- E2 ROOFLINE: measure achievable bandwidth (STREAM-like triad) vs INT8 MMA peak; place the
  matvec on the roofline. Determines compute-bound vs bandwidth-bound. [the deep question]
- E3 MMA-DESIGN-SPACE SWEEP: 3 formulations (two-limb add.cc/addc; byte-sliced mma s32; a
  K-retiled variant), measure throughput AND assert bit-identity for ALL (the integer-determinism
  thesis: every integer formulation must give the SAME receipt). A divergence = a bug, not a
  feature (contrast with float MMA where divergence is expected).
- E4 FLOAT-vs-INTEGER DETERMINISM CONTRAST: repeat a float MMA accumulation across clock states
  (P0.3 showed clocks move 8101->7001 MHz) vs integer; show integer receipts invariant, probe
  whether float accumulation drifts (validating 2612.26952 on our box). Honest: sm_89 float MMA
  may still be deterministic within one card; the cross-arch claim needs two cards (we have one).

Deliverable: breakthroughs/rnd/gpu-mma-roofline/ RESULTS.md with the roofline plot data, the
crossover K, the design-space throughput table, and the determinism contrast. Labels
[measured]/[design]/[unverified]. The M33 leg stays thor-agent's (HANDOFF-THOR).

## 5. Why this matters for the program

The verification-receipt standard (IDEATION-FUTURE A) and the determinism-certification service
(F) rest on a physical fact we now understand deeply: INTEGER tensor-core MMA is reproducible
across hardware because integer accumulation is exact; FLOAT MMA is not because accumulation is
implementation-defined. Our receipts are trustworthy BECAUSE they ride the integer island. The
service should certify integer/fixed-point kernels and REFUSE float kernels it cannot make
deterministic — exactly the honest-regime discipline the whole fleet practices. The 4050
experiment turns this from inference into measurement.

## Sources (fetched 2026-12-30)
- arXiv 2612.26952 "Not All Dot Products Are Equal" (MMA accumulation microarchitecture).
- arXiv 2611.39144 ZenMargin (two-limb FP4); 2612.13790 BiTonic (NVFP4 on FP8); 2508.19087 APT-LLM.
- arXiv 2612.19167 Dissecting Blackwell TMEM; 2605.00519 Silicon Showdown (consumer inference).
- njannasch.dev FLUNG 8B RTX 5090 72->695 tok/s (precompute/fuse/NVFP4).
- NVIDIA Ada GPU Architecture whitepaper (sm_89).
- OUR breakthroughs/rnd/delta-slot-cross-hw/RESULTS-P03.md + bitplane-ternary/RESULTS.md.
