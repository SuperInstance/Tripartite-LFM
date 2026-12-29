# synesis-council — The Consensus Algorithm, the Three Minds, and the Hardware Mind

**Research date:** 2026-12-28
**Primary source:** `SuperInstance/synesis` (workspace), local copy at `.scratch/SuperInstance-synesis-59d7bc6`. Verified byte-identical to upstream `main` by comparing git blob SHAs for every file cited below (`crates/synesis-core/src/consensus/mod.rs` → `dcabc112600f2762010b1635b2aaf32df72e6154`, `council.rs` → `b9d5d2e19d9e8142774bdaee7076a17b9dfb370c`, `agents/ethos.rs` → `ad908f812aaa17b59d2111e0c6076ed3215eeda6`, `agents/pathos.rs` → `0f48a6753dce4c6f8308fa8a15310225b12bf789`, `agents/logos.rs` → `7b380a9f8ffeabc66adcdcfb79d6418adc93a596`, `manifest.rs` → `677aec91bda5cafd456f52fc0be6247581988eba`, `synesis-models/src/hardware.rs` → `3dfead539f5a7d65b864d8bf3716cde0e69ea482`, `Cargo.toml` → `b0f0a4239364297894b2ffcde8541dec802520ed` — all equal to `gh api repos/SuperInstance/synesis/contents/<file> --jq .sha`).
**Secondary sources:** `SuperInstance/synesis-agents` (local clone `research/_repos/synesis-agents`, also fetched read-only via `gh api`), `SuperInstance/synesis-manifests` (`gh api`), `research/_repos/tripartite-agent`, `research/sunset-ecosystem.md`, `research/claim-survival-ledger.md`, `TRIPARTITE-LFM-VISION.md`.
**Method:** read-only file inspection + ripgrep + `gh api` reads + a build in an isolated scratch copy. **No remote object was created, modified, pushed or deleted.**

**Notation:** every claim carries a path. `[inference]` marks my reasoning not directly asserted in source. `[unverified]` marks something I could not confirm.

**Path convention:** `synesis-core/…` = `.scratch/SuperInstance-synesis-59d7bc6/crates/synesis-core/…`; `synesis-models/…` = `.scratch/SuperInstance-synesis-59d7bc6/crates/synesis-models/…`.

---

## 0. Headline findings

1. **The numbers are real, and they are exactly where we thought.** Weights `0.25 / 0.45 / 0.30`, threshold `0.85`, `max_rounds 3` — `synesis-core/src/consensus/mod.rs:108-134`. They are configurable (serde `ConsensusConfig`), and duplicated in the CLI config layer at `synesis-cli/src/config.rs:160-200`.
2. **The consensus path is not merely Ethos-gated-dead — it cannot run at all.** `ConsensusEngine::run` never sets `manifest.logos_response`, so `Ethos::verify` returns `Err("No Logos response to verify")`, which propagates out of `run` as an error. Proven empirically: the whole path aborts before consensus is ever evaluated. The prior scout's suspicion was right about the mechanism and understated about the consequence.
3. **All three "minds" are heuristics, not model calls.** Pathos is keyword matching; Logos returns the literal string `"[Solution generation not yet implemented]"`; Ethos is a regex/substring checker. **No model inference exists anywhere in `synesis-core`.** Compiling this harness into weights compiles heuristics.
4. **Hardware tiering is real but generic, and it is not wired into Ethos.** `synesis-models` computes a 1–5 tier from RAM/VRAM and ships a Jetson **Orin Nano** profile — no Thor anywhere. Ethos's own hardware check uses hardcoded placeholders (`8192` MB VRAM, `30` W, `45.0` °C).
5. **The workspace builds** — but only after substituting the missing `privox` dependency, because upstream `SuperInstance/privox` is an **empty repository** (HTTP 409 "Git Repository is empty").
6. **Persona canon, settled:** `synesis-agents` puts **Ethos last, with veto** (Pathos → Logos → Ethos); `tripartite-agent` puts **Ethos upstream as a gate**. Both confirmed. `research/sunset-ecosystem.md` is correct on this point.

---

## 1. The consensus algorithm, exactly

### 1.1 The constants

`synesis-core/src/consensus/mod.rs:126-134`:

```rust
impl Default for AgentWeights {
    fn default() -> Self {
        Self {
            pathos: 0.25,
            logos: 0.45,
            ethos: 0.30,
        }
    }
}
```

`synesis-core/src/consensus/mod.rs:108-116`:

```rust
impl Default for ConsensusConfig {
    fn default() -> Self {
        Self {
            threshold: 0.85,
            max_rounds: 3,
            weights: AgentWeights::default(),
        }
    }
}
```

The module doc-comment states the same at `synesis-core/src/consensus/mod.rs:11-18`: *"1. **Run Agents**: Pathos → Logos → Ethos (in that order) / 2. **Calculate Aggregate**: Weighted sum of confidence scores — Default weights: Pathos (0.25), Logos (0.45), Ethos (0.30) / 3. **Evaluate Outcome**: **Reached**: Aggregate confidence ≥ threshold (default: 0.85)"*.

**Round count: 3** (`max_rounds: 3`), i.e. up to three full Pathos→Logos→Ethos passes, one initial attempt plus two revision attempts.

### 1.2 How agreement is computed

It is a **weighted sum of self-reported confidence scalars** — there is no token-level or semantic agreement measure. `synesis-core/src/consensus/mod.rs:432-437`:

```rust
    pub fn calculate_aggregate(&self, pathos: f32, logos: f32, ethos: f32) -> f32 {
        let weights = &self.config.weights;

        (pathos * weights.pathos) + (logos * weights.logos) + (ethos * weights.ethos)
    }
```

The weights sum to 1.0 (asserted by test `synesis-core/src/consensus/mod.rs:1094`), so the aggregate is a convex combination of three confidences in `[0,1]`.

The three confidences are produced by three unrelated heuristics — they are **not** measured on a common scale:

| Agent | Confidence source | File:line |
|---|---|---|
| Pathos | keyword heuristics on query length, expertise, domain, telos length | `synesis-core/src/agents/pathos.rs:476-503` |
| Logos | base `0.5` + RAG-quality bonuses (always `0.5` today — the vault is empty) | `synesis-core/src/agents/logos.rs:397-445` |
| Ethos | `1.0` minus penalties per constraint; `0.0` on any Critical | `synesis-core/src/agents/ethos.rs:508-519` |

### 1.3 How dissent is computed

