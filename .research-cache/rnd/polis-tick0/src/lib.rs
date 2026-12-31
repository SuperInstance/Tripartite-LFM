//! # polis-tick0
//!
//! A deterministic, tick-0 simulation of a small self-governing society: a
//! handful of parties share one commons, every act is a receipt on a hash
//! chain, and the state of the world is nothing but a fold over that chain.
//!
//! ## What this crate is for
//!
//! The constitution it tests makes three concrete claims about how such a
//! society behaves. Each one is a prediction you can lose:
//!
//! 1. **Law sediments from conflict.** A dispute over the shared commons
//!    leaves a standing rule behind, and that rule constrains what happens
//!    afterwards.
//! 2. **Trust edges are rate-asymmetric.** Trust accumulates slowly and is
//!    destroyed quickly; the two rates are not the same size.
//! 3. **Exclusion finds the redemption path.** A party that is excluded has
//!    a way back, and the way back is a recorded sequence of acts rather
//!    than a pardon.
//!
//! The results of an actual run — including the runs that failed — are in
//! `RESULTS.md`. The short version: the claims are *entailed* by the
//! rules, so they either come out or they do not, and the interesting
//! question is whether the emergent-looking pattern survives contact with
//! the run.
//!
//! ## Weak emergence, stated plainly
//!
//! The macro-patterns this crate produces (law, trust asymmetry, exclusion
//! and redemption) are **fully determined by the micro-rules** — the
//! stipulated population, the medium, the seed, the rates — **but they are
//! not deducible without running the rules**. You cannot read the quota out
//! of the agent table, and you cannot read the redemption path out of the
//! trust constants; you have to run it and read the journal.
//!
//! That is **weak emergence**. It is *not* strong emergence. Nobody claims
//! the designer did not choose these primitives: the designer stipulated the
//! medium, the primitives, the seed and the rates, and every macro-pattern
//! here is traceable to that stipulation. What is claimed is that the
//! macro-pattern is more than the micro-rules as a *description* — the
//! rules do not contain the pattern, they *generate* it, and only running
//! them shows you which pattern comes out.
//!
//! ## The three statuses of everything in here
//!
//! - **Seeded** (handed in at tick 0): the six parties, the shared commons,
//!   the initial stock, the regeneration rate, the fixed seed.
//! - **Constitutional** (the frame, neither handed in nor grown): the
//!   receipt chain, the closed action vocabulary, the trust rates, the
//!   exclusion and reparation thresholds.
//! - **Emergent** (grown by running the micro-rules): the quota rule, the
//!   trust matrix's shape, who gets excluded and who gets a way back.
//!
//! ## How it is built
//!
//! - Every act is a receipt on a hash chain (`receipt-ledger`), so the
//!   journal is provably intact and any third party can replay it.
//! - The world-state is a **pure fold** over the journal (`world`): there is
//!   no state anywhere that is not recomputed from receipts. The simulator
//!   keeps no world of its own.
//! - The fold **audits** every receipt against the stipulated rules, so a
//!   journal that contradicts the rules is rejected by name instead of being
//!   quietly believed.
//! - Decision arithmetic is integer-only. There is no floating-point number
//!   anywhere in a decision path, which is what makes two runs of the same
//!   seed byte-identical on any platform.
//!
//! ## Example
//!
//! ```
//! use polis_tick0::{run, DEFAULT_SEED, DEFAULT_TICKS};
//!
//! let r = run(DEFAULT_SEED, DEFAULT_TICKS);
//! let w = r.world().expect("the journal is rule-consistent by construction");
//!
//! // The world-state is a fold: recompute it and get the same answer.
//! let again = r.world().expect("fold is pure");
//! assert_eq!(w, again);
//!
//! // Two runs of the same seed are byte-identical.
//! let twin = run(DEFAULT_SEED, DEFAULT_TICKS);
//! assert_eq!(r.ledger.to_bytes(), twin.ledger.to_bytes());
//!
//! // Every receipt is on one hash chain.
//! let anchor = r.ledger.anchor();
//! assert!(r.ledger.verify(Some(&anchor)).is_ok());
//! ```
//!
//! ## What this crate does not claim
//!
//! It does not claim the pattern is *novel* in the strong-emergence sense.
//! It does not claim the simulation settles anything about real societies,
//! real trust, or real law. It does not claim that a run which produces the
//! predicted pattern proves the pattern is the only one the rules can
//! produce; it claims this seed and these rules produce this pattern, and
//! the ledger lets you check that claim yourself.

#![forbid(unsafe_code)]
#![warn(missing_docs)]

pub mod kinds;
pub mod rng;
pub mod sim;
pub mod world;

pub use kinds::{AgentSpec, Kind, AGENTS, MEDIUM, POLIS};
pub use rng::Rng;
pub use sim::{run, Run, DEFAULT_SEED, DEFAULT_TICKS, GENESIS};
pub use world::{FoldError, World};

/// The README is a doctest, so the outsider-facing prose cannot rot.
#[cfg(doctest)]
#[doc = include_str!("../README.md")]
pub struct ReadmeDoctests;
