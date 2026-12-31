//! Robustness sweep (reported in `RESULTS.md` §6).
//!
//! The three predictions are pre-registered against **one** standard run
//! (§0 of `RESULTS.md`). One run is not a sweep, and this file does not
//! pretend otherwise: it reports how the three patterns behave across a
//! range of seeds so that the reader can see how much of the standard run
//! is seed-specific.
//!
//! The sweep does **not** re-open the pre-registration and does **not**
//! re-tune any threshold. It reports; the assertions are only that a run
//! folds cleanly at all.
//!
//! ```text
//! cargo test --test robustness -- --nocapture
//! ```

use polis_tick0::kinds::{self, AGENTS};
use polis_tick0::sim::{run, Run, DEFAULT_SEED, DEFAULT_TICKS};
use polis_tick0::world::{trust_asymmetry, World, REPAIR_GOAL};

/// The seeds swept: the standard seed, plus a spread around it.
const SEEDS: [u64; 8] = [
    DEFAULT_SEED,
    DEFAULT_SEED.wrapping_add(1),
    DEFAULT_SEED.wrapping_add(2),
    DEFAULT_SEED.wrapping_add(3),
    0,
    42,
    0xdead_beef_0000_0001,
    u64::MAX,
];

fn tick_of(r: &receipt_ledger::Receipt) -> u64 {
    r.timestamp_logical >> 16
}

fn named_party(kind: &str) -> Option<&'static str> {
    AGENTS
        .iter()
        .find(|s| kind == s.exclude_kind || kind == s.reinstate_kind)
        .map(|s| s.name)
}

/// Whether the run produced a dispute, a co-signed quota rule, an
/// exclusion, a reinstatement, and a redemption path whose repair work
/// banked the reparation goal.
struct Report {
    disputes: u64,
    rule: Option<u64>,
    exclusions: usize,
    reinstatements: usize,
    banked_redemptions: usize,
    break_over_build: Option<(u64, u64)>,
}

fn report(r: &Run) -> Report {
    let w = r.world().expect("the run folds");
    let recs = r.receipts();

    let disputes = recs.iter().filter(|x| x.action_kind == "dispute").count() as u64;

    let exclusions = recs
        .iter()
        .filter(|x| x.action_kind.starts_with("exclude-"))
        .count();
    let reinstatements = recs
        .iter()
        .filter(|x| x.action_kind.starts_with("reinstated-"))
        .count();

    // Redemption paths, extracted with the crate's own per-party
    // extractor (several parties can be excluded at once, so a single
    // shared slot would drop most of the repair work).
    let paths = polis_tick0::world::redemption_paths(&r.entries());
    let banked = paths
        .iter()
        .filter(|p| p.repair_receipts > 0 && p.repair_units >= REPAIR_GOAL)
        .count();

    let a = trust_asymmetry(&w);
    Report {
        disputes,
        rule: w.rule,
        exclusions,
        reinstatements,
        banked_redemptions: banked,
        break_over_build: if a.build_steps > 0 {
            Some((a.break_steps, a.build_steps))
        } else {
            None
        },
    }
}

#[test]
fn the_sweep_reports_how_the_patterns_behave_across_seeds() {
    println!("seed                  disp  rule  excl  rein  banked  break/build");
    for seed in SEEDS {
        let r = run(seed, DEFAULT_TICKS);
        let m = report(&r);
        let bb = match m.break_over_build {
            Some((b, u)) => format!("{b}/{u}"),
            None => "-".to_string(),
        };
        println!(
            "{:<20}  {:>4}  {:>4}  {:>4}  {:>4}  {:>6}  {}",
            format!("0x{seed:016x}"),
            m.disputes,
            m.rule.map(|q| q.to_string()).unwrap_or_else(|| "-".into()),
            m.exclusions,
            m.reinstatements,
            m.banked_redemptions,
            bb
        );
    }
}

#[test]
fn every_swept_seed_folds_cleanly() {
    for seed in SEEDS {
        let r = run(seed, DEFAULT_TICKS);
        let w: World = r.world().expect("every swept run folds");
        assert!(w.commons >= 0, "the commons went negative at seed {seed}");
    }
}

#[test]
fn a_redemption_path_is_constructible_at_the_standard_seed() {
    // The P3 constructibility check, repeated here as a fold-level check:
    // at the reinstatement receipt the party is no longer excluded.
    let r = run(DEFAULT_SEED, DEFAULT_TICKS);
    let recs = r.receipts();
    let idx = recs
        .iter()
        .position(|x| x.action_kind.starts_with("reinstated-"))
        .expect("a reinstatement in the standard run");
    let prefix: Vec<receipt_ledger::Entry> = r.entries()[..=idx].to_vec();
    let w = World::fold(polis_tick0::sim::GENESIS, &prefix).expect("the prefix folds");
    let agent = named_party(recs[idx].action_kind).expect("a named party");
    let i = kinds::agent_index(agent).expect("a known party");
    assert!(
        !w.excluded[i],
        "the party is still excluded at the reinstatement"
    );
    let _ = tick_of(&recs[idx]);
}
