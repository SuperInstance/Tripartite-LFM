//! Certificate behaviour, including the pre-registered kills.

use determinism_cert::base64;
use determinism_cert::cert;
use determinism_cert::envelope;
use determinism_cert::json::Json;
use determinism_cert::sha256::sha256_hex;

use float_rounding_cert::bits::{parse_canonical_hex, same_canonical_bits};
use float_rounding_cert::e4::{
    campaign, generate_inputs, input_digest, ORDERINGS_TESTED, RECORDED_CHUNKED_BITS,
    RECORDED_FIXED_BITS, RECORDED_INPUT_DIGEST,
};
use float_rounding_cert::{issue, seal, verify, PREREG_SHA256};

fn get_mut<'a>(document: &'a mut Json, key: &str) -> &'a mut Json {
    match document {
        Json::Obj(fields) => fields
            .iter_mut()
            .find(|(name, _)| name == key)
            .map(|(_, value)| value)
            .unwrap_or_else(|| panic!("no field {key}")),
        _ => panic!("not an object"),
    }
}

fn reseal(document: Json) -> Json {
    seal(&document)
}

#[test]
fn prereg_digest_matches_the_frozen_file() {
    let bytes = std::fs::read("PREREG.md").expect("PREREG.md");
    let digest = sha256_hex(&bytes);
    assert_eq!(digest, PREREG_SHA256);
}

#[test]
fn the_seeds_reproduce_the_e4_input_and_the_two_documented_orders() {
    let x = generate_inputs();
    assert_eq!(x.len(), 1 << 20);
    assert_eq!(input_digest(&x), RECORDED_INPUT_DIGEST);
    let c = campaign();
    assert_eq!(c.input_digest, RECORDED_INPUT_DIGEST);
    assert_eq!(c.reference_bits(), RECORDED_FIXED_BITS);
    assert_eq!(c.chunked_bits(), RECORDED_CHUNKED_BITS);
    assert!(
        c.control_discriminates,
        "K-CTRL: the E4 control must discriminate"
    );
    assert_eq!(c.orderings.len() as u64, ORDERINGS_TESTED);
    assert_eq!(c.differing.denominator(), 21);
    assert_eq!(c.distinct.denominator(), 21);
}

#[test]
fn hex_width_is_not_a_device_disagreement() {
    assert!(same_canonical_bits("00000000c412e99c", "c412e99c").unwrap());
    assert!(same_canonical_bits("00000000c412e998", "c412e998").unwrap());
    assert_eq!(parse_canonical_hex("00000000c412e99c").unwrap(), 0xc412e99c);
    assert!(!same_canonical_bits("c412e99c", "c412e998").unwrap());
}

#[test]
fn the_genuine_record_verifies_and_the_control_fails_bitwise() {
    let certificate = issue().expect("the E4 record issues");
    let report = verify(&certificate);
    assert!(report.accepted(), "refused: {}", report.detail());
    assert!(report.control_discriminates());
    let derivation = report.derivation().expect("derivation");
    assert_eq!(derivation.pinned_class.as_str(), "bitwise");
    assert_eq!(derivation.unpinned_bitwise_class.as_str(), "FAIL");
    assert_eq!(derivation.order_sensitivity.denominator(), 21);
    let summary = report.summary();
    assert!(
        summary.contains("/21") || summary.contains("of 21"),
        "summary must print the denominator: {summary}"
    );
    assert!(summary.contains("claim A"));
    assert!(!summary.to_ascii_lowercase().contains("understanding-per"));
}

#[test]
fn a_tampered_integrity_digest_is_refused() {
    let mut certificate = issue().expect("issue");
    let integrity = get_mut(&mut certificate, "integrity");
    let digest = get_mut(integrity, "payload_sha256");
    *digest = Json::Str("00".repeat(32));
    let report = verify(&certificate);
    assert!(!report.accepted());
}

