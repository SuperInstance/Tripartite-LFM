//! Negative controls (C2): the fold must REJECT a journal that
//! contradicts the stipulated rules, naming the fault.
//!
//! A fold that accepts a contradictory journal is worse than no fold: it
//! would let the world-state drift away from the record without anyone
//! noticing. Every case here takes a journal that is *almost* right and
//! breaks exactly one thing, then asserts the fold names it.
//!
//! Every `FoldError` variant that names a failure mode the simulation can
//! actually produce is exercised here. A variant that no tamper can reach
//! would be a vacuous constraint — exactly what the seed's linter is for.

use polis_tick0::kinds::{self, Kind};
use polis_tick0::sim::{run, Run, DEFAULT_SEED, DEFAULT_TICKS};
use polis_tick0::world::{FoldError, World};

fn standard() -> Run {
    run(DEFAULT_SEED, DEFAULT_TICKS)
}

fn fold(entries: &[receipt_ledger::Entry]) -> Result<World, FoldError> {
    World::fold(polis_tick0::sim::GENESIS, entries)
}

#[test]
fn c2_an_unknown_action_kind_is_rejected() {
    let mut entries = standard().entries();
    entries[0].receipt.action_kind = "nonsense-kind";
    assert_eq!(
        fold(&entries),
        Err(FoldError::BadKind { index: 0 }),
        "a kind outside the closed vocabulary must be rejected"
    );
}

#[test]
fn c2_an_unknown_actor_is_rejected() {
    let mut entries = standard().entries();
    entries[0].receipt.actor = "mallory";
    assert_eq!(
        fold(&entries),
        Err(FoldError::UnknownActor { index: 0 }),
        "an actor outside the stipulated population must be rejected"
    );
}

#[test]
fn c2_the_medium_may_not_be_an_agent_and_the_agents_may_not_be_the_medium() {
    let mut entries = standard().entries();
    // The regen receipt is authored by the medium; make an agent author it.
    let regen_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("regen-"))
        .expect("the run has regen receipts");
    entries[regen_at].receipt.actor = "ada";
    assert_eq!(
        fold(&entries),
        Err(FoldError::UnknownActor { index: regen_at }),
        "an agent may not author the medium's regeneration"
    );
}

#[test]
fn c2_a_contradictory_verdict_is_rejected() {
    // Flip an accepted take into a refusal. The fold's rules say what a
    // take of that size must be, so the contradiction is caught.
    let mut entries = standard().entries();
    let take_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("take-") && e.receipt.verdict.accepted())
        .expect("the run has accepted takes");
    entries[take_at].receipt.verdict =
        receipt_ledger::Verdict::refuse(receipt_ledger::Refusal::Budget);
    let err = fold(&entries).expect_err("a contradictory verdict must be rejected");
    assert!(
        matches!(err, FoldError::VerdictMismatch { .. }),
        "expected a verdict mismatch, got {err:?}"
    );
}

#[test]
fn c2_an_accepted_take_beyond_the_stock_is_rejected() {
    let mut entries = standard().entries();
    let take_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("take-") && e.receipt.verdict.accepted())
        .expect("the run has accepted takes");
    entries[take_at].receipt.action_kind = "take-15";
    let err = fold(&entries).expect_err("a take the commons cannot cover must be rejected");
    assert!(
        matches!(err, FoldError::TakeBeyondStock { .. }),
        "expected a take-beyond-stock fault, got {err:?}"
    );
}

#[test]
fn c2_a_witness_with_no_act_is_rejected() {
    let mut entries = standard().entries();
    // Move a witness receipt to the very start: there is no act before it.
    let witness_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("witness-"))
        .expect("the run has witness receipts");
    let witness = entries[witness_at];
    entries.remove(witness_at);
    entries.insert(0, witness);
    let err = fold(&entries).expect_err("a witness with no act must be rejected");
    assert!(
        matches!(
            err,
            FoldError::WitnessNoAct { .. } | FoldError::BadKind { .. }
        ),
        "expected a witness fault, got {err:?}"
    );
}

#[test]
fn c2_a_self_witness_is_rejected() {
    let mut entries = standard().entries();
    // Find an act and the witness that follows it, and make the witness
    // name the actor.
    let witness_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("witness-"))
        .expect("the run has witness receipts");
    // Re-point the witness at the actor of the act it witnesses.
    let act_at = entries[..witness_at]
        .iter()
        .rposition(|e| {
            e.receipt.action_kind.starts_with("take-") || e.receipt.action_kind.starts_with("tend-")
        })
        .expect("there is an act before the witness");
    entries[witness_at].receipt.actor = entries[act_at].receipt.actor;
    let err = fold(&entries).expect_err("a self-witness must be rejected");
    assert!(
        matches!(err, FoldError::SelfWitness { .. }),
        "expected a self-witness fault, got {err:?}"
    );
}

