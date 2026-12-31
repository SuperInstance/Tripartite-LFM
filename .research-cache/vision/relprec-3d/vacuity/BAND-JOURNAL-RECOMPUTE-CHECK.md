# BAND-JOURNAL-RECOMPUTE-CHECK — parent recompute from landed JSON

Access UTC: 2026-12-31T05:45Z. Parent recompute of `BAND-JOURNAL-RECOMPUTE.md` against `breakthroughs/rnd/band-journal-spike/results/spike_results.json` and `corpus/manifest.json`. Original recompute and prior band-journal notes left unchanged. No crate re-run. No git. No README edit. Blind lens: claim-binder design files were not opened. One-lens evidence.

## Manifest `[measured]`

- `manifest.json:12` is `"first_parent_revisions": 65,`
- `manifest.json:36` is `"commits_total": 297,`
- `manifest.json:37` is `"first_parent_revisions": 145,`

## S2 recompute `[measured]`

| corpus | value_records | stored records | Python quotient | JSON ratio | constant across 7 rungs | digest mismatches |
|---|---:|---:|---|---|---|---|
| cq_warehouse | 2207 | 125 | 17.656 | 17.656 | yes | 0 of 65 |
| bd_warehouse | 1173 | 22 | 53.31818181818182 | 53.31818181818182 | yes | 0 of 210 |
| gridfinity_build123d | 4549 | 99 | 45.94949494949495 | 45.94949494949495 | yes | 0 of 145 |

S2 digest mismatches sum to 0 of 420. JSON field `records_ratio_naive_over_lossless` equals the Python quotient on every S2 rung. 0 field mismatches.

Printed 12-digit values `53.318181818182` and `45.949494949495` are rounded. They are not equal to the Python quotients. The recompute records that split. This check confirms it.

FUSE line 108 is the rank-1 kill sentence quoted by the recompute.

## Verdict

The FUSE rank-1 kill does not fire on these landed counts. Minimum S2 stored-record ratio is 17.656. Verdict stays **HOLDS-WITH-BOUNDS**. Commit-safe: yes, as one-lens evidence beside the unchanged recompute.

No crate was re-run.
