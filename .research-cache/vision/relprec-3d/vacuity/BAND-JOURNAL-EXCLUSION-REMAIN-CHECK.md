# BAND-JOURNAL-EXCLUSION-REMAIN-CHECK — parent re-read of the exclusion-fraction remain

Access UTC: 2026-12-31T07:05Z. Parent re-read of `BAND-JOURNAL-EXCLUSION-REMAIN.md` against landed `spike_results.json`, `corpus/manifest.json`, `SPIKE-RESULTS.md`, and the band-journal notes the remain cites. `BAND-JOURNAL-EXCLUSION-REMAIN-CHECK.md` was absent before this write, so this file uses that path. Original remain note left unchanged. Prior band-journal notes left unchanged. Spike not re-run. CadQuery not re-run. Crate not re-run. No git. No README edit. No delete. Claim-binder `DESIGN.md` was not opened. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files. One-lens evidence, not a final lane decision. A later blind re-run is expected.

## 1. Remain identity and required re-hashes `[measured]`

- `BAND-JOURNAL-EXCLUSION-REMAIN.md` is 250 lines, 23,034 bytes, sha256 `e0c53f745fff2cb46991aa630ff3cd24833a33078a8a37865345140d4a2b39d5`, md5 `a0f57a4d502d4b2571d658e360b65043`. Trailing newline present. `splitlines` 250. The parent print of 250 lines and that sha256 matches this re-hash.
- Landed `breakthroughs/rnd/band-journal-spike/results/spike_results.json` is 46,959 bytes, sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`, md5 `bebf8dbda51a18defbe05c4ee2e8b982`. `splitlines` 1323. Newline count 1322. No trailing newline. Both hashes were taken from those same bytes. Earlier notes printed the md5. This remain prints the sha256. Both algorithms match the landed file. This check treats that as one byte identity.
- Landed `corpus/manifest.json` is 44 lines, 2,023 bytes, sha256 `2353f9f6b53cdedf688395d4449c71c185f5b6a0bf93de16234b97251aa8d432`. Matches remain section 0.
- Remain section 0 hashes of `BAND-JOURNAL-FOLLOW-r2.md` (265 lines, sha256 `2c5186a087bdbc819bd64d6f7968c998a9a5f76b0a47e9d4614ca79425e98131`), `BAND-JOURNAL-FOLLOW-r2-CHECK.md` (23 lines, sha256 `1fd24954c0f2adffd30ad291dd2b4fc501d530919a23173c4349f42da6e26137`), `BAND-JOURNAL-REMAIN.md` (206 lines, sha256 `71bc123daee09497e288ece7e2ceb0daf7d64483aa2be0d207c198437c86f4c7`), `BAND-JOURNAL-STATUS.md` (161 lines, sha256 `01f7a30fb57a7392723bcee33dbc546a618c21538f0c5917a36bb9ce02b11b3e`), `VACUITY-CENSUS.md` (82 lines, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30`), and `SPIKE-RESULTS.md` (239 lines, sha256 `4ddc534109bc2e9e6415db2c07f6b77a5aa8199b8cd01d7e03e325c64094a0dd`) match this session's re-hash.

Main-checkout `docs/PUBLICATIONS.md` this session: 200 lines, 53,634 bytes, md5 `bf7abe7f81af55ff39ec77fc0b81daa9`, sha256 `9b0f2a308c58d799cbdc2211aeb2f9372b9807ec7eca3e5af99b568ef8076ccf`. Trailing newline present. `splitlines` 200. A prior check recorded 200 lines and md5 `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`. The live line count still matches 200. The live md5 differs. The earlier print stays unsmoothed in section 5. `PUBLICATIONS.md` was not edited.

## 2. Manifest line re-read `[measured]`

Re-open of `corpus/manifest.json` this session:

- `manifest.json:12` is `"first_parent_revisions": 65,`
- `manifest.json:14` is `"created": "2021-07-11T13:46:15Z",`
- `manifest.json:25` is `"first_parent_revisions": 210,`
- `manifest.json:36` is `"commits_total": 297,`
- `manifest.json:37` is `"first_parent_revisions": 145,`

