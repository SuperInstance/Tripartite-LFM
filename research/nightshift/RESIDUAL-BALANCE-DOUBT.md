# Residual balance and doubt — two-number object on a developing life

**Date:** 2026-12-31. **Lane:** residual-balance. **Status:** prototype
and bounded probe. A negative is a deliverable.

Labels: `[measured]` a count or hash from this desk; `[verified-by-fetch]`
a README or recorded note read for this task or already banked in the
frontier scout; `[inferred]` reasoned from those facts; `[design]` frozen
before the run. Two-number law: every rate prints its denominator, and
every exclusion prints beside the scheduled count. No sentence here is a
consciousness claim. "Life" is the recorded first-life bandit run.

## 0. Verdict

**The residual can be named, receipted, and replayed. The frozen kill
does not fire. The understanding bought on this life is thin.**
`[measured]`

A sidecar watched the first-life bandit mind, seed 1, 20 sessions, and
wrote one two-number residual per decision. The life chain root stayed
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`.
Two processes wrote the same residual chain: 1280 rows, 56320 bytes,
SHA-256 `bc9dea201bb9ace99bf3bf95b46748320bf86c5ac8acb58c17a66da9475bd8b1`.
`[measured]`

Abstain occurred on **2/1280** scored steps. Attract occurred on
**1278/1280**. Ground occurred on **0/1280**. Both Abstain steps are the
opening of session 0. After step 1, every scored step is Attract.
`[measured]`

The frozen kills K-R1 through K-R5 do not fire. Three limits sit beside
that score:

- K-R3, as frozen, cannot fire. Within-cell slack leaves every rival on
  its grid point, so a unique grid leader stays unique. Overturns
  **0/1278**. `[inferred]`
- On this life the grid-tie bit equals the raw-tie label on **1280/1280**
  steps. A diagnostic noul that equals 500 on a grid tie agrees with the
  raw-tie label on **1280/1280**. The residual Abstain agrees on
  **1280/1280**. `[measured]`
- The open split required by K-R4 is present and thin: unknown **1/1280**,
  contested **1/1280**, settled **1278/1280**. `[measured]`

This is a receipt of an underdetermined residual. It is a small purchase
of understanding on one easy life.

## 1. What was asked

The frontier scout hypothesized that the next discovery is the
underdetermined residual of a developing integer life, named and
replayed as balance and doubt, with Abstain as the constructible
failure. The scout set that object against a JEPA latent and a hosted
Jev `noul`. `[design]` RESEARCH-FRONTIER-DEEP-SCOUT §7.

qthe 2.0.0 keeps "not known yet" distinct from zero. One byte holds a
weight. Ground, Attract, Repel, and Abstain are the four ways. A vote
prints balance beside doubt. The verdict is settled only when balance
is larger than doubt. Certain does not mean right. `[verified-by-fetch]`
qthe 2.0.0 README, sha256
`c5193f785e77ddad3619544e08bc295eb9be7877cbb5249a188b9a1ce8dfad30`.

The hosted judge cannot honestly abstain. Calibration wave-74:
jev-latest against a 3-auditor majority **6/10**, bar **≥ 0.7**, FAIL.
jev-lab empty-state launder **0.99**, spread **0.000**. jev-lattice
re-ask flips **50%** within **0.02** of a **0.9** bar. `[verified-by-fetch]`
as banked in the frontier scout from JEV-CALIBRATION-74, jev-lab, and
jev-lattice.

The exact-substrate thesis spends learned capacity on the residual: the
determined part is enforced by construction, and the underdetermined
part is what remains to be learned. `[design]`
THE-EXACT-SUBSTRATE-THESIS.

## 2. The object

The prototype is a sidecar. The mind still scores in integers, quantizes
by `SCORE_QUANTUM` 16, and breaks a grid tie with SplitMix64. The
sidecar reads the scored legal actions and writes one residual. It does
not change the action. `[design]` PREREG.

| field | meaning on this prototype |
|---|---|
| `balance` | grid margin of the unique leader over the runner-up, in units of 16. Zero when the grid leader is not unique. |
| `doubt` | number of other legal actions that share the best grid score. Zero when the grid leader is unique. |
| `verdict` | `Attract` when `balance > doubt` and the grid leader is unique. `Abstain` when `doubt >= balance` and at least two legal actions exist. `Ground` when fewer than two legal actions exist. |
| `evidence_mass` | `pos+neg` on the set bits of the decided observation, plus `pos+neg` of concepts active on the chosen action. |
| `open_kind` | `settled` on Attract. `unknown` on Abstain with evidence mass 0. `contested` on Abstain with evidence mass above 0. |

The qthe rule used here: a verdict is settled only when balance is
larger than doubt. Abstain is a first-class verdict. A tie stays a tie.
`[design]`

This residual is an analogy to the qthe vote. The crate `qthe` 2.0.0 is
not a dependency. The verdict set on this prototype is Ground, Attract,
and Abstain. Repel is unused. Doubt here is a count of tied grid
leaders. It is not qthe's sum of missing weights. `[measured]` from
`Cargo.toml` and `src/lib.rs`.

Each row is 44 bytes, magic `RBD1`. On this life a stranger who reads
only `balance` and `doubt` recovers the verdict on **1280/1280** rows:
Abstain when `doubt >= balance`, Attract otherwise. Ground did not
occur, so the Ground case of balance 0 and doubt 0 was not tested on
the life. `[measured]`

### Recognition classes

first-life `ClaimClass` is documented as the recognition-cert
vocabulary: `VoiceRecognized`, `GenericPreference`,
`InsufficientEvidence`. `InsufficientEvidence` is "too little evidence
to classify", and `recognize` emits it when `total_steps == 0`.
`[measured]` first-life `src/lib.rs`. The recognition-cert GitHub repo
was HTTP 404 on the frontier scout. `[verified-by-fetch]` that scout.

The mapping used here is `[design]`: `InsufficientEvidence` corresponds
to `Abstain`. Both are the constructible failure when the evidence does
not settle the claim. This probe did not call `recognize` and did not
emit a `ClaimClass`. The recorded life still has 1280 steps, so the
life-level first-life claim stays the recorded `VoiceRecognized`. Step
Abstain **2/1280** is a decision mark. It is a different object from
the life-level class.

### Exact substrate

On this life the determined part of a decision is a unique grid leader.
The underdetermined part is a grid tie. The residual names that split.
`[inferred]`

The thesis says the network learns the residual. This probe left the
learning rule unchanged. The mind updated from every pull, including
the two Abstain pulls. The residual was written beside the life. It was
not the training target. `[measured]` from the unchanged chain root,
and `[design]` for the thesis connection.

## 3. Pre-registration

The kill was frozen before the life run.

- First freeze sha256
  `3058d66f2e1dc630ea1a569d4198a4b06e1b551777db5a69823eb20ddf3e3729`,
  written at 2026-12-31T12:09:08Z. The first body was overwritten by
  the amendment. The hash file is the retained receipt.
- Amended freeze sha256
  `5690e5c1803275bebea2bbf2bb7a61e15a93444192df0183b623361c8a9571bf`.
  The amendment replaced a K-R5 arm that was the raw-tie label, so that
  arm could not fail. The amendment landed at 2026-12-31T12:10:22Z.
- The life summaries were written at 2026-12-31T12:10:34Z.
- The kill text was not edited after the run.

The life under test must reproduce chain root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`.
A different root invalidates the probe. `[design]`

