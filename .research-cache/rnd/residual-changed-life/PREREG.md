# PREREG — residual changed life (2026-12-31)

Lane: residual-balance. Status: frozen before any life in this battery
is run. The kill text is not to be edited after the first life run. A
negative is a deliverable.

This freeze is grok10 Rank 5 from
`IDEATE-UNDERDETERMINED-FRONTIER.md` section 3, read with
`RESIDUAL-BOUNDARY-AND-REFRAME.md`. The previous batteries changed a
decision receipt and left the mind's action and learning path
unchanged. K-L3 and K-C2 stay fired. This battery does not re-score
those kills. It asks whether the same two-number residual changes a
measured life when Abstain feeds back into the next step and the
learning update.

## Object, unchanged

- `balance`: grid margin of the unique leader, in units of
  `SCORE_QUANTUM` 16. Zero when the grid leader is not unique.
- `doubt`: other legal actions sharing the best grid score. Zero when
  the grid leader is unique.
- `Attract` when `balance > doubt` and the grid leader is unique.
- `Abstain` when `doubt >= balance` and at least two legal actions
  exist.
- `Ground` when fewer than two legal actions exist.

Raw decision: the unique maximum raw score, else raw-open.
Residual decision: the unique grid leader on Attract, open on Abstain.

## Policies, frozen

Three policies. Same seeds, same worlds, blank mind at the start of
each life.

- **P.** Published policy. Grid argmax, SplitMix64 tie-break. Residual
  is receipted. The taken action is the published action. Every step
  calls `learn_step`.
- **R.** Residual policy. On Attract or Ground, take the published
  action and learn. On Abstain, withhold the learning update and take
  the declared explore action.
- **T.** Cheap policy. Withhold and explore on raw ties only. Ignore
  balance and doubt. On a step that is not a raw tie, take the
  published action and learn.

Declared explore action, frozen, used by both R and T:

- If the raw winner is unique, the lowest-index legal action that is
  not that winner.
- If there is no unique raw winner, the lowest-index legal action that
  is not the published action.
- If no such action exists, the published action. The update is still
  withheld.

Withhold means: do not call `learn_step`, do not record the step on
the eligibility trace, and do not apply terminal credit for that step.
The world still receives the taken action. The immediate reward is
still added to the train-reward sum. `facet.steps` advances only on
learned steps, because `learn_step` is the published increment.

Eval uses the published policy, `learn: false`, on 8 episodes numbered
`100000 + i`, world seed equal to the mind seed. Eval reward is the
sum of those 8 episode rewards. Baseline eval of the blank mind is
printed beside trained eval.

## Life objects

A life is the trained mind after 20 sessions.

- Chain root: LIFE1 receipt chain, genesis `first-life/v1`, one
  receipt per training session, same payload as first-life.
- Identity: `Mind::identity_hex` after training.
- Concepts: `Mind::concept_count` after training.
- Action trace: the sequence of taken action indices.

