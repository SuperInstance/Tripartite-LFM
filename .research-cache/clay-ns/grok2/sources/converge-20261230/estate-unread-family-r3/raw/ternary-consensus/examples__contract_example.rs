// Compile-verified copy of the CONTRACT.md example.
fn main() {
    use ternary_consensus::{Agent, Proposal, Vote};
    let mut agents = vec![Agent::new(1), Agent::new(2), Agent::byzantine(3)];
    let p = Proposal {
        id: 1,
        description: "ship".into(),
        merit: 1,
    };
    for a in &mut agents {
        a.vote(&p);
    }
    assert_eq!(agents.iter().filter(|a| a.vote == Vote::Accept).count(), 2);
}
