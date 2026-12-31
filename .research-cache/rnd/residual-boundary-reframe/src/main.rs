//! Diagnostic replay of already-scored lives. Dumps score properties.
//! Does not change a frozen kill and does not add a new world or seed.

use std::env;
use std::fs;
use std::path::PathBuf;

use dianoia::dianoia_core::learn::{apply_terminal, learn_step, Eligibility, EligibleMove, SeenStep};
use dianoia::dianoia_core::policy::{choose_action, quantize, score_actions, FeatureMode, SCORE_QUANTUM};
use dianoia::dianoia_core::splitmix::{SplitMix64, GOLDEN_GAMMA};
use dianoia::dianoia_core::{Facet, Mind, Obs};
use dianoia::dianoia_host::world_by_name;
use dianoia::World;
use residual_contested_regime::worlds::{FlatBandit, NearBandit};
use residual_contested_regime::{raw_margin, residual_of, Verdict};

fn step_seed(seed: u64, world: &dianoia::Digest, step: u32) -> u64 {
    let wb = world.as_bytes();
    let world_word = u64::from_le_bytes([wb[0], wb[1], wb[2], wb[3], wb[4], wb[5], wb[6], wb[7]]);
    seed ^ world_word ^ ((u64::from(step) + 1).wrapping_mul(GOLDEN_GAMMA))
}

fn remainder(score: i64) -> i64 {
    score - score.div_euclid(SCORE_QUANTUM) * SCORE_QUANTUM
}

fn slack(score: i64) -> i64 {
    (SCORE_QUANTUM - 1) - remainder(score)
}

fn grid_tie_at(scores: &[i64], quantum: i64) -> bool {
    let mut best = scores[0].div_euclid(quantum);
    for &s in scores.iter().skip(1) {
        let q = s.div_euclid(quantum);
        if q > best {
            best = q;
        }
    }
    scores.iter().filter(|&&s| s.div_euclid(quantum) == best).count() != 1
}

fn make_world(name: &str, seed: u64) -> Box<dyn World> {
    match name {
        "flat" => Box::new(FlatBandit::new(seed)),
        "near" => Box::new(NearBandit::new(seed)),
        other => world_by_name(other, seed).unwrap_or_else(|| panic!("unknown world {other}")),
    }
}

