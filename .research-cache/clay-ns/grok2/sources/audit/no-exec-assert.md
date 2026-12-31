# Estate audit: SuperInstance/no-exec-assert

Access date: 2026-12-30. One-lens evidence, not a final conclusion.

Repo: https://github.com/SuperInstance/no-exec-assert
HEAD: `df6fc1f515ed5a1df4224842e4ced0282672dd65` (2026-12-30T16:16:57Z) [verified-by-fetch]
Default branch: `main`. License field: Apache-2.0. Stars: 0. Language: Rust. [verified-by-fetch]
Description: `Read-only Lean 4 source and lean4export NDJSON scanner that never executes artifact code, with tri-state policy assertions (unpublished prototype; corpus conformance tests included)` [verified-by-fetch]
CI: run 52789737898, `completed` / `success` on that HEAD. [verified-by-fetch]
This audit used already-fetched bodies under `sources/audit/src/no-exec-assert/`. No network. No git. `cargo test` was not re-run.

Method: read `README.md` and every `.rs` body listed in `fetch-manifest.json` (`rs_py`). Tree has **0** `.py` files. `Cargo.toml`, CI workflow, `RESULTS.md`, `CHANGELOG.md`, and the fixtures named by tests were also read for README claim checks.

Saved bodies: `sources/audit/src/no-exec-assert/`.

---

## (a) README vs code

### What the scan is

README lines 3–5 [verified-by-fetch]:

> **Heuristic static triage; not a formal proof. A clean scan is not a soundness, safety,
> or non-execution guarantee about the input. No Lean code is executed by this scanner.
> Dangerous constructs are report-only.**

README lines 7–9:

> `no-exec-assert` is a zero-runtime-dependency Rust crate (library + CLI) that scans
> Lean 4 source text and `lean4export` NDJSON streams by reading bytes/UTF-8 only, and
> asserts tri-state policy properties over the result (`pass` / `fail` / `unknown`).

README lines 11–14:

> Status: Stage-4 candidate-validation prototype (`0.1.1`, unpublished). See
> [`RESULTS.md`](RESULTS.md) for measured evidence and the honest overlap assessment
> (recommendation there: fold the delta into `lean-trust-scan` as a module, not a second
> published crate).

**Fold into `lean-trust-scan`:** yes. The README states that recommendation at lines 13–14 and again at lines 198–200: `Not a replacement for lean-trust-scan`. `RESULTS.md:13` and `RESULTS.md:170` carry the same merge recommendation. `RESULTS.md:227-229` adds that the fold "has already landed in `lean-trust-scan`". The README still phrases the fold as a recommendation.

`src/lib.rs:3-21` [verified-by-fetch]:

> A zero-dependency, read-only Lean source and lean4export NDJSON scanner
> whose code never evaluates, expands, compiles, or executes any byte from
> its input, plus tri-state policy assertions over the scan result.
>
> ## The no-execution boundary (design guarantee, not a formal proof)
> ...
> That is a property of this scanner's own code. It is NOT a formal proof
> that the scanned artifact is safe or behavior-free: a lexical scanner does
> not expand macros or elaborators, does not resolve imports, and cannot see
> runtime or hidden behavior. Findings are heuristic signals for a human or
> downstream audit pipeline. A clean scan is not a soundness, safety, or
> non-execution guarantee about the artifact.

`src/model.rs:13` `DISCLAIMER` repeats lexical triage, no execution of input, not a formal proof. `src/main.rs:15-16` and `:38-41` repeat the same boundary.

**Proof claim:** README, lib docs, disclaimer, and guarantee JSON deny a proof about the artifact. `NO_EXECUTION_JSON` (`model.rs:16`) ends `"it is not a kernel sandbox and not a formal proof about the artifact"`.

**Does policy emit pass?** Yes, by design. `Outcome::Pass` (`model.rs:353-357`). `assert_no_pattern` pass reason (`policy.rs:77-80`): `"no '{}' findings found by the lexical scan (heuristic; not a proof of absence of hidden behavior)"`. `forbid_eval_guarantee` pass reason (`policy.rs:256`): `"no eval-capable construct found by lexical scan (heuristic; does not rule out hidden behavior behind macros, elabs, imports, or constructs not in the hazard list)"`. README line 88: `"Pass is heuristic only."` Tests assert Pass on clean/adversarial fixtures (`tests/no_exec.rs:275-277`, `:285-286`) and on `--closure-bound 2` (`tests/cli.rs:107-108`).

