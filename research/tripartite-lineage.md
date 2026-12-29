# Tripartite Lineage — The Rust/TS Code Canon, Two Consensus Implementations, and the Absence of Weights

**Research date:** 2026-12-28
**Primary sources cloned:** `SuperInstance/tripartite-rs` (HEAD @ `195d232`, 2026-04-15), `SuperInstance/tripartite-rs-archive` (HEAD @ `bf9cb3d`, 2026-09-29), `SuperInstance/Tripartite1` (HEAD @ `900ddde`, 2026-04-14), `SuperInstance/Equipment-Consensus-Engine` (HEAD @ `ffe2eb7`, 2026-08-12), `SuperInstance/Equipment-Consensus-Engine-PHP` (HEAD @ `1efd1bd`, 2026-05-04), `SuperInstance/Equipment-Consensus-Engine-Ruby`, `SuperInstance/baton-system` (HEAD @ `5bb18f7`, 2026-06-16), `SuperInstance/tripartite-room` (HEAD @ `7de736f`, 2026-07-12), `SuperInstance/trinity-marine-station`, `SuperInstance/engine-ensign`, `SuperInstance/synesis` (via `gh api`).
**Secondary:** `SuperInstance/SuperInstance-papers` (vendored `Equipment-Consensus-Engine`, `research/ecosystem_simulations/`), `crates.io` API.

**Clones live in:** `research/_src/{tripartite-rs,tripartite-rs-archive,Tripartite1,Equipment-Consensus-Engine,Equipment-Consensus-Engine-PHP,ece-ruby,baton-system,tripartite-room,trinity-marine-station,engine-ensign}`

**Method:** `git clone` + `git log` + `git hash-object` blob comparison + `gh api` for cross-repo blob SHAs and repo metadata + ripgrep. All paths below are relative to the named clone.

**Notation:** `[inference]` marks reasoning not directly asserted in source. `[unverified]` marks something I could not confirm.

**Scope note (as instructed):** the *prose* role canon in `sunset-ecosystem`, `synesis-agents` and `tripartite-agent` is established in `research/sunset-ecosystem.md` and is **not** re-derived here. What follows is the **code** lineage.

---

## 0. Executive summary

| Question | Answer |
|---|---|
| What canon does the *code* implement? | **Pathos = user/intent, Logos = code/logic, Ethos = truth/safety/hardware.** This is the *same* inversion as the prose canon in `sunset-ecosystem.md` — the code does **not** diverge from the prose estate. **Every** working repo in this lineage uses this ordering. |
| Do the two consensus implementations contradict? | **No — they are the same algorithm.** The standalone crate's `src/consensus.rs` and the monorepo's `crates/synesis-core/src/consensus/mod.rs` have **byte-identical `src/` files** and differ only in *genericity* (standalone is generic over `P: Agent, L: Agent, E: Agent`; monorepo binds concrete `PathosAgent/LogosAgent/EthosAgent`) plus privacy integration. **Same weights (0.25/0.45/0.30), same threshold (0.85), same 3 rounds, same Ethos-veto rule.** The prior scout's "second, different implementation" is a *genericisation*, not a contradiction. |
| Is any repo in this lineage a genuine three-mind *model* (weights, training, inference)? | **No.** Zero real model calls. Pathos is a keyword heuristic, Logos returns a literal placeholder string, Ethos compares against hard-coded constants. **There is no loss function, no training loop, no learned parameter anywhere in this lineage.** |

The single most important structural finding: **the monorepo and the archive are the *same* code, and the monorepo *is* the `synesis` repo.** See §2.

---

## 1. The role canon in code, per repo

### 1.1 `tripartite-rs` / `synesis` / `Tripartite1` — Pathos=user, Logos=code, Ethos=safety+hardware

This is the canonical statement in the code's own module documentation, `crates/synesis-core/src/agents/mod.rs:8-46` (verbatim):

> `//! ### Pathos - Intent Agent`
> `//! **Role**: Understand what the user truly wants`
> …
> `//! ### Logos - Logic Agent`
> `//! **Role**: Synthesize solutions using reasoning and knowledge`
> …
> `//! ### Ethos - Truth Agent`
> `//! **Role**: Verify responses are safe, accurate, and feasible`
> `//! Ethos ensures quality and safety by:`
> `//! - Checking for dangerous patterns (veto scenarios)`
> `//! - Validating hardware constraints`
> `//! - Fact-checking claims when possible`
> `//! - Verifying code quality (error handling, best practices)`
> `//! - Checking thermal limits for intensive operations`

Same file, the *runtime* role strings and the concrete impls:

- `crates/synesis-core/src/agents/pathos.rs:508-514` — `fn name() -> "Pathos"`, `fn role() -> "Intent extraction and emotional intelligence"`
- `crates/synesis-core/src/agents/logos.rs:464-470` — `fn name() -> "Logos"`, `fn role() -> "Logical reasoning and knowledge synthesis"`
- `crates/synesis-core/src/agents/ethos.rs:651-657` — `fn name() -> "Ethos"`, `fn role() -> "Verification, safety, and truth assessment"`

**Decision rights — the ordering is a downstream veto, and Ethos holds it.** The pipeline is fixed and sequential, `crates/synesis-core/src/consensus/mod.rs:290-340`:

> `// Run Pathos to get intent framing` … `// Run Logos to get solution` … `// Run Ethos to verify`

and `crates/synesis-core/src/agents/mod.rs:78-98` draws it:

> `//! User Query` → `Pathos` (`Extracts intent, profiles user, sets verification scope`) → `Logos` (`Retrieves context, synthesizes solution`) → `Ethos` (`Verifies safety, accuracy, feasibility`) → `Consensus`

Ethos is the **only** agent with a veto, and it is the **last** to run — a *downstream* veto, not an upstream gate. `crates/synesis-core/src/consensus/mod.rs:452-463`:

> `// Check for Ethos veto`
> `if let Some(verdict) = ethos.metadata.get("verdict") {`
> `    if let Ok(v) = serde_json::from_value::<Verdict>(verdict.clone()) {`
> `        if v == Verdict::Veto {`
> `            warn!("Ethos vetoed the response");`

Pathos and Logos explicitly **do not vote**, `crates/synesis-core/src/agents/pathos.rs:565` (`vote: None, // Pathos doesn't vote in consensus`) and `crates/synesis-core/src/agents/logos.rs:545` (`vote: None, // Logos doesn't vote in consensus`). Only Ethos votes, `crates/synesis-core/src/agents/ethos.rs:669-673`.

**Hardware ownership:** Ethos, but *only as a downstream check with hard-coded constants*, not as a mind. See §4.3.

**User ownership:** Pathos, and it is genuinely the only place user intent is parsed — `crates/synesis-core/src/agents/pathos.rs:138-146` builds a `Persona { expertise_level, communication_style, known_preferences }` and `:598-600` emits `VERIFICATION NEEDED: Facts: {} | Hardware: {} | Safety: {}`, i.e. **Pathos tells Ethos what to check**.

**Application/code ownership:** Logos, via RAG + synthesis (`crates/synesis-core/src/agents/logos.rs:480-495`).

### 1.2 `tripartite-rs-archive` — **no canon at all**

The standalone crate is *agent-agnostic*. `src/agent.rs:48-63` defines a bare trait with no Pathos/Logos/Ethos in it, and `src/consensus.rs:42-51` keeps the field names but documents them as *examples*:

> `/// Weight for the first agent (e.g., Pathos - Intent)`
> `pub pathos: f32,`
> `/// Weight for the second agent (e.g., Logos - Logic)`
> `pub logos: f32,`
> `/// Weight for the third agent (e.g., Ethos - Truth)`
> `pub ethos: f32,`

