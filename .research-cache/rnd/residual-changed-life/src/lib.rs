//! Residual of one dianoia decision, plus the policies that can act on it.
//!
//! Policy P receipts the residual and leaves the published action and the
//! learning update unchanged. Policy R withholds the update on Abstain and
//! takes the declared explore action. Policy T does the same on raw ties
//! only.

use dianoia::dianoia_core::policy::{quantize, ScoredAction};
use dianoia::dianoia_core::{Facet, Obs};

pub mod worlds;

/// Settled, open, or nothing to decide.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Verdict {
    /// Fewer than two legal actions.
    Ground,
    /// Unique grid leader, and balance exceeds doubt.
    Attract,
    /// Doubt dominates. The constructible failure.
    Abstain,
}

impl Verdict {
    /// Canonical byte.
    pub const fn code(self) -> u8 {
        match self {
            Verdict::Ground => 0,
            Verdict::Attract => 1,
            Verdict::Abstain => 3,
        }
    }
}

/// Why an open step is open, or that the step is settled.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum OpenKind {
    /// Verdict is Attract.
    Settled,
    /// Abstain, and the decided observation carries no evidence mass.
    Unknown,
    /// Abstain, and the decided observation carries evidence mass.
    Contested,
    /// Verdict is Ground.
    Ground,
}

impl OpenKind {
    /// Canonical byte.
    pub const fn code(self) -> u8 {
        match self {
            OpenKind::Settled => 0,
            OpenKind::Unknown => 1,
            OpenKind::Contested => 2,
            OpenKind::Ground => 3,
        }
    }
}

/// Published, residual, or cheap policy.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Policy {
    /// Grid argmax and SplitMix64. Residual receipted. Always learn.
    Published,
    /// Withhold and explore on residual Abstain.
    Residual,
    /// Withhold and explore on raw ties only.
    Cheap,
}

impl Policy {
    /// Parse `P`, `R`, or `T`.
    pub fn from_name(name: &str) -> Option<Policy> {
        match name {
            "P" | "p" => Some(Policy::Published),
            "R" | "r" => Some(Policy::Residual),
            "T" | "t" => Some(Policy::Cheap),
            _ => None,
        }
    }

    /// Canonical name.
    pub const fn name(self) -> &'static str {
        match self {
            Policy::Published => "P",
            Policy::Residual => "R",
            Policy::Cheap => "T",
        }
    }

    /// Canonical byte.
    pub const fn code(self) -> u8 {
        match self {
            Policy::Published => 0,
            Policy::Residual => 1,
            Policy::Cheap => 2,
        }
    }
}

/// One decision's residual, plus the raw decision it is compared with.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Residual {
    /// Grid margin of the unique leader, or zero.
    pub balance: i64,
    /// Other actions sharing the best grid score.
    pub doubt: i64,
    /// Attract, Abstain, or Ground.
    pub verdict: Verdict,
    /// Evidence mass on the decided observation.
    pub evidence_mass: u64,
    /// Settled, unknown, contested, or ground.
    pub open_kind: OpenKind,
    /// True when two or more actions share the best grid score.
    pub grid_tie: bool,
    /// True when two or more actions share the best raw score.
    pub raw_tie: bool,
    /// Unique raw winner, if any.
    pub raw_decision: Option<usize>,
    /// Unique grid leader on Attract, the only action on Ground, else none.
    pub residual_decision: Option<usize>,
    /// Index of the unique grid leader, if any.
    pub leader: Option<usize>,
}

/// Evidence mass: bit counts on set bits, plus active-concept counts.
pub fn evidence_mass(facet: &Facet, decided: &Obs, active: &[usize]) -> u64 {
    let mut bits = Vec::new();
    decided.set_bits(&mut bits);
    let mut mass = 0u64;
    for b in bits {
        mass += u64::from(facet.bit_pos[b]) + u64::from(facet.bit_neg[b]);
    }
    for &id in active {
        if let Some(c) = facet.concepts.get(id) {
            mass += u64::from(c.pos) + u64::from(c.neg);
        }
    }
    mass
}

fn unique_best_raw(scored: &[ScoredAction]) -> (bool, Option<usize>) {
    let mut best = scored[0].score;
    for s in scored.iter().skip(1) {
        if s.score > best {
            best = s.score;
        }
    }
    let mut n = 0usize;
    let mut who = None;
    for (i, s) in scored.iter().enumerate() {
        if s.score == best {
            n += 1;
            who = Some(i);
        }
    }
    if n == 1 {
        (false, who)
    } else {
        (true, None)
    }
}

