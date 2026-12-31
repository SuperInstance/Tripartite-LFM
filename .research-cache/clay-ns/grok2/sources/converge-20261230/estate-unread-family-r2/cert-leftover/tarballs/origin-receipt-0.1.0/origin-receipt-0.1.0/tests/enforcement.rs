mod common;

use common::{chain_with_origin, ts, ts_before};
use origin_receipt::{
    ChainError, CognitionChain, CognitionKind, JustificationPayload, OriginPayload, OriginRef,
    OwnershipPayload,
};
use receipt_ledger::payload_sha256;

#[test]
fn ownership_requires_an_existing_origin() {
    let (mut chain, _origin) = chain_with_origin();
    let err = chain
        .push_ownership(
            "scout",
            OwnershipPayload {
                origin: OriginRef {
                    seq: 99,
                    digest: payload_sha256(b"whatever"),
                },
            },
            ts(1),
            None,
        )
        .unwrap_err();
    assert_eq!(err, ChainError::UnknownOriginRef { seq: 99 });
    assert_eq!(chain.len(), 1); // only the origin exists
}

#[test]
fn origin_ref_must_point_at_an_origin() {
    let (mut chain, origin) = chain_with_origin();
    let r = chain.origin_ref(origin).unwrap();
    let own = chain
        .push_ownership("scout", OwnershipPayload { origin: r }, ts(1), None)
        .unwrap();
    // now point a new ownership at the ownership record itself
    let bad = OriginRef {
        seq: own,
        digest: chain.get(own).unwrap().receipt.payload_digest,
    };
    let err = chain
        .push_ownership("scout", OwnershipPayload { origin: bad }, ts(2), None)
        .unwrap_err();
    assert_eq!(
        err,
        ChainError::OriginRefNotOrigin {
            seq: 1,
            found: CognitionKind::Ownership
        }
    );
}

#[test]
fn origin_ref_digest_must_match() {
    let (mut chain, origin) = chain_with_origin();
    let err = chain
        .push_ownership(
            "scout",
            OwnershipPayload {
                origin: OriginRef {
                    seq: origin,
                    digest: payload_sha256(b"wrong-digest"),
                },
            },
            ts(1),
            None,
        )
        .unwrap_err();
    assert_eq!(err, ChainError::OriginRefMismatch { seq: 0 });
}

#[test]
fn ownership_cannot_predate_its_origin() {
    let (mut chain, origin) = chain_with_origin();
    let r = chain.origin_ref(origin).unwrap();
    let err = chain
        .push_ownership("scout", OwnershipPayload { origin: r }, ts_before(), None)
        .unwrap_err();
    assert_eq!(err, ChainError::OwnershipBeforeOrigin);
}

#[test]
fn empty_actor_is_refused() {
    let mut chain = CognitionChain::new();
    let err = chain
        .push_origin("", OriginPayload::new("c", 1, None, "e", b"s"), ts(0), None)
        .unwrap_err();
    assert_eq!(err, ChainError::EmptyActor);
    assert!(chain.is_empty());
}

#[test]
fn justification_cannot_reference_an_unknown_origin() {
    let (mut chain, _origin) = chain_with_origin();
    let err = chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: Some(OriginRef {
                    seq: 42,
                    digest: payload_sha256(b"x"),
                }),
                narrative: "grounded in nothing",
                post_hoc: true,
            },
            ts(1),
            None,
        )
        .unwrap_err();
    assert_eq!(err, ChainError::UnknownOriginRef { seq: 42 });
}
