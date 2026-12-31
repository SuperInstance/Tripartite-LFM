//! Verbatim "Real-world example: GPU scheduling" from README.md.
//!
//! Kept as a runnable example so CI catches drift between the README and the
//! real API. If the documented snippet stops compiling, `cargo build --example`
//! fails.

use ternary_paxos::*;

fn schedule_gpu_cluster(acceptors: &mut [Acceptor], proposal_value: &str) -> Option<String> {
    let mut proposer = Proposer::new(42, proposal_value);
    let mut learner = Learner::new(acceptors.len());

    // Try up to 3 rounds (competing proposers may force retries)
    for _ in 0..3 {
        let ballot = proposer.prepare();

        // Collect promises
        let mut promise_count = 0;
        for a in acceptors.iter_mut() {
            if let Some(promise) = a.prepare(ballot) {
                proposer.receive_promise(&promise);
                promise_count += 1;
            }
        }

        // Only proceed if we have majority promises
        if promise_count < acceptors.len() / 2 + 1 {
            continue;
        }

        // Send accept requests
        let proposal = proposer.accept_request();
        for (i, a) in acceptors.iter_mut().enumerate() {
            if let Some(accepted) = a.accept(&proposal) {
                learner.receive(i, &accepted.value, Vote::Accepted);
            }
        }

        if learner.committed().is_some() {
            return learner.committed().map(|s| s.to_string());
        }
    }
    None
}

fn main() {
    let mut acceptors = vec![Acceptor::new(); 5];
    let result = schedule_gpu_cluster(&mut acceptors, "deploy-model-v2");
    assert_eq!(result.as_deref(), Some("deploy-model-v2"));
    println!("realworld OK: committed = {result:?}");
}
