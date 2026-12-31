# BAND-JOURNAL-EXCLUSION-REMAIN — exclusion-fraction remain after the band-journal follow-through

One-lens evidence, access date 2026-12-30 local / 2026-12-31 UTC. Lane: grok4. `vacuity/BAND-JOURNAL-EXCLUSION-REMAIN.md` was absent at write time, so this is the named remain at that path. Prior notes were left unchanged. The spike was not re-run. CadQuery was not re-run. Counts below come from landed files only. Claim-binder `DESIGN.md` was not opened. No git. No README edit. No delete. Labels: [measured] a landed file read this session; [inferred] arithmetic or kill reading from those files; [unverified] a prose claim that the landed JSON does not store. This file is one-lens evidence, not a final lane decision. A later blind re-run is expected.

## 0. Destination and required re-reads

`BAND-JOURNAL-EXCLUSION-REMAIN.md` was absent, so this write uses that path. [measured]

Inputs re-read this session, left unchanged:

| file | this session |
|---|---|
| `vacuity/BAND-JOURNAL-FOLLOW-r2.md` | 265 lines, sha256 `2c5186a087bdbc819bd64d6f7968c998a9a5f76b0a47e9d4614ca79425e98131` |
| `vacuity/BAND-JOURNAL-FOLLOW-r2-CHECK.md` | 23 lines, sha256 `1fd24954c0f2adffd30ad291dd2b4fc501d530919a23173c4349f42da6e26137` |
| `vacuity/BAND-JOURNAL-REMAIN.md` | 206 lines, sha256 `71bc123daee09497e288ece7e2ceb0daf7d64483aa2be0d207c198437c86f4c7` |
| `vacuity/BAND-JOURNAL-STATUS.md` | 161 lines, sha256 `01f7a30fb57a7392723bcee33dbc546a618c21538f0c5917a36bb9ce02b11b3e` |
| `vacuity/VACUITY-CENSUS.md` | 82 lines, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30` |
| landed `breakthroughs/rnd/band-journal-spike/results/spike_results.json` | 46,959 bytes, sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`; `splitlines` 1323; newline count 1322; no trailing newline |
| landed `breakthroughs/rnd/band-journal-spike/corpus/manifest.json` | 44 lines, 2023 bytes, sha256 `2353f9f6b53cdedf688395d4449c71c185f5b6a0bf93de16234b97251aa8d432` |
| `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md` | 239 lines, sha256 `4ddc534109bc2e9e6415db2c07f6b77a5aa8199b8cd01d7e03e325c64094a0dd` |

[measured]

Recompute below uses those landed spike copies. Spike was not re-run.

## 1. Two-number law

Two-number law, as printed in `VACUITY-CENSUS.md:11`: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured]

A stored-record ratio is the compression quotient `value_records / records_total_lossless`. That quotient is a different number from the exclusion fraction named by the two-number law. Digest mismatches are a replay companion. They are a different number from the exclusion fraction. [measured `VACUITY-CENSUS.md:11`; `BAND-JOURNAL-FOLLOW-r2.md:234,255`]

`VACUITY-CENSUS.md:36` ships band-journal as HOLDS-WITH-BOUNDS with S2 ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420**, and names the missing companion as `bound: band dormancy`. `VACUITY-CENSUS.md:11` states the two-number law as exclusion fraction beside every published band-certificate count, per rung. Those two census sentences stay beside each other. [measured]

## 2. Manifest line re-read

Re-open of `corpus/manifest.json` this session [measured]:

- `manifest.json:12`: `"first_parent_revisions": 65,`
- `manifest.json:14`: `"created": "2021-07-11T13:46:15Z",`
- `manifest.json:25`: `"first_parent_revisions": 210,`
- `manifest.json:36`: `"commits_total": 297,`
- `manifest.json:37`: `"first_parent_revisions": 145,`

cq_warehouse `first_parent_revisions` **65** is at **line 12**. bd_warehouse `first_parent_revisions` **210** is at **line 25**. gridfinity_build123d `first_parent_revisions` **145** is at **line 37**. Line **36** is `commits_total` **297**. [measured]

JSON S2 `revisions`: cq_warehouse 65 at `spike_results.json:25`; bd_warehouse 210 at `:459`; gridfinity_build123d 145 at `:893`. Sum 65+210+145 = **420**. Manifest integers 65 / 210 / 145 match those JSON counts. [measured] [inferred sum]

## 3. Independent recompute of S2 stored-record ratios

