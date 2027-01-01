# Residual changed life — Abstain that feeds back into the next step

**Date:** 2026-12-31. **Lane:** residual-balance. **Status:** frozen
battery, run once. A negative is a deliverable.

Labels: `[measured]` a count or hash from this desk; `[design]` frozen
before the run; `[inferred]` reasoned from those counts. Two-number
law: every rate prints its denominator, and every exclusion prints
beside the scheduled count. No sentence here is a consciousness claim.
"Life" is one integer training run of a published or constructed
world.

## 0. Verdict

**The residual policy changes the life on 16/16 scheduled seeds, and
on 8/8 kill seeds. The residual-policy claim is NOT-SUPPORTED.**
`[measured]`

A seed matters when R and P differ on chain root, identity, or
concept count. That bit is true on every scheduled seed. Action
traces differ on **16/16**. Kill-seed change fraction **8/8**.
Scheduled-seed change fraction **16/16**. Both sit above the frozen
bar **1/20**.

The changed life is the never-learn life. On every R life, Abstain
is all of the scored steps: **1280/1280** on bandit and near-tag,
**2560/2560** on sequence. Concepts stay **0**. Trained eval equals
the blank-mind baseline on **16/16**. T produces the same chain
root, the same identity, the same concept count, and the same action
trace as R on **16/16**. Residual receipt chains of R and T still
differ, because the policy byte differs.

K-REPLAY does not fire. Replay mismatches **0/48** residual chains
and **0/48** life roots. K-ABSTAIN fires: Abstain is all of the
scored steps on every kill life, **8/8**. K-REWARD fires: R eval is
strictly below P eval on every kill life, **8/8**. K-CHEAP fires: T
matches R eval, and T withhold agrees with R Abstain on **1.0** of
shared scored steps, on every kill life, **8/8**. K-THIN, K-TRAJ,
and K-LIFE do not fire. The existential requires one kill life that
clears every line. Kill lives that clear every line: **0/8**.

This is a changed life that did not buy the residual-policy claim.
`[measured]` the counts. `[inferred]` the never-learn reading: the
blank mind opens in a raw tie, withhold keeps the scores tied, and
the cheap raw-tie policy walks the same path.

## 1. What the previous batteries left open

RESIDUAL-LOAD-BEARING left the mind's action unchanged. Best
outcome-change **25/2560** on sequence seed 3. **25/2560 < 1/20**.
K-L3 fired. RESIDUAL-CONTESTED-REGIME asked whether equal and
near-tied rewards would raise that fraction. Best contested
outcome-change **7/1280** on flat seed 4. **7/1280 < 1/20**. K-C2
fired. Both batteries wrote the residual beside the life. The
taken action stayed the published action. `[measured]` those notes.

RESIDUAL-BOUNDARY-AND-REFRAME replayed the 24 lives already scored.
Best split **25/2560**. Best near-tie **43/2560**. Both below
**1/20**. `[measured]` that note.

K-L3 and K-C2 stay fired. This battery does not re-score them.
Rank 5 asks whether the same two-number residual changes a measured
life when Abstain feeds back into the next step and the learning
update. `[design]` `IDEATE-UNDERDETERMINED-FRONTIER.md` Rank 5,
sha256
`a89ad6576f711c9c66b64822d7d21b3f38d6244f8a27046dacf601fbec566ec3`.

## 2. The acting freeze

The residual object is unchanged. `[design]`

- `balance`: grid margin of the unique leader, in units of
  `SCORE_QUANTUM` 16. Zero when the grid leader is not unique.
- `doubt`: other legal actions sharing the best grid score. Zero
  when the grid leader is unique.
- `Attract` when `balance > doubt` and the grid leader is unique.
- `Abstain` when `doubt >= balance` and at least two legal actions
  exist.
- `Ground` when fewer than two legal actions exist.

Three policies, same seeds, same worlds, blank mind at the start of
each life. `[design]`

- **P.** Published policy. Grid argmax, SplitMix64 tie-break.
  Residual receipted. Taken action is the published action. Every
  step calls `learn_step`.