README lines 80–82:

> `Outcome` is `Pass`, `Fail`, or `Unknown`. Unknown means the property cannot be decided
> for this input (wrong input kind, incomplete UTF-8 lexical coverage, or unrecognized
> pattern). Unknown is never silently turned into Pass. Exit code 2 only on Fail.

`policy.rs:5-6`: `"Unknown is never silently turned into Pass."` CLI exit 2 only when `failed > 0` (`main.rs:303-307`). Unknown assertions leave exit 0 (`tests/cli.rs:99-102`, `:194-198`). Match for the cases the README names.

Incomplete coverage in code is `!result.input.utf8_valid` (`policy.rs:65-70`, `:183-191`, `:244-249`). The lexer emits no diagnostic on an unclosed block comment, string, raw string, or guillemet (`lexer.rs:160-175`, `:204-232`, `:254-268`, `:343-349` consume to EOF). A later `#eval` after an unclosed `/-` is not tokenized. Policies can still return Pass on valid UTF-8. README Limits (`README.md:186-201`) document interpolation, guillemets, `#` adjacency, and escaped export keys. They do not document unterminated-literal swallow.

### Hazard table, lexer, export, CLI, API

README hazard table lines 59–73 lists 13 kinds: `eval`, `run_cmd`, `elab`, `macro`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `axiom`, `sorry`, `admit`, `env_mutation`, `io_process`. `HazardKind` (`model.rs:23-34`) and `ALL_HAZARDS` (`model.rs:39-53`) are those 13. Severities: `Elab` / `Macro` / `IoProcess` are Info; the rest Warning (`model.rs:97-101`). Match.

`eval` is `#` adjacent to `eval` or `eval!` (`source.rs:559-574`). `implemented_by` / `extern` fire only while `attr_depth > 0` (`source.rs:674-688`). `io_process` uses dotted identifier paths (`source.rs:265-275`, `:706-716`). Match README notes.

Lexer: hand-written, no regex crate (`lexer.rs:1-16`, `lex` `:116-429`). Comments stored separately (`lexer.rs:126-186`). Raw strings, strings, chars, guillemets become `Str` / `Char` / opaque `Ident`. Number scanner accepts `.` inside a numeral (`lexer.rs:388-409`). Match README lines 50–51 and corpus note lines 213–214.

Export: first top-level key per line (`export.rs:50-126`); header parsed with the small JSON parser (`export.rs:258-287`); `isUnsafe` / `safety` whitespace-tolerant byte scan (`export.rs:190-247`). Auto-detect: first non-empty line JSON object whose first key is `meta` (`scan.rs:171-181`); `.ndjson` / `.jsonl` imply export (`main.rs:92-97`). Match README lines 51–55.

README lines 37–38:

> The only `std::process` call in the crate is `std::process::exit` in `main()` to return the
> CLI exit code.

`src/main.rs:53` is `std::process::exit(run())`. `src/*.rs` has no `process::Command`. Self-audit (`tests/no_exec.rs:95-124`) scans `src/` for spawn/loader markers and asserts empty `[dependencies]`. Integration tests spawn the CLI with `std::process::Command` (`tests/cli.rs:2`, `:17-20`). README line 33 scopes the self-audit to `src/`.

README line 16: `#![forbid(unsafe_code)]`. `src/lib.rs:37`. `src/main.rs` has no crate-level forbid; the library crate is forbidden. Match for the library.

README lines 235–236: 24 integration tests (7 CLI, 3 corpus, 2 golden, 12 scanner) plus 1 doctest. Fetched `#[test]` count: `cli.rs` 7, `corpus_tests.rs` 3, `golden.rs` 2, `no_exec.rs` 12. `lib.rs:23-35` is the doctest. Match. `RESULTS.md:38` still says 21 integration tests / 22 passing; that paragraph predates corpus tests. README is the current count.

README line 17: built/tested on rustc/cargo 1.99.1. `Cargo.toml:5` `rust-version = "1.99"`. CI installs `dtolnay/rust-toolchain@stable` (`ci.yml:12-14`).

README lines 239–240: CI runs `cargo test --all-targets`, clippy `-D warnings`, `cargo fmt --check`. `ci.yml:17-22` matches. CI does not pass `--offline`. Corpus tests need the dev-dependency present.

