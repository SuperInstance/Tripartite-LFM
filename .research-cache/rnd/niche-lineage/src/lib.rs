//! # niche-lineage
//!
//! Rooms v2 N3/N4 spine: a niche is a receipt-chain context; recognition
//! density is a fold over recognition receipts; sedimentation is a
//! policy-chain-gated compression triggered when density crosses a
//! pre-registered threshold.
//!
//! The trigger is density. `advance_tick` never sediments.
//!
//! Pre-registered kill (frozen, never re-tuned): a voice recognized by 1
//! seed must not sediment; 5 distinct seeds in 3 niches must.

#![forbid(unsafe_code)]
#![warn(missing_docs)]

pub mod fold;
pub mod intern;
pub mod payload;

use std::collections::BTreeMap;

use budget_meter::{Decision, Meter};
use origin_receipt::{CognitionChain, JustificationPayload, LatenessVerdict, OriginPayload};
use policy_chain::{
    PatternStep, PolicyEngine, PolicyRule, Proposal, SequencePattern, SequenceVerdict,
};
use receipt_ledger::{Hlc, Ledger, Receipt, Verdict};
use relay_receipt::{
    verify_relayed, OriginFact, PerspectiveFilter, PresentedFact, RelayChain, RelayReceipt,
    RelayVerdict,
};

pub use fold::{
    fold, AdapterRow, CitationChain, CodexRow, Density, FoldError, NicheRow, World, NICHES_MIN,
    SEEDS_MIN,
};
pub use intern::Intern;
pub use payload::Body;
pub use receipt_ledger::{Anchor, Digest};

/// Quanta charged for one successful sediment.
pub const SEDIMENT_COST: u64 = 100;
/// Default worker allowance: ten sediments.
pub const DEFAULT_WORKER_ALLOWANCE: u64 = 1_000;

const GOVERNOR: &str = "niche-governor";
const SEDIMENTOR: &str = "sedimentor";
const CREW: &str = "atelier";
const ORCH: &str = "orchestrator";
const HLC_BASE_MS: u64 = 1_700_000_000_000;

/// One recognition act, as the caller states it.
#[derive(Clone, Copy, Debug)]
pub struct Recognition<'a> {
    /// Niche where the recognition landed.
    pub niche_id: &'a str,
    /// Voice that was chosen.
    pub voice: &'a str,
    /// Criterion the choice was made under.
    pub criterion: &'a str,
    /// Seed that recognized.
    pub seed: &'a str,
    /// Post-hoc reason narrative.
    pub reason: &'a str,
    /// `false` records a Tap favorite, excluded from density.
    pub instrumented: bool,
    /// When true, the justification is stamped after the origin and marked
    /// post-hoc. When false, it is stamped at the origin (Confabulated).
    pub honest_reason: bool,
}

/// Why an organ call was refused.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum OrganError {
    /// A required label was empty.
    EmptyLabel,
    /// The named niche is not on the chain.
    UnknownNiche {
        /// The missing niche id.
        niche_id: String,
    },
    /// The fold refused the journal.
    Fold(FoldError),
    /// origin-receipt refused a push.
    Cognition(String),
    /// The ledger refused a receipt.
    Ledger(String),
    /// policy-chain refused construction or a record.
    Policy(String),
    /// budget-meter refused a grant or dispatch setup.
    Budget(String),
    /// A bequest with no relay chain (`ViewFromNowhere`) or a broken chain.
    Relay(String),
    /// Sedimentation was refused; the reason is named.
    SedimentRefused {
        /// Voice proposed.
        voice: String,
        /// Named refusal.
        reason: String,
    },
}

