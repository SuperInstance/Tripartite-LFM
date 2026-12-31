# BAND-JOURNAL — follow-through on the band-journal spike

Access date: 2026-12-30. Lane: grok4. One-lens. Spike was not re-run.
Source: `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md` `[measured-spike]` as recorded there.

## Verdict

**HOLDS-WITH-BOUNDS.** Kill gates PASS. The band ladder is nearly dormant. A clean HOLD would overclaim.

## Kill gates, with the two-number law

Pre-registered kill: stored out-of-band records fall by <2x at the declared ladder, or any replay digest diverges. `SPIKE-RESULTS.md:23-24`.

Bytes vs naive snapshots, S2, ladder 1/64 → 1 `[measured-spike]` `SPIKE-RESULTS.md:82-84`:

| corpus | naive B | journal B | ratio | revisions | value changes |
|---|---:|---|---|---:|---:|
| cq_warehouse | 96,519 | 7,049 → 6,560 | 13.69x → 14.71x | 65 first-parent | 0 |
| bd_warehouse | 83,658 | 1,706 → 1,615 | 49.04x → 51.80x | 210 | 0 |
| gridfinity_build123d | 399,679 | 9,015 → 8,658 | 44.33x → 46.16x | 145 | 1 under S2 |

Value-records: cq 17.66x, bd 53.32x, gridfinity S2 45.95x / S1 54.23x. `SPIKE-RESULTS.md:89-90`.

Replay: 0 interval violations; 0 digest mismatches on 65+210+145 revisions. `SPIKE-RESULTS.md:101-105`.

The compression ratios ship with the denominator the spike itself named: **8 named-parameter value changes across 420 revisions** (cq 0, bd 0, gridfinity 7 under S1 / 1 under S2). `SPIKE-RESULTS.md:64-67`. Without that denominator the 13.7x–52.5x figure reads as tolerance compression. It is journal-vs-snapshot sparsity.

## Bounds

1. Band dormancy: 8 value changes / 420 revisions. cq and bd ladders are unexercised.
2. Mechanism: 47/65, 198/210, 130/145 revisions have zero changes. Band gating absorbed at most 5 events corpus-wide. `SPIKE-RESULTS.md:152-156`.
3. Event-cut transfer 3.4x–7.3x on CAD parameters vs mocap anchors 8.03x / 15.02x. Different domain, stated.
4. Named-parameter extraction misses 68–80% of numeric diff lines that are inline call literals.
5. No rung had zero events, so no rung is formally decorative; unexercised bands are unproven, not a pass. `SPIKE-RESULTS.md:170-174`.

## What the next measurement needs

A corpus of in-place dimension edits: agent-CAD loops or weight-edit trails. Public part-collection histories do not exercise the ladder. Until that corpus exists, band-journal stays a sparsity journal with an unused band layer.

Vacuity link: an unexercised band that stores every structural event is not a vacuous ACCEPT of a numeric certificate; it is an untested rung. Report it as unproven.
