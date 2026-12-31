//! Writing-distinctness diagnosis: grammar, development length, and niche.
//!
//! The binary refuses to plant unless PRE-REGISTRATION.md matches the frozen hash.

use std::collections::{BTreeSet, HashMap};
use std::fs;
use std::path::Path;

use dianoia_core::mind::Mind;
use dianoia_core::policy::FeatureMode;
use dianoia_core::reason::{parse_bit_list, parse_reason, ReasonBasis};
use dianoia_core::session::{run_session, SessionConfig, DEFAULT_MAX_STEPS};
use dianoia_core::world::World;
use dianoia_worlds::{Bandit, GridWorld, Sequence, TicTacToe};
use plato_room_core::Digest;

const WRITES: usize = 4;
const WRITE_BASE: u64 = 10_000;
const PREREG_EXPECT: &str = "ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de";
const LENGTHS: [u32; 4] = [0, 10, 60, 200];
const FROZEN_LENGTHS: [u32; 3] = [0, 60, 200];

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
    fn shared_world(self) -> Box<dyn World> {
        match self {
            Niche::Grid => Box::new(GridWorld::new(1)),
            Niche::Bandit => Box::new(Bandit::new(7)),
            Niche::Sequence => Box::new(Sequence::new(1)),
            Niche::Ttt => Box::new(TicTacToe::new()),
        }
    }
    fn seeded_world(self, seed: u64) -> Box<dyn World> {
        match self {
            Niche::Grid => Box::new(GridWorld::new(seed)),
            Niche::Bandit => Box::new(Bandit::new(seed)),
            Niche::Sequence => Box::new(Sequence::new(seed)),
            Niche::Ttt => Box::new(TicTacToe::new()),
        }
    }
}

struct MindSpec {
    seed: u64,
    home: Niche,
    frozen: bool,
}

struct Writing {
    probe: &'static str,
    length: u32,
    seed: u64,
    niche: Niche,
    frozen: bool,
    index: usize,
    hash: String,
    body: String,
    concepts: usize,
    blank: usize,
    concept: usize,
    signal: usize,
    bits: Vec<String>,
}

fn cfg(learn: bool) -> SessionConfig {
    SessionConfig {
        max_steps: DEFAULT_MAX_STEPS,
        mode: FeatureMode::Exact,
        learn,
    }
}

fn specs() -> Vec<MindSpec> {
    let mut out = Vec::new();
    for seed in 1..=3 {
        out.push(MindSpec {
            seed,
            home: Niche::Grid,
            frozen: false,
        });
    }
    out.push(MindSpec {
        seed: 101,
        home: Niche::Grid,
        frozen: true,
    });
    for seed in 4..=6 {
        out.push(MindSpec {
            seed,
            home: Niche::Bandit,
            frozen: false,
        });
    }
    out.push(MindSpec {
        seed: 102,
        home: Niche::Bandit,
        frozen: true,
    });
    for seed in 7..=9 {
        out.push(MindSpec {
            seed,
            home: Niche::Sequence,
            frozen: false,
        });
    }
    out.push(MindSpec {
        seed: 103,
        home: Niche::Sequence,
        frozen: true,
    });
    out.push(MindSpec {
        seed: 104,
        home: Niche::Ttt,
        frozen: true,
    });
    out
}

fn world_for(spec: &MindSpec, worldseed: bool) -> Box<dyn World> {
    if !worldseed {
        return spec.home.shared_world();
    }
    let seed = match spec.home {
        Niche::Grid => 1000 + spec.seed,
        Niche::Bandit => 2000 + spec.seed,
        Niche::Sequence => 3000 + spec.seed,
        Niche::Ttt => 0,
    };
    spec.home.seeded_world(seed)
}

fn train(spec: &MindSpec, length: u32, worldseed: bool) -> Mind {
    let mut mind = Mind::blank(spec.seed);
    let learn = !spec.frozen;
    let mut world = world_for(spec, worldseed);
    for s in 0..length {
        world.begin_episode(u64::from(s));
        let _ = run_session(world.as_mut(), &mut mind, &cfg(learn));
    }
    // First contact with the writing world happens before authoring.
    let mut warm = world_for(spec, worldseed);
    warm.begin_episode(WRITE_BASE);
    let _ = run_session(warm.as_mut(), &mut mind, &cfg(false));
    mind
}