## 4. The life that was watched

Recorded first-life bandit, from first-life RESULTS: seed 1, 20
training sessions, chain root `a07e1d71…`, identity
`a0d182b1…` → `41a07f86…`, 1280 steps, 19 concepts, eval reward
−142 → 230. `[measured]` first-life RESULTS, cited. This desk re-ran
the training loop inside the sidecar and matched the chain root, the
identity after, the 1280 steps, and the 19 concepts. Eval reward was
not re-measured on this desk. `[measured]`

The bandit has 8 arms and 64 pulls per session. `[measured]`
dianoia-worlds 0.2.0 `bandit.rs`.

The sidecar rebuilt the LIFE1 session payloads and the receipt-ledger
chain. Root match: true. `[measured]`

## 5. Measured residual

Two independent processes. Summaries identical. Chains identical.
`[measured]`

| quantity | value |
|---|---|
| life root match | true |
| identity after | `41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431` |
| concepts | 19 |
| total steps | 1280 |
| scored steps | 1280/1280 |
| Attract | 1278/1280 |
| Abstain | 2/1280 |
| Ground | 0/1280 |
| settled | 1278/1280 |
| unknown | 1/1280 |
| contested | 1/1280 |
| grid-tie disagreements | 0/1280 |
| Attract steps checked | 1278/1278 |
| within-cell overturns | 0/1278 |
| raw ties | 2/1280 |
| residual Abstain agrees with raw-tie label | 1280/1280 |
| laundered never-abstain noul agrees with raw-tie label | 1278/1280 |
| diagnostic `noul==500` agrees with raw-tie label | 1280/1280 |
| raw-margin diagnostic | 2/1280 |
| explore, by reason text | 1/1280 |
| Abstain and explore | 1/1280 |
| residual bytes | 56320 |
| residual SHA-256 | `bc9dea201bb9ace99bf3bf95b46748320bf86c5ac8acb58c17a66da9475bd8b1` |

