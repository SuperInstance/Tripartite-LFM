//! One life of the load-bearing battery: watch the mind, compare decisions.

use std::env;
use std::fs;
use std::path::PathBuf;

use dianoia::dianoia_core::learn::{apply_terminal, learn_step, Eligibility, EligibleMove, SeenStep};
use dianoia::dianoia_core::policy::{choose_action, score_actions, FeatureMode};
use dianoia::dianoia_core::splitmix::{SplitMix64, GOLDEN_GAMMA};
use dianoia::dianoia_core::{Facet, Mind, Obs};
use dianoia::dianoia_host::world_by_name;
use receipt_ledger::digest_hex;
use residual_load_bearing::{
    evidence_mass, grid_tie_at, residual_of, row_bytes, within_cell_holds, OpenKind, Verdict,
};

fn step_seed(seed: u64, world: &dianoia::Digest, step: u32) -> u64 {
    let wb = world.as_bytes();
    let world_word = u64::from_le_bytes([wb[0], wb[1], wb[2], wb[3], wb[4], wb[5], wb[6], wb[7]]);
    seed ^ world_word ^ ((u64::from(step) + 1).wrapping_mul(GOLDEN_GAMMA))
}

fn main() {
    let mut args = env::args().skip(1);
    let world_name = args.next().expect("world");
    let seed: u64 = args.next().expect("seed").parse().expect("seed");
    let out_dir = args
        .next()
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from("out"));
    fs::create_dir_all(&out_dir).expect("out dir");

    let sessions = 20u32;
    let mut mind = Mind::blank(seed);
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
    let mut grid_ties = 0u64;
    let mut split = 0u64;
    let mut outcome_change = 0u64;
    let mut raw_overturn = 0u64;
    let mut residual_raw_tie_hits = 0u64;
    let mut laundered_raw_tie_hits = 0u64;
    let mut residual_change_hits = 0u64;
    let mut grid_tie_change_hits = 0u64;
    let mut raw_tie_change_hits = 0u64;
    let mut split_q4 = 0u64;
    let mut split_q8 = 0u64;
    let mut split_q32 = 0u64;
    let mut total_steps = 0u64;
    let mut total_reward = 0i64;

    for session in 0..sessions {
        let mut world = world_by_name(&world_name, seed).expect("world");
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
                if residual.grid_tie != (residual.verdict == Verdict::Abstain) {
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
                if residual.grid_tie {
                    grid_ties += 1;
                }
                if residual.grid_tie && !residual.raw_tie {
                    split += 1;
                }
                if residual.outcome_change {
                    outcome_change += 1;
                }
                if residual.raw_overturn {
                    raw_overturn += 1;
                }
                if (residual.verdict == Verdict::Abstain) == residual.raw_tie {
                    residual_raw_tie_hits += 1;
                }
                // Laundered noul never abstains, so it predicts raw tie on 0 steps.
                if !residual.raw_tie {
                    laundered_raw_tie_hits += 1;
                }
                // Residual predicts outcome change exactly when the outcome changes.
                if residual.outcome_change == (residual.residual_decision != residual.raw_decision)
                {
                    residual_change_hits += 1;
                }
                if residual.grid_tie == residual.outcome_change {
                    grid_tie_change_hits += 1;
                }
                if residual.raw_tie == residual.outcome_change {
                    raw_tie_change_hits += 1;
                }
                let raw_tie_now = residual.raw_tie;
                if grid_tie_at(&scored, 4) != raw_tie_now {
                    split_q4 += 1;
                }
                if grid_tie_at(&scored, 8) != raw_tie_now {
                    split_q8 += 1;
                }
                if grid_tie_at(&scored, 32) != raw_tie_now {
                    split_q32 += 1;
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
    }

    fs::write(out_dir.join("residual.chain"), &chain).expect("chain");
    let summary = format!(
        "\
world {world_name}
seed {seed}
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
grid_ties {grid_ties}
split {split}
outcome_change {outcome_change}
raw_overturn {raw_overturn}
residual_raw_tie_hits {residual_raw_tie_hits}
laundered_raw_tie_hits {laundered_raw_tie_hits}
residual_change_hits {residual_change_hits}
grid_tie_change_hits {grid_tie_change_hits}
raw_tie_change_hits {raw_tie_change_hits}
split_q4 {split_q4}
split_q8 {split_q8}
split_q32 {split_q32}
train_reward {total_reward}
residual_bytes {}
",
        mind.identity_hex(),
        mind.concept_count(),
        chain.len()
    );
    fs::write(out_dir.join("summary.txt"), summary).expect("summary");
    let _ = digest_hex;
}
