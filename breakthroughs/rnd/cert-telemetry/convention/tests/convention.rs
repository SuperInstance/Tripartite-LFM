//! Convention checks that are not the frozen kill battery.

use cert_telemetry::{
    seal_certificate, seal_telemetry, CertificateRow, Layout, Refusal, TelemetryRow, Verdict,
    MAX_PAYLOAD, META_LEN, ROW_LEN,
};

#[test]
fn telemetry_wire_roundtrip() {
    let row = TelemetryRow {
        index: 15,
        value: 215,
        status: 1,
        pad: [0, 0, 0],
    };
    assert_eq!(ROW_LEN, 12);
    assert_eq!(TelemetryRow::from_wire(&row.to_wire()), Some(row));
    let (json, digest) = seal_telemetry(&row);
    assert_eq!(
        json,
        "{\"index\":15,\"pad\":[0,0,0],\"status\":1,\"value\":215}"
    );
    assert_eq!(
        digest,
        "666699019dcd4b39f0b45944f88ffb0cbcaf55609ecfaca3959d7ee0f5749b76"
    );
}

#[test]
fn certificate_layouts_keep_spike_lengths() {
    assert_eq!(META_LEN, 5);
    assert_eq!(MAX_PAYLOAD, 32);
    assert_eq!(Layout::Digest32.statement_len(), 32);
    assert_eq!(Layout::Digest32PlusMeta.statement_len(), 37);
    assert_eq!(Layout::MetaPlusDigest27.statement_len(), 32);
    assert_eq!(Layout::MetaPlusDigest16.statement_len(), 21);
    assert_eq!(Layout::MetaOnly.statement_len(), 5);
    assert_eq!(Layout::Split.statement_len(), 37);
    assert!(!Layout::Digest32PlusMeta.fits_record_cap());
    assert!(Layout::MetaPlusDigest16.fits_record_cap());
}

#[test]
fn measured_transport_shape_seals() {
    let row = CertificateRow {
        layout: Layout::MetaPlusDigest16,
        verdict: Some(Verdict::Refuse(Refusal::Inconsistent)),
        row_index: Some(15),
        head: Some(
            cert_telemetry::parse_digest_hex(
                "00112233445566778899aabbccddeeff00112233445566778899aabbccddeeff",
            )
            .unwrap()[..16]
                .to_vec(),
        ),
    };
    let (json, digest) = seal_certificate(&row).unwrap();
    assert_eq!(
        json,
        "{\"head\":\"00112233445566778899aabbccddeeff\",\"layout\":\"meta+digest16\",\"row_index\":15,\"verdict\":\"REFUSE-INCONSISTENT\"}"
    );
    assert_eq!(
        digest,
        "826800d783cb34148ec02a20690d392a442cf1b138879c1b3caa150b80b46166"
    );
    let payloads = row.payloads().unwrap();
    assert_eq!(
        CertificateRow::from_wire(Layout::MetaPlusDigest16, &payloads[0]),
        Some(row)
    );
}

#[test]
fn split_layout_is_two_records() {
    let row = CertificateRow {
        layout: Layout::Split,
        verdict: Some(Verdict::Accept),
        row_index: Some(0),
        head: Some(vec![0u8; 32]),
    };
    let payloads = row.payloads().unwrap();
    assert_eq!(payloads.len(), 2);
    assert_eq!(payloads[0].len(), 32);
    assert_eq!(payloads[1].len(), 5);
    let refs: Vec<&[u8]> = payloads.iter().map(|p| p.as_slice()).collect();
    assert_eq!(
        CertificateRow::from_payloads(Layout::Split, &refs),
        Some(row)
    );
}

#[test]
fn digest32_layout_carries_head_only() {
    let row = CertificateRow {
        layout: Layout::Digest32,
        verdict: None,
        row_index: None,
        head: Some(vec![0xabu8; 32]),
    };
    let json = row.to_canonical_json().unwrap();
    assert_eq!(
        json,
        format!(
            "{{\"head\":\"{}\",\"layout\":\"digest32\"}}",
            "ab".repeat(32)
        )
    );
    assert!(CertificateRow::from_canonical_json(&json).is_some());
}
