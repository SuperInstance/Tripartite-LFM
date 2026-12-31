# LEAN-EXTRA-AUDIT — lexer corpus, export index, registry gaps

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:31:48Z–04:33:00Z and 04:33:47Z–04:40:08Z. Method: `gh api` and raw GitHub contents; crates.io and PyPI with User-Agent `grok-desk-research/1.0`. No clones. No lake build. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`LEAN-AUDIT.md` covered lean-trust-scan, claim-surface, statement-fidelity, no-exec-assert, and verdict-log. This file covers the extra Lean-adjacent names and the PyPI query that first audit left open.

## Verdict `[verified-by-fetch]`

`lexer-conformance-corpus` and `lean-export-index` are live scanners / indexes of Lean text or lean4export NDJSON. Neither builds Lean or checks a kernel proof. `statement-fidelity` is unpublished on crates.io and PyPI. Guessed names `lean-kernel-scan` and `comparator-scan` are 404 on GitHub and crates.io. crates.io `lean-audit` 0.8.0 is a foreign crate.

## Family table `[verified-by-fetch]`

| Name | GitHub | crates.io | PyPI | What source does | Builds Lean? |
|---|---|---|---|---|---|
| `lexer-conformance-corpus` | 0.1.0 | 0.1.0 | — | golden Lean snippets and token-diff harness; `src/lib.rs:11-12` not a general Lean tokenizer | no |
| `lean-export-index` | Cargo 0.1.5 | 0.1.6 | — | NDJSON index / capacity model; `src/lib.rs:6-8` does not type-check | no |
| `statement-fidelity` | Python 0.2.0 (prior LEAN-AUDIT) | 404 | 404 for `statement-fidelity` and `statement_fidelity` | statement audit; see LEAN-AUDIT.md | no |
| `lean-kernel-scan` | GitHub 404 | 404 | — | dead | — |
| `comparator-scan` | GitHub 404 | 404 | — | dead | — |
| `lean-audit` | SuperInstance GitHub 404 | 0.8.0, repository field `https://github.com` | — | foreign crate, not this estate | — |

## Drift `[verified-by-fetch]`

- `lean-export-index` GitHub Cargo 0.1.5 vs crates.io 0.1.6.
- `lean-export-index` README lines 12-18: does not intern expressions, type-check, or check axioms / statement fidelity.
- `lexer-conformance-corpus` `RESULTS.md` is present. `lean-export-index` `RESULTS.md` header is `Stage-3 prototype`.
- PyPI `statement-fidelity` and `statement_fidelity` both returned HTTP 404 with body `{"message": "Not Found"}`.

## Gaps

- Tests were not re-run. No lake build.
- crates.io tarball of `lean-export-index` 0.1.6 was not extracted this pass; the GitHub-vs-registry version split is the live fact.
- No crate in this set certifies an NS residual or a Lean proof of NS regularity.

## Seams

1. A Lean artifact review can add `lexer-conformance-corpus` as a lexer agreement check beside the LEAN-AUDIT triage tools.
2. `lean-export-index` can index a lean4export stream; the 0.1.5 / 0.1.6 split and the “does not type-check” sentence have to travel with that receipt.
