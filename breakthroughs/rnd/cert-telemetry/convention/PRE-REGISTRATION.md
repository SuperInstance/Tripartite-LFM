# PRE-REGISTRATION — cert-telemetry convention crate 0.1.0

Frozen: 2026-12-31T23:22Z, before any crate source was compiled and before
any `cargo test` of this crate ran. The kill text and the expected verdicts
below are not retuned after measuring.

Two-number law: every rate prints its denominator.

## What is frozen

The spike `breakthroughs/rnd/cert-telemetry` defines the cert-row
convention. This battery checks only row integrity of that convention.
It does not re-run the spike transport matrix.

Convention fields used by the fixtures, and no others:

- Telemetry row: `index` (u32), `value` (i32), `status` (u8), `pad` (3 bytes).
  Canonical wire length is 12 bytes:
  `[index u32 LE][value i32 LE][status u8][pad u8 x 3]`.
- Certificate row: `layout`, and the fields that layout carries:
  `verdict` (honest-core string code), `row_index` (u32), `head` (lowercase hex).
- Layout names: `digest32`, `digest32+meta`, `meta+digest27`,
  `meta+digest16`, `meta-only`, `split`.
- Verdict codes: `ACCEPT`, `INCONCLUSIVE`, `COULD-NOT-LOOK`,
  `REFUSE-STALE`, `REFUSE-BUDGET`, `REFUSE-INFEASIBLE`, `REFUSE-EVIDENCE`,
  `REFUSE-MALFORMED`, `REFUSE-INCONSISTENT`, `REFUSE-ORIENTATION`,
  `REFUSE-DELTA`, `REFUSE-UNCERTIFIED-CLAIM`, `REFUSE-RUNG`.

Canonical JSON: UTF-8 object, keys sorted lexicographically, no
insignificant whitespace, integers in decimal, `pad` as a three-integer
array, `head` as lowercase hex.

Row seal: SHA-256 of the canonical JSON bytes, lowercase hex.
This seal is the extraction encoding. It is not the honest-core chain
head. The spike chain domain `cert-telemetry/v1` is out of scope for
this crate.

Verifier verdicts, closed:

- `PASS` — the row decodes, the presented JSON is canonical, and the
  re-derived seal equals the presented digest.
- `REFUSE-MALFORMED` — the row cannot be decoded, a closed-shape rule
  fails, or the presented JSON is not the canonical export.
- `REFUSE-DIGEST` — the row decodes, and the re-derived seal does not
  equal the presented digest.

A tampered row and a forged digest are distinct plants. Both are
`REFUSE-DIGEST`, because a verifier that sees only the presented row
and the presented digest cannot tell which side changed.

## Independent fixture digests

Computed with Python `hashlib.sha256` over the canonical JSON, before
the crate existed:

| fixture | canonical JSON | SHA-256 |
|---|---|---|
| T0 | `{"index":0,"pad":[0,0,0],"status":0,"value":215}` | `c655bba6da5d85fb8df085c45123baeb268f272a7f4893ead8889f1b5dcf0f66` |
| T1 | `{"index":15,"pad":[0,0,0],"status":1,"value":215}` | `666699019dcd4b39f0b45944f88ffb0cbcaf55609ecfaca3959d7ee0f5749b76` |
| C0 | `{"head":"00112233445566778899aabbccddeeff","layout":"meta+digest16","row_index":15,"verdict":"REFUSE-INCONSISTENT"}` | `826800d783cb34148ec02a20690d392a442cf1b138879c1b3caa150b80b46166` |

T0 wire bytes (hex): `00000000d700000000000000`.
C0 fixture head is the declared 16 bytes `00112233445566778899aabbccddeeff`.
It is not a live honest-core chain head.

Forged digests flip the last hex nibble of the clean seal to `0`:

- T0 forged: `c655bba6da5d85fb8df085c45123baeb268f272a7f4893ead8889f1b5dcf0f60`
- C0 forged: `826800d783cb34148ec02a20690d392a442cf1b138879c1b3caa150b80b46160`

## Kill battery

Each plant is applied to a copy of the named clean fixture. Expected
verdict is frozen here.

| ID | Plant | Expected |
|---|---|---|
| K1 | Tampered telemetry row: T0 JSON with `status` changed from 0 to 1; presented digest remains the T0 seal | `REFUSE-DIGEST` |
| K2 | Malformed telemetry row: T0 wire truncated to 11 bytes; presented digest remains the T0 seal | `REFUSE-MALFORMED` |
| K3 | Forged digest: T0 JSON unchanged; presented digest is the T0 forged seal | `REFUSE-DIGEST` |
| K4 | Clean control: T0 JSON and the T0 seal | `PASS` |
| K5 | Tampered certificate row: C0 JSON with `row_index` changed from 15 to 16; presented digest remains the C0 seal | `REFUSE-DIGEST` |
| K6 | Malformed certificate row: C0 `meta+digest16` wire with verdict byte 13; presented digest remains the C0 seal | `REFUSE-MALFORMED` |
| K7 | Forged digest: C0 JSON unchanged; presented digest is the C0 forged seal | `REFUSE-DIGEST` |
| K8 | Clean control: C0 JSON and the C0 seal | `PASS` |

Kill plants: 6 (K1, K2, K3, K5, K6, K7). Report `kills_refused/kills_planted`.
A kill is refused only when the verifier returns the expected refusal.
Clean controls: 2 (K4, K8). Report `controls_passed/controls`.

## Additional frozen malformed cases

| ID | Plant | Expected |
|---|---|---|
| M1 | T0 JSON with the `status` key removed | `REFUSE-MALFORMED` |
| M2 | T0 JSON with keys in reverse order and the T0 seal | `REFUSE-MALFORMED` |
| M3 | C0 JSON with `verdict` set to `REFUSE-UNKNOWN` | `REFUSE-MALFORMED` |

Malformed plants: 3. Report `malformed_refused/malformed_planted`.

## Additional frozen clean cases

| ID | Plant | Expected |
|---|---|---|
| C1 | T1 JSON and the T1 seal | `PASS` |
| C2 | T0 wire bytes and the T0 seal | `PASS` |

## Stop rule

If any frozen expected verdict disagrees with the measured verdict, the
disagreement stays in RESULTS.md. The expected verdict is not edited.
The crate is then NOT-READY.
