# gln-crates ideation merge — outside-the-box second wave (2026-12-29)

Tracked-tree copy of `.research-cache/gln-crates/ideation/IDEATION-MERGED.md` (35 KB): synthesis and crates.io gap-check of the ByteDance/Seed-2.0-pro and tencent/Hy4 long-think ideation transcripts. First-wave kit: `claim-surface`, `lean-trust-scan`, `verdict-log`, `lean-export-index`, `lean-export-shard`. Top second-wave picks: `no-exec-assert`, `cold-artifact-query`, `coverage-unit`. All 65 candidate names verified free on crates.io at 2026-12-29 (see verify/). Note: Seed-2.0-pro overclaimed in places, caught in §5.

---

# IDEATION-MERGED.md — outside-the-box second-wave synthesis + gap-check (gln-crates)

Synthesized by the ideation gap-check worker, 2026-12-29 (~21:05 UTC). Inputs: `seed20pro/` (ByteDance/Seed-2.0-pro, 4 rounds), `hy4/` (tencent/Hy4, 4 rounds), and the Stage-2 merged evidence. crates.io claims below were **verified live** on 2026-12-29 (see §2); everything else keeps the program label convention [proved]/[measured]/[design]/[inferred]/[unverified]/[speculation].

**Bottom line.** Both agents independently converged on the *same* real gap: the current kit produces artifacts (claim surfaces, scans, verdict logs, indexes, shards) but has no layer for (1) the auditor's **no-execution / partial-evidence boundary**, and (2) the **lifecycle of its own numeric claims**. Hy4 named this most sharply (`cold-artifact-query`, `coverage-unit`, `input-closure`); Seed-2.0-pro contributed the strongest single trust primitive (`no-exec-assert`) and the only genuinely blue-ocean protocol (`generator-blind-audit`). The merged second wave should be **3 new crates + 3 modules + 1 fixture pack**, not a large suite.

---

## 1. Extraction of all candidate ideas (grouped, deduped, overlap-flagged)

### 1.1 Seed-2.0-pro — 36 ideas (round 1) → 15 retained (round 2) → 7 shortlist (round 3)

Round-1 themes (all 36):

- **Audit & receipt** (5): `verdict-aggregate`, `hazard-tombstone`, `coverage-normalizer`, `audit-trail-append`, `no-exec-assert`.
- **Massive-artifact engineering** (6): `positional-density-estimator`, `topo-shard-planner`, `declaration-fingerprint`, `stream-capacity-gauge`, `partial-verdict-cert`, `artifact-warmup-profile`.
- **Claim-surface tooling** (6): `conjunction-unpacker`, `name-statement-distance`, `prop-closure-trace`, `trust-set-budget`, `tautology-detector`, `theorem-diff`.
- **Generator–verifier decoupling** (5): `generator-blind-audit`, `certificate-threshold`, `oracle-proof-bundle`, `verification-cost-accounting`, `no-oracle-guarantee`.
- **Exact constructive math** (5): `eisenstein-ternary`, `gln-finite-field`, `pythagorean-quantize`, `cocycle-glue`, `phase-lock-snap`.
- **Scientific reproducibility** (3): `repro-pin-bundle`, `run-environment-fingerprint`, `null-result-cert`.
- **Verification-adjacent / blue-ocean** (6): `proof-compression-dict`, `holonomy-consistency-check`, `ramanujan-graph-tester`, `statement-embedding-lite`, `audit-fuzz-harness`, `topo-sort-receipt`.

Retained 15 (round 2, ranked): `no-exec-assert` · `generator-blind-audit` · `partial-verdict-cert` · `audit-trail-append` · `no-oracle-guarantee` · `positional-density-estimator` · `conjunction-unpacker` · `verdict-aggregate` · `coverage-normalizer` · `stream-capacity-gauge` · `trust-set-budget` · `oracle-proof-bundle` · `proof-compression-dict` · `eisenstein-ternary` · `holonomy-consistency-check`.

Final recommendation (rounds 3–4): build `no-exec-assert` → `conjunction-unpacker` → `partial-verdict-cert` → `verdict-aggregate` → `audit-trail-append` → `generator-blind-audit`; fold `conjunction-unpacker`→`claim-surface`, `positional-density-estimator`→`lean-export-index`, `verdict-aggregate`→`verdict-log`.

### 1.2 Hy4 — ~35 ideas (round 1) → 15 retained (round 2) → 10 deep-dived (round 3) → 5 recommended (round 4)

Round-1 themes (A–F):

