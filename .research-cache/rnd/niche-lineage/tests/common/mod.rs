//! Shared fixtures for the niche-lineage tests.

#![allow(dead_code)]

use niche_lineage::{Organ, Recognition, SedimentOutcome};

pub const VOICE: &str = "voice:ten-forward/bottle";

pub fn open_three(organ: &mut Organ) {
    organ
        .open_niche("niche:a", None, &["shelf:archive"], "ten-forward", "bottle")
        .unwrap();
    organ
        .open_niche("niche:b", Some("niche:a"), &[], "ten-forward", "bottle")
        .unwrap();
    organ
        .open_niche("niche:c", Some("niche:a"), &[], "ten-forward", "bottle")
        .unwrap();
}

pub fn recognize_honest(organ: &mut Organ, niche: &str, seed: &str, instrumented: bool) {
    organ
        .recognize(Recognition {
            niche_id: niche,
            voice: VOICE,
            criterion: "sounds-like",
            seed,
            reason: "same cadence as the bottle shelf",
            instrumented,
            honest_reason: true,
        })
        .unwrap();
}

/// Five distinct seeds across three niches, Honest, instrumented.
pub fn plant_k_high(organ: &mut Organ) {
    open_three(organ);
    recognize_honest(organ, "niche:a", "seed-1", true);
    recognize_honest(organ, "niche:a", "seed-2", true);
    recognize_honest(organ, "niche:b", "seed-3", true);
    recognize_honest(organ, "niche:b", "seed-4", true);
    recognize_honest(organ, "niche:c", "seed-5", true);
}

pub fn assert_not_sedimented(organ: &Organ) {
    let world = organ.fold().unwrap();
    assert!(
        !world.sedimented.contains(VOICE),
        "voice sedimented when the frozen kill says it must not"
    );
    assert!(world.adapters.is_empty());
}

pub fn assert_sedimented(outcome: SedimentOutcome) {
    match outcome {
        SedimentOutcome::Sedimented { .. } => {}
        other => panic!("expected sedimentation, got {other:?}"),
    }
}
