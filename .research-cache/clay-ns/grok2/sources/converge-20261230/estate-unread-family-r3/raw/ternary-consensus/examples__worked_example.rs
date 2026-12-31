use ternary_consensus::{ConsensusCluster, ConsensusOutcome, CrdtState, Proposal};

fn main() {
    // 7 honest, 2 simulated Byzantine agents; proposal merit +1.
    let mut cluster = ConsensusCluster::new(7, 2);
    let p = Proposal {
        id: 1,
        description: "deploy".into(),
        merit: 1,
    };
    let r = cluster.consensus(&p, 3);
    println!(
        "merit=+1 accept={} reject={} neutral={} rounds={} outcome={:?}",
        r.accept_count, r.reject_count, r.neutral_count, r.rounds, r.outcome
    );
    assert_eq!(r.outcome, ConsensusOutcome::Accepted);

    // Merit 0: honest agents abstain, Byzantine agents vote Accept
    // (the code's else-branch), so no threshold is reached.
    let p0 = Proposal {
        id: 2,
        description: "unclear".into(),
        merit: 0,
    };
    let r0 = cluster.consensus(&p0, 3);
    println!(
        "merit=0  accept={} reject={} neutral={} rounds={} outcome={:?}",
        r0.accept_count, r0.reject_count, r0.neutral_count, r0.rounds, r0.outcome
    );
    assert_eq!(r0.outcome, ConsensusOutcome::NoConsensus);

    // First-writer-wins merge is order-dependent on conflict:
    let mut a = CrdtState::new(0);
    a.record(9, ConsensusOutcome::Accepted);
    let mut b = CrdtState::new(1);
    b.record(9, ConsensusOutcome::Rejected);
    let (mut ab, mut ba) = (a.clone(), b.clone());
    ab.merge(&b);
    ba.merge(&a);
    println!(
        "merge(a,b)={:?} merge(b,a)={:?}",
        ab.decisions[&9], ba.decisions[&9]
    );
    assert_ne!(ab.decisions[&9], ba.decisions[&9]);
}