fn classify_reason(reason: &str) -> (&'static str, Vec<String>) {
    let Some(parsed) = parse_reason(reason) else {
        return ("other", Vec::new());
    };
    match parsed.basis {
        ReasonBasis::Blank => ("blank", Vec::new()),
        ReasonBasis::Concept { bits, .. } => ("concept", bit_tokens(&bits)),
        ReasonBasis::Signal { bits, .. } => ("signal", bit_tokens(&bits)),
    }
}

fn bit_tokens(bits: &str) -> Vec<String> {
    if bits.is_empty() {
        return Vec::new();
    }
    bits.split(',').map(|s| s.to_string()).collect()
}

fn author(
    probe: &'static str,
    length: u32,
    spec: &MindSpec,
    mind: &Mind,
    worldseed: bool,
) -> Vec<Writing> {
    let mut writings = Vec::new();
    let home_id = world_for(spec, worldseed).id();
    let concepts = mind.facet_of(&home_id).map(|f| f.concepts.len()).unwrap_or(0);
    for i in 0..WRITES {
        let mut m = mind.clone();
        let mut world = world_for(spec, worldseed);
        world.begin_episode(WRITE_BASE + i as u64);
        let report = run_session(world.as_mut(), &mut m, &cfg(false));
        assert_eq!(
            m.identity_digest(),
            mind.identity_digest(),
            "writing moved identity seed {} probe {probe}",
            spec.seed
        );
        let mut blank = 0usize;
        let mut concept = 0usize;
        let mut signal = 0usize;
        let mut bits = BTreeSet::new();
        let mut reasons = Vec::new();
        for rec in &report.records {
            reasons.push(rec.reason.clone());
            let (kind, toks) = classify_reason(&rec.reason);
            match kind {
                "blank" => blank += 1,
                "concept" => concept += 1,
                "signal" => signal += 1,
                _ => {}
            }
            for t in toks {
                bits.insert(t);
            }
            let _ = parse_bit_list;
        }
        writings.push(Writing {
            probe,
            length,
            seed: spec.seed,
            niche: spec.home,
            frozen: spec.frozen,
            index: i,
            hash: report.transcript.to_hex(),
            body: reasons.join("\n"),
            concepts,
            blank,
            concept,
            signal,
            bits: bits.into_iter().collect(),
        });
    }
    writings
}

fn jaccard(a: &[String], b: &[String]) -> (bool, f64) {
    let sa: BTreeSet<_> = a.iter().cloned().collect();
    let sb: BTreeSet<_> = b.iter().cloned().collect();
    let inter = sa.intersection(&sb).count();
    let union = sa.union(&sb).count();
    let eq = sa == sb;
    let jac = if union == 0 {
        1.0
    } else {
        inter as f64 / union as f64
    };
    (eq, jac)
}

fn summarize(report: &mut String, title: &str, rows: &[Writing]) {
    report.push_str(&format!("\n## {title}\n"));
    let mut niches: Vec<&str> = rows.iter().map(|w| w.niche.name()).collect();
    niches.sort();
    niches.dedup();
    for niche in niches {
        let group: Vec<&Writing> = rows.iter().filter(|w| w.niche.name() == niche).collect();
        let n = group.len();
        let hash_n = group.iter().map(|w| w.hash.as_str()).collect::<BTreeSet<_>>().len();
        let body_n = group.iter().map(|w| w.body.as_str()).collect::<BTreeSet<_>>().len();
        let reasons: usize = group.iter().map(|w| w.blank + w.concept + w.signal).sum();
        let blank: usize = group.iter().map(|w| w.blank).sum();
        let concept: usize = group.iter().map(|w| w.concept).sum();
        let signal: usize = group.iter().map(|w| w.signal).sum();
        let mut pairs = 0usize;
        let mut eq = 0usize;
        let mut jac_sum = 0.0;
        for i in 0..group.len() {
            for j in (i + 1)..group.len() {
                let (same, jac) = jaccard(&group[i].bits, &group[j].bits);
                pairs += 1;
                if same {
                    eq += 1;
                }
                jac_sum += jac;
            }
        }
        let mean = if pairs == 0 { 0.0 } else { jac_sum / pairs as f64 };
        let mut body_groups: HashMap<&str, usize> = HashMap::new();
        for w in &group {
            *body_groups.entry(w.body.as_str()).or_insert(0) += 1;
        }
        let dup_groups = body_groups.values().filter(|c| **c > 1).count();
        report.push_str(&format!(
            "niche {niche} writings {n}/{n} hash_distinct {hash_n}/{n} body_distinct {body_n}/{n} blank {blank}/{reasons} concept {concept}/{reasons} signal {signal}/{reasons} bitset_equal {eq}/{pairs} mean_jaccard_milli {} dup_body_groups {dup_groups}\n",
            (mean * 1000.0).round() as i64
        ));
        let mut seeds: Vec<u64> = group.iter().map(|w| w.seed).collect();
        seeds.sort();
        seeds.dedup();
        for seed in seeds {
            let mine: Vec<&&Writing> = group.iter().filter(|w| w.seed == seed).collect();
            let hn = mine.iter().map(|w| w.hash.as_str()).collect::<BTreeSet<_>>().len();
            let bn = mine.iter().map(|w| w.body.as_str()).collect::<BTreeSet<_>>().len();
            let concepts = mine[0].concepts;
            report.push_str(&format!(
                "  seed {seed} concepts {concepts} hash_distinct {hn}/{} body_distinct {bn}/{} bits {}\n",
                mine.len(),
                mine.len(),
                mine[0].bits.join(",")
            ));
        }
    }
}

