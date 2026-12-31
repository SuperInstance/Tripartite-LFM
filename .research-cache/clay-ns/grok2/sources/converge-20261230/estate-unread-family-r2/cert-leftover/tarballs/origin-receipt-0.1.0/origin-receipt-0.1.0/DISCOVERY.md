# DISCOVERY.md — seed integration: the accountable-emergence dialectic

Stage 1 of `origin-receipt` consumed the seed material at
`../vision/seeds-accountable-emergence/` (02-mechanisms.md §1 fast/slow loop
capability partition, §2 effect-reachability through the record, §3 surprise
as a diff of two receipted records; 03-critique.md / 05-linter.md: "a
constraint is only as strong as the failure mode it names"). This file records
what was folded into stage 1, what was deferred, and the vacuity audit.

## 1. Capability partition (02 §1) — folded: the detectable half; deferred: the token half

The dialectic: the slow loop's API surface must not include the origin-write
operation — "unreachable, not merely not exercised."

**What is already structural in stage 1 (named, not assumed):**

1. **Payload-type partition.** `JustificationPayload` has no cell, tick,
   channel, or state field — only an `OriginRef` (seq + content digest). The
   narrative path cannot restate what the fast loop did, because its types do
   not contain the words for it. This is a real type-level partition: the
   confabulating agent cannot smuggle "I knew the state at t0" into its story.
2. **Single writer.** Every push takes `&mut self`. Rust's borrow checker
   makes concurrent or back-channel writers impossible within the library:
   one chain, one append order. The `&mut` *is* a capability partition.
3. **Reference binding.** An origin reference is bound by chain position AND
   payload digest (`OriginRef`), re-checked at query time — a justification
   cannot drift from the origin it cites.
4. **No raw path.** The four typed push methods are the only mutation
   surface; `push_record` is private. Every effect on the chain *is* a typed,
   kinded, digest-bound cognition receipt.

**What a capability token would cost (and why it is deferred):** within one
library process, an `OriginCapability` token handed to the "fast loop" is
indistinguishable from a token the slow loop also holds — anyone with the
chain reference can construct or copy it. A token without an actor boundary
(separate tasks/processes/crates, message-passing between them) is policy
dressed as structure: exactly the vacuous-constraint disease 03-critique
names. **Deferred to stage 2**, when the fast/slow loops become separate
actors (the natural seams: `witness-receipt` and `actor-clocks` from the same
family — a capability token crossing an actor boundary is genuinely
unreachable, and the partition becomes structural in the dialectic's sense).

**What was folded now — the detectable half:** the confabulator's actual tool
is *backdating*: the HLC word is caller-supplied, so a library can never
prevent an origin written late with an early stamp. But detectability is
cheap and real: a single-writer HLC chain is non-decreasing in logical time
(weight-journal's join=max discipline). `verify_invariants` now names any
record whose word is earlier than its predecessor's
(`InvariantFault::NonMonotonicTimestamp`). The failure mode is constructible
and tested (`backdated_write_is_detected_as_non_monotonic` in tests/kill.rs):
not vacuous. A backdated origin that also breaks justification lateness is
named twice (monotonicity first, then the kind fault).

**Residual risk (named, not hidden):** a *fully consistent* backdating
campaign — rewriting every record's words so the chain stays monotonic — is
not detectable from inside the journal. That is receipt-ledger's anchor
problem (an out-of-band anchor defeats a consistent rewrite), and it is
receipt-ledger's, not this crate's. Stage 2 should surface the anchor in the
rendering.

## 2. Effect-reachability through the record (02 §2) — folded as a named invariant

The dialectic: "no effect without a record, as a type error not a check;
world-state is a fold over the journal."

Applied to `CognitionChain`, this becomes three properties, all true in stage
1 and now documented in the crate docs:

1. **Totality at the crate level**: there is no operation that mutates the
   chain except a typed push (property 4 above). The "type error not a check"
   reading: you cannot append a receipt without choosing a kind, because the
   only methods that take one are the four kind-specific pushes.
2. **Verdicts are a fold over the journal**: `query_lateness` and
   `verify_invariants` read only chain-resident records. No out-of-band state
   — no narrative, no policy, no caller opinion — can flip Honest to
   Confabulated or back. The lateness verdict is a function of the journal
   alone.
3. **The root is a fold**: `verify` re-derives the head from the records' own
   canonical bytes; the chain's state *is* the journal's fold.

**Deferred to stage 2:** (a) replay/decode — re-deriving a typed chain from
an exported image (receipt-ledger has `replay` for plain receipts; typed
payload decoding is the missing piece, and it is where the defense-in-depth
faults below become live); (b) surprise as a diff of two *receipted*
records (02 §3): stage 1 carries expected/inferred digests; stage 2 should
bind both sides to receipt references (a prediction receipt and a sensory
receipt, diffed at a tick boundary), so surprise is computable from records
alone and the forward model is itself a record.

## 3. Vacuity audit (03/05 lesson: "a constraint is only as strong as the failure mode it names")

Every constraint shipped in stage 1, its fireable failure mode, and the test
that fires it:

| Constraint | Failure mode it names | Fires in test |
|---|---|---|
| `PreRationalTimestamp` kill | story stamped at/before the act (the confabulation itself) | `kill_matrix_confabulated_never_honest`, `the_marker_alone_does_not_save_a_forgery` |
| `MissingPostHocMarker` | unmarked narrative presented as reasoning | `unmarked_justification_is_confabulated_even_when_later`, matrix |
| `NoOrigin` | ungrounded narrative | `justification_without_origin_is_no_origin`, matrix |
| `SurpriseWithoutMismatch` | "surprise" with no mismatch (mislabeled non-event) | `surprise_without_mismatch_is_refused` |
| `OwnershipBeforeOrigin` (push) | ownership claimed before the act | `ownership_cannot_predate_its_origin` |
| `UnknownOriginRef` / `OriginRefNotOrigin` / `OriginRefMismatch` (push) | citations of nothing / wrong kind / wrong content | `enforcement.rs` (3 tests) |
| `EmptyActor` | unattributed action | `empty_actor_is_refused` |
| `NonMonotonicTimestamp` | backdated or reordered write | `backdated_write_is_detected_as_non_monotonic` |
| `PreRationalTimestamp` / `MissingPostHocMarker` (invariants) | certification laundering | `forgery_is_stored_but_never_laundered`, `honest_chain_certifies_and_confabulation_blocks_certification` |

**Explicitly non-vacuous-by-design (defense in depth, named as such):**
`InvariantFault::DanglingOriginRef`, `OwnershipDanglingOriginRef`, and
`OwnershipBeforeOrigin` (invariant form) cannot fire through the stage-1 API
— push validates every reference. They are reserved for the stage-2 decode
and replay path, where externally supplied bytes could introduce them. They
are documented in `chain.rs` as unreachable-today precisely so they are never
mistaken for constraints that fire.

## 4. The storage-permissive / verdict-strict resolution

The dialectic wants partitioning at the write boundary. Stage 1 splits the
difference deliberately: **storage is permissive, verdicts are strict**.
Refusing to store a confabulated justification would destroy the evidence
that makes confabulation detectable — the chain would silently become a
place where only honest stories exist, which is indistinguishable from a
place where confabulation never happens. Instead: everything is stored and
chain-bound; nothing confabulated can ever *verify* honest; certification
refuses; rendering names the verdict inline. The write boundary enforces
what is enforceable without eating evidence (reference resolution, surprise
mismatch, ownership order, actor attribution); the verdict boundary enforces
what must never be laundered (lateness, marker).

## 5. Stage 2 wishlist (from this exploration)

1. Capability tokens across an actor boundary (fast loop / slow loop as
   separate actors; `witness-receipt`, `actor-clocks` seams).
2. Typed replay/decode of exported images; make the defense-in-depth faults
   live.
3. Surprise bound to two receipt references (prediction + sensory), diffed at
   a tick boundary (02 §3).
4. Surface the anchor in rendering; document the consistent-rewrite residual
   risk in the README.
5. Ownership of *multiple* origins per act (an act may have several origin
   receipts — cell + channel + executor), if the family needs act-level
   ownership.
