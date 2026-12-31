//! One life of one policy: train, receipt, and score frozen eval.

use std::env;
use std::fs;
use std::path::PathBuf;

use dianoia::dianoia_core::learn::{apply_terminal, learn_step, Eligibility, EligibleMove, SeenStep};
use dianoia::dianoia_core::policy::{choose_action, score_actions, FeatureMode};
use dianoia::dianoia_core::session::{derive_salt, transcript_digest, StepRecord};
use dianoia::dianoia_core::splitmix::{SplitMix64, GOLDEN_GAMMA};
use dianoia::dianoia_core::reason::explain;
use dianoia::dianoia_core::{Facet, Mind, Obs};
use dianoia::dianoia_host::world_by_name;
use dianoia::dianoia_worlds::Bandit;
use dianoia::World;
use honest_core::Verdict as ReceiptVerdict;
use plato_room_core::Commitment;
use receipt_ledger::{digest_hex, payload_sha256, Ledger, Receipt};
use residual_changed_life::worlds::NearTagBandit;
use residual_changed_life::{
    decide, evidence_mass, residual_of, row_bytes, Policy, Row, Verdict,
};

const LIFE_ROOT: &str = "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e";
const LIFE_IDENTITY: &str = "41a07f868a12a227b3fe406c14b794a51c6c0bebdf20e559593e1f097cc64431";

fn step_seed(seed: u64, world: &dianoia::Digest, step: u32) -> u64 {
    let wb = world.as_bytes();
    let world_word = u64::from_le_bytes([wb[0], wb[1], wb[2], wb[3], wb[4], wb[5], wb[6], wb[7]]);
    seed ^ world_word ^ ((u64::from(step) + 1).wrapping_mul(GOLDEN_GAMMA))
}

fn session_payload(
    session: u32,
    identity_after: &dianoia::Digest,
    transcript: &dianoia::Digest,
    reward: i64,
    concepts: usize,
    steps: u32,
) -> Vec<u8> {
    let mut out = Vec::new();
    out.extend_from_slice(b"LIFE1");
    out.extend_from_slice(&session.to_le_bytes());
    out.extend_from_slice(identity_after.as_bytes());
    out.extend_from_slice(transcript.as_bytes());
    out.extend_from_slice(&reward.to_le_bytes());
    out.extend_from_slice(&(concepts as u64).to_le_bytes());
    out.extend_from_slice(&steps.to_le_bytes());
    out
}

fn make_world(name: &str, seed: u64) -> Box<dyn World> {
    match name {
        "near-tag" => Box::new(NearTagBandit::new(seed)),
        "bandit" => Box::new(Bandit::new(seed)),
        other => world_by_name(other, seed).unwrap_or_else(|| panic!("unknown world {other}")),
    }
}

fn evaluate(world_name: &str, seed: u64, mind: &Mind) -> i64 {
    let mut total = 0i64;
    for i in 0..8u64 {
        let mut probe = mind.clone();
        let mut world = make_world(world_name, seed);
        world.begin_episode(100_000 + i);
        let world_id = world.id();
        let facet_idx = match probe.facets.iter().position(|f| f.world == world_id) {
            Some(idx) => idx,
            None => {
                probe.facets.push(Facet::new(
                    world_id,
                    world.name(),
                    probe.config.concept_budget,
                ));
                probe.facets.len() - 1
            }
        };
        let cap = 200u32.min(world.max_steps());
        let mut step = 0u32;
        while step < cap {
            let count = world.action_count();
            if count == 0 {
                break;
            }
            let mut obs = Obs::ZERO;
            world.observe(&mut obs);
            obs.clear_action();
            let scored = score_actions(
                &probe.facets[facet_idx],
                &obs,
                count,
                |a| world.action_tag(a),
                FeatureMode::Exact,
            );
            let mut rng = SplitMix64::new(step_seed(probe.seed, &world_id, step));
            let index = choose_action(&scored, &mut rng).expect("choice");
            let result = world.act(scored[index].action);
            total += i64::from(result.reward);
            step += 1;
            if result.terminal {
                break;
            }
        }
    }
    total
}

