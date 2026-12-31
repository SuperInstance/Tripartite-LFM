//! Reconstruct SOCIETY-RUN-2 writing bodies after the measured checkpoint.
//!
//! The society binary wrote hashes, not bodies. This helper re-plants the
//! same minds, re-authors the same writings, and refuses to emit a body
//! unless every transcript hash matches out/writings.jsonl.

use std::collections::BTreeSet;
use std::fs;
use std::path::Path;

use dianoia_core::mind::Mind;
use dianoia_core::policy::FeatureMode;
use dianoia_core::reason::{parse_bit_list, parse_reason, ReasonBasis};
use dianoia_core::session::{run_session, SessionConfig, DEFAULT_MAX_STEPS};
use dianoia_core::world::World;
use dianoia_worlds::{Bandit, GridWorld, Sequence, TicTacToe};
use plato_room_core::Digest;

const TRAIN: u32 = 60;
const WRITES: usize = 4;
const FROZEN_WRITES: usize = 9;
const WRITE_BASE: u64 = 10_000;
const EVALS: u64 = 8;
const EVAL_BASE: u64 = 20_000;

#[derive(Clone, Copy, PartialEq, Eq)]
enum Niche {
    Grid,
    Bandit,
    Sequence,
    Ttt,
}

impl Niche {
    fn name(self) -> &'static str {
        match self {
            Niche::Grid => "grid",
            Niche::Bandit => "bandit",
            Niche::Sequence => "sequence",
            Niche::Ttt => "ttt",
        }
    }
    fn world(self) -> Box<dyn World> {
        match self {
            Niche::Grid => Box::new(GridWorld::new(1)),
            Niche::Bandit => Box::new(Bandit::new(7)),
            Niche::Sequence => Box::new(Sequence::new(1)),
            Niche::Ttt => Box::new(TicTacToe::new()),
        }
    }
    fn writing_world(self, frozen: bool, index: usize) -> Box<dyn World> {
        if !frozen {
            return self.world();
        }
        match self {
            Niche::Grid => Box::new(GridWorld::new(1_000_101_000 + index as u64)),
            Niche::Bandit => Box::new(Bandit::new(1_000_102_000 + index as u64)),
            Niche::Sequence => Box::new(Sequence::new(1_000_103_000 + index as u64)),
            Niche::Ttt => Box::new(TicTacToe::new()),
        }
    }
}

const HOMES: [Niche; 3] = [Niche::Grid, Niche::Bandit, Niche::Sequence];

struct MindRec {
    seed: u64,
    home: Niche,
    frozen: bool,
    mind: Mind,
    identity_after: String,
    concepts: usize,
}

fn cfg(learn: bool) -> SessionConfig {
    SessionConfig {
        max_steps: DEFAULT_MAX_STEPS,
        mode: FeatureMode::Exact,
        learn,
    }
}

fn vocabulary(reasons: &[String]) -> (Vec<usize>, usize) {
    let mut set = BTreeSet::new();
    let mut failures = 0usize;
    for text in reasons {
        match parse_reason(text) {
            None => failures += 1,
            Some(r) => {
                let bits = match &r.basis {
                    ReasonBasis::Concept { bits, .. } => bits.clone(),
                    ReasonBasis::Signal { bits, .. } => bits.clone(),
                    ReasonBasis::Blank => String::new(),
                };
                match parse_bit_list(&bits) {
                    None => failures += 1,
                    Some(v) => {
                        for b in v {
                            set.insert(b);
                        }
                    }
                }
            }
        }
    }
    (set.into_iter().collect(), failures)
}

fn eval_reward(mind: &Mind, niche: Niche) -> i64 {
    let mut m = mind.clone();
    let mut world = niche.world();
    let mut sum = 0i64;
    for e in 0..EVALS {
        world.begin_episode(EVAL_BASE + e);
        let report = run_session(world.as_mut(), &mut m, &cfg(false));
        sum += report.total_reward;
    }
    sum
}

fn train_mind(seed: u64, home: Niche, frozen: bool) -> MindRec {
    let mut mind = Mind::blank(seed);
    let _blank_reward = eval_reward(&mind, home);
    let mut world = home.world();
    let home_id = world.id();
    for s in 0..TRAIN {
        world.begin_episode(u64::from(s));
        let _ = run_session(world.as_mut(), &mut mind, &cfg(!frozen));
    }
    let identity_after = mind.identity_hex();
    let concepts = mind
        .facet_of(&home_id)
        .map(|f| f.concepts.len())
        .unwrap_or(0);
    MindRec {
        seed,
        home,
        frozen,
        mind,
        identity_after,
        concepts,
    }
}

