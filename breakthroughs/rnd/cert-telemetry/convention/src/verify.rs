//! Row seal and integrity verifier.
//!
//! The seal is SHA-256 of the canonical JSON. The verifier re-derives that
//! seal from the presented row and refuses a malformed row or a digest
//! that does not match.

use crate::cert::{CertificateRow, Layout};
use crate::row::TelemetryRow;
use crate::sha256::{hex32, parse_digest_hex, sha256};

/// Integrity verdict. The names are the extraction verifier's, distinct
/// from the spike transport outcomes `PRESERVED`, `DROPPED`, and
/// `REFUSED-OVERSIZE`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Integrity {
    /// The row decoded and the re-derived seal equals the presented digest.
    Pass,
    /// The row could not be decoded, or the presented JSON is not canonical.
    RefuseMalformed,
    /// The row decoded, and the re-derived seal differs from the presented digest.
    RefuseDigest,
}

impl Integrity {
    /// Stable code.
    pub const fn code(self) -> &'static str {
        match self {
            Self::Pass => "PASS",
            Self::RefuseMalformed => "REFUSE-MALFORMED",
            Self::RefuseDigest => "REFUSE-DIGEST",
        }
    }
}

/// Canonical JSON and lowercase SHA-256 seal of a telemetry row.
pub fn seal_telemetry(row: &TelemetryRow) -> (String, String) {
    let json = row.to_canonical_json();
    let digest = hex32(&sha256(json.as_bytes()));
    (json, digest)
}

/// Canonical JSON and lowercase SHA-256 seal of a certificate row.
pub fn seal_certificate(row: &CertificateRow) -> Option<(String, String)> {
    let json = row.to_canonical_json()?;
    let digest = hex32(&sha256(json.as_bytes()));
    Some((json, digest))
}

/// Verify a telemetry row presented as canonical JSON plus a digest.
pub fn verify_telemetry_json(json: &str, digest_hex: &str) -> Integrity {
    let Some(presented) = parse_digest_hex(digest_hex) else {
        return Integrity::RefuseMalformed;
    };
    let Some(row) = TelemetryRow::from_canonical_json(json) else {
        return Integrity::RefuseMalformed;
    };
    check_seal(row.to_canonical_json().as_bytes(), &presented)
}

/// Verify a telemetry row presented as wire bytes plus a digest.
pub fn verify_telemetry_wire(bytes: &[u8], digest_hex: &str) -> Integrity {
    let Some(presented) = parse_digest_hex(digest_hex) else {
        return Integrity::RefuseMalformed;
    };
    let Some(row) = TelemetryRow::from_wire(bytes) else {
        return Integrity::RefuseMalformed;
    };
    check_seal(row.to_canonical_json().as_bytes(), &presented)
}

/// Verify a certificate row presented as canonical JSON plus a digest.
pub fn verify_certificate_json(json: &str, digest_hex: &str) -> Integrity {
    let Some(presented) = parse_digest_hex(digest_hex) else {
        return Integrity::RefuseMalformed;
    };
    let Some(row) = CertificateRow::from_canonical_json(json) else {
        return Integrity::RefuseMalformed;
    };
    let Some(canonical) = row.to_canonical_json() else {
        return Integrity::RefuseMalformed;
    };
    check_seal(canonical.as_bytes(), &presented)
}

/// Verify a single-record certificate payload plus a digest.
pub fn verify_certificate_wire(layout: Layout, bytes: &[u8], digest_hex: &str) -> Integrity {
    let Some(presented) = parse_digest_hex(digest_hex) else {
        return Integrity::RefuseMalformed;
    };
    let Some(row) = CertificateRow::from_wire(layout, bytes) else {
        return Integrity::RefuseMalformed;
    };
    let Some(canonical) = row.to_canonical_json() else {
        return Integrity::RefuseMalformed;
    };
    check_seal(canonical.as_bytes(), &presented)
}

fn check_seal(canonical_json: &[u8], presented: &[u8; 32]) -> Integrity {
    if sha256(canonical_json) == *presented {
        Integrity::Pass
    } else {
        Integrity::RefuseDigest
    }
}
