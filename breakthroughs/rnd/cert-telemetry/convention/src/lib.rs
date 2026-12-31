//! Cert-row convention extracted from the cert-telemetry spike.
//!
//! A telemetry row is the spike's 12-byte record. A certificate row carries
//! a verdict, the first-divergence index, and chain-head evidence, in one
//! of the six layouts the spike defined. This crate types those rows,
//! exports canonical JSON with sorted keys, seals that JSON with SHA-256,
//! and refuses a row whose seal does not re-derive.
//!
//! The crate has zero third-party dependencies. It does not send records
//! and it does not replay an honest-core chain.
//!
//! ```
//! use cert_telemetry::{seal_telemetry, verify_telemetry_json, Integrity, TelemetryRow};
//!
//! let row = TelemetryRow {
//!     index: 0,
//!     value: 215,
//!     status: 0,
//!     pad: [0, 0, 0],
//! };
//! let (json, digest) = seal_telemetry(&row);
//! assert_eq!(json, "{\"index\":0,\"pad\":[0,0,0],\"status\":0,\"value\":215}");
//! assert_eq!(verify_telemetry_json(&json, &digest), Integrity::Pass);
//! ```

#![forbid(unsafe_code)]
#![doc = include_str!("../README.md")]

mod cert;
mod json;
mod row;
mod sha256;
mod verify;

pub use cert::{
    meta_bytes, meta_from_bytes, refusal_byte, CertificateRow, Layout, Refusal, Verdict,
    MAX_PAYLOAD, META_LEN,
};
pub use row::{TelemetryRow, ROW_LEN};
pub use sha256::{hex32, parse_digest_hex, sha256};
pub use verify::{
    seal_certificate, seal_telemetry, verify_certificate_json, verify_certificate_wire,
    verify_telemetry_json, verify_telemetry_wire, Integrity,
};

/// Spike chain domain. Recorded so a reader can see it is not the row seal.
pub const CHAIN_DOMAIN: &[u8] = b"cert-telemetry/v1";
/// Spike chain genesis. Recorded for the same reason.
pub const CHAIN_GENESIS: &[u8] = b"declared telemetry constraints";