Golden Challenge counts in README lines 75–77 (516 = 429+87; non-trailing 3 at 1737, 15194, 16494) are asserted in `tests/golden.rs:47-51` only if `../../flash-scratch/Challenge.lean` or `GLN_CHALLENGE` exists; otherwise the test prints SKIP and returns (`golden.rs:27-31`). Same skip for the 8 MiB export prefix (`golden.rs:143-150`). This audit did not re-scan those external files.

`from_json` recomputes derived fields (`json.rs:753-754` calls `recompute`). Match README lines 164–165.

`policy_summary` with no assertions returns Pass (`model.rs:528-536`). CLI text summary prints `policy=none` when no assertions were requested (`main.rs:428-447`).

### Implementation match table

| README claim | Code | Status |
|---|---|---|
| Heuristic triage; clean scan is not a safety proof | `lib.rs:16-21`, `DISCLAIMER`, policy pass reasons | match [verified-by-fetch] |
| Fold delta into `lean-trust-scan` | README 13–14, 198–200; `RESULTS.md:13`, `:170` | match (README recommends fold) |
| 0 runtime deps; one test-only `lexer-conformance-corpus` | `Cargo.toml:22-27` | match |
| Hand-written lexer; comments/strings/raw/chars/guillemets hide hazards | `lexer.rs`; scan keys off `Ident` / `#` | match |
| 13 hazard kinds and severities | `model.rs:23-53`, `source.rs:559-741` | match |
| Tri-state; Unknown never Pass; exit 2 only on Fail | `policy.rs`, `main.rs:303-307` | match for named Unknown cases |
| Unknown on incomplete UTF-8 | `utf8_valid` gates Pass | match |
| Only `std::process` call is `exit` in `main` | true of `src/`; tests use `Command` | match for `src/` |
| 24 integration tests + 1 doctest | `#[test]` 7+3+2+12; lib doctest | match |
| Challenge 516 / 87 / 3 | `golden.rs` skippable | README cites RESULTS; golden not re-run here |
| Unterminated comment/string coverage | lexer swallows to EOF; no diagnostic; Pass still possible | undocumented hole |

---

## (b) Hazard inventory

### Reported Lean / export hazards

`ALL_HAZARDS` [verified-by-fetch]: Eval, RunCmd, Elab, Macro, NativeDecide, ImplementedBy, Extern, Unsafe, Axiom, Sorry, Admit, EnvMutation, IoProcess.

Eval-capable set for `forbid_eval_guarantee` (`model.rs:106-119`): Eval, RunCmd, Elab, Macro, NativeDecide, ImplementedBy, Extern, Unsafe, EnvMutation, IoProcess. Axiom, Sorry, Admit are excluded. Match README line 88.

Sorry instance classes: `InInstance`, `NonTrailing` (`model.rs:166-173`). Non-trailing requires previous token on the same line to be `;` (`source.rs:585-598`). Command kind updates only when the first token on a line has `col == 0` (`source.rs:548-552`).

Export summary fields: decl kinds, `unsafe_decls`, `partial_defs`, name/level/expr/unknown/malformed/records (`model.rs:300-331`, `export.rs`). Export findings list stays empty (`scan.rs:144`); policy reads the summary.

Suppressions: comments only (`source.rs:426-484`); prefix `no-exec:`; `ignore` / `ignore-file`; `all` or `*` clears the selector (`source.rs:372-401`). Unrecognized bracket names become a free-form reason and suppress all (`source.rs:394-397`). Match README lines 167–184.

### Tokens in crate sources

No `TODO`, `FIXME`, `todo!`, or `unimplemented!` in fetched `.rs` or README. [verified-by-fetch]

`src/*.rs`: no `.unwrap(` / `.expect(`. Fallbacks: `unwrap_or` / `unwrap_or_else` (`main.rs:95`, `:311`; `source.rs:731`; `model.rs:476`). `#![forbid(unsafe_code)]` at `lib.rs:37`. `unsafe` in `src/` is the Lean hazard spelling or the export field `unsafe_decls`.

`src/main.rs` uses `std::process::exit` only. Tests: `cli.rs` uses `Command`; `unwrap`/`expect` are test harness panics (`cli.rs:20-24` and later; `no_exec.rs`; `golden.rs`).

Lexer comment/string contract holds on `tests/fixtures/adversarial.lean` as asserted by `adversarial_comments_strings_identifiers_zero_false_positives` (`no_exec.rs:263-278`): comments, nested blocks, strings, raw strings, chars, guillemets `«sorry»`/`«axiom»`, `my_sorry`, `sorry_free`, dotted `Nat.sorry` / `Foo.axiom`. Dotted skip is `after_dot` (`source.rs:59-63`, `:580-581`).