- **A. Certificate/cheap-checking** (6): `witness-envelope`, `checker-id`, `proof-budget`, `certificate-diff`, `decline-cert`, `airgap-replay`.
- **B. AI-for-math / model-output validation** (6): `mathgen-promptlock`, `synthetic-math-fixtures`, `claim-evidence-map`, `model-artifact-provenance`, `counterexample-request`, `red-team-spec`.
- **C. Reproducibility / audit-provenance** (6): `negative-result-log`, `audit-horizon`, `coverage-unit`, `reproducibility-gap`, `audit-citation`, `scope-disclaimer`.
- **D. Massive-artifact engineering** (6): `range-slice-plan`, `positional-density`, `append-only-view`, `compressed-frame-capsule`, `cold-artifact-query`, `artifact-sampling-bias`.
- **E. Formal/spec tooling** (6): `definition-footprint`, `trust-boundary-spec`, `obligation-card`, `spec-change-impact`, `name-shadow-risk`, `quantifier-lens`.
- **F. Verification-adjacent / cross-domain** (5): `audit-tournament`, `claim-drift`, `review-sharding`, `benchmark-claim-linter`, `replication-queue`.

Retained 15 (round 2): `proof-budget` · `airgap-replay` · `synthetic-math-fixtures` · `coverage-unit` · `input-closure` · `cold-artifact-query` · `audit-tournament` · `claim-drift` · `review-sharding` · `benchmark-claim-linter` · `numeric-claim-ancestry` · `exact-rational-timeline` · `roundtrip-invariant` · `local-global-glue` · `observation-ledger`.

Final recommendation (round 4): build `cold-artifact-query` (rank 1) · `coverage-unit` (rank 2) · `input-closure` (rank 3) · `review-sharding` (rank 4); `synthetic-math-fixtures` as a **fixture pack, publish only after a bug-finding gate**; everything else folded, culled, or an internal research spike.

### 1.3 Cross-agent dedupe map (near-identical jobs)

| Seed-2.0-pro | Hy4 | Relationship |
|---|---|---|
| `coverage-normalizer` | `coverage-unit` | same job (typed coverage denominator arithmetic) — keep one (`coverage-unit`, sharper) |
| `audit-trail-append` | `observation-ledger` / `audit-horizon` | same family (append-only hash-chained log) — keep one thin slice |
| `no-exec-assert` | `airgap-replay` | complementary: Seed = "scanner that will never execute"; Hy4 = "declarative replay plan that lints forbidden ops" |
| `no-oracle-guarantee` | `airgap-replay` | overlapping offline/forbidden-operation guarantee |
| `partial-verdict-cert` | `witness-envelope` / `decline-cert` | overlapping partial-check certificate — Seed's is the sharper, buildable slice |
| `oracle-proof-bundle` | `witness-envelope` | overlapping bundle-for-verification envelope |
| `positional-density-estimator` | `positional-density` | identical; both agree it belongs in `lean-export-index`, not a crate |
| `conjunction-unpacker` | `quantifier-lens` | same clause/binder-structure utility |
| `trust-set-budget` | `trust-boundary-spec` | same trust-policy / review-budget concept |
| `stream-capacity-gauge` | `proof-budget` | same capacity/resource-contract concept |
| `verdict-aggregate` | `audit-tournament` | same multi-checker combine-without-majority-vote |
| `holonomy-consistency-check` | `local-global-glue` | same culled cocycle/holonomy seed analogy |
| `eisenstein-ternary` | `exact-rational-timeline` | both "exact constructive math" residue — both cull/fold |

Unique to Seed: `generator-blind-audit` (no Hy4 equivalent survived), `proof-compression-dict`.
Unique to Hy4: `cold-artifact-query`, `input-closure`, `review-sharding`, `synthetic-math-fixtures`, `numeric-claim-ancestry`, `claim-drift`, `benchmark-claim-linter`, `roundtrip-invariant`, `exact-rational-timeline`.

### 1.4 Overlap with the first-wave kit

- **Explicit folds (both agents agree):** `conjunction-unpacker`→`claim-surface`; `positional-density(-estimator)`→`lean-export-index`; `verdict-aggregate`→`verdict-log`; `coverage-normalizer`/`coverage-unit` decouples `verdict-log` + `lean-export-index` report denominators.
- **Seed pruned as kit/upstream duplicates:** `topo-shard-planner`→`lean-export-shard`; `prop-closure-trace`→`claim-surface`; `declaration-fingerprint`/`theorem-diff`→olean-export digest/compare; `tautology-detector`→Lean kernel; `certificate-threshold`→k-of-n signatures.
- **Hy4 pruned as kit/upstream duplicates:** `negative-result-log`/`audit-horizon`/`decline-cert`→`verdict-log`; `definition-footprint`/`spec-change-impact`/`name-shadow-risk`/`quantifier-lens`/`trust-boundary-spec`→`claim-surface`/`lean-trust-scan`/`lean-lex`; `positional-density`→`lean-export-index`; `benchmark-claim-linter`→`coverage-unit`.

### 1.5 Overlap with the culled list (STAGE2-MERGED §3) — the important check