Method: S2 stored-record ratio = scope `value_records` / rung `records_total_lossless`. Python 3 `/` on the landed integers. Declared ladder from `spike_results.json:3-11`: `{1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}`. Spike was not re-run. [measured]

On every S2 rung, `value_records_naive` equals the scope `value_records`, `records_total_lossless` is constant across the seven rungs, and the JSON field `records_ratio_naive_over_lossless` equals the Python quotient. 0 S2 field mismatches. [measured]

### 3.1 This recompute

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

Integer fractions: 2207/125, 1173/22, 4549/99. Python full quotients are the values. Printed 12-digit decimals are rounded. [measured]

| corpus | integer fraction | Python full quotient | printed 12-digit value | `format(q, ".12f")` | 12-digit == Python quotient |
|---|---|---|---|---|---|
| cq_warehouse | 2207/125 | 17.656 | 17.656 | 17.656000000000 | true as a 3-digit print; `format` pads zeros |
| bd_warehouse | 1173/22 | 53.31818181818182 | 53.318181818182 | 53.318181818182 | false |
| gridfinity_build123d | 4549/99 | 45.94949494949495 | 45.949494949495 | 45.949494949495 | false |

`53.318181818182 == 1173/22` is false. `45.949494949495 == 4549/99` is false. `float("53.31818181818182") == 1173/22` is true. `float("45.94949494949495") == 4549/99` is true. JSON stores the Python quotients. [measured]

S2 stored-record ratios stay constant at every rung of the declared ladder. Minimum S2 stored-record ratio is **17.656**. [measured]

`SPIKE-RESULTS.md:10` prints value-records **17.7x-54.2x**. `SPIKE-RESULTS.md:89-90` prints `cq 17.66x, bd 53.32x, gridfinity S2 45.95x / S1 54.23x`. S2 maximum Python quotient is **53.31818181818182**. Gridfinity S1 JSON ratio is **54.22727272727273** at `json:1138`. The 54.2x header at `SPIKE-RESULTS.md:10` tracks that S1 print, beside the S2 maximum. [measured]

## 4. M-exact digest mismatches from the JSON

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

## 5. M-lossless interval violations from the JSON

JSON rung field `violations`: 42 rung records (3 corpora × 2 scopes × 7 rungs), every value `0`. No `"violations"` field is nonzero. S2 sum of `violations` across 21 rungs = **0**. S1 sum = **0**. [measured]

S2 `violations` lines: `json:60,87,114,141,168,195,222,494,521,548,575,602,629,656,928,955,982,1009,1036,1063,1090`. [measured]

`SPIKE-RESULTS.md:101` prints 0 / 0 / 0 for M-lossless interval violations on all rungs, S2+S1. [measured]

## 6. SPIKE-RESULTS verdict lines

Re-open of `SPIKE-RESULTS.md` this session [measured]:

- `SPIKE-RESULTS.md:9`: `**Verdict: HOLDS-WITH-BOUNDS.** The pre-registered kill gates PASS on all three`
- `SPIKE-RESULTS.md:138`: `## 6. Verdict and bounds`
- `SPIKE-RESULTS.md:146`: `**Verdict: HOLDS-WITH-BOUNDS**, bounds:`
- `SPIKE-RESULTS.md:148`: `1. **Band dormancy.** 8 named-parameter value changes across 420 revisions.`

## 7. Whether any landed band-journal file prints a per-rung exclusion fraction

Search this session: text `exclusion` in `breakthroughs/rnd/band-journal-spike/` (`SPIKE-RESULTS.md`, `README.md`, `results/spike_results.json`, `corpus/manifest.json`, `src/*.py`) returned **0 hits**. Text `exclusion` in `results/spike_results.json` returned **0 hits**. A walk of JSON values found no integer `8`. Text search of the JSON for `value_change`, `named_parameter`, and `set_count` returned 0 hits. [measured]

Landed band-journal files opened or grepped this session, and what they print beside stored-record counts:

| file | prints a per-rung exclusion fraction beside stored-record counts |
|---|---|
| `SPIKE-RESULTS.md` | no. Lines 89-90 print shortened value-record ratios. Lines 65-67 print corpus-wide 8 named-parameter value changes. Lines 101-105 print violations and digest mismatches. |
| `results/spike_results.json` | no. Stores `records_ratio_naive_over_lossless` per rung. Stores no field named exclusion. |
| `corpus/manifest.json` | no. Stores provenance integers. |
| `README.md` | no. 12-line artifact list. |
| `vacuity/BAND-JOURNAL.md` | no. Line 26 ships compression ratios beside **8 named-parameter value changes across 420 revisions**. That is a corpus-wide value-change count, not a per-rung exclusion fraction. |
| `vacuity/BAND-JOURNAL-r2.md` | no. Line 54 states the two-number law. Lines 60-63 restated bytes ratios beside 0 / 0 / 1 named-parameter value changes, zero-change fractions, and `range_records`. Line 87 names 8/420, zero-change fractions, and per-rung `range_records`. Line 91 names per-rung absorption fractions as a next measurement. None of those lines prints a per-rung exclusion fraction beside the stored-record counts. |
| `vacuity/BAND-JOURNAL-FOLLOW.md` | no. Prints stored-record integer fractions 2207/125, 1173/22, 4549/99. |
| `vacuity/BAND-JOURNAL-JSON-RECHECK.md` | no. Prints stored-record integer fractions and Python quotients. |
| `vacuity/BAND-JOURNAL-STATUS.md` | no. Prints Python / JSON stored-record quotients. |
| `vacuity/BAND-JOURNAL-REMAIN.md` | no. Prints Python / JSON stored-record quotients. |
| `vacuity/BAND-JOURNAL-RECOMPUTE.md` | no. Prints stored-record integer fractions. |
| `vacuity/BAND-JOURNAL-FOLLOW-r2.md` | no. Lines 234-255 record that the exclusion fraction stays unpublished, and that `oob_fraction_static` is a different unit. |
| `vacuity/BAND-JOURNAL-FOLLOW-r2-CHECK.md` | no. Line 14 records that FOLLOW-r2 does not invent a per-rung exclusion fraction. Line 19 records that digest mismatches are a replay companion. |
| parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md` | no. Lines 53-57 print stored-record ratios, including rounded 12-digit values. |
| `vacuity/VACUITY-CENSUS.md` | no. Line 36 ships S2 ratios beside digest mismatches 0 of 420. |

**No landed band-journal file prints a per-rung exclusion fraction beside the stored-record counts.** [measured]

The exclusion fraction stays **GAP**. This note invents no exclusion fraction. [measured]

Nearby landed numbers that stay in their own units:

1. **Stored-record ratios** 17.656 / 53.31818181818182 / 45.94949494949495 are compression quotients. They are the first number. They are not the exclusion fraction. [measured]
2. **Digest mismatches 0 of 420** are a replay companion. `VACUITY-CENSUS.md:36` places them beside the S2 ratios. They are not the per-rung exclusion fraction named at `VACUITY-CENSUS.md:11`. [measured]
3. **`oob_fraction_static`** is the out-of-band share of raw change events: cq S2 `0.288` at `json:71` and later cq S2 rungs; bd S2 `0.13636363636363635` at `json:505`; gridfinity S2 `0.2828282828282828` at `json:939`. Those raw events include structural adds and dels. `SPIKE-RESULTS.md:53` prints cq S2 add/del/set **89 / 36 / 0**. This file does not relabel `oob_fraction_static` as an exclusion fraction. [measured]
4. **`decorative_vacuous` false** is not an exclusion fraction. Every S2 rung has `event_records` > 0. cq S2 `range_records` = 0 and `event_records` = 36 at every rung (`json:57-58`). bd S2 `range_records` = 0 and `event_records` = 3 at every rung (`json:491-492`). gridfinity S2 `range_records` = 1 and `event_records` = 28 at every rung (`json:925-926`). `SPIKE-RESULTS.md:170-174` still reports cq and bd ladders as UNEXERCISED. [measured]
5. **8 named-parameter value changes across 420 revisions** remains [measured] as `SPIKE-RESULTS.md:65-67` prose and [unverified] as a JSON census. S2 `range_records` 0 / 0 / 1 (`json:58,492,926`) do not reconstruct the prose 8. Without that census, a per-rung exclusion fraction over named-parameter value changes has no landed denominator on cq or bd, where the prose prints 0 value changes. This note does not divide stored-record counts by 8, by 420, or by `range_records` to invent a fraction. [measured] [unverified as JSON]

## 8. Kill evaluation

JSON `pre_registered.kill` at `results/spike_results.json:17` [measured]:

> stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)

`SPIKE-RESULTS.md:23-25` quotes the FUSE sentence with `<2x`. This remain applies the landed counts to both sentences and reports them beside each other. [measured]

Death clause, stored out-of-band records fall by <2× at the declared band ladder: does not fire. Every S2 stored-record ratio on every rung is at least 17.656. [inferred from the counts above]

Death clause, any replay digest diverges: does not fire. S2 `digest_mismatches` sum to 0 of 420. [measured]

Lossless violations stay 0. [measured]

**The FUSE rank-1 kill does not fire on these landed counts.** [inferred]

## 9. Verdict

**HOLDS-WITH-BOUNDS.**

The recompute matches: S2 ratios **17.656** / **53.31818181818182** / **45.94949494949495**, digest mismatches **0 of 420**, lossless violations **0**. Those are Python quotients of the landed integers. The bound is **band dormancy**: `SPIKE-RESULTS.md:148` prints 8 named-parameter value changes across 420 revisions. A clean HOLD would overclaim: the stored-record ratio is flat across the declared ladder, and the measured win is journal-versus-snapshot sparsity. The per-rung exclusion fraction stays GAP. [measured] [inferred]

Landed verdict prints re-opened this session:

- `SPIKE-RESULTS.md:9` and `:146`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-FOLLOW-r2.md:165`: **HOLDS-WITH-BOUNDS.**
- `BAND-JOURNAL-FOLLOW-r2-CHECK.md:22`: HOLDS-WITH-BOUNDS, Commit-safe: **yes**
- `BAND-JOURNAL-REMAIN.md:142`: **HOLDS-WITH-BOUNDS.**
- `BAND-JOURNAL-STATUS.md:114`: blank
- `BAND-JOURNAL-STATUS.md:115`: **HOLDS-WITH-BOUNDS.**
- `VACUITY-CENSUS.md:76`: HOLDS-WITH-BOUNDS

