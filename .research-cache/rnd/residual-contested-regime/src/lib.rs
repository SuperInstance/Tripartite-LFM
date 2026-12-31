//! Contested-regime residual of one dianoia decision.
//!
//! The mind still chooses by grid argmax and a seeded tie-break. This
//! sidecar names the residual and compares it with the raw decision.
//! It does not change the action.

use dianoia::dianoia_core::policy::{quantize, ScoredAction, SCORE_QUANTUM};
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
    /// True when the residual decision is not the raw decision.
    pub outcome_change: bool,
    /// True when within-cell completion ties or passes a unique raw winner.
    pub raw_overturn: bool,
    /// Index of the unique grid leader, if any.
    pub leader: Option<usize>,
}

/// Score remainder inside a grid of `quantum`. Always in `0..quantum`.
pub fn grid_remainder(score: i64, quantum: i64) -> i64 {
    score - score.div_euclid(quantum) * quantum
}

/// Largest increase that leaves `score` on its current published grid point.
pub fn within_cell_slack(score: i64) -> i64 {
    (SCORE_QUANTUM - 1) - grid_remainder(score, SCORE_QUANTUM)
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

/// Raw margin: unique best raw score minus the next raw score. Zero on a raw tie.
pub fn raw_margin(scored: &[ScoredAction]) -> i64 {
    if scored.len() < 2 {
        return 0;
    }
    let mut best = i64::MIN;
    let mut second = i64::MIN;
    for s in scored {
        if s.score > best {
            second = best;
            best = s.score;
        } else if s.score > second {
            second = s.score;
        }
    }
    let n_best = scored.iter().filter(|s| s.score == best).count();
    if n_best != 1 {
        0
    } else {
        best - second
    }
}

/// Within-cell completion ties or passes the unique raw winner.
pub fn raw_winner_overturned(scored: &[ScoredAction], winner: usize) -> bool {
    let lead = scored[winner].score;
    for (i, s) in scored.iter().enumerate() {
        if i == winner {
            continue;
        }
        let filled = s.score + within_cell_slack(s.score);
        if filled >= lead {
            return true;
        }
    }
    false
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
            outcome_change: false,
            raw_overturn: false,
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
            outcome_change: raw_decision != Some(0),
            raw_overturn: false,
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
    let outcome_change = residual_decision != raw_decision;
    let raw_overturn = match raw_decision {
        Some(w) => raw_winner_overturned(scored, w),
        None => false,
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
        outcome_change,
        raw_overturn,
        leader: if grid_tie { None } else { leader },
    }
}

/// Within-cell completion of every rival. True when the unique grid
/// leader stays unique and unchanged.
pub fn within_cell_holds(scored: &[ScoredAction], leader: usize) -> bool {
    let mut filled: Vec<i64> = scored.iter().map(|s| s.score).collect();
    for (i, score) in filled.iter_mut().enumerate() {
        if i != leader {
            *score += within_cell_slack(*score);
        }
    }
    let mut q_best = quantize(filled[0]);
    for q in filled.iter().skip(1).map(|s| quantize(*s)) {
        if q > q_best {
            q_best = q;
        }
    }
    let mut leaders = 0usize;
    let mut who = 0usize;
    for (i, score) in filled.iter().enumerate() {
        if quantize(*score) == q_best {
            leaders += 1;
            who = i;
        }
    }
    leaders == 1 && who == leader
}

fn enc_decision(d: Option<usize>) -> i16 {
    match d {
        Some(i) => i as i16,
        None => -1,
    }
}

/// Canonical bytes of one residual row. 48 bytes, magic `RCR1`.
pub fn row_bytes(session: u32, step: u32, action: u16, residual: &Residual) -> Vec<u8> {
    let mut out = Vec::with_capacity(48);
    out.extend_from_slice(b"RCR1");
    out.extend_from_slice(&session.to_le_bytes());
    out.extend_from_slice(&step.to_le_bytes());
    out.extend_from_slice(&action.to_le_bytes());
    out.extend_from_slice(&enc_decision(residual.raw_decision).to_le_bytes());
    out.extend_from_slice(&enc_decision(residual.residual_decision).to_le_bytes());
    out.extend_from_slice(&residual.balance.to_le_bytes());
    out.extend_from_slice(&residual.doubt.to_le_bytes());
    out.push(residual.verdict.code());
    out.push(residual.open_kind.code());
    out.extend_from_slice(&residual.evidence_mass.to_le_bytes());
    out.push(u8::from(residual.grid_tie));
    out.push(u8::from(residual.raw_tie));
    out.push(u8::from(residual.outcome_change));
    out.push(u8::from(residual.raw_overturn));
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
    fn a_unique_grid_leader_does_not_change_the_raw_winner() {
        let r = residual_of(&scored(&[40, 10, 8]), 4);
        assert_eq!(r.verdict, Verdict::Attract);
        assert_eq!(r.raw_decision, Some(0));
        assert_eq!(r.residual_decision, Some(0));
        assert!(!r.outcome_change);
        assert!(!r.raw_overturn);
        assert!(within_cell_holds(&scored(&[40, 10, 8]), 0));
        assert_eq!(raw_margin(&scored(&[40, 10, 8])), 30);
    }

    #[test]
    fn a_grid_tie_without_a_raw_tie_changes_the_outcome() {
        let r = residual_of(&scored(&[20, 31, 4]), 0);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert!(r.grid_tie);
        assert!(!r.raw_tie);
        assert_eq!(r.raw_decision, Some(1));
        assert_eq!(r.residual_decision, None);
        assert!(r.outcome_change);
        assert!(r.raw_overturn);
        assert_eq!(raw_margin(&scored(&[20, 31, 4])), 11);
    }

    #[test]
    fn a_raw_tie_is_open_on_both_decisions() {
        let r = residual_of(&scored(&[0, 0, 0]), 9);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert!(r.raw_tie);
        assert_eq!(r.raw_decision, None);
        assert!(!r.outcome_change);
        assert_eq!(r.open_kind, OpenKind::Contested);
        assert_eq!(raw_margin(&scored(&[0, 0, 0])), 0);
    }

    #[test]
    fn one_action_is_ground() {
        let r = residual_of(&scored(&[12]), 1);
        assert_eq!(r.verdict, Verdict::Ground);
        assert!(!r.outcome_change);
    }

    #[test]
    fn a_raw_margin_of_one_across_a_cell_edge_is_not_a_split() {
        let across = scored(&[16, 15, 0]);
        let r = residual_of(&across, 3);
        assert_eq!(raw_margin(&across), 1);
        assert!(!r.grid_tie);
        assert!(!r.raw_tie);
        assert_eq!(r.verdict, Verdict::Attract);
        assert!(!r.outcome_change);

        let inside = scored(&[20, 19, 0]);
        let r = residual_of(&inside, 3);
        assert_eq!(raw_margin(&inside), 1);
        assert!(r.grid_tie);
        assert!(!r.raw_tie);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert!(r.outcome_change);
    }
}
