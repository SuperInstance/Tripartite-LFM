# SPIKE-RESULTS — band-journal

Date: 2026-12-30. Lane: FUSE rank-1 spike (merged proposal), `.research-cache/vision/relprec-3d/`.
Scope: does band-gated journaling beat naive per-revision snapshots on a REAL
open-source parametric-CAD revision history, while remaining replayable?
Location: `breakthroughs/rnd/band-journal-spike/` — publish=false, no git, all
artifacts under this directory (nothing in /tmp).

**Verdict: HOLDS-WITH-BOUNDS.** The pre-registered kill gates PASS on all three
real corpora (bytes 13.7x-52.5x, value-records 17.7x-54.2x, zero interval
violations, zero digest divergences), but the band ladder itself is nearly
dormant on these histories: the win is journal-vs-snapshot sparsity, not
tolerance compression. Bounds in §6; the lane does not die, and a clean HOLD
would overclaim.

Evidence labels: **[measured-spike]** everything below computed by this spike
(`results/spike_results.json`, re-run command in §9); **[measured-quote]**
values quoted from a source read directly this session; **[design]**
extrapolation not measured here; **[inferred]** interpretation.

## 1. Pre-registration (frozen before any measurement)

- **Kill (FUSE.md §4, rank-1, verbatim):** "On a public CadQuery/build123d
  revision history, the lane dies if stored out-of-band records fall by <2x at
  the declared band ladder or if any replay digest diverges."
- **Ladder:** rungs k in {1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1} — the
  pose-band-cert wire-annex ladder transposed from file units to relative
  half-widths.
- **Band rule:** half-width w = k * |anchor|, exact Fractions; anchor = the
  dimension's value at first appearance (static "declared band" semantics) or
  at the last recorded event (running deadband — the wire-annex math).
  anchor == 0 gives w = 0 (degenerate band; only exact 0 stays in-band).
  No tuned epsilon anywhere; bands declared before the first record, never
  re-tuned.
- **Modes:** M-lossless-except-values (full state per revision, in-band changes
  coalesced to RANGE records, replay carries intervals) and M-exact-events
  (hash-chained, delta-encoded journal of ALL changes, replay must be
  digest-identical). Naive baseline: per-revision full-state snapshots
  (the weight-edit-trail pattern weightloom proves).
- **Vacuity gate (M4 P4 kill (c)):** a rung with zero stored events is
  decorative, never a pass.
- **Kill metric reading (stated, not tuned after):** primary = stored bytes
  (the thesis is bytes); secondary = value-record count (naive stores every
  dimension value in every revision snapshot). Both reported per rung.

## 2. Corpus [measured-spike; provenance recorded in corpus/manifest]

Three public parametric-CAD repos, default-branch first-parent histories,
cloned bare under `corpus/clones/` (licenses: Apache-2.0, Apache-2.0, MIT).

| repo | URL | license | revisions (first-parent / total) | date span | revs w/ change | zero-change revs | keys (S2) | raw events | add/del/set (S2) |
|---|---|---|---|---|---|---|---|---|---|
| cq_warehouse | github.com/gumyr/cq_warehouse | Apache-2.0 | 65 / 348 | 2021-07-11 → 2026-10-16 | 18 | 47 | 89 | 125 | 89 / 36 / **0** |
| bd_warehouse | github.com/build123d/bd_warehouse | Apache-2.0 | 210 / 304 | 2023-06-11 → 2026-12-15 | 12 | 198 | 19 | 22 | 19 / 3 / **0** |
| gridfinity_build123d | github.com/Ruudjhuu/gridfinity_build123d | MIT | 145 / 297 | 2023-10-01 → 2026-02-27 | 15 | 130 | 70 | 99 | 70 / 28 / **1** |

Extractor scopes: S2 = design-files (source mentions `cadquery`/`build123d`);
S1 = all .py. A "parameter" is a named numeric scalar assignment (module /
class / function / method scope), values exact Fractions from source literals.
File renames are delete+add (blob-SHA history, documented); cq_warehouse's
doc/→docs/ migration is why its 36 dels exist.

