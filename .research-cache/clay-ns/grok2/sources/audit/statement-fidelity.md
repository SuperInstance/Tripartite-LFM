# Estate audit: SuperInstance/statement-fidelity

Access date: 2026-12-30. One-lens evidence, not a final conclusion.

Repo: https://github.com/SuperInstance/statement-fidelity
HEAD: `6eebeab95f3a7fc228841fa460ecd690ece83a0c` (2026-12-30T05:05:14Z) [verified-by-fetch]
Default branch: `main`. Stars: 0. Language: Python. GitHub license field: null. `pyproject.toml:11` license text: MIT. [verified-by-fetch]
CI: `actions-workflows.json` `total_count: 0`; `actions-runs.json` `total_count: 0`. [verified-by-fetch]
This audit used already-fetched bodies under `sources/audit/src/statement-fidelity/`. No network. No git. Tests were not executed.

Method: read `README.md` and every `.py` body listed in `fetch-manifest.json` (`rs_py`). Tree has **0** `.rs` files. Fixtures, `NOTES.md`, `examples/README.md`, `pyproject.toml`, and `shadow_names.json` were also read for README claim checks.

Saved bodies: `sources/audit/src/statement-fidelity/`.

---

## (a) README vs code

### What the instrument claims to be

README lines 15–21 [verified-by-fetch]:

> **First paragraph, honestly.** This is a *heuristics probe, not a proof checker*. It
> never asserts that a statement is faithful, vacuous, or proved; it never resolves a
> name; it never verdicts a shadow. Every entry it reports is either a *local,
> mechanical fact* (file, line, evidence text) or a *candidate for a human reader*,
> labelled as such. Where an analysis would need name resolution or elaboration to
> reach a conclusion it emits a **typed refusal** -- `INCONCLUSIVE` (looked, could not
> decide) or `COULD-NOT-LOOK` (no input) -- and never a pass.

`statement_fidelity/__init__.py:6-11` [verified-by-fetch]:

> The instrument is deliberately resolution-free. Where an analysis would need
> name resolution or elaboration to reach a conclusion it emits a typed refusal
> (INCONCLUSIVE: looked, could not decide; COULD-NOT-LOOK: no input) and never
> a pass. It is a heuristics instrument, not a proof checker: it never asserts
> that a statement is faithful or vacuous.

`statement_fidelity/detectors.py:17-24`:

> Every finding is either
>
> * DETECTED      -- a mechanical, local fact (file, line, evidence text);
> * INCONCLUSIVE  -- the detector looked and could not decide;
> * COULD-NOT-LOOK -- the detector had no input to look at.
>
> Refusals are first-class output. The tool never emits a "pass" and never
> asserts that a statement is faithful, vacuous, or proved.

`statement_fidelity/report.py:41-44` Markdown banner:

> This is a structural probe battery, **not a proof checker**. It never
> asserts that a statement is faithful, vacuous, or proved. Every entry
> is a local mechanical fact (file, line, evidence) or a typed refusal.

**Proof claim:** README and module docs deny it. No Lean toolchain, no elaborator, no kernel. `cli.py:147-148` records `"name_resolution": "NOT-ATTEMPTED (typed refusals emitted instead)"`.

**Does it ever emit pass?** Finding verdicts in the fetched Python are only `DETECTED`, `INCONCLUSIVE`, and the unused constant `COULD-NOT-LOOK`. Shadow records always set `"verdict": "INCONCLUSIVE"` (`analyses.py:48`). The string `PASS` does not appear as a finding verdict. Adjacent surfaces that are pass-like:

- CLI default `--fail-on none` returns `0` even when findings exist (`cli.py:217-221`). `tests/test_detectors.py:215` asserts `returncode == 0` on a fixtures directory that contains findings.
- `--expectations` writes boolean `"match"` (`analyses.py:75`) and Markdown prints `"OK"` / `"MISMATCH"` (`report.py:112`). `analyses.py:61` says a missing declaration is a mismatch, never a pass.
- Markdown empty-family text is `"_no sites found by the lexical detectors._"` (`report.py:68`).

`tests/test_detectors.py:176-181` `test_no_verdict_is_ever_a_pass` asserts finding verdicts stay inside `{DETECTED, INCONCLUSIVE, COULD-NOT-LOOK}` and that `"PASS"` is absent. That test does not inspect CLI exit codes or expectation `"OK"` rows.

