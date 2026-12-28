# Pillar 1 — Separation of powers, deliberative consensus, baton handoffs, closed-loop control

**Scout:** Explore (read-only) · **Date:** 2026-12-28 · **Target:** Tripartite-LFM design doc
**Sources:** `SuperInstance/*` GitHub repos (read via `gh` API / shallow clone), inventory at
`research/inventory-full.jsonl` (5,539 repos). All paths below are repo-relative.
Every formula, constant and struct name was read from source; anything not read is marked **unverified**.

---

## 0. Repo map, lineage and gaps

The named "tripartite" repos are **one codebase at three stages**, not three designs:

| Repo | What it actually is | Evidence |
|---|---|---|
| `tripartite-rs` | The Synesis monorepo (crate names `synesis-core`, `synesis-cli`, `synesis-cloud`, `synesis-knowledge`, `synesis-models`, `synesis-privacy`). README badge points at `SuperInstance/Tripartite1`. | `tripartite-rs` tree → `crates/synesis-*`; README badge URL `SuperInstance/Tripartite1` |
| `Tripartite1` | Same crate layout (`crates/synesis-core/src/consensus/mod.rs` etc.) — README badge points at itself | tree listing |
| `synesis` | Same layout again, most recently pushed (2026-12-26) | `synesis/crates/synesis-core/src/consensus/mod.rs` |
| `tripartite-rs-archive` | The **extracted, generic** consensus crate (`ConsensusEngine<P,L,E>` over an `Agent` trait) — the origin of `synesis-core`'s engine | `tripartite-rs-archive/src/consensus.rs`, `src/agent.rs`, `src/manifest.rs` |
| `synesis-agents`, `synesis-prompts`, `synesis-tools`, `synesis-benches`, `synesis-architecture`, `synesis-examples`, `synesis-research`, `synesis-manifests` | Spec/prompt/bench satellite repos of the workspace | file listings |
| `tripartite-room` | Architectural doc: three innate agents per PLATO room | `tripartite-room/TRIPARTITE-ROOM-ARCHITECTURE.md` |
| `tripartite-agent` | Conceptual doc: Tripartite Agent Model (Ethos/Logos/Pathos) | `tripartite-agent/TRIPARTITE-AGENT.md` |

**Gaps found (report to parent):**
- `Pincher` — **does not exist** in the inventory (not owned). (`the-rotation/README.md` links to `SuperInstance/pincher`; that repo is absent.)
- `synesis-prompts/WORKER_PROMPTS.md` and `REVIEW_PROMPTS.md` are **0 bytes** (empty). The council prompts therefore live only in `synesis-agents/*.md` and `synesis-core/src/agents/*.rs`.
- `tripartite-rs-archive` and `synesis-core` implement the **same algorithm with identical constants** (0.25/0.45/0.30, threshold 0.85, max_rounds 3) — the archive is the extraction, the workspace is the product.
- Unnamed-but-relevant repos found by inventory grep and read here: `holonomy-48-bridge`, `holonomy-consensus`, `zhc-consensus`, `consensus-weave`, `court`, `consensus-protocol`, `cuda-consensus`, `cuda-deliberation`, `cuda-a2a`, `flux-trust`, `Equipment-Consensus-Engine-PHP`, `flux-telepathy`, `plato-i2i-dcs`, `plato-dcs`, `flux-lucid`, `openmind-conductor`, `agent-handoff`, `self-assembly`.

---

## 1. Exact role boundaries of Pathos / Logos / Ethos

Two independent specifications exist and they **disagree** (see §8).

### 1a. Synesis / `tripartite-rs-archive` specification (the operative one)

Source: `synesis-agents/PATHOS_AGENT.md`, `LOGOS_AGENT.md`, `ETHOS_AGENT.md`;
implementation `synesis/crates/synesis-core/src/agents/{pathos,logos,ethos}.rs`.

**PATHOS — intent extraction.** Header: *"Agent Type: Intent Extraction … Primary Question: ‘What is the true goal here?’"*
Input: raw user prompt + project context + hardware manifest.
Output contract `A2AManifest` (exact fields, from `PATHOS_AGENT.md`):
```typescript
interface A2AManifest {
  id: string; timestamp: number;
  intent: { telos: string; query_type: 'generate'|'analyze'|'transform'|'verify'|'explain';
            constraints: string[]; priority: 'speed'|'quality'|'cost' };
  persona: { expertise_level: 'novice'|'intermediate'|'expert';
             communication_style: 'formal'|'casual'|'technical'; known_preferences: string[] };
  context_hints: { relevant_files: string[]; related_queries: string[]; domain: string };
  verification_scope: { check_facts: boolean; check_hardware: boolean; check_safety: boolean };
}
```
Confidence heuristic (verbatim from spec):
```rust
if original_prompt.split_whitespace().count() < 5 { confidence -= 0.15; }
if manifest.intent.query_type == "generate" && manifest.intent.constraints.is_empty() { confidence -= 0.10; }
if !manifest.context_hints.domain.is_empty() { confidence += 0.05; }
if manifest.intent.telos.len() > 200 { confidence -= 0.10; }
confidence.clamp(0.0, 1.0)
```
Boundary note: Pathos is the *cost gate* — *"Logos (expensive reasoning) only runs when truly needed"*.

**LOGOS — logic synthesis.** *"Agent Type: Logic Synthesis … Primary Question: ‘How do we accomplish this?’"*
Input: A2A Manifest + vector DB + LoRA store. Output `LogosResult`:
```typescript
interface LogosResult { solution: string; confidence: number; sources: Source[];
                      reasoning_path?: string; token_count: number; }
interface Source { id: string; type: 'vector'|'file'|'lora'|'base_knowledge';
                   relevance_score: number; snippet?: string; }
```
Model: `llama-3.2-8b` (largest). LoRA selection falls back exact-domain → parent-domain → base
(`react|vue|angular → web_development`, `pytorch|tensorflow → machine_learning`, `postgresql|mongodb → databases`, else `general`).
RAG chunking: code files by function/class, markdown by heading, default sliding window 500/50.

