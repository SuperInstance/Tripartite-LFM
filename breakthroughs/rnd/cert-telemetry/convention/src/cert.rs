//! Certificate row: verdict, first-divergence index, and chain-head evidence.
//!
//! Metadata is 5 bytes: verdict byte + row index u32 LE.
//! Verdict bytes follow the spike: 0 = ACCEPT, 1 = INCONCLUSIVE,
//! 2 = COULD-NOT-LOOK, 3 + i = the i-th refusal in the declared order.
//! `0xFF` and every other unmapped byte are corrupt.
//!
//! The 32-byte record cap is the transport constraint the spike measured.
//! This module encodes payloads. It does not send them.

use crate::json::{self, Json};
use crate::sha256::{hex_bytes, parse_hex};

/// Bytes of the certificate metadata: verdict byte + row index u32 LE.
pub const META_LEN: usize = 5;

/// Record payload cap measured by the spike against deadband-link.
pub const MAX_PAYLOAD: usize = 32;

/// Closed refusal vocabulary, in the spike's declared order.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Refusal {
    /// `REFUSE-STALE`
    Stale,
    /// `REFUSE-BUDGET`
    Budget,
    /// `REFUSE-INFEASIBLE`
    Infeasible,
    /// `REFUSE-EVIDENCE`
    Evidence,
    /// `REFUSE-MALFORMED`
    Malformed,
    /// `REFUSE-INCONSISTENT`
    Inconsistent,
    /// `REFUSE-ORIENTATION`
    Orientation,
    /// `REFUSE-DELTA`
    Delta,
    /// `REFUSE-UNCERTIFIED-CLAIM`
    UncertifiedClaim,
    /// `REFUSE-RUNG`
    Rung,
}

impl Refusal {
    /// Every kind, in the order that fixes the wire byte.
    pub const ALL: [Refusal; 10] = [
        Self::Stale,
        Self::Budget,
        Self::Infeasible,
        Self::Evidence,
        Self::Malformed,
        Self::Inconsistent,
        Self::Orientation,
        Self::Delta,
        Self::UncertifiedClaim,
        Self::Rung,
    ];

    /// Published string code.
    pub const fn code(self) -> &'static str {
        match self {
            Self::Stale => "REFUSE-STALE",
            Self::Budget => "REFUSE-BUDGET",
            Self::Infeasible => "REFUSE-INFEASIBLE",
            Self::Evidence => "REFUSE-EVIDENCE",
            Self::Malformed => "REFUSE-MALFORMED",
            Self::Inconsistent => "REFUSE-INCONSISTENT",
            Self::Orientation => "REFUSE-ORIENTATION",
            Self::Delta => "REFUSE-DELTA",
            Self::UncertifiedClaim => "REFUSE-UNCERTIFIED-CLAIM",
            Self::Rung => "REFUSE-RUNG",
        }
    }

    /// Parse a published string code.
    pub fn from_code(code: &str) -> Option<Self> {
        Self::ALL.iter().copied().find(|r| r.code() == code)
    }
}

/// Closed verdict vocabulary carried by a certificate row.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Verdict {
    /// `ACCEPT`, wire byte 0.
    Accept,
    /// `INCONCLUSIVE`, wire byte 1.
    Inconclusive,
    /// `COULD-NOT-LOOK`, wire byte 2.
    CouldNotLook,
    /// A refusal, wire byte `3 + i`.
    Refuse(Refusal),
}

impl Verdict {
    /// Published string code.
    pub const fn code(self) -> &'static str {
        match self {
            Self::Accept => "ACCEPT",
            Self::Inconclusive => "INCONCLUSIVE",
            Self::CouldNotLook => "COULD-NOT-LOOK",
            Self::Refuse(why) => why.code(),
        }
    }

    /// Parse a published string code.
    pub fn from_code(code: &str) -> Option<Self> {
        match code {
            "ACCEPT" => Some(Self::Accept),
            "INCONCLUSIVE" => Some(Self::Inconclusive),
            "COULD-NOT-LOOK" => Some(Self::CouldNotLook),
            other => Refusal::from_code(other).map(Self::Refuse),
        }
    }

    /// Wire byte.
    pub const fn to_byte(self) -> u8 {
        match self {
            Self::Accept => 0,
            Self::Inconclusive => 1,
            Self::CouldNotLook => 2,
            Self::Refuse(why) => refusal_byte(why),
        }
    }

    /// Decode a wire byte. Unmapped bytes, including `0xFF`, are rejected.
    pub fn from_byte(byte: u8) -> Option<Self> {
        match byte {
            0 => Some(Self::Accept),
            1 => Some(Self::Inconclusive),
            2 => Some(Self::CouldNotLook),
            3..=12 => Some(Self::Refuse(Refusal::ALL[(byte - 3) as usize])),
            _ => None,
        }
    }
}