Blank-line cites reconfirmed this session [measured]:

- `BAND-JOURNAL-STATUS.md` line 114 is blank. The verdict is line 115.
- `BAND-JOURNAL-RECOMPUTE-CHECK.md` line 26 is blank. The verdict is line 27. Line 25 is `## Verdict`.

## 10. Disagreements, left unsmoothed

Integer recomputes that match across the landed JSON, the manifest integers, and the later band-journal notes:

- S2 revisions 65, 210, 145, sum 420
- stored-record integer fractions 2207/125, 1173/22, 4549/99
- Python / JSON quotients 17.656, 53.31818181818182, 45.94949494949495
- M-exact digest mismatches 0 of 420 on S2
- M-lossless interval violations 0
- verdict HOLDS-WITH-BOUNDS
- kill does not fire on those counts

Cite, decimal, path, and wording splits left unsmoothed:

1. **STATUS line 114 blank; verdict on line 115.** `BAND-JOURNAL-STATUS.md:114` is blank. `BAND-JOURNAL-STATUS.md:115` is `**HOLDS-WITH-BOUNDS.**` `BAND-JOURNAL-REMAIN.md:153` cites `BAND-JOURNAL-STATUS.md:114` for HOLDS-WITH-BOUNDS. `BAND-JOURNAL-RECOMPUTE.md:147` carries the same `:114` cite. The verdict itself matches. The line cite `:114` does not. `BAND-JOURNAL-FOLLOW-r2.md:174-175` already recorded the blank line 114 and the verdict on line 115. This remain leaves that split unsmoothed.

2. **RECOMPUTE-CHECK verdict cite `:26`.** `BAND-JOURNAL-REMAIN.md:158` cites `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` for HOLDS-WITH-BOUNDS. Reconfirm: line 26 is blank. Line 27 is the verdict sentence. The verdict itself matches. The line cite `:26` does not.

3. **Rounded 12-digit prints versus full Python quotients.** Parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:54-57` prints `53.318181818182` and `45.949494949495`. `BAND-JOURNAL-STATUS.md:51-53` quotes those parent-directory prints. JSON `spike_results.json:489` and `:923` store `53.31818181818182` and `45.94949494949495`. Python `1173/22` is `53.31818181818182`. Python `4549/99` is `45.94949494949495`. Those 12-digit strings are rounded prints. This recompute keeps the Python quotients.

4. **cq manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `first_parent_revisions` 65 at `manifest.json:14`. Re-read: line 12 is `"first_parent_revisions": 65,`; line 14 is `"created": "2021-07-11T13:46:15Z",`. The integer 65 still matches. The line cite `:14` does not.

5. **gridfinity manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:26` cites gridfinity `first_parent_revisions` 145 at `manifest.json:36`. Re-read this session: line 36 is `"commits_total": 297,`; line 37 is `"first_parent_revisions": 145,`. The integer 145 still matches. The line cite `:36` does not.

