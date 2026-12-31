# ESTATE-UNREAD-FAMILY-r2-CHECK — parent re-read of the leftover certificate note

Parent-check UTC: **2026-12-31T06:29Z**. Original: `ESTATE-UNREAD-FAMILY-r2.md` (149 lines, sha256 `b2caef8a89a4a0b09298e6673cc5db99d92937de3dad917c9d6bb26d16fd560d`). Original left unchanged. `ESTATE-AUDIT.md`, `ESTATE-AUDIT-FOLD.md`, and `ESTATE-AUDIT-FOLD-r2.md` left unchanged. Cache named by the note: `sources/converge-20261230/estate-unread-family-r2/cert-leftover/`. Claim-binder design files were not read. No git. No clone. No cargo test. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

`ESTATE-UNREAD-FAMILY-r2-CHECK.md` was absent before this write.

A later process `python3 /tmp/estate-unread-family-r2-followup.py` was still running at this check. That follow-up writes CUDA-search remainder bodies under the parent `estate-unread-family-r2/` cache. This check does not treat that follow-up as part of the cert-leftover note.

## Matched `[measured]`

- crates.io status files under `cert-leftover/crates/`: 19. 15 × `200`, 4 × `404`. The four 404 names are `inverse-pull`, `cert-telemetry`, `proof-carrying-code`, and `ns-residual-cert`.
- GitHub HTML status files under `cert-leftover/html/`: 19. 15 × `200`, 4 × `404`.
- crates.io tarball status files: 15, all `200`.
- crates.io `max_version` on the 15 live packages matches the note: `forget-cert` 0.1.0, `continuity-cert` 0.1.0, `ramsey-cert` 0.1.0, `udg-verifier` 0.1.1, `camel-cam-core` 0.1.2, `camel` 0.1.3, `camel-exact` 0.1.2, `determinism-harness` 0.1.1, `manifest-audit-verifier` 0.1.1, `receipt-ledger` 0.1.0, `anytime-valid` 0.1.1, `pythagorean-hodograph` 0.2.2, `cyclotomic-exact` 0.1.1, `lean-export-shard` 0.1.3, `origin-receipt` 0.1.0.
- `cert-leftover/meta/http-counts.json` records the primary window: crates.io 15/4, github.com 15/4, static.crates.io 15, raw.githubusercontent.com 57/54. Matches the note’s primary table.
- Canonical promoted raw `.status` files, excluding `.HEAD` / `.main` / `.master` retries: 82. Codes: 64 × `200`, 18 × `404`. The seven follow-up bodies named by the note are present and HTTP 200. Primary canonical raw bodies before those seven: 57 × `200`, 18 × `404`.
- `forget-cert/src__verify.rs:163` is `verify_erasure`. `continuity-cert/src__verify.rs:223` is `verify_continuity`. `ramsey-cert/src__ramsey.rs:53` is `check_ramsey_witness`.
- GitHub `cyclotomic-exact/Cargo.toml:16` is `version = "0.1.0"`. `udg-verifier/Cargo.toml:52-53` depends on `cyclotomic-exact` `0.1.0`. `udg-verifier/RESULTS.md:1` headers `v0.1.0`. `RESULTS.md:15` prints `100,000/100,000 rejected`.
- Tarball `pythagorean-hodograph-0.2.2/src/planar.rs:889` and `:909`, and `src/curve.rs:133`, match the residual quotes in the note.
- Case-insensitive grep of saved cert-leftover text bodies for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`: **0** hit lines.

## Disagreements, left unsmoothed

- The note’s combined raw count is HTTP 200 **64**, HTTP 404 **54**. Canonical promoted raw bodies are 64 × `200` and 18 × `404`. The 54 figure equals the HEAD+main+master retry 404 attempts: 18 + 18 + 18. All raw status files under `cert-leftover/raw/` are 193: 121 × `200` and 72 × `404`. Those three 404 counts stay distinct.
- The note’s fetch window ends `2026-12-31T06:24:53Z`. Parent-cache `meta/fetch-end.txt` is `2026-12-31T06:26:33Z`. The cert-leftover newest raw status this check opened is `continuity-cert/src__verify.rs.status` at `06:24:53Z`. The later parent-cache end belongs to the wider unread directory, which also holds CUDA-search remainder paths. Left unsmoothed.
- `docs/PUBLICATIONS.md` on the main checkout is now 200 lines, md5 `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`. Line 35 lists `udg-verifier` 0.1.1. The earlier session record of line 33 is stale against this file. This check did not rewrite the unread note for that publications drift.

## Verdict

The 15 live leftover crates, the four dead probes, the crate versions, the re-opened verify cites, and the zero NS-token grep match the cert-leftover cache. The raw HTTP 404 print of 54 matches retry attempts and does not match the 18 canonical raw 404 bodies. Commit-safe: **no**, because that raw 404 census is not the canonical body count. The original note was not edited. `cargo test` was not run. Not a Clay verdict.
