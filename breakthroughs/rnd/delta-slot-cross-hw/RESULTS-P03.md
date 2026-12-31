# RESULTS — delta-slot-cross-hw v0.1.0 (spike P0.3)

Date: 2026-12-30 AKST. Lane: algebraic-AI program, spike **P0.3**
(`.research-cache/algebraic-ai/PROGRAM-QWEN.md` section 5). Scope lived
entirely under `breakthroughs/rnd/delta-slot-cross-hw/`; `publish = false`;
no git remotes; no `/tmp` usage (scratch is under this directory only).

Machine: **AMD Ryzen AI 9 HX 370**, WSL2, `rustc 1.99.1`, MSRV toolchain
`1.70.0`, `nvcc` **13.1.115** (CUDA toolkit at `/usr/local/cuda`),
CUDA **UMD 13.5**, driver **621.47**.
GPU: **NVIDIA GeForce RTX 4050 Laptop GPU, 6141 MiB, sm_89** (Ada Lovelace).

Reference: `ternary-engine-q32` 0.1.0 from crates.io (dev-dependency only,
consumed by version, never by path), sha256
`81ace589bce57af06686f1f50e36e07b267a3c55d19a3f306b0190f1025944ac`.

Evidence labels follow `docs/VERIFY.md`: `[proved]` / `[measured]` /
`[design]` / `[inferred]`.

---

## 1. Verdict table (the short answer)

| leg | what was asked | measured | verdict |
|---|---|---|---|
| **bit-identity** | `cpu_receipt == gpu_receipt` byte for byte, published goldens + 10^5 random trit vectors (widths 32/64/256/1024) + K-boundary adversarial cases | **100,085 / 100,085** receipts byte-identical, **0 failures**, for **both** GPU kernels (two-limb `add.cc/addc` AND byte-sliced INT8 `mma.m16n8k16`). The published golden reproduces byte-for-byte (48-byte slot) and its digest reproduces exactly (`da03cefe48c8a8ec22b27d60cccdee1a`) | **HOLDS** [measured] |
| **runtime determinism** | repeat each GPU batch N=100: all receipts identical? | **100/100** repeats of a 32-vector batch produced identical receipts; no divergence in 3,200 GPU receipt evaluations | **HOLDS** [measured] |
| **clock invariance** | record nvidia-smi clocks before/after | SM clock **2055 MHz before AND after** (unchanged), memory clock 7001 MHz both times, P3 both times, temp 54.9 -> 59.8 C, power 10.43 -> 10.87 W, utilisation 0% -> 5%. The state that *did* change (temperature, power, utilisation) did not change a single receipt. An earlier run of the same suite showed the memory clock moving 8101 -> 7001 MHz with the same result | **HOLDS** [measured] |
| **K-boundary behaviour** | adversarial K at 133,144-1 and +1; keep K under the bound and assert at runtime | **No mismatch at any K**: K = 133,136 / 133,143 / 133,144 / 133,145 / 133,152 all byte-identical, for both kernels, for 4 seeds each (20 cases). The mma s32 accumulator's wrap boundary was **measured** on this box: it wraps between 8,321 tiles (K=133,136, accumulator `0x7FFDF810`, positive) and 8,322 tiles (K=133,152, `0x8001E820`, negative) — the analytic 127^2*K <= 2^31-1 bound K <= 133,144 lies inside that bracket. The runtime assert **refuses** above the certified bound (exit code 3, logged) | **HOLDS**; the audit's K number is a property of the *formulation*, not the hardware [measured] |
| **cross-hardware scope** | which link of the claim is now tested | **x86-64 CPU <-> RTX 4050 (sm_89)**: MEASURED. **Cortex-M33 <-> RTX 4050**: still **UNTESTED** (the published crate has never executed on the STM32U585; the ARMv8-M ADDS/ADC carry is *modelled* by the two-limb arithmetic, not executed) | **partial**: one link of two closed |

---

## 2. Asked vs measured

