//! The world-state is a fold over the journal.
//!
//! [`World::fold`] is a pure function of the genesis declaration and the
//! ledger entries: it recomputes the commons stock, the trust matrix, the
//! standing flags, the active rule and the regeneration rate from the
//! receipts alone — no side channel, no mutable state outside the ledger.
//! Anything an agent "did" that is not in the journal never happened in the
//! polis, and anything the fold computes can be re-derived by anyone holding
//! the same journal.
//!
//! The fold also AUDITS every receipt against the stipulated micro-rules:
//! a verdict that contradicts the rules (an accepted over-quota take, a
//! witness with no act to witness, an act whose witnesses are incomplete, a
//! reinstatement with no reparation behind it) is a [`FoldError`], not a
//! silent effect. This is the anti-vacuity discipline in code: every
//! constraint names a failure mode that can actually occur, and the tamper
//! tests fire each of them.
//!
//! What the fold does NOT do is re-decide the polis's judgement. *Whether*
//! to exclude an agent is a discretionary act of enforcement (it is
//! receipted as such); *whether* the exclusion receipt is mechanically
//! coherent — the agent was not already excluded, the reinstatement is
//! backed by enough receipted reparation — is mechanically checkable, and
//! is checked here.

use receipt_ledger::{Entry, Refusal, Verdict};

use crate::kinds::{self, Kind, AGENTS, MEDIUM, POLIS};

/// Number of stipulated agents.
pub const N: usize = 6;
/// Trust edge cap (and floor at 0). Integer-only.
pub const TRUST_CAP: i64 = 64;
/// Trust every directed edge opens with: the polis's standing credit
/// toward a stranger. Without a non-zero opening credit a break has
/// nothing to remove, and the asymmetry between building and breaking
/// trust would be unobservable rather than merely small.
pub const INITIAL_TRUST: i64 = 12;
/// Trust build rate per witnessed lawful act.
pub const TRUST_BUILD: i64 = 1;
/// Trust break rate per witnessed violation.
pub const TRUST_BREAK: i64 = 4;
/// Repair units an excluded agent must bank before it can stand again.
pub const REPAIR_GOAL: u64 = 24;

/// The trust rates the micro-rules stipulate.
///
/// Build and break rates are the *only* place the trust asymmetry enters
/// the simulation: every other trust quantity in this crate is measured off
/// the journal. [`World::fold_with_rates`] takes the rates as data so that
/// a control run can set them equal and watch the measured asymmetry
/// disappear — which is what makes the asymmetry claim a claim about the
/// run rather than about the constants.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Rates {
    /// Trust gained per witnessed lawful act.
    pub build: i64,
    /// Trust lost per witnessed violation.
    pub break_rate: i64,
}

/// The stipulated rates.
pub const DEFAULT_RATES: Rates = Rates {
    build: TRUST_BUILD,
    break_rate: TRUST_BREAK,
};

/// The trust event a witnessed act produces, if any.
///
/// A lawful act — a tended act, or a draw within the quota — confirms the
/// observers' model of the actor and builds trust. A *violation* — drawing
/// above an adopted quota, or drawing at all without standing — falsifies
/// it and breaks trust. A draw refused because the commons was empty is
/// neither: scarcity is not wrongdoing, so it neither builds nor breaks.
pub fn trust_event_for(act: Kind, verdict: Verdict) -> Option<TrustEvent> {
    match (act, verdict) {
        // Trust is EARNED by repair: labour tendered to the shared project.
        (Kind::Tend(_), Verdict::Accept) => Some(TrustEvent::Build),
        // Trust is LOST by violation: drawing above the adopted quota, or
        // drawing at all without standing.
        (
            Kind::Take(_),
            Verdict::Refuse {
                why: Refusal::Rung, ..
            },
        ) => Some(TrustEvent::Break),
        (
            Kind::Take(_),
            Verdict::Refuse {
                why: Refusal::Budget,
                ..
            },
        ) => Some(TrustEvent::Break),
        // A lawful draw carries no judgment, and a draw refused for want
        // of stock is scarcity rather than wrongdoing.
        _ => None,
    }
}