fn home_authors(niche: Niche) -> Vec<u64> {
    match niche {
        Niche::Grid => vec![1, 2, 3],
        Niche::Bandit => vec![4, 5, 6],
        Niche::Sequence => vec![7, 8, 9],
        Niche::Ttt => vec![],
    }
}

fn frozen_seed(niche: Niche) -> u64 {
    match niche {
        Niche::Grid => 101,
        Niche::Bandit => 102,
        Niche::Sequence => 103,
        Niche::Ttt => 104,
    }
}

fn esc(s: &str) -> String {
    s.replace('\\', "\\\\")
        .replace('"', "\\\"")
        .replace('\n', "\\n")
}

fn main() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"));
    let prereg = fs::read(root.join("PRE-REGISTRATION.md")).expect("prereg");
    let digest = Digest::of(&prereg).to_hex();
    if digest != "5900be068195887929a71ec4b3599972c697c2426aefd66365483f78f42628db" {
        eprintln!("prereg hash mismatch: {digest}");
        std::process::exit(2);
    }
    let expected = fs::read_to_string(root.join("out/writings.jsonl")).expect("writings.jsonl");
    let expected_hashes: Vec<String> = expected
        .lines()
        .map(|line| {
            let key = "\"hash\":\"";
            let i = line.find(key).expect("hash field") + key.len();
            line[i..].split('"').next().expect("hash").to_string()
        })
        .collect();

    let mut minds: Vec<MindRec> = Vec::new();
    for niche in HOMES {
        for seed in home_authors(niche) {
            minds.push(train_mind(seed, niche, false));
        }
        minds.push(train_mind(frozen_seed(niche), niche, true));
    }
    minds.push(train_mind(104, Niche::Ttt, true));

    for m in &mut minds {
        if m.frozen && m.home != Niche::Ttt {
            for i in 0..FROZEN_WRITES {
                let mut world = m.home.writing_world(true, i);
                world.begin_episode(WRITE_BASE + i as u64);
                let _ = run_session(world.as_mut(), &mut m.mind, &cfg(false));
            }
        }
    }

    let mut out = String::new();
    let mut n = 0usize;
    for m in &minds {
        let writes = if m.frozen && m.home != Niche::Ttt {
            FROZEN_WRITES
        } else {
            WRITES
        };
        for i in 0..writes {
            let mut mind = m.mind.clone();
            let mut world = m.home.writing_world(m.frozen, i);
            world.begin_episode(WRITE_BASE + i as u64);
            let report = run_session(world.as_mut(), &mut mind, &cfg(false));
            assert_eq!(
                mind.identity_digest(),
                m.mind.identity_digest(),
                "writing moved identity seed {}",
                m.seed
            );
            let reasons: Vec<String> = report.records.iter().map(|r| r.reason.clone()).collect();
            let (_vocab, parse_failures) = vocabulary(&reasons);
            let body = reasons.join("\n");
            let hash = report.transcript.to_hex();
            let addr = format!("writings:society/{}/seed-{}/w{}", m.home.name(), m.seed, i);
            if n >= expected_hashes.len() || hash != expected_hashes[n] {
                eprintln!(
                    "hash mismatch at {addr}: got {hash} expected {}",
                    expected_hashes.get(n).map(String::as_str).unwrap_or("<missing>")
                );
                std::process::exit(3);
            }
            out.push_str(&format!(
                "{{\"addr\":\"{addr}\",\"seed\":{},\"niche\":\"{}\",\"index\":{i},\"frozen\":{},\"hash\":\"{hash}\",\"parse_failures\":{parse_failures},\"reasons\":{},\"identity_after\":\"{}\",\"concepts\":{},\"body\":\"{}\"}}\n",
                m.seed,
                m.home.name(),
                m.frozen,
                reasons.len(),
                &m.identity_after[..16],
                m.concepts,
                esc(&body)
            ));
            n += 1;
        }
    }
    if n != expected_hashes.len() {
        eprintln!("writing count mismatch: dumped {n} expected {}", expected_hashes.len());
        std::process::exit(4);
    }
    let dest = root.join("out/writings-bodies.jsonl");
    fs::write(&dest, out).expect("write bodies");
    println!("dumped {n}/{n} writing bodies; hashes matched writings.jsonl");
}
