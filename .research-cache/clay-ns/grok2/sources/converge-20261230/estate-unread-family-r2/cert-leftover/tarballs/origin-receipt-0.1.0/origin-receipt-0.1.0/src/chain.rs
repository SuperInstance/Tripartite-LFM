//! The cognition chain: four receipt kinds on one hash chain, with the
//! ordering invariant enforced as a verdict oracle.
//!
//! [`CognitionChain`] wraps [`receipt_ledger::Ledger`] — the chain mechanism
//! is theirs (a `honest_core` domain-separated SHA-256 chain) and is not
//! reimplemented here. What this crate adds is the causal discipline on
//! top: four receipt kinds in fixed causal order, references bound by
//! position AND content digest, and the lateness oracle that can never be
//! talked into calling a confabulation honest.
//!
//! Three structural properties (the accountable-emergence partitions):
//!
//! - **Payload-type partition.** The narrative path carries no causal
//!   vocabulary: [`JustificationPayload`](crate::JustificationPayload) has no
//!   cell, tick, channel or state field — only an [`OriginRef`]. The slow
//!   loop cannot restate what the fast loop did, because its types do not
//!   contain the words for it.
//! - **Single writer.** Every push takes `&mut self`, so the type system
//!   itself excludes concurrent or back-channel writers: one chain, one
//!   append order.
//! - **Verdicts are a fold over the journal.** [`CognitionChain::query_lateness`]
//!   and [`CognitionChain::verify_invariants`] read only chain-resident
//!   records. No out-of-band state can flip a verdict; the world-state of
//!   this chain *is* the journal.
//!
//! What the library cannot do is *prevent* a backdated write: the HLC word
//! is caller-supplied. It makes backdating *detectable*: a single-writer
//! HLC chain is non-decreasing in logical time, and
//! [`CognitionChain::verify_invariants`] names any record that breaks it
//! ([`InvariantFault::NonMonotonicTimestamp`]).
//!
//! Storage is permissive, verdicts are strict: confabulated justifications
//! are stored (evidence is never destroyed — refusing to store them would
//! destroy exactly the evidence that makes confabulation detectable) but
//! they verify [`LatenessVerdict::Confabulated`](crate::LatenessVerdict::Confabulated),
//! never Honest, and the chain refuses to certify honest ordering while any
//! is present.

use honest_core::{Anchor, Digest, Outcome, WhereMeasured};
use receipt_ledger::{Ledger, PushError, Receipt, Verdict, VerifyFault};

use crate::kinds::{
    CognitionKind, CognitionPayload, JustificationPayload, OriginPayload, OriginRef,
    OwnershipPayload, SurprisePayload,
};
use crate::lateness::{ConfabulationReason, LatenessVerdict};

/// One stored cognition record: its kind, its chain position, the receipt as
/// stored in the ledger, the chain head its row produced, and the typed
/// payload. Immutable once written: there is no mutating accessor.
#[derive(Clone, Copy, Debug)]
pub struct CognitionRecord {
    /// The receipt kind (fixed causal-order position).
    pub kind: CognitionKind,
    /// Position in the chain (0-based), assigned by the ledger.
    pub seq: u64,
    /// The receipt as stored in the underlying ledger.
    pub receipt: Receipt,
    /// The chain head after this record's row was appended.
    pub head: Digest,
    /// The typed payload the receipt's digest binds.
    pub payload: CognitionPayload,
}

/// Why a push was refused.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ChainError {
    /// The actor label was empty.
    EmptyActor,
    /// The action-kind label was empty (unreachable from this crate's API;
    /// kept because the underlying ledger declares it).
    EmptyActionKind,
    /// A reference points at a chain position that does not exist.
    UnknownOriginRef {
        /// The referenced (non-existent) position.
        seq: u64,
    },
    /// A reference points at a record that is not an origin.
    OriginRefNotOrigin {
        /// The referenced position.
        seq: u64,
        /// The kind found there instead.
        found: CognitionKind,
    },
    /// A reference's digest does not match the stored origin's payload.
    OriginRefMismatch {
        /// The referenced position.
        seq: u64,
    },
    /// An ownership timestamp is earlier than its origin's.
    OwnershipBeforeOrigin,
    /// A surprise payload's expected and inferred digests are equal: there
    /// is no mismatch to be surprised by.
    SurpriseWithoutMismatch,
}