- **Seed `eisenstein-ternary` → CULLED** "Eisenstein (SuperInstance `eisenstein`)"; **and a real crate `eisenstein` already exists** (325 dl, verified §2). Double overlap.
- **Seed `gln-finite-field` → CULLED** "exact-int-linalg" **and** the no-`*gln*`-branding rule (geometric-langlands owns the brand).
- **Seed `pythagorean-quantize` → CULLED** "PythagoreanQuantizer".
- **Seed `holonomy-consistency-check` → CULLED** "S5.3–S5.7 holonomy/phase-lock/adelic".
- **Seed `proof-compression-dict` → adjacent to CULLED** "seekable zstd (zstd-framed)".
- **Seed `declaration-fingerprint` → CULLED** "statement-digest standalone".
- **Seed `repro-pin-bundle` → overlaps CULLED** `challenge-manifest` / generic provenance.
- **Hy4 `witness-envelope`, `checker-id`, `model-artifact-provenance`, `decline-cert`, `observation-ledger` → CULLED** "in-toto/DSSE/JSON canonicalization, generic attestation/provenance" + `claim-ledger` (name taken).
- **Hy4 `compressed-frame-capsule` → adjacent to CULLED** "seekable zstd (zstd-framed)".
- **Hy4 `exact-rational-timeline`, `local-global-glue`, `roundtrip-invariant` → CULLED** seed-bank analogies (phase-lock / holonomy-adelic / mirror-twins-isomorphism-engines).
- **Hy4 `counterexample-request` → CULLED** "LLM semantic adequacy judge".

> **Discrepancy flag:** Seed's round-1 closing note claims "zero overlap with the culled list" — this is **false** (§5). Hy4 self-flagged nearly all of its culled-list overlaps in rounds 2 and 4; Seed did not.

---

## 2. crates.io reality check (verified 2026-12-29)

Method: `curl -A "gln-crates-ideation-gapcheck/1.0 (research; contact: program orchestrator)"` against `https://crates.io/api/v1/crates/<name>` (404 = name free) and `/api/v1/crates?q=<query>` for nearest neighbors. Raw results + timestamps in `ideation/verify/` (`crates-names.tsv`, `crates-nearby*.tsv`, `README.md`). **No HTTP failures** — every response was a clean 200/404.

### 2.1 Exact-name availability — all 65 candidate names are FREE

All 64 ideation names from both agents + the 5 first-wave names + `lean-export-shard` returned HTTP **404** (unregistered): `no-exec-assert`, `partial-verdict-cert`, `audit-trail-append`, `generator-blind-audit`, `no-oracle-guarantee`, `positional-density-estimator`, `conjunction-unpacker`, `verdict-aggregate`, `coverage-normalizer`, `stream-capacity-gauge`, `trust-set-budget`, `oracle-proof-bundle`, `proof-compression-dict`, `eisenstein-ternary`, `holonomy-consistency-check`, `cold-artifact-query`, `evidence-query-plan`, `coverage-unit`, `audit-coverage-unit`, `input-closure`, `repro-input-gap`, `review-sharding`, `attention-shard-plan`, `synthetic-math-fixtures`, `spec-trap-fixtures`, `witness-envelope`, `checker-id`, `proof-budget`, `certificate-diff`, `decline-cert`, `airgap-replay`, `audit-tournament`, `claim-drift`, `benchmark-claim-linter`, `numeric-claim-ancestry`, `exact-rational-timeline`, `roundtrip-invariant`, `local-global-glue`, `observation-ledger`, `mathgen-promptlock`, `claim-evidence-map`, `counterexample-request`, `red-team-spec`, `audit-horizon`, `negative-result-log`, `reproducibility-gap`, `audit-citation`, `scope-disclaimer`, `range-slice-plan`, `positional-density`, `append-only-view`, `compressed-frame-capsule`, `artifact-sampling-bias`, `definition-footprint`, `trust-boundary-spec`, `obligation-card`, `spec-change-impact`, `name-shadow-risk`, `quantifier-lens`, `replication-queue`, `claim-surface`, `lean-trust-scan`, `verdict-log`, `lean-export-index`, `lean-export-shard`.

Caveat: free today ≠ free at publish time; names are first-come. The *single-word roots* are crowded (§2.2).

### 2.2 Nearest existing crates for the jobs (top hits; downloads as-of 2026-12-29)

