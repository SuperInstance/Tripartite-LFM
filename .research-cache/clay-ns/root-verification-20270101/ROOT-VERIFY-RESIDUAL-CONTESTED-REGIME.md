# ROOT VERIFICATION — residual-contested-regime (residual-balance lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `residual-contested-regime`
- lane branch: `grok/residual-balance-20261231`
- lane crate: `.research-cache/rnd/residual-contested-regime/`
- lane pre-registration digest: `773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `evidence/run-a/<life>/summary.txt` (9 lives), `evidence/chains.sha256` (9 chains) |
| checks run | **9** |
| checks differing from the lane's recorded value | **0** |
| checker | `research/nightshift/tools/rescore_residual.py` (root-written, 0 deps) |

```
git archive origin/grok/residual-balance-20261231 .research-cache/rnd/residual-contested-regime | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_residual.py $SCRATCH/.research-cache/rnd/residual-contested-regime
```

## Why this exists

The contested-regime battery asks the load-bearing question again on the
hardest cells — equal and near-tied reward bandits — and claimed every
contested life stays below the bar, best 7/1280 on flat seed 4, so K-C2
fires. Root re-derived all nine published rows, all eight rate columns of
each, plus the published chain digests.

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| recorded chains whose digest verifies | 9/9 | 9 recorded chains |
| two-process replay chains byte-identical | 9/9 | 9 recorded chains |
| published per-life rows matching the recorded counters | 9/9 | 9 lives |
| published rate columns checked per row | 8/8 | 9 rows x 8 columns |
| published chain digest column matching the manifest | 9/9 | 9 rows |
| best contested outcome-change fraction | 7/1280 = 0.005469 | 1280 scored steps |
| flat seed 4 row | 7/1280 change, 30/1280 Abstain, 1250/1280 Attract | 1280 scored steps |
| near-2 row | 3/1280 change | 1280 scored steps |
| contested lives with change exactly 0 | 6/8 | 8 contested lives |

## The kill outcomes, re-derived

| kill | re-derived outcome |
|---|---|
| K-C1 (replay) | does not fire: 0/9 mismatches |
| K-C2 | **fires**: best contested fraction 7/1280 = 0.005469 < bar 1/20 |
| K-C3 | does not fire: on flat seed 4 Abstain is 30/1280, neither all nor none |

**Verdict (root, re-derived): the residual stays below the frozen bar even on
contested bandits.** The bar was not retuned; the freeze digest verifies.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **0** of
  9 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT VERIFICATION — residual-contested-regime
inputs: the lane raw artifacts (chains, per-life summaries, per-step dumps).
        RESULTS.md is used only as the CLAIM side of each comparison.

  [MATCH   ] chains.sha256 digests verified                       claimed=9              re-derived=9              9
  [MATCH   ] chains.sha256 byte sizes verified                    claimed=9              re-derived=9              9
  [MATCH   ] two-process replay: run-a == run-b chains            claimed=9              re-derived=9              9
             byte-identical
  [MATCH   ] published per-life table matches the recorded counters claimed=9              re-derived=9              9
             every row and column agrees
  [MATCH   ] published chain digest column matches the manifest   claimed=9              re-derived=9              9
  [MATCH   ] published best contested fraction is the table best  claimed=True           re-derived=True           7/1280
             table best 0.005469 at flat-4
  [MATCH   ] current freeze PREREG.md digest                      claimed=773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8 re-derived=773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8 1
  [MATCH   ] the lane states a verdict of kind                    claimed=negative       re-derived=negative       1
             K-C2 fires [reported, not re-derived]
  [MATCH   ] current freeze PREREG.md digest                      claimed=773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8 re-derived=773ba429a3e8c963a6f9cd85cb2562e07c1d43809abe964ac77624520a7ab2f8 1

checks: 9 | differing: 0 | not re-derivable: 0
```