fn emit_json(rows: &[Writing]) -> String {
    let mut out = String::new();
    for w in rows {
        let bits = w
            .bits
            .iter()
            .map(|b| format!("\"{b}\""))
            .collect::<Vec<_>>()
            .join(",");
        let body = w.body.replace('\\', "\\\\").replace('"', "\\\"").replace('\n', "\\n");
        out.push_str(&format!(
            "{{\"probe\":\"{}\",\"length\":{},\"seed\":{},\"niche\":\"{}\",\"frozen\":{},\"index\":{},\"hash\":\"{}\",\"concepts\":{},\"blank\":{},\"concept\":{},\"signal\":{},\"bits\":[{}],\"body\":\"{}\"}}\n",
            w.probe,
            w.length,
            w.seed,
            w.niche.name(),
            w.frozen,
            w.index,
            w.hash,
            w.concepts,
            w.blank,
            w.concept,
            w.signal,
            bits,
            body
        ));
    }
    out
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
    report.push_str("# writing-distinctness diagnosis raw report\n");
    report.push_str(&format!("prereg-sha256 {digest}\n"));

    let all_specs = specs();
    let mut all_rows: Vec<Writing> = Vec::new();

    // D-GRAMMAR: train 0, all 13 minds, shared worlds.
    let mut grammar = Vec::new();
    for spec in &all_specs {
        let mind = train(spec, 0, false);
        grammar.extend(author("D-GRAMMAR", 0, spec, &mind, false));
    }
    summarize(&mut report, "D-GRAMMAR train 0", &grammar);
    all_rows.extend(grammar);

    // D-LENGTH: developing minds, shared worlds.
    for length in LENGTHS {
        let mut rows = Vec::new();
        for spec in all_specs.iter().filter(|s| !s.frozen) {
            let mind = train(spec, length, false);
            rows.extend(author("D-LENGTH", length, spec, &mind, false));
        }
        summarize(&mut report, &format!("D-LENGTH train {length}"), &rows);
        all_rows.extend(rows);
    }

    // D-FROZEN-LENGTH
    for length in FROZEN_LENGTHS {
        let mut rows = Vec::new();
        for spec in all_specs.iter().filter(|s| s.frozen) {
            let mind = train(spec, length, false);
            rows.extend(author("D-FROZEN-LENGTH", length, spec, &mind, false));
        }
        summarize(&mut report, &format!("D-FROZEN-LENGTH train {length}"), &rows);
        all_rows.extend(rows);
    }

    // D-WORLDSEED: developing minds, per-author world seeds, train 60.
    let mut worldseed_rows = Vec::new();
    for spec in all_specs.iter().filter(|s| !s.frozen) {
        let mind = train(spec, 60, true);
        worldseed_rows.extend(author("D-WORLDSEED", 60, spec, &mind, true));
    }
    summarize(&mut report, "D-WORLDSEED train 60", &worldseed_rows);
    all_rows.extend(worldseed_rows);

    fs::write(out.join("diag.txt"), &report).expect("diag");
    fs::write(out.join("writings.jsonl"), emit_json(&all_rows)).expect("writings");
    print!("{report}");
}
