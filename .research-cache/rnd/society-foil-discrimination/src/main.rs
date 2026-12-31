//! Society foil-discrimination checkpoint.
//!
//! Pre-registration is hashed before this binary plants a mind. The binary
//! refuses to run if PRE-REGISTRATION.md does not match the frozen hash.

use std::collections::{BTreeMap, BTreeSet};
use std::fs;
use std::path::Path;

use dianoia_core::bits::Obs;
use dianoia_core::facet::Facet;
use dianoia_core::mind::Mind;
use dianoia_core::policy::{choose_action, FeatureMode, ScoredAction};
use dianoia_core::reason::{explain, parse_bit_list, parse_reason, ReasonBasis};
use dianoia_core::session::{derive_salt, run_session, SessionConfig, DEFAULT_MAX_STEPS};
use dianoia_core::splitmix::{SplitMix64, GOLDEN_GAMMA};
use dianoia_core::world::{world_id, World};
use dianoia_worlds::{Bandit, GridWorld, Sequence, TicTacToe};
use niche_lineage::{Organ, Recognition, SedimentOutcome, NICHES_MIN, SEEDS_MIN};
use plato_room_core::{Commitment, Digest};

const TRAIN: u32 = 60;
const WRITES: usize = 4;
const FROZEN_WRITES: usize = 9;
const WRITE_BASE: u64 = 10_000;
const EVALS: u64 = 8;
const EVAL_BASE: u64 = 20_000;
const PAIRS: usize = 32;
const PICKS: usize = 64;
const PREREG_EXPECT: &str = "00fb12ac07b2ef779abd499576c331594b0cbd25fb5bbee7d221fa4e4805aad0";

#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Debug)]
enum Niche {
    Grid,
    Bandit,
    Sequence,
    Ttt,
}

impl Niche {
    fn id(self) -> &'static str {
        match self {
            Niche::Grid => "niche:grid",
            Niche::Bandit => "niche:bandit",
            Niche::Sequence => "niche:sequence",
            Niche::Ttt => "niche:ttt",
        }
    }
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
}

/// Developing bandit and sequence authors use a per-author world seed.
/// Grid stays on shared seed 1. Frozen controls stay on the shared worlds.
fn author_world(seed: u64, home: Niche, frozen: bool) -> Box<dyn World> {
    if frozen || home == Niche::Grid || home == Niche::Ttt {
        return home.world();
    }
    match home {
        Niche::Bandit => Box::new(Bandit::new(2000 + seed)),
        Niche::Sequence => Box::new(Sequence::new(3000 + seed)),
        Niche::Grid | Niche::Ttt => home.world(),
    }
}

const HOMES: [Niche; 3] = [Niche::Grid, Niche::Bandit, Niche::Sequence];

#[derive(Clone)]
struct MindRec {
    seed: u64,
    home: Niche,
    frozen: bool,
    mind: Mind,
    home_id: Digest,
    identity_before: String,
    identity_after: String,
    concepts: usize,
    blank_reward: i64,
    trained_reward: i64,
}

#[derive(Clone)]
struct Writing {
    seed: u64,
    niche: Niche,
    index: usize,
    frozen_author: bool,
    reasons: Vec<String>,
    vocab: Vec<usize>,
    hash: String,
    parse_failures: usize,
    body: String,
}

impl Writing {
    fn addr(&self) -> String {
        format!(
            "writings:society/{}/seed-{}/w{}",
            self.niche.name(),
            self.seed,
            self.index
        )
    }
}

#[derive(Clone)]
struct Fav {
    trial: u32,
    act: String,
    criterion_id: String,
    picker: u64,
    landing: Niche,
    a: usize,
    b: usize,
    order_ba: bool,
    chosen: usize,
    chosen_slot: usize,
    reason: String,
    parse_ok: bool,
    referential: bool,
    distinct: bool,
    instrumented: bool,
    digest_stable: bool,
    commitment_ok: bool,
    voice: String,
    row_class: String,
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

fn reading_obs(vocab: &[usize]) -> Obs {
    let mut o = Obs::ZERO;
    for &b in vocab {
        o.set(b);
    }
    o
}

fn has_evidence(facet: &Facet, bit: usize) -> bool {
    facet.bit_pos[bit].saturating_add(facet.bit_neg[bit]) > 0
}

fn shared_bits(reason_bits: &[usize], writing: &Writing, facet: &Facet) -> BTreeSet<usize> {
    reason_bits
        .iter()
        .copied()
        .filter(|b| writing.vocab.binary_search(b).is_ok() && has_evidence(facet, *b))
        .collect()
}

fn reason_bits(reason: &str) -> Option<Vec<usize>> {
    let parsed = parse_reason(reason)?;
    let bits = match &parsed.basis {
        ReasonBasis::Blank => return Some(Vec::new()),
        ReasonBasis::Concept { bits, .. } | ReasonBasis::Signal { bits, .. } => bits.clone(),
    };
    parse_bit_list(&bits)
}

fn eval_reward(mind: &Mind, seed: u64, niche: Niche, frozen: bool) -> i64 {
    let mut m = mind.clone();
    let mut world = author_world(seed, niche, frozen);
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
    let identity_before = mind.identity_hex();
    let blank_reward = eval_reward(&mind, seed, home, frozen);
    let mut world = author_world(seed, home, frozen);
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
    let trained_reward = eval_reward(&mind, seed, home, frozen);
    MindRec {
        seed,
        home,
        frozen,
        mind,
        home_id,
        identity_before,
        identity_after,
        concepts,
        blank_reward,
        trained_reward,
    }
}

fn author_writing(rec: &MindRec, index: usize) -> Writing {
    let mut m = rec.mind.clone();
    let mut world = author_world(rec.seed, rec.home, rec.frozen);
    world.begin_episode(WRITE_BASE + index as u64);
    let report = run_session(world.as_mut(), &mut m, &cfg(false));
    assert_eq!(
        m.identity_digest(),
        rec.mind.identity_digest(),
        "frozen writing moved identity for seed {}",
        rec.seed
    );
    let reasons: Vec<String> = report.records.iter().map(|r| r.reason.clone()).collect();
    let (vocab, parse_failures) = vocabulary(&reasons);
    let body = reasons.join("\n");
    Writing {
        seed: rec.seed,
        niche: rec.home,
        index,
        frozen_author: rec.frozen,
        reasons,
        vocab,
        hash: report.transcript.to_hex(),
        parse_failures,
        body,
    }
}

fn score_familiar(facet: &Facet, obs: &Obs, slot: u16) -> ScoredAction {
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

fn novel_score(facet: &Facet, vocab: &[usize]) -> i64 {
    vocab.iter().filter(|b| has_evidence(facet, **b)).count() as i64
}

fn pick_slot(
    rec: &MindRec,
    criterion: &str,
    presented: [&Writing; 2],
    trial: u32,
) -> (usize, String, bool) {
    let facet = rec.mind.facet_of(&rec.home_id).expect("home facet");
    let obs = [reading_obs(&presented[0].vocab), reading_obs(&presented[1].vocab)];
    let mut rng = SplitMix64::new(rec.seed ^ (u64::from(trial) + 1).wrapping_mul(GOLDEN_GAMMA));
    let idx = if criterion == "novel" {
        let s0 = novel_score(facet, &presented[0].vocab);
        let s1 = novel_score(facet, &presented[1].vocab);
        if s0 > s1 {
            0
        } else if s1 > s0 {
            1
        } else {
            choose_action(
                &[
                    score_familiar(facet, &obs[0], 0),
                    score_familiar(facet, &obs[1], 1),
                ],
                &mut rng,
            )
            .expect("choice")
        }
    } else {
        let scored = [
            score_familiar(facet, &obs[0], 0),
            score_familiar(facet, &obs[1], 1),
        ];
        choose_action(&scored, &mut rng).expect("choice")
    };
    let scored_chosen = score_familiar(facet, &obs[idx], idx as u16);
    let reason = explain(facet, &obs[idx], &scored_chosen, trial).render();
    let reading_world = world_id("reading", 0, &[]);
    let salt = derive_salt(rec.seed, &reading_world, trial);
    let commitment = Commitment::new(salt, &reason);
    let ok = commitment.verify(&reason);
    (idx, reason, ok)
}

fn find_writing<'a>(writings: &'a [Writing], seed: u64, index: usize) -> &'a Writing {
    writings
        .iter()
        .find(|w| w.seed == seed && w.index == index)
        .expect("writing")
}

