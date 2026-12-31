# Whole-life GPU replay v2

**Date:** 2026-12-31. **Lane:** grok3. **Device:** NVIDIA GeForce RTX 4050 Laptop GPU, `cuInit 0`, 1 device. **Pre-registration sha256:** `e44faff13494a92889422c30261722e4cbc1efe8a73df964fdf60c78f8f8a177`. The hash was taken before this experiment’s GPU launch. The kill text was not edited after the run.

**Question.** WHOLE-LIFE-GPU-REPLAY certified the first-life bandit receipt chain and left four legs CPU-only: frozen eval of the blank mind (CPU reward −142), frozen eval of the trained mind (CPU reward 230), the concept-referential tally 1240/1280, and `apply_terminal`, which the bandit life never calls. This experiment runs those legs on the GPU, and replays one other world, grid, whole-life on the same sequential integer kernel.

## Verdict

**The CPU-only legs of the bandit life reproduced on this GPU, bit-exact. The grid life reproduced on this GPU, including `apply_terminal`.**

On this RTX 4050, each of 100 launches recomputed the bandit life and the grid life from blank minds. Divergent launches were **0/100**. Agreeing launches were **100/100**. `[measured]`

Bandit frozen eval: blank sum **−142**, trained sum **230**. Blank episode rewards matched **8/8**. Trained episode rewards matched **8/8**. `[measured]`

Bandit concept-referential tally: **1240/1280**. `[measured]`

Grid chain root `e6eb34103b89dc9f4fb7b5360f33462fcc8a4eb58a385c24a76d6bdbff321e9b`, chain SHA-256 `7e02ddca366ad2e7ba01e4f891ed1d7bb75e991dd610ba34cf06d81b88bb15bb`, **2445/2445** bytes. Receipts **20/20**. Grid `apply_terminal` calls **19/19** expected. Bandit `apply_terminal` calls **0/0** expected. `[measured]`

K-ANCHOR holds. K-BITIDENT does not fire. K-EVAL holds. K-TALLY holds. K-TERMINAL holds. K-OTHER-WORLD holds. K-V2 holds.

The kernel is 1 block, 1 thread, integer only. No throughput claim is made. The integer island licenses the arithmetic. Iteration order stayed source order, as pinned in the pre-registration.

## Legs now GPU-measured

| leg | GPU result | denominator | status |
|---|---|---|---|
| bandit receipt chain | root `a07e1d71…`, sha `6fe4c339…`, 2445 bytes | 20/20 receipts, 2445/2445 bytes | GPU-measured |
| bandit blank frozen eval | sum −142 | 8/8 episode rewards | GPU-measured |
| bandit trained frozen eval | sum 230 | 8/8 episode rewards | GPU-measured |
| bandit concept-referential | 1240 | 1240/1280 steps | GPU-measured |
| bandit `apply_terminal` | 0 calls | 0/0 expected calls | GPU-measured, and the world does not call it |
| grid receipt chain | root `e6eb3410…`, sha `7e02ddca…`, 2445 bytes | 20/20 receipts, 2445/2445 bytes | GPU-measured |
| grid blank frozen eval | sum −55 | 8/8 episode rewards | GPU-measured |
| grid trained frozen eval | sum 254 | 8/8 episode rewards | GPU-measured |
| grid concept-referential | 74 | 74/153 steps | GPU-measured |
| grid `apply_terminal` | 19 calls | 19/19 expected calls; 19/20 training sessions | GPU-measured |

Bandit blank eval episodes, in order: −16, −12, −24, −18, −26, −16, −20, −10. Sum −142. `[measured]`

Bandit trained eval episodes, in order: 42, 30, 22, 22, 22, 36, 20, 36. Sum 230. `[measured]`

Grid blank eval episodes, in order: −14, −3, −3, −14, −3, −12, −3, −3. Sum −55. `[measured]`

Grid trained eval episodes, in order: 38, 38, 38, 38, 38, 38, −12, 38. Sum 254. `[measured]`

Grid training session 1 ends on the step cap with terminal reward 0, so `apply_terminal` is not called there. The other 19 training sessions end with a nonzero terminal reward, and each of those calls `apply_terminal` once. Eval episodes are frozen and do not call it. `[measured]`

## Still CPU-only

- Sequence, ttt, and chess lives. Not run on the GPU in this experiment.
- The recognition claim class. `recognize` was not executed on the GPU.
- `replay_verified`, the CPU re-fold of a recorded ledger. The GPU produced the chain; the re-fold stayed a CPU check.
- Replay on a second physical machine.

## Chain roots and shas