impl core::fmt::Display for ChainError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Self::EmptyActor => f.write_str("actor label is empty"),
            Self::EmptyActionKind => f.write_str("action-kind label is empty"),
            Self::UnknownOriginRef { seq } => {
                write!(f, "origin reference points at record {seq}, which is not in the chain")
            }
            Self::OriginRefNotOrigin { seq, found } => write!(
                f,
                "origin reference points at record {seq}, which is a {found} receipt, not an origin"
            ),
            Self::OriginRefMismatch { seq } => write!(
                f,
                "origin reference for record {seq} does not match the stored origin's payload digest"
            ),
            Self::OwnershipBeforeOrigin => {
                f.write_str("ownership timestamp is earlier than its origin's")
            }
            Self::SurpriseWithoutMismatch => f.write_str(
                "surprise payload's expected and inferred digests are equal: no mismatch",
            ),
        }
    }
}

impl std::error::Error for ChainError {}

/// Why the chain refuses to certify honest causal ordering.
///
/// Faults are reported in chain order: the first record (lowest `seq`) that
/// breaks an invariant wins. Within one record, the chain-order fault
/// ([`Self::NonMonotonicTimestamp`]) is checked before the kind-specific
/// ones.
///
/// Note on reachability: [`Self::DanglingOriginRef`] and the two ownership
/// faults cannot fire through this crate's stage-1 API (push validates
/// every reference). They are defense in depth for the stage-2 decode and
/// replay path, where externally supplied bytes could introduce them — and
/// are named here precisely so they are never mistaken for constraints that
/// fire today.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum InvariantFault {
    /// A later record claims an earlier HLC word: a backdated or reordered
    /// write. A single-writer chain is non-decreasing in logical time; this
    /// is the confabulator's tool, made detectable.
    NonMonotonicTimestamp {
        /// The offending record's position.
        seq: u64,
        /// The previous record's HLC word.
        prev: u64,
        /// The offending record's HLC word.
        ts: u64,
    },
    /// A justification's timestamp is not strictly later than its origin's:
    /// the rationalization is presented as pre-rational.
    PreRationalTimestamp {
        /// The justification's position.
        seq: u64,
        /// The origin it cites.
        origin_seq: u64,
    },
    /// A justification lacks the explicit post-hoc marker.
    MissingPostHocMarker {
        /// The justification's position.
        seq: u64,
        /// The origin it cites.
        origin_seq: u64,
    },
    /// A justification's reference does not resolve to an origin record in
    /// the chain (missing, wrong kind, or digest mismatch). Unreachable via
    /// the stage-1 API; reserved for the stage-2 decode path.
    DanglingOriginRef {
        /// The justification's position.
        seq: u64,
        /// The origin it cites.
        origin_seq: u64,
    },
    /// An ownership timestamp is earlier than its origin's. Unreachable via
    /// the stage-1 API (push refuses it); reserved for the stage-2 decode
    /// path.
    OwnershipBeforeOrigin {
        /// The ownership's position.
        seq: u64,
        /// The origin it cites.
        origin_seq: u64,
    },
    /// An ownership reference does not resolve to an origin record. Same
    /// reachability note as [`Self::DanglingOriginRef`].
    OwnershipDanglingOriginRef {
        /// The ownership's position.
        seq: u64,
        /// The origin it cites.
        origin_seq: u64,
    },
}

impl core::fmt::Display for InvariantFault {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Self::NonMonotonicTimestamp { seq, prev, ts } => write!(
                f,
                "record {seq} claims logical time {ts}, earlier than record's {prev}: a backdated or reordered write"
            ),
            Self::PreRationalTimestamp { seq, origin_seq } => write!(
                f,
                "justification {seq} is not later than its origin {origin_seq}: presented as pre-rational"
            ),
            Self::MissingPostHocMarker { seq, .. } => {
                write!(f, "justification {seq} lacks the post-hoc marker")
            }
            Self::DanglingOriginRef { seq, origin_seq } => write!(
                f,
                "justification {seq} cites origin {origin_seq}, which does not resolve in the chain"
            ),
            Self::OwnershipBeforeOrigin { seq, origin_seq } => write!(
                f,
                "ownership {seq} predates its origin {origin_seq}"
            ),
            Self::OwnershipDanglingOriginRef { seq, origin_seq } => write!(
                f,
                "ownership {seq} cites origin {origin_seq}, which does not resolve in the chain"
            ),
        }
    }
}