6. **JSON-RECHECK-CHECK still carried as matching `:36`.** `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` writes: "The bd_warehouse cite `:25` and the gridfinity cite `:36` match." Re-read: `manifest.json:36` is `"commits_total": 297,`. The later notes recorded line 37. The check file still carries the `:36` match claim.

7. **SPIKE-RESULTS shortened decimals.** `SPIKE-RESULTS.md:89-90` prints cq 17.66x, bd 53.32x, gridfinity S2 45.95x. JSON / Python print 17.656, 53.31818181818182, and 45.94949494949495. Integer fractions match.

8. **r2 shortened decimals.** `BAND-JOURNAL-r2.md:27` prints `53.318` and `45.949`. JSON / Python print `53.31818181818182` and `45.94949494949495`. Integer fractions match.

9. **JSON `pre_registered.kill` versus the FUSE sentence.** JSON line 17 is the pass-form `records/bytes` sentence. `SPIKE-RESULTS.md:23-25` uses `<2x`. This remain does not treat that wording difference as a numeric kill-gate failure. The two sentences stay recorded beside each other.

10. **Census companion versus two-number law.** `VACUITY-CENSUS.md:36` ships band-journal as HOLDS-WITH-BOUNDS with S2 ratios beside digest mismatches **0 of 420**, and names the missing companion as `bound: band dormancy`. `VACUITY-CENSUS.md:11` states the two-number law as exclusion fraction beside every published band-certificate count, per rung. Those two census sentences stay beside each other. The exclusion-fraction companion stays GAP.

11. **BAND-JOURNAL.md and BAND-JOURNAL-r2.md companions versus exclusion fraction.** `BAND-JOURNAL.md:26` ships compression ratios beside 8 named-parameter value changes across 420 revisions. `BAND-JOURNAL-r2.md:56-63,87` restates ratios beside 8/420, zero-change fractions, and per-rung `range_records`. Those companions stay on disk. They are not a printed per-rung exclusion fraction. The exclusion fraction stays GAP.

12. **STATUS "No GAP row."** `BAND-JOURNAL-STATUS.md:27` prints "No cited file was missing. No GAP row." That sentence records that cited files were present. It does not close the unpublished per-rung exclusion fraction. The GAP stays recorded here beside that status sentence.

13. **Commit-safe prints.** `BAND-JOURNAL-FOLLOW-r2-CHECK.md:22` prints `Commit-safe: **yes**`. `BAND-JOURNAL-REMAIN-CHECK.md:43` prints `Commit-safe: no` because `BAND-JOURNAL-STATUS.md:114` is blank and `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` is blank. Both sentences stay on disk.

14. **JSON line count.** Landed notes print 1323 lines. This session: `splitlines` 1323; newline count 1322; file has no trailing newline; 46,959 bytes; sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`.

No integer-count disagreement with the landed JSON appeared. The JSON kill sentence, the 12-digit ratio prints, the manifest line cites, the blank-line verdict cites, and the unpublished exclusion fraction stay recorded beside this remain.

## 11. Limits

No spike re-run. No CadQuery re-run. No crate re-run. No README edit. No git. No delete. Claim-binder `DESIGN.md` was not opened. Prior notes were not rewritten. The 8-change count and the 68–80% inline-literal share remain markdown-only. The per-rung exclusion fraction remains GAP. This note invents no exclusion fraction. This note is one-lens evidence, not a final lane decision. A later blind re-run is expected.

Sources: `breakthroughs/rnd/band-journal-spike/results/spike_results.json`; `breakthroughs/rnd/band-journal-spike/corpus/manifest.json`; `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`; `breakthroughs/rnd/band-journal-spike/README.md`; `vacuity/BAND-JOURNAL-FOLLOW-r2.md`; `vacuity/BAND-JOURNAL-FOLLOW-r2-CHECK.md`; `vacuity/BAND-JOURNAL-REMAIN.md`; `vacuity/BAND-JOURNAL-STATUS.md`; `vacuity/VACUITY-CENSUS.md`; `vacuity/BAND-JOURNAL.md`; `vacuity/BAND-JOURNAL-r2.md`; `vacuity/BAND-JOURNAL-FOLLOW.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK-CHECK.md`; `vacuity/BAND-JOURNAL-RECOMPUTE.md`; `vacuity/BAND-JOURNAL-RECOMPUTE-CHECK.md`; `vacuity/BAND-JOURNAL-REMAIN-CHECK.md`; parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md`.