The remain cites those five lines. cq `first_parent_revisions` 65 is line 12. bd `first_parent_revisions` 210 is line 25. gridfinity `first_parent_revisions` 145 is line 37. Line 36 is `commits_total` 297. JSON S2 `revisions` 65 / 210 / 145 sit at `spike_results.json:25`, `:459`, and `:893`. Sum 65+210+145 = 420. Manifest integers match those JSON counts.

## 3. Independent recompute of S2 stored-record ratios `[measured]`

Method: S2 stored-record ratio = scope `value_records` / rung `records_total_lossless`. Python 3 `/` on the landed integers. Declared ladder from `spike_results.json:3-11`: `{1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}`. Spike was not re-run.

| corpus | value_records | stored records | Python quotient | JSON ratio | constant on 7 S2 rungs | S2 digest mismatches |
|---|---:|---:|---|---|---|---|
| cq_warehouse | 2207 | 125 | 17.656 | 17.656 | yes | 0 of 65 |
| bd_warehouse | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | yes | 0 of 210 |
| gridfinity_build123d | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | yes | 0 of 145 |

On every S2 rung, `value_records_naive` equals the scope `value_records`, `records_total_lossless` is constant across the seven rungs, and JSON `records_ratio_naive_over_lossless` equals the Python quotient. 0 S2 field mismatches. Minimum S2 stored-record ratio is 17.656. S2 checked 65+210+145 = 420. S2 digest mismatches **0 of 420**.

The remain prints 17.656 / 53.31818181818182 / 45.94949494949495 and digest mismatches 0 of 420. This recompute matches.

JSON cites the remain makes, re-opened this session and matching:

- cq S2: `json:25` revisions 65; `:33` value_records 2207; `:42-43` digests checked 65, mismatches 0; `:53-55` naive 2207, stored 125, ratio 17.656; later S2 rungs at the remain's `json:80-82,107-109,134-136,161-163,188-190,215-217` lines.
- bd S2: `json:459` revisions 210; `:467` value_records 1173; `:476-477` digests checked 210, mismatches 0; `:487-489` naive 1173, stored 22, ratio 53.31818181818182; later S2 rungs at `json:514-516,541-543,568-570,595-597,622-624,649-651`.
- gridfinity S2: `json:893` revisions 145; `:901` value_records 4549; `:910-911` digests checked 145, mismatches 0; `:921-923` naive 4549, stored 99, ratio 45.94949494949495; later S2 rungs at `json:948-950,975-977,1002-1004,1029-1031,1056-1058,1083-1085`.
- S2 `violations` lines `json:60,87,114,141,168,195,222,494,521,548,575,602,629,656,928,955,982,1009,1036,1063,1090` are all `0`.
- Six `"digest_mismatches"` fields at `json:43,258,477,692,911,1126` are all `0`. S1 checked 420; S1 mismatches 0.
- 42 `"violations"` fields, none nonzero. S2 sum 0. S1 sum 0.
- Gridfinity S1 JSON ratio at `json:1138` is `54.22727272727273`.

`53.318181818182 == 1173/22` is false. `45.949494949495 == 4549/99` is false. `float("53.31818181818182") == 1173/22` is true. `float("45.94949494949495") == 4549/99` is true. JSON stores the Python quotients. The remain records that split.

A stored-record ratio is `value_records / records_total_lossless`. That quotient is the compression number. Digest mismatches 0 of 420 are a replay companion. Neither number is the per-rung exclusion fraction named by the two-number law.

## 4. Line cites the remain makes, re-opened `[measured]`

