# BAND-JOURNAL-FOLLOW-r2 — follow-through after remain, recompute, and census

One-lens evidence, access date 2026-12-30 local / 2026-12-31 UTC. Lane: grok4. `vacuity/BAND-JOURNAL-FOLLOW-r2.md` was absent at write time, so this is the named follow-through at that path. Prior notes were left unchanged. The spike was not re-run. CadQuery was not re-run. Counts below come from landed files only. Claim-binder design files were not opened. No git. No delete. Labels: [measured] a landed file read this session; [inferred] arithmetic or kill reading from those files; [unverified] a prose claim that the landed JSON does not store. This file is one-lens evidence, not a final lane decision. A later blind re-run is expected.

## 0. Destination and required re-reads

`BAND-JOURNAL-FOLLOW-r2.md` was absent, so this write uses that path. [measured]

Inputs re-read this session, left unchanged:

| file | this session |
|---|---|
| `vacuity/BAND-JOURNAL-FOLLOW.md` | 156 lines, sha256 `1758793e98c5b781f7894325bc3cfd18e2734f8562e1f35f6a9e59b37113b20d` |
| `vacuity/BAND-JOURNAL-REMAIN.md` | 206 lines, sha256 `71bc123daee09497e288ece7e2ceb0daf7d64483aa2be0d207c198437c86f4c7` |
| `vacuity/BAND-JOURNAL-REMAIN-CHECK.md` | 43 lines, sha256 `879398eb110c0a9abee73b6010e36cafd5b08f8e36bb39986cccaa0dedfff104` |
| `vacuity/BAND-JOURNAL-RECOMPUTE.md` | 181 lines, sha256 `368f9ec97ecb95bc0bbd284445daacc3363be574dfecad1146fc9354cd279959` |
| `vacuity/BAND-JOURNAL-RECOMPUTE-CHECK.md` | 29 lines, sha256 `e0aa57b333a1608872066f4653fd865d98c5b54a18af4ed177269d87f701c926` |
| `vacuity/BAND-JOURNAL-STATUS.md` | 161 lines, sha256 `01f7a30fb57a7392723bcee33dbc546a618c21538f0c5917a36bb9ce02b11b3e` |
| `vacuity/BAND-JOURNAL-JSON-RECHECK.md` | 140 lines, sha256 `79ebe31022b76e3ca02abc2a250b63c5f7c1660856372f14a30281036c3542d6` |
| `vacuity/VACUITY-BAND-FOLLOW-r4.md` | 169 lines, sha256 `33b8f73ee3c1819cd2ee2d2ae9d7aebaf39f7af3d8b4ec493e90b5dd9961bcc5` |
| `vacuity/VACUITY-CENSUS.md` | 82 lines, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30` |
| `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md` | 239 lines, sha256 `4ddc534109bc2e9e6415db2c07f6b77a5aa8199b8cd01d7e03e325c64094a0dd` |
| task path `breakthroughs/rnd/band-journal-spike/spike_results.json` | absent |
| landed `breakthroughs/rnd/band-journal-spike/results/spike_results.json` | 46,959 bytes, sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`; `splitlines` 1323; newline count 1322; no trailing newline |
| task path `breakthroughs/rnd/band-journal-spike/manifest.json` | absent |
| landed `breakthroughs/rnd/band-journal-spike/corpus/manifest.json` | 44 lines, 2023 bytes, sha256 `2353f9f6b53cdedf688395d4449c71c185f5b6a0bf93de16234b97251aa8d432` |

[measured]

`VACUITY-BAND-FOLLOW-r4.md:15-18` already recorded the absent task-named root paths and the landed `results/` and `corpus/` copies. This session confirms both root paths still absent. Recompute below uses the landed copies. [measured]

## 1. Kill sentences, recorded beside each other

JSON `pre_registered.kill` at `results/spike_results.json:17` [measured]:

> stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)

That JSON string is the pass-form `records/bytes` sentence. [measured]

FUSE rank-1 kill sentence, as quoted in landed notes this session [measured]:

- `BAND-JOURNAL-FOLLOW.md:29` and `BAND-JOURNAL-JSON-RECHECK.md:16`: "On a public CadQuery/build123d revision history, the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges."
- `SPIKE-RESULTS.md:23-25` quotes that FUSE sentence with `<2x` in place of `<2×`.

This follow-through applies the FUSE death sentence as quoted in those landed notes, and reports the JSON pass-form sentence beside it. The wording split is already recorded at `BAND-JOURNAL-FOLLOW.md:31-35`, `BAND-JOURNAL-JSON-RECHECK.md:107-113`, `BAND-JOURNAL-STATUS.md:39`, `BAND-JOURNAL-RECOMPUTE.md:34`, and `BAND-JOURNAL-REMAIN.md:38`. [measured]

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

### 3.1 This recompute, beside the landed prints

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

Landed prints placed beside this recompute [measured]:

| source | cq | bd | gridfinity S2 |
|---|---|---|---|
| this recompute / JSON | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-FOLLOW.md:59,66,73,83-85` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-JSON-RECHECK.md:40-42` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-RECOMPUTE.md:90-92` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-REMAIN.md:94-96` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-STATUS.md:59-67` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-RECOMPUTE-CHECK.md:15-17` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `BAND-JOURNAL-REMAIN-CHECK.md:14` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `VACUITY-BAND-FOLLOW-r4.md:71-73` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `VACUITY-CENSUS.md:36` | 17.656 | 53.31818181818182 | 45.94949494949495 |
| `SPIKE-RESULTS.md:89-90` | 17.66x | 53.32x | 45.95x |
| `BAND-JOURNAL-STATUS.md:51-53` quoting parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:53-57` | 17.656 | 53.318181818182 | 45.949494949495 |
| `BAND-JOURNAL-JSON-RECHECK.md:53` quoting `BAND-JOURNAL-r2.md:27` | 17.656 | 53.318 | 45.949 |

S2 stored-record ratios stay constant at every rung of the declared ladder. Minimum S2 stored-record ratio is **17.656**. [measured]

S2 M-lossless bytes ratios move across the ladder while stored-record ratios stay flat: cq `13.692580507873457` → `14.71326219512195` (`json:52`, `:214`); bd `49.03751465416178` → `51.80061919504644` (`json:486`, `:648`); gridfinity `44.334886300610094` → `46.162970662970665` (`json:920`, `:1082`). Minimum S2 bytes ratio is **13.692580507873457**. Every S2 bytes ratio is **>= 2**. [measured]

`SPIKE-RESULTS.md:10` prints value-records **17.7x-54.2x**. S2 maximum Python quotient is **53.31818181818182**. Gridfinity S1 JSON ratio is **54.22727272727273** at every S1 rung (`json:1138` and the six later S1 rungs). The 54.2x header tracks that S1 print, beside the S2 maximum. [measured]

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

## 6. Kill evaluation

Death clause 1, stored out-of-band records fall by <2× at the declared band ladder: does not fire. Every S2 stored-record ratio on every rung is at least 17.656. [inferred from the counts above]

Death clause 2, any replay digest diverges: does not fire. S2 `digest_mismatches` sum to 0 of 420. [measured]

JSON pass-form sentence beside the FUSE sentence: S2 stored-record ratios stay >= 2, S2 M-lossless bytes ratios stay >= 2, lossless violations stay 0, exact digest mismatches stay 0. Every S2 rung has `event_records` > 0 and `decorative_vacuous` false. Minimum S2 `event_records` is 3 on bd_warehouse (`json:491`). [measured]

**The FUSE rank-1 kill does not fire on these landed counts.** [inferred]

## 7. Verdict

**HOLDS-WITH-BOUNDS.**

The bound is **band dormancy**: `SPIKE-RESULTS.md:148` prints 8 named-parameter value changes across 420 revisions. Landed S2 stored-record ratios stay at or above 2 (minimum JSON/Python quotient 17.656), S2 M-exact digest mismatches stay **0 of 420**, and M-lossless interval violations stay **0**. A clean HOLD would overclaim: the stored-record ratio is flat across the declared ladder, and the measured win is journal-versus-snapshot sparsity. [measured] [inferred]

Landed verdict prints re-opened this session:

- `SPIKE-RESULTS.md:9` and `:146`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-FOLLOW.md:123`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-JSON-RECHECK.md:115`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-STATUS.md:114`: blank
- `BAND-JOURNAL-STATUS.md:115`: **HOLDS-WITH-BOUNDS.**
- `BAND-JOURNAL-RECOMPUTE.md:136`: **HOLDS-WITH-BOUNDS.**
- `BAND-JOURNAL-RECOMPUTE-CHECK.md:26`: blank
- `BAND-JOURNAL-RECOMPUTE-CHECK.md:27`: verdict sentence keeping **HOLDS-WITH-BOUNDS**
- `BAND-JOURNAL-REMAIN.md:142`: **HOLDS-WITH-BOUNDS.**
- `VACUITY-BAND-FOLLOW-r4.md:97`: HOLDS-WITH-BOUNDS
- `VACUITY-CENSUS.md:76`: HOLDS-WITH-BOUNDS