| Idea / job | Nearest existing crate(s) | Verdict on overlap |
|---|---|---|
| `eisenstein-ternary` (Seed) | **`eisenstein`** 325 dl — "Zero-drift hexagonal lattice constraints via Eisenstein integers — exact arithmetic"; `eisenstein-vs-z2`, `eisenstein-bench`, `gaussian-eisenstein`, `ricemath-elliptic-modular` | **Already built.** Kill `eisenstein-ternary`. |
| ternary side | **`balanced-ternary`** 15,249 dl; `dual_balanced_ternary` 12,996; `ternary-coordination`; `trit-algebra` | Covered. |
| `audit-trail-append` / `observation-ledger` | **`append-only`** 36,647 dl (append-only std structures); **`eventsdb`/`eventsdb-core`/`eventsdb-sqlite`** (append-only event log); `cqrs-es` 197,068; `eventlog` 300,921 | Core append-only *data structure* exists; the "hash-chained audit log that panics on out-of-order append" slice is thinner than Seed claimed. Seed's "all existing log libraries allow truncation/rewrite" is **false**. |
| `partial-verdict-cert` | **`docs-proof`** 848 dl — "Lean proof certificates for docs sites … with a verifier"; **`aver-cert`** 905 dl — "artifact certificate engine and verifier"; `susz`/`olean-export` | Full-proof certificates exist; the *partial-prefix* certificate is distinct but must integrate with `verdict-log`'s coverage schema, not duplicate it. |
| `verdict-aggregate` | **`ci-verdict`** 3,675 dl — "Decides which CI checks a change needs"; `verdict` 509 dl (X.509 validator) | `verdict` name taken; CI-aggregation near-neighbor exists → fold into `verdict-log`. |
| `conjunction-unpacker` | **`logic-form`** 18,157 dl (Cube/Clause/CNF/DNF); `sat-solver`; `mrs-tptp` | Generic CNF exists; the Lean-`∧`-AST-specific clause counter is a `claim-surface` module, not a crate. |
| `synthetic-math-fixtures` / `red-team-spec` | **`cargo-mutants`** 1,465,848 dl; **`cargo-gamma`** 7,006; `ripr` 78,756; `proptest`/`quickcheck`; `formal-conformance` 44 dl | Mutation/fixture infra exists generically; formal-spec *trap* fixtures are a niche fixture pack, not a crate. |
| `proof-budget` / `stream-capacity-gauge` | **`onebudgetspec-core`** 25,159 dl — "Register measurable budgets in YAML and gate on them"; `budget` 7,534 | Generic budget gating exists → fold, don't publish. |
| `cold-artifact-query` | `range-requests` 32,703; `http-range-client` 125,627; `async_http_range_reader` 2,067,541; DB/GraphQL query planners (`*query-planner`) | **Transport and SQL/GraphQL planners exist; the "evidence-feasibility under no-download/no-exec" planner does not.** Genuinely greenfield. |
| `review-sharding` | `sem-core` 117,186 (tree-sitter semantic diff); `shard` 5,259; `starshard` 170,814; code-review assignment tools | Data sharding ≠ attention sharding; still speculative. |
| `generator-blind-audit` | `pii` 7,194; `cloudproof_anonymization` 74,368 | These are *data* PII anonymizers, not author-blind formal-audit stripping → still greenfield (but zero external demand evidence). |
| `no-exec-assert` / `airgap-replay` | `ai-jail` 4,040 (bubblewrap sandbox); `sandbox` 3,462; container/sandbox tools | Sandbox ≠ static no-exec guarantee; the exact job is unowned ("no exec" query returned nothing relevant). |
| Lean tooling (context) | `olean-export` 7,649 · `olean-core` 16 · `susz` 2,131 · `susz-olean` 36 · `tree-sitter-lean4` 121,340 · `cargo-anneal` 8,039 · `lee-lean` 568 · `oxilean-export` 210 · `oxilean-verify` 70 | Confirms the first-wave's upstream snapshot; no new reader should be built. |
| `coverage-unit` | `cargo-llvm-cov`/`tarpaulin`/`grcov`/`oxc_coverage_*` | These are **code** coverage; verification-coverage *denominator arithmetic* is unowned. |

---

## 3. Ranked shortlist (14) for a second wave

Dispositions: **build next** / **module** / **later** / **prototype** / **cull**. Every name verified available (§2.1).

### 1. `no-exec-assert` — [build next · 0 deps] — Seed
- **Essence:** a source/export scanner that, *by construction*, never evaluates/expands/executes any code from the input artifact, and asserts static properties (`sorry` count, `#eval`/`run_cmd`/`elab`/`macro` presence, closure bound) on it.
- **Problem:** the judging machine may not run author code; every existing linter/analyzer executes macros/elabs. This is the missing trust boundary.
- **API:** `NoExecScanner::new(reader)` · `scan() -> ScanResult` · `assert_no_pattern(pat)` · `assert_closure_bound(n)` · `forbid_eval_guarantee()` · `to_json()`.
- **Standalone:** malware triage, untrusted-source review, air-gapped audit, firmware source review.
- **Overlap:** none found ("no exec" search empty); near = sandbox crates (different).
- **Evidence anchor:** Challenge.lean has 516 `sorry`, 1 `elab "new_file"` cluster (643 uses), 0 `run_cmd`/`#eval` — all already measured by Stage 2/3.
- **Cheapest falsification:** scan Challenge.lean; inject `#eval io.Process.exit 0`; assert it is *reported, never executed*. Kill if Lean ships an official no-exec parse mode.
- **Risks:** [speculation] the "proof_of_no_execution" name overclaims — it is a design guarantee, not a proof; must rename. Zero external demand evidence.
- **Labels:** [design] core; [measured] test vectors; [unverified] demand.

