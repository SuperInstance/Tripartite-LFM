# Dianoia GPU integer kernel — first-life bandit replay

**Date:** 2026-12-31. **Lane:** grok3. **Device:** NVIDIA GeForce RTX 4050 Laptop GPU, `cuInit 0`, 1 device. **Pre-registration sha256:** `d153c63f722e2a73d278391bdbfb8807d0baf4dbf2fbef7d3ca7992f01420e31`. The hash was taken before the kernel was compiled. The kill text was not edited after the run.

**Question.** CROSS-DEVICE-REPLAY measured the RTX 4050 integer arms L1–L7 equal to the CPU oracle, 0/100 divergent, GPU-vs-CPU 9/9, and left whole-life GPU replay unmeasured because dianoia had no GPU kernel. This experiment builds that kernel and asks whether a GPU execution of the recorded bandit life reproduces chain root `a07e1d71…`.

## Verdict

**The recorded bandit life replayed on this GPU. The chain root matched.**

On this RTX 4050, the pre-registered GPU arm ran the first-life bandit mind, seed 1, 20 training sessions, from a blank mind, 100 launches. Divergent launches were **0/100**. Agreeing launches were **100/100**. Launch 1 matched the CPU dianoia run on the chain root, the 2445 chain bytes, the identity before, and the identity after. GPU-versus-oracle agreement on the pre-registered outputs was **6/6**. `[measured]`

The GPU chain root is `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`. The GPU chain SHA-256 is `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`. The chain is 2445 bytes, byte-identical to the crate chain (`cmp`). `[measured]`

K-BITIDENT does not fire. K-LIFE-REPLAY holds for this life on this card.

The kernel is sequential: 1 block, 1 thread, integer only. It is a GPU execution of the mind. It is not a parallel speedup, and no throughput claim is made.

## What the kernel covers

The chain is produced by the training loop. The kernel runs that loop:

- bandit observe, act, and episode reseed, on the SplitMix64 world streams;
- bit evidence counters, `pos_total` / `neg_total`, and log-odds weight refresh;
- candidate conjunction counting, candidate LLR, and admission;
- concept evidence counters and concept weights;
- exact policy score, `div_euclid` by 16, and the SplitMix64 tie-break;
- closed-grammar reasons, salted commitments, and the transcript digest;
- canonical mind bytes and the identity digest;
- the LIFE1 session payload, the RCPT1 receipt row, and the receipt-ledger chain.

The host C oracle is the same life function compiled with gcc. Before the GPU launch, the C oracle matched the Rust crate on chain, root, identity before, and identity after: **4/4**. The 20 session traces matched on reward, concept count, step count, identity, and transcript: **20/20**. That host agreement is the instrument check. `[measured]`

The CPU crate re-run reproduced the recorded life: chain root `a07e1d71…`, chain SHA-256 `6fe4c339…`, identity `a0d182b1…` → `41a07f86…`, 1280 steps, 19 concepts, eval reward −142 → 230. K-ANCHOR holds. `[measured]`

## What the kernel does not cover

- Eval episodes. Frozen scoring does not enter the chain. The eval rewards −142 and 230 were measured on the CPU crate re-run. They were not produced by the GPU kernel.
- `apply_terminal`. The bandit sets `terminal_is_outcome` false, so the recorded life never calls it. Recency-weighted terminal credit is unmeasured on the GPU.
- Other worlds: grid, sequence, ttt, chess.
- The ternary policy head. The recorded life uses the exact head.
- A second physical machine. One GPU and one CPU on this host are the two devices in this measurement.

A scoped counter-only kernel was the fallback if the faithful port could not match the crate. The faithful port matched, so the fallback was not used.

## Measured outputs

| quantity | GPU launch 1 | CPU crate | agreement |
|---|---|---|---|
| chain root | `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` | same | 32/32 bytes |
| chain bytes | 2445 | 2445 | 2445/2445 |
| chain SHA-256 | `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48` | same | equal |
| identity before | `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7` | same | 32/32 bytes |
| identity after | `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431` | same | 32/32 bytes |
| steps | 1280 | 1280 | equal |
| concepts | 19 | 19 | equal |
| launches | 100 | — | divergent 0/100, agreeing 100/100 |

Training-session reward sum on the GPU was 718, equal to the C oracle. That sum is not the eval score, and it was not a pre-registered kill output. `[measured]` for the equality of the printed sums.

## Relation to the earlier replay

`[measured]` L1–L7 already showed that the life’s integer primitives agreed across this GPU and the CPU. That measurement did not run the mind.

`[measured]` This run executed the bandit mind on the GPU and reproduced the recorded chain. The earlier inference, that a GPU port would reproduce the life because the primitives agreed, is now a measurement for this one life on this one card.

`[unverified]` Replay of this life on a second physical machine.

`[unverified]` GPU replay of a world whose learning goes through `apply_terminal`.

## Limits

- One card, one driver state, one life, seed 1, bandit.
- The kernel is a port of dianoia 0.2.0, checked against the crate. It is not the crate compiled for the GPU.
- 100 launches test launch-to-launch stability of this kernel. They do not test other drivers.
- No consciousness claim. “Life” remains the operational first-life definition: a reproducible developmental trajectory recorded as a receipt chain.

## Files

Harness, pre-registration, logs, and oracle outputs: `.research-cache/clay-ns/grok3/dianoia-gpu-kernel/`. Kernel source: `dianoia_life.h`, `gpu_life.cu`. Logs: `logs/gpu.txt`, `logs/compare.txt`, `logs/host-compare.txt`, `logs/cpu-oracle.txt`, `logs/rust-oracle.txt`.