fn median_i64(mut xs: Vec<i64>) -> i64 {
    if xs.is_empty() {
        return -1;
    }
    xs.sort_unstable();
    xs[xs.len() / 2]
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

    let constructed = world_name == "flat" || world_name == "near";
    let sessions = 20u32;
    let mut mind = Mind::blank(seed);
    let mut steps_out = String::from(
        "session,step,n,scores,raw_margin,raw_tie,split,near_tie,winner_rem,runner_rem,runner_slack,balance,verdict\n",
    );

    let mut scored_steps = 0u64;
    let mut outcome_change = 0u64;
    let mut split = 0u64;
    let mut raw_ties = 0u64;
    let mut near_tie = 0u64;
    let mut near_tie_split = 0u64;
    let mut near_tie_unsplit = 0u64;
    let mut margin_0 = 0u64;
    let mut margin_1_15 = 0u64;
    let mut margin_16_31 = 0u64;
    let mut margin_32_63 = 0u64;
    let mut margin_64_plus = 0u64;
    let mut attract = 0u64;
    let mut attract_balance_1 = 0u64;
    let mut split_q4 = 0u64;
    let mut split_q8 = 0u64;
    let mut split_q32 = 0u64;
    let mut runner_slack_0 = 0u64;
    let mut runner_slack_15 = 0u64;
    let mut unique_margins = Vec::new();
    let mut attract_balances = Vec::new();
    let mut runner_slacks = Vec::new();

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
        let cap = if constructed {
            64u32.min(world.max_steps())
        } else {
            200u32.min(world.max_steps())
        };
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
            let residual = residual_of(&scored, 0);
            let scores: Vec<i64> = scored.iter().map(|s| s.score).collect();
            let margin = raw_margin(&scored);

            if residual.verdict != Verdict::Ground {
                scored_steps += 1;
                if residual.outcome_change {
                    outcome_change += 1;
                }
                if residual.raw_tie {
                    raw_ties += 1;
                }
                let is_split = residual.grid_tie && !residual.raw_tie;
                if is_split {
                    split += 1;
                }
                if margin == 0 {
                    margin_0 += 1;
                } else if (1..=15).contains(&margin) {
                    margin_1_15 += 1;
                    near_tie += 1;
                    if is_split {
                        near_tie_split += 1;
                    } else {
                        near_tie_unsplit += 1;
                    }
                } else if (16..=31).contains(&margin) {
                    margin_16_31 += 1;
                } else if (32..=63).contains(&margin) {
                    margin_32_63 += 1;
                } else {
                    margin_64_plus += 1;
                }
                if !residual.raw_tie {
                    unique_margins.push(margin);
                }
                if residual.verdict == Verdict::Attract {
                    attract += 1;
                    attract_balances.push(residual.balance);
                    if residual.balance == 1 {
                        attract_balance_1 += 1;
                    }
                }
                let raw_tie_now = residual.raw_tie;
                if grid_tie_at(&scores, 4) != raw_tie_now {
                    split_q4 += 1;
                }
                if grid_tie_at(&scores, 8) != raw_tie_now {
                    split_q8 += 1;
                }
                if grid_tie_at(&scores, 32) != raw_tie_now {
                    split_q32 += 1;
                }

                let mut winner_rem = -1i64;
                let mut runner_rem = -1i64;
                let mut runner_slack = -1i64;
                if !residual.raw_tie {
                    let winner = residual.raw_decision.expect("unique raw");
                    winner_rem = remainder(scores[winner]);
                    let mut second = i64::MIN;
                    let mut second_i = 0usize;
                    for (i, &s) in scores.iter().enumerate() {
                        if i == winner {
                            continue;
                        }
                        if s > second {
                            second = s;
                            second_i = i;
                        }
                    }
                    runner_rem = remainder(scores[second_i]);
                    runner_slack = slack(scores[second_i]);
                    runner_slacks.push(runner_slack);
                    if runner_slack == 0 {
                        runner_slack_0 += 1;
                    }
                    if runner_slack == 15 {
                        runner_slack_15 += 1;
                    }
                }

                let score_txt = scores
                    .iter()
                    .map(|s| s.to_string())
                    .collect::<Vec<_>>()
                    .join(" ");
                steps_out.push_str(&format!(
                    "{session},{step},{},{score_txt},{margin},{},{},{},{winner_rem},{runner_rem},{runner_slack},{},{}\n",
                    scores.len(),
                    u8::from(residual.raw_tie),
                    u8::from(is_split),
                    u8::from(!residual.raw_tie && (1..=15).contains(&margin)),
                    residual.balance,
                    residual.verdict.code(),
                ));
            }

            let mut chosen_obs = obs;
            chosen_obs.clear_action();
            chosen_obs.write_action(chosen.tag, count);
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

    let unique_n = unique_margins.len() as u64;
    let summary = format!(
        "\
world {world_name}
seed {seed}
identity_after {}
concepts {}
scored_steps {scored_steps}
outcome_change {outcome_change}
split {split}
raw_ties {raw_ties}
near_tie {near_tie}
near_tie_split {near_tie_split}
near_tie_unsplit {near_tie_unsplit}
margin_0 {margin_0}
margin_1_15 {margin_1_15}
margin_16_31 {margin_16_31}
margin_32_63 {margin_32_63}
margin_64_plus {margin_64_plus}
unique_winner_steps {unique_n}
median_unique_margin {}
attract {attract}
median_attract_balance {}
attract_balance_1 {attract_balance_1}
median_runner_slack {}
runner_slack_0 {runner_slack_0}
runner_slack_15 {runner_slack_15}
split_q4 {split_q4}
split_q8 {split_q8}
split_q32 {split_q32}
",
        mind.identity_hex(),
        mind.concept_count(),
        median_i64(unique_margins),
        median_i64(attract_balances),
        median_i64(runner_slacks),
    );
    fs::write(out_dir.join("summary.txt"), summary).expect("summary");
    fs::write(out_dir.join("steps.csv"), steps_out).expect("steps");
    let _ = quantize;
}
