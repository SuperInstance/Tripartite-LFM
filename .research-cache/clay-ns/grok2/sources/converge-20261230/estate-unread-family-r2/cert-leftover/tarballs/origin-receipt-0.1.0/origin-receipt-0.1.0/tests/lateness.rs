mod common;

use common::{chain_with_origin, seed_chain, ts};
use honest_core::{Refusal, Verdict};
use origin_receipt::{ConfabulationReason, JustificationPayload, LatenessVerdict};

#[test]
fn honest_post_hoc_justification_verifies_honest() {
    let (mut chain, origin) = chain_with_origin();
    let r = chain.origin_ref(origin).unwrap();
    let just = chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: Some(r),
                narrative: "the path was clear",
                post_hoc: true,
            },
            ts(7),
            None,
        )
        .unwrap();
    assert_eq!(chain.query_lateness(just), Some(LatenessVerdict::Honest));
    assert_eq!(
        chain.query_lateness(just).unwrap().to_verdict(),
        Verdict::Accept
    );
}

#[test]
fn unmarked_justification_is_confabulated_even_when_later() {
    let (mut chain, origin) = chain_with_origin();
    let r = chain.origin_ref(origin).unwrap();
    let just = chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: Some(r),
                narrative: "the path was clear",
                post_hoc: false,
            },
            ts(7),
            None,
        )
        .unwrap();
    assert_eq!(
        chain.query_lateness(just),
        Some(LatenessVerdict::Confabulated(
            ConfabulationReason::MissingPostHocMarker
        ))
    );
    assert_eq!(
        chain.query_lateness(just).unwrap().to_verdict(),
        Verdict::Refuse {
            why: Refusal::Inconsistent,
            cert: None
        }
    );
}

#[test]
fn unmarked_justification_far_later_is_still_confabulated() {
    // lateness alone does not save an unmarked story: the marker is the
    // honest record that the story was constructed after the act.
    let (mut chain, origin) = chain_with_origin();
    let r = chain.origin_ref(origin).unwrap();
    let just = chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: Some(r),
                narrative: "I had considered every option",
                post_hoc: false,
            },
            ts(5000),
            None,
        )
        .unwrap();
    assert_eq!(
        chain.query_lateness(just),
        Some(LatenessVerdict::Confabulated(
            ConfabulationReason::MissingPostHocMarker
        ))
    );
}

#[test]
fn justification_without_origin_is_no_origin() {
    let (mut chain, _origin) = chain_with_origin();
    let just = chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: None,
                narrative: "it just happened",
                post_hoc: true,
            },
            ts(7),
            None,
        )
        .unwrap();
    assert_eq!(chain.query_lateness(just), Some(LatenessVerdict::NoOrigin));
    assert_eq!(
        chain.query_lateness(just).unwrap().to_verdict(),
        Verdict::Refuse {
            why: Refusal::UncertifiedClaim,
            cert: None
        }
    );
}

#[test]
fn querying_non_justifications_returns_none() {
    let chain = seed_chain();
    assert_eq!(chain.query_lateness(0), None); // origin
    assert_eq!(chain.query_lateness(1), None); // ownership
    assert_eq!(chain.query_lateness(3), None); // surprise
    assert_eq!(chain.query_lateness(99), None); // unknown position
    assert_eq!(chain.query_lateness(2), Some(LatenessVerdict::Honest));
}
