# RESULTS — cert-telemetry convention crate 0.1.0

Date: 2026-12-31. Worktree: `/home/proart/tmp/wt-grok6-telemetry`.
Branch: `grok/grok6-telemetry-20261231`. `publish = false`.

Evidence labels: `[proved]` read in a cited file · `[measured]` observed
by a command this session · `[design]` extraction choice required by the
crate task · `[inferred]` reasoned, not executed.

PRE-REGISTRATION.md sha256, frozen before the first test:
`03a52973b6f6e035aecf2f82fd0c84f9025871119419e439e65405c2da558e82`.
The hash was rechecked after the runs and was unchanged. The kill text
was not retuned.

## Convention encoded

From the spike sources, not invented:

- Telemetry row fields: `index` u32, `value` i32, `status` u8, `pad` 3 bytes.
  Wire length 12. `[proved: src/synth.rs]`
- Certificate metadata: verdict byte + row index u32 LE, 5 bytes.
  `[proved: src/cert.rs]`
- Verdict bytes: 0 `ACCEPT`, 1 `INCONCLUSIVE`, 2 `COULD-NOT-LOOK`,
  3..=12 the ten refusals in declared order. `[proved: src/cert.rs]`
- Layouts: `digest32`, `digest32+meta`, `meta+digest27`, `meta+digest16`,
  `meta-only`, `split`. `[proved: src/cert.rs]`
- Record cap 32 bytes. `meta+digest16` is 21 bytes. `[proved: SPIKE-RESULTS.md]`

Extraction encoding required by the crate task, and labeled as such:

- Canonical JSON with sorted keys. `[design]`
- SHA-256 seal of that JSON. `[design]`
- Integrity verdicts `PASS`, `REFUSE-MALFORMED`, `REFUSE-DIGEST`. `[design]`

The spike transport outcomes `PRESERVED` / `DROPPED` / `REFUSED-OVERSIZE`
stay in the parent spike. This crate does not send records and does not
replay an honest-core chain.

## Gates

Machine: WSL2. Stable `rustc 1.99.1`. MSRV `rustc 1.70.0`.
`CARGO_TARGET_DIR` was unset for the recorded runs so artifacts landed in
this crate's `target/`.

| gate | result |
|---|---|
| `cargo test` stable | 28/28 passed: 8 unit, 18 integration, 2 doctest |
| `cargo +1.70.0 test` | 28/28 passed: 8 unit, 18 integration, 2 doctest |
| `cargo clippy --all-targets -- -D warnings` | clean |
| `cargo fmt --check` | clean |

`Cargo.lock` was moved aside to
`/home/proart/tmp/cert-telemetry-convention.Cargo.lock.stable` before the
1.70.0 run.

## Kill battery

Frozen plants, measured verdicts. `[measured]`

| ID | Expected | Measured |
|---|---|---|
| K1 tampered telemetry row | `REFUSE-DIGEST` | `REFUSE-DIGEST` |
| K2 malformed telemetry row | `REFUSE-MALFORMED` | `REFUSE-MALFORMED` |
| K3 forged telemetry digest | `REFUSE-DIGEST` | `REFUSE-DIGEST` |
| K4 clean telemetry control | `PASS` | `PASS` |
| K5 tampered certificate row | `REFUSE-DIGEST` | `REFUSE-DIGEST` |
| K6 malformed certificate row | `REFUSE-MALFORMED` | `REFUSE-MALFORMED` |
| K7 forged certificate digest | `REFUSE-DIGEST` | `REFUSE-DIGEST` |
| K8 clean certificate control | `PASS` | `PASS` |
| M1 missing `status` | `REFUSE-MALFORMED` | `REFUSE-MALFORMED` |
| M2 unsorted keys | `REFUSE-MALFORMED` | `REFUSE-MALFORMED` |
| M3 unknown verdict code | `REFUSE-MALFORMED` | `REFUSE-MALFORMED` |
| C1 divergence telemetry | `PASS` | `PASS` |
| C2 clean telemetry wire | `PASS` | `PASS` |

- kills refused / kills planted = 6/6
- controls passed / controls = 4/4
- malformed refused / malformed planted = 5/5
  (K2, K6, M1, M2, M3)

Independent fixture seals matched the crate seals:

- T0 `c655bba6da5d85fb8df085c45123baeb268f272a7f4893ead8889f1b5dcf0f66`
- T1 `666699019dcd4b39f0b45944f88ffb0cbcaf55609ecfaca3959d7ee0f5749b76`
- C0 `826800d783cb34148ec02a20690d392a442cf1b138879c1b3caa150b80b46166`

## Package

`cargo package --allow-dirty --no-verify` succeeded. `[measured]`
The package lists 19 files. The compressed byte count is recorded by
the gate run after this file was frozen, because writing that count
back into this file changes the archive it names. The crates.io upload
cap is 10 MiB; the measured archive is far under that cap.

## Limits

- Nothing was published.
- The parent spike crate is unchanged and still depends on honest-core
  and deadband-link.
- Consumer-vacuity of a decorative certificate was not measured here.
