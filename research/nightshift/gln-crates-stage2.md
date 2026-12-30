# gln-crates Stage 2 merge — ranked first crates to build (2026-12-29)

Wide-tree copy of `.research-cache/gln-crates/docs/STAGE2-MERGED.md`. Sources: `docs/PRO-SYNTHESIS.md` (366 lines) + `docs/M4-SYNTHESIS.md` (1,146 lines), both independent Stage-2 syntheses after FLASH/M3 Stage-1 studies. Labels and details in the full docs.

---

# STAGE2-MERGED.md — merged Stage-2 synthesis and first crates to build (gln-crates)

Prepared by orchestrator (deepseek-flash): 2026-12-29 ~20:35 UTC.

Sources (both independent; neither read the other's doc while writing):
- `docs/PRO-SYNTHESIS.md` — deepseek-pro; 366 lines / 33.4 KB; 4 passes; evidence in `pro-scratch/`.
- `docs/M4-SYNTHESIS.md` — MiniMax-M4; 1,146 lines / 107.8 KB; 4 passes; evidence in `m4-scratch/`.

Both read `BRIEF.md`, `QUEUE.md`, `STAGE1-MERGED.md`, `FLASH-STUDY.md`, `M3-STUDY.md`, `SEEDS-SUPERINSTANCE.md`, and both Stage-1 scratch dirs. Labels follow the program convention: [proved] / [measured] / [design] / [inferred] / [unverified] / [speculation].

---

## 0. Executive summary

1. **The Stage-1 centrepiece (a new Rust Lean-export reader/index/split/axioms stack) is superseded by upstream crates.** Both Stage-2 workers independently source-inspected the ecosystem:
   - `oxilean-export` 0.1.7 already is a lean4export NDJSON reader **and writer** (header/pin checks, streaming read, record store, store compare, error taxonomy, fuzz target); it is **not** constant-memory (interns everything: 13.2 GiB peak for a 5.17 GB export ⇒ ~250 GB extrapolated to gln's 99.7 GB).
   - `olean-export` 0.11.0 (sdiehl, 7,649 dl, updated 2026-12-20) already ships cone export, statement cones (`--trust`), `axioms` (`--why`), `digest`, `deps`, `unused`, per-module `join`/`keys`/`accepted`, `inspect`, and statement-aware `compare` (reads NDJSON or BLean). BUT it operates on `.olean` files, i.e. it needs a successful build and running the author's code.
   - Pro credited olean-export with the NDJSON reader/writer; M4 pinned the NDJSON reader/writer to oxilean-export (and olean-export's compare also reads NDJSON). Both agree on the action: **do not build a new export reader; consume/contribute** and do not duplicate axioms/digest/deps/compare.
2. **The defensible seam is the auditor's position (M4, adopted).** Sutherland's judging protocol forbids executing the artifact's code / building `.olean` on the judging machine. The independent auditor has only: export + challenge source + comparator.json + audit logs. Everything in the right-hand column below is unserved; everything else is already owned upstream:

| | may execute code | may NOT execute code (judging machine) |
|---|---|---|
| source only | Lake, Lean linters, `lean-audit` | **`claim-surface`, `lean-trust-scan`** |
| export only | OxiLean, con-ron, nanoda, paranoid, `susz`/`gruszka` | **`lean-export-index`, `lean-export-shard`, `verdict-log`** |
| `.olean` (implies a build) | `olean-export` (cones, axioms, digest, deps, compare) | impossible by construction |

3. **Both agree the flagship is the claim-surface fidelity layer** (Pro: `statement-catalog`; M4: `claim-surface`) — the only unowned candidate, validatable entirely offline on data already in hand, aimed at the article's/audit's actual open question ("do the statements mean what their names suggest"). Merged name: **`claim-surface`** (broader, non-Lean-specific, avoids "fidelity" overclaim; `statement-catalog` becomes the merged concept's fallback/alias note).
4. **Merged minimal kit = 5 crates + 1 internal helper, all 0–1 deps:** `claim-surface`, `lean-trust-scan`, `verdict-log`, `lean-export-index`, `lean-export-shard`; internal `lean-lex` (shared Lean-aware lexer). `challenge-manifest` is deferred/culled from the first wave (M4 showed the export's first line self-pins exporter/format/Lean commit and oxilean has pins; Pro had it build-early). `lake-graph` is later for both. All math-data crates are later, demand-gated, unbranded.
5. **First crates to build are ranked in §5**: (1) `claim-surface`, (2) `lean-trust-scan`, (3) `verdict-log` — all three 0-dep, offline-validatable now; then (4) `lean-export-index`, (5) `lean-export-shard` — bounded-prefix experiments only (10 MiB of export data already fetched by M4; no 12.2 GB download).
6. **New measured facts from Stage 2 that change designs:** 2,306 Prop-valued declarations (not 1,751 — M3's number was a single-line grep artifact); 29 headline theorems = 156 top-level clauses (not 232; both Stage-1 studies counted every `∧`), 272 distinct dotted atoms; strict closure 724 decls / 443 Prop-valued; 647 short-name collisions, 0 FQN duplicates; `GrandRiemann` ×5, `Words` ×3, `Ramanujan` ×2; 516 `sorry` (3 inside instances); exactly one environment-mutating `elab "new_file"` cluster (643 uses) in Challenge.lean; 0 axiom/native_decide/implemented_by/extern/unsafe/run_cmd hazards; export is a single zstd frame (prefixes cheap via HTTP Range, random access impossible); density is positional (65.1 lines/decl in first 1 MiB, 92.5 in first 8 MiB, vs 740.7 global avg) ⇒ no global-average capacity model; format is 3.1.0 and `lean4export` is deprecated into Lean core v4.35.0; format 3.2 exists; upstream issues #58/#59 mean export ids/binder names are unstable ⇒ digests must normalize them away.
7. **Market position merged:** small, real, recurring genre (hundreds–low thousands of users; at least two AI-generated Lean artifacts with exports; five Rust families; existing `formal-conformance` suite) — scientific reproducibility first, "huge append-only artifact / multi-tool assurance" as the larger second market. Schema-first for `verdict-log`; Rust-library-first for `lean-export-index`/`shard`; CLI+library for `claim-surface`/`lean-trust-scan`. Both agree on no Langlands branding and no proof-truth claims.

---

## 1. Adjudication results (merged; both workers + M4's deeper rechecks)

| Item | Merged result | Labels |
|---|---|---|
| Repo identity / pins | 129,496 files in 15 dirs / 1,235,831,223 B + Challenge.lean = 129,497 / 1,237,758,691 B; Challenge.lean 37,779 lines sha256 `7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d`; comparator.json 227,659 B sha256 `ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e`; repo ~370 MB; export zst 12,186,304,173 B / 99,741,333,546 B uncompressed (12.2 GB / 99.7 GB); audit page unchanged at recheck (15:31 UTC, 5/8 pass, 1 running, 2 no-verdict, nothing rejected) | [proved]/[measured] |
| Comparator name classes | 3,858 = 29 `Results.*` + 3,337 `_proof_N` + 76 `.inst`-only + 416 hand-named (mutually exclusive). 899 of `_proof_N` also contain `.inst` (975 `.inst` total; 521 non-`_proof_N`). M3's arithmetic double-counted. | [proved, both] |
| Declaration counts | Top-level: 4,431 = 3,322 `def` + 373 `abbrev` + 686 `structure` + 6 `inductive` + 44 `class`; + 327 `theorem` + 9 `lemma` (Pro). Named declaration records 5,076 (5,095 keyword-counted; difference = 19 anonymous `instance`s). **Prop-valued declarations: 2,306** = 1,811 `def` + 13 `abbrev` + 464 `structure` + 18 `class` (M4); M3's 1,751 ≈ Pro's 1,755 single-line `def…:Prop` grep subset. | [proved, M4/Pro] |
| `sorry` / hazards | 516 `sorry` occurrences (= build log's 516 warnings), 513 `:= sorry` lines (3 delta = `by sorry`/`exact sorry`), 3 inside `instance` decls. Challenge.lean: **0** `axiom`, `native_decide`, `implemented_by`, `@[extern]`, `unsafe`, `run_cmd`, `#guard_msgs`, `#print axioms`, `add_decl_doc`, `sorryAx`; 643 `new_file` uses; exactly one environment-mutating `elab "new_file"` cluster (modifyEnv/setMainModule + resets auxLemmasExt, Match.matcherExt, sparseCasesOnCacheExt); 1 macro + 1 elab. Results/Main.lean (294 lines, 105 imports) + Results/All.lean clean. | [measured/proved, M4] |
| Duplicate/short names | `def GrandRiemann` ×5 (lines 22,006 / 23,636 / 32,217 / 32,941 / 32,998); `def Words` ×3 (22,785 / 32,011 / 35,192); `Ramanujan` ×2; local `RiemannHypothesis` collides with Mathlib's `_root_.RiemannHypothesis`; **647 short names declared >1 time; 0 fully-qualified duplicates** (Lean build rejects FQN duplicates) | [proved, M4/Pro] |
| Headline statements | 29 `Results.*`; 5 `type_of%` aliases (`ramanujan`, `riemannForMotives`, `automorphyOfMotives`, `grandRiemann`, `eigenvalueOneQuarter`); **232 total `∧` occurrences (any depth)**; **156 top-level clauses** (min 1, max 20); 272 distinct dotted atoms in union (292 summed); both Stage-1 studies' counts = total `∧` + 1 (49% overcount as "reviewable clauses"). | [proved, M4] |
| Claim-surface closure | Strict closure of 29 theorems: **724 declarations, 443 Prop-valued**; loose (follow ambiguous links): 1,681 decls / 789 Prop-valued; ambiguity 4,530 tokens; strict closure = 14.3% of 5,076 decls / 19.2% of 2,306 Prop decls. Approximate resolver; both strict/loose exposed. | [measured, approximate] |
| `lakefile.toml` | 1,273 lines; 53 `[[lean_lib]]` = **30 `s<N>_L<M>`** (roots+globs; 141 roots; L0 = whole top-level dirs, L1/L2 = nested subtrees; 1–45 roots/block) + **15 `s<N>_one`** (globs only, single-module) + **8 `Top*`** (globs only, **one deep module each**, NOT aggregators; defaultTargets = exactly the 8 Top*; no `Top.lean`; Top=`AbcConjecture…BandFibers.Fiber`, Top2/3=`GaussianModel…PlacesAndLift`/`…TermEstimates`, Top4=`AbcConjecture…GeometricGrid`, Top5=`Results.Main`, Top6=`Results.Definitions`, Top7=`Results.Beyond`, Top8=`Results.All`); one `[[require]]` mathlib; 9 packages in manifest; weakLeanArgs `-j4` global, `--tstack=400000` on 9 blocks. 21 distinct leanOptions sets [unverified]. | [proved, M4] |
| Export format & provenance | Format **3.1.0** (confirmed from lean4export spec AND decoded from export's first line: `{"meta":{"exporter":{"name":"lean4export","version":"3.1.0"},"format":{"version":"3.1.0"},"lean":{"githash":"5045d0056413266e57c625dcd7c365b10e377c52","version":"4.34.1"}}}`). `leanprover/lean4export` deprecated, merged into Lean core as of v4.35.0; format 3.2 exists (`susz`); upstream issues #58/#59: binder names/ids unstable ⇒ normalize before digest. | [proved/measured] |
| Mathlib rev ↔ tag | `d13f23b723b8a846827a245b89c10fc7d3f11612` = tag `v4.34.1` = lake-manifest rev. | [proved, both] |
| Permitted axioms | `["propext","Quot.sound","Classical.choice"]` in comparator.json order; also the first three `axiom` records in export prefix. | [proved, both] |
| Export structure / prefix metrics | Single zstd frame (no skippable frames; a 5 GB-offset Range fails); HTTP Range/Accept-Ranges supported ⇒ prefix experiments cheap, random sampling impossible; solution declarations come last in topological order. 1 MiB prefix → 7,733,248 B ndjson / 148,137 lines / **2,275 decls** (1,143 thm / 953 def / 171 inductive / 4 quot / 3 axiom / 1 opaque); 8 MiB → 62,914,560 B / 1,191,740 lines / **12,877 decls** (8,646 / 3,755 / 465 / 4 / 3 / 4); density **65.1 lines/decl (1 MiB), 92.5 (8 MiB)** vs 740.7 global avg (positional!). | [measured/proved, M4] |
| Line count | 18,164,373 stays audit-reported [unverified]. M4 estimator from complete size census + 151 exact line counts: 15,364,656; bootstrap 95% CI [14,867,972 – 18,662,663] (audit at top of CI); bytes/line 70.46 vs audit-implied 68.15. Neither claims audit wrong; P6 (~2,000 files) optional. | [measured]/[unverified] |
| Audit capacity failure | con-ron: accepted 1,071,000,000 lines / 61.3 GB / 1,598,150 of 2,314,919 decls (69.0%), declined at 1,285,000,000 lines with `declined: arena: expr constructor at capacity`; version skew: `declined: in-process model of Hironaka.PrincCert: reflexive member` (v4.36.0 bundles); page says splitting "has not been done". OxiLean third-party claim: 5.17 GB export / 204,583 decls verified in 35m38s, peak 13.2 GiB, 8 heavy decls counted `unsupported` under default fuel budget [unverified third-party]. | [measured/proved] |
| Upstream/competitor snapshot | `oxilean-export` 0.1.7 / 210 dl (NDJSON reader+writer, header check, streaming, compare, error taxonomy); `oxilean-verify` 0.1.7 / 70 dl (streaming checker + compare + pins; per-declaration 3-bucket Verdict; no shard/index/coverage); `olean-export` 0.11.0 / 7,649 dl + `olean-core` 0.11.0 / 16 dl (`.olean` reader, NDJSON/BLean emit, cone export, statement cones, axioms --why, digest, deps, unused, compare; needs .olean build); `formal-conformance` 0.1.1 / 44 dl (lean4export/SMT-LIB2 expected-verdict fixtures); `susz` 0.8.1 / 2,131 dl (format 3.1/3.2); `gruszka` 0.4.3 / 396 dl; `lean-audit` 0.8.0 / 171 dl (binary not library, regex-based); `entail-spec` 0.1.0 / 25 dl + `entail-kernel` 29 dl (different IR: spec/SAT-BV; repo 404); `geometric-langlands` 0.2.2 / 1,512 dl (owns brand); `zstd-framed` 323,653 dl; `lean-agentic` 113k dl. | [measured] |
| Semantic gap | Comparator checks statement identity only; challenge defines its own 2,306 Prop-valued predicates; headline theorems are conjunctions over them; sampled `def Ramanujan`/`def GrandRiemann` are substantive (not vacuous), so gap = fidelity/completeness/independence, not emptiness; 0 vacuity findings (`: Prop := True`, `True ∧`). | [proved/inferred, both] |

---

## 2. Disagreement ledger and merged rulings

| Issue | Pro position | M4 position | Merged ruling |
|---|---|---|---|
| Export side: build vs contribute | `olean-export` also has ndjson.rs 3.1/3.2 reader/writer ⇒ contribute to olean-export; cull lean-export / index / split / axioms as new crates. | `oxilean-export` is the NDJSON reader/writer; `olean-export` ships audit primitives (cones/axioms/digest/deps/compare) but requires `.olean` build ⇒ unusable under no-execution judging protocol; keep export-only index/shard as build-first. | **Adopt M4's auditor's-position seam.** Do not build a reader; keep `lean-export-index` + `lean-export-shard` for export-only auditing; contribute upstream where useful, but don't count contributions as kit crates. Verify exact upstream boundary in Stage 3 before contributing. |
| `challenge-manifest` | Build early (canonical pin bundle; needs proof-verdict). | Cull on evidence: export meta self-pins exporter/format/Lean githash; oxilean has `EnvironmentPins`/`InputMeta`; bundle duplicates data. | **Defer/cull from first wave.** Not in top 5. If challenge/comparator sha pinning gap is later demanded (export meta does not pin those two files), fold as a module into claim-surface or verdict-log rather than a standalone crate. |
| Flagship name | `statement-catalog` (merges statement-catalog + prop-fidelity) | `claim-surface` (with fidelity module) | **`claim-surface`** — reusable object is the claim surface; avoids fidelity overclaim; generalizes past Lean. `statement-catalog` retained as historical/alias note. |
| Source scanner name | `lean-hygiene` (trust-scan overclaims) | `lean-trust-scan` (hygiene undersells environment-mutation hazard) | **`lean-trust-scan`** with explicit docs: heuristic triage, "sorry-free ≠ sound"; must detect environment mutation (`new_file` elab cluster). |
| Verdict crate name/scope | `proof-verdict` (names tri-state outcome; schema-first) | `verdict-log` (avoids overclaim/collision with OxiLean per-declaration Verdict; cross-checker run report; schema `verdict-log/run/v1`) | **`verdict-log`**, cross-checker scope, five-cause taxonomy + coverage + schema-first; not per-declaration verdicts, not a proof-truth claim. |
| Clause counts | Accepted Stage-1 counts (words=21, section_conjecture_theorem=62, …) | Recount: those = total `∧`+1; real top-level clauses = 156 (min1 max20), 232 `∧`, 272 atoms | **Adopt M4's 156 top-level clauses / 232 ∧ / 272 union atoms as golden**; claim-surface must define "top-level clause" and report both metrics. |
| Prop-def count | 1,755 single-line `def…:Prop` ≈ M3's 1,751 | 2,306 Prop-valued decls (all forms); 1,751 is grep artifact | **Claim-surface reports 2,306 Prop-valued declarations** and exposes single-line def subset (1,755) as diagnostic; review units with trust set = ~443 strict closure. |
| `lean-export-index`/`shard` fate | Contribute to olean-export (deps/index; cone export) + proof-verdict shard bookkeeping | Build first (K3/K4) for export-only, no-build auditor path; mechanics validatable on prefix now | **Build, but rank 4–5 after the three source/verdict crates.** Shard feasibility explicitly blocked on unknown shared-base size (single frame, solution declarations last). |
| Def/clause counting overlap | Both counts valid under different rules | Same, plus reconciliation | Counting-rule table embedded in claim-surface docs/tests. |
| Market framing | Agrees with M3's pushback; triage into 3 audiences; schema-first for record crates, Rust for parser crates; math research-shaped | Similar, plus recurring-genre evidence (2 artifacts, 5 families, formal-conformance suite); schema-first verdict, library-first index/shard, CLI+library scanners | **Merged position above (§0.7)**; no mass-market claim; general "huge append-only artifact / assurance report" is second larger market. |
| Math-data crates | Later, unbranded, research-shaped; ramanujan-graph only plausible non-math user | Later, demand-gated (7 incl. axiom-footprint); prune any crate justified only by formal math | **All later; no math crate in first wave.** |
| `lake-graph` | Later (smallest audience) but in kit list | Later (demand-gated) | **Later**, not first wave. Premise now resolved (53 libs; Top* semantics; no Top.lean). |

---

## 3. Merged master catalog dispositions

### Build first (ranked in §5)
`claim-surface` · `lean-trust-scan` · `verdict-log` · `lean-export-index` · `lean-export-shard`; internal shared `lean-lex` (not published).

### Later / demand-gated (not first wave)
`lake-graph` (1 dep toml; static lakefile/manifest/toolchain graph + layers/schedule; 53 libs = 30 `s<N>_L<M>` + 15 `s<N>_one` + 8 `Top*`; 141 roots; option-set diff); `axiom-footprint` (1 dep index; export-only axiom closure; olean-export `axioms` covers .olean side); math suite — `l-factor` (folds satake-params), `hecke`, `sato-tate`, `p-curvature`, `ramanujan-graph`, `local-fields` (big-int dep breaks 0–2 budget; maybe module). None Langlands-branded.

### Contribute / upstream (do not build as crates)
- NDJSON reader/writer, streaming, header checks → `oxilean-export`; conformance fixtures → `formal-conformance`; adapters to OxiLean `FileReport` → `verdict-log`; export-side cone/axioms/digest/deps vocabulary → reuse `olean-export` (and `oxilean-verify` compare/pins); fixtures/benchmarks from gln prefix data.
- `challenge-manifest` → deferred/culled; provenance handled by export meta + oxilean pins; optional pin-check module only if demanded.

### Culled / do not build
- Export reader/writer (`lean-export`, `lean-export-stream`); export split/shard as `.olean` cone tool (olean-export owns); `lean-axioms`/`axiom-closure` as export-side crate (olean-export); `statement-digest` standalone (olean-export digest + claim-surface module); `lean-dataset`/`near-dup-theorem` (olean-export Python/Arrow); another Lean kernel (default/paranoid, nanoda, con-leche, con-ron, oxilean-kernel, logicaffeine, etc.); a Rust `lake comparator` (Lean ships it; OxiLean/olean-export compare); rival conformance suite.
- Generic infrastructure: in-toto/DSSE/JSON canonicalization, claim-ledger (name taken), CDC/Merkle/chunk stores, seekable zstd (zstd-framed), streaming JSON (struson etc.), p-adic (padic/adic), number fields (feanor-math/algebraeon/algebraics), cyclotomic (cyclotomic), Eisenstein (SuperInstance `eisenstein`), exact integer linalg (SuperInstance `exact-int-linalg`, symplex), `ndjson`/`json-stream`/`merkle-tree` names.
- Overclaiming/branding: any `*langlands*`/`*gln*` name (geometric-langlands owns brand), `gaussian-model` (misleading), `period-rings`, `etale-cohomology`, zilber-pink/abc crates, LLM "semantic adequacy judge" / proof-of-RH crates, proof-carrying agent loops as crates, manifest duplication.
- Seed-bank analogies (S1 dual solver, S3 mirror twins, S4 isomorphism engines, S5.1 spectral lift, S5.3–S5.7 holonomy/phase-lock/adelic/conservation, PythagoreanQuantizer) — no construction/benchmark; not crates. Credible seed residue = S2/S6/R4/R5/R11 realized by the kit (proof-carrying audit receipts become `verdict-log` coverage reports + `claim-surface` review units + `lean-trust-scan` pre-scan; no Langlands/SI overclaiming).

### Naming map (Stage-1/2 names → merged final)
`statement-catalog` + `prop-fidelity` → **`claim-surface`** (fidelity module); `lean-hygiene` → **`lean-trust-scan`**; `proof-verdict` → **`verdict-log`**; `lean-export-split` → **`lean-export-shard`**; `lean-export-stream`/`lean-export` → consume `oxilean-export`; `lean-axioms`/`axiom-closure` → later `axiom-footprint` or olean-export; `lake-graph`/`lake-layers` → `lake-graph` (later); `challenge-manifest` → deferred/culled.

---

## 4. What each first-wave crate is (short contract)

- **`claim-surface`** (0 deps): source parser/extractor for a Lean challenge file's claim surface — theorems → top-level clauses → Prop-valued definitions, with spans, digests (normalized against whitespace/binder-renaming/export ids), short-name collision detection, closure with ambiguity counts, review units under an explicit trust set, diff, JSONL export. Explicitly **not** a fidelity verdict.
- **`lean-trust-scan`** (0 deps): Lean-aware lexer-level scanner for trust/build hazards (`sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `@[extern]`, `unsafe`, `macro`/`elab`/`run_cmd`, `set_option maxSynthPendingDepth`, env mutation, etc.), suppressions, baseline diff, CI JSON; docs say heuristic, "sorry-free ≠ sound".
- **`verdict-log`** (0 deps): tool-neutral JSON/JSONL schema (`verdict-log/run/v1`) + tiny reference implementation + adapters for cross-checker verification runs: per-check run record, **five-cause non-verdict taxonomy** (`Capacity`, `VersionSkew`, `UnsupportedConstruct`, `ResourceLimit`, `BrokenInput`) + `NotRun`/`OperatorAbort`, coverage (checked/total + unit), aggregation rule (any reject ⇒ Rejected; else any pending/no-verdict ⇒ Incomplete; else Passed), timeline, adapters.
- **`lean-export-index`** (0–1 deps): constant-memory on-disk index over a lean4export NDJSON stream (or prefix) — name → offset/kind, dependency edges, per-window positional stats, throughput, checker-capacity model (arena cap prediction), validated `meta` header, version-gated failure on unknown major; index file compact; random access by name.
- **`lean-export-shard`** (1 dep: index): dependency-closed shard planning under a decl/line/byte budget, shard writer, shard validator (forward references, duplicate indices), prefix-validity info, manifest with explicit composition caveat + coverage facts; deterministic; mechanics validatable on prefix, feasibility blocked on shared-base size.
- **`lean-lex`** (internal): shared 0-dep Lean-aware scanner/lexer used by both source crates; not published.

---

## 5. FIRST CRATES TO BUILD — RANKED

Ranking rule (merged): (real recurring pain × unowned/defensible gap × standalone reuse × validatable-now evidence) ÷ dependency cost; ties to 0-dep and to crates that unblock others. Items 1–3 are offline-validatable today; 4–5 need only a bounded ~10 MiB prefix experiment.

### 1. `claim-surface` — flagship — 0 deps [build now]
- **Why #1:** both syntheses independently pick this as the flagship/unique unowned gap; directly addresses the audit's open semantic question; fully testable on `Challenge.lean` + `comparator.json` already in scratch; generalizes to any claim-bearing spec/corpus.
- **Golden acceptance numbers (all [proved/measured] by M4; cross-checked by Pro):**
  - 5,076 named declaration records (5,095 keyword-counted; 19 anonymous instances difference)
  - **2,306 Prop-valued declarations** = 1,811 `def` + 13 `abbrev` + 464 `structure` + 18 `class` (single-line `def…:Prop` subset ≈ 1,755)
  - 29 `Results.*` theorems; **156 top-level clauses** (min 1, max 20); 232 total `∧` occurrences; **272 distinct dotted atoms** (292 summed); 5 `type_of%` aliases
  - **647 short names declared >1 time**; 0 FQN collisions; `GrandRiemann` ×5, `Words` ×3, `Ramanujan` ×2, `RiemannHypothesis` collides with Mathlib's root
  - 516 `sorry` sites (3 inside `instance` decls); 643 `new_file` uses; 0 vacuity findings (`: Prop := True` / `True ∧`)
  - strict closure 724 decls / 443 Prop-valued; loose closure 1,681 / 789; ambiguity count 4,530 tokens exposed
  - review units under trusted Mathlib/Lean core ≈ 443 Prop (vs 2,306 without)
- **Acceptance tests:** reproduce all goldens; digests stable under whitespace changes and binder renaming, never derived from export ids; JSONL round-trip; `diff` on a one-line edit; collision list matches lines (22,006 / 23,636 / 32,217 / 32,941 / 32,998 etc.); explicit non-goal "no verdict on fidelity"; trust-set input changes review-unit count as above.
- **Risks:** lexical parser fragility (`where`, `let`, attributes, `open … in`, multi-line defs, `type_of% @…` aliases); closure resolver over-linking (expose strict/loose + ambiguity); digest must eventually be checked against `lake comparator`/olean-export `digest` semantics (unvalidated); never claim semantic adequacy.
- **Stage-3 prototype P1** (M4) / Pro #2. **First worker: spawn now.**

### 2. `lean-trust-scan` — 0 deps [build now]
- **Why #2:** 1-day-to-value; zero deps; source-only (no build); catches the hazard class both Stage-1 studies missed (environment-mutating `elab "new_file"`); complements olean-export/oxilean (they require build/execution).
- **Acceptance numbers:** scan Challenge.lean (1.9 MB) in <1 s; **516 `sorry` findings with 3 classified `SorryInInstance`**; **0** findings for `axiom`/`native_decide`/`implemented_by`/`@[extern]`/`unsafe`/`run_cmd`/`#guard_msgs`/`#print axioms`/`add_decl_doc`/`sorryAx` in Challenge.lean + Results/Main.lean + Results/All.lean; **exactly one `EnvMutation` cluster** (the `elab "new_file"` machinery) reported with **643 use sites** and the three reset extensions named (`auxLemmasExt`, `Match.matcherExt`, `sparseCasesOnCacheExt`); `Results/Main.lean` (294 lines, 105 imports) and `Results/All.lean` clean; synthetic fixture (sorry/native_decide etc. inside comments/strings/identifiers) → **zero** findings; suppression comments + baseline-diff work; output includes "heuristic / sorry-free ≠ sound".
- **Risks:** false positives need a Lean-aware lexer (not regex); report-only for legitimate macro/elab; must state it is not a trust proof.
- **Stage-3 P2** (M4) / Pro #1. **Spawn now.**

### 3. `verdict-log` — 0 deps [build now]
- **Why #3:** tiny, schema-first, tool-neutral; both agree the tri-state/coverage insight is the most reusable norm; five-cause taxonomy goes beyond both Stage-1 enums; cross-checker gap unowned by per-checker tools.
- **Acceptance numbers:** encode the real 8-check table → **5 pass / 1 running / 2 no-verdict / 0 rejected**, outcome `Incomplete`; two no-verdicts carry `cause: Capacity` and coverage **1,598,150 / 2,314,919 declarations = 69.0%**; aggregation rule passes 12 cases incl. `declined ≠ rejected`, "any reject dominates", pending/not-run semantics, BrokenInput orthogonal to Reject; schema round-trips and is stable under key reorder; adapters parse an OxiLean-style FileReport/Summary fixture; `verdict-log/run/v1` documented; prepare expected-verdict fixtures for `formal-conformance`.
- **Risks:** schema bikeshedding; must not become an attestation envelope or imply pass ⇒ truth; adapters depend on other tools' formats.
- **Stage-3 P3** (M4) / Pro #3. **Spawn now.**

### 4. `lean-export-index` — 0–1 deps (optional zstd) [build next, bounded prefix]
- **Why #4:** export-only, no-build auditor path is unserved (M4); olean-export needs `.olean` build; oxilean-export interns everything (not constant-memory) so huge-export indexing/capacity remains open. Ranked below the three source crates because it needs the prefix experiment and is adjacent to active upstream tools.
- **Acceptance numbers:** parse 1 MiB prefix → 7,733,248 B / 148,137 lines / **2,275 decls** (1,143 thm, 953 def, 171 inductive, 4 quot, 3 axiom, 1 opaque); 8 MiB → 62,914,560 B / 1,191,740 lines / **12,877 decls** (8,646 / 3,755 / 465 / 4 / 3 / 4); decode `meta` (exporter lean4export 3.1.0, format 3.1.0, lean 4.34.1 githash `5045d005…`), fail loud on unknown major; resolve name-index chain and verify first 3 axiom records = `propext`, `Quot.sound`, `Classical.choice`; **RSS < 64 MB** while indexing 8 MiB prefix; index file ≤ 5% of uncompressed prefix; positional stats per window (~65.1, ~92.5 lines/decl); throughput MB/s recorded; capacity model reproduces con-ron's 69% boundary given arena cap.
- **Risks/blocked:** format churn (3.1→3.2, now Lean core v4.35+); offsets are uncompressed-stream offsets; full-export size/throughput and solution declarations cannot be validated without full stream (user decision); oxilean-export may gain lazy mode; keep reader external/consume oxilean-export where possible.
- **Stage-3 P4** (M4). If a lane is free, spawn now too.

### 5. `lean-export-shard` — 1 dep (`lean-export-index`) [build after index]
- **Why #5:** con-ron's 69% capacity failure is documented and the audit page says splitting hasn't been done; but feasibility depends on unknown shared-base size, so it is below index. Mechanics can be validated on prefix/synthetic data.
- **Acceptance:** `plan` emits ≥2 dependency-closed shards under a synthetic budget; reports duplication factor and unplaceable names; `validate` rejects forward-reference and duplicate-index broken shards, accepts emitted shards; `prefix_info` reproduces prefix validity; manifest carries verbatim composition caveat + coverage figures; deterministic output.
- **Blocked honesty:** whether splitting can actually help con-ron depends on the shared-base size, which cannot be measured from prefixes (single zstd frame; solution declarations last). README must state mechanics-validated, feasibility unknown; fallback deliverable = capacity report + checker-side ask.
- **Stage-3 P5** (M4) — after P4.

### Deferred (not in first wave)
- **`lake-graph`** (1 dep toml): both Stage-2 workers place it later (smallest audience); premise now resolved (53 libs = 30 `s<N>_L<M>` + 15 `s<N>_one` + 8 `Top*` single deep default targets; 141 roots; no `Top.lean`).
- **`challenge-manifest`**: deferred/culled (M4 evidence); optional pin-check module later only if demanded.
- **`axiom-footprint`** (1 dep index): later; olean-export `axioms` covers `.olean` side.
- **Math-data suite**: `l-factor`, `hecke`, `sato-tate`, `p-curvature`, `ramanujan-graph`, `local-fields` — later, demand-gated, unbranded; only `ramanujan-graph` has a plausible non-math user.
- **Upstream contributions (not crates):** fixtures to `formal-conformance`; adapters to OxiLean; reader fixes to `oxilean-export`; reuse `olean-export`'s cone/axioms/digest/deps vocabulary; contribute capacity model to upstream/forum.

---

## 6. Merged Stage-3 execution plan

```text
Wave A (offline; 0 deps; spawn now):
  claim-surface  ->  lean-trust-scan  ->  verdict-log   (parallel workers; shared lean-lex)
        |
        v
Wave B (bounded prefix ~10 MiB already in m4-scratch/):
  lean-export-index  ->  lean-export-shard  (mechanics; feasibility blocked)
        |
        v
Wave C (later/demand-gated):
  lake-graph · axiom-footprint · math-data suite · upstream fixtures/adapters
```

Each Wave-A prototype must be a zero-external-dependency crate (no_std+alloc optional; forbid unsafe), with tests reproducing golden numbers on `flash-scratch/Challenge.lean` / `comparator.json` and `m4-scratch` golden JSON, a CLI + library API, docs stating limits/non-goals, evidence labels, and RESULTS. Do not edit Stage-1/Stage-2 docs, scratch, repo, or other crates. No clone of gln; no push; avoid rm -f.

---

## 7. Open questions / risks (merged)

- **Full streaming pass over the 12.2 GB export** (zero-storage pipe) would settle base/solution split, solution axiom footprint, full index size/throughput, con-ron split feasibility — requires user authorization (brief forbids downloading export; a pipe is still 12.2 GB transfer). Not done.
- **Line count** 18,164,373 [unverified] vs M4 15.36M CI [14.87M, 18.66M]; optional P6 ~2,000-file sample.
- **`oxilean-export` lazy mode?** If yes, index differentiator narrows to indexing + capacity + random access.
- **Format 3.2 / Lean core merge** (lean4export deprecated into core v4.35.0; susz advertises 3.2): version-gate and fail loud; verify 3.1 compatibility before building.
- **`enable_nanoda: false`** semantics still undocumented (challenge-manifest deferred anyway).
- **Trust-set default policy** for claim-surface changes review workload 5× (443 vs 2,306) — policy choice, not API.
- **`statement-digest` agreement with `lake comparator`/olean-export digest** unvalidated; highest-risk acceptance criterion for claim-surface digest claims.
- **Schema adoption by OxiLean** unknown; adapters provide fallback.
- **Risk table:** format churn (High for index/shard), competitor ships missing piece (Medium), shard feasibility nil (Medium; manifest says so), overclaiming fidelity/proof/Langlands (High if happens; docs state limits, no branded names), small market (Medium; schema-first + cross-domain vocabulary), measurement noise (Low-Medium; strict/loose + labels).

---

## 8. Evidence map

- Stage-1: `docs/FLASH-STUDY.md`, `docs/M3-STUDY.md`, `docs/STAGE1-MERGED.md`; scratch `flash-scratch/`, `m3-scratch/`.
- Stage-2: `docs/PRO-SYNTHESIS.md` (evidence `pro-scratch/evidence-log.md` + 7 scripts); `docs/M4-SYNTHESIS.md` (evidence `m4-scratch/pass1-*.json`, `pass1_local2.py`, `pass2_local.py`, `lines_experiment.py`, `lines/line_estimate.json`, `export-head-1MiB.zst`/`export-head.ndjson`, `export-head-8MiB.zst`/`export-head-8MiB.ndjson`, `sutherland-recheck.txt`, `competitors/`).
- Tracked wide copies: `research/nightshift/gln-crates-seeds.md` (seeds), `research/nightshift/gln-crates-stage2.md` (this file).
- Program: `BRIEF.md`, `QUEUE.md`.

