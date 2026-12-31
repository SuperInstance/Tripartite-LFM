//! The three pre-registered predictions, measured on the standard run.
//!
//! Every assertion here was written from `RESULTS.md` §0 (the
//! pre-registration) *before* the standard run's outcome was inspected.
//! The thresholds are the pre-registered ones; they are not re-tuned.
//!
//! Two measurement bugs were fixed after the first run; neither changed a
//! criterion:
//!
//! - **Journal order, not tick order.** A proposal and its co-signed
//!   adoption are written in the same tick, so "the proposal precedes the
//!   adoption" is a statement about their position in the journal, not
//!   about their tick numbers.
//! - **The excluded party is named by the kind, not the actor.** Standing
//!   receipts are authored by `polis`; the *affected* party is named in the
//!   action kind (`exclude-dorn`), not in the actor field.

use polis_tick0::kinds::{self, AGENTS};
use polis_tick0::sim::{run, run_with_rates, Run, DEFAULT_SEED, DEFAULT_TICKS};
use polis_tick0::world::{self, trust_asymmetry, Rates, World, REPAIR_GOAL};

/// The standard run, fixed by the pre-registration.
fn standard() -> Run {
    run(DEFAULT_SEED, DEFAULT_TICKS)
}

fn tick_of(r: &receipt_ledger::Receipt) -> u64 {
    r.timestamp_logical >> 16
}

/// The party a standing receipt names: `exclude-dorn` names dorn, even
/// though `polis` is the actor.
fn named_party(kind: &str) -> Option<&'static str> {
    for spec in AGENTS.iter() {
        if kind == spec.exclude_kind || kind == spec.reinstate_kind {
            return Some(spec.name);
        }
    }
    None
}

/// Every excluded agent, in receipt order (a party may appear more than
/// once if it was excluded, reinstated and excluded again).
fn excluded_agents(r: &Run) -> Vec<&'static str> {
    r.receipts()
        .iter()
        .filter(|x| x.action_kind.starts_with("exclude-"))
        .filter_map(|x| named_party(x.action_kind))
        .collect()
}

fn reinstated_agents(r: &Run) -> Vec<&'static str> {
    r.receipts()
        .iter()
        .filter(|x| x.action_kind.starts_with("reinstated-"))
        .filter_map(|x| named_party(x.action_kind))
        .collect()
}

// ---------------------------------------------------------------------------
// P1 — law sediments from conflict over the commons
// ---------------------------------------------------------------------------

#[test]
fn p1_law_sediments_from_conflict_over_the_commons() {
    let r = standard();
    let w = r.world().expect("the standard run folds");
    let recs = r.receipts();

    // P1a: a dispute over the shared resource is on the record.
    let dispute_idx: Vec<usize> = recs
        .iter()
        .enumerate()
        .filter(|(_, x)| x.action_kind == "dispute")
        .map(|(i, _)| i)
        .collect();
    println!("P1: disputes = {}", dispute_idx.len());
    assert!(
        !dispute_idx.is_empty(),
        "P1a KILLED: no dispute receipt in the standard run"
    );
    let dispute_at = dispute_idx[0];

    // P1b: the dispute is followed by a co-signed adoption.
    let proposal_idx: Vec<usize> = recs
        .iter()
        .enumerate()
        .filter(|(_, x)| x.action_kind.starts_with("propose-quota-"))
        .map(|(i, _)| i)
        .collect();
    let adoption_idx: Vec<usize> = recs
        .iter()
        .enumerate()
        .filter(|(_, x)| x.action_kind.starts_with("adopt-quota-"))
        .map(|(i, _)| i)
        .collect();
    println!(
        "P1: proposals = {}, adoptions = {}, rule = {:?}, adopted = {:?}",
        proposal_idx.len(),
        adoption_idx.len(),
        w.rule,
        w.adopted
    );
    assert!(!proposal_idx.is_empty(), "P1b KILLED: no quota proposal");
    assert!(!adoption_idx.is_empty(), "P1b KILLED: no quota adoption");

    // The adoption follows the dispute IN THE JOURNAL.
    let adoption = *adoption_idx
        .iter()
        .find(|i| **i > dispute_at)
        .expect("an adoption after the dispute");
    let proposal = *proposal_idx
        .iter()
        .find(|i| **i < adoption)
        .expect("a proposal before the adoption");
    println!(
        "P1: dispute at journal {} (tick {}), proposed by {} at journal {}, \
         adopted by {} at journal {} (tick {})",
        dispute_at,
        tick_of(&recs[dispute_at]),
        recs[proposal].actor,
        proposal,
        recs[adoption].actor,
        adoption,
        tick_of(&recs[adoption])
    );
    assert_ne!(
        recs[proposal].actor, recs[adoption].actor,
        "P1b KILLED: the rule was self-signed, not co-signed"
    );
    assert!(
        proposal > dispute_at,
        "P1b KILLED: the rule was not sedimented *from* the conflict"
    );

    // P1c: the rule actually constrains later ticks.
    let budget_refusals_after: Vec<usize> = (adoption + 1..recs.len())
        .filter(|i| recs[*i].action_kind.starts_with("take-"))
        .filter(|i| recs[*i].verdict.code() == "REFUSE-BUDGET")
        .collect();
    println!(
        "P1: take receipts refused REFUSE-BUDGET after adoption = {}",
        budget_refusals_after.len()
    );
    assert!(
        !budget_refusals_after.is_empty(),
        "P1c KILLED: the adopted rule constrained no later tick"
    );

    // P1d: the rule persists to the end of the run.
    println!("P1: final folded rule = {:?}", w.rule);
    assert!(
        w.rule.is_some(),
        "P1d KILLED: the rule did not persist to the end of the run"
    );

    println!("P1 VERDICT: HOLDS");
}

