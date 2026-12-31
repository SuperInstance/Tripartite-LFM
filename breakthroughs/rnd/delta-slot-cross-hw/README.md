# delta-slot-cross-hw — spike P0.3

**CPU <-> GPU bit-identity of the 48-byte DELTA_SLOT receipt.**

Lane: algebraic-AI program, spike **P0.3**. Scope lives entirely under
`breakthroughs/rnd/delta-slot-cross-hw/`; `publish = false`; no git remotes;
no `/tmp` usage.

The experiment: the published `ternary-engine-q32` 0.1.0 crate defines a
48-byte DELTA_SLOT and an FNV-1a128 receipt over it. The audit
(`.research-cache/algebraic-ai/AUDIT-M4.md`, claim 4) recorded that
"integer GPU pipelines are bit-reproducible across devices" was already
supported by *our own* measurements, but that the **M33 <-> 4050 half of the
cross-hardware identity claim was UNTESTABLE-YET**. This spike removes the
untestable half: **CPU <-> RTX 4050**, on this box, today.

## The path taken (and the one that was NOT taken)

```text
toolchain        : CUDA 13.1 (nvcc) at /usr/local/cuda/bin/nvcc, -arch=sm_89
not taken        : libcuda ctypes on a hand-written PTX module
not taken        : GPU emulation / CPU-vs-CPU fallback
```

The z3-sm89 note recorded "no nvcc on this box". That is a **PATH artifact,
not a missing toolchain**: the CUDA toolkit *is* installed at
`/usr/local/cuda` (`nvcc` 13.1.115, `ptxas`, `cudafe++`, `fatbinary`),
its `bin/` is simply not on `PATH`. `nvidia-smi` reports **CUDA UMD
13.5**, driver 621.47. `libcuda.so.1` is present for WSL2.

So the strongest path was available and was taken: real SASS for sm_89, a real
Tensor-Core mma, and a real GPU. No pivot was needed.

## What the receipt is — and what it is NOT

The receipt is a **16-byte FNV-1a 128-bit fingerprint** over the 48 slot
bytes, computed on 32-bit limbs (prime `2^88 + 0x13b`, no `u128`).

* It is a **reproducibility receipt**: evidence that two devices produced the
  same bytes.
* It is **non-cryptographic**. FNV-1a is a 128-bit multiply-xor chain and is
  trivially collidable. It is **not a proof** and **not a MAC**. This spike
  never uses the word "proof" about the receipt.
* It is **sequential** (h = (h ^ b) * p), so it **cannot be warp-reduced**.
  It is computed by one thread over the 48 bytes. The audit's "warp-reduced
  FNV" claim is false and is not reproduced here.

## The kernels (all integer-only)

| mode | what | where |
|---|---|---|
| 1 `limb` | two-limb Q32.32 accumulate, PTX `add.cc`/`addc` and `sub.cc`/`subc` — the same carry/borrow sequence as the CPU | `cuda/delta_gpu.cu` |
| 2 `wmma` | the design-doc path: byte-sliced INT8 Tensor-Core projection, `mma.sync.m16n8k16` via the `wmma` API, one accumulator plane per (chirp, byte-plane) | `cuda/delta_gpu.cu` |
| 3 `probe` | magnitude probe (127 x 127) that locates the s32 accumulator wrap boundary | `cuda/delta_gpu.cu` |

**No floating point** anywhere (no float, no half, no FMA).
**No atomics** in any reduction: global atomics make the reduction order
depend on hardware scheduling, which is exactly what destroys
bit-reproducibility (the fleet measured float `atomicAdd` 100/100
nondeterministic). Every reduction below is a **fixed order**.

### The reduction order of the `limb` kernel (documented, as asked)

1. one warp per vector; lane `l` owns the packed words `w = l, l+32, ...`;
2. within a word, the 16 trits are consumed in **ascending trit index**;
3. across the 32 lanes, a **5-step XOR butterfly** (`off = 1,2,4,8,16`)
   folds the lane partials;
4. the FNV-1a128 chain is computed by a single thread over the 48 slot bytes.

The CPU walks the trits sequentially. The two orders agree because of the
ORDER lemma, not because of luck.

## The ORDER lemma (why this works at all)

The Q32.32 add/sub of a 32-bit fractional addend is **exact modulo 2^64**:
`add_frac` is `lo += f` with an explicit 32-bit carry into `hi`, i.e.
64-bit wrapping addition; `sub_frac` is 64-bit wrapping subtraction.
Therefore the operation is **associative and commutative mod 2^64**, and the
reduction order cannot change a single bit.

`[proved]` The two-limb path equals a plain wrapping `u64` oracle
(200,000 randomized checks, `tests/props.rs`).
`[proved]` Any permutation of the accumulation order gives the same 64 bits
(600 cases x 9 orders, plus 20,000 cases that cross the 2^64 boundary).

