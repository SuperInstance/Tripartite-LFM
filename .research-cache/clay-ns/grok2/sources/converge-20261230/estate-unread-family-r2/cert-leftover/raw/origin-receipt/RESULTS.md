# origin-receipt 0.1.0 — Stage 1 RESULTS

The ANTI-CONFABULATION primitive: honestly-timestamped action and
justification receipts; detects post-hoc rationalization presented as
pre-rational. Stage 1: four receipt kinds with a fixed causal order on a
`receipt-ledger` hash chain, the `CognitionChain` ordering invariant, the
`query_lateness` oracle mapped to `honest_core` verdicts, the kill
(evidence below), and the soundness gates. `publish = false`. Name
`origin-receipt` verified FREE on crates.io at build time (2026-12-30:
`crates.io/api/v1/crates/origin-receipt` → "crate does not exist").

## Composition (not duplication)

- `receipt-ledger 0.1.0` (by version): `Receipt`, `Ledger` (the
  domain-separated SHA-256 chain, `verify` with first-bad-record
  localization, `to_bytes`), `Hlc` logical time, `payload_sha256`,
  `digest_hex`, `Outcome`/`Anchor`/`VerifyFault`. The chain mechanism is
  theirs; this crate adds the causal discipline on top, not a new chain.
- `honest-core 0.1.2` (by version): `Verdict`/`Refusal` (closed vocabulary;
  lateness verdicts map to `Accept` / `Refuse(Inconsistent)` /
  `Refuse(UncertifiedClaim)`), `WhereMeasured` locus, `Digest`/`Sha256`.
- `weight-journal 0.1.2`: transitive via receipt-ledger (the `Hlc` word
  convention, 48-bit physical ms << 16 | 16-bit counter); NOT a direct
  dependency.
- Zero third-party dependencies beyond our crates. `forbid(unsafe_code)`,
  `warn(missing_docs)`, MSRV 1.70, edition 2021.