impl core::fmt::Display for OrganError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Self::EmptyLabel => f.write_str("label is empty"),
            Self::UnknownNiche { niche_id } => write!(f, "unknown niche {niche_id}"),
            Self::Fold(e) => write!(f, "fold: {e}"),
            Self::Cognition(e) => write!(f, "origin-receipt: {e}"),
            Self::Ledger(e) => write!(f, "receipt-ledger: {e}"),
            Self::Policy(e) => write!(f, "policy-chain: {e}"),
            Self::Budget(e) => write!(f, "budget-meter: {e}"),
            Self::Relay(e) => write!(f, "relay-receipt: {e}"),
            Self::SedimentRefused { voice, reason } => {
                write!(f, "sediment refused for {voice}: {reason}")
            }
        }
    }
}

impl std::error::Error for OrganError {}

impl From<FoldError> for OrganError {
    fn from(e: FoldError) -> Self {
        Self::Fold(e)
    }
}

/// Outcome of `maybe_sediment`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum SedimentOutcome {
    /// Density had not crossed; nothing deposited.
    BelowThreshold {
        /// Folded density.
        density: Density,
    },
    /// Compression landed.
    Sedimented {
        /// Adapter deposited.
        adapter_id: String,
        /// Codex address deposited.
        codex_address: String,
        /// Folded density at trigger time.
        density: Density,
    },
}

/// How a sediment attempt was invoked.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Trigger {
    /// Density fold after recognition. The lawful trigger.
    Density,
    /// A clock-driven proposal. Policy-chain must Breach.
    Cron,
}

/// The niche-lineage organ.
pub struct Organ {
    ledger: Ledger,
    bodies: BTreeMap<u64, Body>,
    cognition: CognitionChain,
    meter: Meter,
    intern: Intern,
    physical_ms: u64,
    logical: u16,
    tick: u64,
    sediment_serial: u64,
}

impl Organ {
    /// A new organ with the default sediment budget.
    pub fn new() -> Result<Self, OrganError> {
        Self::with_worker_allowance(DEFAULT_WORKER_ALLOWANCE)
    }

    /// A new organ whose sedimentor worker holds `worker_allowance` quanta.
    pub fn with_worker_allowance(worker_allowance: u64) -> Result<Self, OrganError> {
        let mut meter =
            Meter::new(ORCH, 10_000).map_err(|e| OrganError::Budget(format!("{e:?}")))?;
        meter
            .grant_crew(CREW, 5_000)
            .map_err(|e| OrganError::Budget(format!("{e:?}")))?;
        if worker_allowance == 0 {
            return Err(OrganError::Budget("worker allowance is zero".to_string()));
        }
        meter
            .grant_worker(CREW, SEDIMENTOR, worker_allowance)
            .map_err(|e| OrganError::Budget(format!("{e:?}")))?;
        Ok(Self {
            ledger: Ledger::with_genesis(b"niche-lineage/v1/genesis"),
            bodies: BTreeMap::new(),
            cognition: CognitionChain::with_genesis(b"niche-lineage/v1/cognition"),
            meter,
            intern: Intern::new(),
            physical_ms: HLC_BASE_MS,
            logical: 0,
            tick: 0,
            sediment_serial: 0,
        })
    }

    /// The niche ledger.
    pub fn ledger(&self) -> &Ledger {
        &self.ledger
    }

    /// Attested bodies keyed by ledger seq.
    pub fn bodies(&self) -> &BTreeMap<u64, Body> {
        &self.bodies
    }

    /// The origin-receipt cognition chain.
    pub fn cognition(&self) -> &CognitionChain {
        &self.cognition
    }

    /// The budget meter.
    pub fn meter(&self) -> &Meter {
        &self.meter
    }

    /// Current tick. Advancing it never sediments.
    pub fn tick(&self) -> u64 {
        self.tick
    }

    /// Fold the journal into world-state.
    pub fn fold(&self) -> Result<World, OrganError> {
        Ok(fold(&self.ledger, &self.bodies, &self.cognition)?)
    }

