# origin-receipt

Honestly-timestamped action and justification receipts; detects post-hoc
rationalization presented as pre-rational.

Most agent systems confabulate: they record only the narrative, not the
causes, and present post-hoc rationalization as if it preceded the action.
`origin-receipt` is an anti-confabulation primitive: four receipt kinds with
a fixed causal order, each chain-bound and immutable once written, so the
stack can answer the question every auditor asks — "did you do it because
you believed it, or do you believe it because you did it?"

## The four receipts

1. **Origin** (t0) — the action landed: which cell fired, which tick, which
   sensory channel, which executor, the raw state digest. No justification
   can be attached: the type has no such field. The write-ahead log of
   causality.
2. **Ownership** (t0+ε) — the agent claims the act as its own, referencing
   the origin receipt (bound by chain position and content digest).
3. **Justification** (t1) — the post-hoc narrative reason, explicitly marked
   post-hoc, pointing to the origin it rationalizes.
4. **Surprise** — the projected view and the inferred model disagree
   (expected digest vs inferred digest must differ): the trigger that wakes
   deliberation.

The four kinds are stored as ordinary `receipt-ledger` receipts (a
`honest_core` domain-separated SHA-256 chain), so every record is
hash-chained, tamper-evident, and anchored-verifiable.

## The lateness oracle

`query_lateness` answers for every justification:

- **Honest** — its logical timestamp is strictly later than the origin it
  references AND it carries the post-hoc marker. Maps to
  `honest_core::Verdict::Accept`.
- **Confabulated** — its timestamp is not later than the origin's, or the
  post-hoc marker is missing, or the reference dangles: a rationalization
  presented as pre-rational. It verifies Confabulated, **never** Honest —
  the marker alone does not save a forgery stamped at or before the action.
  Maps to `Refuse(Inconsistent)`.
- **NoOrigin** — no linked origin at all. Maps to
  `Refuse(UncertifiedClaim)`.

Confabulated justifications are still *stored* — evidence is never
destroyed — but they can never verify as Honest, and `verify_invariants`
refuses to certify a chain that contains one. The rendering names each
justification's verdict inline; there is no second, kinder opinion.

The design principle: do not fake pre-rationalization; record the
rationalization's lateness. An agent whose justifications are honestly
stamped AFTER its actions is more trustworthy than one whose reasoning
appears to precede its answers — the first shows actual cognition, the
second a costume.

## Structural properties

- **Payload-type partition**: the narrative path carries no causal
  vocabulary — a justification has no cell, tick or state field, only a
  reference. The slow loop cannot restate what the fast loop did.
- **Single writer**: every push takes `&mut self`; the type system excludes
  back-channel writers.
- **Verdicts are a fold over the journal**: no out-of-band state can flip a
  verdict.
- **Backdating is detectable**: the HLC word is caller-supplied (a library
  cannot prevent a backdated write), but a single-writer chain is
  non-decreasing in logical time, and `verify_invariants` names any record
  that breaks it.

## Example

```rust
use origin_receipt::{
    CognitionChain, ConfabulationReason, JustificationPayload, LatenessVerdict, OriginPayload,
};
use receipt_ledger::Hlc;

let mut chain = CognitionChain::new();
let t = |c: u16| Hlc::new(1_700_000_000_000, c).unwrap().0;

let origin = chain
    .push_origin(
        "scout",
        OriginPayload::new("motor-a", 42, None, "reflex", b"state"),
        t(0),
        None,
    )
    .unwrap();
let origin_ref = chain.origin_ref(origin).unwrap();

let honest = chain
    .push_justification(
        "scout",
        JustificationPayload {
            origin: Some(origin_ref),
            narrative: "the path was clear",
            post_hoc: true,
        },
        t(1),
        None,
    )
    .unwrap();
assert_eq!(chain.query_lateness(honest), Some(LatenessVerdict::Honest));

// the same story stamped AT the origin verifies Confabulated, never Honest
let forgery = chain
    .push_justification(
        "scout",
        JustificationPayload {
            origin: Some(origin_ref),
            narrative: "I planned this",
            post_hoc: true,
        },
        t(0),
        None,
    )
    .unwrap();
assert_eq!(
    chain.query_lateness(forgery),
    Some(LatenessVerdict::Confabulated(
        ConfabulationReason::PreRationalTimestamp
    ))
);
```

## What this is built on

`receipt-ledger` 0.1.0 (hash-chained receipts, first-bad-record
verification, HLC logical time) and `honest-core` 0.1.2 (verdicts, the
closed refusal vocabulary, locus) — consumed by version from crates.io.
Zero third-party dependencies beyond those. MSRV 1.70, `forbid(unsafe_code)`.

## What this does not do (yet)

- It does not decode an exported ledger image yet; `to_bytes` is for
  comparison and pinning. Decoding and persistence come later.
- It cannot prevent a backdated write (the clock is the writer's); it makes
  backdating detectable via chain-order monotonicity.
- A fully consistent rewrite of the whole chain is receipt-ledger's anchor
  problem (an out-of-band anchor defeats it), not this crate's.

See `RESULTS.md` for the measured gates and `DISCOVERY.md` for the design
analysis (capability partition, effect-reachability, vacuity audit).
