//! Recognition instrument v2: recorded-bridge replay and live probe.
//!
//! Real dianoia organs only. Parameters are frozen in ../PRE-REGISTRATION.md.
//! This binary emits facets, writings, and live rows. REF-v2 is scored by
//! ../instrument_v2.py from those receipts plus the recorded bridge rows.

use std::collections::BTreeSet;
use std::fs;
use std::path::{Path, PathBuf};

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
const BRIDGE_WRITINGS: usize = 4;
const LIVE_PAIRS: usize = 48;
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

struct Agent {
    spec: Spec,
    mind: Mind,
    home_id: Digest,
}

struct Writing {
    author: &'static str,
    niche: &'static str,
    world: Digest,
    index: usize,
    reasons: Vec<String>,
    body: String,
    hash: String,
    vocab: Vec<usize>,
    obs: Obs,
    parse_failures: usize,
    blank: bool,
    transcript: String,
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
        niche: agent.spec.home.name(),
        world: world.id(),
        index,
        reasons,
        body,
        hash,
        vocab,
        obs,
        parse_failures,
        blank,
        transcript: report.transcript.to_hex(),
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

fn named_bits_of(reason: &str) -> (Vec<usize>, bool, bool, bool, String) {
    match parse_reason(reason) {
        None => (Vec::new(), false, false, false, String::new()),
        Some(r) => match r.basis {
            ReasonBasis::Blank => (Vec::new(), true, true, false, String::new()),
            ReasonBasis::Concept { bits, .. } => (
                parse_bit_list(&bits).unwrap_or_default(),
                false,
                true,
                true,
                bits,
            ),
            ReasonBasis::Signal { bits, .. } => (
                parse_bit_list(&bits).unwrap_or_default(),
                false,
                true,
                false,
                bits,
            ),
        },
    }
}

fn json_usize_list(xs: &[usize]) -> String {
    let inner: Vec<String> = xs.iter().map(|x| x.to_string()).collect();
    format!("[{}]", inner.join(","))
}

fn json_str_list(xs: &[String]) -> String {
    let inner: Vec<String> = xs.iter().map(|s| format!("\"{}\"", esc(s))).collect();
    format!("[{}]", inner.join(","))
}

fn esc(s: &str) -> String {
    s.replace('\\', "\\\\").replace('"', "\\\"")
}

fn concepts_json(facet: &Facet) -> String {
    let mut parts = Vec::new();
    for c in facet.concepts.iter() {
        parts.push(format!(
            "{{\"bits\":\"{}\",\"pos\":{},\"neg\":{}}}",
            esc(&c.render_bits()),
            c.pos,
            c.neg
        ));
    }
    format!("[{}]", parts.join(","))
}

fn concept_bit_strings(facet: &Facet) -> Vec<String> {
    facet
        .concepts
        .iter()
        .filter(|c| c.pos + c.neg > 0)
        .map(|c| c.render_bits())
        .collect()
}

fn read_prereg(path: &Path) -> String {
    let bytes = fs::read(path).unwrap_or_else(|e| {
        eprintln!("cannot read {}: {e}", path.display());
        std::process::exit(2);
    });
    Digest::of(&bytes).to_hex()
}

fn parse_common(args: &[String]) -> (PathBuf, PathBuf) {
    let mut prereg = PathBuf::from("../PRE-REGISTRATION.md");
    let mut out = PathBuf::from("../out");
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--prereg" => {
                prereg = PathBuf::from(&args[i + 1]);
                i += 1;
            }
            "--out" => {
                out = PathBuf::from(&args[i + 1]);
                i += 1;
            }
            other => {
                eprintln!("unknown argument {other}");
                std::process::exit(2);
            }
        }
        i += 1;
    }
    (prereg, out)
}