/// Wire byte for a refusal, derived from `Refusal::ALL` order.
pub const fn refusal_byte(r: Refusal) -> u8 {
    let mut i = 0;
    while i < Refusal::ALL.len() {
        if Refusal::ALL[i] as u8 == r as u8 {
            return 3 + i as u8;
        }
        i += 1;
    }
    0xFF
}

/// Certificate metadata bytes.
pub fn meta_bytes(verdict: Verdict, row_index: u32) -> [u8; META_LEN] {
    let mut out = [0u8; META_LEN];
    out[0] = verdict.to_byte();
    out[1..5].copy_from_slice(&row_index.to_le_bytes());
    out
}

/// Decode certificate metadata. An unmapped verdict byte is rejected.
pub fn meta_from_bytes(bytes: &[u8]) -> Option<(Verdict, u32)> {
    if bytes.len() != META_LEN {
        return None;
    }
    let verdict = Verdict::from_byte(bytes[0])?;
    let row_index = u32::from_le_bytes([bytes[1], bytes[2], bytes[3], bytes[4]]);
    Some((verdict, row_index))
}

/// Wire layouts defined by the spike.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Layout {
    /// `[head: 32]`
    Digest32,
    /// `[meta: 5][head: 32]` — 37 bytes, past the record cap.
    Digest32PlusMeta,
    /// `[meta: 5][head: 27]`
    MetaPlusDigest27,
    /// `[meta: 5][head: 16]` — the measured transport shape.
    MetaPlusDigest16,
    /// `[meta: 5]`
    MetaOnly,
    /// Two records: `[head: 32]` and `[meta: 5]`.
    Split,
}

impl Layout {
    /// Name used by the spike results table.
    pub const fn name(self) -> &'static str {
        match self {
            Self::Digest32 => "digest32",
            Self::Digest32PlusMeta => "digest32+meta",
            Self::MetaPlusDigest27 => "meta+digest27",
            Self::MetaPlusDigest16 => "meta+digest16",
            Self::MetaOnly => "meta-only",
            Self::Split => "split",
        }
    }

    /// Parse a layout name.
    pub fn from_name(name: &str) -> Option<Self> {
        match name {
            "digest32" => Some(Self::Digest32),
            "digest32+meta" => Some(Self::Digest32PlusMeta),
            "meta+digest27" => Some(Self::MetaPlusDigest27),
            "meta+digest16" => Some(Self::MetaPlusDigest16),
            "meta-only" => Some(Self::MetaOnly),
            "split" => Some(Self::Split),
            _ => None,
        }
    }

    /// Head bytes this layout carries. `None` means the layout carries no head.
    pub const fn head_len(self) -> Option<usize> {
        match self {
            Self::Digest32 | Self::Digest32PlusMeta | Self::Split => Some(32),
            Self::MetaPlusDigest27 => Some(27),
            Self::MetaPlusDigest16 => Some(16),
            Self::MetaOnly => None,
        }
    }

    /// Whether this layout carries verdict and row index.
    pub const fn carries_meta(self) -> bool {
        !matches!(self, Self::Digest32)
    }

    /// Whether every payload fits one 32-byte record.
    pub const fn fits_record_cap(self) -> bool {
        match self {
            Self::Digest32PlusMeta => false,
            Self::Split => true,
            other => other.statement_len() <= MAX_PAYLOAD,
        }
    }

    /// Bytes the certificate statement occupies before any split.
    pub const fn statement_len(self) -> usize {
        match self {
            Self::Digest32 => 32,
            Self::Digest32PlusMeta => 37,
            Self::MetaPlusDigest27 => 32,
            Self::MetaPlusDigest16 => 21,
            Self::MetaOnly => 5,
            Self::Split => 37,
        }
    }
}