- `spike_results.json:17` is `"kill": "stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)"`. Match.
- `BAND-JOURNAL-STATUS.md` line 114 is blank. Line 115 is `**HOLDS-WITH-BOUNDS.**` Match.
- `BAND-JOURNAL-RECOMPUTE-CHECK.md` line 25 is `## Verdict`. Line 26 is blank. Line 27 is the verdict sentence keeping HOLDS-WITH-BOUNDS. Match.
- `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. Line 10 prints value-records 17.7x-54.2x. Lines 23-25 quote the FUSE sentence with `<2x`. Line 53 prints cq S2 add/del/set 89 / 36 / 0. Lines 65-67 print 8 named-parameter value changes. Lines 89-90 print cq 17.66x, bd 53.32x, gridfinity S2 45.95x / S1 54.23x. Line 101 prints 0 / 0 / 0 interval violations. Lines 104-105 print digests checked 65 / 210 / 145 and mismatches 0 / 0 / 0. Line 138 is `## 6. Verdict and bounds`. Line 148 prints 8 named-parameter value changes across 420 revisions. Lines 170-174 still report cq and bd ladders as UNEXERCISED. Match.
- `VACUITY-CENSUS.md:11` states the two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Line 36 ships band-journal as HOLDS-WITH-BOUNDS with S2 ratios 17.656, 53.31818181818182, 45.94949494949495 beside digest mismatches 0 of 420, and names the missing companion as `bound: band dormancy`. Line 76 prints HOLDS-WITH-BOUNDS. Match.
- `BAND-JOURNAL-FOLLOW-r2.md:165` is `**HOLDS-WITH-BOUNDS.**` Lines 174-175 record STATUS line 114 blank and the verdict on line 115. Lines 234-255 record that the exclusion fraction stays unpublished and that `oob_fraction_static` is a different unit. Match.
- `BAND-JOURNAL-FOLLOW-r2-CHECK.md:14` records that FOLLOW-r2 does not invent a per-rung exclusion fraction. Line 19 records that digest mismatches are a replay companion. Line 22 prints HOLDS-WITH-BOUNDS and Commit-safe yes. Match.
- `BAND-JOURNAL-REMAIN.md:142` is `**HOLDS-WITH-BOUNDS.**` Line 153 cites `BAND-JOURNAL-STATUS.md:114` for HOLDS-WITH-BOUNDS. Line 158 cites `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` for HOLDS-WITH-BOUNDS. Match the remain's disagreement record.
- `BAND-JOURNAL-RECOMPUTE.md:147` cites `BAND-JOURNAL-STATUS.md:114` for HOLDS-WITH-BOUNDS. Match.
- `BAND-JOURNAL.md:26` ships compression ratios beside 8 named-parameter value changes across 420 revisions. Match.
- `BAND-JOURNAL-r2.md:27` prints `53.318` and `45.949`. Line 54 states the two-number law. Lines 60-63 restate bytes ratios beside 0 / 0 / 1 named-parameter value changes, zero-change fractions, and `range_records`. Line 87 names 8/420, zero-change fractions, and per-rung `range_records`. Line 91 names per-rung absorption fractions as a next measurement. Match.
- `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `first_parent_revisions` 65 at `manifest.json:14`. Line 26 cites gridfinity `first_parent_revisions` 145 at `manifest.json:36`. Match the remain's disagreement record.
- `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` still writes that the bd_warehouse cite `:25` and the gridfinity cite `:36` match. Match the remain's disagreement record.
- Parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:54-57` prints `53.318181818182` and `45.949494949495`. `BAND-JOURNAL-STATUS.md:51-53` quotes those parent-directory prints. Match.
- `BAND-JOURNAL-STATUS.md:27` prints "No cited file was missing. No GAP row." Match.
- `BAND-JOURNAL-REMAIN-CHECK.md:43` prints Commit-safe: no. Match.
- `oob_fraction_static`: cq S2 `0.288` at `json:71` and later cq S2 rungs; bd S2 `0.13636363636363635` at `json:505`; gridfinity S2 `0.2828282828282828` at `json:939`. cq S2 `range_records` 0 and `event_records` 36 at every rung (`json:57-58`). bd S2 `range_records` 0 and `event_records` 3 (`json:491-492`). gridfinity S2 `range_records` 1 and `event_records` 28 (`json:925-926`). Every S2 rung has `event_records` > 0 and `decorative_vacuous` false. Match.

Text `exclusion` in `breakthroughs/rnd/band-journal-spike/` (`SPIKE-RESULTS.md`, `README.md`, `results/spike_results.json`, `corpus/manifest.json`, `src/*.py`) returned 0 hits. Text `exclusion` in `results/spike_results.json` returned 0 hits. A walk of JSON values found no integer `8`. Text search of the JSON for `value_change`, `named_parameter`, and `set_count` returned 0 hits. `README.md` is a 12-line artifact list.

No landed band-journal file opened this session prints a per-rung exclusion fraction beside the stored-record counts. The remain invents no exclusion fraction. This check invents no exclusion fraction. The per-rung exclusion fraction stays **GAP**.

## 5. Disagreements, left unsmoothed

Integer recomputes that match across the landed JSON, the manifest integers, the remain, and this check:

- S2 revisions 65, 210, 145, sum 420
- stored-record integer fractions 2207/125, 1173/22, 4549/99
- Python / JSON quotients 17.656, 53.31818181818182, 45.94949494949495
- M-exact digest mismatches 0 of 420 on S2
- M-lossless interval violations 0
- verdict HOLDS-WITH-BOUNDS
- kill does not fire on those counts
- per-rung exclusion fraction GAP

Cite, decimal, path, wording, and hash splits left unsmoothed, as the remain recorded them, plus the PUBLICATIONS re-hash this check was asked to take:

1. **STATUS line 114 blank; verdict on line 115.** `BAND-JOURNAL-STATUS.md:114` is blank. `BAND-JOURNAL-STATUS.md:115` is `**HOLDS-WITH-BOUNDS.**` `BAND-JOURNAL-REMAIN.md:153` cites `BAND-JOURNAL-STATUS.md:114` for HOLDS-WITH-BOUNDS. `BAND-JOURNAL-RECOMPUTE.md:147` carries the same `:114` cite. The verdict itself matches. The line cite `:114` does not. This remain records the blank line 114 and the verdict on line 115. That split stays unsmoothed.

2. **RECOMPUTE-CHECK verdict cite `:26`.** `BAND-JOURNAL-REMAIN.md:158` cites `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` for HOLDS-WITH-BOUNDS. Line 26 is blank. Line 27 is the verdict sentence. The verdict itself matches. The line cite `:26` does not. This remain records the blank line 26 and the verdict on line 27.

3. **Rounded 12-digit prints versus full Python quotients.** Parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:54-57` prints `53.318181818182` and `45.949494949495`. `BAND-JOURNAL-STATUS.md:51-53` quotes those parent-directory prints. JSON `spike_results.json:489` and `:923` store `53.31818181818182` and `45.94949494949495`. Those 12-digit strings are rounded prints.

4. **cq manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `first_parent_revisions` 65 at `manifest.json:14`. Line 12 is `"first_parent_revisions": 65,`. Line 14 is `"created": "2021-07-11T13:46:15Z",`. The integer 65 still matches. The line cite `:14` does not.

5. **gridfinity manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:26` cites gridfinity `first_parent_revisions` 145 at `manifest.json:36`. Line 36 is `"commits_total": 297,`. Line 37 is `"first_parent_revisions": 145,`. The integer 145 still matches. The line cite `:36` does not.

6. **JSON-RECHECK-CHECK still carried as matching `:36`.** `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` writes: "The bd_warehouse cite `:25` and the gridfinity cite `:36` match." `manifest.json:36` is `"commits_total": 297,`. Later notes recorded line 37. The check file still carries the `:36` match claim.

7. **SPIKE-RESULTS shortened decimals.** `SPIKE-RESULTS.md:89-90` prints cq 17.66x, bd 53.32x, gridfinity S2 45.95x. JSON / Python print 17.656, 53.31818181818182, and 45.94949494949495. Integer fractions match.

8. **r2 shortened decimals.** `BAND-JOURNAL-r2.md:27` prints `53.318` and `45.949`. JSON / Python print `53.31818181818182` and `45.94949494949495`. Integer fractions match.

9. **JSON `pre_registered.kill` versus the FUSE sentence.** JSON line 17 is the pass-form `records/bytes` sentence. `SPIKE-RESULTS.md:23-25` uses `<2x`. This check does not treat that wording difference as a numeric kill-gate failure. The two sentences stay recorded beside each other.

10. **Census companion versus two-number law.** `VACUITY-CENSUS.md:36` ships band-journal as HOLDS-WITH-BOUNDS with S2 ratios beside digest mismatches 0 of 420, and names the missing companion as `bound: band dormancy`. `VACUITY-CENSUS.md:11` states the two-number law as exclusion fraction beside every published band-certificate count, per rung. Those two census sentences stay beside each other. The exclusion-fraction companion stays GAP.

11. **BAND-JOURNAL.md and BAND-JOURNAL-r2.md companions versus exclusion fraction.** `BAND-JOURNAL.md:26` ships compression ratios beside 8 named-parameter value changes across 420 revisions. `BAND-JOURNAL-r2.md:56-63,87` restates ratios beside 8/420, zero-change fractions, and per-rung `range_records`. Those companions stay on disk. They are not a printed per-rung exclusion fraction. The exclusion fraction stays GAP.

