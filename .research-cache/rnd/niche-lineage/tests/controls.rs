//! Frozen controls: Tap exclusion, cron, confabulation, budget, lineage,
//! view-from-nowhere bequest.

mod common;

use common::*;
use niche_lineage::{Organ, OrganError, Recognition, SedimentOutcome, Trigger};

#[test]
fn tap_favorites_never_enter_density() {
    let mut organ = Organ::new().unwrap();
    open_three(&mut organ);
    recognize_honest(&mut organ, "niche:a", "seed-1", false);
    recognize_honest(&mut organ, "niche:a", "seed-2", false);
    recognize_honest(&mut organ, "niche:b", "seed-3", false);
    recognize_honest(&mut organ, "niche:b", "seed-4", false);
    recognize_honest(&mut organ, "niche:c", "seed-5", false);

    let d = organ.fold().unwrap().density_of(VOICE);
    assert_eq!(d.distinct_seeds, 0);
    assert_eq!(d.recognition_trials, 0);
    assert_eq!(d.tap_excluded, 5);
    match organ.maybe_sediment(VOICE).unwrap() {
        SedimentOutcome::BelowThreshold { .. } => {}
        other => panic!("Tap control fired: {other:?}"),
    }
    assert_not_sedimented(&organ);
}

#[test]
fn clock_ticks_do_not_sediment() {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);
    assert!(organ.fold().unwrap().density_of(VOICE).crossed());

    for _ in 0..100 {
        organ.advance_tick().unwrap();
    }
    assert_eq!(organ.tick(), 100);
    assert_not_sedimented(&organ);

    // Density trigger still works after the clock ran.
    assert_sedimented(organ.maybe_sediment(VOICE).unwrap());
}

#[test]
fn cron_proposal_breaches_even_when_density_crossed() {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);
    let err = organ
        .maybe_sediment_with(VOICE, Trigger::Cron)
        .expect_err("cron must be refused");
    match err {
        OrganError::SedimentRefused { reason, .. } => {
            assert!(reason.contains("cron"), "{reason}");
        }
        other => panic!("expected SedimentRefused, got {other:?}"),
    }
    assert_not_sedimented(&organ);
}

#[test]
fn confabulated_reasons_do_not_count() {
    let mut organ = Organ::new().unwrap();
    open_three(&mut organ);
    for (niche, seed) in [
        ("niche:a", "seed-1"),
        ("niche:a", "seed-2"),
        ("niche:b", "seed-3"),
        ("niche:b", "seed-4"),
        ("niche:c", "seed-5"),
    ] {
        organ
            .recognize(Recognition {
                niche_id: niche,
                voice: VOICE,
                criterion: "sounds-like",
                seed,
                reason: "I planned this recognition",
                instrumented: true,
                honest_reason: false,
            })
            .unwrap();
    }
    let d = organ.fold().unwrap().density_of(VOICE);
    assert_eq!(d.distinct_seeds, 0);
    assert_eq!(d.recognition_trials, 5);
    assert_eq!(d.dishonest_excluded, 5);
    match organ.maybe_sediment(VOICE).unwrap() {
        SedimentOutcome::BelowThreshold { .. } => {}
        other => panic!("confab control fired: {other:?}"),
    }
    assert_not_sedimented(&organ);
}

#[test]
fn over_budget_refuses_and_draws_nothing() {
    let mut organ = Organ::with_worker_allowance(50).unwrap();
    plant_k_high(&mut organ);
    let before = organ.meter().total_drawn();
    let err = organ.maybe_sediment(VOICE).expect_err("budget must refuse");
    match err {
        OrganError::SedimentRefused { reason, .. } => {
            assert!(reason.contains("budget-meter"), "{reason}");
        }
        other => panic!("expected budget refusal, got {other:?}"),
    }
    assert_eq!(organ.meter().total_drawn(), before);
    assert_not_sedimented(&organ);
}

#[test]
fn lineage_pointers_queryable_in_one_fold() {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);
    let outcome = organ.maybe_sediment(VOICE).unwrap();
    let adapter_id = match outcome {
        SedimentOutcome::Sedimented { adapter_id, .. } => adapter_id,
        other => panic!("{other:?}"),
    };

    let world = organ.fold().unwrap();
    let adapter = world.adapters.get(&adapter_id).unwrap();
    assert_eq!(adapter.parent, "niche:a");
    assert_eq!(
        world.niches.get("niche:b").unwrap().parent_niche.as_deref(),
        Some("niche:a")
    );
    let codex = world.codex.values().next().unwrap();
    assert_eq!(codex.parent_address, VOICE);

    let chain = world.citation_chain(&adapter_id).unwrap();
    assert_eq!(chain.adapter_parent, "niche:a");
    assert_eq!(chain.codex_parent_address.as_deref(), Some(VOICE));
    assert!(chain.shelves.iter().any(|s| s == "shelf:archive"));
}

#[test]
fn view_from_nowhere_bequest_is_refused() {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);
    organ.maybe_sediment(VOICE).unwrap();

    let err = organ
        .bequeath(VOICE, "shelf:archive", "", "")
        .expect_err("view from nowhere must refuse");
    match err {
        OrganError::Relay(reason) => {
            assert!(reason.contains("ViewFromNowhere"), "{reason}");
        }
        other => panic!("expected Relay refusal, got {other:?}"),
    }

    organ
        .bequeath(VOICE, "shelf:archive", "niche-governor", "carver")
        .unwrap();
}

#[test]
fn ledger_verifies_against_anchor() {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);
    organ.maybe_sediment(VOICE).unwrap();
    let anchor = organ.ledger().anchor();
    assert!(organ.ledger().verify(Some(&anchor)).is_ok());
}