/// Build the residual from the scored legal actions.
pub fn residual_of(scored: &[ScoredAction], evidence_mass: u64) -> Residual {
    if scored.is_empty() {
        return Residual {
            balance: 0,
            doubt: 0,
            verdict: Verdict::Ground,
            evidence_mass,
            open_kind: OpenKind::Ground,
            grid_tie: false,
            raw_tie: false,
            raw_decision: None,
            residual_decision: None,
            leader: None,
        };
    }
    if scored.len() < 2 {
        let (raw_tie, raw_decision) = unique_best_raw(scored);
        return Residual {
            balance: 0,
            doubt: 0,
            verdict: Verdict::Ground,
            evidence_mass,
            open_kind: OpenKind::Ground,
            grid_tie: false,
            raw_tie,
            raw_decision,
            residual_decision: Some(0),
            leader: Some(0),
        };
    }

    let mut q_best = quantize(scored[0].score);
    for s in scored.iter().skip(1) {
        let q = quantize(s.score);
        if q > q_best {
            q_best = q;
        }
    }

    let mut leaders = 0usize;
    let mut leader = None;
    let mut q_second = i64::MIN;
    for (i, s) in scored.iter().enumerate() {
        let q = quantize(s.score);
        if q == q_best {
            leaders += 1;
            leader = Some(i);
        } else if q > q_second {
            q_second = q;
        }
    }

    let (raw_tie, raw_decision) = unique_best_raw(scored);
    let grid_tie = leaders != 1;
    let balance = if grid_tie { 0 } else { q_best - q_second };
    let doubt = if grid_tie { (leaders as i64) - 1 } else { 0 };
    let verdict = if doubt >= balance {
        Verdict::Abstain
    } else {
        Verdict::Attract
    };
    let open_kind = match verdict {
        Verdict::Attract => OpenKind::Settled,
        Verdict::Abstain if evidence_mass == 0 => OpenKind::Unknown,
        Verdict::Abstain => OpenKind::Contested,
        Verdict::Ground => OpenKind::Ground,
    };
    let residual_decision = if verdict == Verdict::Attract {
        leader
    } else {
        None
    };

    Residual {
        balance,
        doubt,
        verdict,
        evidence_mass,
        open_kind,
        grid_tie,
        raw_tie,
        raw_decision,
        residual_decision,
        leader: if grid_tie { None } else { leader },
    }
}

/// True when this policy withholds the learning update on this residual.
pub fn withhold(policy: Policy, residual: &Residual) -> bool {
    match policy {
        Policy::Published => false,
        Policy::Residual => residual.verdict == Verdict::Abstain,
        Policy::Cheap => residual.raw_tie,
    }
}

/// Declared explore action: lowest-index legal action that is not the
/// unique raw winner, or not the published action on a raw tie.
pub fn explore_index(
    scored_len: usize,
    raw_decision: Option<usize>,
    published_index: usize,
) -> usize {
    if scored_len == 0 {
        return 0;
    }
    if let Some(winner) = raw_decision {
        for i in 0..scored_len {
            if i != winner {
                return i;
            }
        }
    } else {
        for i in 0..scored_len {
            if i != published_index {
                return i;
            }
        }
    }
    published_index
}

/// Index the policy takes, and whether the update is withheld.
pub fn decide(
    policy: Policy,
    residual: &Residual,
    published_index: usize,
    scored_len: usize,
) -> (usize, bool) {
    let held = withhold(policy, residual);
    if held {
        (
            explore_index(scored_len, residual.raw_decision, published_index),
            true,
        )
    } else {
        (published_index, false)
    }
}

fn enc_decision(d: Option<usize>) -> i16 {
    match d {
        Some(i) => i as i16,
        None => -1,
    }
}

/// One receipted decision, ready to encode.
pub struct Row<'a> {
    /// Session index.
    pub session: u32,
    /// Step index inside the session.
    pub step: u32,
    /// Policy that took the action.
    pub policy: Policy,
    /// Published action index.
    pub published_action: u16,
    /// Action handed to the world.
    pub taken_action: u16,
    /// Residual of the scored field.
    pub residual: &'a Residual,
    /// True when the learning update was withheld.
    pub held: bool,
    /// Immediate reward of the taken action.
    pub reward: i16,
}

