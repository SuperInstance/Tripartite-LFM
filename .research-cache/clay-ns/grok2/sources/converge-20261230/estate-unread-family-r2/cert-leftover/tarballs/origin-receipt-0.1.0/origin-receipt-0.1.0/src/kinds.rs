//! The four receipt kinds and their canonically encoded payloads.
//!
//! Encoding follows the family convention: a version tag, length-prefixed
//! UTF-8, little-endian integers, 32-byte digests, `0x00`/`0x01` optionals,
//! and no floats anywhere. The same payloads always produce the same bytes.

use honest_core::Digest;
use receipt_ledger::payload_sha256;

/// The four receipt kinds, in fixed causal order.
///
/// Origin (t0) precedes Ownership (t0+eps), which precedes Justification
/// (t1, post-hoc). Surprise is the mismatch trigger that wakes deliberation;
/// it carries no reference and can fire at any point.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum CognitionKind {
    /// t0: the action landed. Cell, tick, sensory channel, executor, raw
    /// state digest. No justification can be attached.
    Origin,
    /// t0+eps: the agent claims the act as its own, referencing the origin.
    Ownership,
    /// t1: the post-hoc narrative reason, explicitly marked, pointing to the
    /// origin it rationalizes.
    Justification,
    /// Projection-vs-model mismatch: the trigger that wakes deliberation.
    Surprise,
}

impl CognitionKind {
    /// Every kind, in fixed causal order.
    pub const ALL: [CognitionKind; 4] = [
        CognitionKind::Origin,
        CognitionKind::Ownership,
        CognitionKind::Justification,
        CognitionKind::Surprise,
    ];

    /// The stable action-kind label stored in the ledger receipt.
    pub const fn action_kind(self) -> &'static str {
        match self {
            Self::Origin => "origin",
            Self::Ownership => "ownership",
            Self::Justification => "justification",
            Self::Surprise => "surprise",
        }
    }

    /// Position in the fixed causal order (0 = earliest).
    pub const fn rank(self) -> u8 {
        match self {
            Self::Origin => 0,
            Self::Ownership => 1,
            Self::Justification => 2,
            Self::Surprise => 3,
        }
    }
}

impl core::fmt::Display for CognitionKind {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        f.write_str(self.action_kind())
    }
}

/// A payload that can become a receipt's digest-bound body.
pub trait Payload {
    /// The canonical encoding of this payload.
    fn encode_vec(&self) -> Vec<u8>;

    /// SHA-256 of the canonical encoding: the digest the receipt carries.
    fn digest(&self) -> Digest {
        payload_sha256(&self.encode_vec())
    }
}

/// The typed payload of a cognition record: which of the four receipt kinds
/// it belongs to, and its content.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub enum CognitionPayload {
    /// An origin payload (t0): the action landed.
    Origin(OriginPayload),
    /// An ownership payload (t0+eps): the act is claimed.
    Ownership(OwnershipPayload),
    /// A justification payload (t1): the post-hoc narrative.
    Justification(JustificationPayload),
    /// A surprise payload: projection-vs-model mismatch.
    Surprise(SurprisePayload),
}

impl CognitionPayload {
    /// SHA-256 of this payload's canonical encoding: the digest the receipt
    /// carries. An auditor can recompute it from the payload alone.
    pub fn digest(&self) -> Digest {
        match self {
            Self::Origin(p) => p.digest(),
            Self::Ownership(p) => p.digest(),
            Self::Justification(p) => p.digest(),
            Self::Surprise(p) => p.digest(),
        }
    }
}

/// Which origin receipt a later receipt references: its chain position and
/// its payload digest, so the reference is bound by both place and content.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct OriginRef {
    /// Position of the origin receipt in the chain (0-based).
    pub seq: u64,
    /// Payload digest of that origin receipt (content binding).
    pub digest: Digest,
}

/// t0: the action landed. Which cell fired, which tick, which sensory
/// channel, which executor, and the raw state digest. Structurally incapable
/// of carrying a justification: there is no such field.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct OriginPayload {
    /// Which cell fired.
    pub cell: &'static str,
    /// Which tick.
    pub tick: u64,
    /// Which sensory channel, when the action came from one.
    pub channel: Option<u32>,
    /// Which sub-agent or executor ran the action.
    pub executor: &'static str,
    /// SHA-256 of the raw state at the moment of action.
    pub state_digest: Digest,
}

impl OriginPayload {
    /// A payload hashing the given raw state bytes.
    pub fn new(
        cell: &'static str,
        tick: u64,
        channel: Option<u32>,
        executor: &'static str,
        state: &[u8],
    ) -> Self {
        Self {
            cell,
            tick,
            channel,
            executor,
            state_digest: payload_sha256(state),
        }
    }

    /// A payload carrying an already-computed state digest.
    pub const fn with_state_digest(
        cell: &'static str,
        tick: u64,
        channel: Option<u32>,
        executor: &'static str,
        state_digest: Digest,
    ) -> Self {
        Self {
            cell,
            tick,
            channel,
            executor,
            state_digest,
        }
    }
}

impl Payload for OriginPayload {
    /// Canonical encoding: `ORGN1`, cell, tick, channel, executor,
    /// state digest.
    fn encode_vec(&self) -> Vec<u8> {
        let mut out = Vec::new();
        out.extend_from_slice(b"ORGN1");
        put_str(&mut out, self.cell);
        out.extend_from_slice(&self.tick.to_le_bytes());
        put_opt_u32(&mut out, self.channel);
        put_str(&mut out, self.executor);
        out.extend_from_slice(&self.state_digest);
        out
    }
}

