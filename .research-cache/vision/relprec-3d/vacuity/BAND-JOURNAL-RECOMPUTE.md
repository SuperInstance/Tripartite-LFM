# BAND-JOURNAL-RECOMPUTE — independent recompute from landed JSON

One-lens evidence, access date 2026-12-30. Lane: grok4. `vacuity/BAND-JOURNAL-RECOMPUTE.md` was absent at write time, so this is the named recompute deliverable. Prior band-journal notes were left unchanged. The spike was not re-run. No crate was re-run. No README was edited. No git. Claim-binder design files were not opened. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files.

Inputs read:

- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-STATUS.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-FOLLOW.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-JSON-RECHECK.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-r2.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/BAND-JOURNAL-FOLLOW.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/critique/FUSE.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/results/spike_results.json`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/corpus/manifest.json`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`

Cited files found this session:

- `breakthroughs/rnd/band-journal-spike/results/spike_results.json` — found, 1323 lines, 46959 bytes
- `breakthroughs/rnd/band-journal-spike/corpus/manifest.json` — found, 44 lines, 2023 bytes
- `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md` — found
- landed band-journal notes named above — found
- parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md` — found

No cited file was missing. Search under `/home/proart/repofix2` for band-journal artifacts returned 0 files. No clone. [measured]

## 1. FUSE rank-1 kill sentence

`critique/FUSE.md:108` [measured]:

> On a public CadQuery/build123d revision history, the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges.

JSON `pre_registered.kill` at `spike_results.json:17` is a different sentence: "stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)". [measured]

`SPIKE-RESULTS.md:23-25` quotes the FUSE sentence with `<2x` in place of `<2×`. [measured]

This recompute applies the FUSE sentence as the death condition and reports the JSON restatement beside it.

## 2. Manifest line re-read

Re-read of `corpus/manifest.json` this session [measured]:

- `manifest.json:12`: `"first_parent_revisions": 65,`
- `manifest.json:14`: `"created": "2021-07-11T13:46:15Z",`
- `manifest.json:25`: `"first_parent_revisions": 210,`
- `manifest.json:36`: `"commits_total": 297,`
- `manifest.json:37`: `"first_parent_revisions": 145,`

cq_warehouse `first_parent_revisions` **65** is at **line 12**. gridfinity_build123d `first_parent_revisions` **145** is at **line 37**. Line **36** is `commits_total` **297**. [measured]

JSON S2 `revisions`: cq_warehouse 65 at `spike_results.json:25`; bd_warehouse 210 at `:459`; gridfinity_build123d 145 at `:893`. Sum 65+210+145 = **420**. Manifest integers 65 / 210 / 145 match those JSON counts. [measured] [inferred sum]

## 3. Independent recompute from landed JSON

Method: S2 stored-record ratio = scope `value_records` / rung `records_total_lossless`. Python 3 `/` on the landed integers. Declared ladder from `spike_results.json:3-11`: `{1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}`. [measured]

On every S2 rung, `value_records_naive` equals the scope `value_records`, `records_total_lossless` is constant across the seven rungs, and the JSON field `records_ratio_naive_over_lossless` equals the Python quotient. 0 S2 field mismatches. [measured]

### 3.1 S2 stored-record ratios across the declared band ladder

| corpus | rung | naive value records | stored records | Python quotient | JSON ratio | JSON lines |
|---|---|---:|---:|---|---|---|
| cq_warehouse | 1/64 | 2207 | 125 | 17.656 | 17.656 | `json:33,53-55` |
| cq_warehouse | 1/32 | 2207 | 125 | 17.656 | 17.656 | `json:80-82` |
| cq_warehouse | 1/16 | 2207 | 125 | 17.656 | 17.656 | `json:107-109` |
| cq_warehouse | 1/8 | 2207 | 125 | 17.656 | 17.656 | `json:134-136` |
| cq_warehouse | 1/4 | 2207 | 125 | 17.656 | 17.656 | `json:161-163` |
| cq_warehouse | 1/2 | 2207 | 125 | 17.656 | 17.656 | `json:188-190` |
| cq_warehouse | 1 | 2207 | 125 | 17.656 | 17.656 | `json:215-217` |
| bd_warehouse | 1/64 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:467,487-489` |
| bd_warehouse | 1/32 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:514-516` |
| bd_warehouse | 1/16 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:541-543` |
| bd_warehouse | 1/8 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:568-570` |
| bd_warehouse | 1/4 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:595-597` |
| bd_warehouse | 1/2 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:622-624` |
| bd_warehouse | 1 | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | `json:649-651` |
| gridfinity_build123d | 1/64 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:901,921-923` |
| gridfinity_build123d | 1/32 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:948-950` |
| gridfinity_build123d | 1/16 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:975-977` |
| gridfinity_build123d | 1/8 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:1002-1004` |
| gridfinity_build123d | 1/4 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:1029-1031` |
| gridfinity_build123d | 1/2 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:1056-1058` |
| gridfinity_build123d | 1 | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | `json:1083-1085` |