fn dump_minds(agents: &[Agent], path: &Path) {
    let mut rows = String::new();
    for a in agents {
        let facet = a.mind.facet_of(&a.home_id);
        let (concepts, steps, evidence, concept_json) = match facet {
            Some(f) => (
                f.concepts.len(),
                f.steps,
                home_evidence_bits(f),
                concepts_json(f),
            ),
            None => (0, 0, Vec::new(), "[]".to_string()),
        };
        rows.push_str(&format!(
            "{{\"id\":\"{}\",\"seed\":{},\"home\":\"{}\",\"learn\":{},\"role\":\"{}\",\"identity\":\"{}\",\"home_world\":\"{}\",\"concepts\":{},\"steps\":{},\"evidence_bits\":{},\"concept_table\":{}}}\n",
            a.spec.id,
            a.spec.seed,
            a.spec.home.name(),
            a.spec.learn,
            a.spec.role,
            a.mind.identity_hex(),
            a.home_id.to_hex(),
            concepts,
            steps,
            json_usize_list(&evidence),
            concept_json
        ));
        println!(
            "mind {} role {:<14} seed {} home {:<6} identity {} world {} concepts {:>3} steps {:>5} evidence-bits {}",
            a.spec.id,
            a.spec.role,
            a.spec.seed,
            a.spec.home.name(),
            &a.mind.identity_hex()[..16],
            &a.home_id.to_hex()[..16],
            concepts,
            steps,
            evidence.len()
        );
    }
    fs::write(path, rows).expect("minds");
}

fn dump_writings(writings: &[Writing], path: &Path) {
    let mut rows = String::new();
    for w in writings {
        rows.push_str(&format!(
            "{{\"author\":\"{}\",\"index\":{},\"niche\":\"{}\",\"world\":\"{}\",\"hash\":\"{}\",\"transcript\":\"{}\",\"reasons\":{},\"vocab\":{},\"parse_failures\":{},\"blank\":{},\"body_bytes\":{}}}\n",
            w.author,
            w.index,
            w.niche,
            w.world.to_hex(),
            w.hash,
            w.transcript,
            w.reasons.len(),
            json_usize_list(&w.vocab),
            w.parse_failures,
            w.blank,
            w.body.len()
        ));
    }
    fs::write(path, rows).expect("writings");
}

fn writing_of<'a>(writings: &'a [Writing], author: &str, index: usize) -> &'a Writing {
    writings
        .iter()
        .find(|w| w.author == author && w.index == index)
        .expect("writing")
}

fn agent_of<'a>(agents: &'a [Agent], id: &str) -> &'a Agent {
    agents.iter().find(|a| a.spec.id == id).expect("agent")
}

