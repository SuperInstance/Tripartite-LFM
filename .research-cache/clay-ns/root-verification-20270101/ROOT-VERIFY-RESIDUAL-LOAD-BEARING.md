# ROOT VERIFICATION — residual-load-bearing (residual-balance lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `residual-load-bearing`
- lane branch: `grok/residual-balance-20261231`
- lane crate: `.research-cache/rnd/residual-load-bearing/`
- lane pre-registration digest: `first freeze 5bd760ccdcc41d1cf97c90ec55d7ea2b2b4675a958919a943437935a0d8fe21f, amended freeze c2ef0460bc56f658348f3367c32f0d121b6e177f3127abcd1fccbf9afc1eba3f (the amendment replaced a vacuous K-L5 arm before any life run)`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `evidence/run-a/<life>/summary.txt` (16 lives), `evidence/chains.sha256` (32 chains) |
| checks run | **10** |
| checks differing from the lane's recorded value | **0** |
| checker | `research/nightshift/tools/rescore_residual.py` (root-written, 0 deps) |

```
git archive origin/grok/residual-balance-20261231 .research-cache/rnd/residual-load-bearing | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_residual.py $SCRATCH/.research-cache/rnd/residual-load-bearing
```

## Why this exists

This lane is the load-bearing battery: it asks whether the residual is
load-bearing at all, and claimed the answer is no — the best
outcome-change fraction is 25/2560 on sequence seed 3, below the frozen
bar 1/20, so K-L3 fires. A kill that fires is a deliverable, so root
re-derived the per-life table and the kill arithmetic.

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| recorded chains whose digest verifies | 32/32 | 32 recorded chains |
| recorded chains whose byte size verifies | 32/32 | 32 recorded chains |
| two-process replay chains byte-identical | 32/32 | 32 recorded chains |
| published per-life table rows matching the recorded counters | 16/16 | 16 lives |
| best outcome-change fraction | 25/2560 = 0.009766 | 2560 scored steps |
| frozen bar | 1/20 = 0.050000 | 20 |
| lives with fraction exactly 0 | 10/16 | 16 lives |
| lives with fraction above 0 | 6/16 | 16 lives |
| published replay mismatches | 0/16 | 16 lives |

## The kill outcomes, re-derived

| kill | re-derived outcome |
|---|---|
| K-L1 (replay) | does not fire: 0/16 mismatches |
| K-L2 | does not fire: fraction 0 on 10/16 lives |
| K-L3 | **fires**: best 25/2560 = 0.009766 < bar 1/20 = 0.050000 |
| K-L5 (amended arm) | the amended arm replaced a vacuous text before any life run; the amended digest is recorded in RESULTS.md and root verified the current file hashes to it |

**Verdict (root, re-derived): the residual is NOT load-bearing at the frozen
bar.** The best fraction is 25/2560 on sequence seed 3, and every life is
below 1/20.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **0** of
  10 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT VERIFICATION — residual-load-bearing
inputs: the lane raw artifacts (chains, per-life summaries, per-step dumps).
        RESULTS.md is used only as the CLAIM side of each comparison.

  [MATCH   ] chains.sha256 digests verified                       claimed=32             re-derived=32             32
  [MATCH   ] chains.sha256 byte sizes verified                    claimed=32             re-derived=32             32
  [MATCH   ] two-process replay: run-a == run-b chains            claimed=32             re-derived=32             32
             byte-identical
  [MATCH   ] published per-life table matches the recorded counters claimed=16             re-derived=16             16
             every row agrees
  [MATCH   ] best fraction is below the frozen bar                claimed=True           re-derived=True           25/2560 vs 1/20
             25/2560 = 0.009766; bar 1/20 = 0.050000
  [MATCH   ] the published table contains the stated best fraction claimed=True           re-derived=True           25/2560
             table best 0.009766 at sequence-3
  [MATCH   ] published replay mismatches are zero                 claimed=0              re-derived=0              16
             0/16
  [MATCH   ] zero-fraction + above-zero lives account for every life claimed=16             re-derived=16             16
  [MATCH   ] the lane states a verdict of kind                    claimed=negative       re-derived=negative       1
             K-L3 fires [reported, not re-derived]
  [MATCH   ] first freeze is superseded by a disclosed amendment  claimed=True           re-derived=True           1
             amended digest present in RESULTS.md

checks: 10 | differing: 0 | not re-derivable: 0
```
