# Certificate-family audit: Lean-adjacent SuperInstance tools

Access: 2026-12-31T04:15:00Z first live fetch; HEADs reconfirmed after source download.  
Method: `gh api repos/SuperInstance/<repo>`, `.../commits/HEAD`, `.../git/trees/HEAD?recursive=1`, `.../contents/<path>?ref=HEAD`. crates.io: `https://crates.io/api/v1/crates/<name>` with User-Agent `grok-desk-audit (research)`. Published tarballs from `https://static.crates.io/crates/<name>/<name>-<version>.crate`.  
Local cache under `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/` was treated as a pointer only. File:line citations below are from live GitHub HEAD blobs.  
Labels: `[proved]` live fetch or blob compare this turn; `[measured]` counted field; `[design]` stated crate scope; `[inferred]` reading of those facts; `[unverified]` not re-run here (no local Lean build, no crate test run).

This note records what each tool checks. It does not certify any scanned artifact.

## Compact table

| repo | GitHub HEAD | push (repo `pushed_at` / HEAD committer) | GitHub version | crates.io | RESULTS | kernel verdict vs scan |
|---|---|---|---|---|---|---|
| lean-trust-scan | `5cbbe7b7e32a29e558d0d74542f3b706eabd9d11` | 2026-12-30T15:23:57Z / 2026-12-30T15:23:57Z | 0.1.6 | HTTP 200, max 0.1.6, updated 2026-12-30T15:23:00.006162Z | present `RESULTS.md` 18487 B | heuristic lexer scan |
| claim-surface | `ee74d3f4c92aacce883772ab92738b90371270ed` | 2026-12-30T15:54:28Z / 2026-12-30T15:54:29Z | 0.1.6 | HTTP 200, max 0.1.6, updated 2026-12-30T15:52:34.254093Z | present `RESULTS.md` 8051 B | lexical extractor; no fidelity verdict |
| no-exec-assert | `df6fc1f515ed5a1df4224842e4ced0282672dd65` | 2026-12-30T16:16:56Z / 2026-12-30T16:16:57Z | 0.1.1 | HTTP 404 | present `RESULTS.md` 22369 B | heuristic source + NDJSON scan |
| statement-fidelity | `6eebeab95f3a7fc228841fa460ecd690ece83a0c` | 2026-12-30T05:05:15Z / 2026-12-30T05:05:14Z | 0.2.0 | HTTP 404 | absent | heuristic Python probe |
| lexer-conformance-corpus | `32b4ff41a5d2b76be415a0cefc25e495ba1fa6ac` | 2026-12-30T16:42:33Z / 2026-12-30T16:42:34Z | 0.1.0 | HTTP 200, max 0.1.0, updated 2026-12-30T15:20:07.765178Z | present `RESULTS.md` 3561 B | golden token-diff harness |
| lean-export-index | `996188f7ed2b3692d9a8851178ef5114f336bf32` | 2026-12-30T17:29:14Z / 2026-12-30T17:29:10Z | 0.1.5 | HTTP 200, max 0.1.6, updated 2026-12-31T01:17:52.81855Z | present `RESULTS.md` 14282 B | NDJSON index / capacity model |

`[proved]` All six repos are public, default branch `main`, 0 stars, not archived, no tags (`gh api repos/SuperInstance/<repo>/tags` returned `[]`). Recursive trees were not truncated.

## Fetch failures (quoted)

crates.io `no-exec-assert`:

```
HTTP 404
{"errors": [{"detail": "crate `no-exec-assert` does not exist"}]}
```

crates.io `statement-fidelity`:

```
HTTP 404
{"errors": [{"detail": "crate `statement-fidelity` does not exist"}]}
```

GitHub `SuperInstance/statement-fidelity` `RESULTS.md` at HEAD:

```
{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/contents#get-repository-content","status":"404"}
gh: Not Found (HTTP 404)
```

`[proved]` The same three failures reproduced on the reconfirm pass. Recursive tree for statement-fidelity has 36 blobs and no `RESULTS.md`.