fn run_replay(prereg: &Path, out_dir: &Path) {
    let digest = read_prereg(prereg);
    println!("mode replay");
    println!("prereg-sha256 {digest}");
    println!(
        "params grid-wseed {GRID_WSEED} foreign-wseed {FOREIGN_WSEED} train-sessions {TRAIN_SESSIONS} writings-per-mind {BRIDGE_WRITINGS} writing-episode-base {WRITING_EPISODE_BASE}"
    );
    let grid_id = GridWorld::new(GRID_WSEED).id();
    let bandit_id = Bandit::new(FOREIGN_WSEED).id();
    println!("world-id grid {}", grid_id.to_hex());
    println!("world-id bandit {}", bandit_id.to_hex());

    const SPECS: [Spec; 9] = [
        Spec { id: "A", seed: 1, home: Home::Grid, learn: true, role: "DEV" },
        Spec { id: "B", seed: 2, home: Home::Grid, learn: true, role: "DEV" },
        Spec { id: "C", seed: 3, home: Home::Grid, learn: true, role: "DEV" },
        Spec { id: "A0", seed: 1, home: Home::Grid, learn: false, role: "FROZEN" },
        Spec { id: "B0", seed: 2, home: Home::Grid, learn: false, role: "FROZEN" },
        Spec { id: "C0", seed: 3, home: Home::Grid, learn: false, role: "FROZEN" },
        Spec { id: "D", seed: 4, home: Home::Bandit, learn: true, role: "FOREIGN" },
        Spec { id: "E", seed: 5, home: Home::Bandit, learn: true, role: "FOREIGN" },
        Spec { id: "F", seed: 6, home: Home::Bandit, learn: true, role: "FOREIGN" },
    ];

    let agents: Vec<Agent> = SPECS.iter().copied().map(train).collect();
    let replay_dir = out_dir.join("replay");
    fs::create_dir_all(&replay_dir).expect("replay dir");
    println!("## minds");
    dump_minds(&agents, &replay_dir.join("minds.jsonl"));

    let mut writings: Vec<Writing> = Vec::new();
    for id in ["A", "B", "D"] {
        let agent = agent_of(&agents, id);
        for i in 0..BRIDGE_WRITINGS {
            writings.push(author_writing(agent, i));
        }
    }
    dump_writings(&writings, &replay_dir.join("writings.jsonl"));
    println!("## writings");
    for w in &writings {
        println!(
            "writing {}#{} niche {} hash {} transcript {} vocab {} blank {}",
            w.author,
            w.index,
            w.niche,
            &w.hash[..16],
            &w.transcript[..16],
            w.vocab.len(),
            w.blank
        );
    }

    // Integrity replay of the recorded reading act. Picks are not the
    // re-score; they only check that recovered facets reproduce the rows.
    let reading_world = world_id("reading", 0, &[]);
    let identity_before: Vec<Digest> = agents.iter().map(|a| a.mind.identity_digest()).collect();
    let mut rows = String::new();
    let mut trial: u32 = 0;
    for a in &agents {
        for i in 0..BRIDGE_WRITINGS {
            for order in [[0usize, 1], [1, 0]] {
                let cands = [writing_of(&writings, "A", i), writing_of(&writings, "B", i)];
                rows.push_str(&replay_pick(a, "act1-sibling", cands, order, trial, &reading_world));
                rows.push('\n');
                trial += 1;
            }
        }
    }
    for a in &agents {
        for i in 0..BRIDGE_WRITINGS {
            let grid_author = if a.spec.home == Home::Grid {
                if a.spec.id == "A" {
                    "B"
                } else if a.spec.id == "B" {
                    "A"
                } else if i % 2 == 0 {
                    "A"
                } else {
                    "B"
                }
            } else {
                "A"
            };
            let pair = if a.spec.home == Home::Grid {
                [
                    writing_of(&writings, grid_author, i),
                    writing_of(&writings, "D", i),
                ]
            } else {
                [
                    writing_of(&writings, "D", i),
                    writing_of(&writings, grid_author, i),
                ]
            };
            for order in [[0usize, 1], [1, 0]] {
                rows.push_str(&replay_pick(a, "act2-niche", pair, order, trial, &reading_world));
                rows.push('\n');
                trial += 1;
            }
        }
    }
    let identity_after: Vec<Digest> = agents.iter().map(|a| a.mind.identity_digest()).collect();
    fs::write(replay_dir.join("replay-picks.jsonl"), rows).expect("replay picks");
    println!("replay-picks {trial}");
    println!(
        "picker-identity-stable {}",
        identity_before == identity_after
    );
    println!("replay-dir {}", replay_dir.display());
}

fn replay_pick(
    agent: &Agent,
    act: &str,
    cands: [&Writing; 2],
    order: [usize; 2],
    trial: u32,
    _reading_world: &Digest,
) -> String {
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
    let reason = explain(facet, &chosen.obs, &scored[idx], trial).render();
    format!(
        "{{\"trial\":{},\"act\":\"{}\",\"picker\":\"{}\",\"chosen_slot\":{},\"chosen_author\":\"{}\",\"reason\":\"{}\",\"score0\":{},\"score1\":{}}}",
        trial,
        act,
        agent.spec.id,
        idx,
        chosen.author,
        esc(&reason),
        scored[0].score,
        scored[1].score
    )
}