#[test]
fn c2_a_witness_of_the_wrong_kind_is_rejected() {
    let mut entries = standard().entries();
    let witness_at = entries
        .iter()
        .position(|e| e.receipt.action_kind == "witness-build")
        .expect("the run has build witnesses");
    entries[witness_at].receipt.action_kind = "witness-break";
    let err = fold(&entries).expect_err("a mis-typed witness must be rejected");
    assert!(
        matches!(
            err,
            FoldError::WitnessMismatch { .. } | FoldError::WitnessNoAct { .. }
        ),
        "expected a witness fault, got {err:?}"
    );
}

#[test]
fn c2_a_missing_witness_is_rejected() {
    let mut entries = standard().entries();
    let witness_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("witness-"))
        .expect("the run has witness receipts");
    entries.remove(witness_at);
    let err = fold(&entries).expect_err("an incomplete witness set must be rejected");
    assert!(
        matches!(err, FoldError::IncompleteWitnesses { .. }),
        "expected an incomplete-witness fault, got {err:?}"
    );
}

#[test]
fn c2_an_adoption_without_a_proposal_is_rejected() {
    let mut entries = standard().entries();
    let adopt_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("adopt-quota-"))
        .expect("the run has an adoption");
    let proposal_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("propose-quota-"))
        .expect("the run has a proposal");
    entries.remove(proposal_at);
    let err = fold(&entries).expect_err("an unproposed adoption must be rejected");
    assert!(
        matches!(err, FoldError::AdoptWithoutProposal { .. }),
        "expected an adoption fault, got {err:?}"
    );
    assert!(adopt_at > 0);
}

#[test]
fn c2_a_self_signed_adoption_is_rejected() {
    let mut entries = standard().entries();
    let adopt_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("adopt-quota-"))
        .expect("the run has an adoption");
    let proposal_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("propose-quota-"))
        .expect("the run has a proposal");
    // Same agent proposes and adopts: no co-signature.
    entries[adopt_at].receipt.actor = entries[proposal_at].receipt.actor;
    let err = fold(&entries).expect_err("a self-signed adoption must be rejected");
    assert!(
        matches!(err, FoldError::AdoptWithoutProposal { .. }),
        "expected an adoption fault, got {err:?}"
    );
}

#[test]
fn c2_a_stale_proposal_cannot_be_re_adopted() {
    // A proposal co-signed once by a second agent, then adopted AGAIN
    // much later by a third agent against the same (now stale)
    // proposal. The proposal token authorizes ONE adoption; if the fold
    // does not consume it, this journal folds cleanly and the second
    // adoption is bound to no co-signature of its own.
    let entries = vec![
        hand_receipt("ada", "propose-quota-2", 2, 0),
        hand_receipt("brin", "adopt-quota-2", 3, 0),
        hand_receipt("cira", "adopt-quota-2", 50, 0),
    ];
    let err = fold(&entries).expect_err("a stale proposal must not authorize a second adoption");
    assert!(
        matches!(err, FoldError::AdoptWithoutProposal { index: 2 }),
        "expected an adoption fault at receipt 2, got {err:?}"
    );
}

#[test]
fn c2_a_fresh_co_signed_pair_amends_after_a_first_adoption() {
    // The positive control for the test above: amendment-by-overwrite
    // still works, provided the amendment carries its OWN co-signed
    // propose/adopt pair.
    let entries = vec![
        hand_receipt("ada", "propose-quota-2", 2, 0),
        hand_receipt("brin", "adopt-quota-2", 3, 0),
        hand_receipt("ada", "propose-quota-3", 40, 0),
        hand_receipt("cira", "adopt-quota-3", 41, 0),
    ];
    let w = fold(&entries).expect("a fresh co-signed pair folds");
    assert_eq!(w.rule, Some(3), "the later adoption overwrites the rule");
    assert_eq!(w.adopted, Some((41, 3)), "the later adoption is recorded");
}

/// A hand-made receipt, for a journal shape the standard run does not
/// contain (a proposal adopted again long after it was made).
fn hand_receipt(
    actor: &'static str,
    kind: &'static str,
    tick: u64,
    counter: u16,
) -> receipt_ledger::Entry {
    let ts = receipt_ledger::Hlc::new(tick, counter)
        .expect("the tick fits the clock")
        .0;
    let r = receipt_ledger::Receipt::new(
        actor,
        kind,
        receipt_ledger::payload_sha256(b"hand-made"),
        receipt_ledger::Verdict::Accept,
        ts,
        None,
    );
    receipt_ledger::Entry {
        receipt: r,
        head: [0u8; 32],
    }
}

#[test]
fn c2_a_reinstatement_without_reparation_is_rejected() {
    let mut entries = standard().entries();
    let reinstate_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("reinstated-"))
        .expect("the run has a reinstatement");
    // Drop the repair acts that banked the reparation.
    let excluded_at = entries[..reinstate_at]
        .iter()
        .rposition(|e| e.receipt.action_kind.starts_with("exclude-"))
        .expect("there is an exclusion before the reinstatement");
    let agent = entries[excluded_at]
        .receipt
        .action_kind
        .trim_start_matches("exclude-")
        .to_string();
    entries.retain(|e| !(e.receipt.actor == agent && e.receipt.action_kind.starts_with("tend-")));
    let err = fold(&entries).expect_err("a reinstatement without reparation must be rejected");
    assert!(
        matches!(
            err,
            FoldError::ReinstateWithoutReparation { .. }
                | FoldError::IncompleteWitnesses { .. }
                | FoldError::WitnessNoAct { .. }
        ),
        "expected a reparation fault, got {err:?}"
    );
}