| world | root | SHA-256 | bytes |
|---|---|---|---|
| bandit | `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` | `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48` | 2445/2445 |
| grid | `e6eb34103b89dc9f4fb7b5360f33462fcc8a4eb58a385c24a76d6bdbff321e9b` | `7e02ddca366ad2e7ba01e4f891ed1d7bb75e991dd610ba34cf06d81b88bb15bb` | 2445/2445 |

`cmp` of each CPU crate image and the matching GPU image: identical. `[measured]`

Bandit identity before `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7`, after `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`. Grid identity before the same blank digest, after `06ffcf754a6154fa28fb81ed3be0beedd260669bccf9e16ea8c02708cbb46c1e`. Both matched the CPU crate. `[measured]`

The grid life is `LifeConfig { world: "grid", seed: 1, sessions: 20, evals: 8 }`. first-life records no grid golden. The grid anchors were measured on the CPU crate before the pre-registration was hashed, and the GPU launch reproduced them.

## GPU-certified receipts

Each receipt was compared as the row bytes and the chain head stored in `to_bytes`.

Bandit receipts GPU-certified: **20/20**. CPU-only bandit receipts: **0/20**.

Grid receipts GPU-certified: **20/20**. CPU-only grid receipts: **0/20**.

Every receipt row matched **80/80** bytes and every head matched **32/32** bytes, on both worlds.

## Anchor `[measured]`

Before the GPU launch, the CPU crate re-run reproduced both anchors, and the C host port matched both crate chain images.

| quantity | bandit | grid |
|---|---|---|
| chain root | `a07e1d71…` | `e6eb3410…` |
| chain SHA-256 | `6fe4c339…` | `7e02ddca…` |
| `to_bytes` | 2445/2445 | 2445/2445 |
| blank eval | −142 | −55 |
| trained eval | 230 | 254 |
| concept-referential | 1240/1280 | 74/153 |
| steps | 1280 | 153 |
| concepts | 19 | 21 |

## GPU-versus-CPU agreement

| comparison | bandit | grid |
|---|---|---|
| `to_bytes` | 2445/2445 bytes | 2445/2445 bytes |
| chain root | 32/32 bytes | 32/32 bytes |
| receipts, row and head | 20/20 | 20/20 |
| blank eval episodes | 8/8 | 8/8 |
| trained eval episodes | 8/8 | 8/8 |
| concept-referential | 1240/1280 | 74/153 |
| `apply_terminal` calls | 0/0 expected | 19/19 expected |
| launches | divergent 0/100, agreeing 100/100 | same 100 launches |

## Instrument note

The GPU run finished with exit 0 and wrote both chain images. The first compare pass then stopped on a parser bug: the eval-episode line carries the episode index and the reward, and the script read the index as the reward. The GPU was not relaunched. The compare script was corrected and re-run on the same launch-1 images and the same `logs/gpu.txt`. That second compare is the one reported here. The pre-registration hash stayed `e44faff1…`.

## What moved from CPU-only to measured

`[measured]` On this RTX 4050, the sequential integer kernel reproduced the bandit frozen eval rewards −142 and 230, episode by episode, 8/8 and 8/8.

`[measured]` On this RTX 4050, the same kernel tallied the bandit concept-referential steps at 1240/1280.

`[measured]` On this RTX 4050, the same kernel replayed the grid life whole: same root `e6eb3410…`, same 2445-byte `to_bytes`, 20/20 receipts, eval sums −55 and 254, tally 74/153, and `apply_terminal` calls 19/19 expected.

`[unverified]` Sequence, ttt, and chess on this GPU.

`[unverified]` The same lives on a second physical machine.

## Limits

- One card, one driver state, seed 1, bandit and grid, 20 sessions and 8 evals.
- The kernel is a port of dianoia 0.2.0, checked against the crate. It is not the crate compiled for the GPU.
- Grid constants follow the crate source: 4×4, one trap, goal 33, trap −15. The crate comment that describes a 6×5 floor and terminal-only rewards does not match that source. Nonzero shaped step rewards still go through `learn_step`; a nonzero terminal reward also goes through `apply_terminal`.
- WHOLE-LIFE-GPU-REPLAY is a separate pre-registration. This note’s device numbers are from this experiment’s run.
- No consciousness claim. The life is the receipt chain, the frozen eval, and the recorded steps.

## Files

Harness, pre-registration, logs, and chain images: `.research-cache/clay-ns/grok3/whole-life-gpu-replay-v2/`. Logs: `logs/gpu.txt`, `logs/compare.txt`, `logs/cpu-oracle.txt`, `logs/cpu-c.txt`, `logs/cpu-crate-pre.txt`.