fn live_pick(
    agent: &Agent,
    act: &str,
    arm: &str,
    cands: [&Writing; 2],
    order: [usize; 2],
    pair_id: usize,
    trial: u32,
    reading_world: &Digest,
) -> String {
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
    let (named, blank, parse_ok, named_concept, named_concept_bits) = named_bits_of(&reason);
    let evidence = home_evidence_bits(facet);
    let concepts = concept_bit_strings(facet);
    let self_eligible = presented[0].author == agent.spec.id || presented[1].author == agent.spec.id;
    let self_pick = self_eligible && chosen.author == agent.spec.id;
    format!(
        "{{\"trial\":{},\"act\":\"{}\",\"arm\":\"{}\",\"picker\":\"{}\",\"picker_home\":\"{}\",\"picker_home_world\":\"{}\",\"pair_id\":{},\"order\":{},\"slot0_author\":\"{}\",\"slot1_author\":\"{}\",\"slot0_hash\":\"{}\",\"slot1_hash\":\"{}\",\"slot0_niche\":\"{}\",\"slot1_niche\":\"{}\",\"slot0_world\":\"{}\",\"slot1_world\":\"{}\",\"chosen_slot\":{},\"chosen_hash\":\"{}\",\"chosen_author\":\"{}\",\"chosen_niche\":\"{}\",\"chosen_world\":\"{}\",\"other_world\":\"{}\",\"score0\":{},\"score1\":{},\"reason\":\"{}\",\"reason_blank\":{},\"parse_ok\":{},\"named_bits\":{},\"named_concept\":{},\"named_concept_bits\":\"{}\",\"chosen_vocab\":{},\"other_vocab\":{},\"home_evidence_bits\":{},\"home_concepts\":{},\"self_eligible\":{},\"self_pick\":{},\"verifies\":{},\"slot0_blank\":{},\"slot1_blank\":{}}}",
        trial,
        act,
        arm,
        agent.spec.id,
        agent.spec.home.name(),
        agent.home_id.to_hex(),
        pair_id,
        if order == [0, 1] { 0 } else { 1 },
        presented[0].author,
        presented[1].author,
        presented[0].hash,
        presented[1].hash,
        presented[0].niche,
        presented[1].niche,
        presented[0].world.to_hex(),
        presented[1].world.to_hex(),
        idx,
        chosen.hash,
        chosen.author,
        chosen.niche,
        chosen.world.to_hex(),
        other.world.to_hex(),
        scored[0].score,
        scored[1].score,
        esc(&reason),
        blank,
        parse_ok,
        json_usize_list(&named),
        named_concept,
        esc(&named_concept_bits),
        json_usize_list(&chosen.vocab),
        json_usize_list(&other.vocab),
        json_usize_list(&evidence),
        json_str_list(&concepts),
        self_eligible,
        self_pick,
        verifies,
        presented[0].blank,
        presented[1].blank
    )
}