/// t0+eps: the agent claims the act as its own, referencing the origin.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct OwnershipPayload {
    /// The origin receipt this ownership claims.
    pub origin: OriginRef,
}

impl Payload for OwnershipPayload {
    /// Canonical encoding: `OWNS1`, origin seq, origin digest.
    fn encode_vec(&self) -> Vec<u8> {
        let mut out = Vec::new();
        out.extend_from_slice(b"OWNS1");
        out.extend_from_slice(&self.origin.seq.to_le_bytes());
        out.extend_from_slice(&self.origin.digest);
        out
    }
}

/// t1: the post-hoc narrative reason. The `post_hoc` marker is explicit and
/// part of the digest-bound payload; the lateness of the narrative against
/// its origin is judged by `CognitionChain::query_lateness`, never assumed.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct JustificationPayload {
    /// The origin receipt this justification rationalizes, when linked.
    pub origin: Option<OriginRef>,
    /// The narrative reason (the story the agent tells about why it acted).
    pub narrative: &'static str,
    /// The explicit post-hoc marker: true only if the agent records that
    /// this story was constructed after the action.
    pub post_hoc: bool,
}

impl Payload for JustificationPayload {
    /// Canonical encoding: `JUST1`, origin optional, narrative, marker.
    fn encode_vec(&self) -> Vec<u8> {
        let mut out = Vec::new();
        out.extend_from_slice(b"JUST1");
        match self.origin {
            None => out.push(0),
            Some(r) => {
                out.push(1);
                out.extend_from_slice(&r.seq.to_le_bytes());
                out.extend_from_slice(&r.digest);
            }
        }
        put_str(&mut out, self.narrative);
        out.push(if self.post_hoc { 1 } else { 0 });
        out
    }
}

/// Projection-vs-model mismatch: the expected digest (what the projection
/// said) and the inferred digest (what the model inferred) must differ — a
/// surprise without a mismatch is not a surprise and is refused at push.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct SurprisePayload {
    /// The digest of the projected view (what it was expected to be).
    pub expected_digest: Digest,
    /// The digest of the inferred model's view (what it turned out to be).
    pub inferred_digest: Digest,
}

impl Payload for SurprisePayload {
    /// Canonical encoding: `SURP1`, expected digest, inferred digest.
    fn encode_vec(&self) -> Vec<u8> {
        let mut out = Vec::new();
        out.extend_from_slice(b"SURP1");
        out.extend_from_slice(&self.expected_digest);
        out.extend_from_slice(&self.inferred_digest);
        out
    }
}

fn put_str(out: &mut Vec<u8>, s: &str) {
    out.extend_from_slice(&(s.len() as u32).to_le_bytes());
    out.extend_from_slice(s.as_bytes());
}

fn put_opt_u32(out: &mut Vec<u8>, v: Option<u32>) {
    match v {
        None => out.push(0),
        Some(v) => {
            out.push(1);
            out.extend_from_slice(&v.to_le_bytes());
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn kind_labels_are_stable_and_order_is_fixed() {
        assert_eq!(CognitionKind::ALL[0], CognitionKind::Origin);
        assert_eq!(CognitionKind::ALL[1], CognitionKind::Ownership);
        assert_eq!(CognitionKind::ALL[2], CognitionKind::Justification);
        assert_eq!(CognitionKind::ALL[3], CognitionKind::Surprise);
        assert_eq!(CognitionKind::Origin.rank(), 0);
        assert_eq!(CognitionKind::Ownership.rank(), 1);
        assert_eq!(CognitionKind::Justification.rank(), 2);
        assert_eq!(CognitionKind::Surprise.rank(), 3);
        assert_eq!(CognitionKind::Origin.action_kind(), "origin");
        assert_eq!(CognitionKind::Ownership.action_kind(), "ownership");
        assert_eq!(CognitionKind::Justification.action_kind(), "justification");
        assert_eq!(CognitionKind::Surprise.action_kind(), "surprise");
        assert_eq!(CognitionKind::Origin.to_string(), "origin");
    }

    #[test]
    fn payload_encodings_are_deterministic_and_distinct() {
        let a = OriginPayload::new("motor-a", 42, Some(2), "reflex", b"state-0");
        let b = OriginPayload::new("motor-a", 42, Some(2), "reflex", b"state-0");
        let c = OriginPayload::new("motor-a", 42, Some(2), "reflex", b"state-1");
        assert_eq!(a.encode_vec(), b.encode_vec());
        assert_eq!(a.digest(), b.digest());
        assert_ne!(a.digest(), c.digest());

        let j = JustificationPayload {
            origin: Some(OriginRef {
                seq: 0,
                digest: payload_sha256(b"x"),
            }),
            narrative: "because",
            post_hoc: true,
        };
        let j2 = j;
        assert_eq!(j.encode_vec(), j2.encode_vec());
        assert_eq!(j.digest(), j2.digest());

        let s = SurprisePayload {
            expected_digest: payload_sha256(b"flat"),
            inferred_digest: payload_sha256(b"slippery"),
        };
        assert_eq!(s.encode_vec(), s.encode_vec());

        let o = OwnershipPayload {
            origin: OriginRef {
                seq: 3,
                digest: payload_sha256(b"y"),
            },
        };
        assert_eq!(o.encode_vec(), o.encode_vec());

        // every kind tag is distinct
        assert_ne!(a.encode_vec()[..5], j.encode_vec()[..5]);
    }

    #[test]
    fn origin_payload_with_precomputed_digest_matches_new() {
        let state = b"raw-state-bytes";
        let a = OriginPayload::new("c", 1, None, "e", state);
        let b = OriginPayload::with_state_digest("c", 1, None, "e", payload_sha256(state));
        assert_eq!(a, b);
    }
}