No GitHub repo metadata, HEAD, tree, or cited-source fetch failed.

## Shared observations

- `[proved]` None of the six live source trees invoke `lean`, `lake`, or a kernel process. The only `std::process` uses in the downloaded Rust CLIs are `exit` / `ExitCode` / `id`.
- `[design]` Each tool that inspects Lean text describes itself as heuristic, lexical, or resolution-free.
- `[proved]` Published crate source blobs that exist on both sides match GitHub HEAD for lean-trust-scan 0.1.6, claim-surface 0.1.6, lexer-conformance-corpus 0.1.0, and lean-export-index 0.1.5. GitHub-only files on those HEADs are `.github/workflows/ci.yml` and `.gitignore`. Crate-only files are packaging (`Cargo.toml.orig`, and `Cargo.lock` for lexer-conformance-corpus).
- `[proved]` lean-export-index crates.io 0.1.6 differs from GitHub HEAD in `CHANGELOG.md`, `Cargo.lock`, and `README.md`. Downloaded `src/lib.rs`, `src/scan.rs`, `src/index.rs`, `src/capacity.rs`, `src/meta.rs`, `src/main.rs`, `src/types.rs`, and `RESULTS.md` match GitHub HEAD. Crate CHANGELOG 0.1.6 is documentation-only.

---

## lean-trust-scan

`[proved]` Repo: https://github.com/SuperInstance/lean-trust-scan  
`[proved]` Description: `Lean-aware lexer-level static scanner for trust and build hazards in Lean source (heuristic triage; not a trust proof).`  
`[proved]` Language field: Rust. Created 2026-12-30T09:56:22Z.  
`[proved]` HEAD `5cbbe7b7e32a29e558d0d74542f3b706eabd9d11`, message `Add CI workflow: cargo test --all-targets, clippy -D warnings, fmt --check`.  
`[proved]` GitHub `Cargo.toml` version `0.1.6` (blob `f636415803a52e7fc1bd0f8a6ec7e7995e2a68ba`).  
`[proved]` crates.io HTTP 200, versions 0.1.0 through 0.1.6, none yanked, newest 0.1.6, 10 downloads, repository URL matches.  
`[proved]` `RESULTS.md` present, blob `ccdc99dd0c0fd23c86e177bb6e26c61caa469953`, 18487 bytes. Header: `RESULTS — lean-trust-scan (Stage-3 prototype)`.

### What it actually checks

`[design]` `src/lib.rs:3-8`: lexer-level static scanner; “This is heuristic triage, not a proof.” It reads UTF-8 source through a hand-written lexer and does not execute Lean or build `.olean` files.

`[proved]` Entry: `src/scan.rs:814` `scan_source_named` strips a BOM, calls `lex`, then walks tokens.

Token checks in `src/scan.rs`:

- `#guard_msgs` at 866-878
- `#eval` / `#eval!` at 879-892
- `#print axioms` at 893-907
- `sorry` inside an instance span at 915-943 (`sorry_in_instance`, including non-trailing `; sorry`)
- other `sorry` at 944-958
- `admit` at 960-968
- further identifier hazards continue in the same function: `axiom` 978, `native_decide` 993, `unsafe` 1008, `partial` 1023, `macro` 1038, `elab` 1053, `run_cmd` 1064, `add_decl_doc` 1079, panic markers 1096, `sorryAx` 1107, `@[extern]` 1122, `@[implemented_by]` 1137, env-mutation 1166, IO/process paths 1187

`[proved]` Hazard inventory: `src/model.rs:57-77` lists Sorry, SorryInInstance, Admit, Axiom, NativeDecide, ImplementedBy, Extern, Unsafe, Macro, Elab, RunCmd, Eval, GuardMsgs, PrintAxioms, DocCommentRequired, SimpPanic, SorryAx, SetOption, EnvMutation, IoProcess, Partial.

`[proved]` Policy layer over the completed report, `src/policy.rs`:

- `coverage_incomplete` 18-20
- `assert_no_pattern` 48-89 (unrecognized pattern or incomplete coverage → Unknown)
- `assert_closure_bound` 97-132 (lexical line count, comment at 95-96: “NOT a semantic dependency closure”)
- `forbid_eval_guarantee` 139-177 (pass text at 175: heuristic)

`[design]` Disclaimer `src/model.rs:25-28`: “Heuristic static triage only. … Findings are lexical signals, not kernel-checked facts.” CLI banner `src/main.rs:14-15`.

### Kernel verdict?

`[inferred]` Heuristic scan only. The crate states that findings are not kernel-checked facts (`src/model.rs:27-28`) and that a sorry-free scan is not a soundness result (`src/lib.rs:6-7`). No Lean kernel is invoked.

---

## claim-surface

`[proved]` Repo: https://github.com/SuperInstance/claim-surface  
`[proved]` Description: `Zero-dependency extractor for a Lean challenge file's claim surface: theorems, clauses, Prop-valued declarations, collisions, closure, digests, diff, JSONL. Evidence + review units, never a fidelity verdict.`  
`[proved]` GitHub language field: Lean. The live tree is a Rust crate (`Cargo.toml`, `src/*.rs`); fixture `fixtures/Challenge.lean` is present.  
`[proved]` HEAD `ee74d3f4c92aacce883772ab92738b90371270ed`, message `Add CI workflow: cargo test --all-targets, clippy -D warnings, fmt --check`.  
`[proved]` GitHub `Cargo.toml` version `0.1.6` (blob `3589fb4fd6cbabd9c225477af78f6457c58e6a59`).  
`[proved]` crates.io HTTP 200, versions 0.1.0 through 0.1.6, none yanked, newest 0.1.6, 13 downloads.  
`[proved]` `RESULTS.md` present, blob `fee6e5771557c1c5b7eb7308ca849e3550713f4b`, 8051 bytes. Header: `RESULTS.md — claim-surface Stage-3 prototype (re-baselined, rev. 3)`, date 2026-12-29.

### What it actually checks

`[design]` `src/lib.rs:2-9`: extracts theorems, top-level clauses, and Prop-valued declarations, with spans, digests, collisions, strict/loose closure, review units, and diff. “this crate never decides semantic fidelity or proof truth.”

`[proved]` `src/parse.rs:11-14` counting rules: line-anchored declarations; Prop-valued iff masked text before first `:=` contains `: Prop`; clauses = depth-0 conjunctions + 1.

`[proved]` `src/parse.rs:507` `extract`:

- sorry token counts 657-669
- non-trailing instance-sorry sites 677-698
- theorem / `type_of%` alias flags 703-732
- short-name collisions 743-776
- findings 779-824: vacuity (`: Prop := True`, `True AND`), `type_of%` redirects, sorry-in-instance, shadowed-by-external names

`[proved]` `src/closure.rs:1-12` resolves references heuristically (exact, suffix, last-segment, bare, `@`, ambiguous, external). `analyze` at 895-927 computes strict / loose / strict-core closures and ambiguity counts.

`[proved]` `src/review.rs:35` `review_units` emits Prop review units under `HeadlineClosure` or `AllProps`.

`[design]` CLI `src/main.rs:24`: “This tool produces evidence + review units. It never issues a fidelity verdict.”

### Kernel verdict?

`[inferred]` Lexical extractor only. README non-goals (`README.md:17-22`) state it does not type-check or elaborate Lean and uses no Lean kernel, `.olean`, or lake build. Output is evidence and review units.

---

## no-exec-assert

