# PRE-REGISTRATION — whole-life GPU replay of the first-life bandit chain

Written 2026-12-31 before any device number of this experiment was taken. The kills below are frozen. A fired kill stays fired. The only permitted post-run edits are filling in measured numbers, appending the outcome, and recording an instrument failure.

## What is already known, and what this experiment measures

- first-life 0.1.1 records the bandit life, seed 1, 20 sessions, 8 evals: chain root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`, chain SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`, 2445 bytes. The life is that receipt chain.
- CROSS-DEVICE-REPLAY measured integer arms L1–L7. That run did not execute the mind on the GPU.
- DIANOIA-GPU-KERNEL built a sequential integer kernel and recorded one earlier GPU life run under pre-registration `d153c63f722e2a73d278391bdbfb8807d0baf4dbf2fbef7d3ca7992f01420e31`. That earlier number is context. It is not a device number of this experiment.
- This experiment re-runs the kernel against a fresh CPU dianoia run and checks the receipt chain byte for byte.

## Scope, frozen here

The GPU kernel is the committed `dianoia_life.h` / `gpu_life.cu` kernel: one thread, integer only, blank mind, 20 learned bandit sessions, receipt chain.

The chain contains 20 receipts, sessions 0 through 19. A receipt is GPU-certified only if its row bytes and its chain head, as stored in the GPU `to_bytes` image, equal the CPU crate image.

Not on the chain, and not GPU-certified by a chain match:

- the 8 frozen eval episodes of the blank mind and the 8 frozen eval episodes of the trained mind;
- the eval reward sums −142 and 230;
- `apply_terminal`, which the bandit life does not call;
- other worlds.

If the chain matches, the measured claim is the 20 training receipts. Eval stays CPU-only. A chain match is not rewritten as a GPU measurement of eval.

## Bridge gate

`cuInit` must return 0 and the device count must be at least 1. Otherwise the run stops, prints BRIDGE DOWN, and takes no device number.

The GPU run holds `/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock`.

## Anchor

Before the GPU launch, the CPU re-runs first-life through the dianoia crate: bandit, seed 1, 20 sessions, 8 evals. The chain root must equal `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`, the chain SHA-256 must equal `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`, and `to_bytes` must be 2445 bytes. If any differs, K-ANCHOR fires and the GPU arm is not interpreted.

## GPU arm

The kernel is rebuilt with `nvcc -arch=sm_89` after this pre-registration is hashed. Launch: 1 block, 1 thread. The life is recomputed from a blank mind on every launch. 100 launches.

Launch 1 is compared with the CPU crate `to_bytes` image and with the recorded root. Every later launch is compared byte-for-byte with launch 1 on the chain root and on the full `to_bytes` image.

Each of the 20 receipts is compared separately: row bytes and chain head, GPU launch 1 versus the CPU crate.

## Kills

- **K-BITIDENT.** The replay fails bit-identical if any of the 100 launches differs bitwise from launch 1 on the chain root or on the `to_bytes` image, or if launch 1 differs bitwise from the CPU crate on the chain root, on the `to_bytes` image, or on any of the 20 receipt rows or heads. One such event fails the arm. A divergent launch or a CPU disagreement fails bit-identical.
- **K-ANCHOR.** If the CPU crate re-run does not reproduce the recorded chain root, chain SHA-256, and 2445-byte `to_bytes` image, the experiment stops before interpreting the GPU arm.
- **K-WHOLE-LIFE.** The whole-life cross-device claim for this bandit chain holds only if K-BITIDENT does not fire, the GPU `to_bytes` image equals the CPU crate image, and the GPU root equals `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`. Otherwise the claim stays unmeasured, or the kill fires if the GPU ran and disagreed.

## What a pass is allowed to say

If K-WHOLE-LIFE holds, the measured sentence is: on this RTX 4050, the GPU kernel reproduced the CPU dianoia receipt chain of the first-life bandit, same root, same `to_bytes`, 20/20 receipts, 100 launches, 0 divergent launches.

The sentence that stays unmeasured even after a pass: GPU eval of the frozen mind, and replay on a second physical machine.

## Reporting

Every rate carries its numerator and its denominator. Divergent launches / 100 beside agreeing launches / 100. Receipt agreement as matching receipts / 20. Byte agreement as matching bytes / compared bytes. A negative is a deliverable. No consciousness claim.