**It is not.** There is no dissent, no disagreement detection, no minority report, no comparison of answers. "Dissent" exists in exactly two forms:

1. **Ethos's veto**, detected by reading Ethos's own metadata rather than by comparing agents — `synesis-core/src/consensus/mod.rs:452-462`:
   ```rust
        // Check for Ethos veto
        if let Some(verdict) = ethos.metadata.get("verdict") {
            if let Ok(v) = serde_json::from_value::<Verdict>(verdict.clone()) {
                if v == Verdict::Veto {
   ```
2. **Low confidence**, which is *not* dissent but a self-assessment. When the aggregate falls short, feedback is generated by picking the **single lowest-confidence agent** (ties produce multiple sentences) — `synesis-core/src/consensus/mod.rs:507-543`.

Note also that **Pathos and Logos do not vote at all**: `vote: None, // Pathos doesn't vote in consensus` (`synesis-core/src/agents/pathos.rs:565`) and `vote: None, // Logos doesn't vote in consensus` (`synesis-core/src/agents/logos.rs:545`). Only Ethos builds a `ConsensusVote` (`synesis-core/src/agents/ethos.rs:670-673`). The `Votes` struct in the outcome is therefore a repackaging of three floats, not a record of votes.

### 1.4 What happens on disagreement (below threshold)

Decision order in `synesis-core/src/consensus/mod.rs:452-503`:

```rust
        // Check for Ethos veto
        if let Some(verdict) = ethos.metadata.get("verdict") { … Veto → return Vetoed }

        // Calculate aggregate confidence
        let aggregate = self.calculate_aggregate(…);

        // Check if consensus is reached
        if aggregate >= self.config.threshold {        // :475
            ConsensusResult::Reached { … }
        } else if round >= self.config.max_rounds {    // :485
            ConsensusResult::NotReached { … }
        } else {
            ConsensusResult::NeedsRevision { … feedback: self.generate_feedback(pathos, logos, ethos) }
        }
```

So the outcomes are, in precedence order: **Vetoed** → **Reached** (aggregate ≥ 0.85) → **NotReached** (aggregate < 0.85 *and* rounds exhausted) → **NeedsRevision** (aggregate < 0.85 with rounds left).

On **NeedsRevision** the engine does *not* change any agent's behaviour — it appends a feedback string and increments the round counter, then re-runs the identical three agents with the identical inputs plus one extra manifest field. `synesis-core/src/consensus/mod.rs:417-421`:

```rust
                    // Inject feedback into manifest for next round
                    manifest.add_feedback(feedback);
                    manifest.next_round();

                    continue;
```

Critically, `A2AManifest::next_round` **clears** `logos_response`, `logos_confidence`, `ethos_verification`, `ethos_confidence` — `synesis-core/src/manifest.rs:138-146`:

```rust
    pub fn next_round(&mut self) {
        self.round = self.round.saturating_add(1);
        // Clear previous results for fresh evaluation
        self.logos_response = None;
        self.logos_confidence = None;
        self.ethos_verification = None;
        self.ethos_confidence = None;
```

**No agent reads `manifest.feedback`.** `grep -rn 'feedback' crates/synesis-core/src/agents/` returns nothing. The feedback is write-only. `[inference]` The revision loop is therefore a **fixed-point iteration over identical inputs**: absent a model that reads feedback, it either succeeds on round 1 or produces the same aggregate three times. The measured behaviour below confirms this.

### 1.5 What happens on a veto

`ConsensusResult::Vetoed { reason, round }` (`synesis-core/src/consensus/mod.rs:589`). In the consensus path the vetoed content is returned as the final answer with the literal reasoning `"Response vetoed by Ethos"` (`synesis-core/src/consensus/mod.rs:373-372` block, `reasoning: Some("Response vetoed by Ethos".to_string())`). In the council path it is an **error**, not a response — `synesis-core/src/council.rs:355-357`: `return Err(CoreError::EthosVeto { reason });`.

### 1.6 Is any of it configurable?

**Yes, all of it.**

| Knob | Where | Default | Notes |
|---|---|---|---|
| `threshold` | `consensus/mod.rs:99` | 0.85 | `#[derive(Serialize, Deserialize)]` — configurable from a file |
| `max_rounds` | `consensus/mod.rs:102` | 3 | same |
| `weights` | `consensus/mod.rs:105` | 0.25/0.45/0.30 | same |
| CLI-level mirror | `synesis-cli/src/config.rs:160-200` | identical | `ConsensusConfig` / `ConsensusWeights` duplicated in the CLI crate |
| Public accessors | `consensus/mod.rs:546,551` | — | `threshold()`, `max_rounds()` |

Two `ConsensusConfig` structs exist — one in `synesis-core` (`consensus/mod.rs:97`) and one in `synesis-cli` (`config.rs:161`) — with the same defaults and no conversion between them that I could find. `[unverified]` Whether the CLI's file-loaded values ever reach `synesis-core` is unclear; see §2.4, where the CLI never instantiates the council at all.

## 2. Which path is live: `consensus/mod.rs` or `council.rs`?

### 2.1 The verdict

**Neither is wired to a binary. Of the two library paths, only `council.rs` works; `consensus/mod.rs` is broken end-to-end.** The prior scout's specific hypothesis — that the Ethos gate is dead in the consensus path because `manifest.logos_response` is never set — is **confirmed, and the consequence is worse than "dead"**: the Ethos gate is not merely bypassed, the entire consensus run **returns an error**.

### 2.2 The mechanism

`Ethos::verify` reads the solution from the manifest, not from its input — `synesis-core/src/agents/ethos.rs:223-231`:

```rust
    pub async fn verify(&self, input: &AgentInput) -> CoreResult<EthosVerdict> {
        let start = std::time::Instant::now();
        let manifest = &input.manifest;

        // Get Logos solution to verify
        let solution = manifest
            .logos_response
            .as_deref()
            .ok_or_else(|| CoreError::AgentError("No Logos response to verify".to_string()))?;
```

Note it is `ok_or_else(...)?`, **not** `unwrap_or_default()` and not an `Option` match. When `logos_response` is `None`, `verify` **returns `Err`**.

`EthosAgent::process` propagates that error verbatim (`synesis-core/src/agents/ethos.rs:667`: `let verdict = self.verify(&input).await?;`), and so does the consensus loop (`synesis-core/src/consensus/mod.rs:331`: `let ethos_response = self.ethos.process(ethos_input).await?;`).

**And in the consensus path `logos_response` is never set.** Grepping the whole tree for the setter gives exactly one non-test call site:

| Call site | Path | In consensus path? |
|---|---|---|
| `manifest.set_logos_result(...)` | `synesis-core/src/council.rs:304` | **no** — this is the council path |
| `manifest.set_logos_result(...)` | `synesis-core/src/manifest.rs:231` | test only |

The consensus path sets only the Pathos fields — `synesis-core/src/consensus/mod.rs:308-309`:

```rust
            // Update manifest with Pathos framing
            manifest.pathos_framing = Some(pathos_response.content.clone());
            manifest.pathos_confidence = Some(pathos_response.confidence);
```

It then hands a manifest clone to Logos and to Ethos (`synesis-core/src/consensus/mod.rs:313-330`), both of which carry `logos_response: None` (`synesis-core/src/manifest.rs:83`).

**Therefore: in the consensus path, `manifest.logos_response` is never set, and `Ethos::verify` errors with `"No Logos response to verify"`. The gate is not dead — the path dies reaching it.**

### 2.3 Empirical proof

I built the workspace (see §4) and ran the consensus path end-to-end with a scratch integration test:

```
PROBE_RESULT=Err err=AgentError("No Logos response to verify")
```

And the council path, same agents, same prompt:

```
PROBE_COUNCIL=Ok confidence=0.7375 rounds=3 content="[Solution generation not yet implemented]\n\nReceived prompt length: 783 chars"
PROBE_VOTES pathos=0.85 logos=0.5 ethos=1 agg=0.7375 rounds=3
```

The council path returns `Ok`. Note what that "Ok" contains: the content is the **Logos placeholder string**, and `agg=0.7375 < 0.85`, i.e. **consensus was not reached** — yet the council returns a successful response with `rounds=3`. The council's `NotReached` branch returns `Ok(CouncilResponse{ content: manifest.logos_response… })` (`synesis-core/src/council.rs:363-384`) rather than an error, so a failed consensus is indistinguishable from a successful one to the caller.

Breakdown of the observed votes, and why each is what it is:

- `pathos=0.85` — from keyword heuristics on `"hello world"` (`pathos.rs:476-503`).
- `logos=0.5` — the base value; `search_vault` returns an empty vec (`logos.rs:180-196`, `Ok(vec![])`), so no RAG bonus applies (`logos.rs:406-441`).
- `ethos=1` — `calculate_confidence` starts at `1.0f32` and subtracts per constraint (`ethos.rs:508-519`); the placeholder solution triggers no constraints.
- `agg = 0.85·0.25 + 0.5·0.45 + 1.0·0.30 = 0.7375` — below the 0.85 threshold, so `NotReached`, and the council returns that partial result as `Ok`.

### 2.4 Is any of this reachable from the CLI?

**No.** `synesis-cli/src/commands/ask.rs:151-173`:

```rust
/// Run the query through the tripartite council
async fn run_council(
    query: &str,
    args: &AskArgs,
    _config: &Config,
) -> anyhow::Result<CouncilResponse> {
    // TODO: Implement actual council orchestration with consensus engine
    // For now, return a placeholder response
    Ok(CouncilResponse {
        content: format!(
            "I received your query: \"{}\"\n\n[Council processing not yet implemented]",
            query
        ),
        used_cloud: args.cloud,
        rounds: 1,
        confidence: 0.95,
        agent_votes: AgentVotes {
            pathos: 0.90,
            logos: 0.95,
            ethos: 0.92,
        },
    })
}
```

The shipped `synesis ask` command returns a **hardcoded** response with **hardcoded** confidence `0.95` and **hardcoded** votes `0.90/0.95/0.92`. Grepping `crates/synesis-cli` for `Council::` or `ConsensusEngine::` returns **no matches**. Neither library path is instantiated anywhere in the CLI.

There is also a CLI-level duplication of the consensus constants (`synesis-cli/src/config.rs:175-200`) that is never used to configure anything, since the council is never constructed.

### 2.5 Summary table

| Path | Entry point | Sets `logos_response`? | Reaches consensus? | Reachable from a binary? |
|---|---|---|---|---|
| `consensus/mod.rs` | `ConsensusEngine::run` (`:264`) | **never** | **no** — errors `"No Logos response to verify"` | no callers in the repo |
| `council.rs` | `Council::process` (`:211`) | yes (`:304`) | yes, but returns partial result as `Ok` | no callers in the repo |
| CLI `ask` | `run_council` (`ask.rs:152`) | n/a | n/a — hardcoded response | **yes, this is what ships** |

`[inference]` The only code path a user can actually execute is the hardcoded stub in `ask.rs`. The "live" harness is, in practice, a string template.

---

## 3. Are the three agents real model calls, or stubs?

**All three are heuristics. There is no model inference anywhere in `synesis-core`.** The prior scout's report was correct on Pathos and understated on Logos.

### 3.1 Pathos — heuristic keyword extraction

`synesis-core/src/agents/pathos.rs:80-96`:

```rust
    async fn extract_intent(&self, query: &str) -> CoreResult<PathosIntent> {
        debug!("Extracting intent from query using {}", self.config.model);

        // Build the system prompt for intent extraction
        let _system_prompt = self.build_system_prompt();

        // In a full implementation, we would:
        // 1. Call the model with the system prompt and user query
        // 2. Parse the JSON response
        // 3. Validate the structure

        // For now, use heuristic analysis as placeholder
        let intent = self.heuristic_intent_extraction(query).await;

        Ok(intent)
    }
```

Note `let _system_prompt = …` — the prompt is built and **discarded**. The model field is a placeholder type (`synesis-core/src/agents/pathos.rs:28-37`): `// Placeholder for the actual model interface` / `struct ModelPlaceholder { name: String }`, and `initialize` only sets `ready = true` (`pathos.rs:64-76`, `// TODO: Load actual model via synesis-models`).

The heuristic itself (`pathos.rs:158-…`) is substring matching on a lowercased query:

```rust
    /// Heuristic intent extraction (placeholder for real model inference)
    /// This will be replaced once we integrate the actual model
    async fn heuristic_intent_extraction(&self, query: &str) -> PathosIntent {
        let query_lower = query.to_lowercase();

        // Detect query type
        let query_type = if query_lower.contains("create")
            || query_lower.contains("generate")
            || query_lower.contains("write")
            || query_lower.contains("make")
        {
            QueryType::Generate
        } else if … 
```

Expertise level, communication style and priority are likewise inferred from keyword presence (`pathos.rs:191-230`). This is a **bag-of-keywords classifier**, and it is the whole of Pathos.

