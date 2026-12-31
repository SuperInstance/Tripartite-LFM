# Residual contested regime — equal and near-tied bandits versus the raw decision

**Date:** 2026-12-31. **Lane:** residual-balance. **Status:** frozen
battery, run once. A negative is a deliverable.

Labels: `[measured]` a count or hash from this desk; `[design]` frozen
before the run; `[inferred]` reasoned from those counts. Two-number
law: every rate prints its denominator, and every exclusion prints
beside the scheduled count. No sentence here is a consciousness claim.
"Life" is one integer training run of a bandit world.

## 0. Verdict

**The residual does not reach the bar on this contested battery.**
`[measured]`

The constructed regime is contested in the reward rates. Flat lives
give every arm win probability 1/2. Near lives give two seed-chosen
arms 5/8 and the other six 4/8. The residual still changes the raw
decision on only a thin fraction of scored steps. The best contested
life is flat seed 4, **7/1280**. The frozen bar is **1/20**.
**7/1280 < 1/20**. K-C2 fires. No contested life in the battery of 8
reaches the bar.

This is a fundamental negative for this residual object on these
constructed lives. Equal and near-tied reward rates did not keep the
integer scores inside one shared quantum-16 cell on 1/20 of scored
steps. The published sequence life that previously came closest,
sequence seed 3 at **25/2560**, remains the higher fraction of the
two batteries. The contested bandits did not raise the residual to
the bar.

The mind's action was not changed. The outcome that can change is the
decision receipt: raw scores name a winner, and the residual Abstains.

## 1. What the previous battery left open

RESIDUAL-LOAD-BEARING measured the published worlds. Best
outcome-change fraction **25/2560** on sequence seed 3, below 1/20.
Bandit seeds 1–8 changed **0/1280**. K-L3 fired. `[measured]` that
note.

Those published lives commit. This battery constructs worlds on which
the reward rates do not separate the arms, and asks whether the same
residual reaches the same bar.

## 2. The regime

The residual is unchanged. `[design]`

- `balance`: grid margin of the unique leader, in units of 16. Zero
  when the grid leader is not unique.
- `doubt`: other legal actions sharing the best grid score. Zero when
  the grid leader is unique.
- `Attract` when balance exceeds doubt and the grid leader is unique.
- `Abstain` when doubt is at least balance and at least two legal
  actions exist.
- `Ground` when fewer than two legal actions exist.

Raw decision: the unique maximum raw score. A raw tie is raw-open.
Residual decision: the unique grid leader on Attract, and open on
Abstain. The outcome changes when those two decisions differ.

A raw tie implies a grid tie, because `quantize` is `div_euclid` by
16. The outcome-change steps are the steps where the grid ties and
the raw scores do not. On those steps the raw decision names a winner
and the residual Abstains. `[inferred]` from the frozen object.

The published policy still chooses by grid argmax and SplitMix64. The
sidecar does not withhold the action and does not change the training
trajectory.

### Constructed worlds

Both worlds copy the published bandit observation and action tags:
8 arms, 64 pulls, dense ±1, observation bits for pull bucket, last
win, and last arm. The world name differs, so the facet id differs
from the published bandit. These worlds are constructed for this
probe. They are not published dianoia worlds. `[design]`

- **flat.** Every arm wins with probability 1/2. The seed changes the
  coin stream. No arm is favoured.
- **near.** Two arms, chosen from the seed by the same draw the
  published bandit uses for its lucky arms, win with probability 5/8.
  The other six win with probability 4/8. The edge is 1/8.

Battery, frozen before the run: flat seeds 1–4, near seeds 1–4,
control published bandit seed 1. Mind seed equals world seed. 20
sessions. Step cap 64. Exact feature mode. Blank mind at the start of
each life. Scheduled lives **9**. Contested lives **8**. Control lives
**1**, printed beside the contested count and excluded from the bar.
`[design]`

## 3. Pre-registration

- Freeze sha256
  `773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8`,
  hashed at 2026-12-31T12:33:33Z.
- The first life process started at 2026-12-31T12:35:13Z.
- The kill text was not edited after the run.

The bar stays **1/20** of scored steps. Justification: it is the bar
frozen in RESIDUAL-LOAD-BEARING. Keeping it makes a pass comparable
to that negative. The bar was not lowered because the published lives
missed it. `[design]`

Load-bearing fraction = outcome-change steps / scored steps.
A fraction above 0 and below 1/20 is thin. Thin is not load-bearing.

## 4. Measured fractions

Each life replayed in two processes. Chain mismatches **0/9**.
`[measured]`