### Splitter and operator spelling

README lines 60–61:

> The splitter is **binder-aware**: a logical-and inside a binder *type*
> (`forall x : P and Q, R x`) is never mistaken for a top-level conjunct, and
> implication splitting is right-associative (`A -> B -> C` has antecedent `A`).

`statement_fidelity/detectors.py:37-40`:

> AND = "\u2227"
> IMPL = "\u2192"
> EXISTS = "\u2203"
> FORALL = "\u2200"

`split_segments` (`detectors.py:155-197`) splits only on those Unicode separators. `implication_split` (`detectors.py:237-244`) splits only on U+2192. `_EMPTY_QUANT_RE` (`detectors.py:544-546`) matches U+2200, not ASCII `forall`.

Fetched fixtures and `examples/demo-project/Demo.lean` use `∧`, `→`, and `∀`. `tests/fixtures/binder_scope.lean:3-5` is `theorem scoped (x : P ∧ Q)` and `theorem scoped_forall : ∀ x : P ∧ Q, R x`. `tests/test_detectors.py:60-63` feeds `"A \u2192 B \u2192 C"`. No fetched test feeds ASCII `->`, `/\`, `and`, or `forall`.

On ordinary Lean 4 source that writes `False -> Q` or `P /\ P`, `implication_split` returns an empty antecedent (`detectors.py:241-242`), so `FALSE_HYPOTHESIS` (`detectors.py:589-595`) does not fire, and `TRUE_CONCLUSION` compares the unsplit statement to `"True"` (`detectors.py:596-601`). Conjunction detectors (`conjuncts_of`, `TAUTOLOGICAL_CONJUNCT`, bundled `∧` bodies) likewise see one conjunct.

### Restatement, bundles, vacuity, escape hatches

README lines 52–53:

> * `STATEMENT_MIRRORS_DECL` -- the whole statement is the name of another
>   declaration in the same project, so the theorem restates it.

`cli.py:79` calls `det.detect_restatement(doc, rel)` with no `known_names`. `detect_restatement` (`detectors.py:341-342`) then does `known.update(d.name for d in doc.decls)` — names from the current file only.

README lines 48–49: `TYPE_OF_WRAPPER` is a conjunction of `type_of% @X` clauses. `TYPEOF_RE` (`detectors.py:43`) is `^type_of%\s*@\s*([\w.]+)$`. Fixture `restatement.lean:4` matches. `restatement.lean:5` `type_of% (someTerm x)` lacks `@`, so that clause is not a wrapper label.

README lines 75–77: `BUNDLE_STRENGTH_UNRESOLVED` is a refusal. Code emits `INCONCLUSIVE` (`detectors.py:530-536`). `cli.py:80` runs `detect_bundled_hypothesis` once per file while `props` is project-wide (`cli.py:75`). The strength loop (`detectors.py:526-537`) appends one refusal per bundled name on every file pass, so a multi-file audit repeats those refusals.

README lines 86–93 list vacuity kinds and `CARRIER_EMPTYNESS_UNKNOWN`. Code also emits `EMPTY_CARRIER_HYPOTHESIS` (`detectors.py:619-628`), which the README table omits. Empty-quantifier reasons say the statement is vacuous:

`detectors.py:608-609`:

> "a quantifier over an empty carrier is satisfied for every "
> "instance: the statement is vacuous"

`detectors.py:617-618` repeats `"the statement is vacuous"` for `EMPTY_BINDER_TYPE`. README line 16: "It never asserts that a statement is faithful, vacuous, or proved".

README lines 97–107 list escape hatches including `sorry`, `axiom`, `native_decide`, `unsafe`, `skipKernelTC`, `Classical.epsilon`, `PARTIAL`, `IMPLEMENTED_BY`, `OPAQUE`, `RESOURCE_OPTION`. `ESCAPE_PATTERNS` (`detectors.py:646-659`) matches those regexes on sanitized lines. Code also emits `SKIP_KERNEL_TC_DISABLED` (`detectors.py:752-757`). `RESOURCE_OPTION` is only `maxHeartbeats` and `maxRecDepth` (`detectors.py:758-763`). `#eval`, `run_cmd`, `admit`, `macro`, `elab`, and `extern` are absent from the README table and from `ESCAPE_PATTERNS`. Fixture `tests/fixtures/escape.lean:1-2` contains `#eval 1 + 1` and `run_cmd pure ()`; `test_constructs` (`test_detectors.py:152-155`) asserts only `SORRY`, `AXIOM_DECL`, `NATIVE_DECIDE`, `UNSAFE`, `SKIP_KERNEL_TC`.