### 3.2 Logos — a literal placeholder string

Logos is worse than "a placeholder": it never generates anything. `synesis-core/src/agents/logos.rs:374-394`:

```rust
    /// Generate solution using model
    #[instrument(skip(self, prompt))]
    async fn generate_solution(&self, prompt: &str) -> CoreResult<GeneratedSolution> {
        debug!("Generating solution");

        // TODO: Actually run through model
        // let (content, tokens) = self.model.generate_with_count(prompt).await?;
        //
        // For now, return a placeholder

        Ok(GeneratedSolution {
            content: format!(
                "[Solution generation not yet implemented]\n\nReceived prompt length: {} chars",
                prompt.len()
            ),
            reasoning: Some(
                "Placeholder reasoning - will be replaced with actual chain-of-thought".to_string(),
            ),
            tokens_used: 500, // Placeholder
        })
    }
```

The `prompt` it receives is fully built — a real RAG prompt with pathos framing, retrieved chunks and instructions (`logos.rs:299-372`) — and then thrown away. Supporting placeholders: the embedder is a SHA-256 hash spread over 384 dims (`logos.rs:154-176`, `// Placeholder: generate deterministic fake embedding based on query`); the vault search returns empty (`logos.rs:180-196`, `Ok(vec![])`); LoRA selection returns `None` (`logos.rs:282-297`).

So Logos = prompt construction + a fixed string. Its confidence is therefore *always* the base `0.5` plus zero bonuses (`logos.rs:397-445`) — `has_good_sources` requires a chunk with `relevance > 0.7`, and there are never any chunks.

### 3.3 Ethos — regex and substring checks

Ethos has no model field at all and no model placeholder; `initialize` is (`synesis-core/src/agents/ethos.rs:180-188`):

```rust
        // TODO: Load phi-3-mini-4k model via synesis-models
        // For now, mark as ready with placeholder model
        debug!("Model loading placeholder - phi-3-mini-4k will be integrated");
```

Its five checks are:

| Check | Implementation | File:line |
|---|---|---|
| Safety / veto | 14 hardcoded regexes (`rm -rf /`, `curl … \| sh`, fork bomb, credential patterns, …) | `ethos.rs:92-160` (list), `ethos.rs:296-330` (match) |
| Hardware | regex-extract "requires NGB" from the solution text; compare against `let max_vram_mb = 8192; // Placeholder - should come from hardware manifest` | `ethos.rs:334-343`, `ethos.rs:616-634` |
| Facts | match 5 literal overconfidence phrases ("will definitely succeed", "100% success rate", …) | `ethos.rs:375-406` |
| Code quality | `solution.contains("TODO")`, `contains("/home/")`, `contains("unwrap()")` | `ethos.rs:409-452` |
| Thermal | `let current_temp = 45.0; // Placeholder temperature in Celsius`, compared against 75 °C / 60 °C | `ethos.rs:455-489` |

Power limit is likewise hardcoded: `let max_power_watts = 30; // Placeholder` (`ethos.rs:357`).

The two "scope" switches are hardcoded to always-on (`ethos.rs:565-573`):

```rust
    fn should_check_hardware(&self, _manifest: &A2AManifest) -> bool {
        // TODO: Check manifest flags for hardware check requirement
        true // Always check for now
    }

    fn should_check_facts(&self, _manifest: &A2AManifest) -> bool {
        // TODO: Check manifest flags for fact-checking requirement
        true // Always check for now
    }
```

Ethos's confidence is a penalty accumulator, not a belief (`ethos.rs:508-519`): start `1.0`, subtract `0.3` per Error, `0.1` per Warning, `0.0` if any Critical.

### 3.4 What this means for compilation

| Mind | Implementation | Compiling it into weights compiles… |
|---|---|---|
| Pathos | keyword classifier | a bag-of-words router |
| Logos | a constant string | nothing; its prompt is discarded |
| Ethos | regex + substring checks | a fixed rule table (which *is* weight-shaped, and trivially so) |

`[inference]` The honest statement for the vision document is: **`synesis` does not contain a mind that can be compiled; it contains a scaffold whose mind-shaped parts are placeholders.** The load-bearing content of the harness is (a) the *plumbing* — manifest, rounds, veto precedence, weighted aggregate — and (b) the *rules* in Ethos. The plumbing is the part worth compiling; the "intelligence" is absent.

---

## 4. Hardware tiering

### 4.1 What exists, and it is generic

Real hardware detection and tiering lives in `synesis-models`, not in the agent path:

`synesis-models/src/hardware.rs:37-46`:

```rust
/// Tier thresholds for RAM (in GB)
const TIER_RAM_HIGH: u64 = 64;    // >= 64GB: Tier 4
const TIER_RAM_MID: u64 = 32;     // >= 32GB: Tier 3
const TIER_RAM_LOW: u64 = 16;     // >= 16GB: Tier 2

/// Tier thresholds for GPU VRAM (in GB)
const TIER_VRAM_HIGH: u64 = 24;   // >= 24GB: Tier 5
const TIER_VRAM_MID: u64 = 12;    // >= 12GB: Tier 4
const TIER_VRAM_LOW: u64 = 8;     // >= 8GB: Tier 3
const TIER_VRAM_MIN: u64 = 4;     // >= 4GB: Tier 2
```

`synesis-models/src/hardware.rs:692-719` computes `tier()` as the **max** of the RAM tier and the GPU-VRAM tier, over 5 levels. Detection is by shelling out to `nvidia-smi` / `rocm-smi` / `sysctl` / `df` (`hardware.rs:147-187`, `276-330`, and the module doc at `:5-12`).

**This is generic.** It knows NVIDIA, AMD, Apple and Intel; it has no notion of a Jetson SoC, unified memory, an NPU, a TDP budget, or a throttle temperature.

### 4.2 Jetson: Orin Nano, not Thor

The only Jetson artefact in the Rust workspace is a **profile**, not a code path — `synesis-models/src/manifest.rs:516-561`:

```rust
    /// Jetson Orin Nano profile - Edge device
    pub fn jetson_orin_nano() -> HardwareManifest {
        HardwareManifest {
            name: "jetson-orin-nano".to_string(),
            description: "NVIDIA Jetson Orin Nano (8GB unified memory)".to_string(),
            min_ram_bytes: 8 * 1024 * 1024 * 1024, // 8GB unified
            min_vram_bytes: 0,                     // Unified memory
```

