//! Bounded probe: replay the first-life bandit life and emit residuals.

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
use honest_core::Verdict as ReceiptVerdict;
use plato_room_core::Commitment;
use receipt_ledger::{digest_hex, payload_sha256, Ledger, Receipt};
use residual_balance_doubt::{evidence_mass, residual_of, row_bytes, within_cell_holds, OpenKind, Verdict};

const LIFE_ROOT: &str = "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e";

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

fn main() {
    let out_dir = env::args()
        .nth(1)
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from("out"));
    fs::create_dir_all(&out_dir).expect("out dir");

    let seed = 1u64;
    let sessions = 20u32;
    let mut mind = Mind::blank(seed);
    let mut ledger = Ledger::with_genesis(b"first-life/v1");
    let mut chain = Vec::new();

    let mut scored_steps = 0u64;
    let mut attract = 0u64;
    let mut abstain = 0u64;
    let mut ground = 0u64;
    let mut settled = 0u64;
    let mut unknown = 0u64;
    let mut contested = 0u64;
    let mut grid_tie_disagree = 0u64;
    let mut attract_checked = 0u64;
    let mut overturns = 0u64;
    let mut raw_ties = 0u64;
    let mut residual_hits = 0u64;
    let mut noul_hits = 0u64;
    let mut raw_rule_hits = 0u64;
    let mut explore = 0u64;
    let mut abstain_and_explore = 0u64;
    let mut total_steps = 0u64;

    for session in 0..sessions {
        let mut world = world_by_name("bandit", seed).expect("bandit");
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
        let mut total_reward = 0i64;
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
            let index = choose_action(&scored, &mut rng).expect("choice");
            let chosen = scored[index].clone();

            let mut chosen_obs = obs;
            chosen_obs.clear_action();
            chosen_obs.write_action(chosen.tag, count);
            let mass = evidence_mass(&mind.facets[facet_idx], &chosen_obs, &chosen.active);
            let residual = residual_of(&scored, mass);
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
                match residual.open_kind {
                    OpenKind::Settled => settled += 1,
                    OpenKind::Unknown => unknown += 1,
                    OpenKind::Contested => contested += 1,
                    OpenKind::Ground => {}
                }
                let tie_says_abstain = residual.grid_tie;
                let verdict_abstain = residual.verdict == Verdict::Abstain;
                if tie_says_abstain != verdict_abstain {
                    grid_tie_disagree += 1;
                }
                if residual.verdict == Verdict::Attract {
                    attract_checked += 1;
                    let leader = residual.leader.expect("attract leader");
                    if !within_cell_holds(&scored, leader) {
                        overturns += 1;
                    }
                }
                if residual.raw_tie {
                    raw_ties += 1;
                }
                if (residual.verdict == Verdict::Abstain) == residual.raw_tie {
                    residual_hits += 1;
                }
                if (residual.noul_milli == 500) == residual.raw_tie {
                    noul_hits += 1;
                }
                // Raw-margin rule is the raw-tie label. Printed, not a kill arm.
                if residual.raw_tie {
                    raw_rule_hits += 1;
                }
                // Laundered noul never abstains, so it never predicts a raw tie.
                let _ = noul_hits;
                if reason.contains(" explore ") {
                    explore += 1;
                    if residual.verdict == Verdict::Abstain {
                        abstain_and_explore += 1;
                    }
                }
            } else {
                ground += 1;
            }

            chain.extend_from_slice(&row_bytes(session, step, chosen.action, &residual));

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

            let result = world.act(chosen.action);
            total_reward += i64::from(result.reward);
            let seen = SeenStep {
                world_obs: obs,
                tag: chosen.tag,
                count,
                active: chosen.active.clone(),
            };
            learn_step(&mut mind.facets[facet_idx], &seen, result.reward, &growth);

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
                if outcome_terminal && result.reward != 0 {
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
            total_reward,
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

    let root = digest_hex(&ledger.root());
    let chain_ok = root == LIFE_ROOT;
    fs::write(out_dir.join("residual.chain"), &chain).expect("chain");
    let summary = format!(
        "\
life_root {root}
life_root_match {chain_ok}
identity_after {}
concepts {}
total_steps {total_steps}
scored_steps {scored_steps}
attract {attract}
abstain {abstain}
ground {ground}
settled {settled}
unknown {unknown}
contested {contested}
grid_tie_disagree {grid_tie_disagree}
attract_checked {attract_checked}
overturns {overturns}
raw_ties {raw_ties}
residual_raw_tie_hits {residual_hits}
noul_raw_tie_hits {noul_hits}
raw_rule_hits {raw_rule_hits}
explore {explore}
abstain_and_explore {abstain_and_explore}
residual_bytes {}
",
        mind.identity_hex(),
        mind.concept_count(),
        chain.len()
    );
    fs::write(out_dir.join("summary.txt"), summary).expect("summary");
    if !chain_ok {
        eprintln!("life root mismatch: {root}");
        std::process::exit(2);
    }
}
