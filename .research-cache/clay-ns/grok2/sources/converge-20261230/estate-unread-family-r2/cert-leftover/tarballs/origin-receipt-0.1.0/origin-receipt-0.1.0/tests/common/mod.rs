#![allow(dead_code)]
//! Shared seed fixtures for the integration tests.

use honest_core::WhereMeasured;
use origin_receipt::{
    CognitionChain, JustificationPayload, OriginPayload, OwnershipPayload, SurprisePayload,
};
use receipt_ledger::{payload_sha256, Hlc};

/// Fixed physical time for the seed run: 1700000000000 ms.
pub fn ts(logical: u16) -> u64 {
    Hlc::new(1_700_000_000_000, logical).unwrap().0
}

/// A logical time strictly BEFORE the seed's: the confabulator's backdated
/// stamp (physical ms one earlier, counter maxed — still below every seed
/// word).
pub fn ts_before() -> u64 {
    Hlc::new(1_699_999_999_999, 65_535).unwrap().0
}

/// A fresh chain holding one origin at ts(0); returns the chain and the
/// origin's seq.
pub fn chain_with_origin() -> (CognitionChain, u64) {
    let mut chain = CognitionChain::new();
    let origin = chain
        .push_origin(
            "scout",
            OriginPayload::new("motor-a", 42, None, "reflex", b"raw-state"),
            ts(0),
            None,
        )
        .unwrap();
    (chain, origin)
}

/// The seed chain: origin, ownership, honest post-hoc justification,
/// surprise — four records, non-decreasing logical time.
pub fn seed_chain() -> CognitionChain {
    let (mut chain, origin) = chain_with_origin();
    let origin_ref = chain.origin_ref(origin).unwrap();
    chain
        .push_ownership(
            "scout",
            OwnershipPayload { origin: origin_ref },
            ts(1),
            None,
        )
        .unwrap();
    chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: Some(origin_ref),
                narrative: "moved because the projected path was clear",
                post_hoc: true,
            },
            ts(2),
            None,
        )
        .unwrap();
    chain
        .push_surprise(
            "scout",
            SurprisePayload {
                expected_digest: payload_sha256(b"flat"),
                inferred_digest: payload_sha256(b"slippery"),
            },
            ts(3),
            Some(WhereMeasured::frame_only(3)),
        )
        .unwrap();
    chain
}