with `gpu_layers: 99, // Full GPU offload for Jetson` (`manifest.rs:557`) and per-agent model recommendations: Pathos `phi-3-mini` Q4, Logos `llama-3.2-3b` Q4, Ethos `phi-3-mini` Q4, embeddings `bge-micro` F16 (`manifest.rs:521-556`).

Grepping the entire `crates/` tree for `jetson|thor|orin` returns **no** occurrence of "thor" or "AGX Thor" anywhere. `rust-toolchain.toml` lists `aarch64-unknown-linux-gnu` as a target, and `hardware.rs:225-228` adds `NEON` to the CPU feature list on aarch64 — that is the extent of ARM awareness.

The `synesis-manifests` repo (fetched read-only via `gh api`) holds the same idea as JSON. `jetson-orin-nano.json`:

```json
  "device": { "name": "NVIDIA Jetson Orin Nano", "vendor": "nvidia", "architecture": "aarch64" },
  "compute": { "gpu_type": "cuda", "compute_capability": "8.7", "tensor_cores": true, "npu_type": "jetson-npu" },
  "memory": { "vram_mb": 8192, "ram_recommended_mb": 8192, "unified_memory": true },
  "thermal": { "tdp_watts": 15, "throttle_temp_c": 85 }
```

with recommended models per agent (`phi-3-mini-4k-instruct` q4_k_m for pathos and ethos, `llama-3.2-3b-instruct` q4_k_m for logos, `bge-micro-v1.5` f16 for embeddings). **This is the closest thing in the estate to a Thor hardware manifest — and it is for Orin Nano, which is not our target.** The schema (`synesis-manifests/schema.json`) is a Draft-07 JSON Schema with a `device.architecture` enum of `x86_64 | aarch64 | arm64 | riscv64` and `compute.gpu_type` enum `cuda | rocm | metal | vulkan | none`; the thermal block has `tdp_watts` and `throttle_temp_c`, and there is **no** field for power mode, NPU scheduling, or fan/thermal-derating state.

### 4.3 The critical gap: Ethos does not use any of it

The tier machinery is in `synesis-models`; `synesis-core` depends on `synesis-models` (`synesis-core/Cargo.toml:13`), but **no agent ever calls it**. The only uses of `synesis_models` inside `synesis-core` are `From<ModelError>` conversions in `error.rs:284-303` and comments in `agents/logos.rs:74-75`.

Ethos's hardware check therefore uses **hardcoded** numbers (`ethos.rs:338`: `let max_vram_mb = 8192; // Placeholder - should come from hardware manifest`; `ethos.rs:357`: `let max_power_watts = 30; // Placeholder`; `ethos.rs:459`: `let current_temp = 45.0; // Placeholder temperature in Celsius`). The TODO comments say so explicitly.

Meanwhile the *actual* Jetson Orin Nano profile specifies **15 W TDP and 85 °C throttle** (`synesis-manifests/jetson-orin-nano.json`), and Ethos's check uses 30 W and a fixed 45 °C. **The hardware mind's supervision signal is a constant.**

### 4.4 Routing is a separate, token-length heuristic

`synesis-core/src/routing.rs` decides local-vs-cloud on query length and a complexity score (`routing.rs:67-90`, `max_local_tokens: 4096`, `complexity_threshold: 7`), with no hardware input at all. `[inference]` A device that cannot run the model locally is not consulted before escalation.

---

## 5. Buildability

### 5.1 The `privox` problem, confirmed and worse than reported

**Confirmed:** `privox` is a path dependency with no directory in the tree.

`Cargo.toml:97-98`:

```toml
# External crates (path dependencies during development)
privox = { path = "privox" }
```

and `Cargo.toml:11-18` lists it as **excluded** from the workspace:

```toml
exclude = [
    "privox",
    "tripartite-rs",
    "knowledge-vault",
    "usemeter",
]
```

Referencing manifests: `synesis-core/Cargo.toml:15-16` (`privox.workspace = true`), `synesis-cli/Cargo.toml:20-21`, `synesis-cloud/Cargo.toml:51` (`privox = { path = "../../privox" }`).

`cargo metadata` fails outright:

```
error: no matching package named `privox` found
location searched: /…/SuperInstance-synesis-59d7bc6/privox
required by package `synesis-cli v0.1.0 (…/crates/synesis-cli)`
```

### 5.2 The upstream dependency is an empty repository

`gh api repos/SuperInstance/privox` → `SuperInstance/privox`, *"PII/PHI redaction library for LLM pipelines (Rust)"*, `default_branch: main`, **`size: 0`**. And the git tree:

```
gh api repos/SuperInstance/privox/git/trees/main
{"message":"Git Repository is empty.","documentation_url":"…","status":"409"}
```

`git clone --depth 1 https://github.com/SuperInstance/privox.git` → `warning: You have cloned an empty repository.`

`[inference]` The dependency was deliberately split out of this workspace (STATUS.md: "`privox` → `SuperInstance/privox` (older standalone version of synesis-privacy)") and the split never completed. **The workspace as published cannot be built by anyone who does not already have a private copy of `privox`.**

### 5.3 It builds once the dependency is supplied