12. **STATUS "No GAP row."** `BAND-JOURNAL-STATUS.md:27` prints "No cited file was missing. No GAP row." That sentence records that cited files were present. It does not close the unpublished per-rung exclusion fraction. The GAP stays recorded here beside that status sentence.

13. **Commit-safe prints.** `BAND-JOURNAL-FOLLOW-r2-CHECK.md:22` prints `Commit-safe: **yes**`. `BAND-JOURNAL-REMAIN-CHECK.md:43` prints `Commit-safe: no` because `BAND-JOURNAL-STATUS.md:114` is blank and `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` is blank. Both sentences stay on disk. This remain records the blank lines rather than citing them as verdict lines.

14. **JSON line count.** Landed notes print 1323 lines. This session: `splitlines` 1323; newline count 1322; file has no trailing newline; 46,959 bytes; sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`; md5 `bebf8dbda51a18defbe05c4ee2e8b982`. Both hashes are of the same bytes.

15. **PUBLICATIONS.md live md5 versus the earlier print.** A prior check recorded main-checkout `docs/PUBLICATIONS.md` as 200 lines, md5 `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`. This session the live file is 200 lines, md5 `bf7abe7f81af55ff39ec77fc0b81daa9`, sha256 `9b0f2a308c58d799cbdc2211aeb2f9372b9807ec7eca3e5af99b568ef8076ccf`. The line count still matches. The md5 differs. The earlier print stays unsmoothed. `PUBLICATIONS.md` was not edited. The remain note does not cite PUBLICATIONS.md.

No integer-count disagreement with the landed JSON appeared. The JSON kill sentence, the 12-digit ratio prints, the manifest line cites, the blank-line verdict cites, the unpublished exclusion fraction, and the PUBLICATIONS md5 split stay recorded beside this check.

## 6. Verdict

**HOLDS-WITH-BOUNDS.**

The recompute matches the remain: S2 ratios **17.656** / **53.31818181818182** / **45.94949494949495**, digest mismatches **0 of 420**, lossless violations **0**. Those are Python quotients of the landed integers. The bound is **band dormancy**: `SPIKE-RESULTS.md:148` prints 8 named-parameter value changes across 420 revisions. A clean HOLD would overclaim: the stored-record ratio is flat across the declared ladder, and the measured win is journal-versus-snapshot sparsity. The per-rung exclusion fraction stays **GAP**. The FUSE rank-1 kill does not fire on these landed counts. [measured] [inferred]

The remain's required hashes, manifest cites, S2 recompute, digest sum, blank-line verdict cites, JSON kill cite, and GAP record match the landed files. Commit-safe: **yes**, as one-lens evidence beside the unchanged remain. The original remain note was not edited. Spike not re-run.

## 7. Limits

No spike re-run. No CadQuery re-run. No crate re-run. No README edit. No git. No delete. Claim-binder `DESIGN.md` was not opened. The remain note and prior band-journal notes were not rewritten. `PUBLICATIONS.md` was not edited. The 8-change count remains markdown-only. The per-rung exclusion fraction remains GAP. This check invents no exclusion fraction. This check is one-lens evidence, not a final lane decision. A later blind re-run is expected.

Sources: `vacuity/BAND-JOURNAL-EXCLUSION-REMAIN.md`; `breakthroughs/rnd/band-journal-spike/results/spike_results.json`; `breakthroughs/rnd/band-journal-spike/corpus/manifest.json`; `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`; `breakthroughs/rnd/band-journal-spike/README.md`; `docs/PUBLICATIONS.md`; `vacuity/BAND-JOURNAL-FOLLOW-r2.md`; `vacuity/BAND-JOURNAL-FOLLOW-r2-CHECK.md`; `vacuity/BAND-JOURNAL-REMAIN.md`; `vacuity/BAND-JOURNAL-STATUS.md`; `vacuity/VACUITY-CENSUS.md`; `vacuity/BAND-JOURNAL.md`; `vacuity/BAND-JOURNAL-r2.md`; `vacuity/BAND-JOURNAL-FOLLOW.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK-CHECK.md`; `vacuity/BAND-JOURNAL-RECOMPUTE.md`; `vacuity/BAND-JOURNAL-RECOMPUTE-CHECK.md`; `vacuity/BAND-JOURNAL-REMAIN-CHECK.md`; parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md`.
