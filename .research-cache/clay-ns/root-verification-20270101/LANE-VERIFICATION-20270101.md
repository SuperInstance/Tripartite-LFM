# ROOT LANE VERIFICATION — every frozen-protocol lane (2027-01-01)

[measured 2027-01-01, root] Independent verification of all ten
frozen-protocol lanes the estate accumulated while grok's provider credits
were exhausted. Root took every lane directly: it re-derived each lane's
recorded numbers from that lane's own raw artifacts, without trusting the
lane's summary or printed report, and disclosed what did not reproduce.

## Why this exists

The lanes are the estate's only large body of measured claims, and every one
of them was written by one agent under a frozen protocol. A negative is a
deliverable, but only if it is independently reproducible. The lanes'
crates are all `publish = false` and their pre-registrations say "root gates
and publishes — this lane publishes nothing", so there is nothing here to
publish; what there *is* to do is make sure the numbers survive an auditor
who never trusts the writer.

## Method

- The lane's summary note and the lane's printed report are used **only as
  the CLAIM side** of every comparison. They are never an input to a
  re-derivation.
- Every number is re-derived from raw artifacts: scored rows, raw JSONL
  writings, binary residual chains, per-step score dumps.
- Predicates are transcribed from each lane's own frozen
  `PRE-REGISTRATION.md` / `PREREG.md`, including the frozen kill bars and
  admission conditions.
- **No lane file was edited.** No threshold was re-tuned. Where root's own
  checker was wrong, the checker was fixed — never the lane's numbers.
- The checkers are root-written, Python 3 standard library only, zero
  third-party dependencies, and live in `research/nightshift/tools/`.

## Results

| lane | lane branch | checks | differing | root note |
|---|---|---:|---:|---|
| society-foil-discrimination | `grok/grok4-20261231` | 90 | 0 | [ROOT-VERIFY-SOCIETY-FOIL-DISCRIMINATION.md](ROOT-VERIFY-SOCIETY-FOIL-DISCRIMINATION.md) |
| society-run-1 | `grok/grok4-20261231` | 170 | 0 | [ROOT-VERIFY-SOCIETY-RUN-1.md](ROOT-VERIFY-SOCIETY-RUN-1.md) |
| society-run-2 | `grok/grok4-20261231` | 186 | 0 | [ROOT-VERIFY-SOCIETY-RUN-2.md](ROOT-VERIFY-SOCIETY-RUN-2.md) |
| society-writing-distinctness | `grok/grok4-20261231` | 170 | 0 | [ROOT-VERIFY-SOCIETY-WRITING-DISTINCTNESS.md](ROOT-VERIFY-SOCIETY-WRITING-DISTINCTNESS.md) |
| writing-distinctness-diag | `grok/grok4-20261231` | 182 | 0 | [ROOT-VERIFY-WRITING-DISTINCTNESS-DIAG.md](ROOT-VERIFY-WRITING-DISTINCTNESS-DIAG.md) |
| residual-balance-doubt | `grok/residual-balance-20261231` | 26 | 0 | [ROOT-VERIFY-RESIDUAL-BALANCE-DOUBT.md](ROOT-VERIFY-RESIDUAL-BALANCE-DOUBT.md) |
| residual-load-bearing | `grok/residual-balance-20261231` | 10 | 0 | [ROOT-VERIFY-RESIDUAL-LOAD-BEARING.md](ROOT-VERIFY-RESIDUAL-LOAD-BEARING.md) |
| residual-contested-regime | `grok/residual-balance-20261231` | 9 | 0 | [ROOT-VERIFY-RESIDUAL-CONTESTED-REGIME.md](ROOT-VERIFY-RESIDUAL-CONTESTED-REGIME.md) |
| residual-changed-life | `grok/residual-balance-20261231` | 11 | 0 | [ROOT-VERIFY-RESIDUAL-CHANGED-LIFE.md](ROOT-VERIFY-RESIDUAL-CHANGED-LIFE.md) |
| residual-boundary-reframe | `grok/residual-balance-20261231` | 14 | **1** | [ROOT-VERIFY-RESIDUAL-BOUNDARY-REFRAME.md](ROOT-VERIFY-RESIDUAL-BOUNDARY-REFRAME.md) |
| **total** | | **868** | **1** | |

