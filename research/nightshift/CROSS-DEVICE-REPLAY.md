# Cross-device replay of the first-life integer arithmetic

**Date:** 2026-12-31. **Lane:** grok3. **Device:** NVIDIA GeForce RTX 4050 Laptop GPU, `cuInit 0`, 1 device. **Pre-registration sha256:** `11765ac93fe2c4d4b15ff30eb014d5dc2572b55686176d84d15987d1fa14fdca`. The hash was taken before the kernels were compiled. The kill text was not edited after the run.

**Question.** first-life RESULTS records a byte-exact replay across two CPU processes, chain root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`, and leaves cross-hardware replay `[inferred]` from the RTX 4050 integer island. GPU E3 measured two kernels: INT8 MMA digest `8d131e91d99d03b7` and integer reduction `ffdb763b`, 100 launches, 0 divergence. Those kernels are not dianoia. This experiment asks whether the integer operations first-life actually uses agree, byte for byte, between this GPU and the CPU.

## Verdict

**The life-arithmetic arms hold. The whole-life GPU replay is still unmeasured.**

On this RTX 4050, the pre-registered integer arms L1–L7 matched the CPU oracle, and L1–L6 also matched `dianoia-core` 0.2.0. Each arm ran 100 launches. Divergent launches were **0/100** on every integer arm. GPU-versus-CPU byte agreement was **9/9** compared outputs. `[measured]`

dianoia 0.2.0 has no GPU kernel. The developing mind was not executed on the GPU. Chain root `a07e1d71…` was recomputed on the CPU in this session and matched the recorded root. It was not produced by a GPU execution of the life. K-LIFE-REPLAY stays open. The sentence "the same life replays on the GPU" remains `[inferred]`.

## What was replayed

The mind's source names these integer operations:

- `log2_fp_u32` and `log2_fp`: bit length plus a 64-entry mantissa table, 6 fractional bits. `log2.rs`.
- `bit_weight_from_counts`: `clamp(8 * (log2(pos'+1) - log2(neg'+1)))`, `COUNT_CAP = u32::MAX/4`, `WEIGHT_MAX = 65535`. `facet.rs`.
- Policy score: `i64` sum of `i32` weights, then `div_euclid` by `SCORE_QUANTUM = 16`. `policy.rs`.
- SplitMix64, and `derive_salt(seed, world, step)` which draws four SplitMix words. `splitmix.rs`, `session.rs`.
- `candidate_llr`: four `log2_fp` calls on saturating products, then an `i64` combination. `learn.rs`.
- SHA-256 of the receipt chain. The chain is the life's recorded identity.

The harness is `.research-cache/clay-ns/grok3/cross-device-replay/`. The Rust oracle calls the crate. The C oracle reimplements the formulas. The CUDA program runs the same formulas on the device. A C-versus-Rust disagreement was pre-registered as an instrument failure.

## Anchor `[measured]`

The CPU re-ran first-life bandit, seed 1, 20 sessions, 8 evals.

| quantity | this run | recorded |
|---|---|---|
| chain root | `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` | same |
| chain SHA-256 | `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48` | same |
| chain bytes | 2445 | 2445 |
| identity before | `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7` | same |
| identity after | `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431` | same |
| reward | −142 → 230 | same |
| steps | 1280 | 1280 |
| concepts | 19 | 19 |
| concept-referential steps | 1240/1280 | 1240/1280 |

The reconstructed training loop produced the same identity as `run_life`. The 512 cached bit weights matched `clamp_weight(bit_weight_from_counts(...))` on **512/512** bits. The dump contained **24** candidates with `seen > 0` and **19** concepts. The re-run chain bytes are identical to the recorded `life-chain.bin` (`cmp`).

K-ANCHOR holds.

## Integer arms `[measured]`

| arm | corpus | launches | divergent launches | GPU bytes equal CPU |
|---|---|---|---|---|
| L1 `log2_fp_u32` | 1,049,347 inputs | 100 | 0/100 | yes, 4,197,388/4,197,388 bytes |
| L2 `log2_fp` u64 | 106 inputs | 100 | 0/100 | yes, 424/424 bytes |
| L3 weights | 538 pairs: 512 life bits, 19 concepts, 7 boundaries | 100 | 0/100 | yes, 2,152/2,152 bytes |
| L4 scores | life sum 9672, quantized 604; synth sum −1238198, quantized −77388 | 100 | 0/100 | yes, 32/32 bytes |
| L5 SplitMix64 | 4096 draws from seed 1 | 100 | 0/100 | yes, 32,768/32,768 bytes |
| L5 salts | 1280 salts, life seed 1, world digest `2b024f62…` | 100 | 0/100 | yes, 40,960/40,960 bytes |
| L6 `candidate_llr` | 24 life candidates | 100 | 0/100 | yes, 192/192 bytes |
| L7 SHA-256 | `abc`, and the 2445-byte chain | 100 | 0/100 | yes, 32/32 and 32/32 |

Rust versus C agreed on **7/7** L1–L6 output files before the GPU comparison. The C SHA-256 of `abc` matched the standard digest, and the C SHA-256 of the chain matched `sha256sum`. Those are instrument checks, **2/2**.

The GPU chain digest is `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`, equal to the recorded chain SHA-256.

K-BITIDENT does not fire on L1–L7.

L4's negative synthetic sum is the check that `div_euclid` was implemented. Truncating division toward zero would have quantized −1238198 differently from −77388. The three oracles agree on −77388, so the Euclidean rule held on this corpus. `[measured]` for the agreement. The arithmetic identity `div_euclid(−1238198, 16) = −77388` is the reason that check was included. `[inferred]`

## Float control `[measured]`

F1 summed 4096 `f32` values in forward index order and in reverse index order, 100 launches each. Each order was stable: forward divergent launches **0/100**, reverse divergent launches **0/100**. The two orders disagreed: forward bits `4bfa89b4`, reverse bits `4bfa89bd`. F1 fires. Float addition on this card, in this kernel, depended on order. That is the control. It is not an input to the integer verdict.

## Instrument failure, kept

The first launch of `run.sh` exited 5 and printed `K-ANCHOR FIRES` with an empty root. The cause was the inherited `CARGO_TARGET_DIR`, which pointed at the previous probe's grader target, so the oracle binary was not at the path the script ran. No GPU kernel of this experiment had been launched. No device number from that attempt is used. The script now unsets `CARGO_TARGET_DIR`. The successful run is the one reported above. This is an instrument failure, recorded beside the result.

## What is now measured, and what is not

`[measured]` On RTX 4050, these integer operations of the first-life mind matched the CPU oracle and, where the crate exposes them, `dianoia-core` 0.2.0: fixed-point log2, log-odds weights on the life's own counts, `i64` score accumulation, SplitMix64, 1280 commitment salts, candidate LLR on the life's 24 candidates, and SHA-256 of the recorded 2445-byte chain. 100 launches, 0 divergent launches, 9/9 GPU outputs byte-equal to the CPU oracle.

`[measured]` The CPU re-run reproduced chain root `a07e1d71…` and chain SHA-256 `6fe4c339…`.

`[inferred]` A GPU port of the whole mind would reproduce the life, because the life's update loop is these integer operations plus control flow and hashing, and those operations agreed here. That inference is narrower than the earlier inference from E3 alone: E3 measured MMA and reduction, and this run measured the life arithmetic. It is still an inference. The mind did not run on the GPU.

`[unverified]` Replay of this life on a second physical machine. One GPU and one CPU on this host are the two devices in this measurement.

## Limits

- One card, one driver state, one life, seed 1, bandit.
- L1 is exhaustive on `0 ..= 1_048_575` plus the pre-registered high-exponent and cap values. It is not exhaustive on every `u32`.
- L2's life products are the products `candidate_llr` forms from the dumped counts. They are not every `u64`.
- The CUDA and C `log2` paths use the same mantissa table copied from `log2.rs`. Agreement with the Rust crate is the check that the copy is the crate's function.
- SHA-256 of the chain checks the recorded bytes. It does not recompute the chain from the mind on the GPU.
- No consciousness claim. "Life" remains the operational first-life definition: a reproducible developmental trajectory recorded as a receipt chain.

## Files

Harness, pre-registration, logs, and oracle outputs: `.research-cache/clay-ns/grok3/cross-device-replay/`. Logs: `logs/gpu.txt`, `logs/compare.txt`, `logs/chain-sha.txt`, `oracle/anchor.txt`.