impl std::error::Error for InvariantFault {}

/// An append-only chain of cognition receipts with the lateness oracle.
///
/// The four push methods are the only mutation surface: there is no raw
/// receipt path that bypasses kind validation (effect-reachability through
/// the record — every effect on this chain *is* a typed cognition receipt).
#[derive(Clone, Debug)]
pub struct CognitionChain {
    ledger: Ledger,
    records: Vec<CognitionRecord>,
}

impl Default for CognitionChain {
    fn default() -> Self {
        Self::new()
    }
}

impl CognitionChain {
    /// A new chain over [`crate::DEFAULT_GENESIS`].
    pub fn new() -> Self {
        Self::with_genesis(crate::DEFAULT_GENESIS)
    }

    /// A new chain over caller-declared genesis bytes.
    pub fn with_genesis(genesis: &[u8]) -> Self {
        Self {
            ledger: Ledger::with_genesis(genesis),
            records: Vec::new(),
        }
    }

    /// The declared genesis bytes.
    pub fn genesis(&self) -> &[u8] {
        self.ledger.genesis()
    }

    /// Records in the chain.
    pub fn len(&self) -> usize {
        self.records.len()
    }

    /// Whether the chain is empty.
    pub fn is_empty(&self) -> bool {
        self.records.is_empty()
    }

    /// The chain head: the root digest.
    pub fn root(&self) -> Digest {
        self.ledger.root()
    }

    /// The anchor a third party needs to verify everything written so far.
    pub fn anchor(&self) -> Anchor {
        self.ledger.anchor()
    }

    /// The record at position `seq`, if any.
    pub fn get(&self, seq: u64) -> Option<&CognitionRecord> {
        self.records.get(usize::try_from(seq).ok()?)
    }

    /// Iterate records in append order.
    pub fn iter(&self) -> impl Iterator<Item = &CognitionRecord> {
        self.records.iter()
    }

    /// Verify the underlying ledger (hash chain integrity) against an
    /// optional out-of-band anchor. This says the log is intact — not that
    /// its causal ordering is honest; that is
    /// [`CognitionChain::verify_invariants`].
    pub fn verify(&self, anchor: Option<&Anchor>) -> Result<Outcome, VerifyFault> {
        self.ledger.verify(anchor)
    }

    /// The canonical export image (delegated to the ledger).
    pub fn to_bytes(&self) -> Vec<u8> {
        self.ledger.to_bytes()
    }

    /// Build an [`OriginRef`] for the origin at `seq`: its position and its
    /// stored payload digest, bound together. `None` if `seq` is not an
    /// origin record.
    pub fn origin_ref(&self, seq: u64) -> Option<OriginRef> {
        let rec = self.origin_record(seq)?;
        Some(OriginRef {
            seq,
            digest: rec.receipt.payload_digest,
        })
    }

    /// t0: record that the action landed. No justification can be attached:
    /// the payload type has no field for one.
    pub fn push_origin(
        &mut self,
        actor: &'static str,
        payload: OriginPayload,
        ts: u64,
        locus: Option<WhereMeasured>,
    ) -> Result<u64, ChainError> {
        self.push_record(
            actor,
            CognitionKind::Origin,
            CognitionPayload::Origin(payload),
            ts,
            locus,
        )
    }

    /// t0+eps: the agent claims the act as its own. The reference must
    /// resolve to an origin already in the chain (place AND digest), and the
    /// ownership may not predate its origin.
    pub fn push_ownership(
        &mut self,
        actor: &'static str,
        payload: OwnershipPayload,
        ts: u64,
        locus: Option<WhereMeasured>,
    ) -> Result<u64, ChainError> {
        let origin_ts = self
            .resolve_origin(payload.origin)?
            .receipt
            .timestamp_logical;
        if ts < origin_ts {
            return Err(ChainError::OwnershipBeforeOrigin);
        }
        self.push_record(
            actor,
            CognitionKind::Ownership,
            CognitionPayload::Ownership(payload),
            ts,
            locus,
        )
    }

