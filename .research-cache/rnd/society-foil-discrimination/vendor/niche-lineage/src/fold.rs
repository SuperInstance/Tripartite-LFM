//! World-state is a fold over the niche ledger, attested bodies, and the
//! origin-receipt cognition chain.

use std::collections::{BTreeMap, BTreeSet};

use origin_receipt::{CognitionChain, LatenessVerdict};
use receipt_ledger::Ledger;

use crate::payload::Body;

/// Frozen density threshold: distinct seeds.
pub const SEEDS_MIN: u64 = 5;
/// Frozen density threshold: distinct niches.
pub const NICHES_MIN: u64 = 3;

/// Why a fold refused the journal.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum FoldError {
    /// A ledger position has no attested body.
    MissingBody {
        /// 0-based ledger index.
        seq: u64,
    },
    /// The attested body's digest does not match the receipt.
    DigestMismatch {
        /// 0-based ledger index.
        seq: u64,
    },
    /// A favorite names a niche that was never opened.
    UnknownNiche {
        /// 0-based ledger index.
        seq: u64,
        /// The missing niche id.
        niche_id: String,
    },
    /// A plant names a niche that was never opened.
    PlantUnknownNiche {
        /// 0-based ledger index.
        seq: u64,
        /// The missing niche id.
        niche_id: String,
    },
}

impl core::fmt::Display for FoldError {
    fn fmt(&self, f: &mut core::fmt::Formatter<'_>) -> core::fmt::Result {
        match self {
            Self::MissingBody { seq } => write!(f, "ledger seq {seq} has no attested body"),
            Self::DigestMismatch { seq } => {
                write!(
                    f,
                    "attested body at seq {seq} does not match the receipt digest"
                )
            }
            Self::UnknownNiche { seq, niche_id } => {
                write!(f, "favorite at seq {seq} names unknown niche {niche_id}")
            }
            Self::PlantUnknownNiche { seq, niche_id } => {
                write!(f, "plant at seq {seq} names unknown niche {niche_id}")
            }
        }
    }
}

impl std::error::Error for FoldError {}

/// One niche reconstructed by the fold.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct NicheRow {
    /// Niche address.
    pub niche_id: String,
    /// `niche.parent_niche`.
    pub parent_niche: Option<String>,
    /// Archive shelf addresses.
    pub shelf: Vec<String>,
    /// Room label.
    pub room: String,
    /// Prompt family.
    pub prompt_family: String,
}

/// One adapter reconstructed by the fold.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct AdapterRow {
    /// Adapter address.
    pub adapter_id: String,
    /// `adapter.parent`.
    pub parent: String,
    /// Voice that sedimented into this adapter.
    pub voice: String,
    /// Niche the adapter sedimented from.
    pub niche_id: String,
}

/// One codex entry reconstructed by the fold.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct CodexRow {
    /// Codex address.
    pub address: String,
    /// `codex.parent_address`.
    pub parent_address: String,
    /// Voice this entry records.
    pub voice: String,
}

/// Recognition density for one voice, with denominators.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Density {
    /// Distinct Honest, instrumented seeds that chose this voice.
    pub distinct_seeds: u64,
    /// Distinct niches those recognitions landed in.
    pub distinct_niches: u64,
    /// Instrumented recognition trials that named this voice (Honest or not).
    pub recognition_trials: u64,
    /// Tap favorites that named this voice (excluded from density).
    pub tap_excluded: u64,
    /// Instrumented favorites whose reason was not Honest.
    pub dishonest_excluded: u64,
}

impl Density {
    /// Whether the frozen threshold is crossed.
    pub fn crossed(&self) -> bool {
        self.distinct_seeds >= SEEDS_MIN && self.distinct_niches >= NICHES_MIN
    }
}

/// Folded world-state.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct World {
    /// Niches by id.
    pub niches: BTreeMap<String, NicheRow>,
    /// Adapters by id.
    pub adapters: BTreeMap<String, AdapterRow>,
    /// Codex entries by address.
    pub codex: BTreeMap<String, CodexRow>,
    /// Density by voice.
    pub density: BTreeMap<String, Density>,
    /// Voices that have a successful sediment receipt.
    pub sedimented: BTreeSet<String>,
    /// Tick reconstructed from cron-tick receipts.
    pub tick: u64,
}

impl World {
    /// Density of `voice`, or zeros if the voice was never named.
    pub fn density_of(&self, voice: &str) -> Density {
        self.density.get(voice).cloned().unwrap_or(Density {
            distinct_seeds: 0,
            distinct_niches: 0,
            recognition_trials: 0,
            tap_excluded: 0,
            dishonest_excluded: 0,
        })
    }