The two Abstain rows, decoded from the chain: `[measured]`

| session | step | action | balance | doubt | open | evidence mass | grid tie | raw tie |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 4 | 0 | 7 | unknown | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 | 6 | contested | 128 | 1 | 1 |

Doubt 7 on step 0 means all 8 arms shared the best grid score. Doubt 6
on step 1 means 7 arms shared it. Step 2 is Attract, balance 192, doubt
0, evidence mass 192. The last step, session 19 step 63, is Attract,
balance 233, doubt 0, evidence mass 666688. Attract balance on this
life runs from 60 to 409, with 205 distinct values. `[measured]`

The mind still acted on both Abstain steps. Action 4, then action 0.
Abstain is the receipt verdict. The policy tie-break still chose.
`[measured]`

Explore, as printed by the probe from the reason text, is **1/1280**.
That one explore step is also an Abstain step. The other Abstain step
is not marked explore. Abstain **2/1280** and explore **1/1280** are
different counts. `[measured]`

## 6. Kill score

The hypothesis fails if any frozen kill holds. None of the five holds
on the frozen text. `[measured]`

**K-R1 does not fire.** The residual chain replayed byte-exactly across
two processes. Both digests
`bc9dea201bb9ace99bf3bf95b46748320bf86c5ac8acb58c17a66da9475bd8b1`.
Both lengths 56320. `[measured]`

**K-R2 does not fire.** Abstain is neither all nor none. Abstain
**2/1280**, Attract **1278/1280**, Ground **0/1280**. `[measured]`

**K-R3 does not fire, and the frozen arm cannot fire.** Overturns
**0/1278** beside Attract steps checked **1278/1278**. The frozen text
raises every rival by the largest amount that leaves that rival on its
own grid point, then recomputes the grid leader. `quantize` is
`div_euclid` by 16. That slack stays inside the cell, so every rival's
grid score is unchanged and the leader's score is unchanged. A unique
grid leader stays unique. The scout's K-R3 asked whether a settled
verdict is later overturned by filling an Abstain voice. That later
fill was not the frozen arm, and it was not run. `[inferred]`

**K-R4 does not fire.** The residual marked every grid tie as Abstain:
disagreements **0/1280**. The life contains settled **1278/1280**,
unknown **1/1280**, and contested **1/1280**. The frozen fire condition
is a zero among those three counts, or a grid-tie disagreement. Neither
happened. The open split is two steps at the start of the life.
`[measured]`