### 2. `cold-artifact-query` — [build next · 0 deps] — Hy4 (flagship)
- **Essence:** a 0-dep declarative planner answering "is this scientific question answerable under my current evidence boundary (source-only / prefix / full-stream / build-required) and forbidden operations?".
- **Problem:** Stage 2's auditor sits in a constrained evidence position; existing tools answer "can I parse this?", not "is this question even answerable?".
- **API:** `View::{SourceOnly, RemotePrefix, FullArtifact, BuiltArtifact, Unavailable}` · `Need` · `Forbidden::{ExecuteArtifactCode, Network, FullDownload, Build}` · `plan(q: &Question, e: &EvidenceCapsule) -> QueryReport` · `permitted_phrasing(&report) -> Phrasing` · `Bias::{PrefixOnly, LateDeclarationsUnseen, PositionalDensity}`.
- **Standalone:** remote scientific datasets, archive appraisal, compliance audit of huge logs, offline forensics.
- **Overlap:** transport (`http-range-client`) and SQL/GraphQL planners exist; the evidence-feasibility logic is unowned.
- **Evidence anchor:** concrete Stage-2 facts (first-line meta, first-3 axioms `propext/Quot.sound/Classical.choice`, 5 GB-offset Range failure, solution-decls-last).
- **Cheapest falsification:** encode 10 real Stage-2 questions × 5 evidence states; kill if all reduce to "use the right existing tool".
- **Risks:** [speculation] demand; may drift into a workflow engine; no downloader/decoder/runner allowed in scope.
- **Labels:** [design] core; [measured] test vectors; [unverified] demand/overlap.

### 3. `coverage-unit` — [build next · 0 deps] — Hy4
- **Essence:** typed verification-coverage denominator arithmetic so "69% checked" is never silently compared across units (decl/line/byte/clause/obligation/window/arena).
- **Problem:** 1,598,150 / 2,314,919 declarations = 69.0% is meaningless if mixed with lines/bytes; Stage-2 docs are full of mixed-denominator numbers.
- **API:** `Unit` · `Count { value, unit }` · `Coverage { checked, total }` · `ratio() -> Result<Ratio, ConvertError>` · `convert_when_exact()` · `incompatible(a,b)` · `lint_claim(text)`.
- **Standalone:** benchmark READMEs, backup verification, static-analysis report aggregation, scientific table linting.
- **Overlap:** code-coverage tooling exists, but not denominator-arithmetic. `coverage-unit` name free.
- **Evidence anchor:** the exact 69.0% / 65.1 / 92.5 / 740.7 density figures from Stage 2.
- **Cheapest falsification:** instrument `verdict-log`/`lean-export-index` outputs; kill (→ module) if no code actually uses typed denominators.
- **Risks:** reimplementable in 30 lines; risk of becoming a general units library. **Disposition hedge:** build as a small crate now, allow demotion to a `verdict-log` module.
- **Labels:** [design]; [measured] inputs; [speculation] adoption.

### 4. `partial-verdict-cert` — [build next, as `verdict-log` extension · 0–1 deps] — Seed
- **Essence:** a compact certificate that a checker verified exactly the first N declarations with proof nothing was skipped, mergeable across runs.
- **Problem:** con-ron verified 69% then declined (arena capacity); today there is no way to attest that the 69% was valid and not skipped.
- **API:** `PartialCert` · `generate(checker_log, up_to_offset) -> Cert` · `verify(cert, prefix) -> bool` · `coverage_percent()` · `merge(certs) -> Cert`.
- **Standalone:** incremental backup verification, stream integrity, partial build attestation.
- **Overlap:** `docs-proof`/`aver-cert` (full certs); must reuse `verdict-log`'s coverage + `sha2`, not a new schema.
- **Evidence anchor:** 69.0% decline boundary already in Stage 2.
- **Cheapest falsification:** cert for the 1 MiB prefix; flip one byte → verification fails.
- **Risks:** if checkers start natively emitting partial verdicts, the crate is only a format shim.
- **Labels:** [design]; [measured] anchor; [unverified] nearest-crate gap.

