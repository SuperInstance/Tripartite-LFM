# BAND-JOURNAL-EXCLUSION-FOLLOW-r2-CHECK — parent re-read of the exclusion follow-through

Access UTC: 2026-12-31T07:17Z. Parent re-read of `BAND-JOURNAL-EXCLUSION-FOLLOW-r2.md` against landed `spike_results.json`, `corpus/manifest.json`, `SPIKE-RESULTS.md`, `critique/FUSE.md`, and the band-journal notes the follow-through cites. Original note left unchanged: 267 lines, sha256 `0fe08a362ba96a0c756fceab1fdfab4a7042675cde6472c5d3f8bb73b663fb0b`. Spike not re-run. CadQuery not re-run. No git. No README edit. No delete. Claim-binder `DESIGN.md` was not opened. One-lens evidence, not a final lane decision.

`BAND-JOURNAL-EXCLUSION-FOLLOW-r2-CHECK.md` was absent before this write.

## Matched `[measured]`

- Landed JSON is 46,959 bytes, md5 `bebf8dbda51a18defbe05c4ee2e8b982`, sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`. `splitlines` 1323. Newline count 1322. No trailing newline.
- Manifest is 44 lines, 2,023 bytes, sha256 `2353f9f6b53cdedf688395d4449c71c185f5b6a0bf93de16234b97251aa8d432`. Line 12 is `"first_parent_revisions": 65,`. Line 14 is `"created": "2021-07-11T13:46:15Z",`. Line 25 is `"first_parent_revisions": 210,`. Line 36 is `"commits_total": 297,`. Line 37 is `"first_parent_revisions": 145,`.
- JSON S2 revisions 65 / 210 / 145 sit at lines 25 / 459 / 893. Sum 420.
- Independent S2 recompute: cq 2207/125 = 17.656, bd 1173/22 = 53.31818181818182, gridfinity 4549/99 = 45.94949494949495. Each quotient is constant on all seven rungs. JSON `records_ratio_naive_over_lossless` equals the Python quotient. 0 S2 field mismatches. S2 digest mismatches 0 of 420. S2 violations sum 0. All 42 `violations` fields are 0. All six `digest_mismatches` fields are 0.
- `FUSE.md` is 122 lines, sha256 `ba6196e00b7ef47c55c3d34d06c73187ab7c597d571d42824faa5f5d6ebd2cb6`. Line 108 is the death sentence with `<2×`. JSON line 17 is the pass-form records/bytes sentence.
- `BAND-JOURNAL-STATUS.md` line 114 is blank. Line 115 is `**HOLDS-WITH-BOUNDS.**`. `BAND-JOURNAL-RECOMPUTE-CHECK.md` line 25 is `## Verdict`. Line 26 is blank. Line 27 keeps HOLDS-WITH-BOUNDS.
- Text `exclusion` in the band-journal spike tree returned 0 hits. JSON keys contain no `exclus`.
- Note section 0 hashes of the remain, remain check, STATUS, RECOMPUTE-CHECK, SPIKE-RESULTS, FUSE, and VACUITY-CENSUS match this re-hash.
- The follow-through invents no per-rung exclusion fraction. The GAP stays. Verdict HOLDS-WITH-BOUNDS matches the recompute. The FUSE kill does not fire on these counts.

## Disagreements, left unsmoothed

- Rounded 12-digit prints, manifest line cites `:14` and `:36`, STATUS `:114`, and RECOMPUTE-CHECK `:26` stay as the note recorded them. This check reconfirmed the blank lines and the live manifest lines.
- PUBLICATIONS.md was not re-hashed in this check. The remain-CHECK md5 split stays on disk.

## Verdict

The follow-through matches the landed JSON: S2 ratios 17.656 / 53.31818181818182 / 45.94949494949495, digest mismatches 0 of 420, violations 0, verdict HOLDS-WITH-BOUNDS, exclusion fraction GAP. Commit-safe: **yes**, as one-lens evidence beside the unchanged note. No spike re-run.