The README shows `Agent1`/`Agent2`/`Agent3`, and `src/lib.rs:3` says only *"A generic multi-agent consensus system for Rust."* **This repo contributes no canon — it contributes the consensus *mechanism* that the other repos then instantiate with the Pathos/Logos/Ethos canon.**

### 1.3 `Equipment-Consensus-Engine` — the classical rhetorical canon

Pathos = emotion/intent, Logos = logic/reason, Ethos = ethics/credibility. Verified in the code, `src/WeightCalculator.ts:4-5`:

> ` * Calculates appropriate weights for Pathos, Logos, and Ethos perspectives`
> ` * based on the domain of the deliberation.`

The *decision rights* here are notably different from the Rust lineage: there is **no veto and no ordering**. `src/ConsensusEngine.ts:239-271` runs all three perspectives each round *in parallel*, then `src/ConsensusEngine.ts:556-565` decides consensus by unanimity-of-confidence, not by a privileged mind:

> `// All opinions must meet confidence threshold`
> `const allConfident = opinions.every(op => op.confidence >= this.config.confidenceThreshold);`
> `// Opinions should be aligned (simplified check)`
> `const verdicts = opinions.map(op => op.verdict.toLowerCase());`
> `const isAligned = this.areVerdictsAligned(verdicts);`

Weights are **domain-dependent**, not fixed (§3.4). Ethos has the *highest* weight only in the `sensitive` domain (`0.45`, `src/WeightCalculator.ts:126-130`).

### 1.4 `tripartite-room` — **no triad vocabulary, but the one repo whose canon matches ours**

This repo is 1,837 lines of a single markdown file, `TRIPARTITE-ROOM-ARCHITECTURE.md`, with **zero** occurrences of "Pathos", "Logos" or "Ethos". It is titled *"Three Innate Agents Per PLATO Room"* (`:3`) and its three agents are, verbatim:

- `### 3. Agent 1: Ground Truth — The Physicist` (`:115`) — **owns hardware.** `:123` *"Hardware Discovery and Profiling"*, `:201` temporal estimation models, `:297` the folding-order algorithm.
- `### 4. Agent 2: Constraint Satisfaction — The Engineer` (`:473`) — **owns code/application.** `:517` GPU/CPU dispatch with fallback chain, `:595` *"Eisenstein Arithmetic — Exact by Construction"*.
- `### 5. Agent 3: Communication — The Diplomat` (`:677`) — **owns the user.** `:685` *"CFP — Constraint Flow Protocol"*.

**This is the hardware→application→user ordering our design uses, with the triad mnemonics simply absent.** It is the closest canon in the estate to ours — and it is *prose*, with no code.

### 1.5 `engine-ensign` — a *fourth*, orthogonal canon

`README.md:87-91`:

> | Faculty | Layer | Role |
> |---|---|---|
> | **Pathos** | Presentation | How the dashboard *feels*. Colors, sounds, urgency. |
> | **Logos** | Firmware | How the driver *works*. Math, calibration, timing. |
> | **Ethos** | Business | *Whether* to act. Trust, escalation, judgment. |

Here **Ethos is neither hardware nor user** — it is *business/priority judgment* (`tripartite/ethos.md:1` *"Ethos — The Business Manager"*; `:3` *"Ethos is the faculty that decides what matters"*). Logos is code, Pathos is user/presentation. **Logos=code and Pathos=user survive; Ethos diverges completely.** Note this repo's Pathos/Logos/Ethos are three `*.md` files under `tripartite/` — **prose, not code.**

### 1.6 `baton-system` — no canon at all

`PROTOCOL.md` names agents *Oracle2*, *Forgemaster*, *Oracle1* (`:23-27`), not Pathos/Logos/Ethos. There is no triad.

### 1.7 `trinity-marine-station` — a *different* trinity, and it does have a model

`backend/trinityCore.js:4-8` — three layers, not three minds:

> ` *   JEPA world model  (subconscious)     backend/jepaWorldModel.js`
> ` *   Ring buffer       (sensory memory)  backend/ringBuffer.js`
> ` *   LLM narrator      (conscious voice) backend/llmNarrator.js`

No Pathos/Logos/Ethos anywhere. This is a *world-model + memory + narrator* stack, and its "world model" is a **literal identity matrix** (`backend/jepaWorldModel.js:40-47`, `:73-76`) with a **no-op update** (`:68-70`):

> `  update(/* x, predicted, observed, error */) {`
> `    /* no-op — placeholder for future online learning */`
> `  }`

### 1.8 Where repos disagree — explicit statement