### 5. `input-closure` — [build next · 0 deps] — Hy4 (absorbs `airgap-replay`, `proof-budget`)
- **Essence:** a static linter over a *declared* workflow that finds hidden prerequisites and protocol conflicts (e.g. "scan source only" that implicitly needs Lake; a no-exec plan containing `lake build`).
- **Problem:** Stage 2's auditor seam means some tools need `.olean` build / code execution / full stream — hidden dependencies corrupt claims.
- **API:** `StepKind` · `Forbidden` · `Workflow { steps, forbidden, declared_inputs }` · `validate() -> GapReport` · `minimal_inputs()` · `protocol_conflicts()` · `to_ci_json()`.
- **Standalone:** reproducible builds, artifact evaluation, air-gapped audit, CI workflow linting.
- **Overlap:** Nix/Bazel/in-toto/SBOM (near but heavier); `airgap-replay` and `reproducibility-gap` fold in as modules.
- **Evidence anchor:** comparator.json sha256 pin, `.olean`-vs-prefix workflows from Stage 2.
- **Cheapest falsification:** encode 5 real workflows; if `cold-artifact-query` alone expresses the findings, fold into it.
- **Risks:** [speculation] workflows are usually implicit shell scripts.
- **Labels:** [design]; [inferred] seam; [unverified] demand.

### 6. `conjunction-unpacker` — [module in `claim-surface` · 0 deps] — Seed (+ Hy4 `quantifier-lens`)
- **Essence:** unpack nested `∧` into canonical top-level clauses (156 vs 232 counting-rule fix) without token overcounting.
- **Why module not crate:** both agents and Stage-2 agree the clause count belongs in `claim-surface`; generic CNF already exists (`logic-form`).
- **Labels:** [measured] golden (156/232/272).

### 7. `verdict-aggregate` — [module in `verdict-log` · 0 deps] — Seed (+ Hy4 `audit-tournament`)
- **Essence:** deterministic combine of cross-checker verdicts, no majority vote (any reject ⇒ Rejected; pending/no-verdict ⇒ Incomplete).
- **Why module:** `verdict-log` already ships this aggregation rule; `ci-verdict` is a near neighbor; Seed's round-3/4 itself recommends folding it.
- **Labels:** [design]; [measured] 8-check anchor.

### 8. `audit-trail-append` — [later · 0 deps] — Seed
- **Essence:** append-only, hash-chained log that panics on out-of-order append and refuses truncate.
- **Why later:** `append-only` + `eventsdb` already cover the data structure; the monotonic-hash-chain audit slice is thin and overlaps `verdict-log`'s timeline. Build only if a real external consumer appears.
- **Labels:** [design]; [unverified] gap size (Seed overstated the gap — see §5).