/// One certificate row.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct CertificateRow {
    /// Wire layout.
    pub layout: Layout,
    /// Verdict, present on every layout except `digest32`.
    pub verdict: Option<Verdict>,
    /// First-divergence row index, present on every layout except `digest32`.
    pub row_index: Option<u32>,
    /// Chain-head bytes, truncated to the layout's head length.
    pub head: Option<Vec<u8>>,
}

impl CertificateRow {
    /// Check that the fields match the layout. Does not invent missing fields.
    pub fn validate(&self) -> Option<()> {
        if self.layout.carries_meta() {
            self.verdict?;
            self.row_index?;
        } else if self.verdict.is_some() || self.row_index.is_some() {
            return None;
        }
        match self.layout.head_len() {
            Some(n) => {
                let head = self.head.as_ref()?;
                if head.len() != n {
                    return None;
                }
            }
            None => {
                if self.head.is_some() {
                    return None;
                }
            }
        }
        Some(())
    }

    /// Payload or payloads this layout puts on the wire.
    pub fn payloads(&self) -> Option<Vec<Vec<u8>>> {
        self.validate()?;
        let meta = match (self.verdict, self.row_index) {
            (Some(v), Some(i)) => Some(meta_bytes(v, i)),
            _ => None,
        };
        let head = self.head.as_deref().unwrap_or(&[]);
        Some(match self.layout {
            Layout::Digest32 => vec![head.to_vec()],
            Layout::Digest32PlusMeta => {
                let mut p = meta?.to_vec();
                p.extend_from_slice(head);
                vec![p]
            }
            Layout::MetaPlusDigest27 | Layout::MetaPlusDigest16 => {
                let mut p = meta?.to_vec();
                p.extend_from_slice(head);
                vec![p]
            }
            Layout::MetaOnly => vec![meta?.to_vec()],
            Layout::Split => vec![head.to_vec(), meta?.to_vec()],
        })
    }

    /// Decode one payload for a layout that fits a single record.
    /// `split` is two records and is rejected here.
    pub fn from_wire(layout: Layout, bytes: &[u8]) -> Option<Self> {
        if layout == Layout::Split {
            return None;
        }
        Self::from_payloads(layout, &[bytes])
    }

    /// Decode the payload list for `layout`.
    pub fn from_payloads(layout: Layout, payloads: &[&[u8]]) -> Option<Self> {
        let row = match layout {
            Layout::Digest32 => {
                if payloads.len() != 1 || payloads[0].len() != 32 {
                    return None;
                }
                Self {
                    layout,
                    verdict: None,
                    row_index: None,
                    head: Some(payloads[0].to_vec()),
                }
            }
            Layout::Digest32PlusMeta | Layout::MetaPlusDigest27 | Layout::MetaPlusDigest16 => {
                let head_len = layout.head_len()?;
                if payloads.len() != 1 || payloads[0].len() != META_LEN + head_len {
                    return None;
                }
                let (verdict, row_index) = meta_from_bytes(&payloads[0][..META_LEN])?;
                Self {
                    layout,
                    verdict: Some(verdict),
                    row_index: Some(row_index),
                    head: Some(payloads[0][META_LEN..].to_vec()),
                }
            }
            Layout::MetaOnly => {
                if payloads.len() != 1 {
                    return None;
                }
                let (verdict, row_index) = meta_from_bytes(payloads[0])?;
                Self {
                    layout,
                    verdict: Some(verdict),
                    row_index: Some(row_index),
                    head: None,
                }
            }
            Layout::Split => {
                if payloads.len() != 2 || payloads[0].len() != 32 || payloads[1].len() != META_LEN {
                    return None;
                }
                let (verdict, row_index) = meta_from_bytes(payloads[1])?;
                Self {
                    layout,
                    verdict: Some(verdict),
                    row_index: Some(row_index),
                    head: Some(payloads[0].to_vec()),
                }
            }
        };
        row.validate()?;
        Some(row)
    }