README lines 108–110:

> Everything is matched on comment- and string-stripped text, so a construct
> mentioned in a comment is not an escape.

`lexer.py:22-82` blanks `--` comments, nested `/- -/`, and `"..."` strings. Raw strings `r#"..."#`, char literals, and guillemet identifiers are not separate lexer states. A `"` inside a raw string still opens the ordinary string scanner (`lexer.py:60-80`).

README lines 40–42: directory walk skips `.lake`, `.git`, `build`, `__pycache__`, `node_modules`, `.venv`. `cli.py:17` also skips `.elan`.

README line 176: `python3 -m statement_fidelity --self-test     # unittest, 29 tests`. Fetched `def test_` count is 29 (`test_detectors.py` 24 + `test_analyses.py` 5). `pyproject.toml:10` `requires-python = ">=3.8"`; `dependencies = []` (`pyproject.toml:17`). Match.

README lines 20–21 advertise `COULD-NOT-LOOK` (no input). The constant exists (`detectors.py:33`). No fetched `.py` constructs a finding with that verdict. Empty input raises `SystemExit("no Lean files found...")` (`cli.py:52-53`).

Parser: declarations are column-0 keyword lines (`parser.py:170-175`, `parser.py:186-191`). Indented `theorem` lines are not declarations. README Known limits (`README.md:162-172`) do not mention column-0 parsing or Unicode-only operators.

### Implementation match table

| README claim | Code | Status |
|---|---|---|
| Heuristics probe, not a proof checker; no name resolution | `cli.py:147-148`; detectors lexical; no Lean invocation | match [verified-by-fetch] |
| Never a pass (finding/shadow verdicts) | verdicts `DETECTED` / `INCONCLUSIVE`; shadow always `INCONCLUSIVE`; `PASS` unused | match for finding/shadow verdicts; CLI exit 0 and expectation `OK` remain |
| `COULD-NOT-LOOK` when no input | constant only; empty walk is `SystemExit` `cli.py:52-53` | mismatch |
| Binder-aware `and` / right-associative `->` | splitters key off `∧` / `→` / `∀` `detectors.py:37-40` | mismatch on the README's own ASCII examples |
| `STATEMENT_MIRRORS_DECL` across the project | `cli.py:79` omits `known_names`; known set is current file `detectors.py:341-342` | mismatch |
| Comment/string stripping | `lexer.py` comments + `"..."` only | partial |
| Four detector families and listed kinds | implemented, plus extra kinds `EMPTY_CARRIER_HYPOTHESIS`, `SKIP_KERNEL_TC_DISABLED` | mostly match; extras undocumented |
| Never asserts vacuous | `detectors.py:609` and `:618` `"the statement is vacuous"` | mismatch |
| stdlib only, Python 3.8+, 29 tests | `pyproject.toml`; 29 `def test_` | match |
| Skip dirs as listed | `cli.py:17` also `.elan` | extra skip, undocumented |

---

## (b) Hazard inventory

This section inventories (1) Lean constructs the instrument reports and (2) unfinished-work / hazard tokens inside the fetched Python.

### Lean constructs reported

From `detectors.py` [verified-by-fetch]:

| Family | Kinds in code |
|---|---|
| restatement | `TYPE_OF_WRAPPER`, `TYPE_OF_RESTATEMENT_CONJUNCT`, `STATEMENT_MIRRORS_DECL`, `PROOF_ECHO`, `SINGLE_TERM_PROOF` |
| bundled_hypothesis | `BUNDLED_HYPOTHESIS`, `BUNDLED_ASSERTION`, `CONJUNCTED_HYPOTHESIS`, `BUNDLE_NAME_AMBIGUOUS`, `BUNDLE_STRENGTH_UNRESOLVED` |
| vacuity | `EMPTY_STRUCTURE`, `TAUTOLOGICAL_CONJUNCT`, `TRUE_CONJUNCT`, `FALSE_HYPOTHESIS`, `TRUE_CONCLUSION`, `EMPTY_QUANTIFIER`, `EMPTY_BINDER_TYPE`, `EMPTY_CARRIER_HYPOTHESIS`, `CARRIER_EMPTYNESS_UNKNOWN` |
| escape_hatch | `AXIOM_DECL`, `SORRY`, `NATIVE_DECIDE`, `UNSAFE`, `IMPLEMENTED_BY`, `PARTIAL`, `OPAQUE`, `SKIP_KERNEL_TC`, `SKIP_KERNEL_TC_DISABLED`, `RESOURCE_OPTION`, `EPSILON_WITNESS`, `EPSILON_AS_ASSERTION`, `EPSILON_PREDICATE_UNRESOLVED` |

