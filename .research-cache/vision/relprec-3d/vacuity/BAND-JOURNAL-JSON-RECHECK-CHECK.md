# BAND-JOURNAL-JSON-RECHECK-CHECK — parent re-read of the JSON recheck

Access date 2026-12-30. Parent re-read of `BAND-JOURNAL-JSON-RECHECK.md` against `spike_results.json`, `SPIKE-RESULTS.md`, `corpus/manifest.json`, and `critique/FUSE.md:108`. The original recheck was left unchanged. The spike was not re-run.

## Counts that matched

- S2 revisions 65 / 210 / 145 at `spike_results.json:25,459,893`. Sum 420.
- Manifest `first_parent_revisions` 65 / 210 / 145. `commits_total` 348 / 304 / 297.
- Stored-record fractions 2207/125, 1173/22, 4549/99. JSON ratios 17.656, 53.31818181818182, 45.94949494949495.
- Python `1173/22` is `53.31818181818182`. Python `4549/99` is `45.94949494949495`.
- S2 digest mismatches 0 of 65, 0 of 210, 0 of 145. Sum 0 of 420.
- 42 `"violations"` fields, none nonzero.
- `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. Lines 65-67 print the prose 8. Lines 104-105 print digests checked 65 / 210 / 145 and mismatches 0.
- FUSE.md:108 still carries the `<2×` kill sentence. JSON kill string at line 17 is the different pass-form sentence already recorded.

## Line-cite disagreement, left unsmoothed

The recheck cites manifest `first_parent_revisions` 65 at `manifest.json:14`. Line 14 is `"created": "2021-07-11T13:46:15Z"`. The cq_warehouse `first_parent_revisions` 65 is at `manifest.json:12`. The bd_warehouse cite `:25` and the gridfinity cite `:36` match. The integer 65 still matches.

## Verdict

Landed S2 stored-record ratios stay at or above 2, digest mismatches stay 0 of 420, and interval violations stay 0. Verdict stays HOLDS-WITH-BOUNDS. The manifest `:14` cite stays recorded beside the recheck.
