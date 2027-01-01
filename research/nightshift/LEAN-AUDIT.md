# LEAN-AUDIT — Lean triage crates

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:27:22Z–04:28:04Z. Method: `gh api` metadata and contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

All five names are live on GitHub. Four are scanners or extractors of Lean text. None builds Lean, checks a kernel proof, or emits a Navier–Stokes verdict. `statement-fidelity` and `no-exec-assert` returned crates.io HTTP 404.

## Family table `[verified-by-fetch]`

| Name | GitHub version | crates.io | What the source does | Builds Lean? |
|---|---|---|---|---|
| `lean-trust-scan` | Cargo 0.1.6 | 0.1.6 | lexer hazard scan; `src/lib.rs:6-9` heuristic triage, not a proof; never executes Lean | no |
| `claim-surface` | Cargo 0.1.6 | 0.1.6 | extracts a Lean challenge claim surface; `src/lib.rs:8-9` never decides semantic fidelity or proof truth | no |
| `statement-fidelity` | pyproject 0.2.0 | 404 | Python statement audit: restatement, vacuity, escape hatches; README:15-21 heuristics probe, never a pass | no |
| `no-exec-assert` | Cargo 0.1.1 | 404 | read-only Lean / lean4export scanner; README:3-5 clean scan is not a soundness proof; README:11 unpublished prototype | no |
| `verdict-log` | Cargo 0.1.4 | 0.1.4 | verification-run schema `verdict-log/run/v1`; `src/lib.rs:7-8` not a per-declaration proof checker | no |

## Drift `[verified-by-fetch]`

- `claim-surface` GitHub `language` is Lean; `Cargo.toml` is a Rust 0.1.6 crate.
- `no-exec-assert` README still says unpublished 0.1.1; crates.io returned 404.
- `statement-fidelity` is Python 0.2.0 on GitHub; crates.io returned 404.
- `lean-trust-scan` Cargo description matches the lib docs: heuristic triage, not a trust proof.

## Gaps

- Tests were not re-run.
- PyPI was not queried for `statement-fidelity`.
- No crate in this set certifies an NS residual or a Lean proof of NS regularity.

## Seams

1. A Lean artifact review can run `lean-trust-scan` + `claim-surface` + `statement-fidelity` today as triage, with the “never a pass / never a proof” language kept on the receipt.
2. `verdict-log` can record those triage runs; it does not turn a clean scan into a theorem.