`[proved]` Repo: https://github.com/SuperInstance/no-exec-assert  
`[proved]` Description: `Read-only Lean 4 source and lean4export NDJSON scanner that never executes artifact code, with tri-state policy assertions (unpublished prototype; corpus conformance tests included)`  
`[proved]` Language field: Rust. Created 2026-12-30T16:16:30Z.  
`[proved]` HEAD `df6fc1f515ed5a1df4224842e4ced0282672dd65`, message `Add CI workflow: cargo test --all-targets, clippy -D warnings, fmt --check`.  
`[proved]` GitHub `Cargo.toml` version `0.1.1` (blob `17d8a072c99f777f72a65404ade751c2d160ee27`). README status line: Stage-4 candidate-validation prototype (`0.1.1`, unpublished).  
`[proved]` crates.io HTTP 404, quoted above.  
`[proved]` `RESULTS.md` present, blob `94b77e47dfb641fe91053482495d47308f04062d`, 22369 bytes. Header: `RESULTS.md — no-exec-assert (Stage-4 candidate validation)`, date 2026-12-29.

### What it actually checks

`[design]` `src/lib.rs:3-20`: read-only Lean source and lean4export NDJSON scanner; no-execution boundary is a design guarantee about this crate’s code; findings are heuristic signals.

`[proved]` `src/scan.rs:66-104` `NoExecScanner::scan` dispatches Lean vs export vs auto. Auto treats a first JSON object whose first key is `meta` as export (`scan.rs:82-94`).

`[proved]` Source scan `src/source.rs:529` `scan_lean_source` lexes tokens, then:

- `#eval` / `#eval!` 559-575
- `sorry` / instance classification 591-614
- `admit` 623, `axiom` 630, `native_decide` 637, `unsafe` 644, `macro` 651, `elab` 660, `run_cmd` 669, `extern` 676, `implemented_by` 683, env-mutation 696, IO/process 710

`[proved]` Hazard inventory `src/model.rs:40-52`: Eval, RunCmd, Elab, Macro, NativeDecide, ImplementedBy, Extern, Unsafe, Axiom, Sorry, Admit, EnvMutation, IoProcess.

`[proved]` Export scan `src/export.rs:1-7` and `feed_line` 39-126: first top-level JSON key per line; meta header parse; declaration-kind counts (`axiom`/`def`/`thm`/`opaque`/`quot`/`inductive`); `isUnsafe` / `safety` byte scan; name/level/expr record counts; unknown and malformed lines. Comment: never resolves names, never builds a dependency graph.

`[proved]` Policy `src/policy.rs:39` `assert_no_pattern` over source hazards or export kind counts. Disclaimer `src/model.rs:13`: “Findings are heuristic lexical signals, NOT a formal proof of non-execution or safety”.

### Kernel verdict?

`[inferred]` Heuristic scan only. `src/lib.rs:16-20` states a clean scan is not a soundness, safety, or non-execution guarantee about the artifact. Export path classifies NDJSON keys; it does not type-check.

---

## statement-fidelity

`[proved]` Repo: https://github.com/SuperInstance/statement-fidelity  
`[proved]` Description: `A general formal-claim audit instrument for Lean 4 projects: restatement, bundled hypotheses, vacuity, escape hatches - with typed refusals (stdlib-only Python)`  
`[proved]` Language field: Python. Created 2026-12-30T05:04:42Z.  
`[proved]` HEAD `6eebeab95f3a7fc228841fa460ecd690ece83a0c`, message `Add NOTES.md changelog entry for the generalization`.  
`[proved]` `pyproject.toml` version `0.2.0`; `statement_fidelity/__init__.py:14` `__version__ = "0.2.0"`.  
`[proved]` crates.io HTTP 404, quoted above. This tree is a Python package, not a Rust crate.  
`[proved]` `RESULTS.md` absent (contents 404; tree has no RESULTS path). Changelog lives in `NOTES.md`.

### What it actually checks

`[design]` `__init__.py:7-11`: resolution-free; typed refusals `INCONCLUSIVE` / `COULD-NOT-LOOK`; “heuristics instrument, not a proof checker”.

`[proved]` Parser `statement_fidelity/parser.py:3-6` finds column-0 declarations and does not compute fully-qualified names. `Document` at 141-157 strips comments/strings and records decls.

`[proved]` `cli.py:49-83` `run_audit` walks `.lean` files and runs four detectors:

- `detect_restatement` `detectors.py:339` (`TYPE_OF_WRAPPER` and related kinds)
- `detect_bundled_hypothesis` `detectors.py:462`
- `detect_vacuity` `detectors.py:548`
- `detect_escape_hatches` `detectors.py:713`: axiom decls, regex `ESCAPE_PATTERNS` 646-659 (`sorry`, `native_decide`, `unsafe`, `implemented_by`, `partial`, `opaque`), `set_option` `skipKernelTC` 743-757, `maxHeartbeats`/`maxRecDepth` 758-763, `Classical.epsilon` sites 764-788

`[proved]` `analyses.py:17-53` `shadow_check` reports lexical occurrence facts and always sets `"verdict": "INCONCLUSIVE"`.

`[design]` `detectors.py:17-24`: findings are DETECTED / INCONCLUSIVE / COULD-NOT-LOOK; “The tool never emits a pass and never asserts that a statement is faithful, vacuous, or proved.”

### Kernel verdict?

`[inferred]` Heuristic scan only. Detector text mentions the Lean kernel when describing `native_decide` (`detectors.py:649-650`) and `skipKernelTC` (`detectors.py:748-750`); those lines report source tokens. The tool does not run the kernel (`README.md:16-18`, `__init__.py:10-11`).

---

## lexer-conformance-corpus

`[proved]` Repo: https://github.com/SuperInstance/lexer-conformance-corpus  
`[proved]` Description: `Zero-dependency golden corpus (Lean 4 snippets + expected token streams) and a token-diff conformance harness for hand-rolled Lean lexers.`  
`[proved]` Language field: Rust. Created 2026-12-30T15:20:18Z.  
`[proved]` HEAD `32b4ff41a5d2b76be415a0cefc25e495ba1fa6ac`, message `CI: add GitHub Actions workflow (test + clippy + fmt)`. GitHub push is after crates.io 0.1.0 publish time; compared crate blobs that exist on both sides match HEAD.  
`[proved]` GitHub `Cargo.toml` version `0.1.0` (blob `e884d57c18abc16ee2687798cd07452fdd8c40d7`).  
`[proved]` crates.io HTTP 200, single version 0.1.0, not yanked, 8 downloads.  
`[proved]` `RESULTS.md` present, blob `5f5ab830704bb09074a5d89ff0ba4089438cf133`, 3561 bytes.

### What it actually checks

`[design]` `src/lib.rs:3-13`: ten curated Lean snippets, hand-audited token streams, and a token-diff harness. “makes no claim about Lean's official lexer.”

`[proved]` `src/corpus.rs:1-9` golden corpus schema `lexer-conformance-fixtures/v1`. Token kinds at 25-34: Kw, Ident, Num, Str, Char, Comment, Attr, Sym.

`[proved]` `src/harness.rs:16-33` Profile flags normalize the golden side only (`collapse_keywords`, `split_hash_commands`, `ungroup_attrs`, `split_symbols`, `drop_comments`). `LexerAdapter` 125-129. LCS `diff` 168. `run_all` 306-318 runs every snippet and counts passes.

`[proved]` `src/reference.rs:1-11`: built-in tokenizer whose job is corpus self-consistency; “NOT an oracle for real Lean tokenization.”

`[measured]` Live `RESULTS.md:15-20` records reference 10/10 exact, no-exec-assert 10/10 primitive, lean-trust-scan 9/10 primitive, claim-surface 10/10 primitive_no_comments. Residual lean-trust-scan fractional-numeral split is at `RESULTS.md:43-57`. Those RESULTS numbers were not re-run this turn `[unverified]` as current test output.

### Kernel verdict?

`[inferred]` Token-diff conformance harness only. It compares lexer output to a hand-audited golden stream. It does not parse Lean semantically and does not call the Lean kernel.

---

## lean-export-index