**ETHOS — truth verification + veto.** *"Agent Type: Truth Verification … Primary Question: ‘Is this safe, accurate, and feasible?’"*
Explicit power statement: **"Ethos has veto power. If Ethos says no, the response doesn't ship."**
Input: Logos solution + A2A Manifest + hardware manifest + fact-check sources.
Output `EthosResult`:
```typescript
interface EthosResult { verdict: 'approved'|'needs_revision'|'veto'; confidence: number;
                       constraints: Constraint[]; feedback: string; }
interface Constraint { type: 'fact'|'hardware'|'safety'|'quality';
                       severity: 'warning'|'error'|'critical';
                       description: string; source?: string; suggestion?: string; }
```
Verdict law (verbatim):
```rust
if constraints.iter().any(|c| c.severity == Severity::Critical) { return Verdict::Veto; }
if constraints.iter().any(|c| c.severity == Severity::Error)    { return Verdict::NeedsRevision; }
Verdict::Approved   // only warnings
```
Hardware checks quote real limits: `mem_req > hardware.limits.max_vram_mb` → Error;
`max_power_watts < 25` for `max_power` → Warning; `current_temp > 75.0` with "intensive" → Warning.
Model: `phi-3-mini-4k`, temperature 0.3.
Implementation `synesis-core/src/agents/ethos.rs` adds a **deterministic pre-veto layer**: `VetoPattern{pattern: Regex, description, category}` with categories `FileSystem, Credential, Network, System, Thermal`, plus `EthosPrefetchData{safety_constraints, hardware_constraints, contains_code, contains_secrets}` prefetched in parallel with Logos.

### 1b. PLATO-room specification (matches the project brief)

`tripartite-room/TRIPARTITE-ROOM-ARCHITECTURE.md`:
| Agent | Archetype | Core Question | Brief's slot |
|---|---|---|---|
| **Ground Truth** | The Physicist | "What IS the state of this system, physically?" | **Logos** = physics/ground truth |
| **Constraint Satisfaction** | The Engineer | "Are all constraints satisfied RIGHT NOW?" | **Ethos** = constraint/engineer |
| **Communication** | The Diplomat | "Who needs to know what, and how do I tell them?" | **Pathos** = intent/context/diplomat |
These three are declared **innate** — "emerge from the room's physics, not from assignment or configuration" — i.e. a per-device instantiation, which is the strongest existing argument for compiling them into *weights* rather than running three models.

### 1c. PHP consensus port — domain-conditional weights

`Equipment-Consensus-Engine-PHP/src/PerspectiveType.php`:
```php
case PATHOS = 'pathos';  // 'Pathos (Emotional/Intent)'
case LOGOS  = 'logos';   // 'Logos (Logical/Reason)'
case ETHOS  = 'ethos';   // 'Ethos (Ethical/Truth)'
```
10 domains (`factual, emotional, sensitive, creative, balanced, technical, social, business, personal, maritime`) each with its own weight triple — see §2.

---
## 2. Weighted consensus — exact structures, algorithm, tie-breaks, escalation

### 2a. The canonical engine (synesis/crates/synesis-core/src/consensus/mod.rs; archived twin tripartite-rs-archive/src/consensus.rs)

Data structures (verbatim):
~~~rust
pub struct ConsensusConfig { pub threshold: f32, pub max_rounds: u8, pub weights: AgentWeights }
// Default: threshold 0.85, max_rounds 3
pub struct AgentWeights { pub pathos: f32, pub logos: f32, pub ethos: f32 }
// Default: pathos 0.25, logos 0.45, ethos 0.30   (sums to 1.0; test asserts |sum-1|<1e-3)
pub struct Votes { pub pathos: f32, pub logos: f32, pub ethos: f32 }
pub enum Verdict { Approved, NeedsRevision, Veto }
pub enum ConsensusResult {
  Reached    { aggregate_confidence: f32, round: u8, votes: Votes },
  NotReached { aggregate_confidence: f32, rounds_attempted: u8, votes: Votes },
  NeedsRevision { aggregate_confidence: f32, round: u8, feedback: String },
  Vetoed     { reason: String, round: u8 },
}
pub struct ConsensusOutcome { result, content, reasoning, pathos_response, logos_response,
                              ethos_response, total_duration_ms, redaction_stats }
~~~

Algorithm, verbatim:
~~~rust
pub fn calculate_aggregate(&self, pathos: f32, logos: f32, ethos: f32) -> f32 {
    (pathos * weights.pathos) + (logos * weights.logos) + (ethos * weights.ethos)
}
~~~
evaluate(pathos, logos, ethos, round):
1. **Veto short-circuit** — read ethos.metadata["verdict"]; if it deserialises to Verdict::Veto -> ConsensusResult::Vetoed{ reason: ethos.content, round } (returns *before* any aggregation).
2. aggregate = calculate_aggregate(...).
3. aggregate >= threshold -> Reached.
4. else round >= max_rounds -> NotReached (rounds_attempted = round).
5. else -> NeedsRevision{ feedback } and loop continues: manifest.add_feedback(feedback); manifest.next_round().

**Tie-break rule** (generate_feedback): the engine finds min_confidence over the three agents and emits a feedback clause for *every* agent whose confidence equals that minimum (ties are not broken — all tied agents are named, e.g. "Pathos is uncertain about the intent. ... Logos needs more context ..."). There is **no tie-break in the aggregate itself** — weights are fixed constants, not learned, and there is no quorum, no vote-count, and no per-agent router prior.

**Escalation path**: the only escalation is the round loop (NeedsRevision -> re-run all three with feedback appended to A2AManifest.feedback) up to max_rounds; on exhaustion the outcome is NotReached **but the Logos content is still returned** (content: logos_response.content.clone()) — i.e. failure is non-blocking; only a *veto* is blocking.

**Ordering / parallelism** (synesis-core/src/council.rs): Pathos runs **first and only in round 1**; rounds >= 2 replay manifest.pathos_framing / pathos_confidence (tokens_used 0, latency 0). Logos and Ethos-prefetch run concurrently via tokio::join!; Ethos *verification* runs after Logos. Model defaults: Pathos phi-3-mini (T 0.7, 1024 tok), Logos llama-3.2-8b (T 0.7, 2048 tok), Ethos mistral-7b-instruct (T 0.3, 1024 tok).

**Inter-round state carrier** (src/manifest.rs, A2AManifest): id, session_id, query, redacted_query, history: Vec<ConversationTurn>, pathos_framing, pathos_confidence, logos_response, logos_confidence, ethos_verification, ethos_confidence, round: u8, feedback: Vec<String>, metadata, created_at, updated_at, flags{emergency_stop, privacy_enabled, additional}.

### 2b. Quorum/veto variants elsewhere (useful as router priors)

