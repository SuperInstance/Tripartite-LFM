# BAND-JOURNAL-JSON-RECHECK — independent recompute from landed spike files

One-lens evidence, access date 2026-12-30. `vacuity/BAND-JOURNAL-JSON-RECHECK.md` was absent, so this is the first named recheck at that path. The spike was not re-run. Counts below come from landed files only. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files.

Inputs:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/results/spike_results.json`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/corpus/manifest.json`

Compared with:

- `vacuity/BAND-JOURNAL-r2.md`
- `vacuity/VACUITY-R2-CHECK.md`

Kill text from `critique/FUSE.md:108`, present this session: "On a public CadQuery/build123d revision history, the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges." [measured]

## 1. S2 first-parent revision counts

JSON field `revisions` on each S2 block, and manifest field `first_parent_revisions`:

| corpus | JSON S2 `revisions` | JSON line | manifest `first_parent_revisions` | manifest line |
|---|---:|---|---:|---|
| cq_warehouse | 65 | `spike_results.json:25` | 65 | `manifest.json:14` |
| bd_warehouse | 210 | `spike_results.json:459` | 210 | `manifest.json:25` |
| gridfinity_build123d | 145 | `spike_results.json:893` | 145 | `manifest.json:36` |

Sum: 65 + 210 + 145 = **420**. [measured] [inferred sum]

S1 `revisions` match the same three integers (`json:240,674,1108`). Manifest `commits_total` is 348 / 304 / 297 and is a different count. [measured]

`BAND-JOURNAL-r2.md:12` writes the same 65, 210, 145 and sum 420. That matches. [measured]

## 2. S2 stored-record ratios

Ratio = scope `value_records` / rung `records_total_lossless`. On every S2 rung, `value_records_naive` equals the scope `value_records`, and `records_total_lossless` is constant across the seven rungs. Python `/` quotients:

| corpus | integer fraction | Python quotient | JSON `records_ratio_naive_over_lossless` | JSON lines |
|---|---|---|---|---|
| cq_warehouse | 2207/125 | 17.656 | 17.656 at every S2 rung | `json:33,54-55` |
| bd_warehouse | 1173/22 | 53.31818181818182 | 53.31818181818182 at every S2 rung | `json:467,488-489` |
| gridfinity_build123d | 4549/99 | 45.94949494949495 | 45.94949494949495 at every S2 rung | `json:901,922-923` |

Prior notes 2207/125, 1173/22, 4549/99 match these integers. [measured]

`VACUITY-R2-CHECK.md:164-171,206` states that printed decimals `53.318181818182` and `45.949494949495` differ from Python `53.31818181818182` and `45.94949494949495`. Confirmed. Those 12-digit prints sit in `BAND-JOURNAL-FOLLOW.md:54-57`, not in `BAND-JOURNAL-r2.md`. Python:

- `1173/22` = `53.31818181818182`; `53.318181818182 == 1173/22` is false
- `4549/99` = `45.94949494949495`; `45.949494949495 == 4549/99` is false

No new float disagreement versus `VACUITY-R2-CHECK.md`. [measured]

`BAND-JOURNAL-r2.md:27` writes `cq S2 2207/125 = 17.656`; `bd 1173/22 = 53.318`; `gridfinity S2 4549/99 = 45.949`. The integer fractions match. The r2 decimals are shortened relative to the Python quotients `53.31818181818182` and `45.94949494949495`. `VACUITY-R2-CHECK.md:160,170-171` already recorded that shortening. [measured]

## 3. M-exact digest mismatches on S2

JSON `exact_replay.digest_mismatches` and `digests_checked`:

| corpus | S2 checked | S2 mismatches | JSON lines |
|---|---:|---:|---|
| cq_warehouse | 65 | 0 | `json:42-43` |
| bd_warehouse | 210 | 0 | `json:476-477` |
| gridfinity_build123d | 145 | 0 | `json:910-911` |

S2 checked 65+210+145 = 420; mismatches **0 of 420**. Prior claim 0 of 420 holds. [measured] [inferred sum]

S1 mismatches are also 0 of 65, 0 of 210, 0 of 145 (`json:257-258,691-692,1125-1126`). [measured]

`SPIKE-RESULTS.md:104-105` prints digests checked 65 / 210 / 145 and mismatches 0 / 0 / 0. [measured]

`BAND-JOURNAL-r2.md:31` writes `M-exact digest mismatches 0 of 65, 0 of 210, 0 of 145 on S2 and on S1`. That matches. [measured]

## 4. M-lossless interval violations

JSON rung field `violations`: 42 rung records (3 corpora × 2 scopes × 7 rungs), every value `0`. No `"violations"` field is nonzero. S2 sum of `violations` = **0**. S1 sum = **0**. Prior claim 0 holds. [measured]

`SPIKE-RESULTS.md:101` prints 0 / 0 / 0 for M-lossless interval violations on all rungs, S2+S1. [measured]