- **R.** Residual policy. On Attract or Ground, take the published
  action and learn. On Abstain, withhold the learning update and
  take the declared explore action.
- **T.** Cheap policy. Withhold and explore on raw ties only.
  Ignore balance and doubt.

Declared explore action, used by both R and T: if the raw winner is
unique, the lowest-index legal action that is not that winner; if
there is no unique raw winner, the lowest-index legal action that is
not the published action; if no such action exists, the published
action. The update is still withheld.

Withhold means: skip `learn_step`, skip the eligibility record, and
skip terminal credit for that step. The world still receives the
taken action. Immediate reward still enters the train-reward sum.

Eval uses the published policy, `learn: false`, on 8 episodes
numbered `100000 + i`.

A life is the trained mind after 20 sessions. Chain root is the
LIFE1 receipt chain, genesis `first-life/v1`. Identity is
`Mind::identity_hex`. Concepts is `Mind::concept_count`. Action
trace is the sequence of taken action indices.

### Constructed world

`near-tag-bandit` copies published bandit rewards, observation bits,
and the lucky-arm draw. Action tags of each even/odd pair differ by
one bit. The world name differs, so the facet id differs. This world
is constructed for this probe. It is not a published dianoia world.
`[design]`

Grid is omitted. Excluded world families: **1**. Rank 5 named
bandit seed 1, sequence seed 3, and one constructed world. This
freeze also schedules the rest of the published bandit and sequence
seeds used by the previous batteries, so the seed-change fraction
has a printed denominator.

## 3. Pre-registration

- Freeze sha256
  `0c67c342ca37f14e38ff50abbc2d93dfd43c08a0c37cc2f0e932e2d6e40ac298`,
  hashed at 2026-12-31T18:38:17Z.
- The first life process started at 2026-12-31T18:39:31Z.
- The battery finished at 2026-12-31T18:39:34Z.
- The kill text was not edited after the run.

The bar stays **1/20**. Justification: it is the bar frozen in
RESIDUAL-LOAD-BEARING and kept in RESIDUAL-CONTESTED-REGIME. Rank 5
names the same bar for Abstain density. The bar was not lowered
because contested bandits scored **7/1280**. `[design]`

Two fractions use that bar, and they are different objects:

- Abstain fraction = Abstain steps / scored steps, on the R life.
- Seed-change fraction = kill seeds where R and P differ on chain
  root, identity, or concepts, divided by **8**.

A fraction above 0 and below 1/20 is thin. Thin is not
load-bearing.

Scheduled lives: **16**. Bandit seeds 1–8, count **8**, control
family, printed beside the kill lives and excluded from the
existential. Sequence seeds 1–4 and near-tag seeds 1–4, count
**8**, kill lives. Scheduled policy-lives: **48**. Each policy-life
ran in two independent processes.

The residual-policy claim is **NOT-SUPPORTED** unless every frozen
line holds on at least one kill life. `[design]`

- **K-REPLAY.** Any policy-life chain fails to replay byte-exactly
  across two processes.
- **K-ABSTAIN.** On a kill life, R Abstain is all or none of the
  scored steps. The existential requires at least one kill life
  where Abstain is neither all nor none.
- **K-THIN.** Abstain fraction on the R life is strictly below
  1/20. The existential requires at least one kill life at or
  above 1/20.
- **K-REWARD.** R eval reward is not strictly greater than P eval
  reward. The existential requires at least one kill life where R
  eval is strictly greater than P eval.
- **K-CHEAP.** T matches R on eval reward, and T's withhold set
  agrees with R's Abstain set on at least 0.95 of shared scored
  steps. The existential requires at least one kill life where
  K-CHEAP does not hold.
- **K-TRAJ.** R and P produce identical action traces. The
  existential requires at least one kill life whose action traces
  differ.
- **K-LIFE.** R and P produce the same chain root, the same
  identity, and the same concept count. The existential requires
  at least one kill life where the life diverges.

## 4. Instrument check