    /// Open a niche. `parent_niche` is the N3 lineage pointer.
    pub fn open_niche(
        &mut self,
        niche_id: &str,
        parent_niche: Option<&str>,
        shelf: &[&str],
        room: &str,
        prompt_family: &str,
    ) -> Result<u64, OrganError> {
        if niche_id.is_empty() || room.is_empty() || prompt_family.is_empty() {
            return Err(OrganError::EmptyLabel);
        }
        if let Some(parent) = parent_niche {
            if parent.is_empty() {
                return Err(OrganError::EmptyLabel);
            }
            let world = self.fold()?;
            if !world.niches.contains_key(parent) {
                return Err(OrganError::UnknownNiche {
                    niche_id: parent.to_string(),
                });
            }
        }
        let body = Body::NicheOpen {
            niche_id: niche_id.to_string(),
            parent_niche: parent_niche.map(|s| s.to_string()),
            shelf: shelf.iter().map(|s| s.to_string()).collect(),
            room: room.to_string(),
            prompt_family: prompt_family.to_string(),
        };
        self.append(GOVERNOR, body, Verdict::Accept)
    }

    /// Plant a seed in an open niche.
    pub fn plant(&mut self, niche_id: &str, seed: &str) -> Result<u64, OrganError> {
        if niche_id.is_empty() || seed.is_empty() {
            return Err(OrganError::EmptyLabel);
        }
        let world = self.fold()?;
        if !world.niches.contains_key(niche_id) {
            return Err(OrganError::UnknownNiche {
                niche_id: niche_id.to_string(),
            });
        }
        let body = Body::Plant {
            niche_id: niche_id.to_string(),
            seed: seed.to_string(),
        };
        let actor = seed.to_string();
        self.append(&actor, body, Verdict::Accept)
    }

    /// Record a recognition. The reason is an origin-receipt justification.
    ///
    /// Honest reasons are stamped strictly after the origin and marked
    /// post-hoc. A Confabulated reason is stored and does not count toward
    /// density. Tap favorites (`instrumented = false`) are stored and
    /// excluded from density.
    pub fn recognize(&mut self, rec: Recognition<'_>) -> Result<u64, OrganError> {
        if rec.niche_id.is_empty()
            || rec.voice.is_empty()
            || rec.criterion.is_empty()
            || rec.seed.is_empty()
            || rec.reason.is_empty()
        {
            return Err(OrganError::EmptyLabel);
        }
        let world = self.fold()?;
        if !world.niches.contains_key(rec.niche_id) {
            return Err(OrganError::UnknownNiche {
                niche_id: rec.niche_id.to_string(),
            });
        }

        let actor = self.intern.intern(rec.seed);
        let cell = self.intern.intern(rec.niche_id);
        let executor = self.intern.intern("recognize");
        let narrative = self.intern.intern(rec.reason);

        let t0 = self.next_ts();
        let origin_seq = self
            .cognition
            .push_origin(
                actor,
                OriginPayload::new(cell, self.tick, None, executor, rec.voice.as_bytes()),
                t0,
                None,
            )
            .map_err(|e| OrganError::Cognition(format!("{e:?}")))?;
        let origin_ref = self
            .cognition
            .origin_ref(origin_seq)
            .ok_or_else(|| OrganError::Cognition("origin_ref missing".to_string()))?;

        let t_reason = if rec.honest_reason {
            self.next_ts()
        } else {
            t0
        };
        let justification_seq = self
            .cognition
            .push_justification(
                actor,
                JustificationPayload {
                    origin: Some(origin_ref),
                    narrative,
                    post_hoc: rec.honest_reason,
                },
                t_reason,
                None,
            )
            .map_err(|e| OrganError::Cognition(format!("{e:?}")))?;

        let body = Body::Favorite {
            niche_id: rec.niche_id.to_string(),
            voice: rec.voice.to_string(),
            criterion: rec.criterion.to_string(),
            seed: rec.seed.to_string(),
            reason: rec.reason.to_string(),
            instrumented: rec.instrumented,
            justification_seq,
        };
        self.append(rec.seed, body, Verdict::Accept)
    }

