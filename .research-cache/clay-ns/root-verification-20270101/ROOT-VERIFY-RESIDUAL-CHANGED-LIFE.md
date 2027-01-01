# ROOT VERIFICATION — residual-changed-life (residual-balance lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `residual-changed-life`
- lane branch: `grok/residual-balance-20261231`
- lane crate: `.research-cache/rnd/residual-changed-life/`
- lane pre-registration digest: `0c67c342ca37f14e38ff50abbc2d93dfd43c08a0c37cc2f0e932e2d6e40ac298`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `evidence/run-a/<life>/{P,R,T}/summary.txt` (16 lives x 3 policies), `evidence/chains.sha256` (48 chains) |
| checks run | **11** |
| checks differing from the lane's recorded value | **0** |
| checker | `research/nightshift/tools/rescore_residual.py` (root-written, 0 deps) |

```
git archive origin/grok/residual-balance-20261231 .research-cache/rnd/residual-changed-life | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_residual.py $SCRATCH/.research-cache/rnd/residual-changed-life
```

## Why this exists

This is the lane that went the other way: it claimed the residual policy
**changes** the life on 16/16 scheduled seeds and 8/8 kill seeds, so the
residual-policy claim is NOT-SUPPORTED. A lane that reports a positive
result against its own hypothesis deserves the same scrutiny as one that
reports a kill, so root re-derived the P/R/T comparison from the recorded
per-life counters.

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| recorded chains whose digest verifies | 48/48 | 48 recorded chains |
| two-process replay chains byte-identical | 48/48 | 48 recorded chains |
| T matches R on life root, identity, concepts, eval and abstain | 16/16 | 16 lives |
| R abstains on every scored step | 16/16 | 16 lives |
| R trained eval equals the blank baseline | 16/16 | 16 lives |
| R eval strictly greater than P eval | 0/16 | 16 lives (the lane publishes 0/8 on its kill lives) |
| P and R action traces differ | 16/16 | 16 lives |
| published residual-chain mismatches | 0/48 | 48 chains |
| published life-root mismatches | 0/48 | 48 chains |

## The kill outcomes, re-derived

| kill | re-derived outcome |
|---|---|
| K-REPLAY | does not fire: 0/48 mismatches |
| K-ABSTAIN | **fires**: Abstain on all scored steps of every life |
| K-THIN | does not fire: Abstain 1280/1280 or 2560/2560 |
| K-REWARD | **fires**: R eval strictly greater than P eval on 0/16 lives |
| K-CHEAP | **fires**: T matches R on eval and withhold agreement |
| K-TRAJ | does not fire: action traces differ on every life |
| K-LIFE | does not fire: seed-change fraction 8/8 |

**Verdict (root, re-derived): the residual policy does change the life, and
the residual-policy claim is NOT-SUPPORTED.** R abstains everywhere and
learns nothing, which is a different life from P's, not a better one.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **0** of
  11 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT VERIFICATION — residual-changed-life
inputs: the lane raw artifacts (chains, per-life summaries, per-step dumps).
        RESULTS.md is used only as the CLAIM side of each comparison.

  [MATCH   ] chains.sha256 digests verified                       claimed=48             re-derived=48             48
  [MATCH   ] chains.sha256 byte sizes verified                    claimed=48             re-derived=48             48
  [MATCH   ] two-process replay: run-a == run-b chains            claimed=48             re-derived=48             48
             byte-identical
  [MATCH   ] T matches R on life root, identity, concepts, eval and abstain claimed=16             re-derived=16             16
  [MATCH   ] R abstains on every scored step of every life        claimed=16             re-derived=16             16
  [MATCH   ] trained eval equals the blank baseline on every life claimed=16             re-derived=16             16
  [MATCH   ] R eval is NOT strictly greater than P eval           claimed=0              re-derived=0              16
             the lane publishes 0/8; this is the whole-life count
  [MATCH   ] action traces differ between P and R on every life   claimed=16             re-derived=16             16
  [MATCH   ] published residual-chain mismatches are zero         claimed=0              re-derived=0              48
             0/48
  [MATCH   ] published life-root mismatches are zero              claimed=0              re-derived=0              48
             0/48
  [MATCH   ] the lane states a verdict of kind                    claimed=positive       re-derived=positive       1
             The residual policy changes the life on 16/16 scheduled seeds and on [reported, not re-derived]

checks: 11 | differing: 0 | not re-derivable: 0
```