| life | role | change / scored | Abstain | Attract | Ground | chain bytes | chain sha256 |
|---|---|---|---|---|---|---|---|
| flat 1 | contested | 0/1280 | 7/1280 | 1273/1280 | 0/1280 | 61440 | `c5c73e77de7ccdfcd845661545a1feaaaef6c27b69e444f562ab5396f742325f` |
| flat 2 | contested | 0/1280 | 13/1280 | 1267/1280 | 0/1280 | 61440 | `3a478a315c89dc9e8473b7a30bc31cbc6ecc7f019e30fada4a11f0327014d6b7` |
| flat 3 | contested | 0/1280 | 11/1280 | 1269/1280 | 0/1280 | 61440 | `ac1539ffef19d7cdb588531601393141177062e931d52c4d727e36de12d1e36e` |
| flat 4 | contested | 7/1280 | 30/1280 | 1250/1280 | 0/1280 | 61440 | `46f8d4425c2424ec5b10be47b072b240915c2ccef2501f53d67a4addd970c768` |
| near 1 | contested | 0/1280 | 8/1280 | 1272/1280 | 0/1280 | 61440 | `3356c60c0321d12f4de5487ca6ac9d8226bbcd8a5b0af555371c0fa5e9fe8793` |
| near 2 | contested | 3/1280 | 12/1280 | 1268/1280 | 0/1280 | 61440 | `d593529524778d4c4d8f41d1d290482a803293dc9a03d42428edc05e46a39922` |
| near 3 | contested | 0/1280 | 2/1280 | 1278/1280 | 0/1280 | 61440 | `c377ef97b23439ba4e375dc48cb36d04fa1c83d61f491f3ef9111c6a5f8103c5` |
| near 4 | contested | 0/1280 | 1/1280 | 1279/1280 | 0/1280 | 61440 | `d1363cdcc6c6cb4048bfd85321ae68e471fef5e33f8aed729737437558781f7f` |
| bandit 1 | control | 0/1280 | 2/1280 | 1278/1280 | 0/1280 | 61440 | `20efc3c05dabacce5017c38dac67899a4226bd443695e6bc8d6a2ca33e39d7a8` |

On every life, outcome-change steps equal split steps, and within-cell
raw overturns equal the same count. `[measured]`

The row format is `RCR1`, 48 bytes. The control chain sha therefore
differs from the previous `RLB1` bandit-seed-1 sha. Control identity
after is
`41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431`,
the recorded first-life identity. Concepts 19. Steps 1280. Train
reward 718. The control life is the published bandit life. `[measured]`

Battery digest of the nine run-a chain hashes:
`6e835f7c099fbad67ceac4994763a14408e2ba033ebad4aca3374f24d558babb`.
Run-b hashes match run-a on **9/9**. `[measured]`

Best contested life, flat seed 4, decoded from the chain: Attract
**1250/1280**, Abstain **30/1280**, Ground **0/1280**, raw ties
**23/1280**, grid ties **30/1280**, split **7/1280**. The seven split
rows sit in sessions 10, 11, 15, 16, 18, and 19. Session 0 split is
**0/64**. The first split row is session 10 step 11: raw decision 1,
residual decision open, balance 0, doubt 1. `[measured]`

Near seed 2 split **3/1280**, in sessions 5 and 18. The other six
contested lives split **0/1280**. `[measured]`

Open kinds on flat seed 4: settled **1250/1280**, unknown **1/1280**,
contested **29/1280**. `[measured]`

## 5. Kill score

**K-C1 does not fire.** Replay mismatches **0/9**. `[measured]`

**K-C2 fires.** Every contested life has load-bearing fraction
strictly below 1/20. Best contested fraction **7/1280** on flat seed
4. **7/1280 < 1/20**. The other contested fractions are **3/1280** on
near seed 2, and **0/1280** on the remaining **6/8** contested lives.
The control fraction is **0/1280**, printed beside the contested
count of 8 and excluded from the bar. `[measured]`

**K-C3 does not fire.** On flat seed 4, Abstain is **30/1280**,
neither all nor none. Attract **1250/1280**. Ground **0/1280**.
`[measured]`

The contested-regime hypothesis fails on K-C2. The residual can be
receipted. On these equal and near-tied reward rates it does not
change the raw decision on a non-trivial fraction of any contested
life.

## 6. Boundary

The residual changes the outcome exactly when the unique raw winner
shares its quantum-16 cell with another legal action. A raw margin
from 1 to 15 is not itself a split. Scores 16 and 15 differ by 1 and
sit in different cells. The residual Attracts there. That print
characterizes the boundary. It does not move the bar. `[design]` for
the rule, `[measured]` for the counts.