To answer "does it actually build", I substituted a local `privox` (the workspace's own `crates/synesis-privacy` sources, re-packaged under the name `privox` with a self-contained manifest — it is *excluded* from the workspace, so it cannot inherit `workspace = true` fields) and ran the build in the scratch copy.

| Command | Result |
|---|---|
| `cargo metadata --no-deps` (before shim) | **fails** — `no matching package named privox` |
| `cargo metadata` (after shim) | resolves, 343 packages locked |
| `cargo check --workspace` | **Finished `dev` profile in 4m 26s**, all 6 crates checked, no errors |
| `cargo test -p synesis-core --lib` | **92 passed; 0 failed** |

`cargo check --workspace` output (tail):

```
    Checking synesis-models v0.1.0 (…/crates/synesis-models)
    Checking privox v0.1.0 (…/privox)
    Checking synesis-core v0.1.0 (…/crates/synesis-core)
    Checking synesis-cloud v0.2.0 (…/crates/synesis-cloud)
    Checking synesis-privacy v0.1.0 (…/crates/synesis-privacy)
    Checking synesis-cli v0.1.0 (…/crates/synesis-cli)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 4m 26s
```

**So: the code compiles and its 92 unit tests pass.** The blocker is packaging, not correctness. `[unverified]` I did not attempt a release build or a full `--all-targets` check of the cloud integration tests; the `synesis-cloud` test suite needs network/Worker resources.

Scratch artefacts left in `.scratch/SuperInstance-synesis-59d7bc6/`: a `privox/` directory (the shim), `crates/synesis-core/tests/probe_{consensus,council,votes}.rs` (the probes of §2.3), plus `Cargo.lock` and `target/`. All confined to `.scratch/`; nothing under `crates/` was modified, and no tracked file was changed.

### 5.4 The tests do not cover the interesting path

The 92 passing tests include `consensus::tests::*` (24 tests) — but every one of them calls `engine.evaluate(&pathos, &logos, &ethos, round)` with **mock** `AgentOutput` values (`consensus/mod.rs:793-1210`). **No test calls `ConsensusEngine::run`.** `council::tests::*` do exercise `Council::process`, and pass. `[inference]` This is exactly why the broken consensus path survived: the consensus algorithm is tested as a pure function over three floats, while the *plumbing* that connects it to the agents is untested.

---

## 6. The persona canon

### 6.1 `synesis-agents`: Pathos → Logos → Ethos, veto last

Fetched read-only via `gh api` from `SuperInstance/synesis-agents` (repo description: *"Agent persona specifications: Pathos, Logos, Ethos — the tripartite council members"*), and cross-checked against the local clone at `research/_repos/synesis-agents`.

| | Pathos | Logos | Ethos |
|---|---|---|---|
| Agent Type | Intent Extraction (`PATHOS_AGENT.md:3`) | Logic Synthesis (`LOGOS_AGENT.md:3`) | Truth Verification (`ETHOS_AGENT.md:3`) |
| Primary Question | *"What is the true goal here?"* (`:5`) | *"How do we accomplish this?"* (`:5`) | *"Is this safe, accurate, and feasible?"* (`:5`) |
| Role | "the front-line translator between human intent and machine action" (`PATHOS_AGENT.md:9`) | "the technical workhorse of the system" (`LOGOS_AGENT.md:9`) | "the guardian of the system" (`ETHOS_AGENT.md:11`) |
| Decision rights | none stated; produces the A2A Manifest | none stated; produces the solution | **explicit veto** |
| Output | A2A Manifest (`PATHOS_AGENT.md:57-89`) | LogosResult (`LOGOS_AGENT.md:36-56`) | EthosResult (`ETHOS_AGENT.md:37-56`) |

**Veto power** — `ETHOS_AGENT.md:26`:

> **Ethos has veto power**. If Ethos says no, the response doesn't ship.

and `ETHOS_AGENT.md:20-24`:

> Ethos is the **trust guardian**. Without Ethos:
> - Hallucinations reach users
> - Code breaks hardware
> - Dangerous operations execute
> - The system loses credibility

**Ordering — Ethos is last.** Its declared inputs are the *outputs of the other two* (`ETHOS_AGENT.md:33-34`):

> - Solution from Logos
> - A2A Manifest from Pathos

And Logos declares it consumes Pathos's manifest (`LOGOS_AGENT.md:33`: `- A2A Manifest from Pathos`), while Logos describes the division of labour (`LOGOS_AGENT.md:26`):

> **The constraint**: Logos is expensive (largest model, most tokens). Pathos filters, Ethos verifies, but Logos does the heavy lifting.

and Pathos describes itself as a gate on cost, not on safety (`PATHOS_AGENT.md:20-21`):

> Pathos is the **efficiency guardian**. By accurately decoding intent:
> - Logos (expensive reasoning) only runs when truly needed

**So the canonical order is Pathos → Logos → Ethos, with Ethos holding a veto *after* a solution exists.** Ethos is a **post-hoc** check, not an upstream gate. This is confirmed by the *implementation* too, which is the stronger evidence: `council.rs:211-320` runs Pathos first (round 1 only), then Logos and Ethos-prefetch in parallel, then Ethos verification at `:318`, then evaluation at `:322`.

### 6.2 `tripartite-agent`: Ethos upstream

For contrast, `research/_repos/tripartite-agent/TRIPARTITE-AGENT.md:9` — *"Ethos — The Captain"* — and `:20`:

> The captain doesn't execute — the captain **filters**. Every user instruction passes through ethos before reaching logos or pathos. This is the human-in-the-loop layer.

`:97` gives the per-role model routing: `Ethos | Reasoning model (DeepSeek-R, GLM-5.1) | Needs to weigh constraints, assess risk, think holistically`.

### 6.3 Settling the conflict

**`research/sunset-ecosystem.md` is correct on this point** (see its §1.3(C)/(B) at `:233-240` and `:220-231`, and its correction #3 at `:740`): `tripartite-agent` puts Ethos upstream as a gate; `synesis-agents` puts Ethos last with veto. Both are confirmed from the primary sources.

Which one does `synesis` — the artefact we are actually compiling — implement? **The `synesis-agents` ordering**, unambiguously: the code runs Pathos → Logos → Ethos and the veto is evaluated *after* Logos has produced a solution. `synesis` therefore cannot be a source for an upstream-Ethos design; if we want Ethos upstream, that is **new work**, not a compilation.

**But there is a wrinkle worth stating.** `synesis`'s own Ethos is *hardware-aware* — its declared domain includes hardware constraints (`ETHOS_AGENT.md:4`: "Ground truth, safety, and hardware constraints"), and its Rust implementation checks VRAM, power and thermal limits. So in `synesis`, Ethos is simultaneously the *user-facing truth guardian* and the *only hardware-aware mind*. That is the opposite of the vision document's mapping (hardware-centric = Pathos, user-centric = Ethos) and is the same inversion `research/sunset-ecosystem.md` correction #1 (`:736`) already identified from the other repos: **Ethos=hardware, Logos=application, Pathos=user**.

`[inference]` This is the single most useful thing `synesis` contributes to Tripartite-LFM's naming: `synesis` is *code* evidence for the corrected mapping. Its Pathos is the human-intent mind (user-centric), its Logos is the solution-synthesis mind (application-centric), and its Ethos is the only mind that touches hardware, power and thermals (hardware-centric) — even though it also holds the veto and the truth-checking. So `synesis`'s Ethos is a **blend** of the vision's hardware-centric and user-centric minds, split across one agent. A compiled Tripartite-LFM must either split Ethos or accept that one mind serves two of our three objectives.

---

## 7. Corrections to our assumptions

### 7.1 Mapped to `research/claim-survival-ledger.md`

| Ledger row | Claim | Verdict from `synesis` | Evidence |
|---|---|---|---|
| **2.1** | The three minds can be treated as forecasters scored under a strictly proper rule | **DIES for synesis.** `synesis` scores *confidence*, not forecasts: no forecast is issued before an engagement, and nothing is scored against an outcome. The scoring rule is a weighted sum of three self-reported confidences. The row's kill-condition — *"no repo scores a forecast; the triad only votes on confidence"* — is met verbatim: `consensus/mod.rs:432-437` (aggregate = weighted confidence), and `pathos.rs:565` / `logos.rs:545` (`vote: None`). Grepping `synesis-core` for `forecast|proper scoring|Brier|calibrat` returns nothing. | `consensus/mod.rs:432-437`, `432-437`; `agents/pathos.rs:565`, `agents/logos.rs:545` |
| **2.4** | The corpus supplies the cost model and L0–L3 ladder; or synesis tiering supersedes it | **NARROWS — partly superseded, partly not.** `synesis-models` has real hardware detection and a 1–5 tier from RAM/VRAM (`hardware.rs:692-719`) and `synesis-manifests` has a per-device JSON manifest with per-agent model recommendations and thermal limits (`jetson-orin-nano.json`). That is the real mechanism the ledger predicted. **But** it is generic (no Thor, no unified-memory awareness in code, no TDP/NPU/derating fields), and it is **not wired into the agent path** — Ethos uses hardcoded `8192` MB / `30` W / `45.0` °C (`ethos.rs:338,357,459`). So the paper's cost model is *not* the fallback; neither is the real tiering, because the mind never reads it. | `synesis-models/src/hardware.rs:37-46,692-719`; `synesis-models/src/manifest.rs:516-561`; `synesis-core/src/agents/ethos.rs:338,357,459` |
| **2.5** | The tile algebra is bookkeeping; the observe→induce→crystallise→route loop is what compiles | **DIES for synesis.** There is no such loop in `synesis`. No pattern induction, no crystallisation, no specialist routing, no outcome recording, no re-weighting. What exists in its place is Pathos's keyword classifier (`pathos.rs:158-…`) and Logos's empty vault (`logos.rs:180-196`). The row's kill-condition — *"the loop is as stubbed as the distillation pipeline"* — **holds for synesis as well**. | `agents/pathos.rs:158-186`; `agents/logos.rs:180-196` |
| **2.6** | The corpus has never run its own pipeline — no loss function, stub training bodies | **HOLDS, and `synesis` strengthens it.** `synesis` has no model at all, hence no loss function, no training loop, no gradient path. All three agents are heuristics. There is nothing here that could overturn §2.6 — and nothing here that could support it either, because `synesis` is not a training system. | §3.1–§3.3 above |
| **2.11** | The triad vocabulary is not in the corpus | **NARROWS as the ledger predicted, and `synesis` is the strongest case.** The triad pervades *code* (`synesis-core/src/agents/{pathos,logos,ethos}.rs`, `consensus/mod.rs`, `council.rs`), *persona docs* (`synesis-agents/*_AGENT.md`), and *sibling repos* (`tripartite-agent`, `Equipment-Consensus-Engine`). The honest revision stands: **absent from the papers, pervasive in the code.** | `agents/{pathos,logos,ethos}.rs`; `research/_repos/synesis-agents/*.md` |
| **2.13** | Frozen weights are δ = 0, so a compiled model needs a live non-crystallised channel | **NARROWS.** In `synesis` the "weights" are the fixed constants `0.25/0.45/0.30` and the threshold `0.85` — frozen in the literal sense, and configurable only by editing config. But the agents' confidences *do* vary at runtime with the input (Pathos' keyword classifier, Ethos' constraint count). So there is a live channel at the level of *scalar confidences*, though no learning rule anywhere updates them. | `consensus/mod.rs:108-134`; `agents/pathos.rs:476-503`; `agents/ethos.rs:508-519` |

Rows **2.7, 2.8, 2.10, 2.12** are untouched by `synesis` — they concern `constraint-native-papers`, `plato-papers` and `papers-core`, and no `synesis` file bears on them.

### 7.2 Corrections not in the ledger

These are new, and they arise because `synesis` turned out to be a *scaffold*, not a harness.

1. **"The consensus algorithm is the artefact we compile" is true; "the harness computes consensus" is false.** The algorithm is real, tested, and configurable — and the code that *runs* it is a stub that returns a hardcoded string (`ask.rs:157-172`). Compiling `synesis` into weights would compile a voting rule with nothing to vote on.
2. **The Ethos gate in the consensus path is not "dead" — the path is dead.** `Ethos::verify` *errors* when `logos_response` is `None` (`ethos.rs:229-231`), so `ConsensusEngine::run` returns `Err` before any evaluation happens (§2.3). A "dead gate" would be a bypass; this is a crash.
3. **Only one of the two paths works, and it reports failure as success.** `Council::process` returns `Ok` with a partial result when consensus is not reached (`council.rs:363-384`) — observed `agg=0.7375` against a `0.85` threshold, delivered as a success.
4. **Feedback is write-only.** `manifest.add_feedback` is called (`consensus/mod.rs:419`) but no agent reads `manifest.feedback`; `next_round` also *clears* `logos_response` (`manifest.rs:141`). The revision loop re-runs identical inputs. `[inference]` With a real model that read feedback, this would be the natural place for the "burn down continuously" mechanism in VISION §2.1 to live; today it is inert.
5. **The confidence scales are not commensurable.** Pathos' confidence is a keyword-classifier score, Logos' is a constant `0.5` (its vault is empty and can never be otherwise), and Ethos' is `1.0` minus constraint penalties. A weighted average of three numbers produced by three unrelated heuristics is not a consensus measure, and the `0.85` threshold has no calibration behind it — it is a literal in two files (`consensus/mod.rs:111`, `config.rs:178`).
6. **Pathos and Logos do not vote; only Ethos builds a `ConsensusVote`** (`pathos.rs:565`, `logos.rs:545`, `ethos.rs:670-673`). The `Votes` struct in the outcome is a re-packaging of three floats.
7. **Hardware tiering exists but is disconnected from the mind that would use it.** `synesis-models` can produce a tier; `synesis-core` depends on `synesis-models`; no agent calls it. The Ethos hardware check is `max_vram_mb = 8192` hardcoded, while the actual Jetson profile says 8 GB unified / 15 W / 85 °C. **The hardware mind's supervision signal is currently a constant.** This is the single clearest gap for Tripartite-LFM to fill: the tier must be *fed into* the hardware check, and the check's output must be a *measurement*, not a lookup.
8. **No Thor anywhere.** `synesis` has a Jetson **Orin Nano** profile and an `aarch64` toolchain target; `synesis-manifests` has Orin Nano JSON. The AGX Thor manifest must be authored, and the schema has no fields for power mode, NPU scheduling, or thermal derating.
9. **`privox` cannot be obtained from upstream** — the repo is empty (HTTP 409). Any build of `synesis` requires a private copy. This is a licensing/provenance risk for a project whose premise is to compile the harness.
10. **`synesis` supports the *corrected* triad mapping** (Ethos=hardware, Logos=application, Pathos=user), not the vision document's — but its Ethos also holds the veto and truth-checking, so it is a blend of two of our three minds.

### 7.3 What survives, and what the vision document should now say

- **Survives:** the triad vocabulary is pervasive in code; the weighted-aggregate-with-threshold mechanism is real and well-specified; the veto precedence is a genuine three-tier rule (veto > threshold > rounds) worth compiling; the manifest/round/feedback loop is a clean protocol skeleton; the hardware tiering concept is real and portable.
- **Does not survive:** any claim that `synesis` demonstrates a working three-mind consensus, that its Ethos gate is live in the consensus path, that its minds are models, that its hardware mind observes the machine, or that the harness runs at all in its shipped form.

---

## Appendix A: files read

**`SuperInstance/synesis`** (`.scratch/SuperInstance-synesis-59d7bc6`, verified byte-identical to upstream `main` by blob SHA):
`Cargo.toml`, `rust-toolchain.toml`, `STATUS.md`, `README.md`;
`crates/synesis-core/src/consensus/mod.rs` (full, 1,130+ lines incl. tests), `crates/synesis-core/src/council.rs`, `crates/synesis-core/src/manifest.rs`, `crates/synesis-core/src/routing.rs`, `crates/synesis-core/src/error.rs`, `crates/synesis-core/src/lib.rs`, `crates/synesis-core/src/metrics.rs`, `crates/synesis-core/src/Cargo.toml`;
`crates/synesis-core/src/agents/pathos.rs`, `crates/synesis-core/src/agents/logos.rs`, `crates/synesis-core/src/agents/ethos.rs`, `crates/synesis-core/src/agents/mod.rs`;
`crates/synesis-models/src/hardware.rs`, `crates/synesis-models/src/manifest.rs`;
`crates/synesis-cli/src/commands/ask.rs`, `crates/synesis-cli/src/config.rs`, `crates/synesis-cli/src/main.rs`, `crates/synesis-cli/src/display.rs`, `crates/synesis-cli/src/Cargo.toml`.

**`SuperInstance/synesis-agents`** (read-only via `gh api`; local clone `research/_repos/synesis-agents`): `ETHOS_AGENT.md`, `PATHOS_AGENT.md`, `LOGOS_AGENT.md`, `STATUS.md`.

**`SuperInstance/synesis-manifests`** (read-only via `gh api`): `jetson-orin-nano.json`, `schema.json`, `MANIFEST_SUMMARY.md`, `README.md`.

**`SuperInstance/privox`** (read-only via `gh api`): repo metadata + git tree (empty).

**Local repo files:** `research/sunset-ecosystem.md` (§1.3(B),(C); §6.1; §7 corrections #1, #3), `research/claim-survival-ledger.md` (full), `TRIPARTITE-LFM-VISION.md` (§2), `research/_repos/tripartite-agent/TRIPARTITE-AGENT.md`.

## Appendix B: commands used

```
# provenance
git hash-object <file>                     # local blob SHA
gh api repos/SuperInstance/synesis/contents/<file> --jq '.sha'   # upstream blob SHA
gh api repos/SuperInstance/privox --jq '.size'
gh api repos/SuperInstance/privox/git/trees/main
git clone --depth 1 https://github.com/SuperInstance/privox.git .scratch/SuperInstance-privox

# code inspection
grep -rn 'logos_response|set_logos_result|pathos_framing|verdict' crates/
grep -rn 'jetson|thor|orin|nvidia|aarch64|cuda' crates/
grep -rn 'Council::|ConsensusEngine::' crates/synesis-cli
grep -rn 'forecast|proper scoring|Brier|calibrat' crates/synesis-core/src

# build
cargo metadata --format-version 1        # fails: no matching package named privox
cargo metadata --offline                  # fails on the shim's workspace inheritance
cargo check --workspace                  # Finished dev profile in 4m 26s
cargo test -p synesis-core --lib         # 92 passed; 0 failed
cargo test -p synesis-core --test probe_consensus -- --nocapture   # PROBE_RESULT=Err …
cargo test -p synesis-core --test probe_council    -- --nocapture   # PROBE_COUNCIL=Ok …
cargo test -p synesis-core --test probe_votes      -- --nocapture   # PROBE_VOTES …
```

## Appendix C: honesty notes

- **No remote object was created, modified, pushed or deleted.** All GitHub access was `gh api` reads and one `git clone` of an empty repo.
- All writes were confined to `/home/proart/projects/tripartite-lfm/`: this report, and inside `.scratch/SuperInstance-synesis-59d7bc6/` a `privox/` shim, three probe test files, `Cargo.lock` and `target/`. **No tracked file in the `synesis` tree was modified** (blob SHAs re-verified after the build).
- `[unverified]` I did not run a release build, the `synesis-cloud` integration tests (they need Worker/network resources), or any code outside `synesis-core`/`synesis-models`/`synesis-cli`.
- `[unverified]` I did not verify whether the `synesis-agents` persona docs were ever implemented by the Rust code; the correspondence is close (Ethos veto ↔ `Verdict::Veto`, A2A Manifest ↔ `A2AManifest`, LogosResult ↔ `AgentOutput`), but the docs describe a `LocalModel`/`VectorStore`/`FactChecker` that the Rust does not have.
- `[unverified]` The claim that `SuperInstance/privox` "was deliberately split out and never completed" is inference from STATUS.md and the empty repo; I did not find an issue or commit explaining it.
- The `synesis-research` scratch tree at `.scratch/SuperInstance-synesis-research-d3a1861` is **not** related to `synesis`: its `STATUS.md` identifies it as *"Slice-of-Life Archive Snapshot"* — *"an archived snapshot of the `research` directory from the SuperInstance `claudeSuperInstance` workspace"*, 58 planned Rust crates (`actor-rs`, `allocator-rs`, … `zkp-rs`) that *"were never built - the designs are the artifact"*. Its git remote is `superinstance/tripartite-lfm` (it is a copy of this project's own history, not an upstream clone). **It contains no consensus implementation and is not evidence for or against `synesis`.**

