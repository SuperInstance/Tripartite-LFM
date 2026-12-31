mod common;

use common::ts;
use origin_receipt::{
    ChainError, CognitionChain, CognitionKind, CognitionPayload, SurprisePayload,
};
use receipt_ledger::payload_sha256;

#[test]
fn surprise_fires_on_mismatch() {
    let mut chain = CognitionChain::new();
    let seq = chain
        .push_surprise(
            "scout",
            SurprisePayload {
                expected_digest: payload_sha256(b"flat"),
                inferred_digest: payload_sha256(b"slippery"),
            },
            ts(0),
            None,
        )
        .unwrap();
    let rec = chain.get(seq).unwrap();
    assert_eq!(rec.kind, CognitionKind::Surprise);
    match rec.payload {
        CognitionPayload::Surprise(p) => {
            assert_ne!(p.expected_digest, p.inferred_digest);
        }
        _ => panic!("expected a surprise payload"),
    }
    assert_eq!(chain.len(), 1);
}

#[test]
fn surprise_without_mismatch_is_refused() {
    let mut chain = CognitionChain::new();
    let d = payload_sha256(b"same");
    let err = chain
        .push_surprise(
            "scout",
            SurprisePayload {
                expected_digest: d,
                inferred_digest: d,
            },
            ts(0),
            None,
        )
        .unwrap_err();
    assert_eq!(err, ChainError::SurpriseWithoutMismatch);
    assert!(chain.is_empty()); // nothing was written
}
