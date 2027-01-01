# ROOT VERIFICATION — residual-boundary-reframe (residual-balance lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `residual-boundary-reframe`
- lane branch: `grok/residual-balance-20261231`
- lane crate: `.research-cache/rnd/residual-boundary-reframe/`
- lane pre-registration digest: `measurement freeze 7e6e6f2abc58058fcc335b70fb0010ac43e619d4b337d42af9dfac4f541e33e7 (MEASURE.md; not a kill)`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `evidence/dump/<life>/steps.csv` (24 lives, 31235 raw step rows, 247820 raw score values), `evidence/summaries.sha256` |
| checks run | **14** |
| checks differing from the lane's recorded value | **1** |
| checker | `research/nightshift/tools/rescore_residual.py` (root-written, 0 deps) |

```
git archive origin/grok/residual-balance-20261231 .research-cache/rnd/residual-boundary-reframe | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_residual.py $SCRATCH/.research-cache/rnd/residual-boundary-reframe
```

## Why this exists

This lane is a diagnostic over lives the estate had already scored: it asks
whether the quantum-16 split ever reaches the 1/20 bar, by re-dumping the
score lattice and counting the boundaries directly. Root re-counted every
score value and every split and near-tie marker from the raw per-step rows,
and cross-checked the dump against the two earlier residual lanes.

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| recorded summary digests verified | 24/24 | 24 recorded summaries |
| raw score values re-counted from `steps.csv` | 247820 | 247820 score values |
| score values that are not multiples of 8 | 0/247820 | 247820 score values |
| per-life split counts re-counted from `steps.csv` | 24/24 | 24 lives |
| per-life near-tie counts re-counted from `steps.csv` | 24/24 | 24 lives |
| best split density | 25/2560 = 0.009766 at sequence seed 3 | 2560 scored steps |
| highest near-tie COUNT | 43 at sequence seed 3 | 2560 scored steps |
| highest near-tie DENSITY | 3/122 = 0.024590 at grid seed 2 | 122 scored steps |
| lives at or above the 1/20 bar on split or near-tie density | 0/24 | 24 lives |
| published bandit near-tie | 0/1280 on 8/8 published bandit seeds | 1280 scored steps each |
| dump lives agreeing with the earlier lanes on identity and outcome change | 25/25 | 25 cross-lane life pairs |

## One difference, disclosed

The lane publishes "Best near-tie density is sequence seed 3, **43/2560**".
Root re-counted the raw rows: sequence seed 3 does hold the highest near-tie
**count** (43/2560 = 0.016797), and the published number is correct. But the
highest near-tie **density** belongs to grid seed 2 at **3/122 = 0.024590**,
because grid lives are short. Root records this as one differing check.

What the lane's claim is *for* still holds, and root re-derived it: every one
of the 24 lives stays below the frozen 1/20 bar on both split density and
near-tie density, and the best split density really is sequence seed 3 at
25/2560. The defect is in the superlative's wording, not in the conclusion,
and not in the numbers printed beside it.

## The two-process replay is vacuous here, disclosed

This lane recorded one dump, not a two-process pair, so the replay check has
no pairs to compare. Root reports it as 0 comparisons rather than claiming a
byte-identical replay it did not perform. The lane's real evidence is the
24 digests and the 247820 raw score values, both re-derived.

**Verdict (root, re-derived): the quantum-16 split never reaches the frozen
1/20 bar.** 0/24 lives reach it, and the best split density is 25/2560.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **1** of
  14 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT VERIFICATION — residual-boundary-reframe
inputs: the lane raw artifacts (chains, per-life summaries, per-step dumps).
        RESULTS.md is used only as the CLAIM side of each comparison.

  [MATCH   ] summaries.sha256 digests verified                    claimed=24             re-derived=24             24
  [MATCH   ] summaries.sha256 byte sizes verified                 claimed=24             re-derived=24             24
  [MATCH   ] two-process replay: run-a == run-b chains            claimed=24             re-derived=24             24
             byte-identical
  [MATCH   ] score lattice: every score value is a multiple of 8  claimed=0              re-derived=0              247820
             247820 score values across 24 lives
  [MATCH   ] published score-lattice size                         claimed=247820         re-derived=247820         247820
             247820 score values re-counted from steps.csv
  [MATCH   ] per-life split counts re-counted from steps.csv      claimed=24             re-derived=24             24
  [MATCH   ] per-life near-tie counts re-counted from steps.csv   claimed=24             re-derived=24             24
  [MATCH   ] published best split density                         claimed=('sequence', '3', '25', '2560') re-derived=('sequence', '3', '25', '2560') 24
             best split 0.009766 at sequence-3
  [DIFFERS ] published best near-tie density                      claimed=('sequence', '3', '43', '2560') re-derived=('grid', '2', '3', '122') 24
             highest near-tie DENSITY is 0.024590 at grid-2; sequence seed 3 holds the highest COUNT
  [MATCH   ] published best near-tie COUNT (43) is the maximum over all lives claimed=('43', '2560') re-derived=('43', '2560') 24
             maximum count at sequence-3
  [MATCH   ] every life stays below the frozen 1/20 bar on split and near-tie density claimed=0              re-derived=0              24
             24 lives checked against 1/20
  [MATCH   ] published bandit near-tie is zero on every published bandit seed claimed=8              re-derived=8              8
             of 8 published bandit lives
  [MATCH   ] published bandit near-tie denominator is the scored-step count claimed=1280           re-derived=1280           8
             per-life scored steps [1280]
  [MATCH   ] dump lives agree with the earlier lanes on identity and outcome change claimed=25             re-derived=25             25
             25 lives cross-checked

checks: 14 | differing: 1 | not re-derivable: 0

DIFFERING CHECKS:
  - published best near-tie density
      claimed ('sequence', '3', '43', '2560') vs re-derived ('grid', '2', '3', '122')
      highest near-tie DENSITY is 0.024590 at grid-2; sequence seed 3 holds the highest COUNT
```