Integer fractions: 2207/125, 1173/22, 4549/99. Python full quotients beside the printed 12-digit values [measured]:

| corpus | integer fraction | Python full quotient | printed 12-digit value | `format(q, ".12f")` | 12-digit == Python quotient |
|---|---|---|---|---|---|
| cq_warehouse | 2207/125 | 17.656 | 17.656 | 17.656000000000 | true |
| bd_warehouse | 1173/22 | 53.31818181818182 | 53.318181818182 | 53.318181818182 | false |
| gridfinity_build123d | 4549/99 | 45.94949494949495 | 45.949494949495 | 45.949494949495 | false |

JSON stores the Python quotients `17.656`, `53.31818181818182`, and `45.94949494949495`. It does not store the 12-digit prints `53.318181818182` and `45.949494949495`. `53.318181818182 == 1173/22` is false. `45.949494949495 == 4549/99` is false. `float("53.31818181818182") == 1173/22` is true. `float("45.94949494949495") == 4549/99` is true. [measured]

S2 stored-record ratios stay constant at every rung of the declared ladder. Minimum S2 stored-record ratio is **17.656**. [measured]

### 3.2 M-exact digest mismatches

JSON `exact_replay.digest_mismatches` and `digests_checked` on S2 [measured]:

| corpus | S2 checked | S2 mismatches | JSON lines |
|---|---:|---:|---|
| cq_warehouse | 65 | 0 | `json:42-43` |
| bd_warehouse | 210 | 0 | `json:476-477` |
| gridfinity_build123d | 145 | 0 | `json:910-911` |

S2 checked 65+210+145 = 420; mismatches **0 of 420**. [measured] [inferred sum]

S1 mismatches are also 0 of 65, 0 of 210, 0 of 145 (`json:257-258,691-692,1125-1126`). S1 checked 420; mismatches 0. [measured]

All six `"digest_mismatches"` fields in the JSON are `0` (`json:43,258,477,692,911,1126`). [measured]

`SPIKE-RESULTS.md:104-105` prints digests checked 65 / 210 / 145 and mismatches 0 / 0 / 0. [measured]

### 3.3 M-lossless interval violations

JSON rung field `violations`: 42 rung records (3 corpora × 2 scopes × 7 rungs), every value `0`. No `"violations"` field is nonzero. S2 sum of `violations` across 21 rungs = **0**. S1 sum = **0**. [measured]

S2 `violations` lines: `json:60,87,114,141,168,195,222,494,521,548,575,602,629,656,928,955,982,1009,1036,1063,1090`. [measured]

`SPIKE-RESULTS.md:101` prints 0 / 0 / 0 for M-lossless interval violations on all rungs, S2+S1. [measured]

## 4. Kill evaluation

Death clause 1, stored out-of-band records fall by <2× at the declared band ladder: does not fire. Every S2 stored-record ratio on every rung is at least 17.656. [inferred from the counts above]

Death clause 2, any replay digest diverges: does not fire. S2 `digest_mismatches` sum to 0 of 420. [measured]

JSON restatement beside the FUSE sentence: S2 stored-record ratios stay >= 2, lossless violations stay 0, exact digest mismatches stay 0. Every S2 rung has `event_records` > 0 and `decorative_vacuous` false. Minimum S2 `event_records` is 3 on bd_warehouse. [measured]

**The FUSE rank-1 kill does not fire.** [inferred]

## 5. Verdict

**HOLDS-WITH-BOUNDS.**

