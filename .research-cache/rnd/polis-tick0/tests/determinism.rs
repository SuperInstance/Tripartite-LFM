//! Determinism (C3): two runs of the same seed are byte-identical.
//!
//! This is the property the whole crate rests on. If it fails, the
//! reported numbers mean nothing: a run that varies run to run cannot
//! support a claim about what the rules produce.

use polis_tick0::sim::{run, run_with_rates, DEFAULT_SEED, DEFAULT_TICKS};
use polis_tick0::world::{Rates, World};

fn hex(bytes: &[u8]) -> String {
    let mut s = String::new();
    for b in bytes {
        s.push_str(&format!("{b:02x}"));
    }
    s
}

#[test]
fn c3_two_runs_of_the_same_seed_are_byte_identical() {
    let a = run(DEFAULT_SEED, DEFAULT_TICKS);
    let b = run(DEFAULT_SEED, DEFAULT_TICKS);
    assert_eq!(
        a.ledger.to_bytes(),
        b.ledger.to_bytes(),
        "two runs of the same seed produced different journals"
    );
    assert_eq!(
        hex(&a.ledger.root()),
        hex(&b.ledger.root()),
        "two runs of the same seed produced different chain roots"
    );
    assert_eq!(a.world().unwrap(), b.world().unwrap());
}

#[test]
fn c3_determinism_holds_across_many_seeds_and_lengths() {
    for seed in [0u64, 1, 2, 7, 42, 999, 0x7010_0000_0000_0001, u64::MAX] {
        for ticks in [0u64, 1, 3, 17, 60] {
            let a = run(seed, ticks);
            let b = run(seed, ticks);
            assert_eq!(
                a.ledger.to_bytes(),
                b.ledger.to_bytes(),
                "seed {seed} ticks {ticks} was not deterministic"
            );
        }
    }
}

#[test]
fn c3_determinism_holds_at_other_trust_rates() {
    for rates in [
        Rates {
            build: 1,
            break_rate: 4,
        },
        Rates {
            build: 3,
            break_rate: 3,
        },
        Rates {
            build: 9,
            break_rate: 1,
        },
    ] {
        let a = run_with_rates(DEFAULT_SEED, DEFAULT_TICKS, rates);
        let b = run_with_rates(DEFAULT_SEED, DEFAULT_TICKS, rates);
        assert_eq!(a.ledger.to_bytes(), b.ledger.to_bytes());
    }
}

#[test]
fn c3_a_different_seed_produces_a_different_journal() {
    // The determinism check above would be vacuous if every seed produced
    // the same journal. The seed must actually matter.
    let a = run(DEFAULT_SEED, DEFAULT_TICKS);
    let b = run(DEFAULT_SEED.wrapping_add(1), DEFAULT_TICKS);
    assert_ne!(
        a.ledger.to_bytes(),
        b.ledger.to_bytes(),
        "two different seeds produced the same journal, so the seed does not \
         drive the run"
    );
}

#[test]
fn c3_the_fold_of_a_journal_is_stable_under_repetition() {
    // The world-state is a pure fold: folding the same journal any number
    // of times gives the same answer, and folding it after a round-trip
    // through the exported image gives the same answer too.
    let r = run(DEFAULT_SEED, DEFAULT_TICKS);
    let once = r.world().expect("the standard run folds");
    for _ in 0..5 {
        assert_eq!(r.world().expect("the standard run folds"), once);
    }
    let entries = r.entries();
    assert_eq!(
        World::fold(polis_tick0::sim::GENESIS, &entries).expect("folds"),
        once
    );
}

#[test]
fn c3_the_run_is_independent_of_the_wall_clock() {
    // No clock, no time-of-day, no environment: the run reads only the
    // seed and the rules. Run it with a different environment and the
    // journal must be identical.
    let a = run(DEFAULT_SEED, DEFAULT_TICKS);
    let previous = std::env::var("TZ").ok();
    std::env::set_var("TZ", "Pacific/Kiritimati");
    let b = run(DEFAULT_SEED, DEFAULT_TICKS);
    match previous {
        Some(v) => std::env::set_var("TZ", v),
        None => std::env::remove_var("TZ"),
    }
    assert_eq!(
        a.ledger.to_bytes(),
        b.ledger.to_bytes(),
        "the run changed when the environment changed"
    );
}
