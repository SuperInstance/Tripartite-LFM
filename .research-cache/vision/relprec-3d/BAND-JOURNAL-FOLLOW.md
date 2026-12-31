# BAND-JOURNAL follow-through

One-lens audit, 2026-12-30. Evidence only. Recomputed from
`breakthroughs/rnd/band-journal-spike/results/spike_results.json`.
`SPIKE-RESULTS.md` was read as a secondary source and was not used as the
number source. FUSE.md §4 rank-1 kill text was read verbatim. DESIGN-GROK.md
was read only as band-semantics context. This note does not redesign the
algebra. Labels: `[measured]` recomputed from JSON counts; `[quoted]` taken
from a named file; `[inferred]` interpretation of those counts.

## Verdict

**holds-with-bounds**

The pre-registered kill does not fire on the stored counts. A clean hold
would overclaim: the stored-record ratio versus naive snapshots is flat
across the declared ladder, M-lossless replay is interval-typed, and the
spike journaled named dimension values rather than CAD geometry.

## Kill text

`[quoted]` FUSE.md §4 rank 1:

> On a public CadQuery/build123d revision history, the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges.

`[quoted]` JSON `pre_registered.kill`:

> stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)

This audit applies the FUSE sentence as the death condition, and reports the
JSON restatement beside it. Both are checked against recomputed counts.

## Recompute method

For each corpus and scope, stored-record ratio versus naive snapshots is
`value_records / stored_records`, using the JSON integer counts. Bytes ratios
are `naive_bytes / journal_bytes`. Out-of-band event cut is
`raw_change_events / event_records`. Stored ratio fields in the JSON were
checked against those quotients; 0 field mismatches. `records_total_lossless`
equals `decl_records + event_records + range_records` on every rung.
`wire.banded_static` equals `event_records` on every rung. Static and running
banded counts are identical on every rung.

Primary scope for the three corpus ratios is S2 (design-files). S1 is
reported beside it.

## Three corpus ratios (S2, stored records versus naive snapshots)

These ratios are constant at every ladder rung `{1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}`.

| corpus | naive value records | M-lossless stored records | stored-record ratio | M-exact stored records | M-exact stored-record ratio |
|---|---|---|---|---|---|
| cq_warehouse | 2207 | 125 | **17.656** | 125 | **17.656** |
| bd_warehouse | 1173 | 22 | **53.318181818182** | 22 | **53.318181818182** |
| gridfinity_build123d | 4549 | 99 | **45.949494949495** | 99 | **45.949494949495** |

`[measured]` 2207/125 = 17.656; 1173/22 = 53.318181818182; 4549/99 = 45.949494949495.

S1 stored-record ratios, also constant across the ladder: cq_warehouse
2241/126 = 17.785714285714; bd_warehouse identical to S2; gridfinity_build123d
7158/132 = 54.227272727273.

## Per corpus and mode

### cq_warehouse

S2, 65 revisions, 18 with change, 47 zero-change, 89 keys, 125 raw events,
naive 96519 B, 2207 value records.

| mode | stored records | stored-record ratio vs naive | bytes | bytes ratio vs naive | digest divergences | interval violations | zero-event rungs |
|---|---|---|---|---|---|---|---|
| M-lossless, all 7 rungs | 125 = 89 decl + 36 event + 0 range | 17.656 | 7049 B at 1/64 → 6560 B at 1 | 13.692580507873 → 14.713262195122 | not stored; replay is interval-typed | 0 at every rung | none; event_records = 36 at every rung |
| M-exact | 125 | 17.656 | 14049 B | 6.870168695281 | 0 of 65 | not stored (exact mode) | n/a (no ladder) |

S2 M-lossless reproductions at every rung: 206 exact, 2001 interval, 2207
checked, 0 violations. Out-of-band event cut versus raw: 125/36 = 3.472222222222
at every rung. Out-of-band records versus naive snapshots: 2207/36 = 61.305555555556.

S1: M-lossless stored-record ratio 17.785714285714; event_records = 36 at
every rung; interval violations 0; M-exact digest mismatches 0 of 65.