| # | Asked | Measured | Status |
|---|---|---|---|
| 1 | A minimal CUDA-side trit matvec computing the SAME Q32.32 accumulate as the CPU scalar/bitplane path, reduced per output-batch into a 48-byte DELTA_SLOT | Two integer-only kernels, both reducing to the same 48-byte slot: (1) two-limb Q32.32 with PTX `add.cc`/`addc`/`sub.cc`/`subc` (the published carry sequence, instruction for instruction), (2) the design-doc byte-sliced INT8 Tensor-Core path via `mma.sync.m16n8k16` (`wmma` API). Both build the 48-byte DELTA_SLOT **on the GPU** and compute the FNV-1a128 receipt **on the GPU** | done |
| 2 | Integer-only: no float ops | No float/half/double anywhere in `cuda/delta_gpu.cu`; every value is u32/u64/i32/i64. The receipts are byte-identical, which a float path could not be | done |
| 3 | No atomics in the reduction order; fixed-order reduction; document the order; say so in code | Zero atomics in the file. The order is documented in the kernel header, in the README and in `RESULTS` section 3: lane `l` owns words `l, l+32, ...`; trits in ascending index; 5-step XOR butterfly over the 32 lanes; FNV chain by one thread. The code comment states *why* atomics would break it (order becomes scheduling-dependent; the fleet measured float atomicAdd 100/100 nondeterministic) | done |
| 4 | THE GATE: `cpu_receipt == gpu_receipt` byte-for-byte over published goldens + 10^5 random trit vectors (widths 32/64/256/1024) + K-boundary adversarial cases; report PASS/FAIL; any mismatch = the artifact, with the counterexample and which limb/step | **PASS 100,085 / FAIL 0** for kernel 1 and **PASS 100,085 / FAIL 0** for kernel 2. Golden: 48-byte slot IDENTICAL to `goldens/delta_slot_48_ternary.bin`; digest IDENTICAL to the published `da03cefe48c8a8ec22b27d60cccdee1a`. Random: 100,000 (25,000 per width). K-boundary: 20. Extra: 64 vectors with `t != 0` (the chirp step). **No mismatch. The kill did not fire.** | done |
| 5 | DETERMINISM-RUNTIME: repeat each GPU batch N=100; all receipts identical; record nvidia-smi clocks before/after | **100/100 repeats identical** (32 vectors x 100 repeats = 3,200 receipts, all equal). Clocks: `logs/clocks-before.log`, `logs/clocks-after.log`. z3-sm89 flock discipline applied: every GPU run holds an exclusive `flock` on `scratch/.gpu.lock` so no co-tenant perturbs the clock state | done |
| 6 | K-bound: mma INT8 overflow at K <= 133,144 without `.satfinite`; keep K under the bound and ASSERT it at runtime | Bound **asserted at runtime in two places**: the host refuses to launch above it (`exit code 3`, message logged in `logs/kbound-assert.log`) and the kernel carries an in-kernel guard. Certified bounds: limb `K <= 2^31` (i64-oracle validity), wmma `K <= 16,777,215` (`|w| <= 1`, `|b| <= 128` -> 128*K <= 2^31-1), probe `K <= 133,152` (the s8 x s8 formulation, tile granularity 16) | done |
| 7 | If the CUDA path is impossible: pivot to a documented negative and state EXACTLY which link remains untested | **Not applicable — the CUDA path worked.** The toolchain was present (`/usr/local/cuda/bin/nvcc` 13.1.115); the z3-sm89 "no nvcc" note was a **PATH artifact**, not a missing toolchain. No ctypes/PTX-by-hand path and no emulation pivot were needed | done (path taken: CUDA toolchain) |
| 8 | House gates: no_std not required for the harness (bin), core math zero-dep, clippy/fmt/test on the CPU-side lib, RESULTS asked-vs-measured, receipts table, clocks evidence | All green, section 5. Core lib is `#![no_std]` + `#![forbid(unsafe_code)]` + **zero runtime dependencies**; the harness bin is std. `cargo tree`: one dev-dependency only (`ternary-engine-q32 v0.1.0`). `publish = false` | done |
| 9 | 8 findings | Section 6 | done |
| 10 | Throughput / performance | **Not measured.** This is a correctness spike; the `wmma` kernel rebuilds its shared tiles every 16 trits and is deliberately not a fast kernel. No speed claim is made | deliberately out of scope |