- consensus-weave/consensus_weave/weave.py: Ballot{proposal_id, description, created_at, quorum=2, threshold=0.6, veto_power: Set[str]}; Vote{agent_id, vote: AGREE|DISAGREE|VETO|ABSTAIN, weight=1.0, reason}; ConsensusResult{passed, agree_count, disagree_count, veto_count, abstain_count, weighted_score, threshold, voters}. Weighted score = agree weight / total weight of {agree, disagree} (abstain excluded from the denominator). A VETO by an agent in veto_power returns immediately with passed=false.
- cuda-deliberation/src/lib.rs: ProposalState{Proposed, UnderConsideration, Accepted, Rejected, Forfeited, Expired}; Proposal{id,title,description,proposer,state,confidence,votes_for: Vec<(VesselId,Confidence)>, votes_against, abstentions, round, created_at, resolved_at}; consensus_ratio() = votes_for/total_votes (0.5 if no votes); engine constructed as DeliberationEngine::new(0.3) — the **forfeit gap threshold**.
- cuda-consensus/src/lib.rs: Proposal{required_majority: f64 = 0.5, votes: HashMap<String,Vote>, deadline_ms, status}; Vote{voter, option_id, weight, confidence, timestamp}; ConsensusResult{winner, agreement, participation, quorum_met, status}; 3f+1 Byzantine tolerance; Raft-like AgentRole{Follower,Candidate,Leader} + Term.
- court/README.md: "Proposals ... Voting (weighted by expertise: ELO, tile count) ... **Constitution** — immutable rules that override all votes."
- Equipment-Consensus-Engine-PHP/src/WeightCalculator.php: per-domain WeightProfile{pathosWeight, logosWeight, ethosWeight, domain, description, adjustmentRules}, e.g. FACTUAL 0.15/0.60/0.25, EMOTIONAL 0.50/0.20/0.30, SENSITIVE 0.30/0.25/0.45, CREATIVE 0.40/0.30/0.30, BALANCED 0.333/0.334/0.333, TECHNICAL 0.10/0.70/0.20, SOCIAL 0.40/0.25/0.35, BUSINESS 0.25/0.45/0.30; plus WeightAdjustmentRule{name, condition, perspective, adjustment, priority} (content-conditioned reweighting, e.g. "Content contains statistical data" -> logos +0.1, priority 10). ConflictResolution::selectStrategy: weighted score > 0.7 -> WEIGHTED_VOTING; CRITICAL -> DELIBERATION_EXTENSION; HIGH -> COMPROMISE; MEDIUM -> REFRAMING.

---

## 3. Baton handoff — schemas, lifecycle, what is serialized

Three distinct baton lineages exist; they are **not** interchangeable.

### 3a. Session baton (baton-protocol/baton_protocol/core.py) — 3 sections, flat
~~~python
state: dict[str, str|int|bool]   # flat facts the next agent must know (primitives only)
next:  list[str]                 # ordered actions
meta:  { lessons: list[str], warnings: list[str],
         agent: str, date: str (ISO-8601), ttl: int (hours, default 168) }
~~~
API: add_state (rejects dict/list values), add_next(action, priority=1-indexed), add_lesson, add_warning, stamp(agent, ttl_hours=168), write/read (YAML, JSON fallback), validate() (requires non-empty next, meta.agent, meta.date, positive int ttl), age_hours(), is_stale(). CLI exit code 2 on stale -> usable as a CI gate. Design rule quoted: "A baton with one item in next[] is a directive." **No confidence field.** Trust is carried as *lessons/warnings text*, not numbers.

### 3b. Generational baton (Baton/src/baton/) — lessons with confidence + expiry
~~~python
@dataclass
class Lesson:
    content: str; confidence: float; source: str   # experiment|feedback|failure|pattern|fence_trigger
    environment_context: dict[str, Any]
    expiry_assessment: ExpiryAssessment  # UNEVALUATED|ACTIVE|STALE|EXPIRED
    lesson_type: LessonType              # TIMELESS|TEMPORAL|DEPRECATED
    learned_at: str; tags: list[str]
~~~
is_actionable requires ACTIVE **and** confidence >= 0.3. EnvironmentSnapshot{runtime_version, model_family, task_domain, conservation_version, api_versions, rate_limits, capabilities, snapshot_at}.
Validator.validate (verbatim logic): 0 environment changes -> ACTIVE; **1 change -> STALE and confidence *= 0.5**; **>=2 changes -> EXPIRED and confidence *= 0.1**; a TIMELESS lesson is STALE only if it is a fence_trigger and the conservation version changed. Type inference (AutoBaton): fence triggers -> TIMELESS, failures -> TEMPORAL, patterns/feedback -> TIMELESS unless versioned context.
**This is the confidence carry-over mechanism across a handoff**: a scalar per lesson, decayed by environment drift.

### 3c. Work baton (purplepincher-baton/purplepincher_baton/baton.py) — full lifecycle
~~~python
class BatonState(Enum): CREATED, HELD, PASSED, ACKNOWLEDGED, COMPLETED, DROPPED, TIMED_OUT
@dataclass
class Baton:
    payload: Any; sender: str; receiver: str|None
    id: str            # uuid4().hex[:12]
    state: BatonState; created_at: float; updated_at: float
    timeout_seconds: float|None; metadata: dict; parent_id: str|None
    history: list[tuple[str, float, BatonState]]   # (agent, ts, state) per transition
~~~
Transitions: pass_to (illegal from COMPLETED/DROPPED/TIMED_OUT), acknowledge (only from PASSED), hold, complete, drop(reason -> metadata["drop_reason"]), check_timeout (elapsed > timeout_seconds -> TIMED_OUT), is_terminal, age, idle, fork(new_receiver) (child keeps payload/timeout/metadata, sets parent_id).

### 3d. Fleet I2I baton (baton-system/tools/baton-create.sh) — wire format v2.0
~~~json
{ "type": "I2I:<TYPE>", "version": "2.0", "from": "...", "to": "...",
  "timestamp": "2026-06-16T...Z",
  "shard": { "artifacts": {}, "reasoning": [], "blockers": [] },
  "integrity": "<sha256 of shard>" }
~~~
Valid types: TASK STATUS CHECKPOINT BLOCKER DELIVERABLE BOTTLE ACK SYNTHESIS CHALLENGE SESSION SPLINE. Files land in $I2I_VESSEL/bottles/ and the system bottles/.

### 3e. What a baton carries in the closed loop (the-rotation/FRAMEWORK.md, "The baton system")
> "Every baton carries: 1. Sender's current confidence vector (for this receiver) 2. Sender's current compression ratio for this receiver 3. Receiver's last reported cycle_error 4. A flag: 'This baton triggers a Rotation on receipt' (for teacher-student cases)"

Compression model: compression_ratio = payload_size / action_complexity; shell tiers Jetson (chord+inversion, 100:1) -> Pi (chord shape, 20:1) -> ESP32 (raw notes, 1:1) -> Arduino (binary register writes, 0.1:1); ratio emerges from shell fingerprint, **confidence history**, latency budget, available energy (baton-system/research/multi-shell-cognition.md).
Other baton repos: Baton (CLI baton init|record|record-failure|record-pattern|check-expiry|bootstrap|handoff|stats|export; handoff report prints "Lessons carried: 3 / stale: 1 / dropped: 0 / Survival rate: 75%"), flux-baton (Python, "federated marching band model"), baton-ai (Cloudflare KV, 10 KB/entry cap), baton-skill (proactive handoff at ~70-80 % token usage), purplepincher-baton (PLATO-room manuals; plato-rooms/, baton/CONTEXT-REFERENCE.md).

