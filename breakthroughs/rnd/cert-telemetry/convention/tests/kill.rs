//! Frozen kill battery from PRE-REGISTRATION.md.
//! Expected verdicts are the frozen ones. They are not recomputed here.

use cert_telemetry::{
    verify_certificate_json, verify_certificate_wire, verify_telemetry_json, verify_telemetry_wire,
    Integrity, Layout,
};

const T0_JSON: &str = "{\"index\":0,\"pad\":[0,0,0],\"status\":0,\"value\":215}";
const T0_SEAL: &str = "c655bba6da5d85fb8df085c45123baeb268f272a7f4893ead8889f1b5dcf0f66";
const T0_FORGED: &str = "c655bba6da5d85fb8df085c45123baeb268f272a7f4893ead8889f1b5dcf0f60";
const T0_WIRE: [u8; 12] = [
    0x00, 0x00, 0x00, 0x00, 0xd7, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
];

const T1_JSON: &str = "{\"index\":15,\"pad\":[0,0,0],\"status\":1,\"value\":215}";
const T1_SEAL: &str = "666699019dcd4b39f0b45944f88ffb0cbcaf55609ecfaca3959d7ee0f5749b76";

const C0_JSON: &str = "{\"head\":\"00112233445566778899aabbccddeeff\",\"layout\":\"meta+digest16\",\"row_index\":15,\"verdict\":\"REFUSE-INCONSISTENT\"}";
const C0_SEAL: &str = "826800d783cb34148ec02a20690d392a442cf1b138879c1b3caa150b80b46166";
const C0_FORGED: &str = "826800d783cb34148ec02a20690d392a442cf1b138879c1b3caa150b80b46160";

fn c0_wire() -> Vec<u8> {
    let mut out = vec![8u8];
    out.extend_from_slice(&15u32.to_le_bytes());
    out.extend_from_slice(&[
        0x00, 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88, 0x99, 0xaa, 0xbb, 0xcc, 0xdd, 0xee,
        0xff,
    ]);
    out
}

#[test]
fn k1_tampered_telemetry_row_refused() {
    let tampered = "{\"index\":0,\"pad\":[0,0,0],\"status\":1,\"value\":215}";
    assert_eq!(
        verify_telemetry_json(tampered, T0_SEAL),
        Integrity::RefuseDigest
    );
}

#[test]
fn k2_malformed_telemetry_row_refused() {
    assert_eq!(
        verify_telemetry_wire(&T0_WIRE[..11], T0_SEAL),
        Integrity::RefuseMalformed
    );
}

#[test]
fn k3_forged_telemetry_digest_refused() {
    assert_eq!(
        verify_telemetry_json(T0_JSON, T0_FORGED),
        Integrity::RefuseDigest
    );
}

#[test]
fn k4_clean_telemetry_control_passes() {
    assert_eq!(verify_telemetry_json(T0_JSON, T0_SEAL), Integrity::Pass);
}

#[test]
fn k5_tampered_certificate_row_refused() {
    let tampered = "{\"head\":\"00112233445566778899aabbccddeeff\",\"layout\":\"meta+digest16\",\"row_index\":16,\"verdict\":\"REFUSE-INCONSISTENT\"}";
    assert_eq!(
        verify_certificate_json(tampered, C0_SEAL),
        Integrity::RefuseDigest
    );
}

#[test]
fn k6_malformed_certificate_row_refused() {
    let mut wire = c0_wire();
    wire[0] = 13;
    assert_eq!(
        verify_certificate_wire(Layout::MetaPlusDigest16, &wire, C0_SEAL),
        Integrity::RefuseMalformed
    );
}

#[test]
fn k7_forged_certificate_digest_refused() {
    assert_eq!(
        verify_certificate_json(C0_JSON, C0_FORGED),
        Integrity::RefuseDigest
    );
}

#[test]
fn k8_clean_certificate_control_passes() {
    assert_eq!(verify_certificate_json(C0_JSON, C0_SEAL), Integrity::Pass);
}

#[test]
fn m1_missing_status_refused() {
    let missing = "{\"index\":0,\"pad\":[0,0,0],\"value\":215}";
    assert_eq!(
        verify_telemetry_json(missing, T0_SEAL),
        Integrity::RefuseMalformed
    );
}

#[test]
fn m2_unsorted_keys_refused() {
    let unsorted = "{\"value\":215,\"status\":0,\"pad\":[0,0,0],\"index\":0}";
    assert_eq!(
        verify_telemetry_json(unsorted, T0_SEAL),
        Integrity::RefuseMalformed
    );
}

#[test]
fn m3_unknown_verdict_code_refused() {
    let unknown = "{\"head\":\"00112233445566778899aabbccddeeff\",\"layout\":\"meta+digest16\",\"row_index\":15,\"verdict\":\"REFUSE-UNKNOWN\"}";
    assert_eq!(
        verify_certificate_json(unknown, C0_SEAL),
        Integrity::RefuseMalformed
    );
}

#[test]
fn c1_divergence_telemetry_passes() {
    assert_eq!(verify_telemetry_json(T1_JSON, T1_SEAL), Integrity::Pass);
}

#[test]
fn c2_clean_telemetry_wire_passes() {
    assert_eq!(verify_telemetry_wire(&T0_WIRE, T0_SEAL), Integrity::Pass);
}