**K-R5 does not fire.** The raw-tie label is 1 when two or more legal
actions share the maximum raw score. Residual Abstain agrees with that
label on **1280/1280**. The laundered noul that cannot abstain predicts
open on **0/1280** steps and agrees on **1278/1280**. **1278 < 1280**,
so the cheaper never-abstain object does not match or beat the
residual. `[measured]`

Printed beside that kill, and excluded from it by the freeze:

- Diagnostic `noul==500` agrees with the raw-tie label on **1280/1280**.
  On this life that diagnostic equals the residual Abstain mark.
- The raw-margin rule is the raw-tie label. Hits **2/1280**.
- The quilt-jepa latent arm is excluded. This life has no latent.
  Excluded **1/1** scheduled latent arm.

The probe summary field `noul_raw_tie_hits` printed the diagnostic
**1280/1280**. The kill-arm agreement **1278/1280** was scored from the
chain after the run. The kill text was left as frozen.

## 7. What the pass does not buy

A pass on the frozen kill is compatible with a thin residual.

- After two opening ties, this bandit life never grid-ties again.
  Abstain **2/1280**. A life that abstains twice and then commits is
  the annealing story already printed in the dianoia policy comment:
  small weights sit inside one grid cell, then the weights leave the
  grid. `[verified-by-fetch]` dianoia-core 0.2.0 `policy.rs`, and
  `[measured]` on this residual.
- On this life, grid tie and raw tie are the same **2/1280** steps.
  The residual Abstain mark equals the raw-tie label on **1280/1280**.
  The unknown/contested split is the extra mark: mass 0, then mass 128.
- The laundered noul loses by the two tie steps. The gap is
  **2/1280**. A never-abstain confidence still names **1278/1280**
  steps correctly on the raw-tie label, because **1278/1280** steps
  are not raw ties.
- Attract balance never falls below 60 on this life. The settled
  decisions are wide on the quantum grid. Close settled calls were
  not observed. `[measured]`
- The sidecar did not install Abstain as a refusal to act. A stranger
  can see which receipts were open. The life still pulled an arm.

The steelman in the scout stands: a life that abstains often may look
honest and learn nothing, and a life that abstains twice may have
learned the bandit before the residual had more to say. This probe
measured the second case. `[inferred]`

## 8. Instrument

Prototype:
`.research-cache/rnd/residual-balance-doubt/`.

- `cargo test --offline --locked` on rustc 1.99.1: **4/4** unit tests.
- `cargo clippy --offline --locked --all-targets -- -D warnings`: clean.
- House MSRV 1.70 does not build this crate. `dianoia` 0.2.0 requires
  rustc 1.77. `[measured]`
- GPU unused. `.research-cache/z3-sm89/.gpu.lock` was not taken.
- Published crates used: dianoia 0.2.0, honest-core 0.1.2,
  plato-room-core 0.1, receipt-ledger 0.1.0. `publish = false`.

Evidence copied beside the crate: both run summaries, both residual
chains, the chain decode, the first-freeze hash, and the amended-freeze
hash.

## 9. Not claimed

- N6. A society. A changed policy. GPU replay of this residual.
- That the mind withheld an action when the residual abstained.
- That qthe 2.0.0 already sits inside dianoia, or that this prototype
  links the qthe crate.
- That certain means right.
- That `InsufficientEvidence` was emitted by a recognition run.
- That the network learned the residual.
- That K-R3 tested a later fill of an Abstain voice.
- That this bandit life is a hard world. Other worlds were not run.
- A second-machine replay. Both processes ran on this desk.

## 10. What a next probe would have to freeze

`[design]`, unrun.

A later kill would have to make K-R3 able to fire: fill the tied
actions, or move a rival across a grid boundary, and ask whether an
Attract verdict survives. It would also have to run a life where grid
ties and raw ties come apart, so the residual is not the raw-tie bit
under another name. And it would have to say whether Abstain withholds
the action or only marks the receipt. Those are new freezes. They are
outside this score.