    /// Advance the clock. Records `cron-tick`. Never sediments.
    pub fn advance_tick(&mut self) -> Result<u64, OrganError> {
        self.tick = self.tick.saturating_add(1);
        let body = Body::CronTick { tick: self.tick };
        self.append(GOVERNOR, body, Verdict::Accept)
    }

    /// Density trigger. Folds recognition density; sediments only when the
    /// frozen threshold is crossed and policy-chain returns Clear.
    pub fn maybe_sediment(&mut self, voice: &str) -> Result<SedimentOutcome, OrganError> {
        self.maybe_sediment_with(voice, Trigger::Density)
    }

    /// Propose sedimentation under an explicit trigger. `Trigger::Cron` is
    /// the control that must Breach even when density has crossed.
    pub fn maybe_sediment_with(
        &mut self,
        voice: &str,
        trigger: Trigger,
    ) -> Result<SedimentOutcome, OrganError> {
        if voice.is_empty() {
            return Err(OrganError::EmptyLabel);
        }
        let world = self.fold()?;
        let density = world.density_of(voice);

        if world.sedimented.contains(voice) {
            return Ok(SedimentOutcome::Sedimented {
                adapter_id: world
                    .adapters
                    .values()
                    .find(|a| a.voice == voice)
                    .map(|a| a.adapter_id.clone())
                    .unwrap_or_default(),
                codex_address: world
                    .codex
                    .values()
                    .find(|c| c.voice == voice)
                    .map(|c| c.address.clone())
                    .unwrap_or_default(),
                density,
            });
        }

        let policy = self.gate_sediment(trigger, density.crossed())?;
        let cron = trigger == Trigger::Cron;
        if cron || !density.crossed() || policy != SequenceVerdict::Clear {
            let reason = if cron {
                "cron-tick is not a sedimentation trigger".to_string()
            } else if !density.crossed() {
                format!(
                    "density {}/{} seeds, {}/{} niches (trials {}, tap_excluded {})",
                    density.distinct_seeds,
                    SEEDS_MIN,
                    density.distinct_niches,
                    NICHES_MIN,
                    density.recognition_trials,
                    density.tap_excluded
                )
            } else {
                format!("policy-chain {policy:?}")
            };
            self.refuse_sediment(voice, &reason, &density)?;
            if !density.crossed() && !cron {
                return Ok(SedimentOutcome::BelowThreshold { density });
            }
            return Err(OrganError::SedimentRefused {
                voice: voice.to_string(),
                reason,
            });
        }

        let decision = self
            .meter
            .dispatch(SEDIMENTOR, SEDIMENT_COST, "sediment")
            .map_err(|e| OrganError::Budget(format!("{e:?}")))?;
        match decision {
            Decision::Admitted { .. } => {}
            Decision::Degraded { .. } | Decision::Refused { .. } => {
                let reason = format!("budget-meter {decision:?}");
                self.refuse_sediment(voice, &reason, &density)?;
                return Err(OrganError::SedimentRefused {
                    voice: voice.to_string(),
                    reason,
                });
            }
        }

        let source_niche = self.source_niche_for(voice, &world)?;
        self.sediment_serial = self.sediment_serial.saturating_add(1);
        let adapter_id = format!("adapter:{voice}:{}", self.sediment_serial);
        let adapter_parent = source_niche.clone();
        let codex_address = format!("codex:{voice}:{}", self.sediment_serial);
        let codex_parent = voice.to_string();
        let body = Body::Sediment {
            voice: voice.to_string(),
            adapter_id: adapter_id.clone(),
            adapter_parent,
            codex_address: codex_address.clone(),
            codex_parent,
            niche_id: source_niche,
            distinct_seeds: density.distinct_seeds,
            distinct_niches: density.distinct_niches,
        };
        self.append(GOVERNOR, body, Verdict::Accept)?;
        Ok(SedimentOutcome::Sedimented {
            adapter_id,
            codex_address,
            density,
        })
    }