Blank-line cites reconfirmed this session [measured]:

- `BAND-JOURNAL-STATUS.md` line 114 is blank. The verdict is line 115.
- `BAND-JOURNAL-RECOMPUTE-CHECK.md` line 26 is blank. The verdict is line 27. Line 25 is `## Verdict`.

## 8. Cite splits that remain

Integer recomputes that match across the landed JSON, the manifest integers, and the later band-journal notes:

- S2 revisions 65, 210, 145, sum 420
- stored-record integer fractions 2207/125, 1173/22, 4549/99
- Python / JSON quotients 17.656, 53.31818181818182, 45.94949494949495
- M-exact digest mismatches 0 of 420 on S2
- M-lossless interval violations 0
- verdict HOLDS-WITH-BOUNDS
- kill does not fire on those counts

Cite, decimal, path, and wording splits left unsmoothed:

1. **JSON `pre_registered.kill` versus the FUSE sentence.** JSON line 17 is the pass-form `records/bytes` sentence. Landed notes quote FUSE.md:108 as the death sentence with `<2×`. `SPIKE-RESULTS.md:23-25` uses `<2x`. This follow-through does not treat that wording difference as a numeric kill-gate failure. The two sentences stay recorded beside each other.

2. **Rounded 12-digit prints versus full Python quotients.** `BAND-JOURNAL-STATUS.md:51-53` quotes parent-directory prints `53.318181818182` and `45.949494949495`. JSON `spike_results.json:489` and `:923` store `53.31818181818182` and `45.94949494949495`. Python `1173/22` is `53.31818181818182`. Python `4549/99` is `45.94949494949495`. Those 12-digit strings are rounded prints. `BAND-JOURNAL-FOLLOW.md:87,142`, `BAND-JOURNAL-JSON-RECHECK.md:48-49`, `BAND-JOURNAL-STATUS.md:69,143`, `BAND-JOURNAL-RECOMPUTE.md:91-94,165`, and `BAND-JOURNAL-REMAIN.md:190` already recorded that float split. This recompute confirms it and keeps the Python quotients.

3. **cq manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `first_parent_revisions` 65 at `manifest.json:14`. Re-read: line 12 is `"first_parent_revisions": 65,`; line 14 is `"created": "2021-07-11T13:46:15Z",`. The integer 65 still matches. The line cite `:14` does not.

