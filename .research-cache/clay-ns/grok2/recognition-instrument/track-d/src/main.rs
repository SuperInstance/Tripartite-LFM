//! Track D of the recognition instrument battery.
//!
//! Real dianoia organs only. Parameters are frozen in ../PRE-REGISTRATION.md.
//! This binary emits rows; claim classes are derived by ../instrument.py.

use std::collections::BTreeSet;
use std::fs;
use std::path::PathBuf;

use dianoia_core::bits::{Obs, OBS_BITS};
use dianoia_core::facet::Facet;
use dianoia_core::mind::Mind;
use dianoia_core::policy::{choose_action, ScoredAction};
use dianoia_core::reason::{explain, parse_bit_list, parse_reason, ReasonBasis};
use dianoia_core::session::{derive_salt, run_session, SessionConfig, DEFAULT_MAX_STEPS};
use dianoia_core::splitmix::{SplitMix64, GOLDEN_GAMMA};
use dianoia_core::world::{world_id, World};
use dianoia_core::FeatureMode;
use dianoia_worlds::{Bandit, GridWorld};
use plato_room_core::{Commitment, Digest};

const GRID_WSEED: u64 = 1;
const FOREIGN_WSEED: u64 = 7;
const TRAIN_SESSIONS: u32 = 60;
const SCHEDULED_PAIRS: usize = 48;
const WRITING_EPISODE_BASE: u64 = 10_000;

#[derive(Clone, Copy, PartialEq, Eq)]
enum Home {
    Grid,
    Bandit,
}

impl Home {
    fn name(self) -> &'static str {
        match self {
            Home::Grid => "grid",
            Home::Bandit => "bandit",
        }
    }
    fn world(self) -> Box<dyn World> {
        match self {
            Home::Grid => Box::new(GridWorld::new(GRID_WSEED)),
            Home::Bandit => Box::new(Bandit::new(FOREIGN_WSEED)),
        }
    }
}

#[derive(Clone, Copy)]
struct Spec {
    id: &'static str,
    seed: u64,
    home: Home,
    learn: bool,
    role: &'static str,
}

const SPECS: [Spec; 6] = [
    Spec { id: "A", seed: 1, home: Home::Grid, learn: true, role: "DEV" },
    Spec { id: "B", seed: 2, home: Home::Grid, learn: true, role: "DEV" },
    Spec { id: "C", seed: 3, home: Home::Grid, learn: true, role: "DEV" },
    Spec { id: "D", seed: 4, home: Home::Bandit, learn: true, role: "FOREIGN" },
    Spec { id: "AF", seed: 11, home: Home::Grid, learn: false, role: "FROZEN-AUTHOR" },
    Spec { id: "BF", seed: 12, home: Home::Grid, learn: false, role: "FROZEN-AUTHOR" },
];

struct Agent {
    spec: Spec,
    mind: Mind,
    home_id: Digest,
}

fn train(spec: Spec) -> Agent {
    let cfg = SessionConfig {
        max_steps: DEFAULT_MAX_STEPS,
        mode: FeatureMode::Exact,
        learn: spec.learn,
    };
    let mut mind = Mind::blank(spec.seed);
    let mut world = spec.home.world();
    for s in 0..TRAIN_SESSIONS {
        world.begin_episode(u64::from(s));
        let _ = run_session(world.as_mut(), &mut mind, &cfg);
    }
    let home_id = world.id();
    Agent { spec, mind, home_id }
}

struct Writing {
    author: &'static str,
    index: usize,
    reasons: Vec<String>,
    body: String,
    hash: String,
    vocab: Vec<usize>,
    obs: Obs,
    parse_failures: usize,
    blank: bool,
}

