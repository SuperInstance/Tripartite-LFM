//! Canonical attested bodies. The ledger stores only the digest; the fold
//! re-hashes the body and refuses a mismatch.

use receipt_ledger::{payload_sha256, Digest};

fn put_str(out: &mut Vec<u8>, s: &str) {
    out.extend_from_slice(&(s.len() as u32).to_le_bytes());
    out.extend_from_slice(s.as_bytes());
}

fn put_opt_str(out: &mut Vec<u8>, s: Option<&str>) {
    match s {
        None => out.push(0),
        Some(v) => {
            out.push(1);
            put_str(out, v);
        }
    }
}

/// One attested payload bound to a ledger receipt by digest.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Body {
    /// A niche opened as a receipt-chain context.
    NicheOpen {
        /// Address of the niche.
        niche_id: String,
        /// Parent niche, when this niche was forked.
        parent_niche: Option<String>,
        /// Archive shelf addresses held by this niche.
        shelf: Vec<String>,
        /// Room label.
        room: String,
        /// Prompt family label.
        prompt_family: String,
    },
    /// A seed planted in a niche.
    Plant {
        /// Niche the seed was planted in.
        niche_id: String,
        /// Seed label.
        seed: String,
    },
    /// A recognition act (favorite) under a criterion.
    Favorite {
        /// Niche where the recognition landed.
        niche_id: String,
        /// Voice that was chosen.
        voice: String,
        /// Criterion the choice was made under.
        criterion: String,
        /// Seed that recognized.
        seed: String,
        /// Post-hoc reason narrative.
        reason: String,
        /// `true` when this favorite is instrumented (counts toward density).
        instrumented: bool,
        /// origin-receipt justification seq for the reason.
        justification_seq: u64,
    },
    /// Clock tick. Never a sedimentation trigger.
    CronTick {
        /// Tick number after the advance.
        tick: u64,
    },
    /// Successful sedimentation: lineage-bearing deposit.
    Sediment {
        /// Voice that crossed the density threshold.
        voice: String,
        /// Adapter deposited by this sediment.
        adapter_id: String,
        /// `adapter.parent`.
        adapter_parent: String,
        /// Codex address deposited by this sediment.
        codex_address: String,
        /// `codex.parent_address`.
        codex_parent: String,
        /// Niche the adapter sedimented from.
        niche_id: String,
        /// Distinct seeds at trigger time.
        distinct_seeds: u64,
        /// Distinct niches at trigger time.
        distinct_niches: u64,
    },
    /// Sedimentation refused; evidence retained.
    SedimentRefuse {
        /// Voice that was proposed.
        voice: String,
        /// Why the attempt was refused.
        reason: String,
        /// Distinct seeds at refusal time.
        distinct_seeds: u64,
        /// Distinct niches at refusal time.
        distinct_niches: u64,
    },
    /// A voice bequeathed along a relay chain.
    Bequest {
        /// Voice being bequeathed.
        voice: String,
        /// Archive address receiving the bequest.
        archive: String,
        /// Relay-receipt verdict label (`Relayed`).
        relay_verdict: String,
    },
}

impl Body {
    /// Canonical encoding of this body.
    pub fn encode_vec(&self) -> Vec<u8> {
        let mut out = Vec::new();
        match self {
            Self::NicheOpen {
                niche_id,
                parent_niche,
                shelf,
                room,
                prompt_family,
            } => {
                out.extend_from_slice(b"NLOPEN1");
                put_str(&mut out, niche_id);
                put_opt_str(&mut out, parent_niche.as_deref());
                out.extend_from_slice(&(shelf.len() as u32).to_le_bytes());
                for addr in shelf {
                    put_str(&mut out, addr);
                }
                put_str(&mut out, room);
                put_str(&mut out, prompt_family);
            }
            Self::Plant { niche_id, seed } => {
                out.extend_from_slice(b"NLPLANT1");
                put_str(&mut out, niche_id);
                put_str(&mut out, seed);
            }
            Self::Favorite {
                niche_id,
                voice,
                criterion,
                seed,
                reason,
                instrumented,
                justification_seq,
            } => {
                out.extend_from_slice(b"NLFAV1");
                put_str(&mut out, niche_id);
                put_str(&mut out, voice);
                put_str(&mut out, criterion);
                put_str(&mut out, seed);
                put_str(&mut out, reason);
                out.push(if *instrumented { 1 } else { 0 });
                out.extend_from_slice(&justification_seq.to_le_bytes());
            }
            Self::CronTick { tick } => {
                out.extend_from_slice(b"NLTICK1");
                out.extend_from_slice(&tick.to_le_bytes());
            }
            Self::Sediment {
                voice,
                adapter_id,
                adapter_parent,
                codex_address,
                codex_parent,
                niche_id,
                distinct_seeds,
                distinct_niches,
            } => {
                out.extend_from_slice(b"NLSED1");
                put_str(&mut out, voice);
                put_str(&mut out, adapter_id);
                put_str(&mut out, adapter_parent);
                put_str(&mut out, codex_address);
                put_str(&mut out, codex_parent);
                put_str(&mut out, niche_id);
                out.extend_from_slice(&distinct_seeds.to_le_bytes());
                out.extend_from_slice(&distinct_niches.to_le_bytes());
            }
            Self::SedimentRefuse {
                voice,
                reason,
                distinct_seeds,
                distinct_niches,
            } => {
                out.extend_from_slice(b"NLREF1");
                put_str(&mut out, voice);
                put_str(&mut out, reason);
                out.extend_from_slice(&distinct_seeds.to_le_bytes());
                out.extend_from_slice(&distinct_niches.to_le_bytes());
            }
            Self::Bequest {
                voice,
                archive,
                relay_verdict,
            } => {
                out.extend_from_slice(b"NLBEQ1");
                put_str(&mut out, voice);
                put_str(&mut out, archive);
                put_str(&mut out, relay_verdict);
            }
        }
        out
    }

    /// SHA-256 of the canonical encoding.
    pub fn digest(&self) -> Digest {
        payload_sha256(&self.encode_vec())
    }

    /// Ledger action-kind label for this body.
    pub fn action_kind(&self) -> &'static str {
        match self {
            Self::NicheOpen { .. } => "niche-open",
            Self::Plant { .. } => "plant-seed",
            Self::Favorite {
                instrumented: true, ..
            } => "favorite",
            Self::Favorite {
                instrumented: false,
                ..
            } => "tap-favorite",
            Self::CronTick { .. } => "cron-tick",
            Self::Sediment { .. } => "sediment",
            Self::SedimentRefuse { .. } => "sediment-refuse",
            Self::Bequest { .. } => "bequest",
        }
    }
}
