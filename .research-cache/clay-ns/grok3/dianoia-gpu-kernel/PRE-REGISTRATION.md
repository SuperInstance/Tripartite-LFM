# PRE-REGISTRATION — dianoia GPU integer kernel, first-life bandit

Written 2026-12-31 before any kernel of this experiment was compiled and before any device number of this experiment was taken. The kills below are frozen. A fired kill stays fired. The only permitted post-run edits are filling in measured numbers, appending the outcome, and recording an instrument failure.

## What is already known, and what is not

- first-life 0.1.1 records the bandit life, seed 1, 20 sessions, 8 evals: chain root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`, chain SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`, 2445 bytes, identity `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7` → `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`, 1280 steps, 19 concepts.
- CROSS-DEVICE-REPLAY measured the RTX 4050 integer arms L1–L7 equal to the CPU oracle, 0/100 divergent, GPU-vs-CPU 9/9. That run did not execute the mind on the GPU. K-LIFE-REPLAY stayed open. Whole-life GPU replay stayed unmeasured.
- GPU E3 measured INT8 MMA and integer reduction. Those kernels are not dianoia.
- dianoia 0.2.0 has no GPU kernel. This experiment builds one.

## Scope, frozen here

The kernel is a sequential integer replay of the recorded bandit life. One thread runs the life. The life is the training loop that produces the receipt chain: blank mind, 20 learned bandit sessions, session receipts, chain root.

Covered, because the chain depends on them:

- bandit observe, act, episode reseed, SplitMix64 world streams;
- bit evidence counters and log-odds weight refresh;
- candidate conjunction counting, candidate LLR, admission;
- concept evidence counters and concept weights;
- exact policy score, `div_euclid` by 16, SplitMix64 tie-break;
- closed-grammar reasons, salted commitments, transcript digest;
- canonical mind bytes and identity digest;
- LIFE1 session payload, RCPT1 receipt row, receipt-ledger chain.

Not covered, and not claimed:

- eval episodes (frozen scoring). Eval reward does not enter the chain. The chain root is the whole-life check.
- `apply_terminal`. The bandit declares `terminal_is_outcome` false, so the recorded life never calls it.
- other worlds: grid, sequence, ttt, chess.
- the ternary policy head. The recorded life uses the exact head.
- a second physical machine.

If the faithful port cannot be made to match the CPU crate on the host, the GPU run is not interpreted as a life replay. A scoped counter kernel is then a separate, smaller claim, and the note says what it covers. That fallback is not a silent substitute for the chain-root check.

## Bridge gate

`cuInit` must return 0 and the device count must be at least 1. Otherwise the run stops, prints BRIDGE DOWN, and takes no device number.

## Anchor

Before the GPU launch, the CPU re-runs first-life through the dianoia crate: bandit, seed 1, 20 sessions, 8 evals. The chain root must equal `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` and the chain SHA-256 must equal `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`. If either differs, K-ANCHOR fires and the GPU arms are not interpreted.

## Oracles

- Rust oracle: `first_life::run_life` and the dianoia 0.2.0 session loop. This is the CPU dianoia run.
- C oracle: a host reimplementation of the same bandit life, compiled with gcc, integer only.
- If the C oracle and the Rust oracle disagree on the chain root, the chain bytes, the identity before, the identity after, the step count, or the concept count, that disagreement is an INSTRUMENT FAILURE. It is not a pass and not a kill. The GPU result is not interpreted until the host oracles agree, or the disagreement is recorded and the life claim stays unmeasured.

## GPU arm

The CUDA program is compiled with `nvcc -arch=sm_89`. The kernel runs the same life function as the C oracle. The launch is 1 block, 1 thread. The life is recomputed from a blank mind on every launch. 100 launches.

Launch 1 is compared byte-for-byte with the CPU oracles on:

- chain root, 32 bytes;
- chain image, 2445 bytes;
- identity before, 32 bytes;
- identity after, 32 bytes.

Every later launch is compared byte-for-byte with launch 1 on those same outputs.

The recorded chain root `a07e1d71…` is the whole-life check. A GPU chain root equal to that value, with the chain bytes equal to the CPU chain, is the measurement that the life replayed on the GPU. A match on counters alone is not that measurement.

## Kills

- **K-BITIDENT.** The life fails bit-identical if any of the 100 launches differs bitwise from launch 1 on chain root, chain bytes, identity before, or identity after, or if launch 1 differs bitwise from the C oracle on any of those outputs, or if launch 1 differs bitwise from the Rust oracle on any of those outputs. One such event fails the arm. A divergent launch or a CPU disagreement fails bit-identical.
- **K-ANCHOR.** If the CPU crate re-run does not reproduce the recorded chain root and chain SHA-256, the experiment stops before interpreting the GPU arm.
- **K-LIFE-REPLAY.** The whole-life cross-device claim holds only if the GPU execution reproduces chain root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e` and the 2445 chain bytes of the CPU crate run, and K-BITIDENT does not fire. Otherwise K-LIFE-REPLAY stays open, or fires if the GPU ran and disagreed. A pass on the earlier L1–L7 primitives does not retire this kill.

## What a pass is allowed to say

If K-BITIDENT does not fire and the GPU chain root equals `a07e1d71…`, the measured sentence is: on this RTX 4050, one GPU execution path of the first-life bandit mind reproduced the CPU dianoia chain root and the 2445 chain bytes, 100 launches, 0 divergent launches.

The sentence that stays unmeasured even after a pass: replay of this life on a second physical machine, and replay of any world other than this bandit life.

## Reporting

Every rate carries its numerator and its denominator. Divergent launches / 100 beside agreeing launches / 100. Byte agreement as matching bytes / compared bytes. A negative is a deliverable. No consciousness claim.