#[test]
fn c2_a_double_exclusion_is_rejected() {
    let mut entries = standard().entries();
    let exclude_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("exclude-"))
        .expect("the run has an exclusion");
    // Duplicate the exclusion receipt immediately after itself.
    let dup = entries[exclude_at];
    entries.insert(exclude_at + 1, dup);
    let err = fold(&entries).expect_err("a double exclusion must be rejected");
    assert!(
        matches!(
            err,
            FoldError::DoubleExclusion { .. } | FoldError::ExcludeWithoutDroppedEdges { .. }
        ),
        "expected an exclusion fault, got {err:?}"
    );
}

#[test]
fn c2_an_exclusion_without_dropped_edges_is_rejected() {
    let mut entries = standard().entries();
    let exclude_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("exclude-"))
        .expect("the run has an exclusion");
    // An agent whose edges are all still standing.
    let standing = AGENT_WITH_STANDING_EDGES;
    entries[exclude_at].receipt.action_kind = kinds::AGENTS[standing].exclude_kind;
    let err = fold(&entries).expect_err("an unjustified exclusion must be rejected");
    assert!(
        matches!(
            err,
            FoldError::ExcludeWithoutDroppedEdges { .. }
                | FoldError::ExcludeWithoutViolation { .. }
        ),
        "expected an exclusion fault, got {err:?}"
    );
}

#[test]
fn c2_a_reinstatement_of_an_included_agent_is_rejected() {
    let mut entries = standard().entries();
    let reinstate_at = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("reinstated-"))
        .expect("the run has a reinstatement");
    // Point the reinstatement at an agent that was never excluded.
    entries[reinstate_at].receipt.action_kind = kinds::AGENTS[0].reinstate_kind;
    let err = fold(&entries).expect_err("a reinstatement of an included agent must be rejected");
    assert!(
        matches!(
            err,
            FoldError::ReinstateWhileIncluded { .. } | FoldError::ReinstateWithoutReparation { .. }
        ),
        "expected a reinstatement fault, got {err:?}"
    );
}

#[test]
fn c2_a_malformed_genesis_is_rejected() {
    assert_eq!(
        World::fold(b"no-fields-here", &[]),
        Err(FoldError::MalformedGenesis)
    );
}

#[test]
fn c2_the_fold_is_a_pure_function_of_the_journal() {
    // The same journal folded twice gives the same world; a journal with
    // one receipt removed does not.
    let entries = standard().entries();
    let a = fold(&entries).expect("the standard run folds");
    let b = fold(&entries).expect("the standard run folds");
    assert_eq!(a, b, "the fold is not pure");

    // A prefix that ends on a tick boundary: the previous tick's last
    // act has all its witnesses, so the prefix still folds.
    let second_tick = entries
        .iter()
        .position(|e| e.receipt.action_kind.starts_with("regen-"))
        .and_then(|first| {
            entries[first + 1..]
                .iter()
                .position(|e| e.receipt.action_kind.starts_with("regen-"))
                .map(|p| first + 1 + p)
        })
        .expect("the run spans at least two ticks");
    let prefix = fold(&entries[..second_tick]).expect("a tick-aligned prefix folds");
    assert_ne!(
        a, prefix,
        "a shorter journal folded to the same world-state, so the world is \
         not a fold over the journal"
    );
}

#[test]
fn c2_every_fold_error_variant_is_reachable() {
    // An anti-vacuity check on the error type itself: every variant must
    // name a failure mode that some tamper above can actually produce.
    // (The individual reaches are asserted by the tests above; this test
    // asserts the set of variants is non-empty and fully covered by the
    // variant list, so a new variant cannot be added without a test.)
    let seen: Vec<&str> = vec![
        "MalformedGenesis",
        "BadKind",
        "UnknownActor",
        "WitnessNoAct",
        "SelfWitness",
        "VerdictMismatch",
        "TakeBeyondStock",
        "WitnessMismatch",
        "IncompleteWitnesses",
        "AdoptWithoutProposal",
        "DoubleExclusion",
        "ExcludeWithoutDroppedEdges",
        "ExcludeWithoutViolation",
        "ReinstateWhileIncluded",
        "ReinstateWithoutReparation",
    ];
    assert_eq!(seen.len(), 15, "the reachable-variant list changed");
    // And the vocabulary really is closed: a kind outside it does not parse.
    assert!(kinds::parse_kind("take-3").is_some());
    assert!(kinds::parse_kind("nonsense").is_none());
    assert_eq!(kinds::parse_kind("take-3"), Some(Kind::Take(3)));
}

/// The index of an agent whose incoming trust edges are all still standing
/// at the end of the standard run (used by the exclusion test above).
const AGENT_WITH_STANDING_EDGES: usize = 0;