    /// t1: record the post-hoc narrative reason.
    ///
    /// This method deliberately does NOT refuse a justification whose
    /// timestamp is not later than its origin's, or that lacks the post-hoc
    /// marker: refusing to store it would destroy the evidence that makes
    /// the confabulation detectable. The ordering invariant is enforced at
    /// the verdict boundary instead — [`CognitionChain::query_lateness`]
    /// judges it, and [`CognitionChain::verify_invariants`] refuses to
    /// certify the chain while any is present. A justification whose
    /// reference does not resolve to an existing origin IS refused here.
    pub fn push_justification(
        &mut self,
        actor: &'static str,
        payload: JustificationPayload,
        ts: u64,
        locus: Option<WhereMeasured>,
    ) -> Result<u64, ChainError> {
        if let Some(r) = payload.origin {
            // Validate place, kind and content binding; the borrow ends
            // before the push.
            let _ = self.resolve_origin(r)?;
        }
        self.push_record(
            actor,
            CognitionKind::Justification,
            CognitionPayload::Justification(payload),
            ts,
            locus,
        )
    }

    /// Record a projection-vs-model mismatch. Expected and inferred digests
    /// must differ: a surprise without a mismatch is not a surprise.
    pub fn push_surprise(
        &mut self,
        actor: &'static str,
        payload: SurprisePayload,
        ts: u64,
        locus: Option<WhereMeasured>,
    ) -> Result<u64, ChainError> {
        if payload.expected_digest == payload.inferred_digest {
            return Err(ChainError::SurpriseWithoutMismatch);
        }
        self.push_record(
            actor,
            CognitionKind::Surprise,
            CognitionPayload::Surprise(payload),
            ts,
            locus,
        )
    }

    /// The lateness oracle. For a justification record:
    ///
    /// - [`LatenessVerdict::Honest`] — its logical timestamp is strictly
    ///   later than the origin it references, and the post-hoc marker is
    ///   set;
    /// - [`LatenessVerdict::Confabulated`] — the timestamp is not strictly
    ///   later (`PreRationalTimestamp`), the marker is missing
    ///   (`MissingPostHocMarker`), or the reference does not resolve
    ///   (`DanglingOriginRef`). Checked in that fixed order;
    /// - [`LatenessVerdict::NoOrigin`] — no origin linked at all.
    ///
    /// `None` for an unknown position or a record that is not a
    /// justification. The verdict is computed from the journal alone.
    pub fn query_lateness(&self, seq: u64) -> Option<LatenessVerdict> {
        let rec = self.get(seq)?;
        let payload = match rec.payload {
            CognitionPayload::Justification(p) => p,
            _ => return None,
        };
        let origin_ref = match payload.origin {
            None => return Some(LatenessVerdict::NoOrigin),
            Some(r) => r,
        };
        let origin = self.origin_record(origin_ref.seq)?;
        if origin.receipt.payload_digest != origin_ref.digest {
            return Some(LatenessVerdict::Confabulated(
                ConfabulationReason::DanglingOriginRef,
            ));
        }
        if rec.receipt.timestamp_logical <= origin.receipt.timestamp_logical {
            return Some(LatenessVerdict::Confabulated(
                ConfabulationReason::PreRationalTimestamp,
            ));
        }
        if !payload.post_hoc {
            return Some(LatenessVerdict::Confabulated(
                ConfabulationReason::MissingPostHocMarker,
            ));
        }
        Some(LatenessVerdict::Honest)
    }