P on published bandit seed 1 must reproduce chain root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`,
identity
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
19 concepts, and 1280 steps. A mismatch invalidates the instrument.
That check is not a kill retune.

A seed matters when R and P differ on chain root, or identity, or
concept count. Action-trace inequality is printed beside that bit.

## Constructed world, named from the public update rule

The constructed arm is included. The construction is frozen here,
before any split count is seen.

`near-tag-bandit`: 8 arms, 64 pulls, dense reward `+1` or `-1`,
published bandit observation bits, published lucky-arm draw, lucky
arms win with probability `3/4`, the other six with `1/4`. The world
name differs, so the facet id differs.

Action tags are not one-hot. Arms are paired `(0,1)`, `(2,3)`,
`(4,5)`, `(6,7)`. The even arm of pair `k` has tag `1 << (2k)`. The
odd arm has tag `(1 << (2k)) | (1 << (2k+1))`. The two tags differ by
one action bit.

From the public update rule: `score(a)` sums bit weights of the world
observation and that action's tag bits, plus active concept weights.
`WEIGHT_GAIN` is 8, so one unit of fixed-point log-odds is 8 score
units, one lattice step on the measured multiple-of-8 lattice. The
score gap between a near-tag pair includes the extra bit's weight.
A gap of 8 can place a unique raw winner and a rival in one
quantum-16 cell. Whether that event reaches 1/20 of scored steps is
unmeasured at freeze time. This desk does not invent a split
fraction.

This world is constructed for this probe. It is not a published
dianoia world.

Grid is omitted. Rank 5 named bandit seed 1, sequence seed 3, and one
constructed world. Grid lives are excluded beside the scheduled
worlds. Excluded worlds: 1.

## Battery, frozen

Mind seed equals world seed. 20 training sessions. Step cap
`min(200, max_steps)`. Exact feature mode. Each life and policy runs
in two independent processes.

| life | world | seeds | role |
|---|---|---|---|
| C | published bandit | 1, 2, 3, 4, 5, 6, 7, 8 | control family |
| S | published sequence | 1, 2, 3, 4 | previously-best family |
| N | near-tag-bandit | 1, 2, 3, 4 | constructed family |

Scheduled lives: 16. Scheduled policy-lives: 48. Kill lives: sequence
seeds 1–4 and near-tag seeds 1–4, count 8. Control lives: bandit
seeds 1–8, count 8, printed beside the kill lives and excluded from
the existential. Named control: bandit seed 1. Named previously-best
life: sequence seed 3.

## Bar, frozen

The non-trivial bar stays **1/20**. Justification: it is the bar
frozen in RESIDUAL-LOAD-BEARING and kept in RESIDUAL-CONTESTED-REGIME.
Rank 5 names the same bar for Abstain density. The bar is not lowered
because contested bandits scored 7/1280.

Two fractions use that bar, and they are different objects:

- Abstain fraction = Abstain steps / scored steps, on the R life.
- Seed-change fraction = kill seeds where R and P differ on chain
  root, identity, or concepts, divided by 8.

A fraction above 0 and below 1/20 is thin. Thin is not load-bearing.

## Kill, frozen

The residual-policy claim is **NOT-SUPPORTED** unless every line
holds on at least one kill life. One failed line on every kill life
is enough. Control lives are printed and excluded from that
existential.

- **K-REPLAY.** Any policy-life chain fails to replay byte-exactly
  across two processes. Print both SHA-256 digests and both byte
  lengths. Scheduled replays: 48 residual chains, and 48 life roots.
- **K-ABSTAIN.** On a kill life, R Abstain is all or none of the
  scored steps. The existential requires at least one kill life where
  Abstain is neither all nor none.
- **K-THIN.** Abstain fraction on the R life is strictly below 1/20.
  Withholding cannot be load-bearing if the residual almost never
  fires. Print each R Abstain fraction with its scored-step
  denominator. The existential requires at least one kill life at or
  above 1/20.
- **K-REWARD.** R eval reward is not strictly greater than P eval
  reward. The existential requires at least one kill life where R
  eval is strictly greater than P eval.
- **K-CHEAP.** T matches R on eval reward, and T's withhold set
  agrees with R's Abstain set on at least 0.95 of shared scored
  steps. Shared scored steps are `(session, step)` pairs scored by
  both lives. Steps scored by only one life are excluded and printed
  beside the shared count. The cheaper raw-tie object wins on that
  life. The existential requires at least one kill life where K-CHEAP
  does not hold.
- **K-TRAJ.** R and P produce identical action traces. Then the
  declared explore action did not change the taken actions. The
  existential requires at least one kill life whose action traces
  differ.
- **K-LIFE.** R and P produce the same chain root, the same identity,
  and the same concept count. Then the residual did not change the
  life. The existential requires at least one kill life where the
  life diverges. Print the seed-change fraction with denominator 8.

If no kill life clears every line, the claim is NOT-SUPPORTED. A
life that changes and still loses K-REWARD or K-CHEAP is reported as
a changed life that did not buy the residual-policy claim.

Old kills K-L3 and K-C2 are not re-scored.

## Calibration, printed, not a kill arm

On R Abstain steps, print the count, the immediate-reward sum of the
taken explore action, and the count of those steps that had a unique
raw winner. Counterfactual regret of the withheld raw winner is
`CouldNotLook`: that action was not applied to the world.

## Not claimed

N6. A society. That a withheld action is understanding. That
`InsufficientEvidence` was emitted by a recognition run. That qthe
2.0.0 is linked. GPU replay. A second machine. Quantum 32 as a kill
arm. A retune of K-L3 or K-C2. Consciousness, self, or alive.