Documented holes that remain: interpolated `s!"..."` bodies opaque (`lexer.rs:246`; README 192–193); `#` adjacency (`source.rs:561-563`; README 193); export escaped keys (`export.rs:190-192`; README 194–196). Undocumented: unterminated comment/string/raw/guillemet consumes the rest of the file with no diagnostic.

---

## (c) Test inventory and assertions

24 `#[test]` functions + 1 doctest. No `src/` unit tests. This audit read the test sources; it did not execute them. CI on HEAD concluded success. Golden tests skip when Challenge.lean / 8 MiB export are absent.

### `tests/no_exec.rs` (12)

1. `eval_process_exit_is_reported_and_never_executed` (29): eval 3, io_process 3, total 6, closure 3, lines `[3,4,5]`; io_process report-only; forbid_eval Fail observed 6; queued assertion Fail; prints still-alive line.
2. `scan_str_also_reports_without_executing` (82): one `#eval io.Process.exit 0` → Eval 1, IoProcess 1, forbid_eval Fail.
3. `self_audit_no_process_spawn_or_dynamic_loading_calls` (95): every `src/*.rs` lacks listed spawn/loader markers; `checked >= 6` (tree has 9 `.rs` files); `lib.rs` contains `#![forbid(unsafe_code)]`; `[dependencies]` empty.
4. `guarantee_json_states_no_execution` (152): schema `no-exec-assert/guarantee/v1`; executes/compiler/shell/macro/loader false; external_dependencies 0; forbids_unsafe_code true.
5. `hazards_fixture_reports_every_hazard_kind` (195): each of 13 kinds count 1; total 13; closure 12; exact lines; env use_count 0 and mutations `[modifyEnv, setMainModule]`; forbid_eval Fail observed 10; unknown pattern `except` → Unknown; closure 12 Pass / 11 Fail.
6. `adversarial_comments_strings_identifiers_zero_false_positives` (263): 0 findings; all kinds 0; forbid_eval Pass; assert_no sorry Pass; closure 0 Pass.
7. `clean_fixture_has_no_findings` (282): 0 findings; forbid_eval Pass; assert_no sorry Pass.
8. `closure_bound_pass_fail_and_queued_builder` (290): closure.lean findings 2, closure 2; bound 2/3 Pass, 1 Fail; queued Pass summary; queued Fail summary with 2 failed.
9. `suppressions_inline_next_line_and_file_level` (321): suppression.lean 1 active sorry on line 4, 2 suppressed; file-level fixture 0 active / 3 suppressed, reason `accepted fixture`.
10. `export_sample_header_and_decl_kinds` (357): kind Export; header fields; decls total 8; unsafe 2; partial 1; malformed 1; records 12; export policies Fail/Unknown as tabulated; queued forbid_eval Unknown + unsafe Fail → summary Fail.
11. `empty_and_invalid_utf8_inputs` (426): empty → Lean, 0 findings, forbid_eval Pass; invalid UTF-8 with `#eval` → utf8_valid false, Eval 1, assert_no axiom Unknown, assert_no eval Fail; invalid UTF-8 with sorry and no eval-capable hit → forbid_eval Unknown.
12. `json_roundtrip_for_all_fixture_kinds` (463): eight fixtures round-trip struct and canonical JSON; empty / `{` / wrong schema / trailing junk error.

### `tests/cli.rs` (7)

1. `cli_eval_fixture_reports_and_survives` (33): plain scan exit 0; eval 3 / io_process 3; `--forbid-eval` exit 2; text contains eval warning and io_process info.
2. `cli_policy_exit_codes` (69): clean `--forbid-eval` exit 0 Pass; hazards `--assert-no axiom` exit 2; nonsense pattern exit 0 Unknown; closure-bound 2 exit 0 pass; bound 1 exit 2; three failing flags exit 2 with 3 failed.
3. `cli_export_modes` (133): `.ndjson` auto Export; header/decl counts; `--kind export` equal; text export lines; `--assert-no` axiom/unsafe/thm/def exit 2; export `--forbid-eval` / eval / sorry / closure-bound 0 all Unknown, exit 0.
4. `cli_tree_modes` (202): jsonl 2 files sorted, `.txt` ignored; tree JSON schema; text `policy=pass`; explicit `Ignored.txt` scan reports Eval 1 and IoProcess 1.
5. `cli_multiple_files_json` (268): two files → tree schema; total_findings 2; second file sorry 1 axiom 1.
6. `cli_json_roundtrip_jsonl_and_timing` (308): hazards JSON with `--assert-no axiom` exit 2 and canonical round-trip; jsonl 1 line / 13 findings; `--timing` stderr `elapsed_ms=`.
7. `cli_help_version_guarantee_and_errors` (337): help/version/guarantee exit 0; usage and I/O errors exit 1.