    /// Certify (or refuse to certify) the chain's causal ordering.
    ///
    /// Walks the records in chain order and names the first fault:
    ///
    /// 1. chain order: a single-writer HLC chain is non-decreasing; a record
    ///    claiming an earlier word than its predecessor is a backdated or
    ///    reordered write ([`InvariantFault::NonMonotonicTimestamp`]);
    /// 2. ownership: the reference resolves to the cited origin (place and
    ///    digest) and does not predate it;
    /// 3. justification: the reference resolves, the timestamp is strictly
    ///    later than the origin's, and the post-hoc marker is set. A
    ///    justification with no origin linked is not an ordering fault — it
    ///    is judged [`LatenessVerdict::NoOrigin`] by the oracle instead.
    pub fn verify_invariants(&self) -> Result<(), InvariantFault> {
        let mut prev_ts: Option<u64> = None;
        for rec in &self.records {
            let ts = rec.receipt.timestamp_logical;
            if let Some(p) = prev_ts {
                if ts < p {
                    return Err(InvariantFault::NonMonotonicTimestamp {
                        seq: rec.seq,
                        prev: p,
                        ts,
                    });
                }
            }
            prev_ts = Some(ts);
            match rec.payload {
                CognitionPayload::Origin(_) | CognitionPayload::Surprise(_) => {}
                CognitionPayload::Ownership(p) => {
                    let origin = self.origin_record(p.origin.seq).ok_or(
                        InvariantFault::OwnershipDanglingOriginRef {
                            seq: rec.seq,
                            origin_seq: p.origin.seq,
                        },
                    )?;
                    if origin.receipt.payload_digest != p.origin.digest {
                        return Err(InvariantFault::OwnershipDanglingOriginRef {
                            seq: rec.seq,
                            origin_seq: p.origin.seq,
                        });
                    }
                    if ts < origin.receipt.timestamp_logical {
                        return Err(InvariantFault::OwnershipBeforeOrigin {
                            seq: rec.seq,
                            origin_seq: p.origin.seq,
                        });
                    }
                }
                CognitionPayload::Justification(p) => {
                    if let Some(r) = p.origin {
                        let origin =
                            self.origin_record(r.seq)
                                .ok_or(InvariantFault::DanglingOriginRef {
                                    seq: rec.seq,
                                    origin_seq: r.seq,
                                })?;
                        if origin.receipt.payload_digest != r.digest {
                            return Err(InvariantFault::DanglingOriginRef {
                                seq: rec.seq,
                                origin_seq: r.seq,
                            });
                        }
                        if ts <= origin.receipt.timestamp_logical {
                            return Err(InvariantFault::PreRationalTimestamp {
                                seq: rec.seq,
                                origin_seq: r.seq,
                            });
                        }
                        if !p.post_hoc {
                            return Err(InvariantFault::MissingPostHocMarker {
                                seq: rec.seq,
                                origin_seq: r.seq,
                            });
                        }
                    }
                }
            }
        }
        Ok(())
    }

    /// Resolve an origin reference to the stored origin record: the position
    /// must exist, the record must be an origin, and the digest must match.
    fn resolve_origin(&self, r: OriginRef) -> Result<&CognitionRecord, ChainError> {
        let idx =
            usize::try_from(r.seq).map_err(|_| ChainError::UnknownOriginRef { seq: r.seq })?;
        let rec = self
            .records
            .get(idx)
            .ok_or(ChainError::UnknownOriginRef { seq: r.seq })?;
        if rec.kind != CognitionKind::Origin {
            return Err(ChainError::OriginRefNotOrigin {
                seq: r.seq,
                found: rec.kind,
            });
        }
        if rec.receipt.payload_digest != r.digest {
            return Err(ChainError::OriginRefMismatch { seq: r.seq });
        }
        Ok(rec)
    }

    /// The record at `seq`, if it exists and is an origin.
    fn origin_record(&self, seq: u64) -> Option<&CognitionRecord> {
        let rec = self.get(seq)?;
        if rec.kind == CognitionKind::Origin {
            Some(rec)
        } else {
            None
        }
    }

    /// The one mutation surface: append a typed, kinded, digest-bound record.
    fn push_record(
        &mut self,
        actor: &'static str,
        kind: CognitionKind,
        payload: CognitionPayload,
        ts: u64,
        locus: Option<WhereMeasured>,
    ) -> Result<u64, ChainError> {
        let receipt = Receipt::new(
            actor,
            kind.action_kind(),
            payload.digest(),
            Verdict::Accept,
            ts,
            locus,
        );
        self.ledger.push(receipt).map_err(|e| match e {
            PushError::EmptyActor => ChainError::EmptyActor,
            PushError::EmptyActionKind => ChainError::EmptyActionKind,
        })?;
        let seq = self.records.len() as u64;
        let entry = self
            .ledger
            .get(self.records.len())
            .expect("the ledger appended this entry");
        self.records.push(CognitionRecord {
            kind,
            seq,
            receipt: entry.receipt,
            head: entry.head,
            payload,
        });
        Ok(seq)
    }
}
