# BAND-JOURNAL-REMAIN-CHECK — parent re-read of the remain note

Access UTC: 2026-12-31T06:08Z. Parent re-read of `BAND-JOURNAL-REMAIN.md` (206 lines, sha256 `71bc123daee09497e288ece7e2ceb0daf7d64483aa2be0d207c198437c86f4c7`) against `spike_results.json`, `manifest.json`, `SPIKE-RESULTS.md`, `critique/FUSE.md`, and the landed band-journal notes. Original remain note left unchanged. No spike re-run. No crate re-run. No git. No README edit. Claim-binder design files were not read. Labels: [measured], [inferred], [unverified]. One-lens evidence.

## Recompute `[measured]`

`spike_results.json` is 1323 lines and 46959 bytes. `manifest.json` is 44 lines.

| Item | Remain note | Parent re-read | Match |
|---|---|---|---|
| cq S2 revisions / value / stored | 65 / 2207 / 125 | `json:25`, `:33`, `:54` | yes |
| bd S2 revisions / value / stored | 210 / 1173 / 22 | `json:459`, `:467`, `:488` | yes |
| gridfinity S2 revisions / value / stored | 145 / 4549 / 99 | `json:893`, `:901`, `:922` | yes |
| Python quotients | 17.656 / 53.31818181818182 / 45.94949494949495 | same, constant on all 7 S2 rungs | yes |
| S2 digest mismatches | 0 of 420 | `json:42-43`, `:476-477`, `:910-911` | yes |
| six `digest_mismatches` fields | all 0 | lines 43, 258, 477, 692, 911, 1126 | yes |
| `violations` fields | 42 fields, all 0 | 42 fields, 0 nonzero | yes |
| `manifest.json:12` | cq `first_parent_revisions` 65 | line 12 | yes |
| `manifest.json:36` | `commits_total` 297 | line 36 | yes |
| `manifest.json:37` | gridfinity `first_parent_revisions` 145 | line 37 | yes |
| FUSE kill | `FUSE.md:108` | line 108 | yes |
| JSON kill | `json:17` pass-form sentence | line 17 | yes |
| SPIKE verdict | `:9` and `:146` HOLDS-WITH-BOUNDS | lines 9 and 146 | yes |
| SPIKE 8-change prose | `:66` | line 66 | yes |
| JSON `value_change` / `named_parameter` / `inline` | 0 hits | 0 hits | yes |

S2 revisions 65+210+145 = 420. Digest mismatches 0 of 420. Minimum S2 stored-record ratio 17.656. The FUSE kill does not fire on those counts. Verdict HOLDS-WITH-BOUNDS holds. A clean HOLD would overclaim.

12-digit prints `53.318181818182` and `45.949494949495` are not equal to the Python quotients. Parent-directory `BAND-JOURNAL-FOLLOW.md:54-55` prints those rounded values. Left unsmoothed, matching the remain note.

## Cite disagreements, unsmoothed

1. `BAND-JOURNAL-REMAIN.md:153` cites `BAND-JOURNAL-STATUS.md:114` for HOLDS-WITH-BOUNDS. Line 114 is blank. The verdict sentence is line 115. `BAND-JOURNAL-RECOMPUTE.md:147` carries the same `:114` cite. The verdict itself matches.

2. `BAND-JOURNAL-REMAIN.md:158` cites `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` for HOLDS-WITH-BOUNDS. Line 26 is blank. The verdict sentence is line 27.

3. The remain note's other landed verdict cites that this check opened matched: `BAND-JOURNAL.md:8`, `BAND-JOURNAL-r2.md:7`, `BAND-JOURNAL-JSON-RECHECK.md:115`, `BAND-JOURNAL-FOLLOW.md:123`, `BAND-JOURNAL-FOLLOW-CHECK.md:18`, `BAND-JOURNAL-JSON-RECHECK-CHECK.md:22`, `BAND-JOURNAL-STATUS-CHECK.md:20`.

Integer companions still match. The two off-by-one verdict cites stay on this check. The remain note was not edited.

## Verdict

S2 ratios, digest mismatches, lossless violations, and manifest lines match the remain note. Verdict stays HOLDS-WITH-BOUNDS. Commit-safe: no, because `BAND-JOURNAL-STATUS.md:114` is blank and `BAND-JOURNAL-RECOMPUTE-CHECK.md:26` is blank. The original note was not edited. One-lens evidence, not a final lane decision.
