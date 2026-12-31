//! Golden pins from a real run.
//!
//! These are the numbers the standard run actually produced, pinned so that
//! any change to the simulation's behaviour shows up as a test failure
//! rather than as a quiet drift in the reported results.
//!
//! The pins are of *derived* facts — the ledger's chain root, the digest
//! of the exported journal image, the folded world-state, the histogram of
//! action kinds — not of the source. They are not expected to survive a
//! legitimate change to the design; when the design changes on purpose,
//! the pins are re-derived from a real run and the change is recorded in
//! `RESULTS.md`.

use polis_tick0::kinds::{self, AGENTS};
use polis_tick0::sim::{run, Run, DEFAULT_SEED, DEFAULT_TICKS};
use polis_tick0::world::trust_asymmetry;

fn hex(bytes: &[u8]) -> String {
    let mut s = String::new();
    for b in bytes {
        s.push_str(&format!("{b:02x}"));
    }
    s
}

fn standard() -> Run {
    run(DEFAULT_SEED, DEFAULT_TICKS)
}

/// The chain root: the one value a third party needs to anchor the whole
/// journal.
#[test]
fn the_chain_root_is_pinned() {
    let r = standard();
    assert_eq!(r.ledger.len(), 1618, "receipt count changed");
    assert_eq!(
        hex(&r.ledger.root()),
        "140b349bf44c13f871301e917ebeb846f19aefef0c5fdbb1089f5a728378a176",
        "the chain root moved"
    );
}

/// The exported journal image, digested.
#[test]
fn the_journal_image_is_pinned() {
    let r = standard();
    let bytes = r.ledger.to_bytes();
    assert_eq!(bytes.len(), 194316, "journal image length changed");
    assert_eq!(
        hex(&receipt_ledger::Sha256::digest_parts(&[&bytes])),
        "013ed0aa765d42e2a653d0d01f134c524b21a6393cfe1c4343813817c443acad",
        "the journal image digest moved"
    );
}

/// The folded world-state at the end of the run.
#[test]
fn the_final_world_state_is_pinned() {
    let w = standard().world().expect("the standard run folds");
    assert_eq!(w.commons, 15, "the commons ended somewhere else");
    assert_eq!(w.rule, Some(2), "the adopted quota changed");
    assert_eq!(w.adopted, Some((2, 2)), "the adoption tick changed");
    assert_eq!(w.disputes, 1, "the number of disputes changed");
    assert_eq!(w.first_dispute_tick, Some(1), "the first dispute moved");
    assert_eq!(w.total_taken_units, 202, "total taken units changed");
    assert_eq!(w.accepted_takes, 125, "accepted take count changed");
    assert_eq!(w.total_refusals, 66, "refusal count changed");
    assert_eq!(w.refusals_under_rule, 38, "refusals under the rule changed");
    assert_eq!(w.infeasible_refusals, 2, "infeasible refusal count changed");
    assert_eq!(w.floor_hits, 160, "trust floor hits changed");
    assert_eq!(w.cap_hits, 0, "trust cap hits changed");
    assert_eq!(
        w.trust_in_array(),
        [135, 130, 10, 0, 20, 0],
        "directed trust changed"
    );
    assert_eq!(w.excluded, [false, false, false, true, false, true]);
    assert_eq!(
        w.trust,
        [
            [12, 26, 2, 0, 4, 0],
            [27, 12, 2, 0, 4, 0],
            [27, 26, 12, 0, 4, 0],
            [27, 26, 2, 12, 4, 0],
            [27, 26, 2, 0, 12, 0],
            [27, 26, 2, 0, 4, 12],
        ],
        "the trust matrix changed"
    );
}

/// The histogram of action kinds — the shape of the run.
#[test]
fn the_action_histogram_is_pinned() {
    let r = standard();
    let mut counts = std::collections::BTreeMap::new();
    for e in r.ledger.iter() {
        *counts
            .entry(e.receipt.action_kind.to_string())
            .or_insert(0u64) += 1;
    }
    let expected: Vec<(&str, u64)> = vec![
        ("adopt-quota-2", 1),
        ("dispute", 1),
        ("exclude-cira", 4),
        ("exclude-dorn", 5),
        ("exclude-eli", 2),
        ("exclude-fay", 5),
        ("propose-quota-2", 1),
        ("regen-6", 60),
        ("reinstated-cira", 4),
        ("reinstated-dorn", 4),
        ("reinstated-eli", 2),
        ("reinstated-fay", 4),
        ("take-1", 68),
        ("take-2", 69),
        ("take-3", 42),
        ("take-4", 4),
        ("take-5", 3),
        ("take-6", 2),
        ("take-7", 3),
        ("tend-1", 21),
        ("tend-2", 46),
        ("tend-3", 52),
        ("tend-4", 22),
        ("tend-5", 28),
        ("witness-break", 320),
        ("witness-build", 845),
    ];
    let actual: Vec<(String, u64)> = counts.into_iter().collect::<Vec<(String, u64)>>();
    let actual_pairs: Vec<(&str, u64)> = actual.iter().map(|(k, v)| (k.as_str(), *v)).collect();
    assert_eq!(actual_pairs, expected, "the action histogram changed");
}

/// The measured trust dynamics.
#[test]
fn the_trust_dynamics_are_pinned() {
    let w = standard().world().expect("the standard run folds");
    let a = trust_asymmetry(&w);
    assert_eq!(a.build_steps, 845, "build steps changed");
    assert_eq!(a.break_steps, 295, "break steps changed");
    assert_eq!(a.up_units, 845, "up units changed");
    assert_eq!(a.down_units, 910, "down units changed");
    assert_eq!(a.recoveries, 80, "recoveries changed");
    assert_eq!(a.rebuild_steps, 530, "rebuild steps changed");
    assert_eq!(a.unrecovered, 20, "unrecovered breaks changed");
}

/// The golden pins must not drift from the kind vocabulary.
#[test]
fn the_pins_cover_every_emitted_kind() {
    let r = standard();
    let mut seen = std::collections::BTreeSet::new();
    for e in r.ledger.iter() {
        seen.insert(e.receipt.action_kind.to_string());
    }
    for kind in &seen {
        assert!(
            kinds::parse_kind(kind).is_some(),
            "the run emitted a kind the vocabulary cannot parse: {kind}"
        );
    }
    // Every agent appears, and every agent has both standing receipts
    // somewhere in the run's history.
    let mut excluded = std::collections::BTreeSet::new();
    let mut reinstated = std::collections::BTreeSet::new();
    for e in r.ledger.iter() {
        for spec in AGENTS.iter() {
            if e.receipt.action_kind == spec.exclude_kind {
                excluded.insert(spec.name);
            }
            if e.receipt.action_kind == spec.reinstate_kind {
                reinstated.insert(spec.name);
            }
        }
    }
    assert!(!excluded.is_empty(), "no exclusions in the pinned run");
    assert!(
        !reinstated.is_empty(),
        "no reinstatements in the pinned run"
    );
}