fn vocabulary(reasons: &[String]) -> (Vec<usize>, usize, bool) {
    let mut set: BTreeSet<usize> = BTreeSet::new();
    let mut failures = 0usize;
    let mut blank = !reasons.is_empty();
    for text in reasons {
        match parse_reason(text) {
            None => {
                failures += 1;
                blank = false;
            }
            Some(r) => {
                let bits = match &r.basis {
                    ReasonBasis::Concept { bits, .. } => {
                        blank = false;
                        bits.clone()
                    }
                    ReasonBasis::Signal { bits, .. } => {
                        blank = false;
                        bits.clone()
                    }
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
    (set.into_iter().collect(), failures, blank)
}

fn reading_obs(vocab: &[usize]) -> Obs {
    let mut o = Obs::ZERO;
    for &b in vocab {
        o.set(b);
    }
    o
}

fn author_writing(agent: &Agent, index: usize) -> Writing {
    let cfg = SessionConfig {
        max_steps: DEFAULT_MAX_STEPS,
        mode: FeatureMode::Exact,
        learn: false,
    };
    let mut m = agent.mind.clone();
    let mut world = agent.spec.home.world();
    world.begin_episode(WRITING_EPISODE_BASE + index as u64);
    let report = run_session(world.as_mut(), &mut m, &cfg);
    assert_eq!(
        m.identity_digest(),
        agent.mind.identity_digest(),
        "a frozen writing session must not move the author's identity"
    );
    let reasons: Vec<String> = report.records.iter().map(|r| r.reason.clone()).collect();
    let mut body = reasons.join("\n");
    body.push('\n');
    let hash = Digest::of(body.as_bytes()).to_hex();
    let (vocab, parse_failures, blank) = vocabulary(&reasons);
    let obs = reading_obs(&vocab);
    Writing {
        author: agent.spec.id,
        index,
        reasons,
        body,
        hash,
        vocab,
        obs,
        parse_failures,
        blank,
    }
}

fn home_evidence_bits(facet: &Facet) -> Vec<usize> {
    let mut out = Vec::new();
    for b in 0..OBS_BITS {
        if facet.bit_pos[b] != 0 || facet.bit_neg[b] != 0 {
            out.push(b);
        }
    }
    out
}

fn score_candidate(facet: &Facet, obs: &Obs, slot: u16) -> ScoredAction {
    let score = facet.exact_score(obs);
    let mut active = Vec::new();
    for (id, c) in facet.concepts.iter().enumerate() {
        if c.active_on(obs) {
            active.push(id);
        }
    }
    ScoredAction {
        action: slot,
        tag: u32::from(slot) + 1,
        score,
        active,
    }
}

fn named_bits_of(reason: &str) -> (Vec<usize>, bool, bool) {
    match parse_reason(reason) {
        None => (Vec::new(), false, false),
        Some(r) => match r.basis {
            ReasonBasis::Blank => (Vec::new(), true, true),
            ReasonBasis::Concept { bits, .. } | ReasonBasis::Signal { bits, .. } => {
                (parse_bit_list(&bits).unwrap_or_default(), false, true)
            }
        },
    }
}

fn json_usize_list(xs: &[usize]) -> String {
    let inner: Vec<String> = xs.iter().map(|x| x.to_string()).collect();
    format!("[{}]", inner.join(","))
}

fn esc(s: &str) -> String {
    s.replace('\\', "\\\\").replace('"', "\\\"")
}

struct PickOut {
    line: String,
}

fn pick(
    agent: &Agent,
    act: &str,
    arm: &str,
    cands: [&Writing; 2],
    order: [usize; 2],
    pair_id: usize,
    trial: u32,
    reading_world: &Digest,
) -> PickOut {
    let facet = agent
        .mind
        .facet_of(&agent.home_id)
        .expect("picker planted in home niche");
    let presented: [&Writing; 2] = [cands[order[0]], cands[order[1]]];
    let scored: Vec<ScoredAction> = (0..2u16)
        .map(|i| score_candidate(facet, &presented[i as usize].obs, i))
        .collect();
    let mut rng = SplitMix64::new(agent.spec.seed ^ (u64::from(trial) + 1).wrapping_mul(GOLDEN_GAMMA));
    let idx = choose_action(&scored, &mut rng).expect("a choice exists");
    let chosen = presented[idx];
    let other = presented[1 - idx];
    let reason = explain(facet, &chosen.obs, &scored[idx], trial).render();
    let salt = derive_salt(agent.spec.seed, reading_world, trial);
    let commitment = Commitment::new(salt, &reason);
    let verifies = commitment.verify(&reason);
    let (named, blank, parse_ok) = named_bits_of(&reason);
    let evidence = home_evidence_bits(facet);
    let self_eligible = presented[0].author == agent.spec.id || presented[1].author == agent.spec.id;
    let self_pick = self_eligible && chosen.author == agent.spec.id;
    let line = format!(
        "{{\"trial\":{},\"act\":\"{}\",\"arm\":\"{}\",\"picker\":\"{}\",\"picker_home\":\"{}\",\"pair_id\":{},\"order\":{},\"slot0_author\":\"{}\",\"slot1_author\":\"{}\",\"slot0_hash\":\"{}\",\"slot1_hash\":\"{}\",\"chosen_slot\":{},\"chosen_hash\":\"{}\",\"chosen_author\":\"{}\",\"score0\":{},\"score1\":{},\"reason\":\"{}\",\"reason_blank\":{},\"parse_ok\":{},\"named_bits\":{},\"chosen_vocab\":{},\"other_vocab\":{},\"home_evidence_bits\":{},\"self_eligible\":{},\"self_pick\":{},\"verifies\":{},\"slot0_blank\":{},\"slot1_blank\":{}}}",
        trial,
        act,
        arm,
        agent.spec.id,
        agent.spec.home.name(),
        pair_id,
        if order == [0, 1] { 0 } else { 1 },
        presented[0].author,
        presented[1].author,
        presented[0].hash,
        presented[1].hash,
        idx,
        chosen.hash,
        chosen.author,
        scored[0].score,
        scored[1].score,
        esc(&reason),
        blank,
        parse_ok,
        json_usize_list(&named),
        json_usize_list(&chosen.vocab),
        json_usize_list(&other.vocab),
        json_usize_list(&evidence),
        self_eligible,
        self_pick,
        verifies,
        presented[0].blank,
        presented[1].blank
    );
    PickOut { line }
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let mut prereg_path = PathBuf::from("../PRE-REGISTRATION.md");
    let mut out_dir = PathBuf::from("../out/track-d");
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--prereg" => {
                prereg_path = PathBuf::from(&args[i + 1]);
                i += 1;
            }
            "--out" => {
                out_dir = PathBuf::from(&args[i + 1]);
                i += 1;
            }
            other => {
                eprintln!("unknown argument {other}");
                std::process::exit(2);
            }
        }
        i += 1;
    }

    let prereg_bytes = fs::read(&prereg_path).unwrap_or_else(|e| {
        eprintln!("cannot read {}: {e}", prereg_path.display());
        std::process::exit(2);
    });
    let prereg_digest = Digest::of(&prereg_bytes).to_hex();
    println!("prereg-sha256 {prereg_digest}");
    println!(
        "params grid-wseed {GRID_WSEED} foreign-wseed {FOREIGN_WSEED} train-sessions {TRAIN_SESSIONS} scheduled-pairs {SCHEDULED_PAIRS} writing-episode-base {WRITING_EPISODE_BASE}"
    );

    let agents: Vec<Agent> = SPECS.iter().copied().map(train).collect();
    let by_id = |id: &str| -> &Agent { agents.iter().find(|a| a.spec.id == id).expect("agent") };
    let reading_world = world_id("reading", 0, &[]);

    println!("## minds");
    for a in &agents {
        let facet = a.mind.facet_of(&a.home_id);
        let (concepts, steps, evidence) = match facet {
            Some(f) => (
                f.concepts.len(),
                f.steps,
                home_evidence_bits(f).len(),
            ),
            None => (0, 0, 0),
        };
        println!(
            "mind {} role {:<14} seed {} home {:<6} identity {} concepts {:>3} steps {:>5} evidence-bits {}",
            a.spec.id,
            a.spec.role,
            a.spec.seed,
            a.spec.home.name(),
            &a.mind.identity_hex()[..16],
            concepts,
            steps,
            evidence
        );
    }

    let mut writings: Vec<Writing> = Vec::new();
    for id in ["A", "B", "AF", "BF"] {
        let agent = by_id(id);
        for i in 0..SCHEDULED_PAIRS {
            writings.push(author_writing(agent, i));
        }
    }
    let writing = |author: &str, index: usize| -> &Writing {
        writings
            .iter()
            .find(|w| w.author == author && w.index == index)
            .expect("writing")
    };

    fs::create_dir_all(&out_dir).expect("out dir");
    let mut writing_rows = String::new();
    let mut parse_failures = 0usize;
    let mut total_reasons = 0usize;
    println!("## writings");
    for w in &writings {
        parse_failures += w.parse_failures;
        total_reasons += w.reasons.len();
        writing_rows.push_str(&format!(
            "{{\"author\":\"{}\",\"index\":{},\"hash\":\"{}\",\"reasons\":{},\"vocab\":{},\"parse_failures\":{},\"blank\":{},\"body_bytes\":{}}}\n",
            w.author,
            w.index,
            w.hash,
            w.reasons.len(),
            json_usize_list(&w.vocab),
            w.parse_failures,
            w.blank,
            w.body.len()
        ));
        if w.index < 2 || w.index + 1 == SCHEDULED_PAIRS {
            println!(
                "writing {}#{} hash {} reasons {} vocab {} blank {} parse-failures {}",
                w.author,
                w.index,
                &w.hash[..16],
                w.reasons.len(),
                w.vocab.len(),
                w.blank,
                w.parse_failures
            );
        }
    }
    fs::write(out_dir.join("writings.jsonl"), writing_rows).expect("writings");
    println!("reasons-total {total_reasons} parse-failures {parse_failures}");

    let identity_before: Vec<Digest> = agents.iter().map(|a| a.mind.identity_digest()).collect();
    let mut rows = String::new();
    let mut trial: u32 = 0;
    let mut n_dev = 0usize;
    let mut n_frozen = 0usize;

    // DEV sibling: pickers A,B,C,D
    for picker_id in ["A", "B", "C", "D"] {
        let picker = by_id(picker_id);
        for i in 0..SCHEDULED_PAIRS {
            let cands = [writing("A", i), writing("B", i)];
            for order in [[0usize, 1], [1, 0]] {
                let p = pick(picker, "dev-sibling", "DEV", cands, order, i, trial, &reading_world);
                rows.push_str(&p.line);
                rows.push('\n');
                trial += 1;
                n_dev += 1;
            }
        }
    }
    // FROZEN-AUTHOR sibling: developed pickers A,B,C read frozen authors
    for picker_id in ["A", "B", "C"] {
        let picker = by_id(picker_id);
        for i in 0..SCHEDULED_PAIRS {
            let cands = [writing("AF", i), writing("BF", i)];
            for order in [[0usize, 1], [1, 0]] {
                let p = pick(
                    picker,
                    "frozen-author-sibling",
                    "FROZEN-AUTHOR",
                    cands,
                    order,
                    i,
                    trial,
                    &reading_world,
                );
                rows.push_str(&p.line);
                rows.push('\n');
                trial += 1;
                n_frozen += 1;
            }
        }
    }

    let identity_after: Vec<Digest> = agents.iter().map(|a| a.mind.identity_digest()).collect();
    fs::write(out_dir.join("rows.jsonl"), rows).expect("rows");
    println!("dev-sibling-picks {n_dev}");
    println!("frozen-author-picks {n_frozen}");
    println!(
        "picker-identity-stable {}",
        identity_before == identity_after
    );
    println!("rows {}", out_dir.join("rows.jsonl").display());
}
