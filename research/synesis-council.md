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

