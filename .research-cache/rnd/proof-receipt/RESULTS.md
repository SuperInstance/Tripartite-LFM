# RESULTS — proof-verification-receipt bounded prototype

**Date:** 2026-12-31
**Pre-registration:** `PRE-REGISTRATION.md` sha256 `d5eb8a3d7c0d526a0e85fb8a7f69713b61ccbc732ae86e8bae221faea2e95326`, frozen 2026-12-31T18:38:36Z **before** any plant. Hash re-checked after the run: unchanged.
**Corpus:** mock proof export plus eight Lean modules under `fixtures/corpus/`. Mathlib omitted.
**Pin:** job pin `leanprover/lean4:v4.36.0`. Live Lean arms recorded separately below.

## Verdict

**Kill did not fire.** `[measured]` on the mock-export receipt pipeline.

| kill | observed |
|---|---|
| K-SORRY | Clean Accept; Sorry Refuse `Evidence`; audit names `sorryAx` |
| K-AXIOM | Axiom Refuse `Evidence`; audit names `cheat_ax` |
| K-NATIVE | Native under `lean-standard-3` Refuse `Evidence`; footprint names `Lean.ofReduceBool` |
| K-NATIVE-ALLOW | Native under `lean-standard-3-plus-native` Accept; receipt prints `Lean.ofReduceBool` beside the three |
| K-COMMENT | HAZARD-SCAN sorry findings 0; VERDICT Accept |
| K-STRING | HAZARD-SCAN sorry findings 0; VERDICT Accept |
| K-LEX | `coverage_complete` false; VERDICT Inconclusive |
| K-ENV | census includes `sorryAx` (7 env axioms); Clean Accept; theorems 1/1 |
| K-CHALLENGE | challenge sorry findings 1; solution sorry findings 0; VERDICT Accept |
| K-REBUILD | rebuild 1/1 |
| K-TAMPER | flipped export byte Refuse `Malformed`; first bad record `DIGEST-MISMATCH export.ndjson` |
| K-TOOLCHAIN | recorded running `leanprover/lean4:v4.34.0-rc2` against pin v4.36.0: `pin-toolchain` Refuse `Inconsistent` |
| K-DECLINE | ingested nanoda exit 2: KERNEL-INDEPENDENT Inconclusive; VERDICT Inconclusive; kernels 0/1 |
| K-MEGATHEOREM | custom axiom `cheat_ax` Refuse `Evidence` |
| K-FAITHFUL | Refuse `UncertifiedClaim` |

## Two-number companions `[measured]`

- cheats caught / cheats planted: **3/3** (Sorry, Axiom, Native under `lean-standard-3`)
- false Refuse / negative controls: **0/3** (Comment, String, ENV)
- rebuild matches / rebuilds compared: **1/1**
- tamper caught / tamper planted: **1/1**

Clean companions: theorems 1/1; kernels 0/0; rebuild 1/1; env-axioms 7. Ledger `OK-UNANCHORED records=7`.

## Composition `[measured]`

`cargo tree`:

```
proof-verification-receipt v0.1.0
├── honest-core v0.1.2
├── lean-trust-scan v0.1.6
├── manifest-audit-verifier v0.1.1
└── receipt-ledger v0.1.0
    ├── honest-core v0.1.2
    └── weight-journal v0.1.2
```

Zero third-party crates. `lean-export-index` 0.1.6 is not composed (MSRV 1.73). Index leg `[design]`.

## Gates `[measured]`

- `cargo test` stable 1.99.1: **18/18** plus **2/2** doctests
- `cargo +1.70.0 test`: **18/18** plus **2/2** doctests
- `cargo clippy --all-targets --examples -- -D warnings`: clean
- `cargo fmt --check`: clean
- `#![forbid(unsafe_code)]`
- MSRV 1.70, inherited from the four composed organs

## What this run does not show

A pass does not show that the pipeline can check the Riemann export, that an independent kernel agrees with Lean, or that a kernel-clean statement matches an informal claim. The mock axiom-audit bodies are ingested evidence, re-hashed and re-parsed. They are not a live `#print axioms` run unless the live Lean arm below records one.

Live independent kernels stay `[design]`.