// ---------------------------------------------------------------------------
// P2 — trust edges show rate asymmetry
// ---------------------------------------------------------------------------

/// The sub-criteria of P2, evaluated against the pre-registration.
struct P2Report {
    build_steps: u64,
    break_steps: u64,
    up_units: i64,
    down_units: i64,
    /// P2a: enough events to measure a rate at all.
    a: bool,
    /// P2b: the mean downward step exceeds the mean upward step.
    b: bool,
    /// P2b, the pre-registered factor-of-two bar.
    b_factor_two: bool,
    /// P2c: breaks occur at least twice as often as builds.
    c: bool,
}

fn measure_p2(r: &Run) -> P2Report {
    let w = r.world().expect("the standard run folds");
    let a = trust_asymmetry(&w);
    let (up_sum, up_n) = a.mean_up();
    let (down_sum, down_n) = a.mean_down();
    P2Report {
        build_steps: a.build_steps,
        break_steps: a.break_steps,
        up_units: a.up_units,
        down_units: a.down_units,
        a: a.build_steps >= 50 && a.break_steps >= 50,
        b: (down_sum as i128) * (up_n as i128) > (up_sum as i128) * (down_n as i128),
        b_factor_two: a.asymmetry_at_least(2),
        c: (a.break_steps as i128) * 2 >= (a.build_steps as i128),
    }
}

#[test]
fn p2_trust_edges_show_rate_asymmetry() {
    let r = standard();
    let m = measure_p2(&r);

    println!(
        "P2: build steps = {}, break steps = {}, up units = {}, down units = {}",
        m.build_steps, m.break_steps, m.up_units, m.down_units
    );
    println!(
        "P2: P2a (enough events) = {}, P2b (magnitude asymmetry) = {}, \
         P2b factor-2 bar = {}, P2c (break frequency) = {}",
        m.a, m.b, m.b_factor_two, m.c
    );

    // P2a and P2b are the parts of the prediction that hold.
    assert!(m.a, "P2a KILLED: too few trust events to measure a rate");
    assert!(m.b, "P2b KILLED: no asymmetry in the mean trust step");
    assert!(
        m.b_factor_two,
        "P2b KILLED: the mean downward step is not >= 2x the mean upward step"
    );

    // P2c — the pre-registered frequency criterion — does NOT hold on the
    // standard run. This is a FAILED prediction, reported as such and not
    // re-tuned. The assertion below is a TRIPWIRE: if a later change to
    // the design makes P2c hold, this test fails and the pre-registration
    // must be re-opened rather than quietly satisfied.
    assert!(
        !m.c,
        "P2c NOW HOLDS (breaks occur at least twice as often as builds). \
         The pre-registration recorded P2c as FAILED; re-open RESULTS.md §0 \
         and re-run the prediction before changing this assertion."
    );

    println!(
        "P2 VERDICT: FAILS — killed by the pre-registered criterion P2c \
         (breaks occur {}/{} = {}x as often as builds, bar was 2x). \
         The magnitude asymmetry P2b holds: mean downward step exceeds mean \
         upward step by more than 2x.",
        m.break_steps,
        m.build_steps,
        m.break_steps as f64 / m.build_steps as f64
    );
}

#[test]
fn c1_negative_control_equal_rates_collapse_the_asymmetry() {
    // C1: with build == break the measured asymmetry must collapse.
    let equal = Rates {
        build: 4,
        break_rate: 4,
    };
    let r = run_with_rates(DEFAULT_SEED, DEFAULT_TICKS, equal);
    let w = r.world().expect("the equal-rate run folds");
    let a = trust_asymmetry(&w);

    let (up_sum, up_n) = a.mean_up();
    let (down_sum, down_n) = a.mean_down();
    println!(
        "C1 (equal rates): build steps = {}, break steps = {}, mean up = {}/{}, mean down = {}/{}",
        a.build_steps, a.break_steps, up_sum, up_n, down_sum, down_n
    );

    // Under equal rates the two mean steps must be close: the asymmetry
    // must not survive the removal of its cause.
    let spread = (down_sum as i128 * up_n as i128 - up_sum as i128 * down_n as i128).abs();
    let scale = (down_sum as i128 * up_n as i128 + up_sum as i128 * down_n as i128).max(1);
    assert!(
        spread * 4 <= scale,
        "C1 FAILED: the asymmetry survived equal build/break rates, so it is \
         an artifact of the measurement rather than of the run"
    );
    println!("C1 VERDICT: PASSES (the asymmetry is caused by the run)");
}

