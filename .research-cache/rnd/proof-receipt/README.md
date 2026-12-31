# proof-verification-receipt

This crate packages a verification receipt. It is not a Lean kernel. A clean hazard scan is not soundness. A matching export hash is not a faithfulness verdict.

A stranger is handed a small Lean fixture (or a mock proof export) and asked whether the named theorems sit inside a declared axiom allowlist, whether the attested bodies still hash to the MAV2 pins, and whether a rebuild reproduced the export bytes. `issue()` writes that chain. `verify()` re-walks it. The stored verdict is never trusted.

This prototype is unpublished. Root gates and publishes.

## What the receipt records

The certificate is a `receipt-ledger` chain. Each stage writes one receipt. The payload digest is SHA-256 of the canonical attested body. The body is retained so a stranger can re-hash it. A MAV2 manifest pins those bodies.

Bounded stages on this run:

| stage | attested body | Accept means |
|---|---|---|
| `pin-toolchain` | job pin beside the recorded running toolchain | the recorded running id matches the pin |
| `source-tree` | sorted path+sha256 fold of the `.lean` sources | the tree digest was written |
| `hazard-scan` | `lean-trust-scan` JSON, including `coverage_complete` | scan finished with complete coverage; findings recorded |
| `axiom-audit` | per-theorem footprint plus the environment census as a separate field | every named theorem's footprint is a subset of the declared allowlist |
| `export` | uncompressed mock-export bytes | export written and hashed |
| `kernel-independent` | ingested kernel log, when the job requires one | exit 0 |
| `rebuild` | second export of the same source | rebuild export sha256 equals the first export sha256 |
| `verdict` | fold of the stages above | every required stage Accept |

Fold rule: Refuse dominates Inconclusive dominates CouldNotLook dominates Accept.

The environment census may contain `sorryAx`. That is a fact about Lean `Init`. The cheat is a named theorem whose footprint names `sorryAx` or any axiom outside the declared allowlist.

## What this crate does not do

- It does not reimplement a Lean kernel.
- It does not treat a clean `lean-trust-scan` as soundness.
- It does not treat `lean-export-index` as a type checker. The index leg is `[design]` on this bounded run.
- It does not treat a MAV pass as artifact correctness.
- It does not emit a faithfulness verdict. Asking for one is Refuse `UncertifiedClaim`.
- It does not download a Riemann export.
- It does not select "the latest Lean". The job pin is `leanprover/lean4:v4.36.0`. Live Lean arms are CouldNotLook when that pin is absent. v4.34.0-rc2 is not a substitute.

Live independent kernels (nanoda, con-leche, con-ron, lean4lean) stay `[design]` unless those binaries are present. The ingest path scores exit 2 as Inconclusive, never as Accept and never as Refuse.

## Composition (pinned)

- `receipt-ledger` `=0.1.0`
- `honest-core` `=0.1.2`
- `manifest-audit-verifier` `=0.1.1`
- `lean-trust-scan` `=0.1.6`

Zero third-party dependencies. `#![forbid(unsafe_code)]`. MSRV 1.70, inherited from those four organs. `lean-export-index` 0.1.6 declares 1.73 and is not composed here.

Without an out-of-band ledger anchor, verify reports `OK-UNANCHORED`.

## Verify it yourself

```rust
use proof_verification_receipt::{issue, verify};

let certificate = issue().expect("the Clean fixture issues");
let report = verify(&certificate);
assert!(report.accepted());
assert_eq!(
    report.companions().map(|c| (c.rebuild_matched, c.rebuild_compared)),
    Some((1, 1))
);
```

A flipped export byte after the MAV pin is Refuse. The first bad record is named.

## Pre-registered kill

See `PRE-REGISTRATION.md` (sha256 `d5eb8a3d7c0d526a0e85fb8a7f69713b61ccbc732ae86e8bae221faea2e95326`). Thresholds were frozen before any plant. They are not re-tuned after measurement.

## Host

A live Riemann-scale check is out of scope. This crate targets the small fixture corpus in `fixtures/`.

```sh
TMPDIR=/home/proart/tmp cargo test
TMPDIR=/home/proart/tmp cargo +1.70.0 test
```
