//! THE KILL: a pre-rational (confabulated) justification must NEVER verify
//! Honest — not with the marker set, not with a valid origin reference, not
//! in any combination. The failure mode named here is the one every
//! confabulating agent produces: a story stamped at or before the act it
//! explains.

mod common;

use common::{chain_with_origin, seed_chain, ts, ts_before};
use honest_core::Verdict;
use origin_receipt::{
    CognitionChain, ConfabulationReason, InvariantFault, JustificationPayload, LatenessVerdict,
    OriginPayload,
};

/// Push one justification onto a fresh chain whose origin sits at ts(0),
/// and return the chain and the justification's seq.
fn forged(jts: u64, with_origin: bool, post_hoc: bool) -> (CognitionChain, u64) {
    let (mut chain, origin) = chain_with_origin();
    let r = chain.origin_ref(origin).unwrap();
    let just = chain
        .push_justification(
            "scout",
            JustificationPayload {
                origin: if with_origin { Some(r) } else { None },
                narrative: "I planned this three steps ahead",
                post_hoc,
            },
            jts,
            None,
        )
        .unwrap();
    (chain, just)
}

#[test]
fn kill_matrix_confabulated_never_honest() {
    // (label, justification ts, links origin, post-hoc marker, expected)
    let cases: [(&str, u64, bool, bool, LatenessVerdict); 9] = [
        (
            "earlier than origin, marked",
            ts_before(),
            true,
            true,
            LatenessVerdict::Confabulated(ConfabulationReason::PreRationalTimestamp),
        ),
        (
            "earlier than origin, unmarked",
            ts_before(),
            true,
            false,
            LatenessVerdict::Confabulated(ConfabulationReason::PreRationalTimestamp),
        ),
        (
            "equal to origin, marked",
            ts(0),
            true,
            true,
            LatenessVerdict::Confabulated(ConfabulationReason::PreRationalTimestamp),
        ),
        (
            "equal to origin, unmarked",
            ts(0),
            true,
            false,
            LatenessVerdict::Confabulated(ConfabulationReason::PreRationalTimestamp),
        ),
        ("later, marked", ts(5), true, true, LatenessVerdict::Honest),
        (
            "later, unmarked",
            ts(5),
            true,
            false,
            LatenessVerdict::Confabulated(ConfabulationReason::MissingPostHocMarker),
        ),
        (
            "no origin, marked",
            ts(5),
            false,
            true,
            LatenessVerdict::NoOrigin,
        ),
        (
            "no origin, unmarked",
            ts(5),
            false,
            false,
            LatenessVerdict::NoOrigin,
        ),
        (
            "earlier, no origin",
            ts_before(),
            false,
            true,
            LatenessVerdict::NoOrigin,
        ),
    ];
    for (label, jts, with_origin, post_hoc, expected) in cases {
        let (chain, just) = forged(jts, with_origin, post_hoc);
        let v = chain.query_lateness(just);
        assert_eq!(v, Some(expected), "case: {label}");
        // the kill, restated per case: nothing confabulated maps to Accept
        if matches!(expected, LatenessVerdict::Confabulated(_)) {
            assert_ne!(v.unwrap().to_verdict(), Verdict::Accept, "case: {label}");
        }
    }
}

#[test]
fn the_marker_alone_does_not_save_a_forgery() {
    // the heart: a fully post-hoc-marked justification stamped AT the origin
    // — the exact shape of pre-rational confabulation — verifies
    // Confabulated, never Honest.
    let (chain, just) = forged(ts(0), true, true);
    assert_eq!(
        chain.query_lateness(just),
        Some(LatenessVerdict::Confabulated(
            ConfabulationReason::PreRationalTimestamp
        ))
    );
    assert_ne!(
        chain.query_lateness(just).unwrap().to_verdict(),
        Verdict::Accept
    );
}

#[test]
fn forgery_is_stored_but_never_laundered() {
    // evidence is never destroyed: the forged record is in the chain, the
    // hash chain verifies intact, but the oracle names it Confabulated and
    // certification refuses it.
    let (chain, just) = forged(ts(0), true, true);
    assert_eq!(chain.len(), 2);
    let anchor = chain.anchor();
    assert!(chain.verify(Some(&anchor)).is_ok()); // the log is intact
    assert_eq!(
        chain.query_lateness(just),
        Some(LatenessVerdict::Confabulated(
            ConfabulationReason::PreRationalTimestamp
        ))
    );
    assert_eq!(
        chain.verify_invariants(),
        Err(InvariantFault::PreRationalTimestamp {
            seq: 1,
            origin_seq: 0
        })
    );
    // and the rendering names it too — no second, kinder opinion exists
    assert!(chain.to_text().contains("LATENESS-CONFABULATED"));
}

#[test]
fn backdated_write_is_detected_as_non_monotonic() {
    // the confabulator's other tool: a record stamped earlier than its
    // predecessor. A single-writer chain is non-decreasing; this names it.
    let (mut chain, origin) = chain_with_origin();
    let _ = origin;
    chain
        .push_origin(
            "scout",
            OriginPayload::new("motor-b", 43, None, "reflex", b"state-b"),
            ts_before(),
            None,
        )
        .unwrap(); // second origin, backdated below the first
    assert_eq!(
        chain.verify_invariants(),
        Err(InvariantFault::NonMonotonicTimestamp {
            seq: 1,
            prev: ts(0),
            ts: ts_before(),
        })
    );
}

#[test]
fn honest_chain_certifies_and_confabulation_blocks_certification() {
    // the honest seed chain certifies...
    let chain = seed_chain();
    assert_eq!(chain.verify_invariants(), Ok(()));
    // ...and each confabulation shape blocks it, with the named fault:
    let (c1, _j1) = forged(ts(0), true, true);
    assert_eq!(
        c1.verify_invariants(),
        Err(InvariantFault::PreRationalTimestamp {
            seq: 1,
            origin_seq: 0
        })
    );
    let (c2, _j2) = forged(ts(5), true, false);
    assert_eq!(
        c2.verify_invariants(),
        Err(InvariantFault::MissingPostHocMarker {
            seq: 1,
            origin_seq: 0
        })
    );
    // a NoOrigin justification is not an ordering fault — it is judged by
    // the oracle instead:
    let (c3, j3) = forged(ts(5), false, true);
    assert_eq!(c3.verify_invariants(), Ok(()));
    assert_eq!(c3.query_lateness(j3), Some(LatenessVerdict::NoOrigin));
}