Shadow probe: every curated name yields `INCONCLUSIVE` (`analyses.py:48`). `shadow_names.json:2-3` states the list is a heuristic prompt, not a proof.

### Tokens in the instrument sources

No `TODO`, `FIXME`, `unimplemented`, or `NotImplemented` in fetched `.py` or README. [verified-by-fetch]

`sorry` in Python is detector text, fixtures loaded by tests, or the skip `if norm(body).startswith("sorry")` (`detectors.py:379-380`). It is not an unfinished proof in this repository.

`pass` as a Python statement: none in fetched `.py`. Verdict `"PASS"`: none.

`.rs` files: none.

Comment/string handling holes that affect hazard matching:

- Guillemet `«sorry»` is not stripped; `\bsorry\b` can match inside guillemets (`lexer.py` has no `«` state; `ESCAPE_PATTERNS` `SORRY` is `\bsorry\b`).
- Char literals are not stripped.
- Unclosed `"` ends at newline (`lexer.py:75-77`); an unclosed `/-` consumes to EOF as spaces (`lexer.py:37-51`) with no diagnostic channel.
- ASCII `->` / `/\` / `forall` statements miss vacuity and implication splits, as in (a).

---

## (c) Test inventory and assertions

29 tests. This audit read the test sources; it did not run them. No CI workflows on the fetched Actions listing.

### `tests/test_analyses.py` (5)

1. `test_refusal_never_pass` (22): `shadow.lean` + `RiemannHypothesis` → verdict `INCONCLUSIVE`, declaring_sites `[1]`, occurrences `1`.
2. `test_match_and_mismatch` (31): `manifest.lean` expectations: `foo@1` match True; `bar@2` True; `bar@99` False; `missing@3` False.
3. `test_touched_lines` (47): coverage of `manifest.lean` with a finding on line 2 → total 2, touched 2, untouched 0.
4. `test_ranges_and_hashes` (56): decl at line 1 is `foo`/`def`/end 1; span and body sha256 truthy.
5. `test_body_marker_ignores_later_assignments` (63): inline theorem with `have step : P := h` → type `Q`, body contains `exact step`.

### `tests/test_detectors.py` (24)

1. `test_conjunction_inside_binder_type_is_not_top_level` (48): `binder_scope.lean` both headers → 1 conjunct.
2. `test_binder_types_are_extracted` (55): binder types `["P ∧ Q"]`.
3. `test_implication_split_is_right_associative` (60): `"A → B → C"` → antecedent `A`, conclusion `B → C`.
4. `test_no_arrow_means_no_antecedent` (65): `"P ∧ Q"` → antecedent `""`.
5. `test_type_of_wrapper` (72): `TYPE_OF_WRAPPER`, verdict `DETECTED`, detail contains `base_a`.
6. `test_proof_echo` (80): one `PROOF_ECHO`, decl `echo`.
7. `test_multi_step_proof_is_not_a_restatement` (87): `real_proof` absent from restatement decls.
8. `test_bundled_hypothesis_detected` (99): `conditional` in `BUNDLED_HYPOTHESIS` decls.
9. `test_bundled_assertion_detected` (103): `BUNDLED_ASSERTION` decls == `["asserts_package"]`.
10. `test_conjuncted_hypothesis_only_for_a_single_blob` (107): `CONJUNCTED_HYPOTHESIS` decls == `["blob_hypothesis"]`.
11. `test_strength_refusal_is_typed` (111): `BUNDLE_STRENGTH_UNRESOLVED` hits exist; each verdict `INCONCLUSIVE`.
12. `test_empty_quantifier` (123): `EMPTY_QUANTIFIER` in vacuous.lean findings.
13. `test_false_hypothesis_and_true_conclusion` (126): both kinds present.
14. `test_empty_binder_type` (130): inline `theorem v (x : Empty) : R x := sorry` → `EMPTY_BINDER_TYPE`. Loads `binder_scope.lean` into unused `doc`.
15. `test_tautological_conjunct` (137): decls `tautology`, `tautology3`.
16. `test_carrier_emptiness_is_refused_not_guessed` (141): every `CARRIER_EMPTYNESS_UNKNOWN` hit has verdict `INCONCLUSIVE`. Does **not** assert that any such hit exists. `vacuous.lean` theorems quantify `Empty` (skipped at `detectors.py:631-632`) or have no `∀`.
17. `test_constructs` (152): escape.lean contains `SORRY`, `AXIOM_DECL`, `NATIVE_DECIDE`, `UNSAFE`, `SKIP_KERNEL_TC`.
18. `test_epsilon_as_assertion` (157): `EPSILON_AS_ASSERTION` and `EPSILON_PREDICATE_UNRESOLVED`.
19. `test_comments_and_strings_are_not_escapes` (163): comment `axiom sorry` ignored; one real `SORRY`. Test source uses a comment, not a string literal, despite the test name.
20. `test_no_verdict_is_ever_a_pass` (176): bundled.lean finding verdicts ⊆ `{DETECTED, INCONCLUSIVE, COULD-NOT-LOOK}`; `"PASS"` absent.
21. `test_every_finding_has_a_reason` (183): every `.lean` fixture finding has truthy `reason` and `kind`.
22. `test_directory_audit_is_json_serialisable` (194): `run_audit([FIX])` schema `statement-fidelity/2`; files > 1; findings > 0; refusals > 0.
23. `test_single_file_audit` (202): one file; sha256 truthy.
24. `test_cli_writes_json_and_markdown` (207): subprocess module run on FIX with `--json`/`--markdown`/`--quiet`; **returncode 0**; JSON has `findings`; Markdown contains `Typed refusals`.

`tests/__init__.py` is empty (0 bytes). [verified-by-fetch]

No test covers ASCII `->` / `/\` / `forall`, project-wide `STATEMENT_MIRRORS_DECL`, `COULD-NOT-LOOK` emission, raw strings, guillemets, or `#eval` / `run_cmd`.

