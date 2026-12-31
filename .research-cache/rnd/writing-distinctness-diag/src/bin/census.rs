//! Post-hoc concept-census bit sets. Not a pre-registered kill.
//! Replays the diagnostic train-60 minds and prints census bit unions.

use std::collections::BTreeSet;

use dianoia_core::mind::Mind;
use dianoia_core::policy::FeatureMode;
use dianoia_core::session::{run_session, SessionConfig, DEFAULT_MAX_STEPS};
use dianoia_core::world::World;
use dianoia_worlds::{Bandit, GridWorld, Sequence};

fn cfg(learn: bool) -> SessionConfig {
    SessionConfig {
        max_steps: DEFAULT_MAX_STEPS,
        mode: FeatureMode::Exact,
        learn,
    }
}

fn train(seed: u64, world: &mut dyn World) -> Mind {
    let mut mind = Mind::blank(seed);
    for s in 0..60 {
        world.begin_episode(s as u64);
        let _ = run_session(world, &mut mind, &cfg(true));
    }
    mind
}

fn render(bits: &BTreeSet<usize>) -> String {
    bits.iter()
        .map(|b| {
            if *b >= 448 {
                format!("a{}", b - 448)
            } else {
                format!("b{b}")
            }
        })
        .collect::<Vec<_>>()
        .join(",")
}

fn report(label: &str, seed: u64, world: &mut dyn World) {
    let id = world.id();
    let mind = train(seed, world);
    let facet = mind.facet_of(&id).expect("facet");
    let mut bits = BTreeSet::new();
    for c in &facet.concepts {
        let mut idx = Vec::new();
        c.bits(&mut idx);
        for b in idx {
            bits.insert(b);
        }
    }
    println!(
        "{label} seed {seed} concepts {} census_bits {}",
        facet.concepts.len(),
        render(&bits)
    );
}

fn main() {
    report("shared-grid", 1, &mut GridWorld::new(1));
    report("shared-grid", 2, &mut GridWorld::new(1));
    report("shared-grid", 3, &mut GridWorld::new(1));
    report("shared-bandit", 4, &mut Bandit::new(7));
    report("shared-bandit", 5, &mut Bandit::new(7));
    report("shared-bandit", 6, &mut Bandit::new(7));
    report("shared-sequence", 7, &mut Sequence::new(1));
    report("shared-sequence", 8, &mut Sequence::new(1));
    report("shared-sequence", 9, &mut Sequence::new(1));
    report("seeded-bandit", 4, &mut Bandit::new(2004));
    report("seeded-bandit", 5, &mut Bandit::new(2005));
    report("seeded-bandit", 6, &mut Bandit::new(2006));
    report("seeded-sequence", 7, &mut Sequence::new(3007));
    report("seeded-sequence", 8, &mut Sequence::new(3008));
    report("seeded-sequence", 9, &mut Sequence::new(3009));
    report("seeded-grid", 1, &mut GridWorld::new(1001));
    report("seeded-grid", 2, &mut GridWorld::new(1002));
    report("seeded-grid", 3, &mut GridWorld::new(1003));
}