/// Canonical bytes of one residual row. 56 bytes, magic `RCL1`.
pub fn row_bytes(row: &Row<'_>) -> Vec<u8> {
    let session = row.session;
    let step = row.step;
    let policy = row.policy;
    let published_action = row.published_action;
    let taken_action = row.taken_action;
    let residual = row.residual;
    let held = row.held;
    let reward = row.reward;
    let mut out = Vec::with_capacity(56);
    out.extend_from_slice(b"RCL1");
    out.extend_from_slice(&session.to_le_bytes());
    out.extend_from_slice(&step.to_le_bytes());
    out.extend_from_slice(&published_action.to_le_bytes());
    out.extend_from_slice(&taken_action.to_le_bytes());
    out.extend_from_slice(&enc_decision(residual.raw_decision).to_le_bytes());
    out.extend_from_slice(&enc_decision(residual.residual_decision).to_le_bytes());
    out.extend_from_slice(&residual.balance.to_le_bytes());
    out.extend_from_slice(&residual.doubt.to_le_bytes());
    out.push(residual.verdict.code());
    out.push(residual.open_kind.code());
    out.extend_from_slice(&residual.evidence_mass.to_le_bytes());
    out.push(u8::from(residual.grid_tie));
    out.push(u8::from(residual.raw_tie));
    out.push(u8::from(held));
    out.push(policy.code());
    out.extend_from_slice(&reward.to_le_bytes());
    out.extend_from_slice(&[0u8; 4]);
    debug_assert_eq!(out.len(), 56);
    out
}

#[cfg(test)]
mod tests {
    use super::*;
    use dianoia::dianoia_core::policy::ScoredAction;

    fn scored(scores: &[i64]) -> Vec<ScoredAction> {
        scores
            .iter()
            .enumerate()
            .map(|(i, &score)| ScoredAction {
                action: i as u16,
                tag: i as u32,
                score,
                active: Vec::new(),
            })
            .collect()
    }

    #[test]
    fn a_unique_grid_leader_attracts() {
        let r = residual_of(&scored(&[40, 10, 8]), 4);
        assert_eq!(r.verdict, Verdict::Attract);
        assert_eq!(r.raw_decision, Some(0));
        assert_eq!(r.residual_decision, Some(0));
    }

    #[test]
    fn a_grid_tie_without_a_raw_tie_abstains() {
        let r = residual_of(&scored(&[20, 31, 4]), 0);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert!(r.grid_tie);
        assert!(!r.raw_tie);
        assert_eq!(r.raw_decision, Some(1));
        assert!(withhold(Policy::Residual, &r));
        assert!(!withhold(Policy::Cheap, &r));
        assert_eq!(decide(Policy::Residual, &r, 1, 3), (0, true));
        assert_eq!(decide(Policy::Cheap, &r, 1, 3), (1, false));
    }

    #[test]
    fn a_raw_tie_withholds_on_both_r_and_t() {
        let r = residual_of(&scored(&[0, 0, 0]), 9);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert!(r.raw_tie);
        assert!(withhold(Policy::Residual, &r));
        assert!(withhold(Policy::Cheap, &r));
        assert_eq!(explore_index(3, None, 0), 1);
        assert_eq!(explore_index(3, None, 2), 0);
    }

    #[test]
    fn published_policy_never_withholds() {
        let r = residual_of(&scored(&[0, 0]), 0);
        assert!(!withhold(Policy::Published, &r));
        assert_eq!(decide(Policy::Published, &r, 1, 2), (1, false));
    }

    #[test]
    fn one_action_is_ground() {
        let r = residual_of(&scored(&[12]), 1);
        assert_eq!(r.verdict, Verdict::Ground);
        assert!(!withhold(Policy::Residual, &r));
    }

    #[test]
    fn row_is_fifty_six_bytes() {
        let r = residual_of(&scored(&[40, 10]), 4);
        let row = row_bytes(&Row {
            session: 0,
            step: 1,
            policy: Policy::Residual,
            published_action: 0,
            taken_action: 0,
            residual: &r,
            held: false,
            reward: -1,
        });
        assert_eq!(row.len(), 56);
        assert_eq!(&row[..4], b"RCL1");
    }
}