    /// Canonical JSON export. Keys are the fields this layout carries.
    pub fn to_canonical_json(&self) -> Option<String> {
        self.validate()?;
        Some(json::canonical(&self.to_json()?))
    }

    /// Decode canonical JSON. The input must equal the canonical export.
    pub fn from_canonical_json(text: &str) -> Option<Self> {
        let row = Self::from_json_value(&json::parse(text)?)?;
        if row.to_canonical_json()? != text {
            return None;
        }
        Some(row)
    }

    fn to_json(&self) -> Option<Json> {
        let mut pairs = vec![(
            "layout".to_string(),
            Json::Str(self.layout.name().to_string()),
        )];
        if let Some(head) = &self.head {
            pairs.push(("head".to_string(), Json::Str(hex_bytes(head))));
        }
        if let Some(index) = self.row_index {
            pairs.push(("row_index".to_string(), Json::Int(i64::from(index))));
        }
        if let Some(verdict) = self.verdict {
            pairs.push(("verdict".to_string(), Json::Str(verdict.code().to_string())));
        }
        Some(Json::Obj(pairs))
    }

    fn from_json_value(value: &Json) -> Option<Self> {
        let layout_name = match json::obj_get(value, "layout")? {
            Json::Str(s) => s.as_str(),
            _ => return None,
        };
        let layout = Layout::from_name(layout_name)?;
        let keys = json::obj_keys(value)?;
        let mut expected = vec!["layout"];
        if layout.head_len().is_some() {
            expected.push("head");
        }
        if layout.carries_meta() {
            expected.push("row_index");
            expected.push("verdict");
        }
        if keys.len() != expected.len() {
            return None;
        }
        for key in &expected {
            if !keys.contains(key) {
                return None;
            }
        }
        let head = if layout.head_len().is_some() {
            match json::obj_get(value, "head")? {
                Json::Str(s) => Some(parse_hex(s)?),
                _ => return None,
            }
        } else {
            None
        };
        let (verdict, row_index) = if layout.carries_meta() {
            let verdict = match json::obj_get(value, "verdict")? {
                Json::Str(s) => Verdict::from_code(s)?,
                _ => return None,
            };
            let row_index = match json::obj_get(value, "row_index")? {
                Json::Int(n) => u32::try_from(*n).ok()?,
                _ => return None,
            };
            (Some(verdict), Some(row_index))
        } else {
            (None, None)
        };
        let row = Self {
            layout,
            verdict,
            row_index,
            head,
        };
        row.validate()?;
        Some(row)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn refusal_bytes_follow_declared_order() {
        for (i, r) in Refusal::ALL.iter().enumerate() {
            assert_eq!(refusal_byte(*r), 3 + i as u8);
            assert_eq!(Verdict::Refuse(*r).to_byte(), 3 + i as u8);
        }
        assert_eq!(Verdict::Accept.to_byte(), 0);
        assert_eq!(Verdict::Refuse(Refusal::Inconsistent).to_byte(), 8);
        assert!(Verdict::from_byte(13).is_none());
        assert!(Verdict::from_byte(0xFF).is_none());
    }

    #[test]
    fn meta_plus_digest16_is_21_bytes() {
        let row = CertificateRow {
            layout: Layout::MetaPlusDigest16,
            verdict: Some(Verdict::Refuse(Refusal::Inconsistent)),
            row_index: Some(15),
            head: Some(vec![
                0x00, 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88, 0x99, 0xaa, 0xbb, 0xcc, 0xdd,
                0xee, 0xff,
            ]),
        };
        let payloads = row.payloads().unwrap();
        assert_eq!(payloads.len(), 1);
        assert_eq!(payloads[0].len(), 21);
        assert_eq!(payloads[0][0], 8);
        assert_eq!(&payloads[0][1..5], &15u32.to_le_bytes());
        assert_eq!(
            row.to_canonical_json().unwrap(),
            "{\"head\":\"00112233445566778899aabbccddeeff\",\"layout\":\"meta+digest16\",\"row_index\":15,\"verdict\":\"REFUSE-INCONSISTENT\"}"
        );
        assert!(!Layout::Digest32PlusMeta.fits_record_cap());
        assert!(Layout::MetaPlusDigest16.fits_record_cap());
    }
}
