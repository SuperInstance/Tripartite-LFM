//! Two-number residual of one dianoia decision.
//!
//! The mind still chooses by grid argmax and a seeded tie-break. This
//! sidecar names the residual of that choice. It does not change the action.

use dianoia::dianoia_core::policy::{quantize, ScoredAction, SCORE_QUANTUM};
use dianoia::dianoia_core::{Facet, Obs};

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

    /// Receipt word.
    pub const fn name(self) -> &'static str {
        match self {
            Verdict::Ground => "Ground",
            Verdict::Attract => "Attract",
            Verdict::Abstain => "Abstain",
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

    /// Receipt word.
    pub const fn name(self) -> &'static str {
        match self {
            OpenKind::Settled => "settled",
            OpenKind::Unknown => "unknown",
            OpenKind::Contested => "contested",
            OpenKind::Ground => "ground",
        }
    }
}

/// One decision's residual.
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
    /// Laundered noul in milli-units. Never an Abstain.
    pub noul_milli: u16,
    /// Index of the unique grid leader, if any.
    pub leader: Option<usize>,
}

/// Score remainder inside the policy grid. Always in `0..SCORE_QUANTUM`.
pub fn grid_remainder(score: i64) -> i64 {
    score - quantize(score) * SCORE_QUANTUM
}

/// Largest increase that leaves `score` on its current grid point.
pub fn within_cell_slack(score: i64) -> i64 {
    (SCORE_QUANTUM - 1) - grid_remainder(score)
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

/// Build the residual from the scored legal actions.
pub fn residual_of(scored: &[ScoredAction], evidence_mass: u64) -> Residual {
    if scored.len() < 2 {
        return Residual {
            balance: 0,
            doubt: 0,
            verdict: Verdict::Ground,
            evidence_mass,
            open_kind: OpenKind::Ground,
            grid_tie: false,
            raw_tie: false,
            noul_milli: 500,
            leader: scored.first().map(|_| 0),
        };
    }

    let mut q_best = quantize(scored[0].score);
    let mut raw_best = scored[0].score;
    for s in scored.iter().skip(1) {
        let q = quantize(s.score);
        if q > q_best {
            q_best = q;
        }
        if s.score > raw_best {
            raw_best = s.score;
        }
    }

    let mut leaders = 0usize;
    let mut leader = None;
    let mut raw_leaders = 0usize;
    let mut q_second = i64::MIN;
    for (i, s) in scored.iter().enumerate() {
        let q = quantize(s.score);
        if q == q_best {
            leaders += 1;
            leader = Some(i);
        } else if q > q_second {
            q_second = q;
        }
        if s.score == raw_best {
            raw_leaders += 1;
        }
    }

    let grid_tie = leaders != 1;
    let raw_tie = raw_leaders != 1;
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
    let noul_milli = if grid_tie {
        500
    } else {
        let bump = balance.saturating_mul(50).min(499) as u16;
        500 + bump
    };

    Residual {
        balance,
        doubt,
        verdict,
        evidence_mass,
        open_kind,
        grid_tie,
        raw_tie,
        noul_milli,
        leader: if grid_tie { None } else { leader },
    }
}

/// Within-cell completion of every rival. Returns true when the unique
/// grid leader stays unique and unchanged.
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

/// Canonical bytes of one residual row.
pub fn row_bytes(
    session: u32,
    step: u32,
    action: u16,
    residual: &Residual,
) -> Vec<u8> {
    let mut out = Vec::with_capacity(48);
    out.extend_from_slice(b"RBD1");
    out.extend_from_slice(&session.to_le_bytes());
    out.extend_from_slice(&step.to_le_bytes());
    out.extend_from_slice(&action.to_le_bytes());
    out.extend_from_slice(&residual.balance.to_le_bytes());
    out.extend_from_slice(&residual.doubt.to_le_bytes());
    out.push(residual.verdict.code());
    out.push(residual.open_kind.code());
    out.extend_from_slice(&residual.evidence_mass.to_le_bytes());
    out.push(u8::from(residual.grid_tie));
    out.push(u8::from(residual.raw_tie));
    out.extend_from_slice(&residual.noul_milli.to_le_bytes());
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
        assert_eq!(r.balance, 2);
        assert_eq!(r.doubt, 0);
        assert_eq!(r.open_kind, OpenKind::Settled);
        assert!(within_cell_holds(&scored(&[40, 10, 8]), 0));
    }

    #[test]
    fn a_grid_tie_abstains() {
        let r = residual_of(&scored(&[20, 31, 4]), 0);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert_eq!(r.balance, 0);
        assert_eq!(r.doubt, 1);
        assert_eq!(r.open_kind, OpenKind::Unknown);
        assert!(r.grid_tie);
        assert!(!r.raw_tie);
    }

    #[test]
    fn contested_abstain_keeps_evidence_mass() {
        let r = residual_of(&scored(&[0, 0, 0]), 9);
        assert_eq!(r.verdict, Verdict::Abstain);
        assert_eq!(r.open_kind, OpenKind::Contested);
        assert_eq!(r.noul_milli, 500);
    }

    #[test]
    fn one_action_is_ground() {
        let r = residual_of(&scored(&[12]), 1);
        assert_eq!(r.verdict, Verdict::Ground);
    }
}