### `tests/golden.rs` (2)

1. `challenge_lean_golden_counts` (26): SKIP if Challenge.lean missing. Else bytes 1_927_468, lines 37_779; sorry 516 / broad 87 / non-trailing 3 at `[1737,15194,16494]`; elab/macro/env 1; listed other kinds 0; total 519; closure 518; elab line 14; macro line 10473; env use_count 643; forbid_eval Fail observed 3; assert_no sorry Fail 516; axiom/eval Pass; thm Unknown; closure 518 Pass / 517 Fail.
2. `export_8mib_prefix_golden_counts` (142): SKIP if export prefix missing. Else bytes 62_914_560, lines 1_191_740; decl totals 12_877; names 79_813; exprs 1_098_644; axiom Fail 3; unsafe Pass; thm Fail 8646; sorry/forbid_eval/closure Unknown.

### `tests/corpus_tests.rs` (3)

1. `corpus_snippets_are_all_discovered` (65): corpus length 10, not empty.
2. `no_exec_assert_lexer_matches_corpus` (71): `summary.total == 10` and `is_all_passed()`.
3. `no_exec_assert_scanner_reports_sorry_on_corpus_snippets` (85): `08_tactics_sorry.lean` yields sorry count ≥ 1.

### Doctest (`src/lib.rs:23-35`)

Scan `"theorem t : False := sorry\n"`; sorry count 1; `assert_no_pattern("sorry")` fails; `forbid_eval_guarantee().outcome == Pass` (sorry is not eval-capable).

---

## (d) Honesty grade

**Grade: A**

README lines 3–5, `src/lib.rs:16-21`, `DISCLAIMER`, CLI usage, and policy Pass reasons all describe lexical heuristic triage and a source-level no-execution boundary for this crate. The implementation reads bytes, lexes, and matches tokens. It does not invoke Lean. Policy Pass is labeled heuristic. Unknown is not rewritten to Pass for the cases the README names. The README recommends folding the delta into `lean-trust-scan` (lines 13–14). Test count 24+1 matches the fetched `#[test]` inventory.

Residual nits that do not change the grade: `RESULTS.md:38` still says 21 integration tests; CI uses `stable` rather than a 1.99.1 pin; `"only std::process call in the crate"` is true of `src/` and not of `tests/cli.rs`; Challenge/export goldens skip when those files are absent; unterminated comments/strings can hide later hazards without forcing Unknown.

Strongest mismatches:

1. README recommends folding into `lean-trust-scan`; `RESULTS.md:227-229` says that fold has already landed, while the README still presents it as a recommendation.
2. Unterminated `/-` / string / raw / guillemet consumes the rest of the file with no diagnostic; policies can still Pass on valid UTF-8. README Unknown coverage names only incomplete UTF-8.
3. README Challenge counts 516 / 87 / 3 are skippable in `tests/golden.rs` when the external file is missing.
4. `RESULTS.md:38` test count is stale relative to README 24+1 and the fetched `#[test]` list.

---

## Source paths read

Fetched and read (bodies):

- `README.md`
- `src/export.rs`
- `src/json.rs`
- `src/lexer.rs`
- `src/lib.rs`
- `src/main.rs`
- `src/model.rs`
- `src/policy.rs`
- `src/scan.rs`
- `src/source.rs`
- `tests/cli.rs`
- `tests/corpus_tests.rs`
- `tests/golden.rs`
- `tests/no_exec.rs`

Also read for README claim checks:

- `Cargo.toml`
- `.github/workflows/ci.yml`
- `RESULTS.md`
- `CHANGELOG.md`
- `off-duty.md`
- `tests/fixtures/hazards.lean`
- `tests/fixtures/adversarial.lean`
- `tests/fixtures/eval_process_exit.lean`
- `tests/fixtures/clean.lean`
- `tests/fixtures/closure.lean`
- `tests/fixtures/suppression.lean`
- `tests/fixtures/suppression_file.lean`
- `fetch-manifest.json`, `head.json`, `meta.json`, `actions-runs.json`

`.py` files in tree: none.