---

## 3. The reduction order (as asked: documented, not assumed)

**CPU (library, `src/ternary.rs`)** — one thread, sequential: word 0's 16
trits, then word 1's, ...; within a word, ascending trit index; per trit
`x = (i + t) * chirp mod 2^32` and `acc.add_frac(x)` / `acc.sub_frac(x)`
(explicit 32-bit carry / borrow into the high limb).

**GPU kernel 1 (two-limb)** — one warp per vector; lane `l` owns the packed
words `w = l, l+32, l+64, ...`; within a word, ascending trit index; the same
`add.cc`/`addc` and `sub.cc`/`subc` carry sequence (both instructions in
one inline-asm block so the carry flag cannot be clobbered); then a 5-step
XOR butterfly `off = 1,2,4,8,16` folds the 32 lane partials into one 64-bit
value per chirp.

**GPU kernel 2 (byte-sliced mma)** — one block per job, 8 warps; warp `w`
owns (chirp = `w & 1`, byte-plane = `w >> 1`); each warp accumulates its
plane in an `mma`-s32 accumulator over 16-trit tiles; the sign correction
`U_j` is folded with a fixed-order `__shfl_down` reduction; the 8 planes
are reassembled into 64 bits by one thread with wrapping 64-bit arithmetic.

**Why the orders may differ**: the two-limb add/sub is exact **modulo 2^64**,
hence associative and commutative, hence the order cannot change a bit.
`[proved]` — see the ORDER lemma tests (section 5).

---

## 4. The receipts table

16-byte FNV-1a128 receipt over the 48-byte DELTA_SLOT. **All three columns
are computed independently**: the CPU receipt by the CPU library, the GPU
receipts by the CUDA kernels (which build the slot and hash it on the GPU).

```text
seed              k    t | cpu receipt                      gpu limb receipt                 gpu wmma receipt                 verdict
0x0000de03     1024    0 | da03cefe48c8a8ec22b27d60cccdee1a da03cefe48c8a8ec22b27d60cccdee1a da03cefe48c8a8ec22b27d60cccdee1a IDENTICAL
0x65c577c4       32    0 | 976a8a44925818c07ba580933b71f651 976a8a44925818c07ba580933b71f651 976a8a44925818c07ba580933b71f651 IDENTICAL
0x2354bfbd       64    0 | a907835f32ed18c1ce37f91479f6b1d0 a907835f32ed18c1ce37f91479f6b1d0 a907835f32ed18c1ce37f91479f6b1d0 IDENTICAL
0x5e7352d2      256    0 | 18381a1d7dbe262deaf6391f9b2efe27 18381a1d7dbe262deaf6391f9b2efe27 18381a1d7dbe262deaf6391f9b2efe27 IDENTICAL
0xdd97f502     1024    0 | 5fa758aa05fcfe1def25057179cca743 5fa758aa05fcfe1def25057179cca743 5fa758aa05fcfe1def25057179cca743 IDENTICAL
0x0000de03   133136    0 | ad2603eab1d4609b90144fa7353fc614 ad2603eab1d4609b90144fa7353fc614 ad2603eab1d4609b90144fa7353fc614 IDENTICAL
0x0000de03   133143    0 | af34b14f9f7d569066e85a6fcef7b794 af34b14f9f7d569066e85a6fcef7b794 af34b14f9f7d569066e85a6fcef7b794 IDENTICAL
0x0000de03   133144    0 | af34b14f9f7d569066e85a6fcef7b794 af34b14f9f7d569066e85a6fcef7b794 af34b14f9f7d569066e85a6fcef7b794 IDENTICAL
0x0000de03   133145    0 | af34b14f9f7d569066e85a6fcef7b794 af34b14f9f7d569066e85a6fcef7b794 af34b14f9f7d569066e85a6fcef7b794 IDENTICAL
0x0000de03   133152    0 | a86293b213e660159059a19b1d67cea5 a86293b213e660159059a19b1d67cea5 a86293b213e660159059a19b1d67cea5 IDENTICAL
```

The golden row (`0x0000de03`, K=1024, t=0) is the published
`golden/delta_slot_48_ternary.bin`; its receipt is the published digest
`da03cefe48c8a8ec22b27d60cccdee1a`.