## The one difference

`residual-boundary-reframe` publishes "Best near-tie density is sequence
seed 3, **43/2560**". Root re-counted the raw per-step rows of all 24
lives: sequence seed 3 does hold the highest near-tie **count** (43/2560 =
0.016797) and the published number is correct, but the highest near-tie
**density** belongs to grid seed 2 at **3/122 = 0.024590**, because grid lives
are short. Root records this as one differing check.

The claim the superlative supports still holds and was re-derived: **0/24**
lives reach the frozen 1/20 bar on either split density or near-tie density,
and the best split density really is sequence seed 3 at 25/2560. The defect
is in the wording of a superlative, not in the numbers printed beside it and
not in the lane's conclusion.

## Root's own checker defects, found and disclosed

Three of root's checkers were wrong on their first run. In every case root
fixed the checker and re-ran; no lane number was ever adjusted to match
root's code.

1. **society-foil-discrimination** — the first checker read the act class
   from the wrong field and omitted the act restriction from the 12-condition
   admission predicate. Fixed; the re-derived admitted count stayed 0/1344.
2. **writing-distinctness-diag** — the first checker asserted that a niche
   aggregate equals the sum of its per-seed values. That invariant does not
   exist in the lane's own metric definitions: the aggregate counts distinct
   values across the whole niche group, the per-seed line counts distinct
   values *within* that seed, and the two are not additive. Root replaced the
   assertion with a full re-derivation of both from the 280 raw writings.
3. **writing-distinctness-diag** — the same checker compared a string claim
   against an integer re-derivation, and its `SHA256SUMS` reader stripped the
   leading dot off `.gitignore`. Both are root-side bugs.

## What root did NOT verify, stated plainly

- **Nothing was re-run.** Root re-derived from the artifacts the lanes
  recorded. A lane that mis-recorded its own run would not be caught here.
- `residual-boundary-reframe` recorded one score dump, not a two-process
  pair, so its replay check has zero pairs. Root reports it as 0
  comparisons rather than claiming a byte-identical replay that was never
  performed.
- `within-cell overturns` for `residual-balance-doubt` is not re-derivable
  from the chain, because the chain stores no score vector. Root checked it
  against the lane's own recorded counter and disclosed that it is a
  table-vs-counter check, not a row-level re-derivation.
- Each lane's "verdict of kind" is **reported**, not re-derived: the checker
  confirms the lane states a verdict, not that the verdict is right.
- The estate's metadata conformance (six crates with a wrong or missing
  `repository` field, ten without a declared MSRV) is a separate queued pass
  and is not covered here.

## What this does and does not claim

- It claims that **867 of 868** recorded numbers across ten lanes are
  reproducible from those lanes' own raw evidence under their own frozen
  rules, and that the one exception is a superlative whose supporting
  conclusion still holds.
- It does **not** claim the estate's instruments are right about anything
  beyond what they measured, and it re-tunes nothing.
- It makes no consciousness claim. "Society", "life", "voice" and
  "recognition" stay operational throughout.

## Reproducing this

The lane artifacts live on the lane branches, not on `main`. Each root note
carries the exact two-line command that produced its check log:

```
git archive origin/grok/grok4-20261231 .research-cache/rnd/society-run-1 | tar x -C $SCRATCH
python3 research/nightshift/tools/rescore_society_run.py $SCRATCH/.research-cache/rnd/society-run-1 research/nightshift/SOCIETY-RUN-1.md
```

The checkers in `research/nightshift/tools/`:

| tool | lanes it verifies |
|---|---|
| `rescore_society.py` | society-foil-discrimination |
| `rescore_society_run.py` | society-run-1, society-run-2, society-writing-distinctness |
| `rescore_diag.py` | writing-distinctness-diag |
| `rescore_residual.py` | the five residual-balance lanes |