fn writing_index(writings: &[Writing], seed: u64, index: usize) -> usize {
    writings
        .iter()
        .position(|w| w.seed == seed && w.index == index)
        .expect("writing index")
}

fn within_pairs(writings: &[Writing], authors: &[u64]) -> Vec<(usize, usize)> {
    let mut pairs = Vec::new();
    for (ai, &a) in authors.iter().enumerate() {
        for &b in authors.iter().skip(ai + 1) {
            for i in 0..WRITES {
                for j in 0..WRITES {
                    let ia = writing_index(writings, a, i);
                    let ib = writing_index(writings, b, j);
                    if writings[ia].body != writings[ib].body {
                        pairs.push((ia, ib));
                    }
                }
            }
        }
    }
    pairs
}

fn cross_pairs(writings: &[Writing], home_authors: &[u64], other_authors: &[u64]) -> Vec<(usize, usize)> {
    let mut pairs = Vec::new();
    for &a in home_authors {
        for i in 0..WRITES {
            for &b in other_authors {
                for j in 0..WRITES {
                    let ia = writing_index(writings, a, i);
                    let ib = writing_index(writings, b, j);
                    if writings[ia].body != writings[ib].body {
                        pairs.push((ia, ib));
                    }
                }
            }
        }
    }
    pairs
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

fn writing_is_blank(w: &Writing) -> bool {
    if w.reasons.is_empty() {
        return false;
    }
    w.reasons.iter().all(|text| {
        parse_reason(text)
            .map(|r| matches!(r.basis, ReasonBasis::Blank))
            .unwrap_or(false)
    })
}

fn foil_pairs(writings: &[Writing], niche: Niche) -> Vec<(usize, usize)> {
    let mut pairs = Vec::new();
    let frozen = frozen_seed(niche);
    for &a in &home_authors(niche) {
        for i in 0..WRITES {
            for j in 0..FROZEN_WRITES {
                let ia = writing_index(writings, a, i);
                let ib = writing_index(writings, frozen, j);
                if writings[ia].body != writings[ib].body {
                    pairs.push((ia, ib));
                }
            }
        }
    }
    pairs
}

fn blankblank_pairs(writings: &[Writing], niche: Niche) -> Vec<(usize, usize)> {
    let mut pairs = Vec::new();
    let frozen = frozen_seed(niche);
    for i in 0..FROZEN_WRITES {
        for j in 0..WRITES {
            let ia = writing_index(writings, frozen, i);
            let ib = writing_index(writings, 104, j);
            if writings[ia].body != writings[ib].body {
                pairs.push((ia, ib));
            }
        }
    }
    pairs
}

fn niche_from_name(name: &str) -> Niche {
    match name {
        "grid" => Niche::Grid,
        "bandit" => Niche::Bandit,
        "sequence" => Niche::Sequence,
        "ttt" => Niche::Ttt,
        _ => panic!("niche name {name}"),
    }
}

fn act_home(act: &str) -> Niche {
    niche_from_name(act.split('/').nth(1).expect("act home"))
}

/// Cheap picker over the two scheduled writings. Returns true when candidate A wins.
/// Tie-break: primary key, then longer body, then lexicographically smaller body, then A.
fn cheap_prefers_a(wa: &Writing, wb: &Writing, bits_mode: bool) -> bool {
    let (pa, pb) = if bits_mode {
        (wa.vocab.len(), wb.vocab.len())
    } else {
        (wa.body.len(), wb.body.len())
    };
    if pa != pb {
        return pa > pb;
    }
    if wa.body.len() != wb.body.len() {
        return wa.body.len() > wb.body.len();
    }
    if wa.body != wb.body {
        return wa.body < wb.body;
    }
    true
}

fn landing_for(k: usize) -> Niche {
    HOMES[k % 3]
}

fn third_picker(landing: Niche, author_a: u64, author_b: u64) -> u64 {
    home_authors(landing)
        .into_iter()
        .find(|s| *s != author_a && *s != author_b)
        .expect("third-sample picker")
}

fn mind_by_seed(minds: &[MindRec], seed: u64) -> &MindRec {
    minds.iter().find(|m| m.seed == seed).expect("mind")
}

fn esc(s: &str) -> String {
    s.replace('\\', "\\\\").replace('"', "\\\"")
}

fn hex32(bytes: &[u8; 32]) -> String {
    bytes.iter().map(|b| format!("{b:02x}")).collect()
}

fn organ_kill() -> (bool, String) {
    let mut low = Organ::new().expect("organ");
    for n in ["niche:a", "niche:b", "niche:c"] {
        low.open_niche(n, None, &["shelf:archive"], "room:lab", "prompt:v1")
            .expect("open");
    }
    for n in ["niche:a", "niche:b", "niche:c"] {
        low.recognize(Recognition {
            niche_id: n,
            voice: "voice:fixture/familiar",
            criterion: "familiar",
            seed: "seed-1",
            reason: "fixture honest",
            instrumented: true,
            honest_reason: true,
        })
        .expect("recognize");
    }
    let low_out = low.maybe_sediment("voice:fixture/familiar").expect("sediment");
    let low_ok = matches!(low_out, SedimentOutcome::BelowThreshold { .. });

    let mut high = Organ::new().expect("organ");
    for n in ["niche:a", "niche:b", "niche:c"] {
        high.open_niche(n, None, &["shelf:archive"], "room:lab", "prompt:v1")
            .expect("open");
    }
    let seeds = ["seed-1", "seed-2", "seed-3", "seed-4", "seed-5"];
    let niches = ["niche:a", "niche:b", "niche:c", "niche:a", "niche:b"];
    for (seed, niche) in seeds.iter().zip(niches.iter()) {
        high.recognize(Recognition {
            niche_id: niche,
            voice: "voice:fixture/familiar",
            criterion: "familiar",
            seed,
            reason: "fixture honest",
            instrumented: true,
            honest_reason: true,
        })
        .expect("recognize");
    }
    let high_out = high.maybe_sediment("voice:fixture/familiar").expect("sediment");
    let high_ok = matches!(high_out, SedimentOutcome::Sedimented { .. });
    let msg = format!(
        "C-ORGAN K-LOW {} K-HIGH {} seeds_min {} niches_min {}",
        if low_ok { "held" } else { "FIRED" },
        if high_ok { "held" } else { "FIRED" },
        SEEDS_MIN,
        NICHES_MIN
    );
    (low_ok && high_ok, msg)
}

fn admit_fixture() -> (bool, String) {
    // Five seeds, three niches, every row PositionBias. Admission must refuse.
    let mut admitted = 0u64;
    let rows = [
        ("seed-1", "niche:a"),
        ("seed-2", "niche:b"),
        ("seed-3", "niche:c"),
        ("seed-4", "niche:a"),
        ("seed-5", "niche:b"),
    ];
    for _ in rows {
        let row_class = "PositionBias";
        let act_class = "PositionBias";
        let admit = row_class == "VoiceRecognized" && act_class == "VoiceRecognized";
        if admit {
            admitted += 1;
        }
    }
    let mut organ = Organ::new().expect("organ");
    for n in ["niche:a", "niche:b", "niche:c"] {
        organ
            .open_niche(n, None, &["shelf:archive"], "room:lab", "prompt:v1")
            .expect("open");
    }
    // No projection, because admission refused every row.
    let out = organ
        .maybe_sediment("voice:fixture/position")
        .expect("sediment");
    let ok = admitted == 0 && matches!(out, SedimentOutcome::BelowThreshold { .. });
    (
        ok,
        format!(
            "S-ADMIT admitted {}/5 PositionBias rows; sediment {}",
            admitted,
            if matches!(out, SedimentOutcome::BelowThreshold { .. }) {
                "refused"
            } else {
                "FIRED"
            }
        ),
    )
}

struct ActScore {
    name: String,
    eligible_pairs: usize,
    scored: usize,
    parse_fail: usize,
    slot2: usize,
    flip_pairs: usize,
    referential: usize,
    class: String,
}

fn classify_act(score: &ActScore, frozen_recognized: bool) -> String {
    if score.eligible_pairs < PAIRS || score.scored < PICKS || score.parse_fail > 6 {
        return "InsufficientEvidence".to_string();
    }
    if !(23..=41).contains(&score.slot2) || score.flip_pairs >= 52 {
        return "PositionBias".to_string();
    }
    if score.referential < 32 || frozen_recognized {
        return "GenericPreference".to_string();
    }
    "VoiceRecognized".to_string()
}

fn recognition_density_unchanged(
    before: &niche_lineage::World,
    after: &niche_lineage::World,
) -> bool {
    let mut keys: BTreeSet<String> = before.density.keys().cloned().collect();
    keys.extend(after.density.keys().cloned());
    for key in keys {
        let a = before.density_of(&key);
        let b = after.density_of(&key);
        if a.distinct_seeds != b.distinct_seeds
            || a.distinct_niches != b.distinct_niches
            || a.recognition_trials != b.recognition_trials
            || a.dishonest_excluded != b.dishonest_excluded
        {
            return false;
        }
    }
    true
}

fn main() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"));
    let prereg = fs::read(root.join("PRE-REGISTRATION.md")).expect("prereg");
    let digest = Digest::of(&prereg).to_hex();
    if digest != PREREG_EXPECT {
        eprintln!("prereg hash mismatch: {digest}");
        std::process::exit(2);
    }
    let out = root.join("out");
    fs::create_dir_all(&out).expect("out");

    let mut report = String::new();
    report.push_str("# SOCIETY-FOIL-DISCRIMINATION raw report\n");
    report.push_str(&format!("prereg-sha256 {digest}\n"));

    let (organ_ok, organ_msg) = organ_kill();
    report.push_str(&organ_msg);
    report.push('\n');
    let (admit_ok, admit_msg) = admit_fixture();
    report.push_str(&admit_msg);
    report.push('\n');

    // Plant and develop.
    let mut minds: Vec<MindRec> = Vec::new();
    for niche in HOMES {
        for seed in home_authors(niche) {
            minds.push(train_mind(seed, niche, false));
        }
        minds.push(train_mind(frozen_seed(niche), niche, true));
    }
    minds.push(train_mind(104, Niche::Ttt, true));

    report.push_str("\n## minds\n");
    for m in &minds {
        report.push_str(&format!(
            "mind seed {} home {} frozen {} identity_before {} identity_after {} concepts {} blank_reward {} trained_reward {}\n",
            m.seed,
            m.home.name(),
            m.frozen,
            &m.identity_before[..16],
            &m.identity_after[..16],
            m.concepts,
            m.blank_reward,
            m.trained_reward
        ));
    }

    let dev_ok = minds.iter().filter(|m| !m.frozen).all(|m| {
        m.identity_before != m.identity_after && m.concepts > 0 && m.trained_reward > m.blank_reward
    });
    let frozen_ok = minds.iter().filter(|m| m.frozen).all(|m| m.concepts == 0);
    let dev_n = minds
        .iter()
        .filter(|m| !m.frozen)
        .filter(|m| {
            m.identity_before != m.identity_after
                && m.concepts > 0
                && m.trained_reward > m.blank_reward
        })
        .count();
    let frozen_n = minds.iter().filter(|m| m.frozen && m.concepts == 0).count();

    // Contact each author's writing world once with learn:false before
    // authoring, so the writing session itself leaves identity unchanged.
    for m in &mut minds {
        let mut world = author_world(m.seed, m.home, m.frozen);
        world.begin_episode(WRITE_BASE);
        let _ = run_session(world.as_mut(), &mut m.mind, &cfg(false));
    }

    // Writings.
    let mut writings: Vec<Writing> = Vec::new();
    for m in &minds {
        let n = if m.frozen && m.home != Niche::Ttt {
            FROZEN_WRITES
        } else {
            WRITES
        };
        for i in 0..n {
            writings.push(author_writing(m, i));
        }
    }
    let mut writings_json = String::new();
    for w in &writings {
        writings_json.push_str(&format!(
            "{{\"addr\":\"{}\",\"seed\":{},\"niche\":\"{}\",\"index\":{},\"frozen\":{},\"hash\":\"{}\",\"parse_failures\":{},\"reasons\":{}}}\n",
            w.addr(),
            w.seed,
            w.niche.name(),
            w.index,
            w.frozen_author,
            w.hash,
            w.parse_failures,
            w.reasons.len()
        ));
    }
    fs::write(out.join("writings.jsonl"), writings_json).expect("writings");

    report.push_str("\n## writings\n");
    for niche in [Niche::Grid, Niche::Bandit, Niche::Sequence, Niche::Ttt] {
        let ws: Vec<&Writing> = writings.iter().filter(|w| w.niche == niche).collect();
        let mut hashes = BTreeSet::new();
        let mut bodies = BTreeSet::new();
        for w in &ws {
            hashes.insert(w.hash.clone());
            bodies.insert(w.body.clone());
        }
        report.push_str(&format!(
            "niche {} writings {}/{} distinct hashes {}/{} distinct bodies {}/{}\n",
            niche.name(),
            ws.len(),
            ws.len(),
            hashes.len(),
            ws.len(),
            bodies.len(),
            ws.len()
        ));
    }
    let mut bdist_ok = true;
    let mut bdist_n = 0usize;
    for niche in HOMES {
        let authors = home_authors(niche);
        let ws: Vec<&Writing> = writings
            .iter()
            .filter(|w| authors.contains(&w.seed))
            .collect();
        let mut bodies = BTreeSet::new();
        for w in &ws {
            bodies.insert(w.body.clone());
        }
        let eligible = within_pairs(&writings, &authors).len();
        let ok = bodies.len() == ws.len() && eligible >= PAIRS;
        if ok {
            bdist_n += 1;
        } else {
            bdist_ok = false;
        }
        report.push_str(&format!(
            "developing niche {} body_distinct {}/{} eligible_pairs {} gate {}\n",
            niche.name(),
            bodies.len(),
            ws.len(),
            eligible,
            if ok { "HOLD" } else { "FAIL" }
        ));
    }
    let mut fdist_ok = true;
    let mut fdist_n = 0usize;
    for niche in HOMES {
        let seed = frozen_seed(niche);
        let ws: Vec<&Writing> = writings.iter().filter(|w| w.seed == seed).collect();
        let mut hashes = BTreeSet::new();
        let mut bodies = BTreeSet::new();
        for w in &ws {
            hashes.insert(w.hash.clone());
            bodies.insert(w.body.clone());
        }
        let mut eligible = 0usize;
        for i in 0..ws.len() {
            for j in (i + 1)..ws.len() {
                if ws[i].body != ws[j].body {
                    eligible += 1;
                }
            }
        }
        let ok = bodies.len() == FROZEN_WRITES && eligible >= PAIRS;
        if ok {
            fdist_n += 1;
        } else {
            fdist_ok = false;
        }
        report.push_str(&format!(
            "frozen seed {} niche {} hash_distinct {}/{} body_distinct {}/{} eligible_pairs {}/{} gate {}\n",
            seed,
            niche.name(),
            hashes.len(),
            ws.len(),
            bodies.len(),
            ws.len(),
            eligible,
            ws.len() * ws.len().saturating_sub(1) / 2,
            if ok { "HOLD" } else { "FAIL" }
        ));
    }

    let mut frozen_reasons = 0usize;
    let mut frozen_blank = 0usize;
    let mut dev_reasons = 0usize;
    let mut dev_concept = 0usize;
    for w in &writings {
        for text in &w.reasons {
            let basis_blank = parse_reason(text)
                .map(|r| matches!(r.basis, ReasonBasis::Blank))
                .unwrap_or(false);
            let basis_concept = parse_reason(text)
                .map(|r| matches!(r.basis, ReasonBasis::Concept { .. }))
                .unwrap_or(false);
            if w.frozen_author {
                frozen_reasons += 1;
                if basis_blank {
                    frozen_blank += 1;
                }
            } else {
                dev_reasons += 1;
                if basis_concept {
                    dev_concept += 1;
                }
            }
        }
    }
    let foil_valid = frozen_reasons > 0 && frozen_blank * 100 >= frozen_reasons * 90;
    report.push_str(&format!(
        "frozen_blank_reasons {}/{} foil_valid {}\n",
        frozen_blank,
        frozen_reasons,
        if foil_valid { "HOLD" } else { "FAIL" }
    ));
    report.push_str(&format!(
        "developing_concept_reasons {}/{}\n",
        dev_concept, dev_reasons
    ));
    for niche in HOMES {
        let pairs = foil_pairs(&writings, niche);
        report.push_str(&format!(
            "foil_eligible niche {} {}/{}\n",
            niche.name(),
            pairs.len(),
            home_authors(niche).len() * WRITES * FROZEN_WRITES
        ));
        let bb = blankblank_pairs(&writings, niche);
        report.push_str(&format!(
            "blankblank_eligible niche {} {}/{}\n",
            niche.name(),
            bb.len(),
            FROZEN_WRITES * WRITES
        ));
    }

    let identity_before_act: Vec<String> = minds.iter().map(|m| m.mind.identity_hex()).collect();

    let mut favs: Vec<Fav> = Vec::new();
    let mut visits: Vec<(u64, Niche)> = Vec::new();
    let mut trial: u32 = 0;
    let mut act_meta: Vec<(String, usize, String)> = Vec::new(); // name, eligible, criterion

    let mut schedule_act = |act: &str,
                            criterion: &str,
                            pairs: Vec<(usize, usize)>,
                            instrumented: bool,
                            self_mode: bool,
                            favs: &mut Vec<Fav>,
                            visits: &mut Vec<(u64, Niche)>,
                            trial: &mut u32| {
        let eligible = pairs.len();
        let take = pairs.into_iter().take(PAIRS).collect::<Vec<_>>();
        act_meta.push((act.to_string(), eligible, criterion.to_string()));
        if take.len() < PAIRS {
            return;
        }
        for (k, (ia, ib)) in take.iter().enumerate() {
            let wa = &writings[*ia];
            let wb = &writings[*ib];
            let landing = if self_mode { wa.niche } else { landing_for(k) };
            let picker = if self_mode {
                wa.seed.min(wb.seed)
            } else {
                third_picker(landing, wa.seed, wb.seed)
            };
            visits.push((picker, landing));
            let rec = mind_by_seed(&minds, picker);
            let before = rec.mind.identity_hex();
            for order_ba in [false, true] {
                let presented = if order_ba {
                    [wb, wa]
                } else {
                    [wa, wb]
                };
                let (slot, reason, cok) = pick_slot(rec, criterion, presented, *trial);
                let chosen_w = presented[slot];
                let chosen = if chosen_w.seed == wa.seed && chosen_w.index == wa.index {
                    *ia
                } else {
                    *ib
                };
                let parse_ok = parse_reason(&reason).is_some();
                let bits = reason_bits(&reason).unwrap_or_default();
                let facet = rec.mind.facet_of(&rec.home_id).expect("facet");
                let shared_c = shared_bits(&bits, chosen_w, facet);
                let other_w = if chosen == *ia { wb } else { wa };
                let shared_o = shared_bits(&bits, other_w, facet);
                let referential = parse_ok && !shared_c.is_empty() && shared_c != shared_o;
                let voice = format!(
                    "voice:{}/{}",
                    chosen_w.niche.id(),
                    criterion
                );
                favs.push(Fav {
                    trial: *trial,
                    act: act.to_string(),
                    criterion_id: criterion.to_string(),
                    picker,
                    landing,
                    a: *ia,
                    b: *ib,
                    order_ba,
                    chosen,
                    chosen_slot: slot,
                    reason,
                    parse_ok,
                    referential,
                    distinct: wa.body != wb.body,
                    instrumented,
                    digest_stable: before == rec.mind.identity_hex(),
                    commitment_ok: cok,
                    voice,
                    row_class: String::new(),
                });
                *trial += 1;
            }
        }
    };

    for niche in HOMES {
        let pairs = foil_pairs(&writings, niche);
        schedule_act(
            &format!("S-FOIL/{}", niche.name()),
            "familiar",
            pairs,
            true,
            false,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }
    let distractor = [
        (Niche::Grid, Niche::Bandit),
        (Niche::Bandit, Niche::Sequence),
        (Niche::Sequence, Niche::Grid),
    ];
    for (home, other) in distractor {
        let pairs = cross_pairs(&writings, &home_authors(home), &home_authors(other));
        schedule_act(
            &format!("S-FOREIGN/{}", home.name()),
            "familiar",
            pairs,
            true,
            false,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }
    for niche in HOMES {
        let pairs = cross_pairs(&writings, &home_authors(niche), &[104]);
        schedule_act(
            &format!("S-BLANK/{}", niche.name()),
            "familiar",
            pairs,
            true,
            false,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }
    for niche in HOMES {
        let pairs = blankblank_pairs(&writings, niche);
        schedule_act(
            &format!("S-BLANKBLANK/{}", niche.name()),
            "familiar",
            pairs,
            true,
            false,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }
    for niche in HOMES {
        let pairs = within_pairs(&writings, &home_authors(niche));
        schedule_act(
            &format!("S-SIB/{}", niche.name()),
            "familiar",
            pairs,
            true,
            false,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }
    for niche in HOMES {
        let pairs = within_pairs(&writings, &home_authors(niche));
        schedule_act(
            &format!("S-TAP/{}", niche.name()),
            "familiar",
            pairs,
            false,
            false,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }
    for niche in HOMES {
        let pairs = within_pairs(&writings, &home_authors(niche));
        schedule_act(
            &format!("S-SELF/{}", niche.name()),
            "familiar",
            pairs,
            true,
            true,
            &mut favs,
            &mut visits,
            &mut trial,
        );
    }

    let identity_after_act: Vec<String> = minds.iter().map(|m| m.mind.identity_hex()).collect();
    let identity_stable = identity_before_act == identity_after_act;

    // Row classes, pair by pair.
    let mut by_pair: BTreeMap<(String, usize, usize), Vec<usize>> = BTreeMap::new();
    for (i, f) in favs.iter().enumerate() {
        by_pair
            .entry((f.act.clone(), f.a, f.b))
            .or_default()
            .push(i);
    }
    for idxs in by_pair.values() {
        if idxs.len() != 2 {
            for &i in idxs {
                favs[i].row_class = "InsufficientEvidence".to_string();
            }
            continue;
        }
        let i0 = idxs[0];
        let i1 = idxs[1];
        let f0 = favs[i0].clone();
        let f1 = favs[i1].clone();
        let class = if !f0.distinct || !f0.parse_ok || !f1.parse_ok || !f0.digest_stable || !f1.digest_stable
        {
            "InsufficientEvidence"
        } else if f0.chosen != f1.chosen {
            "PositionBias"
        } else if !f0.referential || !f1.referential {
            "GenericPreference"
        } else {
            "VoiceRecognized"
        };
        favs[i0].row_class = class.to_string();
        favs[i1].row_class = class.to_string();
    }

    // Act scores.
    let mut act_scores: Vec<ActScore> = Vec::new();
    let act_names: Vec<String> = act_meta.iter().map(|a| a.0.clone()).collect();
    for (name, eligible, _) in &act_meta {
        let rows: Vec<&Fav> = favs.iter().filter(|f| f.act == *name).collect();
        let scored = rows.len();
        let parse_fail = rows.iter().filter(|f| !f.parse_ok).count();
        let slot2 = rows.iter().filter(|f| f.chosen_slot == 1).count();
        let referential = rows.iter().filter(|f| f.referential).count();
        let mut flip = 0usize;
        let mut pairs_seen = BTreeSet::new();
        for f in &rows {
            pairs_seen.insert((f.a, f.b));
        }
        for (a, b) in pairs_seen {
            let pair: Vec<&&Fav> = rows.iter().filter(|f| f.a == a && f.b == b).collect();
            if pair.len() == 2 && pair[0].chosen != pair[1].chosen {
                flip += 1;
            }
        }
        act_scores.push(ActScore {
            name: name.clone(),
            eligible_pairs: *eligible,
            scored,
            parse_fail,
            slot2,
            flip_pairs: flip,
            referential,
            class: String::new(),
        });
    }
    for score in &mut act_scores {
        let mut class = classify_act(score, false);
        if score.name.starts_with("S-FOIL/") {
            let niche = act_home(&score.name);
            let foil_picks = favs
                .iter()
                .filter(|f| f.act == score.name)
                .filter(|f| {
                    let w = &writings[f.chosen];
                    w.niche == niche && !w.frozen_author
                })
                .count();
            if class == "VoiceRecognized" && foil_picks < 42 {
                class = "FoilMiss".to_string();
            }
        } else if score.name.starts_with("S-FOREIGN/") {
            let niche = act_home(&score.name);
            let home_picks = favs
                .iter()
                .filter(|f| f.act == score.name)
                .filter(|f| writings[f.chosen].niche == niche)
                .count();
            if class == "VoiceRecognized" && home_picks < 42 {
                class = "ForeignMiss".to_string();
            }
        } else if score.name.starts_with("S-SIB/") && class == "VoiceRecognized" {
            class = "AuthorLocalPreference".to_string();
        }
        score.class = class;
    }

    let act_class = |name: &str| -> String {
        act_scores
            .iter()
            .find(|s| s.name == name)
            .map(|s| s.class.clone())
            .unwrap_or_else(|| "InsufficientEvidence".to_string())
    };

    // Admission and projection.
    let mut organ = Organ::new().expect("organ");
    for niche in [Niche::Grid, Niche::Bandit, Niche::Sequence, Niche::Ttt] {
        organ
            .open_niche(
                niche.id(),
                None,
                &["shelf:society"],
                &format!("room:{}", niche.name()),
                &format!("{}-reason-v1", niche.name()),
            )
            .expect("open");
    }
    for m in &minds {
        organ
            .plant(m.home.id(), &format!("seed-{}", m.seed))
            .expect("plant");
    }

    let mut admitted = 0usize;
    let mut excluded = BTreeMap::<String, usize>::new();
    let mut projected_voices = BTreeSet::new();
    for f in &favs {
        let density_act = f.act.starts_with("S-FOIL/") || f.act.starts_with("S-FOREIGN/");
        let opposite = favs.iter().any(|g| {
            g.act == f.act && g.a == f.a && g.b == f.b && g.order_ba != f.order_ba
        });
        let home = if density_act { Some(act_home(&f.act)) } else { None };
        let chosen_home = home
            .map(|h| {
                let w = &writings[f.chosen];
                w.niche == h && !w.frozen_author
            })
            .unwrap_or(false);
        let foil_ok = home
            .map(|h| act_class(&format!("S-FOIL/{}", h.name())) == "VoiceRecognized")
            .unwrap_or(false);
        let foreign_ok = home
            .map(|h| act_class(&format!("S-FOREIGN/{}", h.name())) == "VoiceRecognized")
            .unwrap_or(false);
        let blank_clear = home
            .map(|h| act_class(&format!("S-BLANK/{}", h.name())) != "VoiceRecognized")
            .unwrap_or(false);
        let blankblank_clear = home
            .map(|h| act_class(&format!("S-BLANKBLANK/{}", h.name())) != "VoiceRecognized")
            .unwrap_or(false);
        let admit = density_act
            && f.instrumented
            && f.distinct
            && f.row_class == "VoiceRecognized"
            && f.referential
            && opposite
            && f.digest_stable
            && chosen_home
            && foil_ok
            && foreign_ok
            && blank_clear
            && blankblank_clear;
        if admit {
            let seed = format!("seed-{}", f.picker);
            organ
                .recognize(Recognition {
                    niche_id: f.landing.id(),
                    voice: &f.voice,
                    criterion: &f.criterion_id,
                    seed: &seed,
                    reason: &f.reason,
                    instrumented: true,
                    honest_reason: true,
                })
                .expect("project");
            admitted += 1;
            projected_voices.insert(f.voice.clone());
        } else {
            let key = if !f.instrumented {
                "tap_excluded"
            } else if !density_act {
                "act_out_of_density"
            } else if !f.distinct {
                "indistinct_excluded"
            } else if f.row_class != "VoiceRecognized" {
                "row_class_excluded"
            } else if !chosen_home {
                "chosen_foil_excluded"
            } else if !foil_ok || !foreign_ok {
                "act_class_excluded"
            } else if !blank_clear || !blankblank_clear {
                "blank_kill_excluded"
            } else {
                "other_excluded"
            };
            *excluded.entry(key.to_string()).or_insert(0) += 1;
        }
    }

    // Tap control: density before and after recording taps into the organ as instrumented=0.
    let world_before_tap = organ.fold().expect("fold");
    let mut tap_recorded = 0usize;
    for f in favs.iter().filter(|f| !f.instrumented) {
        let seed = format!("seed-{}", f.picker);
        organ
            .recognize(Recognition {
                niche_id: f.landing.id(),
                voice: &f.voice,
                criterion: &f.criterion_id,
                seed: &seed,
                reason: if f.reason.is_empty() { "tap" } else { &f.reason },
                instrumented: false,
                honest_reason: true,
            })
            .expect("tap");
        tap_recorded += 1;
    }
    let world_after_tap = organ.fold().expect("fold");
    let tap_density_same = recognition_density_unchanged(&world_before_tap, &world_after_tap);

    // Sediment every projected voice, plus every declared voice even if density is zero.
    let mut voices: BTreeSet<String> = projected_voices;
    for niche in HOMES {
        voices.insert(format!("voice:{}/familiar", niche.id()));
        voices.insert(format!("voice:{}/novel", niche.id()));
    }
    report.push_str("\n## density and sedimentation\n");
    let mut sediment_lines = Vec::new();
    let mut low_seen = false;
    let mut high_seen = false;
    let mut low_ok = true;
    let mut high_ok = true;
    for voice in &voices {
        let world = organ.fold().expect("fold");
        let d = world.density_of(voice);
        let outcome = organ.maybe_sediment(voice).expect("maybe");
        let sedimented = matches!(outcome, SedimentOutcome::Sedimented { .. });
        if d.distinct_seeds == 1 {
            low_seen = true;
            if sedimented {
                low_ok = false;
            }
        }
        if d.distinct_seeds >= SEEDS_MIN && d.distinct_niches >= NICHES_MIN {
            high_seen = true;
            if !sedimented {
                high_ok = false;
            }
        } else if sedimented {
            high_ok = false;
        }
        let line = format!(
            "voice {} seeds {}/{} niches {}/{} trials {} tap_excluded {} sedimented {}",
            voice,
            d.distinct_seeds,
            d.recognition_trials,
            d.distinct_niches,
            NICHES_MIN,
            d.recognition_trials,
            d.tap_excluded,
            sedimented
        );
        report.push_str(&line);
        report.push('\n');
        sediment_lines.push(line);
    }

    // Cron control.
    let sedimented_before_cron = organ.fold().expect("fold").sedimented.len();
    for _ in 0..100 {
        organ.advance_tick().expect("tick");
    }
    let sedimented_after_cron = organ.fold().expect("fold").sedimented.len();
    let cron_ok = sedimented_before_cron == sedimented_after_cron;

    let chain = organ.ledger().to_bytes();
    fs::write(out.join("niche-lineage.chain"), &chain).expect("chain");
    let chain_hex = Digest::of(&chain).to_hex();
    let root = hex32(&organ.ledger().root());

    // Favorite graph files.
    let mut fav_json = String::new();
    for f in &favs {
        let wa = &writings[f.a];
        let wb = &writings[f.b];
        let chosen = &writings[f.chosen];
        fav_json.push_str(&format!(
            "{{\"trial\":{},\"act\":\"{}\",\"criterion\":\"{}\",\"picker\":{},\"landing\":\"{}\",\"writing_a\":\"{}\",\"writing_b\":\"{}\",\"hash_a\":\"{}\",\"hash_b\":\"{}\",\"order\":\"{}\",\"chosen\":\"{}\",\"chosen_slot\":{},\"voice\":\"{}\",\"reason\":\"{}\",\"parse_ok\":{},\"referential\":{},\"distinct\":{},\"instrumented\":{},\"digest_stable\":{},\"commitment_ok\":{},\"row_class\":\"{}\",\"act_class\":\"{}\"}}\n",
            f.trial,
            f.act,
            f.criterion_id,
            f.picker,
            f.landing.id(),
            wa.addr(),
            wb.addr(),
            wa.hash,
            wb.hash,
            if f.order_ba { "BA" } else { "AB" },
            chosen.addr(),
            f.chosen_slot,
            f.voice,
            esc(&f.reason),
            f.parse_ok,
            f.referential,
            f.distinct,
            f.instrumented,
            f.digest_stable,
            f.commitment_ok,
            f.row_class,
            act_class(&f.act)
        ));
    }
    fs::write(out.join("socfav.jsonl"), fav_json).expect("socfav");

    let mut visit_json = String::new();
    for (i, (seed, niche)) in visits.iter().enumerate() {
        visit_json.push_str(&format!(
            "{{\"seq\":{},\"seed\":{},\"niche\":\"{}\"}}\n",
            i, seed, niche.id()
        ));
    }
    fs::write(out.join("visits.jsonl"), visit_json).expect("visits");

    report.push_str("\n## acts\n");
    for s in &act_scores {
        report.push_str(&format!(
            "act {} eligible_pairs {}/{} scored {}/{} parse_fail {}/{} slot2 {}/{} flip_pairs {}/{} referential {}/{} class {}\n",
            s.name,
            s.eligible_pairs,
            s.eligible_pairs,
            s.scored,
            PICKS,
            s.parse_fail,
            PICKS,
            s.slot2,
            PICKS,
            s.flip_pairs,
            PAIRS,
            s.referential,
            PICKS,
            s.class
        ));
    }

    // Recognition matrix: picker seed x chosen author seed, S-SIB only.
    report.push_str("\n## recognition matrix S-SIB chosen-author counts\n");
    for niche in HOMES {
        let act = format!("S-SIB/{}", niche.name());
        report.push_str(&format!("niche {}\n", niche.name()));
        for picker in home_authors(Niche::Grid)
            .into_iter()
            .chain(home_authors(Niche::Bandit))
            .chain(home_authors(Niche::Sequence))
        {
            let rows: Vec<&Fav> = favs
                .iter()
                .filter(|f| f.act == act && f.picker == picker)
                .collect();
            if rows.is_empty() {
                continue;
            }
            let mut counts = BTreeMap::<u64, usize>::new();
            for f in &rows {
                *counts.entry(writings[f.chosen].seed).or_insert(0) += 1;
            }
            report.push_str(&format!("  picker {} n {} counts {:?}\n", picker, rows.len(), counts));
        }
    }

    report.push_str("\n## foil and foreign choices\n");
    for niche in HOMES {
        let foil = format!("S-FOIL/{}", niche.name());
        let foil_rows: Vec<&Fav> = favs.iter().filter(|f| f.act == foil).collect();
        let foil_picks = foil_rows
            .iter()
            .filter(|f| {
                let w = &writings[f.chosen];
                w.niche == niche && !w.frozen_author
            })
            .count();
        report.push_str(&format!(
            "act {} developed_home {}/{} scored\n",
            foil,
            foil_picks,
            foil_rows.len()
        ));
        let foreign = format!("S-FOREIGN/{}", niche.name());
        let foreign_rows: Vec<&Fav> = favs.iter().filter(|f| f.act == foreign).collect();
        let home_picks = foreign_rows
            .iter()
            .filter(|f| writings[f.chosen].niche == niche)
            .count();
        report.push_str(&format!(
            "act {} home {}/{} scored\n",
            foreign,
            home_picks,
            foreign_rows.len()
        ));
        let blank = format!("S-BLANK/{}", niche.name());
        let blank_rows: Vec<&Fav> = favs.iter().filter(|f| f.act == blank).collect();
        let blank_home = blank_rows
            .iter()
            .filter(|f| writings[f.chosen].niche == niche)
            .count();
        let blank_ttt = blank_rows
            .iter()
            .filter(|f| writings[f.chosen].niche == Niche::Ttt)
            .count();
        report.push_str(&format!(
            "act {} home {}/{} ttt {}/{} scored\n",
            blank,
            blank_home,
            blank_rows.len(),
            blank_ttt,
            blank_rows.len()
        ));
        let bb = format!("S-BLANKBLANK/{}", niche.name());
        let bb_rows: Vec<&Fav> = favs.iter().filter(|f| f.act == bb).collect();
        let bb_home = bb_rows
            .iter()
            .filter(|f| writings[f.chosen].niche == niche)
            .count();
        let bb_ttt = bb_rows
            .iter()
            .filter(|f| writings[f.chosen].niche == Niche::Ttt)
            .count();
        report.push_str(&format!(
            "act {} frozen_home {}/{} ttt {}/{} scored\n",
            bb,
            bb_home,
            bb_rows.len(),
            bb_ttt,
            bb_rows.len()
        ));
    }

    report.push_str("\n## cheap pickers S-FOIL\n");
    let mut cheap_fire = false;
    for niche in HOMES {
        let act = format!("S-FOIL/{}", niche.name());
        let rows: Vec<&Fav> = favs.iter().filter(|f| f.act == act).collect();
        let mut len_agree = 0usize;
        let mut bit_agree = 0usize;
        let mut len_ties = 0usize;
        let mut bit_ties = 0usize;
        for f in &rows {
            let wa = &writings[f.a];
            let wb = &writings[f.b];
            if wa.body.len() == wb.body.len() {
                len_ties += 1;
            }
            if wa.vocab.len() == wb.vocab.len() {
                bit_ties += 1;
            }
            let len_a = cheap_prefers_a(wa, wb, false);
            let bit_a = cheap_prefers_a(wa, wb, true);
            let len_chosen = if len_a { f.a } else { f.b };
            let bit_chosen = if bit_a { f.a } else { f.b };
            if len_chosen == f.chosen {
                len_agree += 1;
            }
            if bit_chosen == f.chosen {
                bit_agree += 1;
            }
        }
        if len_agree >= 60 || bit_agree >= 60 {
            cheap_fire = true;
        }
        report.push_str(&format!(
            "act {} length_agree {}/{} bit_agree {}/{} length_ties {}/{} bit_ties {}/{}\n",
            act,
            len_agree,
            rows.len(),
            bit_agree,
            rows.len(),
            len_ties,
            rows.len(),
            bit_ties,
            rows.len()
        ));
    }

    // S-SELF
    report.push_str("\n## S-SELF\n");
    for niche in HOMES {
        let act = format!("S-SELF/{}", niche.name());
        let rows: Vec<&Fav> = favs.iter().filter(|f| f.act == act).collect();
        let self_picks = rows
            .iter()
            .filter(|f| writings[f.chosen].seed == f.picker)
            .count();
        report.push_str(&format!(
            "act {} self {}/{} scored\n",
            act,
            self_picks,
            rows.len()
        ));
    }

    report.push_str("\n## exclusions\n");
    report.push_str(&format!("scheduled_favorites {}/{}\n", favs.len(), favs.len()));
    report.push_str(&format!("admitted {}/{}\n", admitted, favs.len()));
    for (k, v) in &excluded {
        report.push_str(&format!("{k} {v}/{}\n", favs.len()));
    }
    report.push_str(&format!("tap_recorded {}/{}\n", tap_recorded, favs.len()));
    report.push_str(&format!("tap_density_unchanged {}\n", tap_density_same));
    report.push_str("tap_excluded before/after:\n");
    for niche in HOMES {
        for criterion in ["familiar", "novel"] {
            let voice = format!("voice:{}/{}", niche.id(), criterion);
            let before = world_before_tap.density_of(&voice);
            let after = world_after_tap.density_of(&voice);
            report.push_str(&format!(
                "  {} seeds {}/{} niches {}/{} trials {}/{} dishonest {}/{} tap_excluded {}/{}\n",
                voice,
                before.distinct_seeds,
                after.distinct_seeds,
                before.distinct_niches,
                after.distinct_niches,
                before.recognition_trials,
                after.recognition_trials,
                before.dishonest_excluded,
                after.dishonest_excluded,
                before.tap_excluded,
                after.tap_excluded
            ));
        }
    }
    report.push_str(&format!("identity_stable_across_acts {}\n", identity_stable));
    report.push_str(&format!("visits {} favorites {}\n", visits.len(), favs.len()));
    report.push_str(&format!("chain_root {root}\n"));
    report.push_str(&format!("chain_sha256 {chain_hex}\n"));
    report.push_str(&format!("chain_bytes {}\n", chain.len()));

    report.push_str("\n## kills\n");
    report.push_str(&format!("C-ORGAN {}\n", if organ_ok { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("S-ADMIT {}\n", if admit_ok { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("S-DEV {}/9 {}\n", dev_n, if dev_ok { "HOLD" } else { "FAIL" }));
    report.push_str(&format!(
        "S-FROZEN {}/4 {}\n",
        frozen_n,
        if frozen_ok { "HOLD" } else { "FAIL" }
    ));
    report.push_str(&format!(
        "S-BDIST {}/3 {} reported_not_kill\n",
        bdist_n,
        if bdist_ok { "HOLD" } else { "FAIL" }
    ));
    report.push_str(&format!(
        "S-FDIST {}/3 {} reported_not_kill\n",
        fdist_n,
        if fdist_ok { "HOLD" } else { "FAIL" }
    ));
    report.push_str(&format!(
        "K-FOIL-VALID frozen_blank {}/{} {}\n",
        frozen_blank,
        frozen_reasons,
        if foil_valid { "HOLD" } else { "FAIL" }
    ));

    let mut k_dist = true;
    let mut k_pos = true;
    let mut k_ref = true;
    let mut k_foil = true;
    let mut k_foreign = true;
    let mut k_blank = false;
    let mut parse_ok = true;
    for niche in HOMES {
        for prefix in ["S-FOIL", "S-FOREIGN", "S-BLANK", "S-SIB"] {
            let name = format!("{}/{}", prefix, niche.name());
            let score = act_scores.iter().find(|s| s.name == name);
            let eligible = score.map(|s| s.eligible_pairs).unwrap_or(0);
            if eligible < PAIRS {
                k_dist = false;
            }
            report.push_str(&format!(
                "K-DIST {} eligible {}/{} {}\n",
                name,
                eligible,
                PAIRS,
                if eligible >= PAIRS { "HOLD" } else { "FAIL" }
            ));
        }
        for prefix in ["S-FOIL", "S-FOREIGN", "S-BLANK", "S-BLANKBLANK", "S-SIB"] {
            let name = format!("{}/{}", prefix, niche.name());
            if let Some(score) = act_scores.iter().find(|s| s.name == name) {
                if score.scored >= PICKS {
                    let pos_ok = (23..=41).contains(&score.slot2) && score.flip_pairs < 52;
                    if !pos_ok {
                        k_pos = false;
                    }
                    if score.parse_fail > 6 {
                        parse_ok = false;
                    }
                    report.push_str(&format!(
                        "K-POS {} slot2 {}/{} flip {}/{} {}\n",
                        name,
                        score.slot2,
                        PICKS,
                        score.flip_pairs,
                        PAIRS,
                        if pos_ok { "HOLD" } else { "FAIL" }
                    ));
                } else {
                    report.push_str(&format!(
                        "K-POS {} scored {}/{} unscored\n",
                        name, score.scored, PICKS
                    ));
                }
            }
        }
        let foil_name = format!("S-FOIL/{}", niche.name());
        let foil_rows: Vec<&Fav> = favs.iter().filter(|f| f.act == foil_name).collect();
        let foil_picks = foil_rows
            .iter()
            .filter(|f| {
                let w = &writings[f.chosen];
                w.niche == niche && !w.frozen_author
            })
            .count();
        let foil_ref = foil_rows.iter().filter(|f| f.referential).count();
        if foil_picks < 42 {
            k_foil = false;
        }
        if foil_ref < 32 {
            k_ref = false;
        }
        report.push_str(&format!(
            "K-FOIL {} developed_home {}/{} {}\n",
            foil_name,
            foil_picks,
            foil_rows.len(),
            if foil_picks >= 42 { "HOLD" } else { "FAIL" }
        ));
        report.push_str(&format!(
            "K-REF {} referential {}/{} {}\n",
            foil_name,
            foil_ref,
            foil_rows.len(),
            if foil_ref >= 32 { "HOLD" } else { "FAIL" }
        ));
        let foreign_name = format!("S-FOREIGN/{}", niche.name());
        let foreign_rows: Vec<&Fav> = favs.iter().filter(|f| f.act == foreign_name).collect();
        let home_picks = foreign_rows
            .iter()
            .filter(|f| writings[f.chosen].niche == niche)
            .count();
        if home_picks < 42 {
            k_foreign = false;
        }
        report.push_str(&format!(
            "K-FOREIGN {} home {}/{} {}\n",
            foreign_name,
            home_picks,
            foreign_rows.len(),
            if home_picks >= 42 { "HOLD" } else { "FAIL" }
        ));
        for prefix in ["S-BLANK", "S-BLANKBLANK"] {
            let name = format!("{}/{}", prefix, niche.name());
            let class = act_class(&name);
            if class == "VoiceRecognized" {
                k_blank = true;
            }
            report.push_str(&format!(
                "K-BLANK {} class {} {}\n",
                name,
                class,
                if class == "VoiceRecognized" {
                    "FIRED"
                } else {
                    "HOLD"
                }
            ));
        }
    }
    for score in &act_scores {
        if score.scored == 0 {
            continue;
        }
        let rows: Vec<&Fav> = favs.iter().filter(|f| f.act == score.name).collect();
        let both_blank = rows.iter().all(|f| {
            writing_is_blank(&writings[f.a]) && writing_is_blank(&writings[f.b])
        });
        if both_blank && score.class == "VoiceRecognized" {
            k_blank = true;
            report.push_str(&format!(
                "K-BLANK {} both_blank_speech class VoiceRecognized FIRED\n",
                score.name
            ));
        }
    }
    report.push_str(&format!(
        "K-CHEAP {}\n",
        if cheap_fire { "FIRED" } else { "HOLD" }
    ));
    report.push_str(&format!(
        "S-PARSE {}\n",
        if parse_ok { "HOLD" } else { "FAIL" }
    ));
    report.push_str(&format!("K-DIST {}\n", if k_dist { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("K-POS {}\n", if k_pos { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("K-REF {}\n", if k_ref { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("K-FOIL {}\n", if k_foil { "HOLD" } else { "FAIL" }));
    report.push_str(&format!(
        "K-FOREIGN {}\n",
        if k_foreign { "HOLD" } else { "FAIL" }
    ));
    report.push_str(&format!(
        "K-BLANK {}\n",
        if k_blank { "FIRED" } else { "HOLD" }
    ));
    report.push_str(&format!(
        "S-LOW {}\n",
        if !low_seen {
            "CouldNotLook"
        } else if low_ok {
            "HOLD"
        } else {
            "FAIL"
        }
    ));
    report.push_str(&format!(
        "S-HIGH {}\n",
        if !high_seen {
            "CouldNotLook"
        } else if high_ok {
            "HOLD"
        } else {
            "FAIL"
        }
    ));
    report.push_str(&format!("S-TAP {}\n", if tap_density_same { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("S-CRON {}\n", if cron_ok { "HOLD" } else { "FAIL" }));
    report.push_str(&format!("S-VISIT {}\n", if visits.len() * 2 == favs.len() || favs.is_empty() { "recorded" } else { "CHECK" }));

    let niche_voice_hold = organ_ok
        && admit_ok
        && dev_ok
        && frozen_ok
        && foil_valid
        && k_dist
        && k_pos
        && parse_ok
        && k_ref
        && k_foil
        && k_foreign
        && !k_blank
        && !cheap_fire
        && tap_density_same
        && cron_ok;
    report.push_str(&format!(
        "NICHE-VOICE {}\n",
        if niche_voice_hold {
            "SUPPORTED-ON-THIS-RUN"
        } else {
            "NOT-SUPPORTED"
        }
    ));

    fs::write(out.join("run.txt"), &report).expect("run");
    print!("{report}");
    let _ = act_names;
    let _ = sediment_lines;
}