| life | raw margin 0 | raw margin 1–15 | raw margin 16+ | split |
|---|---|---|---|---|
| flat 1 | 7/1280 | 0/1280 | 1273/1280 | 0/1280 |
| flat 2 | 13/1280 | 1/1280 | 1266/1280 | 0/1280 |
| flat 3 | 11/1280 | 1/1280 | 1268/1280 | 0/1280 |
| flat 4 | 23/1280 | 20/1280 | 1237/1280 | 7/1280 |
| near 1 | 8/1280 | 1/1280 | 1271/1280 | 0/1280 |
| near 2 | 9/1280 | 4/1280 | 1267/1280 | 3/1280 |
| near 3 | 2/1280 | 0/1280 | 1278/1280 | 0/1280 |
| near 4 | 1/1280 | 0/1280 | 1279/1280 | 0/1280 |
| bandit 1 | 2/1280 | 0/1280 | 1278/1280 | 0/1280 |

On flat seed 4, of the **20/1280** near-tie steps, **7/1280** are
splits and **13/1280** sit across a cell edge. On near seed 2, of the
**4/1280** near-tie steps, **3/1280** are splits and **1/1280** sits
across a cell edge. On the other lives, every near-tie step that
occurred was unsplit, or no near-tie step occurred. `[measured]`

Session 0 split is **0/64** on every life in the battery of 9.
Session 0 Abstain equals session 0 raw-tie on those lives: the
opening Abstain marks are raw ties, already open on the raw
decision. The later split rows on flat seed 4 and near seed 2 appear
after session 0. `[measured]`

The residual would be load-bearing on a life where split steps reach
1/20 of scored steps. That requires the unique raw winner to share
its cell on at least that fraction. On this battery the learned
scores usually leave the cell: raw margin 16 or more occupies
**1237/1280** to **1279/1280** of each life. Equal reward rates did
not keep those integer scores inside one cell. Sampling still
separates the arms, and a gap of 16 or more is a unique grid leader.
`[inferred]` from the margin counts, `WEIGHT_GAIN` 8, and
`SCORE_QUANTUM` 16.

A blank mind with all-zero scores is a raw tie, not a split. The
load-bearing case needs unequal raw scores inside one cell. That
case is real on **7/1280** steps of flat seed 4. It is below the bar.

## 7. Recognition and the exact substrate

first-life `ClaimClass` is documented as the recognition-cert
vocabulary: `VoiceRecognized`, `GenericPreference`,
`InsufficientEvidence`. `InsufficientEvidence` is "too little evidence
to classify", and `recognize` emits it when `total_steps == 0`.
`[measured]` first-life `src/lib.rs`. The recognition-cert GitHub repo
was HTTP 404 on the earlier frontier scout. `[verified-by-fetch]` that
scout.

The mapping used here stays `[design]`: `InsufficientEvidence`
corresponds to `Abstain`. Both are the constructible failure when the
evidence does not settle the claim. This battery did not call
`recognize` and did not emit a `ClaimClass`.

On flat seed 4, Abstain is **30/1280**. Of those, **7/1280** are
outcome changes against a unique raw winner, and **23/1280** are raw
ties, where the raw decision was already open. The recognition
mapping marks the open receipt. It does not by itself make the
residual load-bearing. Step Abstain is a decision mark. It is a
different object from a life-level `ClaimClass`.

The exact-substrate thesis spends learned capacity on the residual:
the determined part is enforced by construction, and the
underdetermined part is what remains. `[design]`
THE-EXACT-SUBSTRATE-THESIS. On this battery the determined decision
is the unique raw winner that the grid also separates, **1237/1280**
to **1279/1280** by raw margin 16 or more. The underdetermined
decision that changes the outcome is the split, **7/1280** on the
best contested life. The mind still learned from the policy action on
every step, including the Abstain steps. The residual was written
beside the life. It was not the training target. `[measured]` that
the action path was the published policy, and `[design]` for the
thesis connection.

## 8. Instrument

Prototype: `.research-cache/rnd/residual-contested-regime/`.

- `cargo test --offline --locked`: **8/8**.
- `cargo clippy --offline --locked --all-targets -- -D warnings`:
  clean.
- rustc 1.99.1. `dianoia` 0.2.0 requires rustc 1.77.
- GPU unused. The GPU lock was not taken.
- `publish = false`.

## 9. Not claimed

- That the residual is load-bearing. K-C2 fires.
- That the mind withheld an action on Abstain.
- A changed training trajectory, a changed reward, N6, or a society.
- That these constructed worlds are published dianoia worlds.
- That qthe 2.0.0 is linked.
- That certain means right.
- That `InsufficientEvidence` was emitted by a recognition run.
- That the network learned the residual.
- A life outside this battery.
- GPU replay. A second machine.
- That a later contested construction would stay below the bar. This
  negative is for this residual on these nine lives.