### bd_warehouse

S2, 210 revisions, 12 with change, 198 zero-change, 19 keys, 22 raw events,
naive 83658 B, 1173 value records.

| mode | stored records | stored-record ratio vs naive | bytes | bytes ratio vs naive | digest divergences | interval violations | zero-event rungs |
|---|---|---|---|---|---|---|---|
| M-lossless, all 7 rungs | 22 = 19 decl + 3 event + 0 range | 53.318181818182 | 1706 B at 1/64 → 1615 B at 1 | 49.037514654162 → 51.800619195046 | not stored; replay is interval-typed | 0 at every rung | none; event_records = 3 at every rung |
| M-exact | 22 | 53.318181818182 | 2921 B | 28.640191715166 | 0 of 210 | not stored (exact mode) | n/a (no ladder) |

S2 M-lossless reproductions at every rung: 45 exact, 1128 interval, 1173
checked, 0 violations. Out-of-band event cut versus raw: 22/3 = 7.333333333333
at every rung. Out-of-band records versus naive snapshots: 1173/3 = 391.

S1 counts are identical to S2 on this corpus.

### gridfinity_build123d

S2, 145 revisions, 15 with change, 130 zero-change, 70 keys, 99 raw events,
naive 399679 B, 4549 value records.

| mode | stored records | stored-record ratio vs naive | bytes | bytes ratio vs naive | digest divergences | interval violations | zero-event rungs |
|---|---|---|---|---|---|---|---|
| M-lossless, all 7 rungs | 99 = 70 decl + 28 event + 1 range | 45.949494949495 | 9015 B at 1/64 → 8658 B at 1 | 44.334886300610 → 46.162970662971 | not stored; replay is interval-typed | 0 at every rung | none; event_records = 28 at every rung |
| M-exact | 99 | 45.949494949495 | 14536 B | 27.495803522289 | 0 of 145 | not stored (exact mode) | n/a (no ladder) |

S2 M-lossless reproductions at every rung: 266 exact, 4283 interval, 4549
checked, 0 violations. Out-of-band event cut versus raw: 99/28 = 3.535714285714
at every rung. Out-of-band records versus naive snapshots: 4549/28 = 162.464285714286.

S1, 145 revisions, 19 with change, 126 zero-change, 93 keys, 132 raw events,
naive 603601 B, 7158 value records:

- M-lossless stored records = 132 at every rung; stored-record ratio
  54.227272727273 at every rung.
- event_records by rung: 38, 37, 37, 37, 36, 34, 33. range_records: 1, 2, 2,
  2, 3, 5, 6. decl_records = 93 throughout.
- bytes 11929 B at 1/64 → 11493 B at 1; bytes ratio 50.599463492330 →
  52.519011572261.
- interval violations 0 at every rung. Zero-event rungs: none. Minimum
  event_records = 33.
- out-of-band event cut versus raw: 132/38 = 3.473684210526 at 1/64, rising
  to 132/33 = 4.0 at rung 1.
- M-exact: 132 records, ratio 54.227272727273, 19299 B, bytes ratio
  31.276283745272, digest mismatches 0 of 145.

## Kill comparison

Death condition 1: stored out-of-band records fall by <2×.

`[measured]` On every corpus, scope, and ladder rung:

- stored-record ratio versus naive snapshots is at least 17.656 (S2) and
  17.785714285714 (S1). The <2× record-ratio death condition does not fire.
- out-of-band event cut versus raw change events is at least 3.472222222222
  (cq_warehouse S2) and at least 3.473684210526 (gridfinity S1 at 1/64). The
  <2× out-of-band-cut reading does not fire.
- out-of-band records versus naive snapshots are at least 61.305555555556.
- M-lossless bytes ratio versus naive is at least 13.692580507873 (cq S2 at
  1/64). M-exact bytes ratio is at least 6.870168695281.

Death condition 2: any replay digest diverges.

`[measured]` M-exact `digest_mismatches` = 0 on every corpus and both scopes.
S2 digests checked: 65 + 210 + 145 = 420, mismatches 0. S1 digests checked:
420, mismatches 0.