| Repo | Pathos | Logos | Ethos | Ordering / rights |
|---|---|---|---|---|
| `tripartite-rs`/`synesis`/`Tripartite1` | user/intent | code/logic | truth/safety/**hardware-check** | Pathos→Logos→Ethos; **Ethos downstream veto** |
| `tripartite-rs-archive` | *(none)* | *(none)* | *(none)* | none — generic |
| `Equipment-Consensus-Engine` (TS/PHP/Ruby) | emotion/intent | logic/reason | ethics/credibility | **parallel, no veto**; domain-weighted |
| `tripartite-room` | **hardware** (Ground Truth) | **code** (Constraint Sat.) | **user** (Communication) | prose only |
| `engine-ensign` | presentation/user | firmware/code | **business judgment** | prose only |

**Disagreements, stated plainly:**

1. **Rust lineage vs `Equipment-Consensus-Engine`: Ethos means "hardware/safety" in one and "ethics" in the other.** The Rust lineage's Ethos is *not* ethical reasoning — it is a safety-pattern scanner plus a hard-coded VRAM check. The TS engine's Ethos is a rhetorical perspective with an adjustable weight. **These are not the same mind.**
2. **Rust lineage vs `tripartite-room`: the ordering is inverted.** This is the only repo whose axis assignment matches ours (Pathos=hardware, Logos=application, Ethos=user) — and it uses **no triad mnemonics at all**, so it does not actually contradict the Rust canon; it simply is not in the canon conversation.
3. **Rust lineage vs `engine-ensign`: Ethos is reassigned entirely.**
4. **`tripartite-room` vs `engine-ensign`: both diverge from the Rust canon but in *opposite* directions** — `tripartite-room` moves hardware to Pathos; `engine-ensign` moves hardware into Logos (firmware) and gives Ethos to business.

**Which is newer / which is actually wired up:**

- **Newest Rust canon:** `synesis` (created 2026-09-22, pushed 2026-12-26) — see §2.
- **Oldest Rust canon:** `Tripartite1` (created 2026-01-02, pushed 2026-04-14).
- **Actually wired up:** the Rust canon is the only one with executable code at all. But §4 shows **none of it is actually wired to a model**. The *only* repo in this lineage with real, running inference is `trinity-marine-station` (real LLM backends in `backend/llmBackends.js`, real tests) — and it does **not** use the triad.

---

## 2. `tripartite-rs` structure, the archive relationship, and the `synesis` dependency

### 2.1 The monorepo is a monorepo *with a nested standalone crate*

`research/_src/tripartite-rs` HEAD tree contains both:

- `crates/synesis-{core,cli,privacy,models,knowledge,cloud}/` — the six-crate workspace (`Cargo.toml:1-13`)
- `tripartite-rs/` — a **nested, self-contained crate** with its own `Cargo.toml`, `src/`, `benches/`, `examples/`, `.github/`, and 15 markdown docs

The nested crate is a *workspace member*? **No.** `Cargo.toml:15-17` excludes only `privox`, and `tripartite-rs/` is **not** in the `members` list — so the nested crate is **not built by the workspace at all**. It is dead weight in the tree.

Its origin is explicit, commit `9869d19` (2026-01-08), *"Round 2 complete: Extract tripartite-rs consensus engine"*:

> `- 2,691 lines of core Rust code`
> `- 34/34 tests passing (100%)`
> `- 5 working examples`
> `- Complete CI/CD (3 workflows)`
> `- Zero dependencies on synesis-*`

### 2.2 The archive is a **byte-identical copy** of the nested crate

Verified by blob comparison. For each of the five source files, `git show 195d232:tripartite-rs/src/<f>` vs `research/_src/tripartite-rs-archive/src/<f>`:

```
IDENTICAL agent.rs
IDENTICAL consensus.rs
IDENTICAL error.rs
IDENTICAL lib.rs
IDENTICAL manifest.rs
```

(`cmp` on extracted bytes; the cross-repo comparison in §2.4 uses `git hash-object` against `gh api` blob SHAs — same method.)

The **only** differences are two dependency-version bumps in `Cargo.toml`:

```
< thiserror = "1"      (nested, monorepo)
> thiserror = "2"      (archive)
< criterion = { version = "0.5", ... }
> criterion = { version = "0.8", ... }
```

### 2.3 Which is newer — and the direction is the *opposite* of the prior scout's reading

| | `tripartite-rs` (monorepo) | `tripartite-rs-archive` |
|---|---|---|
| Repo created | 2026-01-09T04:12:57Z | **2026-09-22T06:31:58Z** |
| Last push | 2026-04-15T03:25:50Z | **2026-09-29T23:14:44Z** |
| Initial commit msg | `02e023b` *"Initial commit: SuperInstance AI v0.1.0 - Phase 1 Complete"* (2026-01-02) | `45d1fca` *"Initial slice-of-life snapshot from SuperInstance archive (tripartite-rs)"* (2026-09-21) |

**The archive is newer.** It is a **2026-09-21 snapshot of the standalone crate**, taken out of *"SuperInstance archive"*, and then patched in September 2026 (`bad6921`, `87044ec`, `bf9cb3d`) for `thiserror` 1→2, `criterion` 0.5→0.8 and CI repair.

**So the direction of copying is: the monorepo's nested crate (2026-01-08) → the standalone `tripartite-rs-archive` repo (2026-09-21).** The monorepo's nested copy is the **older** artifact and has been **frozen since January 2026** — it still says `thiserror = "1"` and `criterion = "0.5"`, both of which were bumped in the archive.

**[inference]** The phrase *"from SuperInstance archive"* in `45d1fca` implies a third, larger internal "archive" repository that held the standalone crate between January and September 2026. That archive is not in the org's public repo list and I did not locate it. `[unverified]`

**The crate was never published.** `https://crates.io/api/v1/crates/tripartite-rs` returns `{"errors":[{"detail":"crate \`tripartite-rs\` does not exist"}]}`, despite the README badge `img.shields.io/crates/v/tripartite-rs`.

### 2.4 `tripartite-rs` and `synesis` **share code — and `synesis` is the newer home of it**

This is the decisive structural finding. `tripartite-rs`'s workspace `Cargo.toml:19-24` already points at the other repo:

> `[workspace.package]`
> `version = "0.1.0"`
> `edition = "2021"`
> `license = "MIT OR Apache-2.0"`
> `repository = "https://github.com/superinstance/synesis"`
> `authors = ["SuperInstance AI <dev@superinstance.ai>"]`

I compared the **blob SHAs** of the five triad-relevant files in `tripartite-rs`'s working tree against `gh api repos/SuperInstance/synesis/contents/crates/synesis-core/src/<f>`:

```
agents/mod.rs:    c9ba6f7bd7f0b3949f0d10a1ef68b144995246fc   == synesis
agents/ethos.rs:  ad908f812aaa17b59d2111e0c6076ed3215eeda6   == synesis
agents/logos.rs:  7b380a9f8ffeabc66adcdcfb79d6418adc93a596   == synesis
agents/pathos.rs: 0f48a6753dce4c6f8308fa8a15310225b12bf789   == synesis
consensus/mod.rs: dcabc112600f2762010b1635b2aaf32df72e6154   == synesis
```

**All five are byte-identical.** `synesis` is not a fork or a descendant with modifications — it is a **2026-09-22 snapshot of the same monorepo workspace**, taken under a new name (*"Initial slice-of-life snapshot: synesis workspace (6 subcrates)", `59d7bc6`*). `synesis`'s tree is `.github` + `crates` only — **it does *not* contain the nested `tripartite-rs/` crate**, so the standalone-crate lineage was dropped when the workspace was re-homed.

**Dependency direction:** `synesis` does **not** depend on `tripartite-rs` in Cargo, and neither depends on the other. They are **two snapshots of one codebase at two dates**, with the *naming* dependency running `tripartite-rs` → `synesis` (the former's own `Cargo.toml` already names `synesis` as its repository). `synesis` is **newer** (created 2026-09-22, pushed 2026-12-26 via branch `fix/ci-token-permissions`, commit `40fdb95d`).

**So the "Rust tripartite lineage" is really a two-repo monorepo with three names:** `Tripartite1` (2026-01, `privox` era) → `tripartite-rs` (2026-01, still `privox`) → `synesis` (2026-09, current). The `Tripartite1` → `tripartite-rs` delta is *two lines* — the `privox` crate was renamed `synesis-privacy`:

```
35c35
< //! use synesis_privacy::{Redactor, TokenVault};
---
> //! use privox::{Redactor, TokenVault};
93c93
< use synesis_privacy::{RedactionStats as PrivacyRedactionStats, Redactor};
---
> use privox::{RedactionStats as PrivacyRedactionStats, Redactor};
```

(`diff` of `Tripartite1/crates/synesis-core/src/consensus/mod.rs` vs `tripartite-rs/crates/synesis-core/src/consensus/mod.rs` — the *only* differences. All five agent blobs are byte-identical between `Tripartite1` and `tripartite-rs` too.)

---

## 3. The consensus math

### 3.1 The standalone crate (`tripartite-rs-archive`)

`src/consensus.rs:27-35`:

> `impl Default for ConsensusConfig {`
> `    fn default() -> Self {`
> `        Self {`
> `            threshold: 0.85,`
> `            max_rounds: 3,`
> `            weights: AgentWeights::default(),`
> `        }`

`src/consensus.rs:53-61`:

> `impl Default for AgentWeights {`
> `    fn default() -> Self {`
> `        Self {`
> `            pathos: 0.25,`
> `            logos: 0.45,`
> `            ethos: 0.30,`
> `        }`

`src/consensus.rs:253-257`:

> `    pub fn calculate_aggregate(&self, pathos: f32, logos: f32, ethos: f32) -> f32 {`
> `        let weights = &self.config.weights;`
> `        (pathos * weights.pathos) + (logos * weights.logos) + (ethos * weights.ethos)`
> `    }`

Agreement rule, `src/consensus.rs:273-325`:

> `    // Check for third agent veto`
> `    if let Some(verdict) = ethos.metadata.get("verdict") { … if v == Verdict::Veto { … return ConsensusResult::Vetoed { reason: ethos.content.clone(), round, }; } }`
> `    let aggregate = self.calculate_aggregate(pathos.confidence, logos.confidence, ethos.confidence);`
> `    if aggregate >= self.config.threshold { ConsensusResult::Reached { … } }`
> `    else if round >= self.config.max_rounds { ConsensusResult::NotReached { … } }`
> `    else { ConsensusResult::NeedsRevision { … feedback: self.generate_feedback(pathos, logos, ethos), } }`

Note the veto is read from a **JSON metadata key**, `ethos.metadata["verdict"]` — the generic crate has no idea what an "Ethos" is; it just looks for a serialised `Verdict::Veto` in the third agent's metadata.

### 3.2 The monorepo (`tripartite-rs` / `synesis`)

`crates/synesis-core/src/consensus/mod.rs:108-134` — **identical constants**:

> `impl Default for ConsensusConfig {`
> `    fn default() -> Self {`
> `        Self { threshold: 0.85, max_rounds: 3, weights: AgentWeights::default(), }`
> `}`
> `impl Default for AgentWeights {`
> `    fn default() -> Self { Self { pathos: 0.25, logos: 0.45, ethos: 0.30, } }`

`crates/synesis-core/src/consensus/mod.rs:431-436` — **identical aggregate**:

> `    pub fn calculate_aggregate(&self, pathos: f32, logos: f32, ethos: f32) -> f32 {`
> `        let weights = &self.config.weights;`
> `        (pathos * weights.pathos) + (logos * weights.logos) + (ethos * weights.ethos)`
> `    }`

`crates/synesis-core/src/consensus/mod.rs:452-503` — **identical veto and threshold logic** (see §1.1 for the veto quote).

### 3.3 Verdict: **they do not contradict**

| Property | Standalone `tripartite-rs-archive` | Monorepo `tripartite-rs`/`synesis` | Same? |
|---|---|---|---|
| Weights (Pathos/Logos/Ethos) | 0.25 / 0.45 / 0.30 | 0.25 / 0.45 / 0.30 | **identical** |
| Aggregate formula | Σ conf × weight | Σ conf × weight | **identical** |
| Threshold | 0.85 | 0.85 | **identical** |
| Max rounds | 3 | 3 | **identical** |
| Veto rule | `metadata["verdict"] == Verdict::Veto`, checked first | same, same place | **identical** |
| Feedback rule | lowest-confidence agent's reasoning | same | **identical** |
| Agent typing | generic `P: Agent, L: Agent, E: Agent` | concrete `PathosAgent/LogosAgent/EthosAgent` | **differs** |
| Privacy integration | none | `privox::Redactor` (prompt redaction; **re-inflation is a TODO**) | **differs** |

**The two are one algorithm at two levels of abstraction.** The monorepo version is the standalone version *specialised to three concrete agents and welded to the privacy crate*. The `diff` between the two files is **documentation, type parameters, and the redaction plumbing** — not arithmetic.

**Correcting the prior scout.** The claim that the standalone crate holds *"a second, different implementation"* is **wrong on the math** and **right only on the type system**. There is exactly **one** consensus algorithm in the Rust lineage.

### 3.4 The TypeScript engine's math is genuinely different — and it *does* contradict

`Equipment-Consensus-Engine` uses **domain-conditional weights**, not fixed ones. `src/WeightCalculator.ts:78-308` defines ten profiles:

| Domain | Pathos | Logos | Ethos | Line |
|---|---|---|---|---|
| factual | 0.15 | 0.60 | 0.25 | `:79-83` |
| emotional | 0.50 | 0.20 | 0.30 | `:102-106` |
| sensitive | 0.30 | 0.25 | **0.45** | `:125-129` |
| creative | 0.40 | 0.30 | 0.30 | `:148-152` |
| balanced | 0.333 | 0.334 | 0.333 | `:171-175` |
| technical | **0.10** | **0.70** | 0.20 | `:179-183` |
| social | 0.40 | 0.25 | 0.35 | `:202-206` |
| business | 0.25 | 0.45 | 0.30 | `:225-229` |
| maritime | 0.20 | 0.55 | 0.25 | `:248-252` |
| personal | 0.45 | 0.30 | 0.25 | `:285-289` |

Adjustment rules are applied by **keyword matching**, then renormalised, `src/WeightCalculator.ts:491-518`:

> `    for (const rule of sortedRules) {`
> `      if (this.matchesCondition(content, rule.condition)) {`
> `        switch (rule.perspective) { case 'pathos': pathosWeight += rule.adjustment; break; … }`
> `    }`
> `    // Normalize to sum to 1`
> `    const total = pathosWeight + logosWeight + ethosWeight;`

and the rule matcher is literally substring counting, `src/WeightCalculator.ts:629-638`:

> `    // Simple keyword matching - could be enhanced with NLP`
> `    const keywords = lowerCondition.match(/\b[a-z]+\b/g) ?? [];`
> `    const matchingKeywords = keywords.filter(kw => lowerContent.includes(kw));`
> `    return matchingKeywords.length >= Math.ceil(keywords.length * 0.3);`

Domain detection is a keyword score with a fallback, `src/WeightCalculator.ts:602-610`:

> `    scores.sort((a, b) => b.score - a.score);`
> `    // If no strong signal, return balanced`
> `    if (scores[0]!.score < 3) { return 'balanced'; }`

Consensus threshold `src/ConsensusEngine.ts:203`: `confidenceThreshold: config.confidenceThreshold ?? 0.7`. Conflict-resolution confidence floor `src/ConflictResolution.ts:127`: `minConfidence: 0.6`.

**Conflict resolution** is a **strategy table**, `src/ConflictResolution.ts:216-242`:

> `    const strategyMap: Record<ConflictType, ResolutionStrategy[]> = {`
> `      fundamental_disagreement: ['compromise', 'reframing', 'escalation'],`
> `      uncertainty: ['deliberation_extension', 'suspension'],`
> `      partial_disagreement: ['weighted_voting', 'conditional_approval'],`
> `      weight_imbalance: ['perspective_dominance', 'reframing'],`
> `      cross_perspective_tension: ['compromise', 'deliberation_extension'],`
> `      context_inconsistency: ['reframing', 'deliberation_extension'],`
> `    };`
> `    … if (conflict.severity === 'critical' && this.config.allowEscalation) { return 'escalation'; }`

The one strategy with actual arithmetic is `applyWeightedVoting`, `src/ConflictResolution.ts:301-345`:

> `    const positiveIndicators = ['yes', 'agree', 'support', 'affirm', 'positive', 'true'];`
> `    const negativeIndicators = ['no', 'disagree', 'oppose', 'reject', 'negative', 'false'];`
> `    for (const opinion of opinions) {`
> `      const verdict = opinion.verdict.toLowerCase();`
> `      const isPositive = positiveIndicators.some(p => verdict.includes(p));`
> `      const isNegative = negativeIndicators.some(n => verdict.includes(n));`
> `      if (isPositive) { positiveScore += opinion.weight * opinion.confidence; }`
> `      else if (isNegative) { negativeScore += opinion.weight * opinion.confidence; }`
> `    }`
> `    const confidence = totalScore > 0 ? Math.abs(positiveScore - negativeScore) / totalScore : 0.5;`

**Every other strategy returns `resolved: false`** — `applyDeliberationExtension` (`:356-368`), `applyReframing` (`:381-392`), `applyEscalation` (`:403-417`) all return `resolved: false, confidence: 0` with a prose `conditions` array. **The conflict-resolution machinery is mostly a text generator.**

**The PHP port is *not* a faithful port.** `Equipment-Consensus-Engine-PHP/src/ConflictResolution.php:41-48` inverts the strategy priority — it tries weighted voting **first**, before severity:

> `    // Try to find consensus through weighted voting first`
> `    $weightedScore = $this->calculateWeightedScore($opinions);`
> `    if ($weightedScore !== null && $weightedScore > 0.7) {`
> `        return ResolutionStrategy::WEIGHTED_VOTING;`
> `    }`

against the TS original's `selectStrategy`, which maps *by conflict type* and only then checks severity. The PHP port also uses a **0.7** weighted-score gate that has no counterpart in the TS. **The two ports disagree on strategy selection.** The Ruby port (`ece-ruby/lib/equipment/consensus_engine/conflict_resolution.rb:97-119`) *does* reproduce the TS strategy map — so PHP is the outlier.

**Is the TypeScript engine executed anywhere?** [inference] **Effectively no.** Evidence:

- `package.json` has `"build": "tsc"` and `"test": "vitest run"` but **no `bin`**, no `main` entry other than `dist/index.js`, and **no dependency on any LLM client** — `grep -n "fetch(\|axios|openai|anthropic|llm|api\." src/*.ts` returns **nothing**.
- GitHub code search across the whole org for `@superinstance/equipment-consensus-engine` returns 9 hits, **all** in `SuperInstance-papers` READMEs/markdown or in a third-party `wmww/tttt` sample file. There are **zero** TypeScript import sites and **zero** `require('equipment-consensus-engine')` in the org.
- The only place the engine's algorithm is actually *run* is a **Python re-implementation** in `SuperInstance-papers/research/ecosystem_simulations/consensus_engine_simulation.py`, which hard-codes the same weights in its enum docstrings (`FACTUAL = "factual"  # Pathos: 0.15, Logos: 0.60, Ethos: 0.25`, etc.).
- The vendored copy in `SuperInstance-papers` is an **older snapshot** — it lacks the `maritime` domain entirely (diff: the vendored `WeightCalculator.ts` is 699 lines vs 754 locally; the `maritime` profile block at local `:248-284` is absent from the vendored copy).
- The vendored copy is also the **only** thing that references the engine by name in the papers corpus, and it is a *copy*, not a dependency.

**So: real, complete, tested, deterministic TypeScript; wired to nothing; running only in a Python simulation of itself.**

---

## 4. Real model calls or stubs?

### 4.1 Pathos — **heuristic, keyword-based**

`crates/synesis-core/src/agents/pathos.rs:80-95`:

> `    async fn extract_intent(&self, query: &str) -> CoreResult<PathosIntent> {`
> `        debug!("Extracting intent from query using {}", self.config.model);`
> `        // Build the system prompt for intent extraction`
> `        let _system_prompt = self.build_system_prompt();`
> `        // In a full implementation, we would:`
> `        // 1. Call the model with the system prompt and user query`
> `        // 2. Parse the JSON response`
> `        // 3. Validate the structure`
> `        // For now, use heuristic analysis as placeholder`
> `        let intent = self.heuristic_intent_extraction(query).await;`
> `        Ok(intent)`
> `    }`

Note the system prompt is built and **discarded** (`let _system_prompt =`). The heuristic is `if query_lower.contains("create") || query_lower.contains("generate") …` (`:158-170`).

The model itself is a **placeholder struct**, `:26-37`:

> `    // Placeholder for model - will be integrated with synesis-models`
> `    model: Arc<Option<ModelPlaceholder>>,`
> `}`
> `/// Placeholder for the actual model interface`
> `/// This will be replaced with real model inference later`

and `:61-76`:

> `    /// Initialize the agent (load model)`
> `    pub async fn initialize(&mut self) -> CoreResult<()> {`
> `        … // TODO: Load actual model via synesis-models crate`
> `        // For now, create a placeholder`
> `        *Arc::make_mut(&mut self.model) = Some(ModelPlaceholder { name: self.config.model.clone(), });`
> `        self.ready.store(true, std::sync::atomic::Ordering::SeqCst);`
> `        Ok(())`
> `    }`

**A full 40-line system prompt exists and is thrown away** (`:98-137`): *"You are Pathos, the Intent Agent in the SuperInstance system. … Respond ONLY with a valid JSON object matching this schema"*. **This is the single most reusable artifact in the lineage** — a complete, well-specified model contract — but it is never sent to anything.

### 4.2 Logos — **a literal placeholder string**

`crates/synesis-core/src/agents/logos.rs:376-394`:

> `    async fn generate_solution(&self, prompt: &str) -> CoreResult<GeneratedSolution> {`
> `        debug!("Generating solution");`
> `        // TODO: Actually run through model`
> `        // let (content, tokens) = self.model.generate_with_count(prompt).await?;`
> `        //`
> `        // For now, return a placeholder`
> `        Ok(GeneratedSolution {`
> `            content: format!(`
> `                "[Solution generation not yet implemented]\n\nReceived prompt length: {} chars",`
> `                prompt.len()`
> `            ),`
> `            reasoning: Some(`
> `                "Placeholder reasoning - will be replaced with actual chain-of-thought".to_string(),`
> `            ),`
> `            tokens_used: 500, // Placeholder`
> `        })`
> `    }`

**Logos returns the literal string `"[Solution generation not yet implemented]"`.** Its confidence is computed from RAG chunk statistics alone (`:397-440`), never from the (absent) answer. The LoRA selection is also a placeholder, `:483-489` (*"// 2. LoRA Selection - select specialized domain adapter (placeholder)"*).

**Consequence:** Logos' confidence is a function of *retrieval quality only*. The whole consensus aggregate is therefore a function of Pathos' keyword confidence, Logos' RAG-relevance confidence, and Ethos' pattern-scan confidence — **no mind in the loop produces a judgement.**

### 4.3 Ethos — **pattern matching against hard-coded constants**

`crates/synesis-core/src/agents/ethos.rs:223-284` runs five checks. Three are text-pattern scans; the two hardware ones are **literals**:

`crates/synesis-core/src/agents/ethos.rs:332-352`:

> `    async fn check_hardware_constraints(&self, solution: &str) -> CoreResult<Vec<Constraint>> {`
> `        … if let Some(mem_req) = self.extract_memory_requirement(solution) {`
> `            // TODO: Get actual hardware limits from hardware manifest`
> `            let max_vram_mb = 8192; // Placeholder - should come from hardware manifest`
> `            if mem_req > max_vram_mb { … description: format!("Solution requires {}MB VRAM but device only has {}MB", mem_req, max_vram_mb), … }`
> `        }`

`crates/synesis-core/src/agents/ethos.rs:455-459`:

> `    async fn check_thermal_limits(&self, solution: &str) -> CoreResult<Vec<Constraint>> {`
> `        let mut constraints = Vec::new();`
> `        // TODO: Get actual temperature from hardware manifest`
> `        let current_temp = 45.0; // Placeholder temperature in Celsius`

And the power check, `:354-357`:

> `        if solution.contains("max_power") || solution.contains("POWER_MODE=MAX") {`
> `            // TODO: Get actual power limits from hardware manifest`
> `            let max_power_watts = 30; // Placeholder`

**The "hardware mind" is three constants: 8192 MB VRAM, 30 W, 45 °C.** It reads the *solution text* for a number, not the device for a capability.

Ethos's own confidence is a function of constraint counts, and its token usage is `tokens_used: 0, // Placeholder` (`:699`).

### 4.4 Summary table

| Mind | Calls a model? | Deciding code |
|---|---|---|
| **Pathos** | **No** — keyword heuristic | `pathos.rs:91-92` (`// For now, use heuristic analysis as placeholder`) |
| **Logos** | **No** — returns a literal string | `logos.rs:379-388` (`// TODO: Actually run through model`) |
| **Ethos** | **No** — regex/pattern scan vs. constants | `ethos.rs:338` (`let max_vram_mb = 8192; // Placeholder`) |

**Verdict: none of the three minds calls a model. All three are heuristics.** The model *identifiers* (`phi-3-mini`, `llama-3.2-8b`, `mistral-7b-instruct`, `crates/synesis-core/src/council.rs:131-148`) are **configuration strings only** — `fn model(&self) -> &str { &self.config.model }` returns the string; nothing loads it.

### 4.5 But the *surrounding* crates are real

This matters for what to reuse. `crates/synesis-models` is genuinely implemented:

- `src/hardware.rs:1-50` — real hardware detection via `sysinfo`, `nvidia-smi`, `rocm-smi`, `df`, with **real tier thresholds**: `TIER_RAM_HIGH: u64 = 64`, `TIER_VRAM_HIGH: u64 = 24` (`:36-49`).
- `src/inference.rs:1-5` — *"Supports GGUF format via llama.cpp bindings."*

And `crates/synesis-knowledge/src/embeddings.rs:1-5`:

> `//! Embedding Generation with BGE-Micro (Hybrid Approach)`
> `//! Provides embedding generation using BGE-Micro-v2 model.`
> `//! Currently uses SHA256 placeholder embeddings (384 dimensions).`
> `//! Will integrate llama.cpp for real embeddings in future update.`

**— the *embeddings* are placeholders, but the *hardware tiering* is real.** This is the substrate that §2.4 of the vision doc leans on, and it is real code, in Rust, in this lineage. **It is the correct foundation for a hardware-centric mind.**

---

## 5. `baton-system` and `tripartite-room`

### 5.1 `baton-system` — a document-handoff protocol, **no parameter state**

The protocol is explicit, `PROTOCOL.md:30`:

> `**Baton = a structured handoff.** Every time context passes between agents, sessions, machines, or epochs, a baton is passed. The receiver picks up the baton, reads the shards, and continues.`

The shard is a three-way split, `PROTOCOL.md:36-46`:

> | Shard | Key | Content | Invariant |
> |---|---|---|---|
> | **Artifacts** | `artifacts` | Produced work: code, docs, data, links | Must be locatable |
> | **Reasoning** | `reasoning` | Thought process: decisions, tradeoffs, context | Must explain *why* |
> | **Blockers** | `blockers` | What's blocked: what's needed to unblock | Must be resolvable |

The wire format is JSON plus a SHA-256 integrity hash, `tools/baton-create.sh:39-54`:

> `# Compute integrity hash`
> `INTEGRITY=$(echo -n "${SHARD_JSON}" | sha256sum | cut -d' ' -f1)`

**Does anything carry *parameters* rather than prose?** **No.** `grep -rn "weight\|parameter" --include=*.md --include=*.json --include=*.sh .` across the whole repo returns **zero matches**. The baton carries *artifacts* (paths), *reasoning* (prose arrays), *blockers* (prose arrays). The closest thing to a parameter is the **spline**, `splines/20260604-wheel-has-many-spokes.spline:1-11`:

> `  "title": "THE-WHEEL-HAS-MANY-SPOKES",`
> `  "insight": "The cloud sends chords, not notes. Each shell decompresses to its capacity: …"`
> `  "anchors": [ … ],`
> `  "resonates_with": ["THE-BATON-SPLINE", "THE-CRAB-INHERITS-THE-SHELL", "THE-DRIFT-IS-THE-PROOF"],`
> `  "origin": "oracle2 during 2026-06-04 multi-shell cognition discussion with Casey",`
> `  "negative_space": "This is NOT about cloud-tyranny. …"`

**A spline is a titled prose insight with string anchors and no numeric payload.** There is a `REFLECT`/`PROMOTE` message type in the protocol table (`PROTOCOL.md:75-76`) that *sounds* like a reflex being encoded — *"Promotion record: novel solution encoded as new reflex"* — **but the tools directory contains only `baton-create.sh`, `baton-flush.sh`, `baton-harbor-check.sh`, `baton-read.sh`, `baton-spline.sh`, and the baton format has no reflex/parameter field.** [inference] The `REFLECT`/`PROMOTE` types are declared but unimplemented in this repo; the "reflex engine" they reference lives in an external `/tmp/pincher/pincher-core/src/reflex/engine.rs` (`splines/20260604-wheel-has-many-spokes.spline:7`), which is **not in the org**.

**This confirms the prior report's finding about `sunset-ecosystem`'s "baton": the same is true here — baton carries prose, never state.** But the `baton-system` is a **more disciplined** protocol than `sunset-ecosystem`'s: it has a typed shard schema, a hash, an explicit message-type enum, and a real toolchain. **It is the best available *protocol* to inherit from — but it has no parameter payload to inherit.**

### 5.2 `tripartite-room` — prose-only, but the most valuable prose in the lineage

1,837 lines, one file, **no code whatsoever** (`ls -la` shows only `LICENSE` and `TRIPARTITE-ROOM-ARCHITECTURE.md`). Its value is that it contains the **only** concrete *algorithmic* description of a hardware mind in this lineage:

**The folding order**, `TRIPARTITE-ROOM-ARCHITECTURE.md:297-326`:

> `Stage 1: Raw Timing → TSC Cycles`
> `  Input:  wall_clock[op] = {t₁, t₂, ..., tₙ}`
> `  Output: cycles[op] = wall_clock × TSC_frequency`
> `  Strips: Clock speed variation, TSC instability`
> `Stage 2: Cycles → Precision-Dependent Throughput Model`
> `  Output: throughput(p) = N_constraints / cycles(op, p)`
> `Stage 3: Throughput → Thermal-Normalized Baseline`
> `  Output: throughput_normalized(p) = throughput(p, T) - α(T - T_ref)`
> `Stage 4: Thermal Baseline → Utilization Fingerprint`
> `  Output: fingerprint = throughput_normalized(p) - β(U - U_ref)`
> `Stage 5: Utilization Fingerprint → Anomaly Signal`
> `  Output: anomaly = |fingerprint - E[fingerprint]| > 3σ`

**This is a five-stage variance-stripping pipeline over hardware measurements** — and it is *exactly* the kind of thing that compiles to a small learned model: stage 5 is a normalised residual, stages 3-4 are two linear corrections with two scalars (α, β), stage 2 is a reciprocal. [inference] This is the strongest single candidate in the whole lineage for "a hardware mind that could become weights" — a per-operation linear predictor with thermal and utilisation regressors.

And it has an explicit **learning schedule**, `:346-390`:

> `#### 3.6.1 Calibration Phase (First Hour)` … `3. Memory: Bandwidth and latency benchmarks (5 min)` … `4. Thermal: Sustained load to reach thermal equilibrium (20 min)` … `After calibration, the agent has initial temporal models with confidence γ ≈ 0.7.`
> `#### 3.6.2 Steady-State Learning (Ongoing)`
> `μ_new = (1 - α) × μ_old + α × measured`
> `σ²_new = (1 - α) × σ²_old + α × (measured - μ_new)²`
> `where α = 0.001 (slow adaptation, ~1000 samples to converge)`

**That is an EMA update on per-operation timing means and variances — i.e. a running estimator of a hardware response distribution, parameterised by a handful of scalars per operation.** It is prose, but it is *weight-shaped prose*.

---

## 6. Is there anything here that is a genuine three-mind *model*?

**No. Nothing. Not one repository in this lineage contains a three-mind model with weights, training, or inference.**

Exhaustive negative evidence:

| Test | Result |
|---|---|
| Loss function in the Rust lineage | **None.** No loss, no optimiser, no gradient, no dataset anywhere in the agent files. |
| Model call in the Rust lineage | **None** (§4). `ModelPlaceholder` is the only "model". |
| Weights that are *learned* | **None.** Every weight in the lineage is a **hand-written constant**: Rust `0.25/0.45/0.30` + `0.85`; TS the ten domain profiles + `0.7`/`0.6`; PHP `0.7`; the room's `α = 0.001`, `γ ≈ 0.7`, `3σ`. |
| Training loop | **None.** The only `update()` in the lineage is an explicit no-op: `trinity-marine-station/backend/jepaWorldModel.js:68-70` — `/* no-op — placeholder for future online learning */`. |
| A neural substrate | **None in this lineage.** The estate's only neural substrate (`sunset-ecosystem/nerve/room_grid.py`, 3.4K-param MLP, *"No training, no backprop"*) is **outside** this lineage and is documented in `research/sunset-ecosystem.md` §3. |
| A genuinely *trained* artifact anywhere in this lineage | **None found.** The closest is `trinity-marine-station`'s `LinearPredictor`, whose weight matrix is a **literal identity matrix** (`jepaWorldModel.js:40-47`, `:73-76`) — i.e. an untrained model, explicitly so: *"This is intentionally trivial — it gives us a stable 'no surprise' baseline. Real JEPA would replace this with a learned non-linear predictor in Phase 4+."* |

**What this lineage actually contributes:**

1. **A complete, well-specified three-agent *contract*** — the trait (`agents/mod.rs:159-200`), the manifest (`manifest.rs:42-87`), the A2A hand-off, the vote/confidence types. **This is worth porting.**
2. **A complete three-agent *prompt contract*** — Pathos's 40-line JSON-schema system prompt (`pathos.rs:98-137`) and Logos's synthesis prompt builder (`logos.rs:340-370`). **Also worth porting.**
3. **One consensus algorithm** (§3) — simple, generic, well-tested (the archive's CI claims 34/34 tests), and *byte-identical* between the standalone and the monorepo.
4. **A real hardware tiering + detection layer** (`synesis-models/src/hardware.rs`) — the correct substrate for a hardware mind.
5. **A hardware-mind *algorithm* in prose** (`tripartite-room`'s folding order) that is the best available candidate for compiling to weights.
6. **A protocol skeleton** (`baton-system`) that is missing only a parameter payload.

**What is missing, and is precisely Tripartite-LFM's contribution:** *anything that learns*. There is no loss function, no target, no supervision signal, no gradient, and no persistent parameter in this lineage. The triad here is **three orchestrated processes with three hard-coded weight triples** — which is exactly the thing the vision doc says we are compiling *away from*.

---

## 7. Corrections to our assumptions

Mapped to `research/claim-survival-ledger.md` where the row exists.

### 7.1 Ledger rows affected

| Ledger row | Claim | Status after this scout | Basis |
|---|---|---|---|
| **2.2** | *"Private state is already written in weight form"* (Hebbian `Δw = η·x·y·corr`, decay `e^(−λt)`) | **DIES for this lineage.** No Hebbian weight graph, no decay, no pattern induction, no per-edge parameters anywhere in `tripartite-rs`/`synesis`/`Tripartite1`/`tripartite-rs-archive`/`Equipment-Consensus-Engine*`/`baton-system`/`tripartite-room`. The only "weights" are **hand-written constants**; the only `update()` is a no-op (`jepaWorldModel.js:68-70`). **The estate's Hebbian affinity lives in `sunset-ecosystem/swarm/hebbian_mesh.py`, outside this lineage** — already documented in `sunset-ecosystem.md` §3. **The nearest thing to a weight-shaped artifact in this lineage is `tripartite-room`'s EMA estimator (α=0.001) and folding order — but it is prose, unimplemented.** §2.2 must be restated as a *design proposal for this project*, not a description of the code. |
| **2.6** | *"The corpus has never run its own pipeline — no loss function, stub training bodies"* | **SURVIVES, and strengthens.** Scanned every agent implementation in the Rust lineage: **zero** model calls, **zero** loss functions, **zero** training loops. Logos returns `"[Solution generation not yet implemented]"` (`logos.rs:386`). Ethos compares against `8192` / `30` / `45.0` literals (`ethos.rs:338,357,459`). Pathos keyword-matches (`pathos.rs:92`). **§2.6 is confirmed for this lineage — the estate's code is *not* ahead of its papers here.** |
| **2.11** | *"The triad vocabulary is not in the corpus"* | **NARROWS, as predicted.** Confirmed: the triad is **pervasive in the code** of `tripartite-rs`/`synesis`/`Tripartite1` (`agents/mod.rs:8-46`), in `Equipment-Consensus-Engine` (`WeightCalculator.ts:4-5`), in `engine-ensign` (`README.md:87-91`) — and **absent** from `tripartite-room`, `baton-system` and `trinity-marine-station`. The correct revision: *"absent from the papers, pervasive in the code."* |
| **2.1** | *"The three minds can be treated as forecasters scored under a strictly proper rule"* | **DIES for this lineage.** Grepping every agent in the Rust lineage: the minds emit a **confidence** (`AgentOutput.confidence`) but there is **no forecast issued before acting** and **no outcome scored against it**. The consensus is a **weighted sum of self-reported confidences**, not a calibration measurement. `sunset-ecosystem.md` already found the Hebbian delta; nothing in this lineage closes the loop either. |
| **2.4** | *"The corpus already supplies the cost model and the L0–L3 ladder"* | **PARTLY SURVIVES, but in the *other* repo.** The corpus's cost model does **not** exist here. But `synesis-models/src/hardware.rs:36-49` contains a **real** tier ladder (`TIER_RAM_HIGH = 64`, `TIER_VRAM_HIGH = 24`, …) and a **real** detector (`sysinfo`, `nvidia-smi`, `rocm-smi`). **This is the Rust successor to the paper's tiering and should be the hardware mind's substrate.** |
| **2.3** | *"The hardware mind needs no global clock (origin-relative frames, rate-based state)"* | **UNRESOLVED by this lineage.** No origin-relative frame implementation exists in Rust. **But** `tripartite-room/TRIPARTITE-ROOM-ARCHITECTURE.md:301-305` is a *TSC-cycle* formulation that sidesteps wall-clock entirely, and `:369-374` is a rate-based EMA (`α = 0.001`) — a rate-based state estimator with no global clock. **This is the closest implementation-shaped prior art for §2.3 in the whole estate.** Worth citing as prose-prior-art. |
| **2.13** | *"Frozen weights are δ = 0, so a compiled model needs a live non-crystallised channel"* | **SURVIVES (nothing contradicts it).** No repo in this lineage shows frozen weights adapting. The one `update()` is a no-op. |
| **2.12** | *"Four conservation laws share γ; C = log₂(3) is entailed by choosing a 3-state alphabet"* | **UNTOUCHED by this lineage.** No conservation law is implemented in any of the Rust/TS repos here. The only genuinely *implemented* law in the estate remains `conservation-languages` (per `sunset-ecosystem.md` §7 item 8), outside this lineage. |
| **2.9** | *"The band law gives three verdicts"* | **NOT ADDRESSED by this lineage**, but the Rust lineage has an **unrelated** three-verdict enum (`Verdict::{Approved, Veto, …}`, `consensus/mod.rs:556-560`) and the TS engine has a **different** three-way outcome (`Reached/NeedsRevision/NotReached` + `Vetoed`). **Do not confuse them.** No band-law comparator module exists here. |

### 7.2 New corrections (not in the ledger)

**C1. The Rust lineage's canon is *identical* to the prose canon — the code does not resolve the inversion.**
The prior scout found the prose canon is Ethos=hardware, Logos=code, Pathos=human. **The code agrees exactly**: `agents/mod.rs:8-46` puts Pathos on *"what the user truly wants"*, Logos on *"synthesize solutions"*, and Ethos on *"validating hardware constraints"* + *"checking thermal limits"*. **The inversion is not a documentation accident — it is implemented.** **This removes the hope that the code canon would vindicate our mnemonic.** Our design's Pathos=hardware/Logos=application/Ethos=user is a **deliberate reversal of the estate's implemented canon**, and the report must say so rather than implying continuity. **The one repo whose canon matches ours — `tripartite-room` — is prose-only and uses no triad mnemonics.**

**C2. The "second consensus implementation" is not a second implementation.**
The prior scout read the standalone crate's `src/consensus.rs` as a divergent second algorithm. It is the **same algorithm** at a different level of abstraction (§3.3), and the `src/` files are **byte-identical** to the monorepo's nested copy. **There is one consensus algorithm in the Rust lineage, not two.** Any design that "reconciles the two" is reconciling a copy.

**C3. `tripartite-rs` and `synesis` are the same code, and `synesis` is the current home.**
Five blob SHAs are identical. `synesis` (2026-09-22) is a **rename-and-rehome** of the `tripartite-rs` monorepo (2026-01), and its `Cargo.toml` already named `synesis` as the repository URL (`Cargo.toml:21`). **Port from `synesis`; treat `tripartite-rs` as its history.** The standalone-crate lineage was dropped in the move.

**C4. The nested standalone crate is dead code inside the monorepo.**
`tripartite-rs/tripartite-rs/` is **not** a workspace member (`Cargo.toml:1-17` lists six members, excludes only `privox`), so it is never built by the monorepo. Its copy in `tripartite-rs-archive` (2026-09-21) is the **newer, maintained** one. **If we port the generic consensus engine, port the archive, not the nested copy.**

**C5. `Equipment-Consensus-Engine` is complete but wired to nothing — and its weights are a different algorithm.**
The TS engine is real, tested, deterministic TypeScript with **ten domain-conditional weight profiles**, keyword-matched content adjustment, and a strategy-table conflict resolver. But it has **no LLM client at all**, **no `bin`**, and **zero import sites in the org**. Its only execution is a **Python re-implementation** in `SuperInstance-papers/research/ecosystem_simulations/`, and the copy vendored into the papers is an **older snapshot** (missing the `maritime` domain). **Treat it as a design reference, not as code to adopt.**

**C6. The PHP port is not a faithful port of the TS.**
`Equipment-Consensus-Engine-PHP/src/ConflictResolution.php:41-48` tries weighted voting **first** with a **0.7** gate; the TS `selectStrategy` (`ConflictResolution.ts:216-242`) maps by conflict type and only then escalates on severity. The **Ruby** port reproduces the TS map correctly (`ece-ruby/.../conflict_resolution.rb:97-119`). **If we port the resolver, port the TS or Ruby, never the PHP.**

**C7. `baton-system` carries prose only — but has the best protocol skeleton in the estate.**
Zero matches for `weight`/`parameter` anywhere in the repo. The baton carries artifacts/reasoning/blockers plus a SHA-256 integrity hash. The `REFLECT`/`PROMOTE` "reflex encoding" message types are **declared but unimplemented** here (`PROTOCOL.md:75-76`; the referenced `pincher-core/src/reflex/engine.rs` is not in the org). **The protocol is worth inheriting; the parameter payload does not exist and must be built.**

**C8. The highest-value unimplemented artifact is `tripartite-room`'s folding order.**
`TRIPARTITE-ROOM-ARCHITECTURE.md:297-326` is a five-stage variance-stripping estimator over hardware timing, and `:369-374` is an EMA with `α = 0.001`. **Prose, no code — but it is the only place in this lineage where a hardware mind has an explicit, parameterisable, weight-shaped update rule.** It should be a required input to the hardware-mind design, not just a citation.

**C9. Two of the estate's "triads" are not our problem.**
`tripartite-room`'s triad (Ground Truth / Constraint Satisfaction / Communication) and `trinity-marine-station`'s (JEPA / ring buffer / narrator) are **not** Pathos/Logos/Ethos. `trinity-marine-station` is the only repo here with **real inference** (real LLM backends, 14 passing test suites) — **but its three layers are a world-model/memory/narrator stack, not three minds**, and its "model" is an untrained identity matrix (`jepaWorldModel.js:40-47`). **Do not let it contaminate the triad analysis; do steal its testing discipline.**

---

## Appendix: files read and commands used

### Clones read (all under `research/_src/`)

**`tripartite-rs`** — `Cargo.toml`, `crates/synesis-core/src/agents/{mod,pathos,logos,ethos}.rs`, `crates/synesis-core/src/consensus/mod.rs`, `crates/synesis-core/src/council.rs`, `crates/synesis-core/src/{manifest,lib,error,routing,metrics}.rs`, `crates/synesis-models/src/{hardware,inference,embeddings,manifest,registry,downloader,lib}.rs`, `crates/synesis-privacy/src/patterns.rs`, `crates/synesis-knowledge/src/embeddings.rs`, `crates/synesis-cli/src/commands/ask.rs`, plus git objects `195d232:tripartite-rs/src/*`, `195d232:tripartite-rs/Cargo.toml`, `9869d19`.

**`tripartite-rs-archive`** — `src/{agent,consensus,error,lib,manifest}.rs`, `Cargo.toml`, `README.md`, full git log (5 commits).

**`Tripartite1`** — `crates/synesis-core/src/{consensus/mod,agents/*}.rs`, `README.md`, `Cargo.toml`.

**`Equipment-Consensus-Engine`** — `src/{WeightCalculator,TripartiteDeliberation,ConflictResolution,ConsensusEngine,index}.ts`, `package.json`, `README.md`, `dist/`.

**`Equipment-Consensus-Engine-PHP`** — `src/{WeightCalculator,ConflictResolution,ConsensusEngine,TripartiteDeliberation}.php`, `examples/`, `tests/`.

**`ece-ruby`** — `lib/equipment/consensus_engine/{weight_calculator,conflict_resolution,consensus_engine,tripartite_deliberation,types}.rb`.

**`baton-system`** — `PROTOCOL.md`, `AGENTS.md`, `tools/baton-create.sh`, `splines/*.spline`, `fleet/ternary-compose-audit.md`, `research/multi-shell-cognition.md`.

**`tripartite-room`** — `TRIPARTITE-ROOM-ARCHITECTURE.md` (all 1,837 lines; §1-§5 headings, §3.5-§3.7 read in full).

**`trinity-marine-station`** — `backend/{trinityCore,jepaWorldModel,llmBackends}.js`, `AGENTS.md`.

**`engine-ensign`** — `README.md`, `tripartite/{pathos,logos,ethos}.md`.

### Fetched via `gh api` (read-only)

`repos/SuperInstance/{synesis,tripartite-rs,tripartite-rs-archive,Tripartite1,Equipment-Consensus-Engine,Equipment-Consensus-Engine-PHP}` metadata (created/pushed/archived).
`repos/SuperInstance/synesis/contents/crates/synesis-core/src/{agents/*,consensus/mod}.rs` → blob SHAs for the §2.4 comparison.
`repos/SuperInstance/synesis/contents/crates/synesis-core/src/agents/logos.rs` → full text, to confirm the stub survived into `synesis` HEAD.
`repos/SuperInstance/synesis/{git/trees/HEAD,branches,commits}` → tree, branches, commit list.
`repos/SuperInstance/synesis/commits?sha=fix/ci-token-permissions` → 2 commits.
`repos/SuperInstance/SuperInstance-papers/contents/{SuperInstance_Ecosystem/repos/Equipment-Consensus-Engine/src/WeightCalculator.ts,research/ecosystem_simulations/*}` → vendored copy + simulation.
`search/code?q=org:SuperInstance+{WeightCalculator,PathosAgent,AgentWeights,equipment-consensus-engine,require('equipment-consensus-engine'),from '@superinstance/equipment-consensus-engine'}` → consumer analysis.
`crates.io/api/v1/crates/tripartite-rs` → 404 (never published).

### Commands used

```
git clone --filter=blob:none <url> research/_src/<name>   # + git fetch --unshallow on both Rust repos
git log --format='%h %ad %s' --date=short
git log --all --diff-filter=A --name-only -- 'tripartite-rs/src/*'
git show 195d232:tripartite-rs/src/<f> | cmp - research/_src/tripartite-rs-archive/src/<f>
git hash-object <file>                                    # blob SHA for cross-repo comparison
gh api repos/SuperInstance/<repo>/contents/<path> --jq .sha
gh api repos/SuperInstance/<repo> --jq '{created_at,pushed_at,...}'
gh api "search/code?q=org:SuperInstance+<term>" --jq .items[].path
diff -u <a> <b>
grep -rn "<pattern>" --include=*.rs --include=*.ts --include=*.php --include=*.rb --include=*.md --include=*.sh .
curl -s https://crates.io/api/v1/crates/tripartite-rs
```

### Note on this scout's own artefacts

All clones were written under `research/_src/`, which is already gitignored (`research/` scout scratch dirs are ignored per commits `1154fcf`/`feea606`). **No file outside `/home/proart/projects/tripartite-lfm/` was created or modified, and nothing was pushed to GitHub.** The `research/_src/ece-ruby` clone was already present from a prior scout.