This is why the design document's instinct ("no reductions reordered") is
right but unnecessary: what matters is that **every stage is integer and every
tie-break is explicit**.

## The K bounds (asserted at runtime)

```text
mode 1 (limb)  : exact modulo 2^64 for ANY K.
                  The checked i64 oracle used as a second CPU implementation is
                  only valid while K * 2^32 < 2^63  ->  K <= 2^31.
                  Runtime bound: 2147483648
mode 2 (wmma)  : the mma s32 accumulator holds sum_i w_i * b_i with |w_i| <= 1
                  (the trit weight) and |b_i| <= 128 (the signed byte), so the
                  product is bounded by 128 and the accumulator cannot wrap
                  while K * 128 <= 2^31-1  ->  K <= 16,777,215.
                  Runtime bound: 16777215
mode 3 (probe) : the audit's s8 x s8 bound, 127*127 per element.
                  Runtime bound: 133152 (the mma k-granularity is 16)
```

The host **refuses to launch** above the bound (exit code 3) and the kernel
carries an in-kernel guard. Both are exercised by `run-suite.sh`.

**The audit's K=133,144 is a property of a FORMULATION, not of the
hardware.** It comes from assuming both operands are full-magnitude signed
bytes (`127*127 = 16,129` per element). With a weight operand of magnitude
<= 1 the bound is 25x larger (16,777,215). The spike measures the s8 x s8
bound directly on this box's mma accumulator (mode 3) and confirms it.

## The sign fix for the byte slicing (the audit's finding, applied)

The design document slices a 32-bit value into four INT8 byte planes. For a
two's-complement 32-bit value only the top byte carries the sign; bytes 0-2
are unsigned magnitudes. Reading them as signed `s8` introduces an error of
`256 * 2^(8j)` per element.

This kernel uses the correction explicitly rather than the mixed-type
hardware instruction:

```text
T_j_signed   = sum_i w_i * s8(byte_j(x_i))      (what the mma computes)
U_j          = sum_i w_i * bit(8j+7 of x_i)     (count of the sign bits)
T_j_unsigned = T_j_signed + 256 * U_j           (the true byte-plane sum)
acc          = sum_j ((u64)T_j_unsigned) << (8*j)
```

and the 64-bit accumulator is assembled with wrapping 64-bit arithmetic, which
is exactly the CPU's mod-2^64 semantics.

## Build and run

```bash
cd breakthroughs/rnd/delta-slot-cross-hw
./cuda/build.sh                 # nvcc -arch=sm_89 -> cuda/gpu_receipts
cargo build --release           # the CPU reference + the harness
./run-suite.sh                  # the whole measurement, with clock evidence
```

`run-suite.sh` holds an exclusive `flock` on `scratch/.gpu.lock` for every
GPU run (the z3-sm89 co-tenancy discipline) and samples `nvidia-smi` clocks
before and after.

## Layout

```text
Cargo.toml            zero runtime deps; dev-dep ternary-engine-q32 = "0.1.0"; publish = false
src/lib.rs            #![no_std] #![forbid(unsafe_code)]; the Vector descriptor
src/q32.rs            the two-limb Q32.32 mirror (wrapping, as published)
src/ternary.rs        tile_word / splitmix32 / project_k / project_k_exact
src/slot.rs           the 48-byte DELTA_SLOT + the limb FNV-1a128 fingerprint
src/bin/gpu_harness.rs    the harness (std allowed here): builds the suite, runs
                          the CUDA binary, compares the receipts byte for byte
cuda/delta_gpu.cu     the three kernels + the host driver
cuda/build.sh         nvcc build for sm_89
tests/parity.rs       parity vs the published crate (the CPU-side gate)
tests/props.rs        the ORDER lemma and the mod-2^64 lemma
goldens/              the published crate's golden files, copied verbatim
seeds.json            every randomized seed, recorded before the first run
logs/                 gate logs, the suite log, clock samples
RESULTS-P03.md        asked vs measured, verdict tables, receipts table, findings
```

## What is still untested (stated plainly)

* **The Cortex-M33 half.** The published crate has never executed on the
  physical STM32U585 (board offline, no qemu). This spike proves
  **x86-64 CPU <-> RTX 4050 (sm_89)** bit-identity of the receipt. The
  **M33 <-> 4050** identity remains **untested** — the M33 is a third
  device, and the ARMv8-M `ADDS`/`ADC` carry sequence is *modelled* by the
  two-limb arithmetic here, not executed.
* **The receipt is not a proof of correctness.** It attests *reproduction*,
  not truth. A deterministic engine that computes the wrong thing
  deterministically still produces a stable receipt.
* **One GPU, one driver, one card.** 100,085 vectors on one RTX 4050 Laptop
  GPU, driver 621.47, CUDA 13.1/13.5. Cross-vendor and cross-architecture
  GPU identity is not claimed.
* **The mma path's throughput was not measured.** This spike is about
  bit-identity, not speed; no benchmark is claimed.