`[proved]` Repo: https://github.com/SuperInstance/lean-export-index  
`[proved]` Description: `Constant-memory on-disk index, positional stats and checker-capacity model for lean4export NDJSON streams`  
`[proved]` Language field: Rust. Created 2026-12-30T09:56:02Z.  
`[proved]` HEAD `996188f7ed2b3692d9a8851178ef5114f336bf32`, message `lean-export-index v0.1.5: keep the human Cargo.toml (metadata only)`.  
`[proved]` GitHub `Cargo.toml` version `0.1.5` (blob `4a3b0d9cf438ea3b020098b019382cc2040e9d01`). GitHub CHANGELOG top entry is `[0.1.5]`.  
`[proved]` crates.io HTTP 200, versions 0.1.0 through 0.1.6, none yanked, newest 0.1.6 published 2026-12-31T01:17:52.81855Z by SuperInstance, 24 downloads. crates.io 0.1.6 is later than GitHub `pushed_at` 2026-12-30T17:29:14Z.  
`[proved]` crates.io 0.1.5 tarball source blobs match GitHub HEAD. crates.io 0.1.6 tarball `Cargo.toml.orig` version is 0.1.6; content diffs vs GitHub HEAD are `CHANGELOG.md`, `Cargo.lock`, `README.md`.  
`[proved]` `RESULTS.md` present on GitHub HEAD, blob `8416a8fc056a75c773045f1c47dc48455b8ce286`, 14282 bytes. Same RESULTS blob content matched both 0.1.5 and 0.1.6 crate extracts in the overlap compare.

### What it actually checks

`[design]` `src/lib.rs:1-13`: constant-memory index, positional stats, and checker-capacity model for lean4export 3.1.0 NDJSON. “no expression interning, no type-checking”.

`[proved]` `src/scan.rs:1061-1088`: each non-empty line is JSON-parsed; a truncated unparsable final line is treated as a prefix boundary; the first valid line must be `meta`.

`[proved]` `src/meta.rs:6-9` supports format major 3, schema minor 1. `Meta::parse` 26-47 rejects a different major with `UnsupportedFormatMajor`.

`[proved]` `src/scan.rs:1564` `build_index` and 1577 `scan_reader` feed the stream and optionally write an on-disk index. `src/capacity.rs:315` `predict` estimates how many declarations fit an arena-cap model from positional stats.

`[design]` GitHub README `README.md:16-17`: “It is not a verifier and makes no proof/truth claim. It indexes what the stream declares and what its expression DAG references; it does not check types, axioms, or statement fidelity.”

`[proved]` GitHub HEAD README line 61 still says “Reproduce con-ron's 69.0% accepted boundary”. crates.io 0.1.6 README line 61 says “Reproduce con-ron's accepted lower bound (1,598,150 of 2,314,919 declarations = 69.037%, not an exact boundary)”. That README delta is the published 0.1.6 documentation change.

`[measured]` Live `RESULTS.md:13-32` golden table for 1 MiB and 8 MiB prefixes (bytes, lines, decl kinds, meta lean4export 3.1.0 / Lean 4.34.1, RSS, index ratio, capacity 69.037%). Those RESULTS numbers were not re-measured this turn `[unverified]` as current run output.

### Kernel verdict?

`[inferred]` Index / stats / capacity model only. The crate states it does not type-check (`src/lib.rs:7-8`) and is not a verifier (README.md:16-17). Capacity `predict` is a numeric model over positional stats, not a kernel verdict.

---

## Version seams recorded this turn

1. `[proved]` lean-export-index GitHub HEAD is 0.1.5; crates.io max is 0.1.6. Source files compared this turn match; README/CHANGELOG/Cargo.lock differ.
2. `[proved]` no-exec-assert GitHub version 0.1.1 is unpublished on crates.io (HTTP 404). RESULTS.md still recommends folding the delta into lean-trust-scan.
3. `[proved]` statement-fidelity 0.2.0 has no crates.io crate and no `RESULTS.md`.
4. `[proved]` lexer-conformance-corpus GitHub HEAD is a later CI commit than the 0.1.0 publish; compared crate content still matches HEAD.
5. `[measured]` claim-surface GitHub language field is Lean while the shipped tree is Rust.

One-lens evidence. A later blind re-run is expected.
