# ROOT VERIFICATION — residual-balance-doubt (residual-balance lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `residual-balance-doubt`
- lane branch: `grok/residual-balance-20261231`
- lane crate: `.research-cache/rnd/residual-balance-doubt/`
- lane pre-registration digest: `first freeze 3058d66f2e1dc630ea1a569d4198a4b06e1b551777db5a69823eb20ddf3e3729, amended before any life run (disclosed in RESULTS.md)`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `evidence/run-a/residual.chain` (1280 x 44-byte rows), `evidence/run-a/summary.txt`, `evidence/chains.sha256` |
| checks run | **26** |
| checks differing from the lane's recorded value | **0** |
| checker | `research/nightshift/tools/rescore_residual.py` (root-written, 0 deps) |

```
git archive origin/grok/residual-balance-20261231 .research-cache/rnd/residual-balance-doubt | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_residual.py $SCRATCH/.research-cache/rnd/residual-balance-doubt
```

## Why this exists

This lane is the residual-balance prototype: it claimed the residual is
balanced and doubted, with Abstain 2/1280, frozen kills K-R1..K-R5 not
firing, and the K-R3 arm unable to fire. The lane recorded its raw chain, so
root decoded it rather than trusting the summary.

Root decoded all 1280 binary records (`RBD1` magic, 44 bytes each) and
recomputed every published count from the decoded rows, including the
verdict itself, using the lane's own frozen rule
(`verdict = Abstain if doubt >= balance else Attract`).

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| chain rows decoded | 1280/1280 | 1280 rows of 44 bytes (56320 bytes) |
| rows carrying the `RBD1` record magic | 1280/1280 | 1280 decoded rows |
| scored steps | 1280/1280 | 1280 scored steps |
| Attract | 1278/1280 | 1280 scored steps |
| Abstain | 2/1280 | 1280 scored steps |
| Ground | 0/1280 | 1280 scored steps |
| settled / unknown / contested | 1278/1280, 1/1280, 1/1280 | 1280 scored steps |
| grid-tie disagreements | 0/1280 | 1280 scored steps |
| raw ties | 2/1280 | 1280 scored steps |
| residual agreement with the raw-tie label | 1280/1280 | 1280 scored steps |
| laundered never-abstain noul agreement | 1278/1280 | 1280 scored steps |
| diagnostic `noul==500` agreement | 1280/1280 | 1280 scored steps |
| raw-margin diagnostic hits | 2/1280 | 1280 scored steps |
| explore / Abstain-and-explore | 1/1280, 1/1280 | 1280 scored steps |
| verdict re-derived from balance and doubt | 1280/1280 | 1280 decoded rows |
| open kind re-derived from verdict and mass | 1280/1280 | 1280 decoded rows |
| noul re-derived from grid tie and balance | 1280/1280 | 1280 decoded rows |
| Attract balance min / max / distinct values | 60, 409, 205 | 1278 Attract rows |
| two-process replay chains byte-identical | 4/4 | 4 recorded chains |

## The one published count the chain cannot expose

`within-cell overturns` is 0/1278 in the published table. The chain stores
no score vector, so root cannot recompute it from the rows; root checked it
against the lane's own recorded `overturns` counter instead, and the table
agrees with that counter. Root discloses this rather than counting it as
re-derived.

**Verdict (root, re-derived): the lane's counts reproduce from its own raw
chain.** Abstain is 2/1280, and the residual agrees with the raw-tie label
on 1280/1280 steps.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **0** of
  26 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT VERIFICATION — residual-balance-doubt
inputs: the lane raw artifacts (chains, per-life summaries, per-step dumps).
        RESULTS.md is used only as the CLAIM side of each comparison.

  [MATCH   ] chains.sha256 digests verified                       claimed=4              re-derived=4              4
  [MATCH   ] chains.sha256 byte sizes verified                    claimed=4              re-derived=4              4
  [MATCH   ] two-process replay: run-a == run-b chains            claimed=4              re-derived=4              4
             byte-identical
  [MATCH   ] residual chain is a whole number of 44-byte rows     claimed=True           re-derived=True           1280
             56320 bytes = 1280 rows
  [MATCH   ] every chain row carries the RBD1 record magic        claimed=True           re-derived=True           1280
  [MATCH   ] published · scored steps                             claimed=(1280, 1280)   re-derived=(1280, 1280)   1280
  [MATCH   ] published · Attract                                  claimed=(1278, 1280)   re-derived=(1278, 1280)   1280
  [MATCH   ] published · Abstain                                  claimed=(2, 1280)      re-derived=(2, 1280)      1280
  [MATCH   ] published · Ground                                   claimed=(0, 1280)      re-derived=(0, 1280)      1280
  [MATCH   ] published · settled                                  claimed=(1278, 1280)   re-derived=(1278, 1280)   1280
  [MATCH   ] published · unknown                                  claimed=(1, 1280)      re-derived=(1, 1280)      1280
  [MATCH   ] published · contested                                claimed=(1, 1280)      re-derived=(1, 1280)      1280
  [MATCH   ] published · grid-tie disagreements                   claimed=(0, 1280)      re-derived=(0, 1280)      1280
  [MATCH   ] published · Attract checked                          claimed=(1278, 1278)   re-derived=(1278, 1278)   1280
  [MATCH   ] published · raw ties                                 claimed=(2, 1280)      re-derived=(2, 1280)      1280
  [MATCH   ] published · residual agreement with raw-tie label    claimed=(1280, 1280)   re-derived=(1280, 1280)   1280
  [MATCH   ] published · laundered never-abstain noul agreement with raw-tie label claimed=(1278, 1280)   re-derived=(1278, 1280)   1280
             the never-abstain variant agrees wherever the raw-tie label is false
  [MATCH   ] published · diagnostic noul==500 agreement with raw-tie label claimed=(1280, 1280)   re-derived=(1280, 1280)   1280
  [MATCH   ] published · raw-margin diagnostic hits               claimed=(2, 1280)      re-derived=(2, 1280)      1280
             the raw-margin diagnostic fires on the raw-tie rows
  [MATCH   ] published · explore                                  claimed=(1, 1280)      re-derived=(1, 1280)      1280
  [MATCH   ] published · Abstain and explore                      claimed=(1, 1280)      re-derived=(1, 1280)      1280
  [MATCH   ] published · verdict re-derived from balance and doubt claimed=(1280, 1280)   re-derived=(1280, 1280)   1280
  [MATCH   ] every row re-derives its open kind from verdict and mass claimed=1280           re-derived=1280           1280
  [MATCH   ] every row re-derives its noul from grid tie and balance claimed=1280           re-derived=1280           1280
  [MATCH   ] published · within-cell overturns matches the recorded counter claimed=(0, 1278)      re-derived=(0, 1278)      1280
             the chain stores no score vector, so this is table vs summary counter
  [MATCH   ] published · Attract balance min/max/distinct         claimed=(60, 409, 205) re-derived=(60, 409, 205) 1280

checks: 26 | differing: 0 | not re-derivable: 0
```