`BAND-JOURNAL-r2.md:31` writes interval violations 0 at every rung, both scopes. That matches. [measured]

## 5. Named-parameter value-change count

`SPIKE-RESULTS.md:65-67` prints: across all 420 revisions and both scopes there are **8 named-parameter value changes in total** (cq_warehouse 0, bd_warehouse 0, gridfinity 7 under S1 / 1 under S2). The same 8 appears at `SPIKE-RESULTS.md:148` and `:182`. [measured]

`spike_results.json` has no field named `value_change`, `value_changes`, `named_parameter`, `named-parameter`, or `set_count`. A search of the JSON text for those strings returned no hit. The integer `8` is not a JSON census field for named-parameter value changes. [measured]

The 8 is **SPIKE-RESULTS prose only**. It is not a JSON field. [measured]

`BAND-JOURNAL-r2.md:7,36,85,95` attributes the 8 to `SPIKE-RESULTS.md` and states in §7 that the 8-change count is printed in markdown and is not a JSON field. That matches this recompute. [measured]

JSON-visible S2 `range_records` are 0 / 0 / 1 (`json:58,492,926`). Those are journal RANGE counts, not a named-parameter value-change census, and they do not reconstruct the prose 8. [measured]

## 6. S2 bytes ratios, digest divergence, kill text, verdict

Every S2 M-lossless `bytes_ratio_naive_over_lossless` equals Python `naive_bytes / lossless_bytes`. Across 3 corpora × 7 rungs = 21 S2 lossless ratios, the minimum is `13.692580507873457` (cq_warehouse, rung 1/64, `json:52`) and the maximum is `51.80061919504644` (bd_warehouse, rung 1, `json:648`). Every one of those 21 ratios is **>= 2**. [measured]

S2 M-exact `naive_bytes_over_exact_bytes`: cq `6.870168695280803`, bd `28.64019171516604`, gridfinity `27.49580352228949` (`json:45,479,913`). Each is **>= 2**. [measured]

Any digest diverges: **no**. S2 `digest_mismatches` sum to 0. [measured]

Kill evaluation against FUSE.md:108:

- Death clause 1, stored out-of-band records fall by <2× at the declared band ladder: does not fire on the landed S2 bytes ratios or the landed S2 stored-record ratios. [inferred from the counts above]
- Death clause 2, any replay digest diverges: does not fire. 0 of 420 S2 mismatches. [measured]

Kill-text comparison, quoted without smoothing:

- FUSE.md:108: "the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges."
- SPIKE-RESULTS.md:23-25 quotes that sentence with `<2x` in place of `<2×`.
- JSON `pre_registered.kill` at `spike_results.json:17`: "stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)"
- BAND-JOURNAL-r2.md:9 quotes the FUSE sentence and also quotes the JSON kill string.

The FUSE death sentence is still present. The JSON kill string is a different sentence: pass form, `records/bytes`, `>=1 non-decorative rung`, and lossless violations beside digest mismatches. BAND-JOURNAL-r2.md:9 already records both strings. This recheck does not treat that wording difference as a numeric kill-gate failure. [measured]

SPIKE-RESULTS.md:9 and :146 print **HOLDS-WITH-BOUNDS**. BAND-JOURNAL-r2.md:7 prints the same verdict. Landed S2 bytes ratios stay >= 2, stored-record ratios stay >= 2, digest mismatches stay 0, and interval violations stay 0. The FUSE kill sentence still matches the landed SPIKE-RESULTS quote up to `×` versus `x`. Verdict stays **HOLDS-WITH-BOUNDS**. [measured] [inferred]

## 7. Disagreement list versus BAND-JOURNAL-r2.md

Integer recomputes that match BAND-JOURNAL-r2.md:

- S2 revisions 65, 210, 145, sum 420
- stored-record integer fractions 2207/125, 1173/22, 4549/99
- M-exact digest mismatches 0 of 420 on S2
- M-lossless interval violations 0
- 8 named-parameter value changes as SPIKE-RESULTS prose, not a JSON field
- every landed S2 bytes ratio >= 2; no digest divergence
- verdict HOLDS-WITH-BOUNDS

Decimal presentation that differs, without changing the integer fractions:

- `BAND-JOURNAL-r2.md:27,84` prints `53.318` and `45.949`
- Python / JSON print `53.31818181818182` and `45.94949494949495`

That shortening was already listed in `VACUITY-R2-CHECK.md:170-171,206`. This recheck confirms it. No new integer-count disagreement with `BAND-JOURNAL-r2.md` appeared.

`VACUITY-R2-CHECK.md` Python quotients `53.31818181818182` and `45.94949494949495` match this recompute. The 12-digit prints `53.318181818182` and `45.949494949495` still differ from those quotients. No new disagreement with `VACUITY-R2-CHECK.md` on those floats.

## 8. Limits

No spike re-run. No README edit. No git. The 8-change count remains markdown-only. This note is one-lens evidence, not a final lane decision. A later blind re-run is expected.
