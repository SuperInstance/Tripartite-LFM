//! Verbatim "Quick start" example from README.md.
//!
//! Kept as a runnable example so CI catches drift between the README and the
//! real API. If the documented snippet stops compiling, `cargo build --example`
//! fails.

use ternary_paxos::*;

fn main() {
    // Set up a cluster of 3 acceptors
    let mut acceptors = vec![Acceptor::new(); 3];
    let mut proposer = Proposer::new(1, "deploy-model-v2");
    let mut learner = Learner::new(3);

    // Phase 1: Prepare — proposer asks acceptors to promise not to
    // accept lower-ballot proposals
    let ballot = proposer.prepare();
    for a in &mut acceptors {
        if let Some(promise) = a.prepare(ballot) {
            proposer.receive_promise(&promise);
        }
    }

    // Phase 2: Accept — proposer sends its value
    let proposal = proposer.accept_request();
    for (i, a) in acceptors.iter_mut().enumerate() {
        if let Some(accepted) = a.accept(&proposal) {
            learner.receive(i, &accepted.value, Vote::Accepted);
        }
    }

    // Learner detects quorum → value is committed
    assert_eq!(learner.committed(), Some("deploy-model-v2"));
    println!("quickstart OK: committed = {:?}", learner.committed());
}