#[test]
fn k_o1_a_bitwise_pass_on_the_unpinned_pair_is_refused() {
    let mut certificate = issue().expect("issue");
    // Forge a vacuous certifier: both control observations carry O0 bits,
    // and the bitwise arm is re-issued so it PASSes.
    let o0 = RECORDED_FIXED_BITS.to_le_bytes();
    let body = Json::Obj(vec![
        (
            "claim".into(),
            Json::Obj(vec![
                ("class".into(), Json::Str("bitwise".into())),
                ("bound".into(), Json::Null),
            ]),
        ),
        (
            "artefact".into(),
            Json::Obj(vec![
                ("name".into(), Json::Str("vacuous-unpinned".into())),
                ("dtype".into(), Json::Str("f32".into())),
                ("count".into(), Json::Int(1)),
                ("by_construction".into(), Json::Bool(false)),
            ]),
        ),
        ("fixture_kind".into(), Json::Str("measured".into())),
        (
            "devices".into(),
            Json::Arr(vec![
                Json::Obj(vec![
                    ("id".into(), Json::Str("cpu-o0".into())),
                    ("platform".into(), Json::Str("cpu-rust".into())),
                    ("output_sha256".into(), Json::Str(sha256_hex(&o0))),
                    ("values_b64".into(), Json::Str(base64::encode(&o0))),
                ]),
                Json::Obj(vec![
                    ("id".into(), Json::Str("cpu-o1".into())),
                    ("platform".into(), Json::Str("cpu-rust".into())),
                    ("output_sha256".into(), Json::Str(sha256_hex(&o0))),
                    ("values_b64".into(), Json::Str(base64::encode(&o0))),
                ]),
            ]),
        ),
    ]);
    let (issued, _) = cert::issue(&body).expect("vacuous arm issues");
    let vacuous = cert::verify(&issued);
    assert_eq!(vacuous.decision.as_deref(), Some("PASS"));
    let arms = get_mut(&mut certificate, "arms");
    *get_mut(arms, "unpinned_control_bitwise") = issued;
    let sealed = reseal(certificate);
    let report = verify(&sealed);
    assert!(
        !report.accepted(),
        "K-O1: a bitwise PASS on the unpinned pair must be refused"
    );
}

#[test]
fn k_s3_an_unscaled_enclosure_is_refused() {
    let mut certificate = issue().expect("issue");
    let residual = get_mut(&mut certificate, "residual");
    let enclosure = get_mut(residual, "enclosure");
    *get_mut(enclosure, "scale") = Json::Str("1".into());
    *get_mut(enclosure, "scale_bits") = Json::Int(0);
    let sealed = reseal(certificate);
    let report = verify(&sealed);
    assert!(
        !report.accepted(),
        "K-S3: unscaled enclosure must be refused"
    );
}

#[test]
fn k_s1_ieee_full_conformance_wording_is_refused() {
    let mut certificate = issue().expect("issue");
    let verdict = get_mut(&mut certificate, "verdict");
    *get_mut(verdict, "honest_default") = Json::Str("full IEEE 754-2019 conformance".into());
    let sealed = reseal(certificate);
    let report = verify(&sealed);
    assert!(
        !report.accepted(),
        "K-S1: IEEE-full wording must be refused"
    );
}

#[test]
fn k_a1_claim_b_as_the_result_is_refused() {
    let mut certificate = issue().expect("issue");
    let verdict = get_mut(&mut certificate, "verdict");
    *get_mut(verdict, "claim_b") = Json::Str("understanding-per-compute".into());
    let sealed = reseal(certificate);
    let report = verify(&sealed);
    assert!(
        !report.accepted(),
        "K-A1: claim B as the result must be refused"
    );
}

#[test]
fn a_missing_spec_field_is_refused() {
    let mut certificate = issue().expect("issue");
    let spec = get_mut(&mut certificate, "spec_pinned");
    *get_mut(spec, "rounding") = Json::Str("".into());
    let sealed = reseal(certificate);
    let report = verify(&sealed);
    assert!(!report.accepted());
}

#[test]
fn stored_order_sensitivity_without_rederivation_is_refused() {
    let mut certificate = issue().expect("issue");
    let residual = get_mut(&mut certificate, "residual");
    *get_mut(residual, "orderings_differing_from_reference_over_tested") = Json::Str("0/21".into());
    let sealed = reseal(certificate);
    let report = verify(&sealed);
    assert!(!report.accepted());
}

#[test]
fn pinned_arm_envelope_opens() {
    let certificate = issue().expect("issue");
    let arm = certificate
        .get("arms")
        .and_then(|a| a.get("pinned_o0"))
        .cloned()
        .expect("pinned arm");
    let (statement, _) = envelope::open_envelope(&arm).expect("opens");
    assert!(statement.get("predicate").is_some());
    let report = cert::verify(&arm);
    assert!(report.ok, "{:?}", report.errors);
    assert_eq!(report.decision.as_deref(), Some("PASS"));
}