**Trust scoring for handoff** (flux-trust/README.md): explicit retraction — "There is no Bayesian inference here — earlier crate documentation said 'Bayesian updates'; that claim was wrong and is withdrawn." Defaults: positive weight 0.1, negative weight 0.3, max_trust 0.95, decay 0.01/hour (half-life ~ 69 h), trusted threshold 0.6; revoke pins -1.0 permanently, no un-revoke; unknown agent scores -1.0.

---
## 4. the-rotation — the five-layer closed loop

Two sources: the spec (the-rotation/FRAMEWORK.md, 251 lines) and the Rust crates
(the-rotation/crates/{rotation-core,pid-cascade,log-tensor,attractor,neon-kernel}/src/lib.rs).
**the-rotation does not reference pythagorean48 anywhere** (grep for "pythagorean|p48" over
*.rs/*.md/*.toml returns nothing) — its closure test is a float-matrix Frobenius norm, not a
rational unit-circle code. The p48 closure machinery lives in holonomy-48-bridge / zhc-consensus
(see §5), and the-rotation links to the-rotation -> baton-system ("carries confidence + compression")
and gc-pid-bridge ("Level 2 actuator").

### Layer 1 — Bayesian confidence (Beta-Bernoulli with forgetting)
Spec: theta ~ Beta(a0 + Sum g^(t-ti)*success_i, b0 + Sum g^(t-ti)*failure_i).
Code (rotation-core/src/lib.rs):
~~~rust
pub struct BetaPosterior { pub alpha: f32, pub beta: f32, pub last_update: f32 }
// prior: BetaPosterior::new(2.0, 2.0)  (weakly informative)
pub fn update(&mut self, success: bool, elapsed: f32, gamma: f32) {
    let decay = gamma.powf(elapsed);
    self.alpha = self.alpha * decay + if success { 1.0 } else { 0.0 };
    self.beta  = self.beta  * decay + if success { 0.0 } else { 1.0 };
    self.last_update += elapsed;
}
pub fn mean(&self) -> f32 { self.alpha / (self.alpha + self.beta + f32::EPSILON) }
pub fn variance(&self) -> f32 { let n = self.alpha + self.beta;
    if n <= 0.0 { return 1.0; } self.alpha * self.beta / (n * n * (n + 1.0)) }
pub fn confidence(&self) -> f32 { 1.0 - self.variance() }
pub fn sample_size(&self) -> f32 { self.alpha + self.beta }
~~~
Feedback into gamma (log-tensor/src/lib.rs):
~~~rust
pub fn update_forgetting_factor(gamma, cycle_error, prev_cycle_error, eta) -> f32 {
    let delta = cycle_error - prev_cycle_error;
    (gamma + eta * delta * (1.0 - gamma)).clamp(0.1, 0.999)
}
~~~
Defaults: forgetting_factor 0.9, learning_rate eta 0.01, gamma clamped to [0.1, 0.999].
Derived metrics feeding the router: confidence_coverage = fraction of reflexes with posterior
confidence > 0.6; convergence_rate = fraction with variance < 0.05;
confidence_variance = min(mean variance, 0.5).

### Layer 2 — two-level cascade PID (pid-cascade/src/lib.rs)
Spec: error = setpoint - actual; P = Kp*e; I = Ki*Sum(e)dt (anti-windup); D = Kd*d(e)/dt;
output = P+I+D; Level 1 = resource, Level 2 = cognitive (cascade).
Calibrated constants (CascadePID::new()):
~~~rust
resource: kp = 5.0, ki = 0.5, kd = 0.2, setpoint = 0.20 (20% free disk),
          integral_clamp = 5.0, output_clamp = 1.0
cognitive: kp = 2.0, ki = 0.3, kd = 0.1, setpoint = 0.70 (70% confidence coverage),
          integral_clamp = 3.0, output_clamp = 1.0
cascade_gain = 0.5
~~~
Cascade modulation: cascade_mod = 1 - cascade_gain*(1 - (resource_output*0.5 + 0.5));
modulated_setpoint = cognitive.setpoint * max(cascade_mod, 0.1) — when the resource PID is
constrained the cognitive setpoint shrinks (less exploration).
Bayesian-driven gain schedule (schedule_gains):
~~~rust
cognitive.kp = 1.0 + convergence_rate * 3.0;          // 1.0 - 4.0
cognitive.kd = 0.05 + confidence_variance * 0.3;        // 0.05 - 0.35
resource.ki = 0.5 * (1.0 - convergence_rate * 0.5);     // 0.25 - 0.5
~~~
PID mechanics: integral clamped to [-integral_clamp, +integral_clamp] (back-calculation
anti-windup), derivative low-pass filtered by deriv_filter, output clamped to +-output_clamp.

### Layer 3 — multi-shell compression
compression_ratio = payload_size / action_complexity; bounded 0.1 <= ratio <= 100.
pid_to_compression_ratio: cognitive_adj = -cognitive_output*0.5 (explore -> lower ratio);
resource_adj = -resource_output*0.3 (constrained -> raise ratio); result clamped [0.1, 100.0].
CompressionChannel{ratio, min_ratio 0.1, max_ratio 100}; if a bound is hit the integral term
for that channel is reset to prevent windup (FRAMEWORK invariant 5).

### Layer 4 — LOG-tensor cycle closure (log-tensor/src/lib.rs)
~~~rust
pub struct Tensor4 { pub data: [f32; 16] }   // row-major 4x4
pub struct CycleState { t_01, t_12, t_23, t_30: Tensor4, epsilon: f32,
                        cycle_error: f32, per_link_error: [f32;4],
                        cycle_count: u64, cycle_error_avg: f32 }
// T_cycle = t_12 * t_23 * t_30 * t_01
pub fn diff_from_identity(&self) -> f32 { /* ||T - I||_F over all 16 entries */ }
~~~
Mapping: t_01 Bayesian->PID, t_12 PID->Compression, t_23 Compression->Attractor,
t_30 Attractor->Bayesian (closes the cycle).
Bottleneck identification: validate() freezes each link in turn (replaces it with identity),
recomputes the product, stores per_link_error[i]; find_bottleneck() returns the index with the
**lowest** per_link_error (freezing it removed the most error -> that link is the bottleneck).
Consistency: is_consistent() = cycle_error < epsilon.
Adaptive tolerance: spike = cycle_error / (cycle_error_avg + EPSILON);
if spike > 3.0 -> epsilon = min(epsilon*1.2, 1.0) (relax);
else if spike < 0.5 && cycle_count > 10 -> epsilon = max(epsilon*0.95, 0.001) (tighten).
Running average: cycle_error_avg = avg*0.99 + error*0.01 (alpha = 0.01).