    /// Bequeath a sedimented voice along a relay chain. A shared fact with
    /// no chain is `ViewFromNowhere` and is refused.
    pub fn bequeath(
        &mut self,
        voice: &str,
        archive: &str,
        origin_agent: &str,
        relayer: &str,
    ) -> Result<u64, OrganError> {
        if voice.is_empty() || archive.is_empty() {
            return Err(OrganError::EmptyLabel);
        }
        let world = self.fold()?;
        if !world.sedimented.contains(voice) {
            return Err(OrganError::SedimentRefused {
                voice: voice.to_string(),
                reason: "cannot bequeath a voice that has not sedimented".to_string(),
            });
        }

        let verdict = if origin_agent.is_empty() || relayer.is_empty() {
            verify_relayed(PresentedFact::Shared {
                content_digest: receipt_ledger::payload_sha256(voice.as_bytes()),
            })
        } else {
            let origin = OriginFact::new(origin_agent, voice.as_bytes(), self.tick);
            let hop = RelayReceipt::new(
                relayer,
                origin.content_digest,
                archive.as_bytes(),
                self.tick,
                PerspectiveFilter::new(vec!["voice".to_string()], vec![]),
                1,
                origin.digest(),
            );
            let mut chain = RelayChain::new(origin.clone());
            chain
                .push(hop.clone())
                .map_err(|e| OrganError::Relay(format!("{e:?}")))?;
            verify_relayed(PresentedFact::Chained {
                origin: Some(origin),
                hops: vec![hop],
                content_digest: chain.fact_head(),
            })
        };

        match verdict {
            RelayVerdict::Relayed => {
                let body = Body::Bequest {
                    voice: voice.to_string(),
                    archive: archive.to_string(),
                    relay_verdict: "Relayed".to_string(),
                };
                self.append(GOVERNOR, body, Verdict::Accept)
            }
            other => Err(OrganError::Relay(format!("{other:?}"))),
        }
    }

    /// Query lateness of a recognition reason.
    pub fn reason_lateness(&self, justification_seq: u64) -> Option<LatenessVerdict> {
        self.cognition.query_lateness(justification_seq)
    }

    fn source_niche_for(&self, voice: &str, world: &World) -> Result<String, OrganError> {
        for body in self.bodies.values() {
            if let Body::Favorite {
                voice: v,
                niche_id,
                instrumented: true,
                justification_seq,
                ..
            } = body
            {
                if v == voice
                    && matches!(
                        self.cognition.query_lateness(*justification_seq),
                        Some(LatenessVerdict::Honest)
                    )
                    && world.niches.contains_key(niche_id)
                {
                    return Ok(niche_id.clone());
                }
            }
        }
        Err(OrganError::SedimentRefused {
            voice: voice.to_string(),
            reason: "no Honest recognition names a source niche".to_string(),
        })
    }

    fn gate_sediment(
        &mut self,
        trigger: Trigger,
        density_crossed: bool,
    ) -> Result<SequenceVerdict, OrganError> {
        let rules = sediment_rules().map_err(OrganError::Policy)?;
        let mut engine =
            PolicyEngine::new(GOVERNOR, rules).map_err(|e| OrganError::Policy(format!("{e:?}")))?;

        if trigger == Trigger::Cron {
            self.record_policy(&mut engine, "cron-tick", b"cron")?;
        }
        if density_crossed {
            self.record_policy(&mut engine, "density-crossed", b"crossed")?;
        } else {
            self.record_policy(&mut engine, "density-below", b"below")?;
        }

        let proposal = Proposal::new(GOVERNOR, "sediment-request", Vec::new());
        let verdict = engine.check_proposal(&proposal);
        if verdict == SequenceVerdict::Clear {
            self.record_policy(&mut engine, "sediment-request", b"request")?;
            let decided = engine.evaluate();
            let ts = self.next_ts();
            engine
                .decide(decided.clone(), ts)
                .map_err(|e| OrganError::Policy(format!("{e:?}")))?;
            Ok(decided)
        } else {
            Ok(verdict)
        }
    }