    /// Walk adapter → parent niche → parent_niche → … and collect shelves.
    ///
    /// One fold produced `self`; this walk reads only folded pointers.
    pub fn citation_chain(&self, adapter_id: &str) -> Option<CitationChain> {
        let adapter = self.adapters.get(adapter_id)?;
        let mut niches = Vec::new();
        let mut shelves = Vec::new();
        let mut current = adapter.parent.clone();
        let mut guard = 0usize;
        while guard < 64 {
            guard += 1;
            if let Some(niche) = self.niches.get(&current) {
                niches.push(niche.niche_id.clone());
                for addr in &niche.shelf {
                    if !shelves.contains(addr) {
                        shelves.push(addr.clone());
                    }
                }
                match &niche.parent_niche {
                    Some(parent) => current = parent.clone(),
                    None => break,
                }
            } else if self.adapters.contains_key(&current) {
                current = self.adapters.get(&current)?.parent.clone();
            } else {
                break;
            }
        }
        let parent_niche = self
            .niches
            .get(&adapter.niche_id)
            .and_then(|n| n.parent_niche.clone());
        let codex_parent = self
            .codex
            .values()
            .find(|c| c.voice == adapter.voice)
            .map(|c| c.parent_address.clone());
        Some(CitationChain {
            adapter_id: adapter.adapter_id.clone(),
            adapter_parent: adapter.parent.clone(),
            niche_parent: parent_niche,
            codex_parent_address: codex_parent,
            niches,
            shelves,
        })
    }
}

/// Lineage pointers recovered in one fold, plus the shelf walk.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct CitationChain {
    /// Adapter queried.
    pub adapter_id: String,
    /// `adapter.parent`.
    pub adapter_parent: String,
    /// `niche.parent_niche` of the adapter's source niche.
    pub niche_parent: Option<String>,
    /// `codex.parent_address` of the matching codex entry.
    pub codex_parent_address: Option<String>,
    /// Niches walked from the adapter toward the root.
    pub niches: Vec<String>,
    /// Shelf addresses collected on that walk.
    pub shelves: Vec<String>,
}

#[derive(Default)]
struct DensityAcc {
    seeds: BTreeSet<String>,
    niches: BTreeSet<String>,
    recognition_trials: u64,
    tap_excluded: u64,
    dishonest_excluded: u64,
}

/// Fold the niche ledger. Density reads origin-receipt lateness; a
/// Confabulated reason never counts.
pub fn fold(
    ledger: &Ledger,
    bodies: &BTreeMap<u64, Body>,
    cognition: &CognitionChain,
) -> Result<World, FoldError> {
    let mut niches = BTreeMap::new();
    let mut adapters = BTreeMap::new();
    let mut codex = BTreeMap::new();
    let mut acc: BTreeMap<String, DensityAcc> = BTreeMap::new();
    let mut sedimented = BTreeSet::new();
    let mut tick = 0u64;

    for (i, entry) in ledger.iter().enumerate() {
        let seq = i as u64;
        let body = bodies.get(&seq).ok_or(FoldError::MissingBody { seq })?;
        if body.digest() != entry.receipt.payload_digest {
            return Err(FoldError::DigestMismatch { seq });
        }
        match body {
            Body::NicheOpen {
                niche_id,
                parent_niche,
                shelf,
                room,
                prompt_family,
            } => {
                niches.insert(
                    niche_id.clone(),
                    NicheRow {
                        niche_id: niche_id.clone(),
                        parent_niche: parent_niche.clone(),
                        shelf: shelf.clone(),
                        room: room.clone(),
                        prompt_family: prompt_family.clone(),
                    },
                );
            }
            Body::Plant { niche_id, .. } => {
                if !niches.contains_key(niche_id) {
                    return Err(FoldError::PlantUnknownNiche {
                        seq,
                        niche_id: niche_id.clone(),
                    });
                }
            }
            Body::Favorite {
                niche_id,
                voice,
                seed,
                instrumented,
                justification_seq,
                ..
            } => {
                if !niches.contains_key(niche_id) {
                    return Err(FoldError::UnknownNiche {
                        seq,
                        niche_id: niche_id.clone(),
                    });
                }
                let slot = acc.entry(voice.clone()).or_default();
                if !*instrumented {
                    slot.tap_excluded += 1;
                    continue;
                }
                slot.recognition_trials += 1;
                match cognition.query_lateness(*justification_seq) {
                    Some(LatenessVerdict::Honest) => {
                        slot.seeds.insert(seed.clone());
                        slot.niches.insert(niche_id.clone());
                    }
                    _ => {
                        slot.dishonest_excluded += 1;
                    }
                }
            }
            Body::CronTick { tick: t } => {
                tick = *t;
            }
            Body::Sediment {
                voice,
                adapter_id,
                adapter_parent,
                codex_address,
                codex_parent,
                niche_id,
                ..
            } => {
                adapters.insert(
                    adapter_id.clone(),
                    AdapterRow {
                        adapter_id: adapter_id.clone(),
                        parent: adapter_parent.clone(),
                        voice: voice.clone(),
                        niche_id: niche_id.clone(),
                    },
                );
                codex.insert(
                    codex_address.clone(),
                    CodexRow {
                        address: codex_address.clone(),
                        parent_address: codex_parent.clone(),
                        voice: voice.clone(),
                    },
                );
                sedimented.insert(voice.clone());
            }
            Body::SedimentRefuse { .. } | Body::Bequest { .. } => {}
        }
    }

    let mut density = BTreeMap::new();
    for (voice, a) in acc {
        density.insert(
            voice,
            Density {
                distinct_seeds: a.seeds.len() as u64,
                distinct_niches: a.niches.len() as u64,
                recognition_trials: a.recognition_trials,
                tap_excluded: a.tap_excluded,
                dishonest_excluded: a.dishonest_excluded,
            },
        );
    }

    Ok(World {
        niches,
        adapters,
        codex,
        density,
        sedimented,
        tick,
    })
}