// ---------------------------------------------------------------------------
// P3 — exclusion finds the redemption path
// ---------------------------------------------------------------------------

/// Extract the redemption paths from the journal, in receipt order.
///
/// The extractor lives in the crate (`world::redemption_paths`) because
/// several parties can be excluded at the same time, and a single shared
/// "currently excluded party" slot silently drops the repair work of
/// everyone but the most recent exclusion. The crate's extractor tracks
/// each party independently, exactly as the fold does.
fn redemptions(r: &Run) -> Vec<world::RedemptionPath> {
    world::redemption_paths(&r.entries())
}

#[test]
fn p3_exclusion_finds_the_redemption_path() {
    let r = standard();
    let recs = r.receipts();

    // P3a: an exclusion is on the record.
    let excluded = excluded_agents(&r);
    println!("P3: exclusion receipts = {:?}", excluded);
    assert!(!excluded.is_empty(), "P3a KILLED: no exclusion in the run");

    // P3b: a reinstatement is on the record.
    let reinstated = reinstated_agents(&r);
    println!("P3: reinstatement receipts = {:?}", reinstated);
    assert!(
        !reinstated.is_empty(),
        "P3b KILLED: no reinstatement in the run"
    );

    // P3c/P3d: the redemption is receipted *and* constructible — a sequence
    // of tend receipts by the excluded agent, extracted from the journal,
    // whose units bank at least the reparation goal.
    let paths = redemptions(&r);
    println!("P3: constructible redemption paths = {}", paths.len());
    for p in &paths {
        println!(
            "P3:   {} excluded at t{}, {} repair receipts totalling {} units, \
             reinstated at t{}",
            p.agent, p.excluded_at_tick, p.repair_receipts, p.repair_units, p.reinstated_at_tick
        );
    }
    assert!(
        !paths.is_empty(),
        "P3c KILLED: no constructible redemption path could be extracted"
    );

    let banked: Vec<_> = paths
        .iter()
        .filter(|p| p.repair_receipts > 0 && p.repair_units >= REPAIR_GOAL)
        .collect();
    println!(
        "P3: paths that banked the reparation goal ({} units) = {}",
        REPAIR_GOAL,
        banked.len()
    );
    assert!(
        !banked.is_empty(),
        "P3c KILLED: no excluded agent banked the reparation goal \
         ({} units) in receipted tend acts",
        REPAIR_GOAL
    );

    // Constructibility, checked by replay: extract the path's receipts and
    // confirm the world-state folds to "not excluded" at the reinstatement.
    for p in &paths {
        let i = kinds::agent_index(p.agent).unwrap();
        let reinstate_idx = recs
            .iter()
            .position(|x| {
                x.action_kind == AGENTS[i].reinstate_kind && tick_of(x) == p.reinstated_at_tick
            })
            .expect("the reinstatement receipt is in the journal");
        let prefix: Vec<receipt_ledger::Entry> = r.entries()[..=reinstate_idx].to_vec();
        let w = World::fold(polis_tick0::sim::GENESIS, &prefix).expect("the prefix folds");
        assert!(
            !w.excluded[i],
            "P3d KILLED: the extracted path does not restore standing"
        );
    }

    println!("P3 VERDICT: HOLDS");
}

// ---------------------------------------------------------------------------
// C4 — the weak-emergence check
// ---------------------------------------------------------------------------

#[test]
fn c4_the_pattern_is_traceable_to_the_stipulations_but_not_readable_from_them() {
    let r = standard();
    let w = r.world().expect("the standard run folds");

    // Traceable: every macro-quantity is a function of the stipulations.
    // Changing the seed changes the pattern, which shows the pattern is a
    // function of them.
    let other = run(DEFAULT_SEED.wrapping_add(1), DEFAULT_TICKS);
    assert_ne!(
        r.ledger.to_bytes(),
        other.ledger.to_bytes(),
        "C4: a different seed gave an identical journal, so the run is not \
         a function of its stipulations"
    );

    // Not readable: the stipulations do not contain the macro-pattern.
    // The quota, the exclusion schedule and the redemption schedule are
    // *outputs*, and the stipulations contain no quota at all.
    let quota = w.rule.expect("the standard run adopts a quota");
    assert!(
        !String::from_utf8_lossy(polis_tick0::sim::GENESIS)
            .to_ascii_lowercase()
            .contains(&format!("quota{quota}")),
        "C4: the quota is somehow already in the stipulations"
    );
    assert!(
        !excluded_agents(&r).is_empty(),
        "C4: no exclusion schedule to trace"
    );
    println!(
        "C4: reseeding changes the journal (traceable); the quota {quota} and \
         the exclusion schedule are outputs, not stipulations"
    );
    println!("C4 VERDICT: PASSES");
}