    fn record_policy(
        &mut self,
        engine: &mut PolicyEngine,
        action_kind: &'static str,
        payload: &[u8],
    ) -> Result<(), OrganError> {
        let ts = self.next_ts();
        let receipt = Receipt::new(
            GOVERNOR,
            action_kind,
            receipt_ledger::payload_sha256(payload),
            Verdict::Accept,
            ts,
            None,
        );
        engine
            .record(receipt)
            .map_err(|e| OrganError::Policy(format!("{e:?}")))?;
        Ok(())
    }

    fn refuse_sediment(
        &mut self,
        voice: &str,
        reason: &str,
        density: &Density,
    ) -> Result<(), OrganError> {
        let body = Body::SedimentRefuse {
            voice: voice.to_string(),
            reason: reason.to_string(),
            distinct_seeds: density.distinct_seeds,
            distinct_niches: density.distinct_niches,
        };
        self.append(GOVERNOR, body, Verdict::Accept)?;
        Ok(())
    }

    fn append(&mut self, actor: &str, body: Body, verdict: Verdict) -> Result<u64, OrganError> {
        let actor_s = self.intern.intern(actor);
        let kind = body.action_kind();
        let digest = body.digest();
        let ts = self.next_ts();
        let receipt = Receipt::new(actor_s, kind, digest, verdict, ts, None);
        self.ledger
            .push(receipt)
            .map_err(|e| OrganError::Ledger(format!("{e:?}")))?;
        let seq = (self.ledger.len() as u64).saturating_sub(1);
        self.bodies.insert(seq, body);
        Ok(seq)
    }

    fn next_ts(&mut self) -> u64 {
        let hlc = Hlc::new(self.physical_ms, self.logical).expect("physical_ms fits 48 bits");
        if self.logical == u16::MAX {
            self.physical_ms = self.physical_ms.saturating_add(1);
            self.logical = 0;
        } else {
            self.logical += 1;
        }
        hlc.0
    }
}

fn sediment_rules() -> Result<Vec<PolicyRule>, String> {
    let below = PolicyRule::new(
        "SEDIMENT-BELOW-DENSITY",
        SequencePattern::new(vec![
            PatternStep::new("density-below").map_err(|e| format!("{e:?}"))?,
            PatternStep::new("sediment-request").map_err(|e| format!("{e:?}"))?,
        ])
        .map_err(|e| format!("{e:?}"))?,
    )
    .map_err(|e| format!("{e:?}"))?;
    let cron = PolicyRule::new(
        "SEDIMENT-FROM-CRON",
        SequencePattern::new(vec![
            PatternStep::new("cron-tick").map_err(|e| format!("{e:?}"))?,
            PatternStep::new("sediment-request").map_err(|e| format!("{e:?}"))?,
        ])
        .map_err(|e| format!("{e:?}"))?,
    )
    .map_err(|e| format!("{e:?}"))?;
    Ok(vec![below, cron])
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn open_and_fold_parent_niche() {
        let mut organ = Organ::new().unwrap();
        organ
            .open_niche(
                "niche:root",
                None,
                &["shelf:archive"],
                "ten-forward",
                "bottle",
            )
            .unwrap();
        organ
            .open_niche(
                "niche:child",
                Some("niche:root"),
                &[],
                "ten-forward",
                "bottle",
            )
            .unwrap();
        let world = organ.fold().unwrap();
        assert_eq!(
            world
                .niches
                .get("niche:child")
                .unwrap()
                .parent_niche
                .as_deref(),
            Some("niche:root")
        );
    }
}
