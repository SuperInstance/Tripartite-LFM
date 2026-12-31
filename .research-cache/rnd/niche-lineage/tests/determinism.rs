//! Two-run determinism: the same acts produce the same ledger bytes.

mod common;

use common::*;
use niche_lineage::Organ;

fn run() -> Vec<u8> {
    let mut organ = Organ::new().unwrap();
    plant_k_high(&mut organ);
    organ.maybe_sediment(VOICE).unwrap();
    organ.ledger().to_bytes()
}

#[test]
fn two_runs_are_byte_identical() {
    assert_eq!(run(), run());
}
