# The fuzz loop that caught a bug in our own published verifier

2026-12-30. Lane: camel (exact 2.5D CAM pair verification). Evidence labels: [proved] [measured] [design] [inferred] [unverified].

## The arc in one paragraph

A claim was made about rational geometry kernels (Camel D1: an exact verifier for toolpath/outline
pairs, no floating point). It was built, gated, and published to crates.io as `camel-cam-core`
0.1.1 [measured]. An *independent oracle* was then written — a stdlib-only Python re-implementation
of the normative grammar with exact `Fraction` predicates, sharing no code with the Rust — and a
differential fuzzer ran 50,000 adversarial pairs through both [measured]. It disagreed on 300.
Two hundred were genuinely open questions in the grammar (fill rule for self-intersecting stock —
filed as spec findings, not papered over). One hundred were a **real soundness bug in the Rust
verifier**: the containment fast path trusted "consistent turn signs ⇒ convex", which is false for
non-simple polygons, and §4.2 deliberately allows a non-simple stock. A pentagram-ordered stock
accepted cuts that provably left the material [proved: repro files].

## The fix and its verification

`stock_convex = polygon_is_simple(stock) && ring_is_convex(stock)` — one line, fail-closed on any
error to the exact slow path, check order untouched. Verification was pre-registered before
writing it [design]: the 5 repros must flip from wrong-accept to `Reject(CutOutsideStock)`
(5/5 did), a 5,000-pair re-sweep on the bug-producing seeds must hit **0 disagreements** (it did;
the same seeds gave 30 under 0.1.1), a 2,000-pair control on previously-clean seeds must stay
0 (it did), and the 720-fixture replay must stay identical (it did) [measured, camel/RESULTS-P3-FIX.md].
The call-site audit found exactly one use of the shortcut per crate; the vendored umbrella copy
was fixed byte-identically. Released as 0.1.2 in both `camel-cam-core` and `camel` [measured].

## Why this matters beyond one crate

- Bug class: optimization shortcuts that smuggle an *implicit simplicity assumption* into a
  predicate documented to work on general polygons. It survives example-based testing (all 223
  D1 fixtures had simple stock families by construction) and dies in 440 lines/s to a second
  implementation that generates its own edge cases [measured].
- The cheap ingredients of the loop are now all published, independent crates: `camel-cam-core`
  (verifier), the conformance corpus in `SuperInstance/camel/conformance/` (generator + 720+240
  fixtures), `fuzz_diff.py` (driver, stdlib only). Anyone can re-run the argument.
- Process honesty: the two AMBIGUOUS classes are pinned to current semantics and flagged for
  revisiting if the grammar ever defines a fill convention. The 50k sweep was not re-run post-fix
  (5k re-sweep + controls were), and that sampling choice is stated, not hidden.

Numbers table, per-fixture logs, and repro files: `camel/RESULTS-P3.md`, `camel/RESULTS-P3-FIX.md`,
`camel/results/` (and the same under the GitHub `conformance/` tree).