**Corpus qualification — stated honestly.** These are REAL revision histories
(the kill test's requirement), but they qualify only PARTIALLY on "numeric
design parameters that change across revisions": across all 420 revisions and
both scopes there are **8 named-parameter value changes in total**
(cq_warehouse 0, bd_warehouse 0, gridfinity 7 under S1 / 1 under S2). These
are collection-growth histories (parts added, files migrated, infra churn),
not in-place dimension-tweak histories. **No synthetic fallback was used**:
the kill test ran on real history only; the thin value-change regime is
reported as a bound (§6), not papered over. The fleet weight/edit-journal
analog (option a) was checked and has no ready dataset (weightloom ships
crates + LIVE-WEIGHTS.md, no journal corpus), so it could not substitute.

## 3. Compression ratios, ladder x modes [measured-spike]

Bytes per corpus (S2 scope; S1 in parentheses where different). naive =
sum of per-revision full-state snapshot bytes.

| corpus | naive B | M-lossless B (1/64 → 1) | bytes ratio (1/64 → 1) | M-exact B | exact ratio | exact records |
|---|---|---|---|---|---|---|
| cq_warehouse | 96,519 | 7,049 → 6,560 | **13.69x → 14.71x** | 14,049 | 6.87x | 125 |
| bd_warehouse | 83,658 | 1,706 → 1,615 | **49.04x → 51.80x** | 2,921 | 28.64x | 22 |
| gridfinity_build123d | 399,679 | 9,015 → 8,658 | **44.33x → 46.16x** | 14,536 | 27.50x | 99 |

S1 scope: cq 13.75x → 14.78x (exact 6.89x); bd identical to S2; gridfinity
50.60x → 52.52x (exact 31.28x, naive 603,601 B).

Value-records (naive value samples / journal records): cq 17.66x, bd 53.32x,
gridfinity S2 45.95x / S1 54.23x. Journal records = declarations (once per
dimension) + out-of-band events + coalesced RANGE spans.

The ladder is nearly flat because bands barely fire (§6): event counts are
constant across rungs for cq/bd (all events structural dels) and move by 5
events total for gridfinity S1 (38 at 1/64 → 33 at rung 1).

## 4. Replay verification [measured-spike]

| check | cq_warehouse | bd_warehouse | gridfinity_build123d |
|---|---|---|---|
| M-lossless interval violations (all rungs, S2+S1) | **0** | **0** | **0** |
| M-lossless dimension verifications (S2) | 2,207 | 1,173 | 4,549 |
| M-lossless interval-typed reproductions (grid S2, 1/64) | — | — | 4,283 / 4,549 (94%) |
| M-exact digests checked (revisions) | 65 | 210 | 145 |
| M-exact digest mismatches (S2+S1) | **0** | **0** | **0** |

M-exact replay is byte-for-byte digest-identical to the source state chain at
every revision of every corpus — the lossless floor is affordable (exact ratio
6.87x-31.28x vs naive, §3). M-lossless replay is sound-but-not-exact exactly
as the spec predicted: every replayed state lies inside its declared interval;
byte-identical reconstruction is impossible under in-band coalescing, and the
spike confirms that honestly rather than hiding it.

## 5. Wire-annex comparison — measured on CAD parameters [measured-spike]

Same math as pose-band-cert RESULTS-L2 §4 (deadband event cuts), different
domain. Raw event = one per dimension change per revision; banded = changes
leaving the deadband. Static and running anchor semantics gave identical
event counts on this corpus (no value jitter to re-anchor around).

| corpus | raw change events | banded events | event cut |
|---|---|---|---|
| cq_warehouse | 125 | 36 | **3.47x** |
| bd_warehouse | 22 | 3 | **7.33x** |
| gridfinity_build123d (S2) | 99 | 28 | **3.54x** |
| gridfinity_build123d (S1) | 132 | 38 → 33 across ladder | **3.47x → 4.00x** |

**This is measured-on-CAD-parameters, distinct from the mocap anchor.** The
anchor [measured-quote, RESULTS-L2 §4]: 8.03x (quickwalk) / 15.02x (swagger)
at 1/64 on real BVH motion. The CAD transfer lands at **3.4x-7.3x — real but
below the anchor**, and it is structural (adds/dels of whole part files), not
tolerance-driven. Where value changes DO exist (gridfinity S1), the band
absorbs up to 6 of 7 value changes at coarse rungs — the mechanism works
where its regime exists. M4 P4's "sign of the transfer unknown" is answered:
the sign is positive, the magnitude is smaller, and the mechanism attribution
is different (sparsity, not deadband).

## 6. Verdict and bounds

**Kill evaluation (pre-registered, §1):** stored bytes and value-records fall
by >=2x at every rung of the declared ladder on all three corpora (13.7x-52.5x
bytes; 17.7x-54.2x records) — the <2x death condition does NOT fire. Replay
consistency holds everywhere (0 interval violations; 0 digest divergences) —
the divergence death condition does NOT fire. **The lane does not die.**

**Verdict: HOLDS-WITH-BOUNDS**, bounds:

1. **Band dormancy.** 8 named-parameter value changes across 420 revisions.
   Public parts-collection histories grow and migrate; they do not tweak
   dimensions in place around declared functionals. The wire-annex regime
   (oscillation around a nominal) does not describe these histories [inferred].
2. **Mechanism attribution.** The measured win is journal-vs-snapshot
   sparsity (130/145, 198/210, 47/65 revisions have ZERO changes; unchanged
   dimensions are never re-stored). Band gating contributed at most 5 events
   of absorption corpus-wide. A plain change-only journal would capture most
   of the win; the band layer earns its keep only where value jitter exists.
3. **Event-cut transfer below anchor.** 3.4x-7.3x measured on CAD parameters
   vs 8.03x/15.02x mocap [measured-quote]; QWEN P4's 6-20x rebuild figure
   remains [design] — wall-clock rebuild was not measured in this spike.
4. **Coverage bound.** Named-parameter extraction captures a minority of
   numeric change lines: 68-80% of numeric diff lines in these repos are
   inline call-argument literals (e.g. `.box(30, 20, 5)`) with no name
   [measured-spike]. "Names as data" works for declared part parameters; a
   production extractor needs expression-level dimension keys.
5. **Corpus qualification partial.** Real history: yes. Value-tweak regime:
   thin (§2). The kill test's "REAL history" requirement was met without
   synthetic substitution, but the regime that exercises bands is
   under-represented — future corpora should come from agent-CAD edit loops
   or weight-edit trails, not public part collections.
6. **Vacuity status.** No rung had zero events (so no rung is formally
   decorative), but on cq_warehouse and bd_warehouse the declared ladder is
   UNEXERCISED — every value change that exists (none) would be admitted.
   Per M4's vacuity lesson: report unexercised bands as unproven, not as a
   pass.

## 7. Six findings

1. **Kill gates pass numerically on real CAD history**: 13.7x-52.5x bytes and
   17.7x-54.2x value-records vs naive per-revision snapshots, at every rung,
   with 0 interval violations and 0 digest divergences. The FUSE rank-1 lane
   does not die on the first real corpus it touches.
2. **The win is sparsity, not bands**: 8 value changes in 420 revisions;
   64% of revisions have zero parameter changes. Band-gated journaling beat
   naive mostly by not re-snapshotting unchanged revisions and unchanged
   dimensions.
3. **Wire-annex event cuts transfer at 3.4x-7.3x on CAD parameters** — below
   the 8.03x/15.02x mocap anchor, structurally driven, and measured in a
   different domain than the anchor (stated as required).
4. **Exactness is affordable**: M-exact (delta-encoded, hash-chained) replay
   is digest-identical at all 420 revisions while still beating naive by
   6.9x-31.3x bytes. Ship exact by default; band-lossy only where a declared
   functional band exists and is exercised.
5. **M-lossless is sound but interval-typed**: 94% of replayed dimensions
   (gridfinity: 4,283/4,549) carry intervals, 0 escapes. Byte-identical replay
   under lossy banding is impossible — confirmed, not assumed.
6. **The regime gap is the real finding**: public parametric-CAD histories are
   collection-growth, not dimension-tweak; the band mechanism's home regime is
   agent-CAD edit loops and weight-edit trails (weightloom's pattern), where
   values iterate around declared functionals.

## 8. What it would take to become a crate

**Fold into the pose-band-cert family, not standalone.** The pieces already
exist as family crates: pose-band-cert (bands-as-data, exact rationals,
wire-annex math), weight-journal (append-only hash-chained journal — the
M-exact mode is weight-journal applied to dimension vectors with delta
encoding), honest-core (Cert), interval-core/fidelity-cert (enclosures).
Shape: a sibling crate `band-journal` (band-gated encoder + both replay
verifiers) plus a companion corpus tool (the extractor), mirroring M4 P4's
"crate + companion-repo" class.

Required before a crate:
1. A corpus with exercised bands: agent-CAD edit-loop histories or
   weight-edit-trail journals with in-place value iteration (§7.6).
2. Expression-level dimension extraction (inline literals are 68-80% of
   numeric change lines; named-only capture is a research floor).
3. Vacuity-gate schema field: decorative/unexercised bands reported as such
   (M4 kill (c)), not silently passed.
4. Tamper campaign at the weight-journal precedent (18,413/18,413; 10k seeded
   cases, 0 accepted) — not run in this spike.
5. Wall-clock rebuild measurement to convert QWEN's 6-20x [design] into
   [measured] — out of scope here.

## 9. Reproducibility

- Code: `src/extract.py`, `src/journal.py`, `src/common.py`,
  `src/run_spike.py` — Python stdlib only (no third-party deps), Python 3.14.
- Re-run: `cd src && python3 run_spike.py` (writes `results/spike_results.json`).
- Corpus: bare clones under `corpus/clones/` (vendored for re-runnability;
  licenses Apache-2.0 / MIT, provenance in §2). Clone commands:
  `git clone --bare https://github.com/{gumyr/cq_warehouse, build123d/bd_warehouse, Ruudjhuu/gridfinity_build123d}.git`.
- Determinism: exact Fraction arithmetic, canonical sorted serialization,
  SHA-256 digests; re-run is byte-identical (verified: two runs produced
  identical `spike_results.json` digests).
- Wire-annex anchor source: `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md`
  §4 (read directly 2026-12-30). Kill sentence source:
  `.research-cache/vision/relprec-3d/critique/FUSE.md` §4 rank 1. Lens
  framings: `IDEATION-M4.md` P4 (`geom-journal`), `IDEATION-QWEN.md` P4
  (`part-band-journal`).
