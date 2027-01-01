# MOTION-CERT-AUDIT — pose, clip, GGUF, replay

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:19:51Z–04:22:54Z. Method: crates.io API and published `.crate` tarballs with User-Agent `grok-desk-research/1.0`; PyPI JSON; `gh api` GitHub contents. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Subagent notes under `sources/converge-20261230/motion/` were used only as a fetch list. Numbers below were re-read from the parent tarball and GitHub copies.

## Verdict `[verified-by-fetch]`

All five names are live on crates.io. Tarball SHA-256 values match the registry checksums. None of the five payloads is a PDE residual. Payloads are motion streams, BVH clips, GGUF blocks/files, or recorded cross-device outputs.

## Family table `[verified-by-fetch]`

| Crate | crates.io | SHA-256 match | Certified object | interval-core | no_std | Payload |
|---|---|---|---|---|---|---|
| `pose-band-cert` | 0.1.0 | yes `259454fb…3901` | edited quantised motion stream stays in a declared per-channel band | yes, 0.1.2 | yes, `#![no_std]` + alloc (`src/lib.rs:56-61`) | motion |
| `clipspan` | 0.1.1 | yes `23a566df…12e5` | BVH-chain end-effector interval box under declared angle bands | yes, 0.1.2 | no; `src/error.rs:124` `impl std::error::Error` | motion / BVH |
| `fidelity-cert` | 0.1.1 | yes `732f6baa…9e32` | per-element error enclosure of one GGUF quantized block | sole dep `0.1` | yes, `src/lib.rs:74` | GGUF block |
| `fleet-cert` | 0.1.0 | yes `fdb00089…88c0` | GGUF file/block quantization-fidelity certificate | yes, `0.1` | only with `--no-default-features` (`src/lib.rs:74`; Cargo default `gguf`) | GGUF file |
| `determinism-cert` | Rust 0.1.2; PyPI 0.1.0 | yes `a8860824…16cd` | claim-classed cross-device consistency of recorded outputs | none | no | replay |

PyPI returned 404 for `pose-band-cert`, `clipspan`, `fidelity-cert`, and `fleet-cert`. `determinism-cert` PyPI JSON returned version 0.1.0.

## Anchors re-read from published RESULTS `[verified-by-fetch]`

`pose-band-cert` 0.1.0 `RESULTS-L2.md:70-77`: conservative refusals 15,588 of 53,739 in-band cases (29%). Same file lines 10-14: 100,000 cases, 46,261 violators, 0 accepted. Campaign golden `tests/golden/campaign.json` records `conservative_refusals: 15588`, `in_band: 53739`, `accepted_violators: 0`. These are crate self-reports; the campaign was not re-run.

`clipspan` 0.1.1 `RESULTS-L5.md:7-10,119`: 0 misses in 262,704 frame checks; 125 of 182 cells exclude nothing under the +10° probe. Line 28: zero band excludes the +10° probe on 100% of frames in all 34 main cells. These are crate self-reports.

## Drift `[verified-by-fetch]`

- `clipspan` published and GitHub `CHANGELOG.md:3` still say `## 0.1.1 — staged, not published`. Lines 23-25 still say the stamp carries one externally measured `f64`. crates.io 0.1.1 was published 2026-12-31T00:07:05Z.
- `fidelity-cert` GitHub `RESULTS.md:1` still headers `fidelity-cert 0.1.0` while Cargo and crates.io are 0.1.1. GitHub `Cargo.toml` still has `path = "../../../breakthroughs/rnd/interval-core"`.
- `fleet-cert` published `src/lib.rs:45-48` still says “It does not read or write GGUF files”. Default feature `gguf` issues file certificates. The inherited fidelity-cert sentence and the default feature disagree.
- `determinism-cert` Rust 0.1.2 `rust/src/lib.rs:5-11` uses predicate `.../predicate/v2`, schema `determinism-cert/2`, claim classes `bitwise` / `ulp` / `abs`, and documents `f32`/`f64` abs re-derivation returning `E070`. Python GitHub `src/determinism_cert/core.py:8-11` uses predicate `https://superinstance.dev/attestation/determinism/v1` and claim classes `bit-identical` / `bounded-agreement`. Rust docs still say the crate is byte-compatible with the Python sibling (`rust/src/lib.rs:7-8`).
- `pose-band-cert` `src/lib.rs:30-32`: a per-channel Euler band is not a pose-space bound.

## Gaps

- Campaigns were not re-run. RESULTS numbers stay crate self-reports.
- `E070` was read in docs, not executed.
- No crate in this set emits an NS residual band.

## Seams

1. A motion demo can emit `pose-band-cert` + `clipspan` receipts today; the 29% and 125/182 anchors have to travel with those receipts.
2. A GGUF demo can emit `fidelity-cert` / `fleet-cert` envelopes; the fleet-cert lib-doc sentence that it does not read GGUF files has to be named.
