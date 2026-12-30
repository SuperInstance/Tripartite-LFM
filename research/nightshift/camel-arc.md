# camel-arc.md — The Camel Arc: exact CAM pair verification, the bug the fuzz found, and the pivot to motion

Status: complete arc document · written 2026-12-30 · Lane: camel (constraint-based CAM verification R&D).
Working records: `.research-cache/camel/` (gitignored working area; paths below are repo-root-relative).
Public record: `docs/PUBLICATIONS.md` (crates.io ledger, verified 2026-12-30 UTC) and the GitHub repo
`SuperInstance/camel`, whose `conformance/` tree mirrors the evidence (SPEC.md, RESULTS-*.md, fixtures,
tools, results/, MAV/camel-conformance.mav, fixtures-codec/).
Companion narrative: `research/nightshift/camel-fuzz-bug.md` — the fuzz-bug episode told from the loop
side. Linked, not duplicated here.

Evidence labels (per `.research-cache/camel/DESIGN.md`): **[proved]** finite check actually run;
**[measured]** number observed on this machine; **[design]** choice, not observation; **[inferred]**;
**[unverified]**. Every number below is traceable to the cited file. All [measured] numbers come from
one machine — AMD Ryzen AI 9 HX 370 w/ Radeon 890M, Ubuntu 26.04 (WSL2), rustc/cargo 1.99.1,
Python 3.14.4 (`.research-cache/camel/RESULTS-D1.md` §3, `results/RESULTS.json` env) — and are not
universal claims. The negatives are the spine of this story, not footnotes.

## 1. Origin: what Camel was asked to be, and what survived triage

Camel opened 2026-12-29 AKST from user-pasted ideation: 8 raw texts (`raw/01-pasted.txt`..`raw/08-pasted.txt`)
proposing exact Z[φ]/Spin(3) integer rotors, sheaf-cohomology chart gluing with H¹=0, "unaddressable"
invalid states, T-minus causal wavefronts over lockless SmartCRDT, and a 100% SuperInstance-native
silicon manifold (`.research-cache/camel/PROVENANCE.md`). The name `camel` was confirmed free on
crates.io (404) before the lane started (`PROVENANCE.md`). The standing cautionary precedents: the
aperiodic-kernel lane refuted 9 of 18 claims, and bare-lattice's C1/C3 were decorative-reject
(`PROVENANCE.md`).

Task cam-01 (`RESEARCH.md`, `DESIGN.md`) surveyed the public CAD/CAM state of the art — DeepCAD,
SkexGen, Text2CAD (~170K models), BenchCAD (17,900 execution-verified CadQuery programs), CNCGEN
(~50k synthetic + 800 real 3-axis machining records, the strongest public CAM anchor found),
cuRobo (author-reported 50 ms / 60×) — and adjudicated the 12 testable claims in the raw ideation
(`DESIGN.md` §1): **0 survived as REAL; 5 CONDITIONAL; 7 DECORATIVE-REJECT** [proved on named probes].
The load-bearing refutations:

- Z[φ] rotors: only 8 ordered unit-norm solutions / 2 multisets in the searched box, all trivial
  0°/180°; a 90° rotation needs √2 ∉ Q(√5); iterated composition overflows i64 at median step 45,
  i128 at 89.5 (`DESIGN.md` §2.2).
- Sheaf gluing: 940/1000 random cycles had nonzero holonomy (median 120°); raw "cancellation" passed
  1000/1000 only by editing the closing edge; 0/100,000 vertex gauges removed nonidentity holonomy
  (`DESIGN.md` §2.3).
- T-minus over SmartCRDT: the join is a semilattice (1728/1728 laws) but 10 triggers collapse 1024
  subsets to 11 states (98.9% lost), and the mask/tag guard tears in 2/6 interleavings
  (`DESIGN.md` §1 row 5) — a finding the P5 crate later answers honestly.

