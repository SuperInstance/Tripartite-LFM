# PRE-REGISTRATION — whole-life GPU replay v2

Written 2026-12-31 before any device number of this experiment was taken. The kills below are frozen. A fired kill stays fired. The only permitted post-run edits are filling in measured numbers, appending the outcome, and recording an instrument failure.

## What is already known

- WHOLE-LIFE-GPU-REPLAY certified the first-life bandit receipt chain on this RTX 4050: 20/20 receipts, 100/100 launches, root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`, chain SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`, 2445 bytes. That note left four legs CPU-only: frozen eval of the blank mind (reward −142), frozen eval of the trained mind (reward 230), the concept-referential tally 1240/1280, and `apply_terminal`, which the bandit life never calls.
- The integer island licenses arithmetic. It does not license re-ordering. This experiment pins iteration order below and treats any reordering as a failed port.
- Before this pre-registration was hashed, and before any GPU launch of this experiment, the CPU crate re-ran both lives. Those CPU numbers are the anchors. They are not device numbers.

CPU crate anchors, measured before this hash:

Bandit, `LifeConfig::bandit()`, seed 1, 20 sessions, 8 evals:

- chain root `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`
- chain SHA-256 `6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48`
- `to_bytes` 2445 bytes
- identity before `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7`
- identity after `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`
- steps 1280, concepts 19
- blank frozen eval sum −142, episodes in order −16, −12, −24, −18, −26, −16, −20, −10
- trained frozen eval sum 230, episodes in order 42, 30, 22, 22, 22, 36, 20, 36
- concept-referential 1240/1280
- `apply_terminal` calls 0, because bandit `terminal_is_outcome` is false

Grid, explicit `LifeConfig { world: "grid", seed: 1, sessions: 20, evals: 8 }`. first-life records no grid golden. These anchors are this experiment’s CPU crate run:

- chain root `e6eb34103b89dc9f4fb7b5360f33462fcc8a4eb58a385c24a76d6bdbff321e9b`
- chain SHA-256 `7e02ddca366ad2e7ba01e4f891ed1d7bb75e991dd610ba34cf06d81b88bb15bb`
- `to_bytes` 2445 bytes
- identity before `a0d182b15229e52934631bf518c34d13fb8047340354008e42f6c9c8d505d7d7`
- identity after `06ffcf754a6154fa28fb81ed3be0beedd260669bccf9e16ea8c02708cbb46c1e`
- steps 153, concepts 21
- blank frozen eval sum −55, episodes in order −14, −3, −3, −14, −3, −12, −3, −3
- trained frozen eval sum 254, episodes in order 38, 38, 38, 38, 38, 38, −12, 38
- concept-referential 74/153
- training sessions whose last reward is nonzero: 19/20. Session 1 ends on the step cap with reward 0, so `apply_terminal` is not called there. Expected `apply_terminal` calls on the grid training life: 19. Eval does not call `apply_terminal`, because eval is frozen.

Grid constants ported from dianoia-worlds 0.2.0 source, not from the stale comment: `COLS=4`, `ROWS=4`, `TRAPS=1`, goal reward 33, trap reward −15, step cap 24. World id is `world_id("grid", 0, [4, 4, 1])`, layout-independent. Non-terminal steps pay the shaped reward +1 or −1. `learn_step` runs on those rewards. `apply_terminal` runs only when the session is learning, the world declares the terminal an outcome, and the terminal reward is nonzero.

## Scope, frozen here

The GPU kernel is one thread, integer only. Each launch recomputes, from a blank mind:

1. the bandit life, including the 8 frozen eval episodes of the blank mind, the 20 learned training sessions, the concept-referential tally over those training steps, and the 8 frozen eval episodes of the trained mind;
2. the grid life, the same shape, which is the other world and the `apply_terminal` arm.

Eval clones the mind for each episode. Bandit eval world seed is 1; episode id is `100000+i`. Grid eval world seed is `1 + 1000000 + i*13`; episode id is `100000+i`. Frozen means `learn: false`: no eligibility record, no `learn_step`, no `apply_terminal`.

A receipt is GPU-certified only if its row bytes and its chain head, as stored in the GPU `to_bytes` image, equal the CPU crate image.

Sequence, ttt, and chess stay outside this experiment. A pass on bandit and grid is not a claim about those worlds.

## Iteration order, pinned

The port keeps source order. The orders that decide the bytes are:

- legal actions scored in index order `0 .. count-1`;
- active concepts collected in admission order;
- `set_bits` in increasing bit index;
- salient world bits sorted by absolute weight descending, then index ascending, then truncated to 3;
- action bits sorted ascending, then truncated to 8;
- candidate pairs: salient × action bits, then salient pairs with `i < j`;
- `admit_pass` in touched order;
- bit-weight refresh in `set_bits` order;
- eligibility lists append in record order; when a list exceeds 2048, the oldest prefix is dropped and the newest entries stay;
- `apply_terminal` walks eligibility bits in recorded order, refreshes first-seen bits in first-seen order, walks concepts in recorded order, replays moves in recorded order, and admits unique slots in first-touch order;
- training sessions `0 .. 19`;
- eval episodes `0 .. 7`, each from a fresh clone;
- concept-referential counted in session order, then step order. A step counts when its reason contains the substring `concept`.

## Bridge gate

`cuInit` must return 0 and the device count must be at least 1. Otherwise the run stops, prints BRIDGE DOWN, and takes no device number.

The GPU run holds `/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock`.

## Anchor

Before the GPU launch, the CPU crate re-runs both lives again. Bandit root, SHA-256, 2445-byte image, eval sums −142 and 230, and tally 1240/1280 must match the recorded bandit life. Grid root, SHA-256, 2445-byte image, eval sums −55 and 254, and tally 74/153 must match the CPU anchors written above. If any differs, K-ANCHOR fires and the GPU arm is not interpreted.

The C host port must match the CPU crate on both chain images before the GPU arm is interpreted. A C-versus-crate disagreement is an instrument failure. The GPU is not launched to paper over it.

## GPU arm

The kernel is rebuilt with `nvcc -arch=sm_89` after this pre-registration is hashed. Launch: 1 block, 1 thread. 100 launches. Each launch recomputes both lives from blank minds.

Launch 1 is compared with the CPU crate on both chain images, both roots, both eval sums, both per-episode eval rewards, both concept-referential tallies, and the grid `apply_terminal` call count. Every later launch is compared with launch 1 on those same outputs.

## Kills

- **K-ANCHOR.** If the CPU crate re-run does not reproduce the bandit anchors or the grid anchors written above, the experiment stops before interpreting the GPU arm.
- **K-BITIDENT.** The replay fails bit-identical if any of the 100 launches differs from launch 1 on either chain root, either `to_bytes` image, either eval sum, either concept-referential tally, or the grid `apply_terminal` call count, or if launch 1 differs from the CPU crate on either chain root, either `to_bytes` image, any of the 20 receipt rows or heads of either chain, either eval sum, any of the 8 blank or 8 trained eval episode rewards of either world, either concept-referential tally, or the grid `apply_terminal` call count. One such event fails the arm.
- **K-EVAL.** The frozen-eval claim holds only if the GPU blank bandit eval sum equals −142 and the GPU trained bandit eval sum equals 230, and each of those 16 episode rewards equals the CPU crate episode reward. Otherwise the eval legs stay CPU-only, or the kill fires if the GPU ran and disagreed.
- **K-TALLY.** The concept-referential claim holds only if the GPU bandit tally equals 1240/1280.
- **K-TERMINAL.** `apply_terminal` coverage holds only if the grid training life calls `apply_terminal` 19 times, the bandit training life calls it 0 times, and the grid chain matches the CPU crate. A matching grid chain with a zero call count is an instrument failure.
- **K-OTHER-WORLD.** The other-world claim holds only if the GPU grid `to_bytes` image equals the CPU crate image and the GPU grid root equals `e6eb34103b89dc9f4fb7b5360f33462fcc8a4eb58a385c24a76d6bdbff321e9b`.
- **K-V2.** The widened life-replay claim holds only if K-BITIDENT, K-EVAL, K-TALLY, K-TERMINAL, and K-OTHER-WORLD all hold, and K-ANCHOR did not fire.

## What a pass is allowed to say

If K-V2 holds, the measured sentence is: on this RTX 4050, the sequential integer kernel reproduced the bandit receipt chain, the bandit frozen eval rewards −142 and 230, the bandit concept-referential tally 1240/1280, the grid receipt chain, and 19 grid `apply_terminal` calls, 100 launches, 0 divergent launches.

The sentence that stays unmeasured even after a pass: sequence, ttt, chess, and replay on a second physical machine.

## Reporting

Every rate carries its numerator and its denominator. Divergent launches / 100 beside agreeing launches / 100. Receipt agreement as matching receipts / 20 for each world. Eval agreement as matching episode rewards / 8, and matching sums / 1. Concept-referential as counted steps / total steps. `apply_terminal` as calls / expected calls. Byte agreement as matching bytes / compared bytes. A negative is a deliverable. No consciousness claim. No throughput claim.