---

## (d) Honesty grade

**Grade: B**

The README's first paragraph correctly describes a lexical heuristics probe. Finding and shadow verdicts never emit `pass`. The 29-test count matches. Stdlib-only packaging matches `pyproject.toml`.

The grade stays below A because several README sentences describe behaviour the code does not implement on the syntax the README itself prints: binder-aware `and` and `A -> B -> C` (`README.md:60-61`) versus Unicode-only splitters (`detectors.py:37-40`); `COULD-NOT-LOOK` (`README.md:20-21`) never constructed; `STATEMENT_MIRRORS_DECL` "same project" (`README.md:52-53`) versus per-file names (`cli.py:79`); "never asserts ... vacuous" (`README.md:16`) versus `"the statement is vacuous"` (`detectors.py:609`, `:618`). Tests use Unicode fixtures, so they do not pin the README's ASCII examples.

Strongest mismatches:

1. README splitter examples use ASCII `and` / `->`; code splits only `∧` / `→` / `∀`.
2. README says the tool never asserts vacuous; empty-carrier reasons say `"the statement is vacuous"`.
3. README advertises `COULD-NOT-LOOK`; no finding uses that verdict.
4. README says restatement mirrors a declaration in the same project; `run_audit` never passes cross-file names.

---

## Source paths read

Fetched and read (bodies):

- `README.md`
- `statement_fidelity/__init__.py`
- `statement_fidelity/__main__.py`
- `statement_fidelity/analyses.py`
- `statement_fidelity/cli.py`
- `statement_fidelity/detectors.py`
- `statement_fidelity/lexer.py`
- `statement_fidelity/parser.py`
- `statement_fidelity/report.py`
- `tests/__init__.py`
- `tests/test_analyses.py`
- `tests/test_detectors.py`

Also read for README claim checks:

- `pyproject.toml`
- `NOTES.md`
- `examples/README.md`
- `examples/demo-project/Demo.lean`
- `statement_fidelity/data/shadow_names.json`
- `tests/fixtures/*.lean` (all 11)
- `fetch-manifest.json`, `head.json`, `meta.json`, `actions-workflows.json`, `actions-runs.json`

`.rs` files in tree: none.
