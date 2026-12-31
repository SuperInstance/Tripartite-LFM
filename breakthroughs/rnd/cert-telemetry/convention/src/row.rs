//! Telemetry row: the spike's canonical 12-byte record.
//!
//! Wire form: `[index u32 LE][value i32 LE][status u8][pad u8 x 3]`.
//! `status == 1` marks the first-divergence row. Other status bytes are
//! carried as written; the convention does not close the status vocabulary.

use crate::json::{self, Json};

/// Canonical telemetry row length in bytes.
pub const ROW_LEN: usize = 12;

/// One telemetry row.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct TelemetryRow {
    /// Sample index.
    pub index: u32,
    /// Scalar value fed to the deadband gate in the spike.
    pub value: i32,
    /// Status byte. `1` marks first divergence.
    pub status: u8,
    /// Three pad bytes, carried as written.
    pub pad: [u8; 3],
}

impl TelemetryRow {
    /// Encode the canonical 12-byte wire form.
    pub fn to_wire(self) -> [u8; ROW_LEN] {
        let mut out = [0u8; ROW_LEN];
        out[0..4].copy_from_slice(&self.index.to_le_bytes());
        out[4..8].copy_from_slice(&self.value.to_le_bytes());
        out[8] = self.status;
        out[9..12].copy_from_slice(&self.pad);
        out
    }

    /// Decode a canonical 12-byte wire row. Any other length is rejected.
    pub fn from_wire(bytes: &[u8]) -> Option<Self> {
        if bytes.len() != ROW_LEN {
            return None;
        }
        Some(Self {
            index: u32::from_le_bytes([bytes[0], bytes[1], bytes[2], bytes[3]]),
            value: i32::from_le_bytes([bytes[4], bytes[5], bytes[6], bytes[7]]),
            status: bytes[8],
            pad: [bytes[9], bytes[10], bytes[11]],
        })
    }

    /// Canonical JSON export. Keys: `index`, `pad`, `status`, `value`.
    pub fn to_canonical_json(self) -> String {
        json::canonical(&self.to_json())
    }

    /// Decode canonical JSON. The input must be byte-identical to the
    /// canonical export of the decoded row.
    pub fn from_canonical_json(text: &str) -> Option<Self> {
        let row = Self::from_json_value(&json::parse(text)?)?;
        if row.to_canonical_json() != text {
            return None;
        }
        Some(row)
    }

    fn to_json(self) -> Json {
        Json::Obj(vec![
            ("index".to_string(), Json::Int(i64::from(self.index))),
            (
                "pad".to_string(),
                Json::IntArray(self.pad.iter().map(|b| i64::from(*b)).collect()),
            ),
            ("status".to_string(), Json::Int(i64::from(self.status))),
            ("value".to_string(), Json::Int(i64::from(self.value))),
        ])
    }

    fn from_json_value(value: &Json) -> Option<Self> {
        let keys = json::obj_keys(value)?;
        if keys.len() != 4 {
            return None;
        }
        for key in ["index", "pad", "status", "value"] {
            if !keys.contains(&key) {
                return None;
            }
        }
        let index = as_u32(json::obj_get(value, "index")?)?;
        let value_i = as_i32(json::obj_get(value, "value")?)?;
        let status = as_u8(json::obj_get(value, "status")?)?;
        let pad_vals = match json::obj_get(value, "pad")? {
            Json::IntArray(items) if items.len() == 3 => items,
            _ => return None,
        };
        let mut pad = [0u8; 3];
        for (slot, n) in pad.iter_mut().zip(pad_vals.iter()) {
            *slot = u8::try_from(*n).ok()?;
        }
        Some(Self {
            index,
            value: value_i,
            status,
            pad,
        })
    }
}

fn as_u32(value: &Json) -> Option<u32> {
    match value {
        Json::Int(n) => u32::try_from(*n).ok(),
        _ => None,
    }
}

fn as_i32(value: &Json) -> Option<i32> {
    match value {
        Json::Int(n) => i32::try_from(*n).ok(),
        _ => None,
    }
}

fn as_u8(value: &Json) -> Option<u8> {
    match value {
        Json::Int(n) => u8::try_from(*n).ok(),
        _ => None,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn wire_matches_spike_layout() {
        let row = TelemetryRow {
            index: 0,
            value: 215,
            status: 0,
            pad: [0, 0, 0],
        };
        assert_eq!(
            row.to_wire(),
            [0x00, 0x00, 0x00, 0x00, 0xd7, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
        );
        assert_eq!(TelemetryRow::from_wire(&row.to_wire()), Some(row));
        assert_eq!(
            row.to_canonical_json(),
            "{\"index\":0,\"pad\":[0,0,0],\"status\":0,\"value\":215}"
        );
    }

    #[test]
    fn short_wire_is_rejected() {
        assert!(TelemetryRow::from_wire(&[0u8; 11]).is_none());
    }
}