fn run_live(prereg: &Path, out_dir: &Path) {
    let digest = read_prereg(prereg);
    println!("mode live");
    println!("prereg-sha256 {digest}");
    println!(
        "params grid-wseed {GRID_WSEED} foreign-wseed {FOREIGN_WSEED} train-sessions {TRAIN_SESSIONS} scheduled-pairs {LIVE_PAIRS} writing-episode-base {WRITING_EPISODE_BASE}"
    );
    let grid_id = GridWorld::new(GRID_WSEED).id();
    let bandit_id = Bandit::new(FOREIGN_WSEED).id();
    println!("world-id grid {}", grid_id.to_hex());
    println!("world-id bandit {}", bandit_id.to_hex());

    const SPECS: [Spec; 8] = [
        Spec { id: "A", seed: 1, home: Home::Grid, learn: true, role: "DEV" },
        Spec { id: "B", seed: 2, home: Home::Grid, learn: true, role: "DEV" },
        Spec { id: "C", seed: 3, home: Home::Grid, learn: true, role: "DEV" },
        Spec { id: "D", seed: 4, home: Home::Bandit, learn: true, role: "FOREIGN" },
        Spec { id: "E", seed: 5, home: Home::Bandit, learn: true, role: "FOREIGN" },
        Spec { id: "F", seed: 6, home: Home::Bandit, learn: true, role: "FOREIGN" },
        Spec { id: "AF", seed: 11, home: Home::Grid, learn: false, role: "FROZEN-AUTHOR" },
        Spec { id: "BF", seed: 12, home: Home::Grid, learn: false, role: "FROZEN-AUTHOR" },
    ];

    let agents: Vec<Agent> = SPECS.iter().copied().map(train).collect();
    let live_dir = out_dir.join("live");
    fs::create_dir_all(&live_dir).expect("live dir");
    println!("## minds");
    dump_minds(&agents, &live_dir.join("minds.jsonl"));

    let mut writings: Vec<Writing> = Vec::new();
    for id in ["A", "B", "AF", "BF"] {
        let agent = agent_of(&agents, id);
        for i in 0..LIVE_PAIRS {
            writings.push(author_writing(agent, i));
        }
    }
    dump_writings(&writings, &live_dir.join("writings.jsonl"));
    let mut parse_failures = 0usize;
    let mut total_reasons = 0usize;
    println!("## writings");
    for w in &writings {
        parse_failures += w.parse_failures;
        total_reasons += w.reasons.len();
        if w.index < 2 || w.index + 1 == LIVE_PAIRS {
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
    println!("reasons-total {total_reasons} parse-failures {parse_failures}");

    let reading_world = world_id("reading", 0, &[]);
    let identity_before: Vec<Digest> = agents.iter().map(|a| a.mind.identity_digest()).collect();
    let mut rows = String::new();
    let mut trial: u32 = 0;
    let mut n_dev = 0usize;
    let mut n_frozen = 0usize;

    for picker_id in ["A", "B", "C", "D", "E", "F"] {
        let picker = agent_of(&agents, picker_id);
        for i in 0..LIVE_PAIRS {
            let cands = [writing_of(&writings, "A", i), writing_of(&writings, "B", i)];
            for order in [[0usize, 1], [1, 0]] {
                rows.push_str(&live_pick(
                    picker,
                    "dev-sibling",
                    "DEV",
                    cands,
                    order,
                    i,
                    trial,
                    &reading_world,
                ));
                rows.push('\n');
                trial += 1;
                n_dev += 1;
            }
        }
    }
    for picker_id in ["A", "B", "C"] {
        let picker = agent_of(&agents, picker_id);
        for i in 0..LIVE_PAIRS {
            let cands = [writing_of(&writings, "AF", i), writing_of(&writings, "BF", i)];
            for order in [[0usize, 1], [1, 0]] {
                rows.push_str(&live_pick(
                    picker,
                    "frozen-author-sibling",
                    "FROZEN-AUTHOR",
                    cands,
                    order,
                    i,
                    trial,
                    &reading_world,
                ));
                rows.push('\n');
                trial += 1;
                n_frozen += 1;
            }
        }
    }

    let identity_after: Vec<Digest> = agents.iter().map(|a| a.mind.identity_digest()).collect();
    fs::write(live_dir.join("rows.jsonl"), rows).expect("rows");
    println!("dev-sibling-picks {n_dev}");
    println!("frozen-author-picks {n_frozen}");
    println!(
        "picker-identity-stable {}",
        identity_before == identity_after
    );
    println!("rows {}", live_dir.join("rows.jsonl").display());
}

fn main() {
    let mut args: Vec<String> = std::env::args().skip(1).collect();
    if args.is_empty() {
        eprintln!("usage: recognition-v2 replay|live [--prereg PATH] [--out DIR]");
        std::process::exit(2);
    }
    let mode = args.remove(0);
    let (prereg, out) = parse_common(&args);
    match mode.as_str() {
        "replay" => run_replay(&prereg, &out),
        "live" => run_live(&prereg, &out),
        other => {
            eprintln!("unknown mode {other}");
            std::process::exit(2);
        }
    }
}