### Layer 5 — attractor dynamics
Spec energy: E(x) = -Sum w_ij x_i x_j + Sum theta_i x_i + (lambda/2) Sum x_i^2.
Code (attractor/src/lib.rs) exposes Landscape with basins{depth, radius, center} and
rotation_update(landscape, cycle_error, cycle_error_avg, avg_ratio) -> landscape_changed:
low stable cycle_error deepens basins (specialisation), spiking cycle_error flattens them
(dedifferentiation / exploration), compression ratio sets inter-basin barriers.

### The PLATO conservation law as a routing regularizer (not in the-rotation)
Primary source: SuperInstance/docs/Conservation-Law.md and the paper
constraint-theory-papers/COGNITIVE-CONSERVATION-LAW.md:
~~~text
gamma + H = 1.283 - 0.159 * ln(V)        R^2 = 0.9602 over 35,000 Monte Carlo samples
gamma = (lambda_1 - lambda_0) / (lambda_n - lambda_0)   from L = D - C, D = diag(C*1),
          eigenvalues lambda_0 <= ... <= lambda_n of L (Fiedler gap; 0 iff disconnected)
H     = -(Sum_i p_i ln p_i) / ln(n),  p_i = |mu_i| / Sum_j |mu_j|  (mu = eigenvalues of C)
V     = fleet size; samples V in {5,10,20,30,50,100,200}, 5,000 each
~~~
Per-V sigma bands: V=5 -> 0.070, 10 -> 0.065, 20 -> 0.058, 30 -> 0.050, 50 -> 0.048,
100 -> 0.042, 200 -> 0.038. Predicted budget: V=5 -> 1.03, 10 -> 0.92, 30 -> 0.74,
50 -> 0.66, 100 -> 0.55, 200 -> 0.44; negative beyond ~10^3 rooms (log model breaks).
Hebbian regime: ConservationHebbianKernel (eta = 0.01, lambda = 0.001) shifts gamma+H by ~13 %
(V=30: ~0.84 vs ~0.74 predicted); the kernel self-calibrates during a 50-step warmup by taking
the median of its own gamma+H trajectory and >90 % compliance is typical.
Budget arithmetic: each doubling of V costs 0.159*ln2 ~ 0.110 units (~9 % at V=30).
Caveat found in the corpus: AI-Writings/essays/THE_FORGOTTEN_VARIABLE.md frames gamma as the
**Gini coefficient of crate-size distribution** and H as **Shannon entropy of the dependency
distribution** — a competing definition of the same symbols. Pick one before using it as a
loss term.

---

## 5. pythagorean48 / pythagorean48-codes — encoding, invariants, closure check

### 5a. pythagorean48-codes (v0.1.2) — the 48-direction codebook
pythagorean48-codes/src/lib.rs:
~~~rust
pub struct TrustVector(pub u8);
impl TrustVector { pub const COUNT: usize = 48;
  pub fn all_directions() -> [(i16, i16, i16, i16); 48] { /* (xn, xd, yn, yd) */ }
  pub fn to_f32(&self) -> (f32, f32)
  pub fn from_f32(x: f32, y: f32) -> Self   // nearest by squared distance
  pub fn bits(&self) -> f64 { 5.58496 } }
pub fn codebook_info() -> CodebookInfo { count: 48, bits_per_vector: 5.5849625007, zero_drift: true }
~~~
Exact triples: cardinal axes (1,1,0,1)…(0,1,-1,1); then 3-4-5, 5-12-13, 7-24-25, 8-15-17,
9-40-41 (8 signed orientations each), and 21-20-29 x4. Invariant: **xn^2 + yn^2 == xd^2 exactly**;
every vector fits in 16 bits; unit test asserts |sqrt(x^2+y^2) - 1| < 1e-3 for all 48 and
that all 48 keys are unique.
Known properties (README, and stated as *limitations*): directions are **not evenly spaced**
(gaps 3.6 deg .. 12.7 deg, so a direction can be off by up to 6.34 deg, typical error 2.64 deg);
index order is not angular order; **adding two turns lands on one of the 48 in only 1,688 of 2,304
pairs** (616 do not); the last four (21-20-29) have no swapped partners, so a quarter turn of
them is not in the set. "Zero drift" means the *encoding* never drifts — not that composition closes.
**Important**: this crate is *not* a 6-bit packed vector: the payload is a u8 index into a
48-entry table (5.585 bits of information, not a 6-bit field).

### 5b. pythagorean48 (v0.3.0) — the successor: SIXTY directions in six bits
- Way(u8): "Bits 4 and 5 say which quarter, bits 0 to 3 which of its fifteen directions, counted
  against the clock. The sixteenth means 'no direction'." COUNT = 60, NONE = Way(15).
- Base triples (FIRST[15]): (1,0,1), (144,17,145), (63,16,65), (117,44,125), (77,36,85),
  (56,33,65), (4,3,5), (21,20,29), (20,21,29), (3,4,5), (33,56,65), (36,77,85), (44,117,125),
  (16,63,65), (17,144,145) — every hypotenuse is a product of 5, 13, 17, 29 only (this is what
  lets Trail use four counters).
- Halfway lines HALFWAY[15] (i64,i64) give Way::nearest by half-plane tests — "No division, no
  trigonometry"; measured 50 M nearest/s vs 34 M for f32 atan2 + round (x86 shared cloud machine).
- **Packing**: pack([Way; 8]) -> [u8; 6] ("Eight directions in six bytes", first in the lowest six
  bits); unpack([u8;6]) -> [Way;8]; quarter_all([u8;6]) rotates all eight a quarter turn with the
  magic mask LOW = 0x4104_1041_0410 (XOR + shift, no carry across the 6-bit fields).
- **Trail** (the exact-sum structure): { parts: [i64; 4], quarter: u8 }, fixed 40 bytes.
  turn(way)/back(way) add the PARTS decomposition; join(other) concatenates;
  **closed() = (*self == Trail::default())** — exact, no tolerance; way() recovers the single
  matching Way if the sum happens to be one of the sixty.
- **Spot** = exact *place* (grid of 801,125 parts per unit), distinct from Trail which is facing only.
- Error profile: 60 exact directions -> max error 3.76 deg, typical 1.83 deg (vs 6.34/2.64 for
  the 48; evenly-spaced-60 would be 3.00/1.73 but is not exact).
- Family warning: "The numbers there and here are **not** the same, so do not mix them" (48 vs 60).
- Retraction: the earlier "80 million queries a second on a Jetson" claim was withdrawn — "We
  found no measurement behind that, so it is gone."