fn main() {
    let mut args = env::args().skip(1);
    let world_name = args.next().expect("world");
    let seed: u64 = args.next().expect("seed").parse().expect("seed");
    let policy_name = args.next().expect("policy");
    let policy = Policy::from_name(&policy_name).expect("policy P, R, or T");
    let out_dir = args
        .next()
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from("out"));
    fs::create_dir_all(&out_dir).expect("out dir");

    let sessions = 20u32;
    let blank = Mind::blank(seed);
    let baseline_eval = evaluate(&world_name, seed, &blank);
    let mut mind = Mind::blank(seed);
    let mut ledger = Ledger::with_genesis(b"first-life/v1");
    let mut chain = Vec::new();
    let mut actions = Vec::new();

    let mut scored_steps = 0u64;
    let mut attract = 0u64;
    let mut abstain = 0u64;
    let mut ground = 0u64;
    let mut raw_ties = 0u64;
    let mut withhold_steps = 0u64;
    let mut action_changed = 0u64;
    let mut abstain_unique_raw = 0u64;
    let mut abstain_reward = 0i64;
    let mut total_steps = 0u64;
    let mut total_reward = 0i64;

    for session in 0..sessions {
        let mut world = make_world(&world_name, seed);
        world.begin_episode(u64::from(session));
        let world_id = world.id();
        let facet_idx = match mind.facets.iter().position(|f| f.world == world_id) {
            Some(i) => i,
            None => {
                mind.facets.push(Facet::new(
                    world_id,
                    world.name(),
                    mind.config.concept_budget,
                ));
                mind.facets.len() - 1
            }
        };
        let cap = 200u32.min(world.max_steps());
        let mut records = Vec::new();
        let mut session_reward = 0i64;
        let mut elig = Eligibility::new(mind.config.elig_cap);
        let mut step = 0u32;
        let growth = mind.config.as_ref();
        let outcome_terminal = world.terminal_is_outcome();

        while step < cap {
            let count = world.action_count();
            if count == 0 {
                break;
            }
            let mut obs = Obs::ZERO;
            world.observe(&mut obs);
            obs.clear_action();
            let scored = score_actions(
                &mind.facets[facet_idx],
                &obs,
                count,
                |a| world.action_tag(a),
                FeatureMode::Exact,
            );
            let mut rng = SplitMix64::new(step_seed(mind.seed, &world_id, step));
            let published_index = choose_action(&scored, &mut rng).expect("choice");
            let published = scored[published_index].clone();

            let mut published_obs = obs;
            published_obs.clear_action();
            published_obs.write_action(published.tag, count);
            let mass = evidence_mass(&mind.facets[facet_idx], &published_obs, &published.active);
            let residual = residual_of(&scored, mass);
            let (taken_index, held) = decide(policy, &residual, published_index, scored.len());
            let chosen = scored[taken_index].clone();

            let mut chosen_obs = obs;
            chosen_obs.clear_action();
            chosen_obs.write_action(chosen.tag, count);
            let reason = explain(&mind.facets[facet_idx], &chosen_obs, &chosen, step).render();
            let salt = derive_salt(mind.seed, &world_id, step);
            let commitment = Commitment::new(salt, &reason).digest;

            total_steps += 1;
            if residual.verdict != Verdict::Ground {
                scored_steps += 1;
                match residual.verdict {
                    Verdict::Attract => attract += 1,
                    Verdict::Abstain => abstain += 1,
                    Verdict::Ground => {}
                }
                if residual.raw_tie {
                    raw_ties += 1;
                }
            } else {
                ground += 1;
            }
            if held {
                withhold_steps += 1;
            }
            if taken_index != published_index {
                action_changed += 1;
            }

            if !held {
                let mut bits = Vec::new();
                chosen_obs.set_bits(&mut bits);
                elig.record(
                    world.mover(),
                    &bits,
                    &chosen.active,
                    EligibleMove {
                        world_obs: obs,
                        tag: chosen.tag,
                        count,
                        t: step,
                    },
                );
            }

            let result = world.act(chosen.action);
            session_reward += i64::from(result.reward);
            total_reward += i64::from(result.reward);
            if residual.verdict == Verdict::Abstain && policy == Policy::Residual {
                abstain_reward += i64::from(result.reward);
                if residual.raw_decision.is_some() {
                    abstain_unique_raw += 1;
                }
            }

            chain.extend_from_slice(&row_bytes(&Row {
                session,
                step,
                policy,
                published_action: published.action,
                taken_action: chosen.action,
                residual: &residual,
                held,
                reward: result.reward,
            }));
            actions.extend_from_slice(&chosen.action.to_le_bytes());

            if !held {
                let seen = SeenStep {
                    world_obs: obs,
                    tag: chosen.tag,
                    count,
                    active: chosen.active.clone(),
                };
                learn_step(&mut mind.facets[facet_idx], &seen, result.reward, &growth);
            }
            records.push(StepRecord {
                step,
                action: chosen.action,
                tag: chosen.tag,
                score: chosen.score,
                reason,
                salt,
                commitment,
                reward: result.reward,
                terminal: result.terminal,
                active: chosen.active.clone(),
            });
            step += 1;

            if result.terminal {
                if !held && outcome_terminal && result.reward != 0 {
                    let mover = world.last_mover();
                    apply_terminal(
                        &mut mind.facets[facet_idx],
                        &elig,
                        mover,
                        result.reward,
                        &growth,
                        step + 1,
                    );
                    if world.sides() == 2 {
                        let opponent = 1 - mover;
                        apply_terminal(
                            &mut mind.facets[facet_idx],
                            &elig,
                            opponent,
                            -result.reward,
                            &growth,
                            step + 1,
                        );
                    }
                }
                break;
            }
        }

        let transcript = transcript_digest(&records);
        let payload = session_payload(
            session,
            &mind.identity_digest(),
            &transcript,
            session_reward,
            mind.concept_count(),
            step,
        );
        let receipt = Receipt::new(
            "mind",
            "train-session",
            payload_sha256(&payload),
            ReceiptVerdict::Accept,
            u64::from(session),
            None,
        );
        ledger.push(receipt).expect("push");
    }

    let trained_eval = evaluate(&world_name, seed, &mind);
    let root = digest_hex(&ledger.root());
    let identity = mind.identity_hex();
    let concepts = mind.concept_count();
    let published_match = world_name == "bandit"
        && seed == 1
        && policy == Policy::Published
        && root == LIFE_ROOT
        && identity == LIFE_IDENTITY
        && concepts == 19
        && total_steps == 1280;

    fs::write(out_dir.join("residual.chain"), &chain).expect("chain");
    fs::write(out_dir.join("actions.bin"), &actions).expect("actions");
    let summary = format!(
        "\
world {world_name}
seed {seed}
policy {}
life_root {root}
identity_after {identity}
concepts {concepts}
total_steps {total_steps}
scored_steps {scored_steps}
attract {attract}
abstain {abstain}
ground {ground}
raw_ties {raw_ties}
withhold {withhold_steps}
action_changed {action_changed}
abstain_unique_raw {abstain_unique_raw}
abstain_reward {abstain_reward}
train_reward {total_reward}
baseline_eval {baseline_eval}
trained_eval {trained_eval}
residual_bytes {}
action_bytes {}
published_bandit_match {published_match}
",
        policy.name(),
        chain.len(),
        actions.len()
    );
    fs::write(out_dir.join("summary.txt"), summary).expect("summary");
    if world_name == "bandit" && seed == 1 && policy == Policy::Published && !published_match {
        eprintln!("published bandit seed 1 P life mismatch: root {root} identity {identity}");
        std::process::exit(2);
    }
}