Landed S2 stored-record ratios stay at or above 2 (minimum JSON/Python quotient 17.656), S2 M-exact digest mismatches stay **0 of 420**, and M-lossless interval violations stay **0**. The FUSE rank-1 kill does not fire on those landed counts. A clean HOLD would overclaim: the stored-record ratio is flat across the declared ladder, and the measured win is journal-versus-snapshot sparsity. [measured] [inferred]

Landed verdict prints:

- `SPIKE-RESULTS.md:9` and `:146`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL.md:8`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-r2.md:7`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-JSON-RECHECK.md:115`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-FOLLOW.md:123`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-STATUS.md:114`: HOLDS-WITH-BOUNDS
- parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:13`: holds-with-bounds

## 6. Disagreements, left unsmoothed

Integer recomputes that match across the landed JSON, the manifest integers, and the band-journal notes:

- S2 revisions 65, 210, 145, sum 420
- stored-record integer fractions 2207/125, 1173/22, 4549/99
- M-exact digest mismatches 0 of 420 on S2
- M-lossless interval violations 0
- verdict HOLDS-WITH-BOUNDS
- kill does not fire on those counts

Decimal and line-cite disagreements:

1. **Task restatement versus JSON / Python quotients.** This recompute was told the prior independent recompute matched ratios `17.656 / 53.318181818182 / 45.949494949495`. JSON `spike_results.json:55,489,923` stores `17.656`, `53.31818181818182`, and `45.94949494949495`. Python `2207/125` is `17.656`. Python `1173/22` is `53.31818181818182`. Python `4549/99` is `45.94949494949495`. This recompute matches the JSON fields and the Python quotients. It does not match the 12-digit prints `53.318181818182` and `45.949494949495`.

2. **12-digit prints versus Python quotients.** Parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:54-57` prints `53.318181818182` and `45.949494949495`. Python `1173/22` is `53.31818181818182`. Python `4549/99` is `45.94949494949495`. `53.318181818182 == 1173/22` is false. `45.949494949495 == 4549/99` is false. `format(1173/22, ".12f")` = `53.318181818182`. `format(4549/99, ".12f")` = `45.949494949495`. Those 12-digit strings are rounded prints. `BAND-JOURNAL-JSON-RECHECK.md:47-49`, `BAND-JOURNAL-FOLLOW.md:87,142`, and `BAND-JOURNAL-STATUS.md:69,143` already recorded that float split. This recompute confirms it and does not replace the Python quotients with the rounded prints.

3. **cq manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `first_parent_revisions` 65 at `manifest.json:14`. Re-read: line 12 is `"first_parent_revisions": 65,`; line 14 is `"created": "2021-07-11T13:46:15Z",`. The integer 65 still matches. The line cite `:14` does not.

4. **gridfinity manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:26` cites gridfinity `first_parent_revisions` 145 at `manifest.json:36`. Re-read this session: line 36 is `"commits_total": 297,`; line 37 is `"first_parent_revisions": 145,`. The integer 145 still matches. The line cite `:36` does not.

5. **Kill-sentence wording, already recorded, not a numeric gate failure.** `FUSE.md:108` uses `<2×`. `SPIKE-RESULTS.md:23-25` uses `<2x`. JSON line 17 is the pass-form `records/bytes` sentence. `BAND-JOURNAL-r2.md:9` and `BAND-JOURNAL-JSON-RECHECK.md:107-113` already record those strings.

6. **r2 shortened decimals.** `BAND-JOURNAL-r2.md:27` prints `53.318` and `45.949`. JSON / Python print `53.31818181818182` and `45.94949494949495`. Integer fractions match.

No integer-count disagreement with the landed JSON appeared. The 12-digit ratio prints and the manifest line cites stay recorded beside this recompute.

## 7. Limits

No spike re-run. No crate re-run. No README edit. No git. This note is one-lens evidence, not a final lane decision. A later blind re-run is expected.

Sources: `critique/FUSE.md:108`; `breakthroughs/rnd/band-journal-spike/results/spike_results.json`; `breakthroughs/rnd/band-journal-spike/corpus/manifest.json`; `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`; `vacuity/BAND-JOURNAL.md`; `vacuity/BAND-JOURNAL-r2.md`; `vacuity/BAND-JOURNAL-FOLLOW.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK.md`; `vacuity/BAND-JOURNAL-STATUS.md`; parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md`.