### 5c. What a "closure / holonomy check" computes — three distinct implementations
**(i) Exact rational closure (pythagorean48/Trail).** Sum of turns is decomposed into four
prime counters plus a quarter; closure holds iff all counters are zero and quarter == 0.
Boolean, exact, no tolerance. It answers "do the turns face the same way as at the start?" —
explicitly **not** a position, and not a measure of how far off (a real sensor loop will not close).

**(ii) 48-direction modular holonomy (holonomy-48-bridge/src/lib.rs).**
~~~rust
pub struct Dir48(pub u8);
impl Dir48 { pub fn new(v: u8) -> Self { Self(v % 48) }
  pub fn antipode(&self) -> Self { Self((self.0 + 24) % 48) }
  pub fn is_identity(&self) -> bool { self.0 == 0 || self.0 == 48 }
  pub fn compose(&self, other: Dir48) -> Self { Self((self.0 + other.0) % 48) }
  pub fn inverse(&self) -> Self { Self((48 - self.0) % 48) }
  pub fn dot(&self, other: Dir48) -> u8 { ((self.0 as i16 - 24) * (other.0 as i16 - 24) + 576) / 48 }
  pub fn distance(&self, other: Dir48) -> u8 { let d = (self.0 as i16 - other.0 as i16).abs(); d.min(48 - d) as u8 } }
pub struct TrustEdge { from: u64, to: u64, direction: Dir48, weight: f64 }
pub struct HolonomyAccumulator { path: Vec<u64>, directions: Vec<Dir48>, accumulated: Dir48,
                                closes: bool, drift: Dir48 }
pub enum ZHCStatus { Consensus, DriftDetected, NoCycles }
pub struct ZHCReport { n_cycles, n_consistent, n_drift: usize, has_global_drift: bool,
                       max_drift_magnitude: u8, status: ZHCStatus, cycles: Vec<HolonomyAccumulator> }
~~~
check_cycles() enumerates simple cycles (BFS over the adjacency map), accumulates the
direction sum around each, and marks a cycle consistent iff the accumulated sum is the identity
(0 or 48). drift_magnitude() = distance of the accumulated direction from 0 (0..24).
Implementation caveat: because Dir48::new and compose both take % 48, the value 48 is
unreachable — "identity" is in practice only 0, and the README's "identity is direction 48"
framing does not hold in code.
Note this is *modular arithmetic on indices*, **not** the rational unit-circle geometry of §5a:
composition of two 48-directions is not a Pythagorean sum at all (only ~73 % of pairs close).

**(iii) Continuous holonomy (zhc-consensus/docs/THEORY.md).**
~~~text
holonomy(C) = Sum_i { T(v_i, v_{i+1}) } mod 2pi        (product of transformations around a cycle)
Laman rigidity: E >= 2V - 3  (else the graph is under-constrained and consensus impossible)
Betti-1: beta_1 = E - V + C   (number of independent cycles = number of measurements)
Over-constrained when beta_1 > V - 2  (emergence detectable)
CLI defaults: --deviation 0.001 (max allowed holonomy deviation), --tolerance 0.33 (Byzantine ratio)
Complexity O(C) constraint checks, claimed ~38 ns/cycle (vs PBFT O(N^2) messages, Raft O(N))
~~~
Conflicts with the 48-dir reading: zhc-consensus/docs/THEORY.md also states "Pythagorean48 encodes
trust as a 48-bit vector where each bit represents a reliability dimension: bit 0-7 uptime
reliability, bit 8-15 message delivery rate, bit 16-23 response time consistency, bit 24-31
Byzantine fault history" — i.e. a completely different object from the 48-direction codebook.
Also note the closure check in the 48-dir bridge compares *direction indices*, while the exact
rational Trail compares *decomposed prime counters*; the two are not interchangeable.

---

## 6. Inherently sequential/stateful vs pure functions of context

**Must become recurrent/SSM state inside the network (cannot be compiled to static weights):**
| State | Where | Why stateful |
|---|---|---|
| BetaPosterior{alpha,beta,last_update} | rotation-core | accumulates over time with decay gamma^(elapsed) |
| PidRegisters{integral, prev_error, prev_measurement, last_deriv} | pid-cascade | integral/difference terms are history |
| CascadePID{resource, cognitive, cascade_gain, resource_output, cognitive_output} | pid-cascade | cross-level coupling |
| CycleState{t_01..t_30, epsilon, cycle_error, per_link_error, cycle_count, cycle_error_avg} | log-tensor | per-link error memory, adaptive epsilon |
| forgetting_factor gamma, learning_rate | rotation-core | adapted from cycle-error trend; explicitly "the slowest variable" |
| CompressionChannel{ratio,min,max} per receiver | rotation-core | per-receiver adaptation |
| Landscape basins{depth,radius,center} | attractor | reshaped each rotation |
| Trail{parts[4], quarter} | pythagorean48 | exact accumulation of turns |
| TrustTable{score, +/−/obs counters, revoked, first/last seen} | flux-trust | per-agent history; decay applied on call |
| Lesson{expiry_assessment, confidence, environment_context} | Baton | confidence decayed by environment drift |
| A2AManifest{pathos_confidence, logos_confidence, ethos_confidence, feedback[], round} | synesis-core | cross-round carry |
| Baton state machine + history[] | purplepincher-baton | lifecycle + provenance |
| SessionData{commits, tokens_used, compute_hours, ...} + trinity score | sunset-ecosystem | per-generation running totals |
| Agent phase (Epilogue/Onboarding/SeedBank/TensorArchive) | sunset-ecosystem | generational lifecycle |

**Pure functions of context (compile into weights / cheap heads):**
- Weighted aggregate (dot product of confidences with fixed weights) — one linear layer.
- Threshold comparison and veto test (verdict == Veto) — a gate; needs a hard, non-differentiable path
  if veto must remain a hard stop (this is the one place where "differentiable consensus" conflicts
  with the original semantics: original veto is a boolean hard stop, not a soft penalty).
- Nearest-direction quantization (Way::nearest half-plane tests; TrustVector::from_f32 nearest) —
  a quantizer, 6-bit output head candidate (but note the 48-codebook is not 6-bit-packed).
- 4x4 matrix multiply + Frobenius norm (cycle_error) — fixed-size linear algebra.
- Domain weight profiles and content-conditioned adjustment rules (PHP WeightCalculator) —
  a context-dependent gating network over three experts.
- Conflict-resolution strategy selection from opinions — a small classifier over 4 strategies.
- Confidence heuristics (Pathos penalties −0.15/−0.10/+0.05/−0.10; Pathos AgentInput) —
  deterministic post-hoc scoring, can be a small head.
- LoRA/domain selection, chunking strategies, prompt assembly — context functions, but they touch
  external stores (not weight-compilable without retrieval).