Note that the K-boundary rows are **discriminating**: K=133,136 and K=133,152
have different receipts from K=133,143/144/145 (whose trits happen to be zero
in that tile for seed 0xDE03), so the suite really is exercising the K
boundary rather than degenerating.

Full suite log: `logs/suite.txt`.

---

## 5. Gates (2026-12-30)

```text
cargo clippy --all-targets -- -D warnings   -> clean            (logs/clippy.log)
cargo fmt --check                           -> clean            (logs/fmt-check.log)
cargo test                                  -> 15 passed, 0 failed   (logs/test-debug.log)
cargo test --release                        -> 15 passed, 0 failed   (logs/test-release.log)
cargo +1.70.0 test                          -> 15 passed, 0 failed   (logs/test-msrv-1.70.log)
#![no_std] + #![forbid(unsafe_code)]        -> yes (src/lib.rs); grep unsafe: none
cargo tree                                  -> delta-slot-cross-hw v0.1.0
                                                 [dev-dependencies]
                                                 +- ternary-engine-q32 v0.1.0   (zero runtime deps)
publish = false                             -> set
nvcc -arch=sm_89                           -> cuda/gpu_receipts       (logs/cuda-build.log)
```

Test breakdown: 11 parity (vs the published crate) + 4 property (ORDER lemma,
mod-2^64 lemma, exact-oracle agreement). No doctests remain (the slot layout
block is fenced as `text`).

CPU-side randomized checks: 100,000 `splitmix32` + 200,000 mod-2^64 oracle +
600 x 9 permutations (ORDER lemma) + 20,000 permutations across the 2^64
boundary + 2,000 exact-oracle agreements + 2,000 FNV payload comparisons +
8,000 `tile_word` words x 16 trits + 192 published-projection comparisons.

---

## 6. Eight findings

**F1. The CUDA toolchain was on this box the whole time.** The z3-sm89 note
recorded "no nvcc" and this spike was briefed to expect a ctypes-on-libcuda
pivot. The truth: `/usr/local/cuda/bin/nvcc` **13.1.115** is installed
(with `ptxas`, `cudafe++`, `fatbinary`) and its `bin/` is simply not on
`PATH`; `libcuda.so.1` is present for WSL2 and the driver reports CUDA UMD
13.5. **No pivot was needed** — the strongest path (real sm_89 SASS, a real
Tensor-Core mma, a real GPU) was available. The lesson for the fleet: a
"missing toolchain" claim must record `command -v` **and** the install
prefix, or it will propagate a false constraint into the next spike.

**F2. CPU <-> GPU bit-identity of the DELTA_SLOT receipt HOLDS here.**
100,085/100,085 receipts byte-identical for both kernels; the published
golden reproduced byte-for-byte and digest-for-digest. The audit's
"M33 <-> 4050 is UNTESTABLE-YET" is now **"the 4050 half is MEASURED"** — the
unmeasured half is the M33.

**F3. The FNV-1a128 prime multiply carries up to 315 out of a 64-bit half,
not 1 — and a "reasonable" reformulation fails silently on half the digest.**
The obvious two-64-bit-halves rewrite of the published limb algorithm
computes the **low 64 bits correctly and the high 64 bits wrong** (measured
delta `0x99` on the golden slot's digest: `45250bc5e9f2d7ea…` instead of
`da03cefe48c8a8ec…`), because the carry out of `lo * 0x13b` is up to
`0x13b`, not a single bit. A digest whose first half matches and whose
second half does not looks like a *different key*, not a bug. **Rule: both
devices must run the same ALGORITHM, not merely an equivalent-looking one.**
The GPU now uses the published 32-bit limb code verbatim.

**F4. The mma's k-granularity is 16, so a K limit must be enforced by
ZEROING the weight, not by truncating the tile.** The first byte-sliced
implementation consumed whole 16-wide tiles and therefore included trits
beyond K: it agreed with the CPU at every K that was a multiple of 16
(32/64/256/1024 — the whole "10^5 random vectors" suite) and **disagreed at
K=133,143**. A width-aligned-only test suite would have shipped this bug.
The adversarial K cases earned their keep; they are the only reason the bug
was caught.

