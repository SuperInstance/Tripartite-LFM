# PRE-REGISTRATION — cross-device replay of first-life integer arithmetic

Written 2026-12-31 before any kernel of this experiment was compiled and before any device number of this experiment was taken. The kills below are frozen. A fired kill stays fired. The only permitted post-run edits are filling in measured numbers, appending the outcome, and recording an instrument failure.

## What is already known, and what is not

- first-life RESULTS records chain root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`, chain SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`, 2445 bytes. Cross-process replay is recorded there as measured. Cross-hardware replay is recorded there as inferred from the integer island.
- GPU E3 recorded, on RTX 4050, INT8 MMA digest `8d131e91d99d03b7` equal to the CPU oracle, reduction `ffdb763b`, 100 launches, 0 divergence. That measurement is of those two kernels. It is not a measurement of dianoia.
- dianoia 0.2.0, the mind first-life calls, has no GPU kernel. This experiment does not port the mind. It replays the integer operations the mind's source names, on the GPU integer path, against a CPU oracle and against the crate.

## Bridge gate

`cuInit` must return 0 and the device count must be at least 1. Otherwise the run stops, prints BRIDGE DOWN, and takes no device number.

## Anchor

Before the GPU arms, the CPU re-runs first-life bandit, seed 1, 20 sessions, 8 evals. The chain root must equal `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` and the chain SHA-256 must equal `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`. If either differs, the life under test is not the recorded life and the GPU arms are not interpreted.

The same CPU run dumps the bandit facet: 512 `bit_pos`, 512 `bit_neg`, 512 `bit_w`, concept counts, candidate counts, `pos_total`, `neg_total`, and the world digest. Those dumps are inputs. They are not tuned after the GPU run.

## Oracles

- Rust oracle: `dianoia-core` 0.2.0 functions `log2_fp`, `log2_fp_u32`, `bit_weight_from_counts`, `clamp_weight`, `SplitMix64`, `derive_salt`, `candidate_llr`, and `SCORE_QUANTUM` quantization by `div_euclid(16)`.
- C oracle: an independent reimplementation of the same formulas, including the 64-entry mantissa table copied from `log2.rs`.
- If the C oracle and the Rust oracle disagree on any arm, that arm is an INSTRUMENT FAILURE. It is not a pass and not a kill.

## Integer arms

Each integer arm launches 100 times on the RTX 4050. Launch 1 is compared byte-for-byte with the CPU oracle. Every later launch is compared byte-for-byte with launch 1.

**L1 — `log2_fp_u32`.** Corpus, fixed here:
- every `n` in `0 ..= 1_048_575`;
- for each exponent `e` in `20 ..= 31`, and each mantissa index `m` in `0 ..= 63`, the value `(1 << e) + m * (1 << (e - 6))`, when that value fits in `u32`;
- `COUNT_CAP = u32::MAX / 4`, `COUNT_CAP + 1`, and `u32::MAX`.

**L2 — `log2_fp` on `u64`.** Corpus, fixed here:
- `0, 1, 2, 3, 2^32-1, 2^32, 2^32+1, 2^63-1, 2^63, u64::MAX`;
- every product `candidate_llr` forms from the dumped life counts: for each dumped candidate with `seen > 0`, the four products `p*g`, `s*gp`, `n*g`, `s*gn`, with the `+1` smoothing the source uses.

**L3 — weights.** For each dumped bit and each dumped concept, `clamp_weight(bit_weight_from_counts(pos, neg))`. Boundary pairs, fixed here: `(0,0)`, `(COUNT_CAP, 0)`, `(0, COUNT_CAP)`, `(COUNT_CAP, COUNT_CAP)`, `(u32::MAX, 0)`, `(0, u32::MAX)`, `(u32::MAX, u32::MAX)`.

**L4 — score.** 
- the `i64` sum of the 512 dumped `bit_w` values, in index order, and `div_euclid` of that sum by 16;
- a synthetic corpus of 4096 `i32` weights: SplitMix64 seed 1, each weight `(next_u64() % 131071) - 65535`, accumulated in index order, plus the quantized sum.

**L5 — SplitMix64 and salts.** 
- seed 1, 4096 draws of `next_u64`;
- `derive_salt(1, world_digest, step)` for every `step` in `0 ..= 1279`, using the dumped bandit world digest. 1280 is the decision-step count recorded in first-life RESULTS.

**L6 — `candidate_llr`.** Every dumped candidate with `seen > 0`, scored against the dumped facet base rates by the source formula. If the dump contains zero such candidates, the arm uses the fixed synthetic table written in the run script and the empty dump is recorded.

**L7 — SHA-256.** 
- instrument vector: SHA-256 of `abc` must equal `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` on both CPU and GPU, or the arm is an instrument failure;
- SHA-256 of the recorded `life-chain.bin` (2445 bytes);
- SHA-256 of the chain bytes written by this session's CPU re-run.

## Float control

**F1.** 4096 `f32` values, SplitMix64 seed 1, value `((next >> 40) as i32 as f32) / 1024.0`. Two GPU reductions, 100 launches each: forward index order, and reverse index order. The integer claim does not depend on F1. F1 fires as a control if the forward digest differs from the reverse digest. If they agree, that agreement is recorded and does not become evidence for the integer claim.

## Kills

- **K-BITIDENT.** For any integer arm L1–L7, the arm fails bit-identical if any of the 100 launches differs bitwise from launch 1, or if launch 1 differs bitwise from the CPU oracle, or if launch 1 differs bitwise from the Rust oracle on an arm the Rust oracle covers. One such event fails that arm. The cross-device claim for that arm fails with it.
- **K-ANCHOR.** If the CPU re-run does not reproduce the recorded chain root and chain SHA-256, the experiment stops before interpreting GPU arms.
- **K-LIFE-REPLAY.** The full first-life program is not executed on the GPU. A pass on L1–L7 does not retire K-LIFE-REPLAY. The whole-life cross-hardware claim stays unmeasured unless a GPU execution of the life itself reproduces chain root `a07e1d71…`.

## What a pass is allowed to say

If every integer arm holds, the measured sentence is: on this RTX 4050, these integer operations of the first-life mind matched the CPU oracle and the dianoia-core 0.2.0 oracle, 100 launches, 0 divergent launches, and the recorded chain's SHA-256 matched.

The sentence that stays unmeasured: the developing mind itself ran on the GPU and reproduced chain root `a07e1d71…`.

## Reporting

Every rate carries its numerator and its denominator. Divergent launches / 100 beside agreeing launches / 100. A negative is a deliverable. No consciousness claim.