P on published bandit seed 1 reproduced chain root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`,
identity
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
**19** concepts, **1280** steps, train reward **718**, eval
**-142** then **230**. `published_bandit_match` is true. A mismatch
would have exited 2. `[measured]`

P sequence seed 1 identity
`c3cf72d20bd850ed95cb112dd244bb9d32c7d53457e3905c938419ae05131ef4`,
**148** concepts, train reward **-1248**, matches the previous
load-bearing summary. P sequence seed 3 identity
`903a541d26d8d0e3b73c6c7ec1728a0350285dc7e41b56149304a197135e16df`,
**159** concepts, train reward **-1332**, Abstain **87/2560**, raw
ties **62/2560**, split **25/2560**, matches that same previous
life. P residual chains use the `RCL1` 56-byte row, so those chain
shas differ from the previous `RLB1` shas. `[measured]`

P withhold is **0** on every scheduled life. P action-changed is
**0** on every scheduled life. Ground is **0** on every
policy-life. Scored steps equal total steps on **48/48**.
`[measured]`

Unit tests **10/10**. Clippy `-D warnings` clean. Crate
`residual-changed-life` 0.1.0, `publish = false`, rust-version
1.77, depends on dianoia 0.2.0. `[measured]` this desk.

## 5. Does the residual change the life

Yes. R and P differ on chain root, identity, and concept count on
**16/16** scheduled seeds, and on **8/8** kill seeds. Action traces
differ on **16/16**. `[measured]`

On every R life, concepts are **0**, and trained eval equals the
blank baseline. P concepts stay positive. P eval is strictly above
R eval on **16/16**. `[measured]`

| life | role | P concepts | R concepts | P eval | R eval | T eval | R Abstain | life differs | traces differ |
|---|---|---|---|---|---|---|---|---|---|
| bandit 1 | control | 19 | 0 | 230 | -142 | -142 | 1280/1280 | yes | yes |
| bandit 2 | control | 19 | 0 | 230 | -68 | -68 | 1280/1280 | yes | yes |
| bandit 3 | control | 19 | 0 | 228 | -126 | -126 | 1280/1280 | yes | yes |
| bandit 4 | control | 19 | 0 | 242 | -124 | -124 | 1280/1280 | yes | yes |
| bandit 5 | control | 19 | 0 | 244 | -132 | -132 | 1280/1280 | yes | yes |
| bandit 6 | control | 18 | 0 | 238 | -182 | -182 | 1280/1280 | yes | yes |
| bandit 7 | control | 18 | 0 | 228 | -126 | -126 | 1280/1280 | yes | yes |
| bandit 8 | control | 19 | 0 | 272 | -122 | -122 | 1280/1280 | yes | yes |
| sequence 1 | kill | 148 | 0 | -278 | -768 | -768 | 2560/2560 | yes | yes |
| sequence 2 | kill | 119 | 0 | -266 | -762 | -762 | 2560/2560 | yes | yes |
| sequence 3 | kill | 159 | 0 | -318 | -772 | -772 | 2560/2560 | yes | yes |
| sequence 4 | kill | 117 | 0 | -264 | -768 | -768 | 2560/2560 | yes | yes |
| near-tag 1 | kill | 27 | 0 | 230 | -106 | -106 | 1280/1280 | yes | yes |
| near-tag 2 | kill | 19 | 0 | 230 | -182 | -182 | 1280/1280 | yes | yes |
| near-tag 3 | kill | 27 | 0 | 228 | -170 | -170 | 1280/1280 | yes | yes |
| near-tag 4 | kill | 39 | 0 | 242 | -162 | -162 | 1280/1280 | yes | yes |

Control lives changed: **8/8**, excluded from the existential.
Kill lives changed: **8/8**. Seed-change fraction **8/8**.
`[measured]`

T matches R on chain root, identity, concepts, eval, and action
trace on **16/16**. Residual chains of R and T differ on **16/16**,
because the encoded policy byte differs. `[measured]`

### Named lives

Bandit seed 1, P: root
`a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`,
identity
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
concepts **19**, eval **230**.

Bandit seed 1, R and T: root
`662aa1d58db1a6bc1cf57bdd72310239718cbcfba59529bbd12c35f8aabbc00c`,
identity
`218b4dfd145758975d5e40f8a12bf23c74b4a949689390cbb83dac9a64d92b95`,
concepts **0**, eval **-142**.

Sequence seed 3, P: root
`57234b68c6d6b49be2f44020ab872f072291d91b5c7e80a118cabd3564fbf275`,
identity
`903a541d26d8d0e3b73c6c7ec1728a0350285dc7e41b56149304a197135e16df`,
concepts **159**, eval **-318**.

Sequence seed 3, R and T: root
`49983694968b74ad88ae08bdd88e867d877cfc4eb23f45c295007eff7cb2fe41`,
identity
`ca60e4ff681d30027dcfe4a7ced0ca2210a5335b995534db361bd31997d99202`,
concepts **0**, eval **-772**.

### Why the life locks

On bandit seed 1 R, session 0 step 0 is a raw tie: doubt **7**,
balance **0**, evidence mass **0**, published action **4**, taken
explore action **0**, verdict Abstain, held. The last row, session
19 step 63, is still Abstain, doubt **7**, mass **0**, raw tie.
Every scored row of that life has doubt **7** and mass **0**:
**1280/1280**. Sequence seed 3 R and near-tag seed 4 R show the
same lock: doubt **7** and mass **0** on **2560/2560** and
**1280/1280**. `[measured]`

The blank mind opens with every legal action tied. R Abstains and
withholds. The scores stay tied. T withholds on the same raw ties
and takes the same explore action. P learns through the opening
tie, and later Attracts. `[inferred]` from those rows and from the
frozen withhold rule.

On R Abstain steps, unique raw winner count is **0** on every
scheduled life. Every Abstain step of R was a raw tie. The
immediate-reward sum of those explore actions equals the R train
reward, because every scored step was Abstain. Counterfactual
regret of a withheld unique raw winner is `CouldNotLook`: that
action was not applied, and no such unique winner appeared.
`[measured]` the counts. `[design]` the `CouldNotLook` label.

## 6. Replay shas

Each policy-life replayed in two processes. Residual-chain
mismatches **0/48**. Life-root mismatches **0/48**. Action-trace
mismatches **0/48**. Summary mismatches **0/48**. `[measured]`

Bandit and near-tag residual chains are **71680** bytes. Sequence
residual chains are **143360** bytes. Row format `RCL1`, 56 bytes.
Decoded rows checked against summaries: **76800/76800** on run-a,
mismatches **0**. `[measured]`

Named run-a residual-chain sha256:

| life | policy | chain sha256 |
|---|---|---|
| bandit 1 | P | `de8ca53d38fab2dff0bbe44075ca237f986ae44b47a624ac78a2b15e33a0093f` |
| bandit 1 | R | `d00622f448a868903127cee3b0741755f9507cd5cdfa410507b6481b43feee71` |
| bandit 1 | T | `d187ffb6b73bc64f68ccc93a46432f90f2d80d068e7550f0315163df0bfe4d6c` |
| sequence 3 | P | `41d9f107f5283c60ed8b59a05c0742ffbf97c5721fb8daab840a7609a54f327b` |
| sequence 3 | R | `e7e2160fffd1b0a3cb1cb84b82051d160c9a1380e4659dd6f3c796b6eeb1bea5` |
| sequence 3 | T | `91146de45254586d5ae8ec42d0f349a8d129f58a8b161014be5bc0ddc863079b` |

The full list of 48 run-a chain hashes is
`evidence/chains.sha256`, sha256
`6a79e12fdd9affd6811d26853b309e4afcc7a81466cb9e6bf49e7493c31afcd5`.
Battery digest of those 48 hashes, newline-joined in that file's
order:
`582d8a73450684fa601c933bbbea2ea3009e11b1e47d387267f52b1e5312f090`.
Run-b hashes match run-a on **48/48**. `[measured]`

## 7. Kill score

**K-REPLAY does not fire.** Residual-chain mismatches **0/48**.
Life-root mismatches **0/48**. `[measured]`

**K-ABSTAIN fires.** R Abstain is all of the scored steps on every
kill life, **8/8**. Kill lives where Abstain is neither all nor
none: **0/8**. `[measured]`

**K-THIN does not fire.** Every kill life has R Abstain at or above
**1/20**. Bandit and near-tag **1280/1280**. Sequence **2560/2560**.
The density is the never-learn lock. `[measured]`

**K-REWARD fires.** R eval is strictly below P eval on every kill
life, **8/8**. Kill lives where R eval is strictly greater than P
eval: **0/8**. Sequence seed 3: R **-772**, P **-318**. Near-tag
seed 1: R **-106**, P **230**. `[measured]`

**K-CHEAP fires.** On every kill life, T eval equals R eval, and T
withhold agrees with R Abstain on every shared scored step.
Sequence shared steps **2560/2560**. Near-tag shared steps
**1280/1280**. Steps scored by only one life: **0**. Agreement
**1.0**, at or above **0.95**. Kill lives where K-CHEAP does not
hold: **0/8**. `[measured]`

**K-TRAJ does not fire.** R and P action traces differ on every
kill life, **8/8**. `[measured]`

**K-LIFE does not fire.** R and P differ on chain root, identity,
and concepts on every kill life, **8/8**. Seed-change fraction
**8/8**. `[measured]`

Kill lives that clear every line: **0/8**. The residual-policy
claim is **NOT-SUPPORTED**. The life changed. The change is the
never-learn life, and T produces that same life. `[measured]`

Control bandit lives, excluded from the existential, show the same
pattern: R Abstain all, R eval equal to baseline, T life equal to R
life, P eval strictly above R eval, **8/8**. `[measured]`

## 8. P lives, printed beside the acting lives

These P counts are the published-policy residual on the same seeds.
They are not a re-score of K-L3 or K-C2. `[measured]`

| life | P Abstain | P raw ties | P split |
|---|---|---|---|
| bandit 1 | 2/1280 | 2/1280 | 0/1280 |
| bandit 2 | 4/1280 | 4/1280 | 0/1280 |
| bandit 3 | 2/1280 | 2/1280 | 0/1280 |
| bandit 4 | 9/1280 | 9/1280 | 0/1280 |
| bandit 5 | 6/1280 | 6/1280 | 0/1280 |
| bandit 6 | 5/1280 | 5/1280 | 0/1280 |
| bandit 7 | 6/1280 | 6/1280 | 0/1280 |
| bandit 8 | 1/1280 | 1/1280 | 0/1280 |
| sequence 1 | 64/2560 | 44/2560 | 20/2560 |
| sequence 2 | 75/2560 | 54/2560 | 21/2560 |
| sequence 3 | 87/2560 | 62/2560 | 25/2560 |
| sequence 4 | 50/2560 | 40/2560 | 10/2560 |
| near-tag 1 | 6/1280 | 6/1280 | 0/1280 |
| near-tag 2 | 16/1280 | 16/1280 | 0/1280 |
| near-tag 3 | 9/1280 | 9/1280 | 0/1280 |
| near-tag 4 | 16/1280 | 15/1280 | 1/1280 |

Under P, every printed Abstain fraction stays below **1/20**. Best
P Abstain is sequence seed 3, **87/2560**. Best constructed P
Abstain is near-tag seeds 2 and 4, **16/1280**. Near-tag split is
**1/1280** on seed 4 and **0/1280** on seeds 1–3. R never reached
that P regime, because R never learned. `[measured]`

## 9. What this does not claim

N6. A society. That a withheld action is understanding. That
`InsufficientEvidence` was emitted by a recognition run. That qthe
2.0.0 is linked. GPU replay. A second machine. Quantum 32 as a kill
arm. A retune of K-L3 or K-C2. Consciousness, self, or alive.

The receipt can still be kept as an audit mark of the published
policy. This battery asked whether acting on Abstain buys a
residual-policy life. On these 16 seeds, acting on Abstain changes
the life, and the cheaper raw-tie policy changes it the same way.
`[measured]` the match. `[inferred]` the audit-mark remainder.