What survived was narrow and buildable: checked-rational 2.5D predicates, a typed accept/reject
verifier returning certificates, canonical SHA-256 digests, an explicit trigger *table*, and
tolerance-labelled tokenisation (`DESIGN.md` §5; `AGENT-PROMPTS.md` §0: "a smaller falsifiable
boundary beats a bigger claim"). Local constraint: Python 3.14 stdlib + Rust 1.99.1 only — no
NumPy/PyTorch/CAD libraries — 563 GB disk free (`RESEARCH.md` §0 item 11 [measured]).

## 2. D1 — the kernel and the MVP (task cam-03)

`RESULTS-D1.md` built the workspace: `camel-exact` (checked i128 rationals; orient, segment
intersection, point-in-polygon, simple-polygon; `#![forbid(unsafe_code)]`, `#![deny(clippy::float_arithmetic)]`)
and `camel-cam-core` (schema, canonical encoder, pure-Rust SHA-256, verifier with 15 violation codes
in a pinned order, `camel-verify` CLI). Normative grammar and semantics: `SPEC.md` (§2 grammar, §3
the 15 codes, §5 honest limits).

Measured results (`RESULTS-D1.md` §3 [measured]):

- **223 fixtures** (100 valid incl. the 594-byte golden pair, digest `1bfe2850…e0058`; 122 invalid
  covering all 15 codes): **0 false accepts, 0 false rejects, 0 code mismatches** [proved].
- 51/51 tests pass in debug and release; clippy, fmt, rustdoc clean; 0 float-type hits in `src/`;
  zero external dependencies.
- Latency: **median 43.5 µs / p99 69.5 µs** per 100-move pair (`fixtures/valid/v1000.pair`, 2000
  iterations, release). The first correct implementation was 239 µs; exact optimizations (integer
  orient fast path, bounding-box pre-filters, single canonical encoding, buffer-writing encoder)
  brought it to 43.5 µs with **no checks dropped** (verify 173→31 µs, re-encode 19→7 µs,
  parse 16→12.5 µs).
- 22/22 tamper cases rejected with the exact expected primary code; 101/101 cross-language digests
  (Python `hashlib` == Rust) [proved].

The honest build log (`RESULTS-D1.md` §4) kept the failures: a wrong first-pinned SHA-256 K[7]
constant (`0xab1c5ed1` → derived `0xab1c5ed5` from first principles), a wrong 56-byte FIPS vector,
a canonical encoder missing `line.clear()`, four generator mutation bugs caught by the Rust
cross-check loop, and a **rustc 1.99.1 toolchain bug**: signed `saturating_sub` at the lower clamp
miscompiles (`0i64.saturating_sub(1)` evaluates to -1); the crate avoids signed `saturating_*`
entirely (`SPEC.md` §7 [proved]).

Explicitly not claimed (`RESULTS-D1.md` §8, `SPEC.md` §1): tool radius/clearance, arcs/helices,
3D/B-rep/NURBS, robot IK/reach, dynamics, material-removal simulation, controller post-processing.

## 3. P2 — the corpus and the independent oracle (task cam-04)

`RESULTS-P2.md` + `tools/gen_pairs.py` (2331 lines, stdlib only) produced the conformance corpus
and a **second implementation** of the semantics: the oracle has its own strict parser, its own exact
predicates on `fractions.Fraction`, its own `hashlib` digest, and never shells out to Rust
(`tools/README.md`).

- Dev corpus: 480 fixtures (240 valid + 240 invalid, 16 per code across all 15 codes), seed 42,
  tree digest `6acd927778a1175ad44caa4ebd850a0ea4c6121f749820b085074d878aa6ea0d`; three runs
  byte-identical, seed 43 differs (`7887ce79…`) [proved] (`RESULTS-P2.md` §3).
- Oracle vs by-construction labels: **480/480 agreement, 0 disagreements** (`RESULTS-P2.md` §4).
- Rust cross-check: 480 checked, **0 false accepts, 0 false rejects, 0 primary-code mismatches,
  0 digest mismatches, 0 secondary-code multiset differences** (`RESULTS-P2.md` §5).
- Adjudications A1–A3 (`RESULTS-P2.md` §6): every disagreement resolved by fixing the *generator*
  or by showing oracle and Rust already agreed. **No Rust change was needed or made.**
- Held-out set: seed 20261229, 120 valid + 120 invalid = 240 fixtures, tree digest
  `b28f006f9b39af882981e4ebd2db4f0e28ffb59571f091af122302d1b0a7f6fb` (`RESULTS-P2.md` §1,
  `EVAL.md` §1). Richness targets met by construction: ≥1 hole 216/240 = 0.900, ≥1 forbidden 180/240
  = 0.750, ≥1 trigger 180/240 = 0.750 (`RESULTS-P2.md` §2).
- Full generation + cross-check + determinism + held-out run: 14.582 s (`RESULTS-P2.md` §9).

Fixture totals across the lane: 943 `.pair` files — D1 223 + P2 dev 480 + held-out 240 — mirrored in
the GitHub `conformance/fixtures/` tree. The 720-fixture replay set used throughout the fuzz work is
P2 480 + held-out 240 (`RESULTS-P3.md` §2).

## 4. P3 — differential fuzz finds a real soundness bug (task cam-05)

The episode is narrated at `research/nightshift/camel-fuzz-bug.md`; the measurements are here.
`RESULTS-P3.md` ran `tools/fuzz_diff.py`: the Python oracle vs published `camel-cam-core` 0.1.1,
over **50,000 generated pairs** (seeds 1–100, 500/seed, 50 checkpointed chunks), 113.65 s wall,
**439.9 pairs/s** single process [measured] (`RESULTS-P3.md` §2).

- Every case carried a *pre-registered intent* read off §4.1/§4.2 before comparison;
  `oracle_vs_intent_mismatches = 0` on 50,000/50,000 (`RESULTS-P3.md` §3).
- A negative control (deliberately corrupt the oracle's answer) made the harness report the
  disagreement — so a zero-disagreement run is never a silent no-op (`RESULTS-P3.md` §3).
- The 720 existing fixtures (P2 480 + held-out 240) replayed: **0 differences** (`RESULTS-P3.md` §2).
- Result: **300 disagreements (0.60%) collapsing to 5 unique minimal repros** (`RESULTS-P3.md` §7):
  **100 VERIFIER_BUG** (3 repros, `results/repros/repro-924e2118b500…`, `repro-11853676665e…`,
  `repro-fb5adf399ba7…`) and **200 AMBIGUOUS** (2 repros, grammar does not decide).

The bug (`RESULTS-P3.md` §7.1 [proved]): `verify.rs` gated its cut-containment fast path on
`ring_is_convex` alone. "Consistent turn signs ⇒ convex ⇒ contained" holds only for *simple*
polygons — but §4.2 item 5 requires simplicity of the outline, holes and forbidden regions, **never
of the stock** — so a self-intersecting (pentagram-ordered) stock is legal input, and the fast path
accepted cuts that pass through a winding-number-0 region, i.e. outside under **every** fill
convention. No hand-written case produced it; the corpus is generated. The same class reproduced on
disjoint seeds 500–503 (`RESULTS-P3.md` §8a). The two AMBIGUOUS classes (fill convention for
non-simple stock interiors) were filed as spec findings, not papered over.

## 5. P3-FIX — one line, pre-registered verification (task cam-06)

`RESULTS-P3-FIX.md`. The fix takes option (c): keep the shortcut, require simplicity —
`stock_convex = polygon_is_simple(&pair.stock).unwrap_or(false) && ring_is_convex(&pair.stock)`,
fail-closed to the exact slow path on any error, pinned check order untouched
(`camel-cam-core/src/verify.rs:501`, umbrella `camel-umbrella/camel/src/verify.rs:499`,
byte-identical [proved]). Option (a) — declaring non-simple stocks illegal — was rejected on purpose:
the stock stays legal per the grammar (`RESULTS-P3-FIX.md` §3).

Verification was pre-registered before the fix was written, and every arm ran [measured]:

| Arm | Old 0.1.1 | New 0.1.2 |
|---|---|---|
| 5 minimal repros | 5/5 wrongly **accepted** | **5/5 flipped** to Reject/CutOutsideStock (`results/fix-replay-repros.json`) |
| 5,000-pair re-sweep, seeds 1–10 | **30 disagreements** (10 VB + 20 AMB), 436.41 pairs/s | **0 disagreements**, 440.06 pairs/s |
| Control, seeds 500–503 (2,000 pairs) | (not run) | 0 disagreements |
| Control, seeds 101–108 (2,000 pairs, previously clean) | 0 disagreements | 0 disagreements — the fix changes nothing else |
| 720-fixture replay, every run | 0 differences | 0 differences |

Regression tests `tests/nonsimple_stock.rs` (322 lines, byte-identical in both crates) embed the 5
repros inline so both crates stay self-contained (`RESULTS-P3-FIX.md` §4). Call-site audit: exactly
one use of the shortcut per crate; `camel-exact` carries no convex shortcut at all (§7). Released as
**0.1.2** in both `camel-cam-core` and the umbrella `camel`, identical CHANGELOG entries (§8).
Stated limit: the 50,000-pair sweep was **not** re-run post-fix; the 5,000-pair re-sweep on the
bug-producing seeds plus two independent controls were (§9).

## 6. P4 — the codec measurement: an honest negative, published (task cam-07)

`RESULTS-P4.md` + `CODEC.md` built `camel-codec` (`camel/path-codec@0`: tolerance header +
start + line/arc/pt tokens; exact rational arc parametrisation; total typed expansion; no floats,
no unsafe, zero deps beyond `camel-exact`). The arc family collapses to one token that reproduces
its points bit-for-bit; there is no floating-point fallback anywhere.

The acceptance table (`RESULTS-P4.md` §3):

| asked | measured | verdict |
|---|---|---|
| median compression ≥ 40x / 20x / 10x at 0.1 / 0.01 / 0.001 mm | **19.114x / 16.836x / 16.836x** | **FAIL** at 0.1 and 0.01 mm |
| 0/300 cases over tolerance | 0/300 | PASS |
| sine ≥ 50x/15x; rectilinear ≥ 100x; arc 100% exact | 196.645x / 64.241x; 1199.300x; 7,044–7,499 arcs, 0 pt, 100% exact | PASS |
| zigzag | 1.000x (every vertex sharp → every point a `pt`) | reported |

The failed threshold is **reported, not tuned away**: "the path distribution was deliberately not
re-tuned to move this number, per the prompt's kill condition" (`RESULTS-P4.md` §7.1). The negative
is what got published — `docs/PUBLICATIONS.md` records for `camel-codec` 0.1.1: "honest negative on
40x median threshold (19.1x, distribution NOT re-tuned)". Honest limits kept in the record: the exact
arc fit is bounded by i128 ((N·D)³ intermediates; the prompt's 10,000-point arc would need ~10^54,
so the arc family is short runs; the mixed family overflows in 57/60 cases and falls back to
line/pt with the overflow reported) (`RESULTS-P4.md` §7.2); no helix token (`CODEC.md` §6); the
300-case bench costs ~13 minutes (§7.7). Determinism: 300/300 cases, two full bench runs
byte-identical (`RESULTS-P4.md` §4).

## 7. P5 — the guard: exhaustive proof instead of the rejected CRDT

`RESULTS-P5.md` built `camel-guard` 0.1.0 (`#![no_std]`, forbid(unsafe), zero runtime deps) to
answer the T-minus claim honestly: a single 64-bit guard word (epoch u16 + ready mask u32 + FNV-1a
tag u16), a seqlock for wider state, and an explicit trigger **table** — never the min-tick join
that `scratch/tminus_crdt_check.py` had rejected.

- Exhaustive interleaving model, not sampling [proved]: the naive two-word design tears in **2/6**
  interleavings (reproducing the documented failure); SeqGuard over **252 interleavings accepts 2,
  torn 0**; a stronger retry-loop model: 807 leaves, 477 accepted, **0 torn**, 330 exhausted
  (`RESULTS-P5.md` §3–4).
- Host stress [measured]: 4 runs × 1,000,000 publishes, **torn_accepted = 0** everywhere,
  reads_accepted 132,479..239,862 per run (`RESULTS-P5.md` §3).
- Trigger table: 1000 seeded tables, **10,287 rows offered / 10,287 retained, 0 lost**;
  regenerate/order/schedule/replay identity 1000/1000; 15/15 invalid cases rejected with the exact
  error (`RESULTS-P5.md` §3). 100/100 valid fixtures convert, **271 trigger rows, 0 lost** — with a
  recorded correction: an earlier probe's 371-row count was wrong; 271 is the verified number
  (`RESULTS-P5.md` §7).
- 5/5 installed cross-targets pass (incl. thumbv8m.main-none-eabihf); MSRV 1.70 verified
  (`RESULTS-P5.md` §3, §5). Published as `camel-guard` 0.1.0 (`docs/PUBLICATIONS.md`).
- Limits kept: single-writer only; `SeqGuard::read()` can return None under contention (37,000..72,000
  per run) — no wait-freedom claimed; no weak-memory (ARM) ordering test was run; thumbv8m emulates
  the word from two 32-bit halves (`RESULTS-P5.md` §7).

## 8. P6 — the schema study: the data said to flip the recommendation

`DATASET.md` + `results/p6-schema-study.md` pinned the training/eval wire formats
(`camel/cam-pair-json@0`, `camel/cam-pair-bin@0`, `camel/cam-motion-json@0`) and measured the D1
waypoint move list against the D4 macro-primitive codec on the real fixture trees.

- Round-trips [proved]: **629/629 lossless** JSON ↔ canonical text in both directions, 0 digest
  mismatches; binary pack/unpack 629/629 exact, **size formula exact** (move record 82 + 16·[feed]
  bytes; trigger 12 + |action| bytes), 1,745,129 bytes total (`results/p6-schema-study.md`).
- Codec corpus: 341 valid pairs (100 P1 + 240 P2 + golden); the 362 invalid fixtures are excluded by
  construction (corrupt by design) (`DATASET.md` §6).
- Measured comparison [measured]: median **symbol compression D1/D4 = 0.933 / 0.923 / 0.923** at
  0.1 / 0.01 / 0.001 mm (p10 0.909, p90 4.0); field compression 2.489 / 2.462 / 2.462; reconstruction
  inside tolerance for **100% of 341 × 3 = 1023 cases**, deviation 0 at 0.01 and 0.001 mm, confirmed
  twice (codec + independent exact-rational Python) (`DATASET.md` §6). `exact_arc_fixtures = 0`:
  the D1 corpus is rectilinear waypoint chains with no circular run — stated, not left absent.
- Why below 1 [measured]: a D4 stream pays one mandatory `start` record a D1 move list does not, and
  a D1 move already *is* one waypoint. By move count: 0.833 (1–5 moves) / 0.909 (6–10) / 0.923
  (11–50) / 8.912 (51+); P2 families are exactly M/(M+1), P1 valid reaches 20x (`DATASET.md` §6).

**The recommendation flipped against the plan** (`DATASET.md` §7): train on the **D1 waypoint move
list**; keep D4 as an optional tolerance-labelled variant for dense/curved paths. The expected
"D4 motion tokens" answer failed on this corpus — median 0.923x, far below the 5x level that would
reverse the recommendation (the falsifier is pre-registered: a dense/curved corpus with measured
median > 5x at 0.01 mm and 100% cases inside tolerance). All 10 study gates PASS
(`results/p6-schema-study.md`). Risks kept: synthetic axis-aligned corpus; D4 drops per-move layer,
feed and rapid/cut kind; the symbol metric is vocabulary-dependent (fields 2.46x favor D4, symbols
0.92x favor D1 — one metric flips the answer); BPE counts [unverified], no tokenizer installed; no
second reader for the JSON/binary schemas; held-out unexercised (`DATASET.md` §7).

## 9. P7 — the frozen evaluation: a gate that failed and was never re-tuned

`EVAL.md` + `tools/eval_harness.py` froze the protocol: dev = seed 42 (`fixtures/p2/`, tree
`6acd9277…`), held-out = seed 20261229 (`fixtures/heldout/`, tree `b28f006f…`, frozen once, never
edited, `HOLDOUT.sha256` 241 entries). 14 pre-registered gates, thresholds registered before the run
and **never edited after the fact** (`EVAL.md` §5).

Verdict: **fail — 12 of 14 gates passed, 2 failed** (`results/REPORT.md`).

- Held-out headline (`results/RESULTS.json` metrics [measured]): **0 false accepts, 0 false rejects,
  0 code mismatches, 0 digest mismatches, 0 digest-unstable (of 300 re-encodes), 0 replay-
  nondeterministic, violation coverage 15/15**.
- **T3 latency FAIL**: frozen reference measurement on `heldout/valid/v0005.pair` (100 moves, 2
  holes, 3 forbidden regions, 6 triggers; `results/p7-bench.json`): **median 76.155 µs vs ≤ 50 µs**
  and **p99 125.137 µs vs ≤ 100 µs**. The protocol is frozen, so the latency was measured once at
  freeze and **the thresholds were never re-tuned**; the per-run re-measurement (median 77.116 µs,
  p99 114.397 µs) agrees on the median outcome, and the p99's straddle of the threshold is disclosed
  as noise-sensitive rather than argued away (`REPORT.md` §5, `RESULTS.json` checks).
- Attribution kept honest: the P1 fixture `v1000.pair` has 0 holes and measured 43.5 µs / 69.5 µs
  (`d1-results.json`); the held-out fixture's 2 holes plausibly dominate the difference — labelled
  **[inferred]**, since no predicate-level profile was taken (`REPORT.md` §5).
- Held-out integrity: tree digest `b28f006f…` **identical before and after** the run; live tree
  never edited or deleted; process wall time median 891.010 µs reported separately as start-up cost,
  not verification cost (`REPORT.md` §5–6). Stable projection digest
  `aaafb3f90b94cf6cda184976c4c454b4bc40738e11207f1ba3a181fe8d7df24d` (`REPORT.md` §4).

## 10. Timeline

```
2026-12-29 AKST                          2026-12-30 (UTC)
|                                            |
v                                            v
[ideation]   raw/01-08 pasted; name check: crates.io 'camel' 404
[cam-01]     RESEARCH.md survey + DESIGN.md triage: 12 claims -> 0 REAL,
|            5 CONDITIONAL, 7 DECORATIVE-REJECT (Z[phi], sheaf H1=0,
|            T-minus CRDT, CudaClaw GPU, ...)
[cam-03/P1]  camel-exact + camel-cam-core; SPEC.md; 223 fixtures
|            0 false accepts/rejects; 43.5us median; toolchain bug found
[cam-04/P2]  gen_pairs.py oracle (2331 lines); 480 dev (tree 6acd9277)
|            + 240 held-out (tree b28f006f); 480/480; 0 Rust mismatches
[cam-05/P3]  50,000-pair differential fuzz: 300 disagreements -> 5 repros
|            100 VERIFIER_BUG (convex fast path on non-simple stock)
|            + 200 AMBIGUOUS (fill convention; filed, not papered over)
[cam-06/P3F] one-line fail-closed fix -> 0.1.2; 5/5 repros flip;
|            5k re-sweep 30 -> 0; controls 0; 720 replay identical
[cam-07/P4]  camel-codec: 19.1x vs 40x threshold -> FAIL reported,
|            distribution NOT re-tuned; honest negative published
[P5]         camel-guard: exhaustive 252-interleaving proof, 0 torn
|            (vs 2/6 naive); 10,287 trigger rows, 0 lost
[P6]         schema study: 629/629 lossless both ways; 0.923x vs 5x
|            -> recommendation FLIPS to D1 waypoints (data over plan)
[P7]         frozen eval: 12/14 gates; T3 median 76.2us / p99 125.1us
             FAIL, thresholds NEVER re-tuned; held-out b28f006f intact
[pub]        camel 0.1.3, camel-exact 0.1.2, camel-cam-core 0.1.2,
|            camel-codec 0.1.1, camel-guard 0.1.0 + SuperInstance/camel
|            (conformance/ mirrors the evidence tree)
[pivot]      'CAM instructions are motion instructions' -> bvh-canon,
             motion-replay-cert, pose-band-cert, clipspan (all 0.1.0)
```

## 11. The public surface

Published to crates.io, verified against the API on 2026-12-30 (`docs/PUBLICATIONS.md` [measured]):
**`camel` 0.1.3** (umbrella; "223 fixtures 0 false accepts, MSRV 1.70, zero deps, forbid(unsafe)"),
**`camel-exact` 0.1.2** (checked i128 kernel), **`camel-cam-core` 0.1.2** (whose ledger row records
the fix: "convex fast-path soundness fix for non-simple stock (caught by 50k-pair differential fuzz
vs independent Python oracle, 5/5 repros flipped, 0-disagreement re-sweep)"), **`camel-codec` 0.1.1**
(the honest negative), **`camel-guard` 0.1.0** (the exhaustive guard proof).

The GitHub repo `SuperInstance/camel` (read: "Exact CAM pair verification in one crate... No
floating point, no unsafe, zero dependencies") carries the reproducible argument: `conformance/`
holds SPEC.md, CODEC.md, RESULTS-D1/P2/P3/P3-FIX/P4.md, the fixture trees (golden.pair, 100 valid,
122 invalid, p2, heldout), `fixtures-codec/`, the tools (`gen_d1_fixtures.py`, `gen_pairs.py`,
`fuzz_diff.py`), 75 result files, and `MAV/camel-conformance.mav`. Its README repeats the D1
numbers (43.5 µs median / 69.5 µs p99; 223 fixtures, 0 false accepts/rejects/digest mismatches; Rust
digests equal Python `hashlib`) with the same [measured] label discipline. The ledger stands at
51 crates.io + 2 PyPI = 53 verified artifacts (`docs/PUBLICATIONS.md`).

## 12. The pivot: CAM instructions are motion instructions

The verification machinery outgrew its domain: a toolpath pair *is* a motion instruction stream, and
the exact-predicate / independent-oracle / certificate / published-negative method transfers. The
motion program (`.research-cache/camel/motion/SYNTHESIS.md`) had two blind lenses (MiniMax-M4 and
qwen4) independently converge on the same three lanes — replay-agreement certificates, ε-band
pose-edit certificates, canonical BVH + digest — and it names the camel culture explicitly: the L1
oracle parser must be a separate implementation, "mirrors the camel differential-fuzz culture that
caught the real convex fast-path bug". The arc's own negatives were reused as method: MIDI-as-raw-
encoder was killed by exact arithmetic (full rigs 2–7× over the 3125 B/s budget; only deadband-gated
deltas survive), and the motion-codec lane carries a pre-registered kill — compression < 1.3× on
measured streams means publish the negative, "camel-codec precedent" (`motion/SYNTHESIS.md`).

Four motion crates published 0.1.0 (`docs/PUBLICATIONS.md` [measured]):

- **`bvh-canon`** (L1): strict Biovision Hierarchy parser, byte-canonical form + SHA-256, exact
  i128-decimal channels, conformance corpus with license evidence + independent Python oracle.
- **`pose-band-cert`** (L2): tolerance-band certificates for pose edits; adversarial kill gate
  **0 accepted of 46,261 violators**; real-corpus MIDI wire-annex measurements; no_std+alloc.
- **`motion-replay-cert`** (L3): replay-agreement contracts; declared Q motion-program type +
  digest, outward-rounding float-to-Q adapter, admissible clock-offset-*set* reports (bounded
  agreement, explicitly not "deterministic animation").
- **`clipspan`** (L5): FK-chain interval propagation; containment certified against 50-digit mpmath
  ground truth over **7,200 frames**; it caught a real diagonal-sign bug in development — the same
  pattern as the camel convex bug: exactness checks finding faults in their own family.

## 13. What the arc establishes / does not establish

**Establishes:**

1. An exact 2.5D CAM-pair verification pipeline that works end to end on a frozen synthetic corpus:
   943 fixtures, 0 false accepts / 0 false rejects / 0 digest mismatches on dev and held-out
   (`RESULTS-D1.md`, `RESULTS-P2.md`, `results/RESULTS.json`).
2. That differential fuzzing against an independent oracle finds soundness bugs that example-based
   testing misses — 100 of 50,000 pairs, one bug class, five repros (`RESULTS-P3.md`) — and that a
   one-line fail-closed fix with pre-registered verification arms closes it cleanly: 5/5 repros flip,
   the re-sweep goes 30 → 0, both controls stay 0 (`RESULTS-P3-FIX.md`).
3. That the discipline holds under pressure: the T3 latency gate failed and the thresholds were never
   re-tuned (`results/REPORT.md`); the codec's 40x median failed and the distribution was not re-tuned
   (`RESULTS-P4.md` §7.1); the P6 recommendation flipped against the plan because the data said so
   (`DATASET.md` §7); the rustc toolchain bug and the wrong K[7] constant stayed in the record
   (`RESULTS-D1.md` §4).
4. A reusable published surface: five crates on crates.io, a conformance repo that mirrors the whole
   evidence tree, and four motion crates carrying the method forward (`docs/PUBLICATIONS.md`).

**Does not establish:**

1. No model was trained and no model-quality claim is made (`DATASET.md` §1 [design]); the corpus is
   synthetic and axis-aligned — "D1 is shorter" may not survive real paths with arcs or leads
   (`DATASET.md` §7 risk 1).
2. Agreement on 50,000 generated pairs is **evidence, not proof** of oracle-verifier equivalence; it
   bounds nothing outside the generated corpus (`RESULTS-P3.md` §10).
3. Nothing beyond the 2.5D boundary is certified: no tool radius, arcs/helices in D1 pairs, 3D/B-rep/
   NURBS, IK, dynamics, material removal, or controller semantics (`SPEC.md` §1, `RESULTS-D1.md` §8).
4. The T3 latency FAIL is real and unresolved — the gate stands as failed; the held-out fixture is
   slower than the D1 fixture and the hole attribution is [inferred], not [proved] (`REPORT.md` §5).
5. P6's JSON/binary schemas have no second reader and the held-out corpus was never exercised by the
   study (`DATASET.md` §7 risk 7); BPE/wordpiece token counts are [unverified].
6. The guard's proof is an operation-level model on x86_64 (TSO): no weak-memory ordering check, no
   multi-writer support, no wait-freedom (`RESULTS-P5.md` §7).
7. The motion crates are early 0.1.0 artifacts; the motion program has no trained model and the
   MIDI-tolerance lane is dead as a standalone encoder (`motion/SYNTHESIS.md`).

## 14. Source index

| Source | What it anchors |
|---|---|
| `.research-cache/camel/PROVENANCE.md` | lane origin, name check, user directives, precedents |
| `.research-cache/camel/RESEARCH.md` · `DESIGN.md` | survey; 12-claim triage (0 REAL / 5 CONDITIONAL / 7 REJECT) |
| `.research-cache/camel/AGENT-PROMPTS.md` | task pack; thesis ("smaller falsifiable boundary") |
| `.research-cache/camel/SPEC.md` · `CODEC.md` | normative grammar; codec format + limits |
| `.research-cache/camel/RESULTS-D1.md` · `RESULTS-P2.md` · `RESULTS-P3.md` · `RESULTS-P3-FIX.md` · `RESULTS-P4.md` · `RESULTS-P5.md` | per-task measured reports |
| `.research-cache/camel/DATASET.md` · `results/p6-schema-study.md` | P6 schemas, 629/629 round-trips, flip recommendation |
| `.research-cache/camel/EVAL.md` · `results/REPORT.md` · `results/RESULTS.json` · `results/p7-bench.json` · `results/p7-determinism.json` | P7 frozen protocol, 12/14 gates, T3 FAIL |
| `.research-cache/camel/results/fuzz-*.json` · `fix-*.json` · `repros/` | raw fuzz/fix artifacts (50 chunks, re-sweep, controls, 5 repro pairs) |
| `.research-cache/camel/tools/` | `gen_d1_fixtures.py`, `gen_pairs.py`, `fuzz_diff.py`, `schema_study.py`, `eval_harness.py`, `p5_guard_report.py` |
| `.research-cache/camel/fixtures/` (+ `heldout/HOLDOUT.sha256`) | 943 `.pair` files; tree digests `6acd9277…` / `b28f006f…` |
| `.research-cache/camel/motion/SYNTHESIS.md` | pivot synthesis, blind-lens convergence, pre-registered kills |
| `research/nightshift/camel-fuzz-bug.md` | companion narrative of the fuzz-bug episode |
| `docs/PUBLICATIONS.md` | crates.io ledger: camel 0.1.3, camel-exact 0.1.2, camel-cam-core 0.1.2, camel-codec 0.1.1, camel-guard 0.1.0; four motion 0.1.0 crates |
| GitHub `SuperInstance/camel` | README numbers; `conformance/` evidence mirror (SPEC, RESULTS, fixtures, tools, results, MAV) |
