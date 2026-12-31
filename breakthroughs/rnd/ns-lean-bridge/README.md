# ns-lean-bridge

**Lean-source trust auditor — the audit aggregator.** Phase-0 artifact of the
CLAY-NS program (`.research-cache/clay-ns/qwen1/PROGRAM-QWEN.md`, lane 5).
Given a repo checkout and a pinned commit, it produces a machine-readable
audit of the Lean source: file-set inventory, declaration sites, hazard
findings with line numbers, a proof-graph-lite uses-edge list, a MAV2
manifest, and a byte-stable digest for re-verification.

## Program law

**Inspectability, not authority.** This crate makes **zero claims about the
mathematical correctness** of anything it audits. A sorry-free, axiom-clean
inventory does not mean a development is sound; a finding list does not mean
it is unsound. Output is evidence for humans and tools to re-check.

## What it does / does not do

Does:

- walk a checkout deterministically (sorted relative paths);
- extract declaration sites: `theorem lemma def axiom instance structure
  class inductive coinductive abbrev opaque example`, with namespace-resolved
  FQNs;
- scan for the classic escape-hatch list, taxonomy aligned **by name** with
  `lean-trust-scan` 0.1.6 plus two additions (`exit` for `#exit`, `o_bang`
  for `O!`-style tokens): `sorry`, `sorry_in_instance`, `sorry_ax`, `admit`,
  `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `macro`,
  `elab`, `run_cmd`, `eval` (`#eval`), `exit` (`#exit`), `guard_msgs`,
  `print_axioms` (`#print axioms`), `simp_panic`, `doc_comment_required`,
  `set_option` (with the option name), `env_mutation` (`initialize`,
  `register_option`, …), `io_process` (`IO.Process…`), `partial` (`partial
  def`), `o_bang`;
- build proof-graph-lite: declaration → uses edges (references matched
  against known FQNs or bare names, deduplicated, sorted);
- emit canonical JSON inventory + `graph.jsonl` + a MAV2 manifest
  (manifest-audit-verifier 0.1.1 format) and SHA-256 digests;
- re-verify: same checkout + same commit ⇒ byte-identical inventory.

Does not (non-goals):

- duplicate `lean-trust-scan` (lexer hazard scan) or `claim-surface`
  (claim-surface extraction) — it aggregates, with an independent,
  zero-dependency implementation;
- execute Lean, build `.olean`s, elaborate, or macro-expand — lexical triage
  only, no kernel, no regex;
- judge semantic adequacy, proof truth, or mathematical correctness;
- fetch anything (the fetch pipeline lives in `scripts/fetch-corpus.sh` and
  `fixtures/`, outside the crate proper).

Known lexical simplifications (documented in `src/`): non-ASCII bytes are
identifier characters (unicode punctuation like `→` lexes ident-like —
harmless for matching); `end` pops the namespace stack even when it closes a
`section`; declaration spans run to the next declaration head (nested
`where` decls attribute edges to the innermost site); `sorry_in_instance`
attributes a sorry to the most recent declaration head seen in token order.
A zero-finding file is not known to be sound; files with unterminated
constructs report lexical-coverage diagnostics (`lex_diags`) instead of a
false "clean".

## Design

- zero third-party dependencies;
- `#![forbid(unsafe_code)]` (and `#![warn(missing_docs)]`);
- hand-written SHA-256 (FIPS 180-4), JSON writer, Lean lexer, MAV2 tree
  digest (algorithm-compatible with manifest-audit-verifier 0.1.1 —
  cross-validated in `tests/unit.rs` against their demo fixture);
- MSRV target 1.70 (edition 2021; no let-chains/let-else);
- deterministic output: no timestamps in `inventory.json` (the manifest
  carries `generated_ms`), sorted lists, fixed field order.

## CLI (re-verify contract)

```sh
# audit: walk + scan + inventory + graph + MAV2 manifest; prints digests
cargo run --release -- audit <root> --commit <sha> \
  --out audit-output --manifest-root .

# verify: re-run in memory; byte-compares against <out>/inventory.json
# exit 0 = PASS, 2 = FAIL
cargo run --release -- verify <root> --commit <sha> --out audit-output

# MAV2 tree digest of any directory (re-verify the fetched corpus)
cargo run --release -- tree-digest fixtures/fetched/<sha>

# spot-check a pinned artifact
cargo run --release -- digest audit-output/inventory.json

# schema ids + hazard/declaration taxonomy
cargo run --release -- schema
```

`--max-mib N` declares the `.lean` byte budget (default 40); exceeding it
fails loudly rather than silently truncating. `--no-budget` audits anyway.
`--out` must live outside the audited root (the CLI warns otherwise) and
`--manifest-root` must reach the artifacts without `..` (MAV2 rule).

## Schemas

- inventory: `ns-lean-bridge/inventory/v1` (canonical pretty JSON; digest =
  SHA-256 of exactly the file bytes, trailing newline included);
- graph: `ns-lean-bridge/graph/v1` (JSONL, one edge per line);
- manifest: `ns-lean-bridge/manifest/v1` (MAV2).

## Repository layout

```
src/            lib + CLI (sha256, tree, json, lexer, scan, inventory, manifest)
tests/          unit, golden hazard fixtures, MAV2 shape, CLI contract,
                integration test over the fetched corpus (skip-if-absent)
fixtures/       fetch provenance: HEAD-SHA.txt, tree.json, fetch-log.tsv,
                PROVENANCE.tsv, TREE-DIGEST.txt, LICENSES.md, fetch script
                (fetched/ corpus itself is gitignored — regenerable)
scripts/        fetch-corpus.sh (re-runnable target-corpus fetch)
AUDIT-REPORT.md the real audit of openai/NavierStokesAndEuler (evidence labels)
RESULTS.md      asked-vs-measured
```

## Target corpus

`openai/NavierStokesAndEuler` @ `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`
(fetched 2026-12-30 via `gh api`; Apache-2.0). See `AUDIT-REPORT.md` for the
audit itself and `fixtures/LICENSES.md` for per-file provenance.

## License

MIT OR Apache-2.0. `publish = false` (name reservation per
`.research-cache/clay-ns/qwen1/NAME-CHECKS.tsv`; no git remotes).
