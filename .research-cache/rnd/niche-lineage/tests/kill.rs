//! Pre-registered kill: 1 seed must NOT sediment; 5 distinct seeds in 3
//! niches MUST. Thresholds frozen in PRE-REGISTRATION.md.

mod common;

use common::*;
use niche_lineage::{Organ, SedimentOutcome, NICHES_MIN, SEEDS_MIN};

#[test]
fn frozen_threshold_is_five_seeds_and_three_niches() {
    assert_eq!(SEEDS_MIN, 5);
    assert_eq!(NICHES_MIN, 3);
}

#[test]
fn k_low_one_seed_must_not_sediment() {
    let mut organ = Organ::new().unwrap();
    open_three(&mut organ);
    recognize_honest(&mut organ, "niche:a", "seed-1", true);
    recognize_honest(&mut organ, "niche:b", "seed-1", true);
    recognize_honest(&mut organ, "niche:c", "seed-1", true);

    let world = organ.fold().unwrap();
    let d = world.density_of(VOICE);
    assert_eq!(d.distinct_seeds, 1);
    assert_eq!(d.recognition_trials, 3);
    assert!(!d.crossed());

    match organ.maybe_sediment(VOICE).unwrap() {
        SedimentOutcome::BelowThreshold { density } => {
            assert_eq!(density.distinct_seeds, 1);
        }
        other => panic!("K-LOW fired: {other:?}"),
    }
    assert_not_sedimented(&organ);
}

#[test]
fn k_high_five_seeds_three_niches_must_sediment() {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);

    let world = organ.fold().unwrap();
    let d = world.density_of(VOICE);
    assert_eq!(d.distinct_seeds, 5);
    assert_eq!(d.distinct_niches, 3);
    assert_eq!(d.recognition_trials, 5);
    assert_eq!(d.tap_excluded, 0);
    assert!(d.crossed());

    let outcome = organ.maybe_sediment(VOICE).unwrap();
    assert_sedimented(outcome);
    let world = organ.fold().unwrap();
    assert!(world.sedimented.contains(VOICE));
    assert_eq!(world.adapters.len(), 1);
}

#[test]
fn same_seed_five_times_is_still_one_seed() {
    let mut organ = Organ::new().unwrap();
    open_three(&mut organ);
    recognize_honest(&mut organ, "niche:a", "seed-1", true);
    recognize_honest(&mut organ, "niche:a", "seed-1", true);
    recognize_honest(&mut organ, "niche:b", "seed-1", true);
    recognize_honest(&mut organ, "niche:b", "seed-1", true);
    recognize_honest(&mut organ, "niche:c", "seed-1", true);

    let d = organ.fold().unwrap().density_of(VOICE);
    assert_eq!(d.distinct_seeds, 1);
    assert_eq!(d.recognition_trials, 5);
    match organ.maybe_sediment(VOICE).unwrap() {
        SedimentOutcome::BelowThreshold { .. } => {}
        other => panic!("same-seed control fired: {other:?}"),
    }
    assert_not_sedimented(&organ);
}
