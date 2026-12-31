# cert-telemetry

Typed cert rows for the convention measured by the cert-telemetry spike.
A telemetry sample is a 12-byte record. A first-divergence certificate
carries a verdict, the row index, and chain-head evidence. This crate
exports those rows as canonical JSON, seals the JSON with SHA-256, and
refuses a row whose seal does not re-derive.

The crate is unpublished (`publish = false`). It has zero third-party
dependencies, `#![forbid(unsafe_code)]`, edition 2021, and MSRV 1.70.

## What a row is

Telemetry wire form, 12 bytes:

```text
[index u32 LE][value i32 LE][status u8][pad u8 x 3]
```

`status == 1` marks the first-divergence row. The pad bytes are carried
as written.

Certificate metadata is 5 bytes: verdict byte, then row index as u32 LE.
Verdict bytes:

| byte | code |
|---|---|
| 0 | `ACCEPT` |
| 1 | `INCONCLUSIVE` |
| 2 | `COULD-NOT-LOOK` |
| 3..=12 | `REFUSE-STALE`, `REFUSE-BUDGET`, `REFUSE-INFEASIBLE`, `REFUSE-EVIDENCE`, `REFUSE-MALFORMED`, `REFUSE-INCONSISTENT`, `REFUSE-ORIENTATION`, `REFUSE-DELTA`, `REFUSE-UNCERTIFIED-CLAIM`, `REFUSE-RUNG` |

Any other verdict byte, including `0xFF`, is malformed.

Layouts, with the spike names:

| layout | statement | fits one 32-byte record |
|---|---|---|
| `digest32` | 32-byte head | yes |
| `digest32+meta` | 37 bytes | no |
| `meta+digest27` | 32 bytes | yes |
| `meta+digest16` | 21 bytes | yes — the measured transport shape |
| `meta-only` | 5 bytes | yes |
| `split` | two records, 32 and 5 | each record yes; the statement is not atomic |

The 32-byte cap is the transport constraint the spike measured. This crate
encodes the payloads. It does not send them, and it does not replay an
honest-core chain. The spike chain domain `cert-telemetry/v1` is not the
row seal.

## Seal and verifier

Canonical JSON uses the field names above, keys sorted, no extra
whitespace. The seal is SHA-256 of those bytes, lowercase hex.

The verifier returns one of:

- `PASS` — the row decodes and the re-derived seal matches
- `REFUSE-MALFORMED` — the row cannot be decoded, or the JSON is not canonical
- `REFUSE-DIGEST` — the row decodes and the seal does not match

A tampered field with the original digest, and an unchanged row with a
forged digest, are both `REFUSE-DIGEST`.

```rust
use cert_telemetry::{seal_telemetry, verify_telemetry_json, Integrity, TelemetryRow};

let row = TelemetryRow {
    index: 0,
    value: 215,
    status: 0,
    pad: [0, 0, 0],
};
let (json, digest) = seal_telemetry(&row);
assert_eq!(verify_telemetry_json(&json, &digest), Integrity::Pass);

let tampered = "{\"index\":0,\"pad\":[0,0,0],\"status\":1,\"value\":215}";
assert_eq!(
    verify_telemetry_json(tampered, &digest),
    Integrity::RefuseDigest
);
```

## Reproduce

```text
cargo test
cargo +1.70.0 test
cargo clippy --all-targets -- -D warnings
cargo fmt --check
```

The frozen kill battery is `PRE-REGISTRATION.md`. The spike measurement
itself stays in the parent directory and is not this crate's test suite.