**F5. The audit's K=133,144 is a property of the FORMULATION, not of the
hardware — and with the sign fix it moves 25x.** The number comes from
assuming both operands are full-magnitude signed bytes (`127*127 = 16,129`
per element). Measured on this box's sm_89 mma accumulator (mode 3): the
accumulator stays positive at 8,321 tiles (K=133,136, `0x7FFDF810`) and
wraps at 8,322 tiles (K=133,152, `0x8001E820`) — the analytic boundary
K <= 133,144 lies inside that 16-element bracket, so the audit's arithmetic
is **confirmed**. But our real kernel's weight operand has magnitude <= 1,
so the product is bounded by 128, not by 16,129, and the bound is
**K <= 16,777,215**. *"Keep K under the bound"* is only meaningful once the
bound's *formulation* is named; the bound is asserted at runtime in two
places and refuses above it (exit code 3).

**F6. The ORDER lemma is the whole reason the cross-hardware claim can work,
and it is a property of the arithmetic rather than of luck.** The two-limb
add/sub is exact modulo 2^64 (200,000 randomized checks against a wrapping
`u64` oracle), hence associative and commutative: 600 cases x 9 accumulation
orders give identical 64 bits, and 20,000 permutations that cross the 2^64
boundary still agree. So the CPU's sequential walk and the GPU's 32-lane
partitioned butterfly produce the same bits by construction. The design
document's "no reductions reordered" instinct is right but **unnecessary**;
what is actually required is that every stage is integer and every tie-break
is explicit. (Note this is the *opposite* of the float case, where the same
reordering changed 23 hashes over 100 permutations.)

**F7. Runtime determinism survives a changing clock state: 100/100 repeats
identical, with the SM clock pinned at 2055 MHz.** Before: P3, SM
**2055 MHz**, mem 7001 MHz, 54.9 C, 10.43 W, 0% util. After: P3, SM
**2055 MHz**, mem 7001 MHz, 59.8 C, 10.87 W, 5% util. The temperature, the
power draw and the utilisation changed; **not one receipt changed**. An
earlier run of the same suite had the memory clock move 8101 -> 7001 MHz
with the same outcome. The z3-sm89 flock discipline was applied (exclusive
`flock` on `scratch/.gpu.lock` around every GPU run) so the box was
uncontended, and the audit's warning that `clock64` is not cross-SM is
respected: **no clock value enters any output**.

**F8. The receipt is a fingerprint, not a proof — and the bit-identity result
inherits exactly that limit.** 100,085/100,085 agreement says the two devices
produced the same bytes. It says nothing about whether those bytes are the
*right* bytes: a deterministic engine that computes the wrong thing
deterministically still produces a stable receipt. FNV-1a128 is a 128-bit
multiply-xor chain: non-cryptographic, trivially collidable, and a
*reproducibility receipt*, not a MAC and not a proof. The claim this spike
supports is therefore scoped: **"x86-64 and sm_89 reproduce the same receipt
for the same integer pipeline"** — two devices, not three. The M33 (the
published crate has never executed on the STM32U585) remains **untested**,
and the ARMv8-M ADDS/ADC carry is *modelled* by the two-limb arithmetic here,
not executed on silicon.

---

## 7. What remains open

1. **The Cortex-M33 leg.** Untested and untestable on this box (no board,
   no qemu). Closing it needs the STM32U585 (or a qemu `lm3` target) to
   run the *same* published crate and emit the same 48-byte slot.
2. **The claim does not generalise past one vendor.** One RTX 4050 Laptop
   GPU, driver 621.47, CUDA 13.1/13.5. Cross-vendor GPU identity is not
   claimed and was not tested.
3. **Throughput.** The byte-sliced kernel here is a *correctness* kernel
   (it rebuilds its shared tiles every 16 trits). No performance claim is
   made; the design document's throughput budget is untested by this spike.
4. **The audit's "warp-reduced FNV" claim remains false** and is not
   reproduced: FNV-1a is a sequential chain and the receipt is computed by a
   single thread. A multi-slot digest would need a Merkle fold with a
   certificate-carried leaf order — out of scope here.
