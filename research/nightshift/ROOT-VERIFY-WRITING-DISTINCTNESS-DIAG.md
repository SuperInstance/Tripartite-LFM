# ROOT VERIFICATION — writing-distinctness-diag (grok4 lane, 2026-12-31 run)

[measured 2027-01-01, root] Independent re-score of the lane's recorded
evidence. The lane's own summary note and the lane's printed report were
used **only as the CLAIM side** of each comparison. Every number below was
re-derived by root from the lane's raw artifacts.

- lane: `writing-distinctness-diag`
- lane branch: `grok/grok4-20261231`
- lane crate: `.research-cache/rnd/writing-distinctness-diag/`
- lane pre-registration digest: `ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de`

## Reproducibility

| item | value |
|---|---|
| evidence re-derived from | `out/writings.jsonl` (280 raw writings), `out/diag.txt`, `out/diag.stdout`, `out/census-posthoc.txt` |
| checks run | **182** |
| checks differing from the lane's recorded value | **0** |
| checker | `research/nightshift/tools/rescore_diag.py` (root-written, 0 deps) |

```
git archive origin/grok/grok4-20261231 .research-cache/rnd/writing-distinctness-diag | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_diag.py $SCRATCH/.research-cache/rnd/writing-distinctness-diag
```

## Why this exists

This is a diagnostic, not a battery: it asks which of three factors — the
closed grammar, the development length, the niche — collapses writing
distinctness. Its conclusions then drive the amended society design, so the
counts have to be re-derivable from the raw writings, not from the report.

Root re-implemented the lane's own metric definitions (taken from its
`src/main.rs`) and recomputed every aggregate and per-seed line in the raw
report from the 280 raw writings in `out/writings.jsonl`.

## What root re-derived (every rate prints its denominator)

| quantity | re-derived | denominator |
|---|---|---|
| raw writings recorded | 280 | 280 |
| writings whose own counts, bits and hash re-derive | 280/280 | 280 raw writings |
| D-GRAMMAR blank reasons | 3390/3390 | 3390 scheduled reasons |
| D-GRAMMAR concept / signal reasons | 0/3390 | 3390 scheduled reasons |
| D-GRAMMAR grid body distinct | 9/16 | 16 grid writings |
| D-GRAMMAR bandit body distinct | 1/16 | 16 bandit writings |
| D-GRAMMAR sequence body distinct | 1/16 | 16 sequence writings |
| D-GRAMMAR ttt body distinct | 1/4 | 4 ttt writings |
| D-GRAMMAR bandit episode length fixed | 64/64 | 64 reasons on each of 16 writings |
| D-GRAMMAR sequence episode length fixed | 128/128 | 128 reasons on each of 16 writings |
| D-FROZEN-LENGTH blank reasons, each of 3 lengths | 883/883 | 883 scheduled reasons |
| D-FROZEN-LENGTH minds with concepts > 0 | 0/4 | 4 frozen minds per length |
| D-FROZEN-LENGTH bandit body distinct, each length | 1/4 | 4 writings |
| D-FROZEN-LENGTH grid body distinct, each length | 2/4 | 4 writings |
| D-LENGTH bandit bit-set equality at lengths 10, 60, 200 | 66/66 | 66 pairs per length |
| D-LENGTH bandit concept reasons at length 10 | 756/768 | 768 scheduled reasons |
| D-LENGTH bandit concept reasons at length 60 | 768/768 | 768 scheduled reasons |
| D-LENGTH bandit shared bit set at length 60 | `a1,b0,b1,b3,b4,b5,b6,b8` | 3 authors |
| D-LENGTH bandit shared bit set at length 200 | `a1,b0,b1,b2,b3,b6,b8` | 3 authors |
| D-WORLDSEED bandit cross-author bit-set equality | 16/48 | 48 cross-author pairs |
| D-WORLDSEED grid cross-author bit-set equality | 0/48 | 48 cross-author pairs |
| D-WORLDSEED sequence cross-author bit-set equality | 0/48 | 48 cross-author pairs |
| D-WORLDSEED sequence mean Jaccard, shared vs per-author | 865 -> 797 milli | 66 pairs each |
| census shared-bandit bits identical on seeds 4/5/6 | 3/3 | 3 census rows |
| files in `SHA256SUMS` still hashing to their digest | 13/13 | 13 files |

## Verdict (root, re-derived)

The diagnosis reproduces from the raw writings. **Grammar** blanks frozen
speech: every train-0 mind emitted blank on every scheduled reason
(3390/3390). **Length** does not split the shared bandit bit set (66/66 at
lengths 10, 60 and 200). **Niche** does: per-author bandit seeds took
cross-author bit-set equality from 66/66 down to 16/48, while grid and
sequence stayed at 0/48.

Root also re-derived each row's stored verdict, open kind and noul from the
row's own balance, doubt and mass: 1280/1280 style agreement on every row
of every section (the counts are printed as their own checks in the log).

## A defect in root's own first checker, disclosed

Root's first pass compared per-niche aggregates against the sum of their
per-seed values and reported two failures. That invariant was wrong, not the
lane: the lane's `summarize` counts distinct values across a whole niche
group for the aggregate line and distinct values *within* a seed for the
per-seed line, and the two are not additive. Root fixed the checker to
re-derive both from the raw rows instead of summing them, and re-ran. The
lane's numbers were never adjusted to match root's checker.

## What this does and does not claim

- It claims the lane's recorded numbers are reproducible from the lane's own
  raw evidence under the lane's own frozen rules, with **0** of
  182 checks differing.
- It does **not** re-run the lane, re-tune any frozen threshold, or edit any
  lane file. The lane's pre-registration is unchanged.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational.

## Raw check log

```
ROOT INDEPENDENT VERIFICATION — writing-distinctness-diag
inputs: out/writings.jsonl (280 raw writings), out/diag.txt, out/census-posthoc.txt, the frozen prereg, and
        /home/proart/projects/tripartite-lfm/research/nightshift/SOCIETY-WRITING-DISTINCTNESS.md
claim side: the lane report and the lane note. evidence side: the raw JSONL.


checks: 182 | differing: 0
```