### 9. `generator-blind-audit` — [prototype / build last · 0 deps] — Seed
- **Essence:** strip author identity, names, ordering, comments and metadata from a formal artifact so an auditor receives only anonymous declarations.
- **Why last:** the single most original *protocol* idea, but zero demand evidence and zero demonstrated mechanism (blinding formal proofs is hard: names/imports are structural). Prototype on the 29 `Results.*` theorems first.
- **Overlap:** data-PII anonymizers (`pii`, `cloudproof_anonymization`) are unrelated → greenfield.
- **Cheapest falsification:** blind 5 correct + 5 corrupted theorems; if 3 mathematicians cannot beat 80% discrimination, blinding is effective (Seed's own test).
- **Labels:** [speculation] demand; [design] protocol.

### 10. `review-sharding` — [later · 0 deps] — Hy4
- **Essence:** shard *attention*, not bytes: dependency-aware review cards (443 strict-closure Prop-valued units) with ambiguity hotspots and escalation.
- **Why later:** plausible but speculative; must stay clearly distinct from `lean-export-shard` (data) and `claim-surface` (units).
- **Labels:** [design]; [measured] workload figures; [speculation] demand.

### 11. `synthetic-math-fixtures` — [prototype fixture pack · 0 deps] — Hy4
- **Essence:** deterministic generator of adversarial formal-spec corpora with known traps (vacuity, short-name collisions, `sorry`-in-comment, hidden `True`).
- **Why pack not crate:** overlaps `cargo-mutants`/`proptest`/`formal-conformance`; publish only after it finds a bug the static fixtures miss.
- **Labels:** [design]; [measured/proved] trap sources.

### 12. `benchmark-claim-linter` — [module in `coverage-unit` · 0 deps] — Hy4
- **Essence:** lint numeric claims for missing denominator/date/digest/label (e.g. "18,164,373 lines" [unverified] vs "15,364,656, CI [...]" [measured]).
- **Why module:** small; overlaps docs linters; fold into `coverage-unit`'s `lint_claim`.

### 13. `proof-budget` — [module in `input-closure`/`cold-artifact-query` · 0 deps] — Hy4
- **Essence:** resource-contract type (lines/bytes/decls/arena/seconds) + capacity estimate, no runtime enforcement.
- **Why module:** `onebudgetspec-core` is a near neighbor; the con-ron capacity model already lives in `lean-export-index`.

### 14. `numeric-claim-ancestry` — [experiment only] — Hy4
- **Essence:** DAG tracing a number from raw count → script → table → README → article, with label/uncertainty propagation.
- **Why experiment:** high concept value, uncertain API; run the 20-number encode test before deciding.

**Explicit culls (both agents, cross-checked against §1.5 and §2.2):** `eisenstein-ternary` (existing `eisenstein` crate), `gln-finite-field` (branding + exact-int-linalg), `pythagorean-quantize`, `holonomy-consistency-check` + `local-global-glue` + `exact-rational-timeline` + `roundtrip-invariant` (culled seed analogies), `proof-compression-dict` (zstd-framed), `witness-envelope`/`checker-id`/`decline-cert`/`observation-ledger` (culled generic attestation), `claim-drift` (grep/NLP), `name-statement-distance`/`counterexample-request`/LLM-judge (culled).

---

## 4. Required sections

### (a) Top 5 "crazy but defensible" bounded experiments (local data only)

1. **Blinded-theorem audit** (Seed) — 10 random `Results.*` theorems, 5 correct + 5 subtly corrupted; strip names/order/comments; 3 mathematicians. ≥80% discrimination ⇒ blinding effective; <50% ⇒ current unblinded reviews are worthless. Cheapest falsification of `generator-blind-audit`.
2. **Density-extrapolation** (Seed + Hy4 `positional-density`) — train on 1/4/8 MiB prefixes, predict total decl count; accept if within 5% of the measured 2,314,919-total family. Validates the `lean-export-index` capacity model and kills any global-average assumption.
3. **Evidence-feasibility question battery** (Hy4) — encode 10–20 real Stage-2 questions into `View/Need/Plan`; kill `cold-artifact-query` if 15+ need bespoke per-tool exceptions.
4. **Numeric-claim lineage encode** (Hy4) — push 20 Stage-2 numbers through a 5-type `numeric-claim-ancestry` API; kill if >half require free prose/bespoke fields.
5. **Review-sharding card plan vs sorted list** (Hy4) — generate 10 synthetic reviewer card plans from 443/789/4,530 figures; kill if a sorted list + Markdown template gives equivalent coverage and ambiguity handling.

(Seed's 4th experiment, partial-certificate trust survey, is worth a 1-hour questionnaire but is not computational. Seed's holonomy-graph consistency test is **not recommended** — it is the culled cocycle/holonomy analogy.)

### (b) Ideas explicitly rejected and why (consolidated)

- **Any semantic-fidelity / LLM judge / counterexample-judge** (`name-statement-distance`, `counterexample-request`, broad `claim-evidence-map`): humans won't trust a heuristic/LLM to judge what a theorem *means*; culled by Stage-2.
- **Any Langlands/`*gln*`-branded math crate** (`gln-finite-field`): `geometric-langlands` owns the brand; culled.
- **Generic attestation/provenance envelopes** (`witness-envelope`, `checker-id`, `decline-cert`, `model-artifact-provenance`, `observation-ledger`): overlap in-toto/DSSE/Sigstore/SLSA + culled list; schema bikeshedding.
- **Another Lean parser / AST / statement-digest / name-resolver** (`definition-footprint`, `spec-change-impact`, `name-shadow-risk`, `quantifier-lens`, `trust-boundary-spec`): modules of `claim-surface`/`lean-trust-scan`/`olean-export`/`lean-lex`.
- **Another event log / horizon / queue** (`audit-horizon`, `negative-result-log`, `replication-queue`): `verdict-log` timeline + event-sourcing covers them.
- **Seed-bank exact-math residue as crates** (`eisenstein-ternary`, `holonomy-consistency-check`, `local-global-glue`, `exact-rational-timeline`, `roundtrip-invariant`, `pythagorean-quantize`, `phase-lock-snap`): culled analogies; one internal spike at most, no branding.
- **Full export streaming pass / actual sharding implementation**: program rule; mechanics-only.
- **`claim-drift`**: deterministic stance-timeline is a grep/script; real stance detection is NLP/LLM territory.

### (c) Verification gaps to close before building

1. **Names re-check at publish time** — all 65 free today, but first-come-first-served; also watch near-name squatting on the single-word roots (`verdict`, `coverage`, `audit`, `receipt`, `fixture`, `budget`, `shard`).
2. **Source-inspect nearest crates** before building anything that touches them: `eisenstein`/`balanced-ternary` (kills `eisenstein-ternary`), `append-only`/`eventsdb` (`audit-trail-append`), `docs-proof`/`aver-cert` (`partial-verdict-cert`), `logic-form` (`conjunction-unpacker`), `onebudgetspec-core` (`proof-budget`), `ci-verdict` (`verdict-aggregate`). License + API-surface check, not just name check.
3. **Upstream re-check:** has `oxilean-export`/`olean-export` gained lazy mode (kills `lean-export-index` differentiation and `cold-artifact-query` modules)? Has `formal-conformance` added fixture generation (kills `synthetic-math-fixtures`)?
4. **Demand:** there is **zero external-consumer evidence** for any second-wave crate; `review-sharding`, `airgap-replay`, `generator-blind-audit` have no signal at all. Gate them on a real non-gln user before publishing.
5. **Protocol documentation:** confirm the no-execution judging protocol is written down (not Stage-2 inference) before encoding `Forbidden::{ExecuteArtifactCode, BuildArtifact}`.
6. **Golden-number re-confirmation (Stage-3 corrections):** `SorryInInstance` 3 → **87 (broad) / 3 (non-trailing)**; `maxSynthPendingDepth` 309 → **311**. Any second-wave crate depending on "516 sorry / 3 in instances" must adopt these corrected counts.

### (d) Which 2–3 ideas should enter Stage 3 after the current five

1. **`no-exec-assert`** — the only hard, unowned trust boundary; unblocks credible audit tooling; 0 deps, validatable on `Challenge.lean` today.
2. **`cold-artifact-query`** — the flagship conceptual layer; 0 deps, validatable on existing prefix/meta facts in 1–2 days.
3. **`coverage-unit`** — tiny precision primitive that decouples `verdict-log`/`lean-export-index` reports (or demotes cleanly to a `verdict-log` module).

`partial-verdict-cert` is the 4th, but enter it as a **`verdict-log` schema extension** (reuses coverage + digest), not a standalone crate. `conjunction-unpacker` and `verdict-aggregate` fold into `claim-surface`/`verdict-log` respectively.

### (e) Discrepancies vs Stage-2 evidence — what contradicts or overclaims

**Seed-2.0-pro (looser; several fabrications/overclaims):**
1. **Fabricated numbers.** "12 counting rules across 7 checkers" and "coverage differs by up to 42%" (round 1–3 `coverage-normalizer`) appear **nowhere** in Stage-2. Internally inconsistent: "7 conflicting verdicts" (round 1) vs "8 gln audit verdicts" (round 3); Stage-2's audit page is **8 checks**.
2. **False culled-list claim.** Round-1's "zero overlap with the culled list" is wrong: `eisenstein-ternary`, `gln-finite-field`, `pythagorean-quantize`, `holonomy-consistency-check` all hit Stage-2 §3 culls (and `eisenstein` already exists as a crate).
3. **`eisenstein-ternary` labeled [proved]** — Stage-2 establishes no such "proven Zω→F₃→balanced-ternary correspondence"; that is [speculation] at best, and it duplicates the existing `eisenstein` crate.
4. **`gln-finite-field` violates the no-`*gln*`-branding rule** (Stage-2 §3: geometric-langlands owns the brand).
5. **Unsupported performance claims:** "first 100k lines run 12× slower" (`artifact-warmup-profile`) and "predict total within 5% from 1% prefix" (`positional-density-estimator` [measured]) are not in Stage-2 evidence.
6. **Overclaiming names:** `proof_of_no_execution()` / "no tool that will never execute code exists" — a static scanner *guarantees by construction*, it does not *prove*; and "all existing log libraries allow truncation/rewrite" is **contradicted** by `append-only`/`eventsdb`.
7. **Speculation stated as fact:** round-4 blind-spot #1 "every existing Lean parser was written by proof authors / no independent auditable parser exists" — [speculation], unverified.

**Hy4 (tight; no numeric errors found):**
1. Correctly reproduced every Stage-2 golden it touched: 2,306 Prop-valued / 156 clauses / 232 ∧ / 272 atoms / 647 collisions / 516 sorry / 443–789 closure / 4,530 ambiguity / 69.0% coverage / 5/8 pass / 18,164,373 [unverified] vs 15,364,656 CI [measured] / 1,598,150÷2,314,919.
2. Self-flagged its culled-list overlaps (rounds 2 + 4) and correctly distinguished [measured]/[unverified]/[unverified third-party].
3. Minor: garbled tokens in round-4 output (`forjun`, `教授`, `èce`, `null`, `IVATE`, `butups`) are generation glitches, not factual errors.

**Shared (both agents, now stale after Stage 3):** both cite "516 sorry, 3 inside instances" — the Stage-2 golden. Stage-3 `lean-trust-scan` has since corrected this to **87 broad / 3 non-trailing** (and `maxSynthPendingDepth` 309→311). Not an agent error, but any downstream crate must adopt the Stage-3 corrections.

---

## 5. Final recommendation (short)

Second wave = **`no-exec-assert` + `cold-artifact-query` + `coverage-unit`** as new crates; **`conjunction-unpacker`→`claim-surface`**, **`verdict-aggregate`→`verdict-log`**, **`partial-verdict-cert`→`verdict-log` schema** as modules; **`synthetic-math-fixtures`** as a fixture pack behind a bug-finding gate. Everything else is culled, folded, or a bounded experiment. The dominant risk is **bloat by abstraction** — keep the wave 0-dep, library-first, unbranded, and kill anything a static script or a first-wave module already does.