- Constants: identity domain `origin-receipt/v1`, default genesis
  `origin-receipt/v1/genesis` (the underlying chain domain is
  receipt-ledger's, by design).

## [measured] Test counts

`cargo test` (stable 1.99.1): **29 passed, 0 failed** — 5 unit (3 kinds +
2 lateness) + 6 enforcement + 4 golden + 5 kill + 5 lateness + 2 surprise
+ 2 doctests (lib example + README example).

`cargo +1.70.0 test`: **29 passed, 0 failed** (Cargo.lock moved aside for
the run, restored byte-identical afterwards; sha256
`b2ec2911821bb4c8fc731ff0c70ece70df4480a26c1fb9921737abda21c2fb54` before
and after).

## [measured] Golden chain root

Seed: origin (t0, locus channel=2) → ownership (t0+1) → honest post-hoc
justification (t0+2) → surprise (t0+3), over the default genesis.

- **root**: `c324f9486519db97e4749fa5cf7bcb5856795fb0932f705282061f8a663b8990`
- **genesis sha256**: `737878ab7c715b9e99017659aa725b7699211a0e8e8b4817dae85f5e5f3b9b76`
- pinned in `tests/golden.rs` (root + full rendering text + lateness
  verdicts + two-run determinism: two independently built seed chains
  agree on root, bytes, text, anchor).

## [measured] The lateness verdicts — honest vs confabulated (the heart)

All measured through `query_lateness`, on chains whose origin sits at HLC
`1700000000000:0`:

| justification | verifies | maps to |
|---|---|---|
| ts later than origin, post-hoc marked | **Honest** | `Verdict::Accept` |
| ts <= origin (equal OR earlier), marked | **Confabulated**(PRE-RATIONAL-TIMESTAMP) | `Refuse(Inconsistent)` |
| ts <= origin, unmarked | **Confabulated**(PRE-RATIONAL-TIMESTAMP) | `Refuse(Inconsistent)` |
| ts later, unmarked | **Confabulated**(MISSING-POST-HOC) | `Refuse(Inconsistent)` |
| no origin linked | **NoOrigin** | `Refuse(UncertifiedClaim)` |

**THE KILL — result: the primitive is SOUND (kill did NOT fire).** A 9-case
matrix (`tests/kill.rs::kill_matrix_confabulated_never_honest`) over
{earlier, equal, later} × {marked, unmarked} × {linked, unlinked}: every
confabulated combination verifies Confabulated or NoOrigin and maps to a
refusal; the ONLY Honest cell is (later, marked, linked). The sharpest case:
a fully post-hoc-marked justification stamped AT the origin — the exact shape
of pre-rational confabulation — verifies Confabulated, never Honest (the
marker alone does not save a forgery). Additionally:

- `forgery_is_stored_but_never_laundered`: the forged record is stored and
  the hash chain verifies intact against its anchor (evidence preserved),
  the oracle names it Confabulated, `verify_invariants` refuses certification
  (`PreRationalTimestamp { seq: 1, origin_seq: 0 }`), and the rendering
  prints `LATENESS-CONFABULATED` inline — no second, kinder opinion exists.
- `backdated_write_is_detected_as_non_monotonic`: a record stamped earlier
  than its predecessor (the confabulator's backdating tool) is named by
  `verify_invariants` (`NonMonotonicTimestamp`) — a single-writer chain is
  non-decreasing in logical time.

## [measured] Gates

- `cargo test` (stable 1.99.1): 29 passed, 0 failed.
- `cargo +1.70.0 test`: 29 passed, 0 failed; lock aside/restore
  byte-identical (sha256 above).
- `cargo clippy --all-targets -- -D warnings`: clean.
- `cargo fmt --check`: clean.
- `forbid(unsafe_code)`: declared; zero `unsafe` in the crate.
- MSRV 1.70 declared (`rust-version = "1.70"`) and measured.

## What this proves

1. Four receipt kinds (origin / ownership / justification / surprise) coexist
   on one hash chain, structurally incapable of overwriting each other
   (distinct append-only records, fixed causal order, references bound by
   chain position AND content digest).
2. The lateness of a justification is queryable and the query is a fold over
   the journal: no out-of-band state can flip a verdict.
3. Pre-rational confabulation is detectable and never launderable: confabulated
   justifications verify Confabulated, block certification, and render with
   their verdict — while remaining stored as evidence.
4. Determinism: the same scenario builds byte-identical chains across runs;
   the golden root pins the encoding.

## What this does NOT prove / do

- It cannot PREVENT a backdated write: the HLC word is caller-supplied. It
  makes backdating detectable (chain-order monotonicity), but a fully
  consistent backdating campaign that keeps the chain monotonic is only
  defeatable by an out-of-band anchor — receipt-ledger's anchor problem, not
  this crate's.
- It does not decode an exported ledger image yet (`to_bytes` is for
  comparison and pinning); the defense-in-depth invariant faults
  (`DanglingOriginRef`, ownership faults) are reserved for that stage-2 path
  and are documented as unreachable-via-stage-1-API (see DISCOVERY.md §3).
- It does not model multi-origin acts (one act, several origin receipts) or
  receipt-bound surprise (prediction + sensory receipts diffed at a tick
  boundary — stage 1 carries digests, not receipt references).
- Verdicts judge recorded causal order, not narrative truth: a story can be
  Honest (late and marked) and still be wrong.

## What stage 2 needs

See DISCOVERY.md §5: capability tokens across an actor boundary (fast/slow
loops as separate actors — witness-receipt / actor-clocks seams); typed
replay/decode of exported images (making the defense-in-depth faults live);
surprise bound to two receipt references; anchor surfaced in rendering;
act-level ownership over multiple origins.

## Design analysis

`DISCOVERY.md` records the accountable-emergence seed integration: which
partitions are structural today (payload-type partition, single writer,
reference binding, verdicts-as-fold), why a capability token within one
library would be theater (deferred to the actor-boundary stage), and the
vacuity audit — every shipped constraint with the failure mode it can fire
and the test that fires it.
