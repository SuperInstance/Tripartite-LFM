//! # proof-verification-receipt
//!
//! This crate packages a verification receipt. It is not a Lean kernel.
//! A clean hazard scan is not soundness. A matching export hash is not a
//! faithfulness verdict.
//!
//! `issue()` writes a receipt chain over a small fixture corpus. `verify()`
//! re-derives that chain from the retained bodies. The stored verdict is
//! never trusted.
//!
//! Live independent kernels and `lean-export-index` stay `[design]` on this
//! bounded run. The ingest path for kernel exit codes is in scope.
//!
//! ```rust
//! use proof_verification_receipt::{issue, verify};
//!
//! let certificate = issue().expect("the Clean fixture issues");
//! let report = verify(&certificate);
//! assert!(report.accepted());
//! assert_eq!(
//!     report.companions().map(|c| (c.rebuild_matched, c.rebuild_compared)),
//!     Some((1, 1))
//! );
//! ```

#![forbid(unsafe_code)]
#![warn(missing_docs)]

pub mod axiom;
pub mod chain;
pub mod export;
pub mod fixture;
pub mod fold;
pub mod hex;
pub mod issue;
pub mod job;
pub mod mav;
pub mod policy;
pub mod scan;
pub mod verify;

pub use honest_core::{Refusal, Verdict};
pub use issue::{issue, issue_named, Certificate, Companions, IssueError};
pub use job::{parse_job, Job};
pub use verify::{request_faithfulness, verify, Report};

#[cfg(doctest)]
#[doc = include_str!("../README.md")]
pub struct ReadmeDoctests;
