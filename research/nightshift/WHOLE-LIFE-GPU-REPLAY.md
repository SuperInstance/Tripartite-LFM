# Whole-life GPU replay of the first-life bandit chain

**Date:** 2026-12-31. **Lane:** grok3. **Device:** NVIDIA GeForce RTX 4050 Laptop GPU, `cuInit 0`, 1 device. **Pre-registration sha256:** `a0e5ae3de21b2efd5f7913bc12cca400becb54b3987155c26191dcc8adc19079`. The hash was taken before this experiment’s GPU launch. The kill text was not edited after the run.

**Question.** CROSS-DEVICE-REPLAY measured the integer arms L1–L7 and left the whole-life GPU replay unmeasured. DIANOIA-GPU-KERNEL then built a sequential integer kernel. This experiment runs that kernel on the recorded bandit life and asks whether the receipt chain reproduces the CPU dianoia run byte for byte: same root, same `to_bytes`.

## Verdict

**The first-life bandit chain replayed on this GPU. Root and `to_bytes` matched.**

On this RTX 4050, the kernel recomputed the life from a blank mind, 100 launches. Divergent launches were **0/100**. Agreeing launches were **100/100**. Launch 1 matched the fresh CPU dianoia `to_bytes` image: **2445/2445** bytes. The GPU root matched the CPU root: **32/32** bytes. Receipts matched: **20/20**. `[measured]`

GPU root: `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`.
GPU `to_bytes` SHA-256: `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`.
`cmp` of the CPU crate image and the GPU image: identical.

K-ANCHOR holds. K-BITIDENT does not fire. K-WHOLE-LIFE holds for this bandit chain on this card.

The kernel is 1 block, 1 thread, integer only. No throughput claim is made.

## GPU-certified receipts

The chain has 20 receipts, sessions 0 through 19. Each receipt was compared as the row bytes and the chain head stored in `to_bytes`.

| receipt | session | row | head | status |
|---|---|---|---|---|
| 0 | 0 | 80/80 | 32/32 | GPU-certified |
| 1 | 1 | 80/80 | 32/32 | GPU-certified |
| 2 | 2 | 80/80 | 32/32 | GPU-certified |
| 3 | 3 | 80/80 | 32/32 | GPU-certified |
| 4 | 4 | 80/80 | 32/32 | GPU-certified |
| 5 | 5 | 80/80 | 32/32 | GPU-certified |
| 6 | 6 | 80/80 | 32/32 | GPU-certified |
| 7 | 7 | 80/80 | 32/32 | GPU-certified |
| 8 | 8 | 80/80 | 32/32 | GPU-certified |
| 9 | 9 | 80/80 | 32/32 | GPU-certified |
| 10 | 10 | 80/80 | 32/32 | GPU-certified |
| 11 | 11 | 80/80 | 32/32 | GPU-certified |
| 12 | 12 | 80/80 | 32/32 | GPU-certified |
| 13 | 13 | 80/80 | 32/32 | GPU-certified |
| 14 | 14 | 80/80 | 32/32 | GPU-certified |
| 15 | 15 | 80/80 | 32/32 | GPU-certified |
| 16 | 16 | 80/80 | 32/32 | GPU-certified |
| 17 | 17 | 80/80 | 32/32 | GPU-certified |
| 18 | 18 | 80/80 | 32/32 | GPU-certified |
| 19 | 19 | 80/80 | 32/32 | GPU-certified |

GPU-certified receipts: **20/20**. CPU-only receipts on this chain: **0/20**.

Each receipt payload carries the session index, the identity after the session, the transcript digest, the session reward, the concept count, and the step count. A matching row means those fields, as hashed into the receipt, agreed. The identity after session 19 is `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431` on both devices. `[measured]`

## CPU-only parts of the life record

These quantities are part of the first-life record. They are not receipts on the chain, and this GPU run did not produce them.

- Frozen eval of the blank mind, 8 episodes. CPU reward sum **−142**. `[measured]` on the CPU crate re-run of this experiment. Not run on the GPU.
- Frozen eval of the trained mind, 8 episodes. CPU reward sum **230**. `[measured]` on the CPU crate re-run. Not run on the GPU.
- Concept-referential count **1240/1280**. `[measured]` on the CPU crate re-run. The GPU kernel builds the same reasons in order to hash the transcript, and the matching transcript digests are inside the certified receipts. The 1240 count itself was tallied on the CPU.
- `apply_terminal` is not called by the bandit life. It remains unmeasured on the GPU.

The whole-life claim that is now measured is the receipt chain. The eval rewards stay a CPU measurement.

## Anchor `[measured]`

The CPU crate re-run of this experiment reproduced the recorded life before the GPU launch:

| quantity | this CPU run | recorded |
|---|---|---|
| chain root | `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` | same |
| chain SHA-256 | `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48` | same |
| `to_bytes` | 2445 | 2445 |
| identity before | `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7` | same |
| identity after | `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431` | same |
| steps | 1280 | 1280 |
| concepts | 19 | 19 |

## GPU-versus-CPU agreement

| comparison | agreement |
|---|---|
| `to_bytes` | 2445/2445 bytes |
| chain root | 32/32 bytes |
| chain SHA-256 | equal, `6fe4c339…` |
| receipts, row and head | 20/20 |
| launches | divergent 0/100, agreeing 100/100 |
| identity before | 32/32 bytes |
| identity after | 32/32 bytes |

Identity was printed by the GPU kernel and matched the CPU crate. The pre-registered kill outputs were the root, the `to_bytes` image, and the 20 receipts.

## What moved from inferred to measured

`[measured]` On this RTX 4050, the dianoia GPU integer kernel reproduced the first-life bandit receipt chain of the CPU dianoia run: same root `a07e1d71…`, same 2445-byte `to_bytes`, 20/20 receipts, 100 launches, 0/100 divergent.

`[unverified]` The same chain on a second physical machine.

`[unverified]` GPU execution of the frozen eval episodes.

## Limits

- One card, one driver state, one life, seed 1, bandit.
- The kernel is a port of dianoia 0.2.0, checked against the crate. It is not the crate compiled for the GPU.
- The earlier DIANOIA-GPU-KERNEL run is a separate pre-registration. This note’s device numbers are from this experiment’s run.
- No consciousness claim. The life is the receipt chain.

## Files

Harness, pre-registration, logs, and chain images: `.research-cache/clay-ns/grok3/whole-life-gpu-replay/`. Kernel source remains `.research-cache/clay-ns/grok3/dianoia-gpu-kernel/`. Logs: `logs/gpu.txt`, `logs/compare.txt`, `logs/cpu-oracle.txt`, `logs/chain-sha.txt`.
