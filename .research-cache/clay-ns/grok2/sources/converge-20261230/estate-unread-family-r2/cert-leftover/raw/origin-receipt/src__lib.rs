//! # origin-receipt
//!
//! Honestly-timestamped action and justification receipts; detects
//! post-hoc rationalization presented as pre-rational.
//!
//! Most agent systems confabulate: they record only the narrative, not the
//! causes, and present post-hoc rationalization as if it preceded the
//! action. `origin-receipt` is the anti-confabulation primitive: four
//! receipt kinds with a fixed causal order, each chain-bound and immutable
//! once written, so the stack can answer the question every auditor asks —
//! "did you do it because you believed it, or do you believe it because you
//! did it?"
//!
//! - [`CognitionKind::Origin`] (t0) — the action landed: which cell fired,
//!   which tick, which sensory channel, which executor, the raw state
//!   digest. No justification can be attached: the type has no such field.
//!   The write-ahead log of causality.
//! - [`CognitionKind::Ownership`] (t0+eps) — the agent claims the act as its
//!   own, referencing the origin receipt.
//! - [`CognitionKind::Justification`] (t1) — the post-hoc narrative reason,
//!   explicitly marked post-hoc, pointing to the origin it rationalizes.
//! - [`CognitionKind::Surprise`] — projection-vs-model mismatch (expected
//!   digest vs inferred digest differ): the trigger that wakes deliberation.
//!
//! [`CognitionChain`] wraps `receipt_ledger::Ledger` (itself a
//! `honest_core` domain-separated hash chain) and enforces the ordering
//! invariant: a justification only *verifies* Honest if its logical
//! timestamp is strictly later than the origin it references AND it carries
//! the post-hoc marker. [`CognitionChain::query_lateness`] is the oracle:
//!
//! - [`LatenessVerdict::Honest`] — provably later than its origin, post-hoc
//!   marked. Maps to `honest_core::Verdict::Accept`.
//! - [`LatenessVerdict::Confabulated`] — timestamp not strictly later than
//!   the origin's, or marker missing, or reference dangling: a
//!   rationalization presented as pre-rational. It verifies Confabulated,
//!   NEVER Honest — the marker alone does not save a forgery. Maps to
//!   `Refuse(Inconsistent)`.
//! - [`LatenessVerdict::NoOrigin`] — no linked origin at all. Maps to
//!   `Refuse(UncertifiedClaim)`.
//!
//! The design principle: do not fake pre-rationalization; RECORD the
//! rationalization's lateness. Confabulated justifications are still stored
//! (evidence is never destroyed) but can never verify as Honest, and
//! [`CognitionChain::verify_invariants`] refuses to certify a chain that
//! contains one.
//!
//! Three structural partitions carry the guarantee (the accountable-emergence
//! discipline): the payload types partition the narrative path from the
//! causal path — a justification carries no cell, tick or state vocabulary,
//! only a reference; every push takes `&mut self`, so the type system itself
//! excludes back-channel writers; and every verdict is a fold over the
//! journal alone — no out-of-band state can flip a verdict. What cannot be
//! prevented inside a library (a backdated write, since the HLC word is
//! caller-supplied) is made detectable: a single-writer chain is
//! non-decreasing in logical time, and `verify_invariants` names any record
//! that breaks it. See DISCOVERY.md.
//!
//! ```
//! use honest_core::WhereMeasured;
//! use origin_receipt::{
//!     CognitionChain, CognitionKind, ConfabulationReason, JustificationPayload,
//!     LatenessVerdict, OriginPayload, OwnershipPayload, SurprisePayload,
//! };
//! use receipt_ledger::{payload_sha256, Hlc};
//!
//! let mut chain = CognitionChain::new();
//! let t = |counter: u16| Hlc::new(1_700_000_000_000, counter).unwrap().0;
//!
//! // t0: the action landed, before any narrative layer can touch it.
//! let origin = chain
//!     .push_origin(
//!         "scout",
//!         OriginPayload::new("motor-a", 42, Some(2), "reflex", b"raw-state"),
//!         t(0),
//!         Some(WhereMeasured::channel_only(2)),
//!     )
//!     .unwrap();
//! let origin_ref = chain.origin_ref(origin).unwrap();
//!
//! // t0+eps: the agent claims the act as its own.
//! let _ownership = chain
//!     .push_ownership("scout", OwnershipPayload { origin: origin_ref }, t(1), None)
//!     .unwrap();
//!
//! // t1: the story, honestly stamped AFTER the act and marked post-hoc.
//! let honest = chain
//!     .push_justification(
//!         "scout",
//!         JustificationPayload {
//!             origin: Some(origin_ref),
//!             narrative: "moved because the projected path was clear",
//!             post_hoc: true,
//!         },
//!         t(2),
//!         None,
//!     )
//!     .unwrap();
//! assert_eq!(chain.query_lateness(honest), Some(LatenessVerdict::Honest));
//!
//! // THE KILL: the same story stamped AT the origin verifies Confabulated,
//! // never Honest — even with the post-hoc marker set.
//! let forgery = chain
//!     .push_justification(
//!         "scout",
//!         JustificationPayload {
//!             origin: Some(origin_ref),
//!             narrative: "I planned this three steps ahead",
//!             post_hoc: true,
//!         },
//!         t(0),
//!         None,
//!     )
//!     .unwrap();
//! assert_eq!(
//!     chain.query_lateness(forgery),
//!     Some(LatenessVerdict::Confabulated(
//!         ConfabulationReason::PreRationalTimestamp
//!     ))
//! );
//!
//! // A surprise: the projection said one thing, the model inferred another.
//! let surprise = chain
//!     .push_surprise(
//!         "scout",
//!         SurprisePayload {
//!             expected_digest: payload_sha256(b"flat"),
//!             inferred_digest: payload_sha256(b"slippery"),
//!         },
//!         t(3),
//!         None,
//!     )
//!     .unwrap();
//! assert_eq!(chain.get(surprise).unwrap().kind, CognitionKind::Surprise);
//!
//! // The chain verifies against its own anchor; the log is intact, but the
//! // chain refuses to certify honest ordering while the forgery is in it.
//! let anchor = chain.anchor();
//! assert!(chain.verify(Some(&anchor)).is_ok());
//! assert!(chain.verify_invariants().is_err());
//! print!("{}", chain.to_text());
//! ```

#![forbid(unsafe_code)]
#![warn(missing_docs)]

pub mod chain;
pub mod kinds;
pub mod lateness;
pub mod render;

pub use chain::{ChainError, CognitionChain, CognitionRecord, InvariantFault};
pub use kinds::{
    CognitionKind, CognitionPayload, JustificationPayload, OriginPayload, OriginRef,
    OwnershipPayload, Payload, SurprisePayload,
};
pub use lateness::{ConfabulationReason, LatenessVerdict};
pub use receipt_ledger::{
    digest_hex, payload_sha256, Anchor, Digest, Hlc, Outcome, Receipt, Refusal, Value, Verdict,
    WhereMeasured,
};

/// Domain separator for this crate's identity (rendering, faults, docs). The
/// underlying hash chain's domain is `receipt-ledger`'s — the chain mechanism
/// is theirs and is not reimplemented here.
pub const DOMAIN: &[u8] = b"origin-receipt/v1";

/// The genesis bytes a default [`CognitionChain::new`] declares.
pub const DEFAULT_GENESIS: &[u8] = b"origin-receipt/v1/genesis";

#[cfg(doctest)]
#[doc = include_str!("../README.md")]
pub struct ReadmeDoctests;