/// The trust event a witnessed act produces, if any.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum TrustEvent {
    /// The witness's trust in the acted built (+TRUST_BUILD).
    Build,
    /// The witness's trust in the acted broke (-TRUST_BREAK).
    Break,
}

/// Why a fold failed: every variant names a failure mode that can occur.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum FoldError {
    /// The genesis declaration does not carry the stipulated fields.
    MalformedGenesis,
    /// A receipt's action_kind is not in the closed vocabulary.
    BadKind {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A receipt's actor is not a stipulated agent, medium, or polis.
    UnknownActor {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A witness receipt had no preceding act receipt in the same tick.
    WitnessNoAct {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// An agent witnessed their own act.
    SelfWitness {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A receipt's verdict contradicts the stipulated micro-rules.
    VerdictMismatch {
        /// The receipt's index in the journal.
        index: usize,
        /// The verdict code the stipulated rules require.
        expected: &'static str,
        /// The verdict the receipt actually carries.
        got: Verdict,
    },
    /// An accepted take exceeded the commons stock at that moment.
    TakeBeyondStock {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A witness kind did not match the act it witnessed.
    WitnessMismatch {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// An act that owes witnesses did not receive all of them before the
    /// next act arrived.
    IncompleteWitnesses {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A rule was adopted with no matching proposal on the record, was
    /// adopted by the very agent that proposed it (no co-signature), or
    /// was adopted against a proposal an earlier adoption already
    /// consumed (a stale proposal authorizes nothing).
    AdoptWithoutProposal {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// An agent that was already excluded was excluded again.
    DoubleExclusion {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// An agent was excluded while some incoming trust edge was still
    /// standing — the constitution's own criterion ("all edges dropped")
    /// was not met.
    ExcludeWithoutDroppedEdges {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// An agent was excluded with no violation on the record since its
    /// standing last changed.
    ExcludeWithoutViolation {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A standing was restored for an agent that was never excluded.
    ReinstateWhileIncluded {
        /// The receipt's index in the journal.
        index: usize,
    },
    /// A standing was restored without the stipulated reparation banked.
    ReinstateWithoutReparation {
        /// The receipt's index in the journal.
        index: usize,
    },
}

impl core::fmt::Display for FoldError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Self::MalformedGenesis => f.write_str("genesis declaration is malformed"),
            Self::BadKind { index } => write!(f, "receipt {index}: unknown action kind"),
            Self::UnknownActor { index } => write!(f, "receipt {index}: unknown actor"),
            Self::WitnessNoAct { index } => write!(f, "receipt {index}: witness with no act"),
            Self::SelfWitness { index } => write!(f, "receipt {index}: self-witness"),
            Self::VerdictMismatch {
                index,
                expected,
                got,
            } => {
                write!(
                    f,
                    "receipt {index}: verdict {got:?} but rules require {expected}"
                )
            }
            Self::TakeBeyondStock { index } => {
                write!(f, "receipt {index}: accepted take beyond stock")
            }
            Self::WitnessMismatch { index } => {
                write!(f, "receipt {index}: witness kind does not match the act")
            }
            Self::IncompleteWitnesses { index } => {
                write!(
                    f,
                    "receipt {index}: act did not receive all witness receipts"
                )
            }
            Self::AdoptWithoutProposal { index } => {
                write!(
                    f,
                    "receipt {index}: rule adopted without a co-signed proposal"
                )
            }
            Self::DoubleExclusion { index } => {
                write!(f, "receipt {index}: agent was already excluded")
            }
            Self::ExcludeWithoutDroppedEdges { index } => {
                write!(f, "receipt {index}: exclusion without every edge dropped")
            }
            Self::ExcludeWithoutViolation { index } => {
                write!(
                    f,
                    "receipt {index}: exclusion with no violation on the record"
                )
            }
            Self::ReinstateWhileIncluded { index } => {
                write!(f, "receipt {index}: agent was not excluded")
            }
            Self::ReinstateWithoutReparation { index } => {
                write!(
                    f,
                    "receipt {index}: reinstatement without reparation banked"
                )
            }
        }
    }
}

impl std::error::Error for FoldError {}

/// What the last act receipt was (for witness resolution).
#[derive(Clone, Copy)]
struct LastAct {
    agent: usize,
    tick: u64,
}

/// Pending witness obligations after an act that owes witnesses.
#[derive(Clone, Copy)]
struct Pending {
    event: TrustEvent,
    tick: u64,
    seen: usize,
}

/// The world-state: a pure fold over the journal.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct World {
    /// The tick of the last receipt (0 before any).
    pub tick: u64,
    /// Commons stock.
    pub commons: i64,
    /// `trust[observer][trusted]`, clamped to `0..=TRUST_CAP`.
    pub trust: [[i64; N]; N],
    /// Standing flags: true = excluded.
    pub excluded: [bool; N],
    /// The active quota rule, if adopted.
    pub rule: Option<u64>,
    /// `(tick, quota)` of the adopted rule, if any.
    pub adopted: Option<(u64, u64)>,
    /// Repair units each excluded agent has banked toward reinstatement.
    pub repair_since_exclusion: [u64; N],
    /// Every take refusal in the tick of the last receipt.
    pub refused_take_last_tick: [u64; N],
    /// Every *rule* refusal (over-quota take) in the tick of the last receipt.
    pub refused_budget_last_tick: [u64; N],
    /// Take refusals (violations) since the agent's standing last changed.
    pub violations_since_standing: [u64; N],
    /// How many times an edge hit the floor after being above it.
    pub floor_hits: usize,
    /// How many times an edge hit the cap.
    pub cap_hits: usize,
    /// Disputes declared.
    pub disputes: u64,
    /// The tick of the *first* dispute.
    pub first_dispute_tick: Option<u64>,
    /// Accepted tend receipts recorded after the first dispute.
    pub tends_after_dispute: u64,
    /// Accepted take units over the whole run.
    pub total_taken_units: u64,
    /// Accepted takes over the whole run.
    pub accepted_takes: u64,
    /// Take refusals over the whole run.
    pub total_refusals: u64,
    /// Take refusals that happened while a rule was active.
    pub refusals_under_rule: u64,
    /// Take refusals for want of stock (scarcity, not wrongdoing).
    pub infeasible_refusals: u64,
    /// Stipulated regeneration per tick (from genesis).
    pub regen_per_tick: u64,
    /// Stipulated initial stock (from genesis).
    pub initial_stock: i64,
    /// The commons' carrying capacity (from genesis): the medium will not
    /// hold more than this, so the commons cannot grow without bound.
    pub cap: i64,
    /// Every realised trust step, in journal order:
    /// `(observer, trusted, delta)`.
    pub trust_steps: Vec<(usize, usize, i64)>,
}

impl World {
    /// The stipulated initial world, from a genesis declaration.
    pub fn from_genesis(genesis: &[u8]) -> Result<Self, FoldError> {
        let text = core::str::from_utf8(genesis).map_err(|_| FoldError::MalformedGenesis)?;
        let mut stock: Option<i64> = None;
        let mut regen: Option<u64> = None;
        let mut cap: Option<i64> = None;
        for part in text.split('|') {
            if let Some(v) = part.strip_prefix("stock=") {
                stock = v.parse().ok();
            } else if let Some(v) = part.strip_prefix("regen=") {
                regen = v.parse().ok();
            } else if let Some(v) = part.strip_prefix("cap=") {
                cap = v.parse().ok();
            }
        }
        let stock = stock.ok_or(FoldError::MalformedGenesis)?;
        let regen = regen.ok_or(FoldError::MalformedGenesis)?;
        let cap = cap.ok_or(FoldError::MalformedGenesis)?;
        Ok(Self {
            tick: 0,
            commons: stock,
            trust: [[INITIAL_TRUST; N]; N],
            excluded: [false; N],
            rule: None,
            adopted: None,
            repair_since_exclusion: [0; N],
            refused_take_last_tick: [0; N],
            refused_budget_last_tick: [0; N],
            violations_since_standing: [0; N],
            floor_hits: 0,
            cap_hits: 0,
            disputes: 0,
            first_dispute_tick: None,
            tends_after_dispute: 0,
            total_taken_units: 0,
            accepted_takes: 0,
            total_refusals: 0,
            refusals_under_rule: 0,
            infeasible_refusals: 0,
            regen_per_tick: regen,
            initial_stock: stock,
            cap,
            trust_steps: Vec::new(),
        })
    }

    /// Fold the journal into a world-state, at the stipulated trust rates.
    pub fn fold(genesis: &[u8], entries: &[Entry]) -> Result<Self, FoldError> {
        Self::fold_with_rates(genesis, entries, &DEFAULT_RATES)
    }

    /// Fold the journal into a world-state, at the given trust rates.
    ///
    /// The rates are the only thing this function takes that is not in the
    /// journal; every other quantity it reports is derived from the
    /// receipts. Passing equal rates is the control that shows the
    /// measured asymmetry is a property of the run.
    pub fn fold_with_rates(
        genesis: &[u8],
        entries: &[Entry],
        rates: &Rates,
    ) -> Result<Self, FoldError> {
        let mut w = Self::from_genesis(genesis)?;
        let mut last_act: Option<LastAct> = None;
        let mut pending: Option<Pending> = None;
        let mut cur_tick: u64 = 0;
        let mut proposal: Option<(u64, usize)> = None;

        for (index, entry) in entries.iter().enumerate() {
            let r = &entry.receipt;
            let tick = r.timestamp_logical >> 16;
            if tick > cur_tick {
                cur_tick = tick;
                w.tick = tick;
                w.refused_take_last_tick = [0; N];
                w.refused_budget_last_tick = [0; N];
            }
            let accepted = r.verdict.accepted();
            let kind = kinds::parse_kind(r.action_kind).ok_or(FoldError::BadKind { index })?;

            // Actor legitimacy per kind.
            let actor_agent = kinds::agent_index(r.actor);
            match kind {
                Kind::Regen(_) => {
                    if r.actor != MEDIUM {
                        return Err(FoldError::UnknownActor { index });
                    }
                }
                Kind::Exclude(_) | Kind::Reinstated(_) | Kind::Dispute => {
                    if r.actor != POLIS {
                        return Err(FoldError::UnknownActor { index });
                    }
                }
                _ => {
                    if actor_agent.is_none() {
                        return Err(FoldError::UnknownActor { index });
                    }
                }
            }

            // Close any pending witness obligation before the next act.
            if matches!(kind, Kind::Take(_) | Kind::Tend(_)) {
                if let Some(p) = pending {
                    if p.seen < N - 1 {
                        return Err(FoldError::IncompleteWitnesses { index });
                    }
                    pending = None;
                }
            }

            // A take the commons cannot cover must never be recorded as
            // accepted. This is checked BEFORE the verdict audit, so the
            // fault is named as what it is rather than as a mismatch
            // against a verdict that would itself have been wrong.
            if let Kind::Take(n) = kind {
                if accepted && n as i64 > w.commons {
                    return Err(FoldError::TakeBeyondStock { index });
                }
            }

            // Verdict audit against the stipulated micro-rules.
            let expected = match kind {
                Kind::Take(n) => {
                    let i = actor_agent.expect("audited above");
                    if w.excluded[i] {
                        // An excluded agent has no standing to draw at all.
                        "REFUSE-RUNG"
                    } else if let Some(q) = w.rule {
                        if n > q {
                            // The law says no: the draw exceeds the quota.
                            "REFUSE-BUDGET"
                        } else if n as i64 > w.commons {
                            // The commons cannot cover the draw.
                            "REFUSE-INFEASIBLE"
                        } else {
                            "ACCEPT"
                        }
                    } else if n as i64 > w.commons {
                        "REFUSE-INFEASIBLE"
                    } else {
                        "ACCEPT"
                    }
                }
                _ => "ACCEPT",
            };
            if r.verdict.code() != expected {
                return Err(FoldError::VerdictMismatch {
                    index,
                    expected,
                    got: r.verdict,
                });
            }

            // Effects and per-kind bookkeeping (only accepted receipts act).
            match kind {
                Kind::Take(n) => {
                    let i = actor_agent.expect("audited above");
                    if accepted {
                        // The stock was already checked above.
                        w.commons -= n as i64;
                        w.total_taken_units += n;
                        w.accepted_takes += 1;
                    } else {
                        w.refused_take_last_tick[i] += 1;
                        w.total_refusals += 1;
                        match r.verdict.refusal() {
                            Some(Refusal::Budget) => {
                                w.refused_budget_last_tick[i] += 1;
                                w.violations_since_standing[i] += 1;
                                if w.rule.is_some() {
                                    w.refusals_under_rule += 1;
                                }
                            }
                            Some(Refusal::Infeasible) => {
                                w.infeasible_refusals += 1;
                            }
                            Some(Refusal::Rung) => {
                                w.violations_since_standing[i] += 1;
                            }
                            _ => {}
                        }
                    }
                    last_act = Some(LastAct { agent: i, tick });
                    if let Some(event) = trust_event_for(kind, r.verdict) {
                        pending = Some(Pending {
                            event,
                            tick,
                            seen: 0,
                        });
                    }
                }
                Kind::Tend(n) => {
                    let i = actor_agent.expect("audited above");
                    if accepted {
                        // Labour tendered to the shared project does not
                        // change the stock: the commons is the medium's, and
                        // only the medium's regeneration replenishes it.
                        // Tending builds trust and banks reparation.
                        if w.excluded[i] {
                            w.repair_since_exclusion[i] += n;
                        }
                        if w.first_dispute_tick.is_some()
                            && tick > w.first_dispute_tick.unwrap_or(0)
                        {
                            w.tends_after_dispute += 1;
                        }
                    }
                    last_act = Some(LastAct { agent: i, tick });
                    if let Some(event) = trust_event_for(kind, r.verdict) {
                        pending = Some(Pending {
                            event,
                            tick,
                            seen: 0,
                        });
                    }
                }
                Kind::Regen(n) => {
                    if accepted {
                        w.commons = (w.commons + n as i64).min(w.cap);
                    }
                }
                Kind::Dispute => {
                    w.disputes += 1;
                    if w.first_dispute_tick.is_none() {
                        w.first_dispute_tick = Some(tick);
                    }
                }
                Kind::ProposeQuota(q) => {
                    let proposer = actor_agent.expect("audited above");
                    proposal = Some((q, proposer));
                }
                Kind::AdoptQuota(q) => {
                    let adopter = actor_agent.expect("audited above");
                    match proposal {
                        Some((pq, proposer)) if pq == q && proposer != adopter => {}
                        _ => return Err(FoldError::AdoptWithoutProposal { index }),
                    }
                    if accepted {
                        // The proposal is CONSUMED by the adoption it
                        // authorizes: one proposal, one adoption. Without
                        // this the token stays live for the rest of the
                        // journal, and the co-signature audit binds only
                        // the FIRST adoption — a later adoption by
                        // another agent, against the stale proposal,
                        // would fold cleanly bound to no co-signature of
                        // its own. (Caught by the tamper test
                        // `c2_a_stale_proposal_cannot_be_re_adopted`.)
                        proposal = None;
                        w.rule = Some(q);
                        w.adopted = Some((tick, q));
                    }
                }
                Kind::Exclude(i) => {
                    if w.excluded[i] {
                        return Err(FoldError::DoubleExclusion { index });
                    }
                    if !w.all_edges_dropped(i) {
                        return Err(FoldError::ExcludeWithoutDroppedEdges { index });
                    }
                    if w.violations_since_standing[i] == 0 {
                        return Err(FoldError::ExcludeWithoutViolation { index });
                    }
                    if accepted {
                        w.excluded[i] = true;
                        w.repair_since_exclusion[i] = 0;
                        w.violations_since_standing[i] = 0;
                    }
                }
                Kind::Reinstated(i) => {
                    if !w.excluded[i] {
                        return Err(FoldError::ReinstateWhileIncluded { index });
                    }
                    if w.repair_since_exclusion[i] < REPAIR_GOAL {
                        return Err(FoldError::ReinstateWithoutReparation { index });
                    }
                    if accepted {
                        w.excluded[i] = false;
                        w.violations_since_standing[i] = 0;
                    }
                }
                Kind::WitnessBuild | Kind::WitnessBreak => {
                    let la = last_act.ok_or(FoldError::WitnessNoAct { index })?;
                    if la.tick != tick {
                        return Err(FoldError::WitnessNoAct { index });
                    }
                    let expected_event = match kind {
                        Kind::WitnessBuild => TrustEvent::Build,
                        _ => TrustEvent::Break,
                    };
                    let p = pending.ok_or(FoldError::WitnessNoAct { index })?;
                    if p.event != expected_event || p.tick != tick {
                        return Err(FoldError::WitnessMismatch { index });
                    }
                    let observer = actor_agent.expect("audited above");
                    if observer == la.agent {
                        return Err(FoldError::SelfWitness { index });
                    }
                    let delta = match expected_event {
                        TrustEvent::Build => rates.build,
                        TrustEvent::Break => -rates.break_rate,
                    };
                    let old = w.trust[observer][la.agent];
                    let new = (old + delta).clamp(0, TRUST_CAP);
                    if old > 0 && new == 0 {
                        w.floor_hits += 1;
                    }
                    if new == TRUST_CAP && old < TRUST_CAP {
                        w.cap_hits += 1;
                    }
                    w.trust[observer][la.agent] = new;
                    w.trust_steps.push((observer, la.agent, new - old));
                    let seen = p.seen + 1;
                    pending = if seen >= N - 1 {
                        None
                    } else {
                        Some(Pending {
                            event: expected_event,
                            tick,
                            seen,
                        })
                    };
                }
            }
        }
        if let Some(p) = pending {
            if p.seen < N - 1 {
                let index = entries.len().saturating_sub(1);
                return Err(FoldError::IncompleteWitnesses { index });
            }
        }
        Ok(w)
    }

    /// Whether every incoming edge of agent `i` has been dropped to the
    /// floor — the criterion the constitution gives for exclusion
    /// ("all edges dropped"), read straight off the trust matrix.
    pub fn all_edges_dropped(&self, i: usize) -> bool {
        let mut j = 0;
        while j < N {
            if j != i && self.trust[j][i] > 0 {
                return false;
            }
            j += 1;
        }
        true
    }

    /// The directed trust of every agent, in agent order.
    pub fn trust_in_array(&self) -> [i64; N] {
        let mut out = [0i64; N];
        let mut i = 0;
        while i < N {
            out[i] = self.trust_in(i);
            i += 1;
        }
        out
    }

    /// Total trust directed at agent `i` (sum over observers).
    pub const fn trust_in(&self, i: usize) -> i64 {
        let mut sum = 0;
        let mut j = 0;
        while j < N {
            if j != i {
                sum += self.trust[j][i];
            }
            j += 1;
        }
        sum
    }
}

/// The measured shape of the trust dynamics over a run.
///
/// Everything here is counted off [`World::trust_steps`]; nothing is
/// assumed. The asymmetry claim is a claim about these numbers, not about
/// the constants that produced them.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct TrustAsymmetry {
    /// Number of upward steps across all edges.
    pub build_steps: u64,
    /// Number of downward steps across all edges.
    pub break_steps: u64,
    /// Trust units gained by the upward steps.
    pub up_units: i64,
    /// Trust units lost by the downward steps.
    pub down_units: i64,
    /// Breaks whose lost level was later fully rebuilt.
    pub recoveries: u64,
    /// Upward steps spent rebuilding those recovered breaks.
    pub rebuild_steps: u64,
    /// Breaks never fully rebuilt (the run ended first).
    pub unrecovered: u64,
}

impl TrustAsymmetry {
    /// Mean upward step, as (numerator, denominator).
    pub const fn mean_up(&self) -> (i64, u64) {
        (self.up_units, self.build_steps)
    }

    /// Mean downward step, as (numerator, denominator).
    pub const fn mean_down(&self) -> (i64, u64) {
        (self.down_units, self.break_steps)
    }

    /// Mean number of upward steps spent rebuilding one broken level.
    pub const fn mean_rebuild_cost(&self) -> (u64, u64) {
        (self.rebuild_steps, self.recoveries)
    }

    /// Whether the measured downward step is at least `k` times the
    /// measured upward step. Integer-only: the comparison is cross-
    /// multiplied, so no rounding enters the verdict.
    pub fn asymmetry_at_least(&self, k: i64) -> bool {
        if self.break_steps == 0 || self.build_steps == 0 {
            return false;
        }
        let down = self.down_units as i128 * self.build_steps as i128;
        let up = self.up_units as i128 * self.break_steps as i128 * k as i128;
        down > up
    }
}

/// One party's redemption path: the exclusion receipt, the receipted
/// repair acts that followed it, and the reinstatement receipt.
///
/// A path is *constructible* when it can be read out of the journal alone:
/// every term of it is a receipt, and replaying the journal up to the
/// reinstatement shows the party standing again.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct RedemptionPath {
    /// The party that was excluded and later stood again.
    pub agent: &'static str,
    /// The tick the exclusion was receipted on.
    pub excluded_at_tick: u64,
    /// The tick the reinstatement was receipted on.
    pub reinstated_at_tick: u64,
    /// How many receipted repair acts the path contains.
    pub repair_receipts: usize,
    /// How many repair units those acts banked.
    pub repair_units: u64,
}

/// Extract every redemption path from the journal, in receipt order.
///
/// The accounting mirrors the fold's own: a party banks reparation only
/// while it is excluded, its bank is reset when it is excluded, and the
/// path closes when the party is stood again. Parties are tracked
/// *independently*, because several parties can be excluded at once — a
/// single shared "current excluded party" slot would silently drop the
/// repair work of everyone but the last exclusion.
pub fn redemption_paths(entries: &[Entry]) -> Vec<RedemptionPath> {
    let mut excluded = [false; N];
    let mut repair_units = [0u64; N];
    let mut repair_receipts = [0usize; N];
    let mut open: [Option<u64>; N] = [None; N];
    let mut out: Vec<RedemptionPath> = Vec::new();

    for entry in entries {
        let r = &entry.receipt;
        let tick = r.timestamp_logical >> 16;
        let kind = match kinds::parse_kind(r.action_kind) {
            Some(k) => k,
            None => continue,
        };
        let accepted = r.verdict.accepted();
        match kind {
            Kind::Exclude(i) => {
                if accepted {
                    excluded[i] = true;
                    repair_units[i] = 0;
                    repair_receipts[i] = 0;
                    open[i] = Some(tick);
                }
            }
            Kind::Reinstated(i) => {
                if accepted && excluded[i] {
                    out.push(RedemptionPath {
                        agent: AGENTS[i].name,
                        excluded_at_tick: open[i].unwrap_or(tick),
                        reinstated_at_tick: tick,
                        repair_receipts: repair_receipts[i],
                        repair_units: repair_units[i],
                    });
                    excluded[i] = false;
                    open[i] = None;
                }
            }
            Kind::Tend(n) => {
                if !accepted {
                    continue;
                }
                if let Some(i) = kinds::agent_index(r.actor) {
                    if excluded[i] {
                        repair_units[i] += n;
                        repair_receipts[i] += 1;
                    }
                }
            }
            _ => {}
        }
    }
    out
}

/// Measure the trust dynamics of a folded world.
///
/// A "rebuild" is counted when a later upward step restores an edge to the
/// level it held immediately before a downward step.
pub fn trust_asymmetry(w: &World) -> TrustAsymmetry {
    let mut out = TrustAsymmetry::default();
    // Per-edge level, and the outstanding break each edge owes.
    let mut level = w.trust;
    let mut owed: [[Option<i64>; N]; N] = [[None; N]; N];
    for (observer, trusted, delta) in &w.trust_steps {
        if *delta > 0 {
            out.build_steps += 1;
            out.up_units += *delta;
            if owed[*observer][*trusted].is_some() {
                out.rebuild_steps += 1;
                if level[*observer][*trusted] >= owed[*observer][*trusted].unwrap_or(0) {
                    out.recoveries += 1;
                    owed[*observer][*trusted] = None;
                }
            }
        } else if *delta < 0 {
            out.break_steps += 1;
            out.down_units += -*delta;
            owed[*observer][*trusted] = Some(level[*observer][*trusted]);
        }
        level[*observer][*trusted] += delta;
    }
    for row in owed.iter() {
        for o in row.iter() {
            if o.is_some() {
                out.unrecovered += 1;
            }
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;
    use receipt_ledger::{payload_sha256, Hlc, Receipt};

    fn genesis() -> Vec<u8> {
        b"polis-tick0/v1|stock=40|regen=2|cap=60".to_vec()
    }

    fn ts(tick: u64, counter: u16) -> u64 {
        Hlc::new(tick, counter).unwrap().0
    }

    fn receipt(
        actor: &'static str,
        kind: &'static str,
        verdict: Verdict,
        tick: u64,
        c: u16,
    ) -> Entry {
        let r = Receipt::new(
            actor,
            kind,
            payload_sha256(b"x"),
            verdict,
            ts(tick, c),
            None,
        );
        Entry {
            receipt: r,
            head: [0u8; 32],
        }
    }

    #[test]
    fn empty_journal_is_the_genesis_world() {
        let w = World::fold(&genesis(), &[]).unwrap();
        assert_eq!(w.commons, 40);
        assert_eq!(w.tick, 0);
        assert!(w.rule.is_none());
        assert_eq!(w.trust[0][1], INITIAL_TRUST);
    }

    #[test]
    fn malformed_genesis_is_named() {
        assert_eq!(
            World::fold(b"not-a-genesis", &[]),
            Err(FoldError::MalformedGenesis)
        );
    }

    #[test]
    fn an_unknown_actor_is_named() {
        let e = receipt("mallory", "tend-1", Verdict::Accept, 0, 0);
        assert_eq!(
            World::fold(&genesis(), &[e]),
            Err(FoldError::UnknownActor { index: 0 })
        );
    }

    #[test]
    fn a_take_beyond_stock_is_named() {
        let e = receipt("ada", "take-99", Verdict::Accept, 0, 0);
        assert_eq!(
            World::fold(&genesis(), &[e]),
            Err(FoldError::TakeBeyondStock { index: 0 })
        );
    }

    #[test]
    fn adoption_without_a_proposal_is_named() {
        let e = receipt("ada", "adopt-quota-3", Verdict::Accept, 0, 0);
        assert_eq!(
            World::fold(&genesis(), &[e]),
            Err(FoldError::AdoptWithoutProposal { index: 0 })
        );
    }

    #[test]
    fn adoption_by_the_proposer_is_not_co_signed() {
        let p = receipt("ada", "propose-quota-3", Verdict::Accept, 0, 0);
        let a = receipt("ada", "adopt-quota-3", Verdict::Accept, 0, 1);
        assert_eq!(
            World::fold(&genesis(), &[p, a]),
            Err(FoldError::AdoptWithoutProposal { index: 1 })
        );
    }

    #[test]
    fn a_draw_beyond_stock_is_refused_not_accepted() {
        let e = receipt("ada", "take-50", Verdict::refuse(Refusal::Infeasible), 0, 0);
        let w = World::fold(&genesis(), &[e]).unwrap();
        assert_eq!(w.commons, 40);
        assert_eq!(w.infeasible_refusals, 1);
    }
}