4. **gridfinity manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:26` cites gridfinity `first_parent_revisions` 145 at `manifest.json:36`. Re-read this session: line 36 is `"commits_total": 297,`; line 37 is `"first_parent_revisions": 145,`. The integer 145 still matches. The line cite `:36` does not.

5. **JSON-RECHECK-CHECK still carried as matching `:36`.** `BAND-JOURNAL-FOLLOW.md:146` records that `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` says the gridfinity cite `:36` matches. This session re-opened `manifest.json:36` as `commits_total` 297. The FOLLOW note already recorded the split. The check file itself was outside this pass's required re-read list; the FOLLOW cite of that check remains on disk.

6. **STATUS verdict cite `:114`.** `BAND-JOURNAL-REMAIN.md:153` and `BAND-JOURNAL-RECOMPUTE.md:147` cite `BAND-JOURNAL-STATUS.md:114` for HOLDS-WITH-BOUNDS. Reconfirm: line 114 is blank. Line 115 is `**HOLDS-WITH-BOUNDS.**` The verdict itself matches. The line cite `:114` does not. `BAND-JOURNAL-REMAIN-CHECK.md:33` and `VACUITY-BAND-FOLLOW-r4.md:103` already recorded this miss.

7. **RECOMPUTE-CHECK verdict cite `:26`.** `BAND-JOURNAL-REMAIN.md:158` cites `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` for HOLDS-WITH-BOUNDS. Reconfirm: line 26 is blank. Line 27 is the verdict sentence. The verdict itself matches. The line cite `:26` does not. `BAND-JOURNAL-REMAIN-CHECK.md:35` and `VACUITY-BAND-FOLLOW-r4.md:105` already recorded this miss.

8. **SPIKE-RESULTS shortened decimals.** `SPIKE-RESULTS.md:89-90` prints cq 17.66x, bd 53.32x, gridfinity S2 45.95x. JSON / Python print 17.656, 53.31818181818182, and 45.94949494949495. Integer fractions match.

9. **r2 shortened decimals, as quoted by the JSON recheck.** `BAND-JOURNAL-JSON-RECHECK.md:53` records `BAND-JOURNAL-r2.md:27` printing `53.318` and `45.949`. JSON / Python print `53.31818181818182` and `45.94949494949495`. Integer fractions match.

10. **Task-named JSON and manifest paths.** This task named `breakthroughs/rnd/band-journal-spike/spike_results.json` and `manifest.json` in that spike directory. Both root paths are absent this session. Landed files are `results/spike_results.json` and `corpus/manifest.json`. `VACUITY-BAND-FOLLOW-r4.md:15-18,145-147` already recorded that path split.

11. **JSON line count.** Landed notes print 1323 lines. This session: `splitlines` 1323; newline count 1322; file has no trailing newline; 46,959 bytes; sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305` matches `VACUITY-BAND-FOLLOW-r4.md:16`.

12. **Commit-safe prints.** `BAND-JOURNAL-RECOMPUTE-CHECK.md:27` prints `Commit-safe: yes`. `BAND-JOURNAL-REMAIN-CHECK.md:43` prints `Commit-safe: no` because `BAND-JOURNAL-STATUS.md:114` is blank and `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` is blank. Both sentences stay on disk.

13. **STATUS "No GAP row."** `BAND-JOURNAL-STATUS.md:27` prints "No cited file was missing. No GAP row." `BAND-JOURNAL-REMAIN.md:171` records that this sentence is about cited files being present. The markdown-only 8-change census, the 68–80% coverage claim, and the unexercised S2 ladders stay open beside that status sentence.

14. **Census companion versus two-number law.** `VACUITY-CENSUS.md:36` ships band-journal as HOLDS-WITH-BOUNDS with S2 ratios beside digest mismatches **0 of 420**, and names the missing companion as `bound: band dormancy`. `VACUITY-CENSUS.md:11` states the two-number law as exclusion fraction beside every published band-certificate count, per rung. Those two census sentences stay beside each other. Section 9 records the remaining GAP.

No integer-count disagreement with the landed JSON appeared. The JSON kill sentence, the 12-digit ratio prints, the manifest line cites, and the blank-line verdict cites stay recorded beside this follow-through.

## 9. What is still GAP for the two-number law on this lane

Two-number law, as printed in `VACUITY-CENSUS.md:11`: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured]

Landed JSON fields that do ship, per S2 rung [measured]:

- stored-record ratio `records_ratio_naive_over_lossless`
- bytes ratio `bytes_ratio_naive_over_lossless`
- `event_records`, `range_records`, `decorative_vacuous`
- wire `oob_fraction_static`: cq S2 `0.288` at every rung (`json:71` and later cq S2 rungs); bd S2 `0.13636363636363635` (`json:505`); gridfinity S2 `0.2828282828282828` (`json:939`)

A text search of `spike_results.json` for `exclusion` returned 0 hits. The JSON stores no field named exclusion fraction. [measured]

What stays GAP on this lane:

1. **Per-rung exclusion fraction of named-parameter value changes is unpublished as a JSON census.** `SPIKE-RESULTS.md:65-67` prints 8 named-parameter value changes across 420 revisions (cq 0, bd 0, gridfinity 7 under S1 / 1 under S2). A text search of `spike_results.json` for `value_change`, `value_changes`, `named_parameter`, `named-parameter`, and `set_count` returned 0 hits. A walk of JSON values found no integer `8`. S2 `range_records` are 0 / 0 / 1 (`json:58,492,926`) and do not reconstruct the prose 8. The 8 remains [measured] as SPIKE-RESULTS prose and [unverified] as a JSON census. Without that census, a per-rung exclusion fraction over named-parameter value changes has no landed denominator on cq or bd, where the prose prints 0 value changes.

2. **`oob_fraction_static` is a different unit.** It is the out-of-band share of raw change events. On cq S2, raw events are 125 and banded events are 36 at every rung, so `oob_fraction_static` stays `0.288`. Those raw events include structural adds and dels. `SPIKE-RESULTS.md:53` prints cq S2 add/del/set **89 / 36 / 0**. The wire fraction is not a named-parameter value-change exclusion fraction, and this file does not relabel it as one. [measured]

3. **`decorative_vacuous` false is not an exclusion fraction.** Every S2 rung has `event_records` > 0, so `decorative_vacuous` is false. `SPIKE-RESULTS.md:170-174` still reports cq and bd ladders as UNEXERCISED. cq S2 `range_records` = 0 and `event_records` = 36 at every rung. bd S2 `range_records` = 0 and `event_records` = 3 at every rung. gridfinity S2 `range_records` = 1 and `event_records` = 28 at every rung. Only gridfinity S1 moves: `event_records` 38 → 33 and `range_records` 1 → 6 from rung 1/64 to rung 1 (`json:1140-1141,1302-1303`). Unexercised bands stay unproven. [measured]

4. **68–80% inline-literal coverage is still markdown-only.** `SPIKE-RESULTS.md:160-163` prints that 68–80% of numeric diff lines are unnamed inline call-argument literals. `spike_results.json` has no field named `inline`. No JSON numerator and denominator ship beside that share. [measured] [unverified as JSON]

5. **Census ships ratios beside digest mismatches.** `VACUITY-CENSUS.md:36` places S2 ratios beside digest mismatches 0 of 420. Digest mismatches are a replay companion. They are not the per-rung exclusion fraction named by the two-number law at `VACUITY-CENSUS.md:11`. The census row stays HOLDS-WITH-BOUNDS. The exclusion-fraction companion stays unpublished on this lane.

6. **Geometry-level CAD journaling, wall-clock rebuild, tamper campaign, and user-declared functional bands remain unmeasured in the landed JSON.** `SPIKE-RESULTS.md:158-159,213-222` already listed those next measurements. The landed JSON stores named-assignment replay counts and digests. [measured]

These GAPs do not fire the FUSE kill on the landed S2 counts. They keep the verdict at HOLDS-WITH-BOUNDS, with the bound named as band dormancy.

## 10. Limits

No spike re-run. No CadQuery re-run. No crate re-run. No README edit. No git. No delete. Claim-binder design files were not opened. Prior notes were not rewritten. The 8-change count and the 68–80% inline-literal share remain markdown-only. This note is one-lens evidence, not a final lane decision. A later blind re-run is expected.

Sources: `breakthroughs/rnd/band-journal-spike/results/spike_results.json`; `breakthroughs/rnd/band-journal-spike/corpus/manifest.json`; `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`; `vacuity/BAND-JOURNAL-FOLLOW.md`; `vacuity/BAND-JOURNAL-REMAIN.md`; `vacuity/BAND-JOURNAL-REMAIN-CHECK.md`; `vacuity/BAND-JOURNAL-RECOMPUTE.md`; `vacuity/BAND-JOURNAL-RECOMPUTE-CHECK.md`; `vacuity/BAND-JOURNAL-STATUS.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK.md`; `vacuity/VACUITY-BAND-FOLLOW-r4.md`; `vacuity/VACUITY-CENSUS.md`.