**Middle ground:** the multi-round revision loop (NeedsRevision -> re-run with feedback) is a
*control* structure, not a per-token function. In a recurrent model it becomes either (a) an
early-exit/adaptive-depth decision (the brief's Bayesian-confidence depth), or (b) a fixed-depth
loop unrolled with feedback tokens appended to the context. The original system caps it at
max_rounds 3, which makes unrolling 3 rounds feasible.

---
## 7. Table — repo -> file -> symbol -> what it does -> candidate neural analogue

| Repo | File | Struct / symbol | What it does | Candidate neural analogue |
|---|---|---|---|---|
| synesis-agents | PATHOS_AGENT.md | A2AManifest, PathosAgent::calculate_confidence | Intent extraction + confidence heuristic | Pathos expert; intent projection head; confidence scalar head |
| synesis-agents | LOGOS_AGENT.md | LogosResult, Source, VectorStore::chunk_document | Code/physics synthesis with cited sources | Logos expert (RAG/lora slots) |
| synesis-agents | ETHOS_AGENT.md | EthosResult, Constraint, determine_verdict | Verification; critical -> Veto | Ethos expert + hard veto gate |
| synesis-core | src/agents/ethos.rs | VetoPattern, VetoCategory, EthosVerdict, EthosPrefetchData | Regex veto triggers (FS/cred/net/sys/thermal); parallel prefetch | Deterministic safety classifier head; prefetch = parallel expert branch |
| synesis-core | src/consensus/mod.rs | ConsensusConfig, AgentWeights, calculate_aggregate | 0.25/0.45/0.30 weights, threshold 0.85 | Router logits (3 experts) + threshold gate |
| synesis-core | src/consensus/mod.rs | evaluate, ConsensusResult, Verdict, Votes | Reached/NeedsRevision/NotReached/Vetoed | Router output head with 4-way decision |
| synesis-core | src/consensus/mod.rs | generate_feedback | Feedback names every agent tied at minimum confidence | Credit assignment to experts (tie-aware) |
| synesis-core | src/council.rs | Council::process, tokio::join! | Pathos round-1 only; Logos || Ethos-prefetch | Adaptive-depth early exit; parallel expert evaluation |
| synesis-core | src/manifest.rs | A2AManifest (19 fields) | Per-round state carrier (confidences, feedback[], round) | Recurrent/LIV (k=7) state |
| tripartite-rs-archive | src/agent.rs | Agent trait, AgentOutput, ConsensusVote, Constraint, Severity, ConstraintType | Generic 3-agent contract; votes carry concerns | MoE expert interface; constraint list = side head |
| tripartite-rs-archive | src/consensus.rs | ConsensusEngine<P,L,E> | Generic weighted engine (same constants) | Router over N experts (same code path) |
| tripartite-room | TRIPARTITE-ROOM-ARCHITECTURE.md | Ground Truth / Constraint Satisfaction / Communication | Three *innate* per-room agents; self-attesting room | Experts compiled per device profile (Jetson vs Pi) |
| tripartite-agent | TRIPARTITE-AGENT.md | Ethos=captain, Logos=specialist, Pathos=experience | *Conflicting* role mapping (see §8) | Needs a decision before design |
| Equipment-Consensus-Engine-PHP | src/WeightCalculator.php | WeightProfile, WeightAdjustmentRule, DomainType (10) | Domain-conditional expert weights + content rules | Context-dependent router weight generator |
| Equipment-Consensus-Engine-PHP | src/ConflictResolution.php | selectStrategy (WEIGHTED_VOTING/DELIBERATION_EXTENSION/COMPROMISE/REFRAMING) | Conflict arbitration by severity | 4-way arbiter head |
| consensus-weave | consensus_weave/weave.py | Ballot, Vote, VoteType, ConsensusWeave::resolve | Quorum 2, threshold 0.6, veto_power set, weighted score | Quorum gate + designated-veto expert |
| cuda-deliberation | src/lib.rs | ProposalState, Proposal, DeliberationEngine::new(0.3) | Consider/Resolve/Forfeit, abstain | Abstain/forfeit output action (early exit) |
| cuda-consensus | src/lib.rs | Proposal, Vote, ConsensusResult, ConsensusSystem | Weighted votes, quorum, 3f+1, Raft-like election | Quorum/Byzantine head |
| court | README.md | constitution, ELO/tile-count weighting | Constitution overrides votes | Hard constraint layer above the router |
| zhc-consensus | docs/THEORY.md | holonomy(C)=Sum T(v_i,v_i+1) mod 2pi; E>=2V-3; beta_1=E-V+C | Geometric consensus instead of voting | Cycle-consistency regularizer (differentiable) |
| holonomy-48-bridge | src/lib.rs | Dir48, HolonomyAccumulator, TrustGraph::zhc_report, ZHCReport | Modular closure over 48 directions | Exact integer closure head |
| pythagorean48-codes | src/lib.rs | TrustVector(u8), all_directions(), codebook_info() | 48 exact Pythagorean directions (u8 index) | 48-way trust head (NOT a 6-bit field) |
| pythagorean48 | src/way.rs, src/pack.rs, src/trail.rs | Way(u8) x60, pack/unpack([u8;6]), Trail{parts[4],quarter}, Spot | 6-bit directions; 8 per 6 bytes; exact closure | 6-bit trust head + 4-counter recurrent state |
| the-rotation | FRAMEWORK.md | five-layer spec (Bayesian/PID/compress/tensor/attractor) | Closed improvement loop | Controller stack around the experts |
| the-rotation | crates/rotation-core/src/lib.rs | RotationEngine, BetaPosterior, CompressionChannel | Beta posterior with forgetting; per-receiver ratio | Recurrent belief state + per-receiver gate |
| the-rotation | crates/pid-cascade/src/lib.rs | PidRegisters, CascadePID::new(), schedule_gains, pid_to_compression_ratio | 2-level PID (5.0/0.5/0.2 resource; 2.0/0.3/0.1 cognitive) | Adaptive-depth controller (budget modulation) |
| the-rotation | crates/log-tensor/src/lib.rs | Tensor4, CycleState::validate/find_bottleneck/adapt_epsilon | Closure error ||T_cycle - I||_F, bottleneck, adaptive eps | Cycle-consistency loss term |
| the-rotation | crates/attractor/src/lib.rs | Landscape, rotation_update | Deepen/flatten basins | Router entropy/specialization shaping |
| baton-protocol | baton_protocol/core.py | Baton{state,next,meta}, validate, is_stale | Session handoff, TTL 168 h | Context carrier for turn transfer |
| Baton | src/baton/lesson.py, src/baton/validator.py | Lesson, EnvironmentSnapshot, Validator::validate | Confidence decayed by env drift (x0.5 / x0.1) | Trust scalar carried across generations |
| purplepincher-baton | purplepincher_baton/baton.py | Baton, BatonState, pass_to/acknowledge/fork | Work-unit lifecycle + provenance history | Handoff token; provenance head |
| baton-system | tools/baton-create.sh | I2I baton JSON v2.0 + sha256 integrity | Fleet message wire format | Inter-expert message schema |
| baton-system | research/multi-shell-cognition.md | compression_ratio = payload_size / action_complexity | Receiver-adaptive compression (100:1 .. 0.1:1) | Receiver-conditioned token budget |
| flux-trust | src/lib.rs, README.md | TrustTable, TrustConfig (0.1/+0.3, decay 0.01/h, revoke -1) | Asymmetric additive trust with decay | Trust head with decay + hard revoke |
| SuperInstance | docs/Conservation-Law.md | gamma + H = 1.283 - 0.159 ln V (R^2=0.9602) | PLATO spectral budget | Router regularizer (gamma = connectivity, H = diversity) |
| constraint-theory-papers | COGNITIVE-CONSERVATION-LAW.md | explicit gamma, H formulas; Hebbian +13 % | Formal definitions of the budget terms | Definitions to implement in the regularizer |
| sunset-ecosystem | sunset/baton.py, pathos/moment_scorer.py, ethos/agent_allocator.py, logos/decision_log.py | SessionData, TrinityResult, MomentScorer (_W_LATENCY .25/_W_RESOLUTION .35/_W_FRUSTRATION .25/_W_INVISIBILITY .15), AllocationPlan | Generation lifecycle, UX scoring, hardware allocation | Generation-level state; scoring head; budget planner |

---

## 8. Findings that contradict the project brief (or refine it)

1. **"pythagorean48 = 48 points, 6-bit packed, 8 components per uint64" is not one thing.**
   - `pythagorean48-codes` is a **48-direction** codebook stored as a **u8 index** (5.585 bits of
     information), *not* a 6-bit field, and *not* packed at all.
   - `pythagorean48` (v0.3.0, the newer one) is **60 directions in exactly 6 bits**, and packs
     **8 components into 6 bytes (48 bits)**, not into a uint64 — the implementation uses a u64
     internally with the top 16 bits zero. The two numberings are explicitly non-interchangeable.
2. **A 48-direction trust head cannot be closed by composition.** Only 1,688 of 2,304 direction
   pairs compose back into the set; exact closure needs the p48 60-direction Trail (four prime
   counters + quarter). If the brief wants a *differentiable* closure penalty over a 6-bit head,
   the p48 Trail decomposition (or a real circle group) is the honest route.
3. **"Veto" is a hard boolean stop in every implementation** (verdict == Veto short-circuits
   before aggregation; regex VetoPattern list; veto_power set in consensus-weave). A "differentiable
   weighted-consensus router" cannot preserve veto semantics as a soft term — decide explicitly
   whether veto stays hard (a gated path) or becomes a penalty.
4. **The tripartite consensus engine has no quorum, no tie-break, and no learned weights.**
   Weights are hard-coded constants (0.25/0.45/0.30); ties in the feedback rule *include* all
   tied agents; and a NotReached result still ships the Logos output. The "quorum / veto /
   escalation" machinery exists only in the *other* repos (consensus-weave, cuda-*, court, ZHC).
5. **Two contradictory role mappings exist.** tripartite-room: Physics/Constraint/Communication
   (= brief's Logos/Ethos/Pathos). tripartite-agent: Ethos=captain/filters, Logos=specialist/
   executes, Pathos=experience/UI. synesis: Pathos=intent, Logos=logic, Ethos=truth. Pick one.
6. **PLATO's conservation law is not a consensus constant** and is not in the-rotation: it is a
   spectral property of a *coupling matrix* (gamma = normalized Fiedler gap, H = spectral entropy
   of C's eigenvalues, V = fleet size). Two conflicting readings of gamma/H exist in the corpus
   (algebraic-connectivity/spectral-entropy vs Gini/Shannon). Also note the budget goes negative
   beyond ~10^3 rooms, and the Hebbian regime sits ~13 % *above* the random-matrix line.
7. **"Bayesian trust" is explicitly withdrawn in one repo.** flux-trust README: the earlier
   "Bayesian updates" claim was wrong; it is additive asymmetric (0.1 / −0.3) with clamping,
   0.01/hour decay and permanent revocation. The only real Bayesian layer is the-rotation's
   Beta-Bernoulli posterior, and *separate* from the trust tables.
8. **the-rotation does not use pythagorean48 at all** (grep: zero hits). Its closure check is a
   4x4 float matrix Frobenius norm, ||T_cycle − I||_F.
9. **"80 M queries/s on Jetson" was withdrawn** by the p48 authors; measured 50 M nearest/s on x86.
10. **The rotation's gamma and the conservation law's gamma are different symbols** (forgetting
    factor vs algebraic connectivity). Keep them apart in the design doc.

---

## 9. Unknowns / risks

- **Not read (unverified)**: `tripartite-rs`'s `crates/synesis-cli` + `synesis-cloud` escalation
  paths (the cloud escalation client was seen in the tree but not read); `synesis-core/src/routing.rs`
  (model router by hardware tier); `synesis-tools` internal tool docs; `synesis-benches`;
  `sunset-ecosystem` internals beyond the four files read; `flux-baton` (README only, 16 files);
  `baton-orchestrator`, `baton-router`, `Baton/src/baton/{store,distiller,bootstrap,lineage_bridge}.py`;
  `holonomy-consensus` (34 MB, not cloned — only `zhc-consensus` and `holonomy-48-bridge` read);
  `flux-lucid`, `plato-dcs`, `plato-i2i-dcs`, `flux-telepathy`, `openmind-conductor` (identified by
  inventory only). `Pincher` does not exist.
- **Dead/empty**: `synesis-prompts/WORKER_PROMPTS.md` and `REVIEW_PROMPTS.md` are 0 bytes.
- **Risk**: three "baton" schemas and two "pythagorean48" crates will be conflated in implementation.
  Freeze one schema per role (session baton vs generational baton) and one directional code.
- **Risk**: the consensus engine's confidence values are *model-reported scalars* with heuristic
  post-hoc adjustments; a differentiable router needs a trained calibration signal that the
  current corpus does not contain (no labelled consensus outcomes found).
- **Open design decision (must be answered by the architect)**: the brief's "shared
  Synthesizer/Adjudicator" has no direct counterpart in these repos — the closest are
  `ConsensusEngine` (aggregator, not an agent), `Court` (constitution), `ZHC` (measurement instead
  of arbitration) and `ConflictResolution` (strategy selector). Its veto authority relative to
  Ethos is unspecified in the source material.