`[measured]` M-lossless JSON stores interval `violations`, not digest
mismatches. Violations = 0 on every rung, corpus, and scope. Interval-typed
reproductions dominate exact reproductions: cq S2 2001/2207, bd S2 1128/1173,
gridfinity S2 4283/4549 at every rung.

`[inferred]` M-lossless replay is the banded mode. Its stored check is
interval containment. Digest-identical replay is the M-exact check. The FUSE
digest sentence, applied to the stored M-exact fields, does not fire.

JSON restatement: drop >=2× at >=1 non-decorative rung, lossless violations
0, exact digest mismatches 0. `[measured]` Every rung has `event_records` > 0
and `decorative_vacuous` = false. Minimum event_records is 3 (bd_warehouse).
No ladder rung stored zero events. No ladder rung stored zero records.

The lane does not die on the stored counts.

## Why the verdict is holds-with-bounds

`[measured]` Stored-record ratio versus naive snapshots does not move when
the ladder rung changes. cq_warehouse S2 stays 125 records at 17.656 from
1/64 through 1. bd_warehouse stays 22 records at 53.318181818182.
gridfinity_build123d S2 stays 99 records at 45.949494949495. Only bytes, and
on gridfinity S1 only the event/range split, move with the rung.

`[measured]` M-exact, which stores every change and applies no band, already
matches the M-lossless stored-record ratio on every corpus and scope. The
record-count win versus naive snapshots is present before band gating.

`[measured]` event_records are constant across the ladder on cq_warehouse
S2/S1 (36), bd_warehouse S2/S1 (3), and gridfinity_build123d S2 (28). The
only ladder motion in event_records is gridfinity_build123d S1, 38 → 33.

`[measured]` Zero-change revisions are the majority: cq_warehouse 47/65,
bd_warehouse 198/210, gridfinity_build123d S2 130/145, S1 126/145.

`[inferred]` Those counts support a pass of the 2× and digest gates, and they
bound the pass: the measured stored-record win versus naive snapshots is
journal-versus-snapshot sparsity. Band-ladder compression of stored records
is unexercised on five of the six corpus-scope pairs.

`[quoted]` SPIKE-RESULTS.md §2 reports 8 named-parameter value changes across
420 revisions. That add/del/set split is not a field in `spike_results.json`,
so this audit does not recompute it. The JSON-visible bound is the constant
event_records ladder above.

## What the spike did not measure

The spike measured a **dimension-value journal**. The extractor records named
numeric scalar assignments from Python source as exact `Fraction` values.
Naive snapshots, M-lossless journals, and M-exact journals store those
dimension vectors. Replay checks dimension-vector interval containment
(M-lossless) and dimension-vector SHA-256 digests (M-exact).

The spike did not measure **CAD geometry replay**: no solid rebuild, no
mesh or B-rep digest, no geometric predicate, no kernel evaluation of the
journaled dimensions back into a part. A digest match on a dimension vector
is a match of named scalar assignments. It is not a match of the CAD
geometry those assignments would produce.

Also absent from `spike_results.json`:

- M-lossless digest-mismatch counts
- M-exact interval-violation counts
- wall-clock rebuild time
- unnamed inline call-argument literals as dimension keys
- add/del/set split of raw events

## Markdown cross-check

`[quoted]` SPIKE-RESULTS.md reports S2 bytes 13.69×–14.71×, 49.04×–51.80×,
44.33×–46.16× and value-record ratios 17.66×, 53.32×, 45.95×, with 0 interval
violations and 0 digest divergences. Those rounded figures match the
recomputed JSON quotients. This audit's verdict uses the recomputed counts.

## Sources

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/results/spike_results.json`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/critique/FUSE.md` §4 rank 1
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/band-algebra/DESIGN-GROK.md` (band semantics context only)
- spike sources `src/run_spike.py`, `src/journal.py`, `src/extract.py`, `src/common.py` (what was counted)

One-lens evidence. A later blind re-run is expected. This file is not a final
lane decision.
