# Spreadsheet / Tile / Seed-Model-Programming research — `SuperInstance/SuperInstance-papers`

**Compiled:** 2026-12-28. **Read-only research; nothing in the GitHub repo was modified.**
**Source:** `SuperInstance/SuperInstance-papers` @ HEAD `eb2acf6c0185c3b859567c1807a3cbae9e124654` (2026-12-28).
All files fetched read-only via `gh api repos/SuperInstance/SuperInstance-papers/contents/<path>`.

Everything below is quoted from the repo unless explicitly marked **[inference]** or **[unverified]**.
Where a spec is a design document with stub code, I say so — several "implementations" are
TypeScript sketches with `// Would use ...` bodies, and the repo's own audit says so.

---

## 0. Corpus map (what actually exists)

Two *different* bodies of work share the words "cell" and "tile":

| Cluster | Where | Vocabulary |
|---|---|---|
| **POLLN spreadsheet LOG system** | `docs/research/spreadsheet/*` | cell, agent, colony, binding, sensation, trace, weight |
| **SMP paper** | `docs/research/smp-paper/*` | tile, SMPbot, scriptbot, teacher tile, pheromone, confidence cascade, tile algebra |
| **Origin-Centric Data Systems (OCDS)** | `white-papers/07-Origin-Centric-Data-Systems.md`, `papers/01-origin-centric-data-systems/*` | origin, relative frame, provenance chain, rate-based update |
| **System Three research pack** | `system-three-process/research/mcode-pack.md` | Principal / Certifier / Executor, predictive attestation, calibration deficit |
| **CRDT intra-chip research** | `research/CRDT_Research/iterations_5_6_7.md` | merge scheduling, liveness, linearizability, NoC |

They are *not* unified in the repo: the spreadsheet docs use `Agent`-centric language and never
define a tile beyond `src/core/tile.ts` re-exports (`docs/research/spreadsheet/CELL_TYPE_SPECS.md:2868-2878`);
the SMP docs use `Tile`-centric language and never define a spreadsheet binding.

---

## 1. What exactly is a **cell** and a **tile**?

### 1.1 The spreadsheet **cell** — a living entity with anatomy

Source: `docs/research/spreadsheet/CELL_ONTOLOGY.md` ("The Foundational Specification for the LOG System").

Executive summary, verbatim:

> "The LOG system is built on a revolutionary concept: **every cell is a living entity** with:
> - A **HEAD** (input/reception)
> - A **BODY** (processing/reasoning)
> - A **TAIL** (output/action)
> - An **ORIGIN** (self-reference point)
> - **SENSATION** (awareness of other cells)"

The **field-by-field** cell spec (verbatim, `CELL_ONTOLOGY.md`):

```typescript
interface LogCell {
  // Identity
  id: CellId;
  type: CellType;
  position: CellPosition;
  state: CellState;
  logicLevel: LogicLevel;

  // Anatomy
  head: CellHead;
  body: CellBody;
  tail: CellTail;
  origin: CellOrigin;

  // Lifecycle methods
  activate(): Promise<void>;
  process(input: any): Promise<CellOutput>;
  learn(feedback: Feedback): Promise<void>;
  deactivate(): Promise<void>;

  // Inspection methods
  inspect(): CellInspection;
  getTrace(): ReasoningTrace;
  getHistory(): ExecutionHistory;
}
```

Sub-records (verbatim field lists):

- **`CellHead`** — `inputs: InputChannel[]; sensations: Sensation[]; recognizers: PatternRecognizer[]; validators: Validator[];`
- **`CellBody`** — `logic: ProcessingLogic; memory: ExecutionMemory; trace: ReasoningTrace; selfModel: CellSelfModel;`
- **`CellTail`** — `outputs: OutputChannel[]; effects: Effect[]; actions: Action[]; subscribers: CellReference[];`
- **`CellOrigin`** — `id: CellId; position: CellPosition; selfAwareness: SelfAwarenessLevel; watchedCells: WatchedCell[];`
- **`CellOutput`** — `{ value, confidence, explanation, trace, effects }`
- **`CellInspection`** — `{ inputs, sensations, reasoning, memory, outputs, effects, selfModel }`

**Six sensation types** — this is the cell's "sense organ" contract (`CELL_ONTOLOGY.md`):

```typescript
enum SensationType {
  ABSOLUTE_CHANGE = 'absolute',   // new_value - old_value
  RATE_OF_CHANGE   = 'velocity',  // first derivative: rate of change
  ACCELERATION     = 'trend',     // second derivative: acceleration/trend
  PRESENCE         = 'existence', // cell exists and is active
  PATTERN          = 'recognition',
  ANOMALY          = 'outlier',   // deviation from expected behavior
}
```

**Four logic levels** (this is the key cell↔model bridge):

```typescript
enum LogicLevel {
  L0_LOGIC = 0,  // Pure computation, no learning
  L1_PATTERN = 1,// Pattern matching, cached responses
  L2_AGENT = 2,  // Distilled agent, learned behavior
  L3_LLM = 3,    // Full LLM reasoning
}
```

**Lifecycle states**: `DORMANT, SENSING, PROCESSING, EMITTING, LEARNING, ERROR, DORMANT_AGAIN`.
**16 cell types** across four families: Data (Input/Output/Storage), Processing (Transform/Filter/Aggregate/Validate),
Reasoning (Analysis/Prediction/Decision/Explain), Action (Notify/Trigger/Schedule/Coordinate).

**Geocentered principle**, verbatim: *"Every cell sees itself as the **origin** of its own coordinate system"*
— realised as `class OriginCenteredCoordinates` with `toRelative(other)` / `toAbsolute(rel)`
(row/col deltas relative to the cell's own position).

**The binding layer** (how a cell holds an agent) — `docs/research/spreadsheet/ARCHITECTURE.md` §4.1:
`CellAgentBinding { id, spreadsheetId, cellAddress, agentId, agentType, inputTopics[], outputTopic,
dependencies[], dependents[], config, createdAt, lastActivated, activationCount, status: 'active'|'inactive'|'error'|'orphaned' }`,
with `AgentCellConfig` carrying `persistent, lazy, learningEnabled, reinforcement{enabled, autoReinforce, rewardSignal},
llmConfig{provider,model,maxTokens,temperature}, outputFormat, onError, timeoutMs, cacheEnabled, cacheTTLSec`.

The **colony** is the spreadsheet: `SpreadsheetColony { id, spreadsheetId, platform, agents, bindings, dependencyGraph, state, stats }`,
with `DependencyGraph { nodes, edges, cycles, levels }` (topological levels = evaluation order).

### 1.2 The **tile** — a five-tuple with an algebra

Source: `docs/research/smp-paper/formal/TILE_ALGEBRA_FORMAL.md` §1.1, verbatim:

```
T = (I, O, f, c, τ)

where:
  I = Input type (schema of accepted inputs)
  O = Output type (schema of produced outputs)
  f: I → O = Discrimination function
  c: I → [0,1] = Confidence function
  τ: I → String = Trace/explanation function
```

Plain-English restatement (`smp/SYNTHESIS_CORE_THEORY.md`): *"I (Input): What it takes… O (Output): What it spits out…
f (function): The actual work… c (confidence): How sure it is… τ (trace): The explanation."*

**Composition laws** (verbatim, `TILE_ALGEBRA_FORMAL.md` §1.2):

```
T₁ ; T₂ = (I₁, O₂, f, c, τ)   where O₁ ⊆ I₂
  f(x) = f₂(f₁(x))
  c(x) = c₁(x) × c₂(f₁(x))    [confidence multiplies]
  τ(x) = τ₁(x) + τ₂(f₁(x))    [traces concatenate]

T₁ || T₂ = (I₁ × I₂, O₁ × O₂, f, c, τ)
  f(x₁,x₂) = (f₁(x₁), f₂(x₂))
  c(x₁,x₂) = (c₁(x₁) + c₂(x₂)) / 2    [confidence averages]
  τ(x₁,x₂) = τ₁(x) + τ₂(x)
```

**Proven laws** (§2): associativity of `;`, identity tile `id_A = (A, A, λx.x, λx.1, λx."identity")`,
parallel-over-sequential distributivity `(T₁;T₂)||(T₃;T₄) = (T₁||T₃);(T₂||T₄)`,
confidence bound `min(cᵢ) ≤ ∏cᵢ ≤ max(cᵢ)` ("Long chains naturally degrade confidence. This is a FEATURE, not a bug.").
Tiles are the morphisms of a category `TileCategory` (objects = types, morphisms = tiles).

**Three-zone model** (verbatim thresholds): `GREEN [0.90,1.00] → auto-proceed; YELLOW [0.75,0.90) → human review required;
RED [0.00,0.75) → stop, diagnose, do not proceed`. Zone composition is **monotonic**: it can only stay or get worse.

**The Composition Paradox** (§5) — the most interesting formal content in the corpus:
two individually-safe tiles can compose into an unsafe one (`round to 2dp` then `×100` vs the reverse;
3.14159 → 314 vs 314.16; *"Difference of 0.16 can cause accounting discrepancies."*).
Resolution: **constraint strengthening** `C(T₁;T₂) ⊆ C(T₁) ∩ C(T₂)` — *"Each tile can only RESTRICT the valid input space, never expand it."*

**Hoare triples for tiles** (§6): `{T} satisfies {P,Q} iff ∀x. P(x) ⟹ Q(f(x)) ∧ c(x) ≥ threshold`;
composition verification composes `{P,Q}` then `{Q,R}`.

**Runtime interface** (`smp/SMP_WHITE_PAPER.md` §4.2) — the tile *as implemented* differs from the algebra:

```typescript
interface Tile {
  seed: SeedData;            // Input data or references
  model: ModelReference;      // Which model to use
  prompt: TaskInstruction;    // What to do
  result: TileResult;
  confidence: number;         // 0-1
  reasoning: ReasoningTrace;  // Step-by-step explanation
  tileType: 'script' | 'smp' | 'teacher';
  dependencies: CellReference[];
  performance: PerformanceMetrics;
}
```

**Three tile tiers** (verbatim): Tier 1 SCRIPTBOTS (pure logic, no ML, microseconds, 100% accurate);
Tier 2 SMPBOTS (Seed+Model+Prompt, probabilistic, learning); Tier 3 TEACHER TILES (full LLM, seconds, can spawn sub-tiles).

**A2A package** is the wire format between tiles: `{ id, from, to, type, payload{value,confidence,reasoning},
lineage{ancestors,causalChain}, trace{timestamp,executionTime,resourcesUsed} }`.

### 1.3 How this differs from the **PLATO** tile schema

PLATO is a *different repo family* (`plato-tile-library`, `plato-tile-core`). Verified facts from
`research/p2-substrate.md` §1.1–1.6 (previously verified against source):

**PLATO tile** — canonical Rust record (`plato-tile-core/src/lib.rs:105-124`) has 18 fields:
`id, question, answer, domain, confidence, polarity, sentiment, tags, created_at, refreshed_at,
use_count, success_rate, challenge_count, ghost_score, provenance{created_by,validation_method,source_room},
dependencies, version, score`.

**The 384-byte codec** (`plato-tile-core/src/lib.rs:735-779`) — the fixed-stride layout:

```
id(64) question(128) answer(128) domain(32) tags(20)
confidence f32 LE @372, ghost_score f32 LE @376, use_count u32 LE @380
Total 384 bytes. Offsets: id 0-63, question 64-191, answer 192-319, domain 320-351,
tags 352-371, confidence 372-375, ghost 376-379, use_count 380-383.
Strings NUL-terminated-padded; tags comma-joined; LE throughout. Round-trip test tests/parity.rs:236-245.
```

**The corpus**: 162 room JSON files, **61,168 tiles**. Field frequency is *not uniform*:
`domain` 61168/61168, `question` 61168, `answer` 61168 (JSON-encoded payload in practice),
`provenance` 61129, `tags` 45261, `confidence` 54254, `source` only 541 (~0.9%),
`energy` 39517, `reinforcement_count` 39517, `room_id` 11454 (~19%), `agent` 6983, `room` 6871,
`_hash` only **68** (~0.1%). Identity addressing is `UNIQUE(domain, question)` (an UPSERT key),
plus an FTS5 index `tiles_fts(question, answer, payload)`; answers truncated to 1950 chars.
Content hash: `_hash = sha256(question + answer)[:16]` (recomputed and matched exactly).

**The difference, stated plainly:**

| | PLATO tile | SMP tile / LOG cell |
|---|---|---|
| What it *is* | A **stored Q&A record** (knowledge item) with provenance metadata | A **composable unit of computation** with a type signature, a confidence function and a trace function |
| Addressing | `(domain, question)` UPSERT key + FTS + ANN | Cell address + dependency graph + type schema (`O₁ ⊆ I₂` gate) |
| Fixed layout | **Yes** — 384 B, exactly uniform | No fixed layout; the algebra specifies *types*, not bytes |
| Corpus | 61,168 concrete records on disk | Specs only; no corpus |
| Composition | None specified | `;` and `||` with confidence multiplication/averaging and constraint strengthening |
| Verification | None specified | Hoare triples, zone monotonicity, formal proofs |
| Scale | ~1K params per "student tile" (per SMP paper's distillation framing) | ~1K params per distilled tile (SMP) |

**The overlap is real but partial.** Both are "a small thing with a confidence number and a provenance trail".
But PLATO's tile is a *memory record* (I/O pair + metadata); SMP's tile is a *function with a contract*.
For Tripartite-LFM the important asymmetry is: **PLATO gives you a fixed-width memory cell; SMP gives you a
typed, verifiable function.** A neural compilation wants both — a fixed-width *embedding* cell whose
*content* is a learned function.

### 1.4 Adjacent, richer cell model: the **Pattern** and the **Weight**

Two spreadsheet specs add the mechanism the tile algebra lacks.

**Pattern Induction System** (`docs/research/spreadsheet/PATTERN_INDUCTION_SPECS.md`) —
*"Memory is Structural, Not Representational"*. Verbatim: *"POLLN's key innovation is inducing behavior
from observation WITHOUT storing code. We don't store algorithms, rules, or implementations. We store:
1. Patterns — Input/output behavioral fingerprints; 2. Connections — Which patterns work together (synaptic weights);
3. Confidence — Statistical reliability of patterns; 4. Context — When patterns apply (constraints, embeddings)."*

```typescript
interface Pattern {
  id: string; patternType: PatternType; version: number;
  inputEmbedding: number[];         // Compressed BES input embedding
  outputEmbedding: number[];        // Compressed BES output embedding
  transformationSignature: number[];
  examples: PatternExample[];       // few-shot, NOT algorithms
  applicability: ApplicabilityConstraints;
  stats: PatternStatistics;          // successRate, stabilityScore, generalizationScore, confidenceTrend
  parentId?: string; children: string[]; generation: number;
  relatedPatterns: string[]; complementaryPatterns: string[]; conflictingPatterns: string[];
}
```

Induction gates (verbatim constants): `minExamplesForInduction: 5`, `similarityThreshold: 0.85`,
`confidenceThreshold: 0.7`.

**Weight System** (`docs/research/spreadsheet/WEIGHT_SYSTEM_SPECS.md`) — *"The intelligence is in the WEIGHTS,
not in the cells themselves."* The update rule is literally Hebbian:

```
Δw = η · sourceActivity · targetActivity · correlation        (η = learningRate, default 0.1)
clamp to [minValue, maxValue]
decay: w(t) = w(0) · e^(−λt)   (λ = decayRate, default 0.001)
```

Trigger set, verbatim: *"1. Cell Value Changes 2. Formula Execution 3. User Rewards 4. Time Decay 5. Propagation."*
Also transitive reinforcement (`A→B, B→C ⇒ reinforce A→C by ab·bc·factor`).

**[inference]** This weight system + pattern induction pair is the only place in the corpus where a
*learning rule over a graph* is written down, and it is the natural bridge from a spreadsheet harness
to a neural model. Everything else is scaffolding.


---

## 2. What is **origin-centric math**? — A real formalism, with real gaps

**Verdict: yes, it is a genuine formalism, not a framing.** It has definitions, theorems, lemmas,
invariants, a complexity table and a stated cycle constraint. It is *not* a peer-reviewed result and
it is *not* internally airtight (three specific defects listed below). It lives in
`white-papers/07-Origin-Centric-Data-Systems.md` and `papers/01-origin-centric-data-systems/`
(PODC 2026 submission draft `docs/academic/podc2026-ocds-latex.tex` per `TOPICS.md`).

### 2.1 The actual definitions

**System tuple** (white-paper §2.1, verbatim):

```
S = (O, D, T, Φ)
O = {o₁ … oₙ}          the set of origins (local reference frames)
D = {dᵢⱼ | i,j ∈ O}    the set of relative data relationships
T                     the local time manifold (no global clock required)
Φ: D × T → D          the evolution operator for relative state changes
```

**Origin node** (Definition D1): `oᵢ = (idᵢ, Rᵢ, Sᵢ, Hᵢ)` — unique id, local reference frame, local state, history.

**Relative reference frame** (D2): `R_{i→j} = T_{i→j} · R_j`; *"Nodes relate through transformations, not absolute positions."*

**Origin-centric state** (D3): `Sᵢ = (Oᵢ, Dᵢ, Tᵢ, Φᵢ)` where `Oᵢ` = provenance chain, `Dᵢ` = payload,
`Tᵢ` = transformation history, `Φᵢ: D → D` = the functional relationship.

**Provenance chain** (D4): `O = (o₀, t₁, o₁, t₂, …, tₙ, oₙ)`; *"Provenance chains are immutable and append-only."*

**Rate-based update** (D5): `Δᵢ = (dDᵢ/dt, dTᵢ/dt, dΦᵢ/dt)`; *"We track rates of change, not just states."*

**The cycle constraint** (white-paper §2.3, verbatim) — the actual invariant:

```
For any cycle (i→j→k→i):   T_{i→j} ∘ T_{j→k} ∘ T_{k→i} = I
```

**Relative transformation** (§2.2): `v^{(j)} = T_{i→j}(v^{(i)}) = v^{(i)} − r_{ij}`.
**Local time manifold** (§2.4): `gᵢ(t₁,t₂) = |t₁−t₂| + λᵢ · clock_driftᵢ`; synchronisation is by *causal ordering*,
not absolute timestamps.

### 2.2 Theorems

- **T1 (Convergence Without Global State)** — converges in O(log n) without global coordination.
  Proof via L1.1 (state depends only on its provenance chain) and L1.2 (information propagates ≤ network diameter d hops,
  and *for a well-connected network* d = O(log n)).
- **T2 (Message Complexity)** — an update affecting k nodes costs O(k) messages, independent of n.
  Proof: L2.1 (provenance chains track who received what → only affected nodes notified) and
  L2.2 (one delta message per affected node, not a broadcast).
- **T3 (Consistency Preservation)** — if two nodes share provenance (O, T, Φ) they derive identical data D.
- **White-paper Thm 1 (Convergence)** — Lyapunov function `V = Σ_{i,j} ‖d_{ij} − T_{k→j}(d_{ik})‖²`,
  `dV/dt ≤ 0`, then LaSalle's invariance principle.
- **White-paper Thm 2 (Partition Robustness)** — local consistency under partition; the cycle constraint restores global consistency on reconnection.

**Complexity table** (white-paper §3.2): storage O(d) per node (vs O(n)); messages O(d) per update (vs O(n²));
convergence O(log n / log d) (vs O(n) for global consensus).

### 2.3 How it connects to the spreadsheet

White-paper §4.1, verbatim — *"In SuperInstance, every spreadsheet cell is an origin"*:

```typescript
interface CellOrigin {
  cellId: string;
  localFrame: ReferenceFrame;
  relatives: Map<CellId, RelativeState>;
  rateFunction: (t: LocalTime) => RateVector;
}
```

§4.2 rate-based formula evaluation, verbatim: `C3 = A1 + B2 → dC3/dt = ∂A1/∂t + ∂B2/∂t`, giving
*"Continuous formula evaluation without discrete recalculation… Predictive state estimation… Natural handling of asynchronous data updates."*
§4.3 confidence propagation propagates through the same relative frames.

### 2.4 Honest assessment

**What is genuinely strong:** the *design idea* is precise and non-trivial — replace global coordinates with
per-node frames + a composition constraint + rate-of-change state, and you get a coordination-free system
with a clean story about partition behaviour. The invariance to global coordinates is exactly the property
a distributed neural substrate would want (no clock sync, no global IDs). The cell-as-origin mapping to the
spreadsheet is exact, not hand-waved.

**Three specific defects I can point at:**
1. **Signature inconsistency.** D3 declares `Φᵢ: D → D`, but T3's proof uses `D = Φ(O, T)` — a two-argument
   application of a one-argument map. The proof therefore does not follow from the stated definition.
2. **Hidden hypothesis in T1.** The O(log n) claim rests on "for a well-connected network, d = O(log n)"
   (L2.1/L1.2). That is an *assumption about the network*, not a theorem about OCDS; the system statement
   ("an OCDS converges…") is therefore true only for a restricted class of topologies. Same class of gap in
   the white-paper's Thm 1, whose Lyapunov argument needs bounded evolution rates, again not in the theorem statement.
3. **The empirical section is a paper artifact.** `papers/01-origin-centric-data-systems/05-validation.md` reports
   OCDS vs Paxos/Raft convergence (2.3 ms @10 nodes → 9.2 ms @10,000 nodes, "1,704x advantage") while the
   stated test environment is *"Hardware | 100-node cluster (AWS c5.2xlarge)"*. A 100-node hardware
   description cannot be the substrate for 10,000-node measurements. **[unverified]** whether a separate
   10,000-node simulation exists; the numbers are reported in a dissertation chapter, not backed here by
   runnable code or a trace.

**Bottom line for Tripartite-LFM:** origin-centric math is a **real, usable, partially-under-proven formalism**.
Its usable core is small and portable: *relative frames + a cycle/consistency constraint + rate-based state*.
Those three things are exactly what a weight-based system needs if it is to run across heterogeneous
hardware without a global clock. Its weaknesses are all in the *distributed-systems* half of the story
(message counts, partition recovery) — **not** in the algebraic core.

---

## 3. What is **SMP** and an **SMPbot**? How does a program become a model?

### 3.1 Definitions (verbatim, `docs/research/smp-paper/SMP_WHITE_PAPER.md` §1.3)

| Term | Definition |
|------|------------|
| **Seed** | Input data or context for the calculation |
| **Model** | AI model loaded in memory (distilled LLM, SmallML) |
| **Prompt** | The instruction or task to execute |
| **SMPbot** | Seed + Model + Prompt = intelligent spreadsheet cell |
| **Scriptbot** | Simpler bot using deterministic logic only |
| **Tile** | Essential function component extracted from LLM |
| **Granularity** | Level of detail in logic decomposition |

**Naming caveat, important:** the repo *README* and the user's own framing say **"Seed-Model-Programming"**,
but every document inside `docs/research/smp-paper/` says **"Seed-Model-Prompt (SMP) Programming"**
(`TILE_ALGEBRA_FORMAL.md:11`, `ACADEMIC_DRAFT.md:11`, `TEAM_ONBOARDING.md:9`, `README.md:3`).
A third, unrelated sense of "seed" appears in `system-three-process/research/mcode-pack.md`, where "seed"
means the *source document* `~/system-three-paper/system-three.md` that the pack was built from.
**[inference]** The user's "Seed-Model-Programming (SMPbot)" is best read as the umbrella name, with
Prompt-Programming as the specific instantiation documented in the paper folder.

### 3.2 How a program becomes a model — three concrete senses

**(a) LLM deconstruction (the paper's headline).** `SMP_WHITE_PAPER.md` §3.1, verbatim:

```
STEP 1: ANALYZE LLM ARCHITECTURE — identify attention heads, map layer specializations
STEP 2: EXTRACT FUNCTIONAL UNITS
  Tokenization ──► Token Tile ; Embedding ───► Semantic Tile ; Attention ───► Context Tile
  Feed-forward ─► Reasoning Tile ; Output ─────► Generation Tile
STEP 3: IMPLEMENT AS SMP TILES — each tile becomes an independent SMPbot:
  =SMP("tokenize", A1, "split into tokens")
  =SMP("embed", B1, "create semantic vector")
  =SMP("attend", C1:D10, "find relevant context")
  =SMP("reason", E1, "apply knowledge")
  =SMP("generate", F1, "produce output")
STEP 4: CONNECT WITH DEPENDENCIES — cells coordinate through dependencies
```

Granularity is a dial from coarse (1–3 tiles) to fine (100+). Worked example in §3.3 splits a sentiment
judgement into token tiles → negation tile → positive/negative aggregation tiles → combine tile → explain tile.

**(b) The distillation route (the paper's mechanism).** §2.3, verbatim:
*"The teacher LLM becomes both: 1. **Initial knowledge source** — Distills its capabilities into tiles;
2. **Ongoing simulator** — Generates synthetic training data for continuous improvement."*
Student scale: *"TEACHER LLM (175B parameters) → STUDENT TILES (~1K parameters each)"*, with the stated
reasons: teacher outputs soft probabilities, student learns *dark knowledge*, each tile specialises,
ensemble approximates teacher.

**(c) The POLLN pipeline route (the implementable one).** See §4 below — this is where an actual data
format and an actual (if vague) criterion exist.

### 3.3 The self-supervised loop (verbatim, `SMP_WHITE_PAPER.md` §6.1)

```
1. TEACHER LLM generates synthetic examples (synthetic training data, edge cases, variations)
2. STUDENT TILES learn from examples — update parameters
3. VALIDATION by TEACHER — teacher checks student outputs, generates correction feedback
4. ITERATION — tiles improve with feedback; teacher focuses on weak areas
```

Confidence-based escalation (§6.2), verbatim thresholds:
*"HIGH (≥ 0.9): Act independently; MEDIUM (0.7–0.9): Act, log for review; LOW (< 0.7): Request teacher help."*

**[inference]** "A program becomes a model" here means: *a prompt + a cell's seed data + a student
network*, where the prompt is progressively **replaced** by student weights. The canonical transition is
"Prompt Template" → "RAG Agent" → "Fine-Tuned Agent" (see below): the same behaviour, with the frozen
teacher's outputs substituted for the teacher at call time, and eventually the teacher's weights replaced
by a student trained on the teacher's own traces. That is *distillation of an interface*, and it is the
one thing in this corpus that is genuinely a "model becomes a program" direction rather than the reverse.

---

## 4. What does the **distillation pipeline** actually distill?

Source: `docs/research/spreadsheet/DISTILLATION_PIPELINE.md`.

### 4.1 From what, to what

Verbatim vision: *"User asks a question → Large model handles it first → POLLN observes and learns →
Small specialized agents emerge → Future requests use agents (no API call)."*

**From:** captured LLM interactions (traces). **To:** one of four fidelity levels of agent.

### 4.2 The data format — yes, it is specified

**`RequestCapture`** — `id, timestamp, userId, sessionId, query, queryType ('question'|'task'|'creative'|'analysis'|'code'),
queryEmbedding (BES embedding for similarity search), conversationHistory, domain?, complexity (0–1), tags[], priority`.

**`ResponseCapture`** — `traceId, requestId, timestamp, fullResponse, summary, keyPoints[],
reasoningSteps?, toolUses?, latencyMs, tokensUsed{prompt,completion,total}, modelId, modelVersion,
parameters{temperature,maxTokens,topP,…}, cost{promptCost,completionCost,totalCost}`.

**`ReasoningStep`** (capture-side) — `stepNumber, description, thoughtProcess, dependencies: number[], confidence, toolsUsed?`.

**`TraceData`** (the stored unit) — `{ request: RequestCapture, response: ResponseCapture,
extractedPatterns: Pattern[], distillationCandidates: DistillationCandidate[] }`, stored as an A2A package
(`ObservationPackage extends A2APackage<TraceData>`, `layer: SubsumptionLayer.DELIBERATE`, plus `parentIds`,
`causalChainId`, `privacyLevel`).

**Training pair format** (Level 4) — `interface TrainingExample { input: string; output: string; metadata: Record<string, unknown> }`
where `input = trace.request.query`, `output = trace.response.fullResponse`, `metadata = {domain, complexity, reasoning}`.

**Pattern format** (§2.3) — `QueryPattern{id,template,parameters[],examples[],frequency,category,complexity}`;
`ResponsePattern{id,structure,consistency,quality,reasoningSteps[],toolChain?}` with
`ResponseStructure = 'explanation'|'step-by-step'|'code-with-explanation'|'comparison'|'analysis'`;
`ReasoningPattern{steps[],order:'sequential'|'branched'|'parallel',repeatability}`;
12 `TaskCategory` values from `SIMPLE_QA` to `RESEARCH`.

### 4.3 The four fidelity levels (the actual "loss ladder")

| Level | Output | Config from the spec | Criterion |
|---|---|---|---|
| 1 KV-Cache | `KVCacheEntry{id, anchor, cache, hitCount, lastUsed, createdAt}` | anchor = query embedding | exact-context reuse; `hitCount` is the only metric |
| 2 Prompt Template | `PromptTemplate{id, template, systemPrompt, examples, validation, performance}` | `extractExamples` takes `traces.slice(0,5)`; `generateSystemPrompt` → `"You are a specialized assistant for {category}."`; `validation` = `{type:'output_format', rule: pattern.responsePattern.structure, required:true}` | `successRate` |
| 3 RAG Agent | `RAGAgent{id, type, knowledgeBase, index, template, config, performance}` | KB = `fullResponse` docs; HNSW index, dimension 768; `temperature: 0.3, maxTokens: 500`; `minExamples: 10` | `retrievalAccuracy`, `successRate` |
| 4 Fine-Tuned Agent | `FineTunedAgent{id, type, model, config, trainingData{trainSize,validationSize,epochs,finalLoss}, performance}` | `model:'gpt-3.5-turbo'`, `batchSize:16`, `learningRate:0.0001`, `validationSplit:0.2`, `earlyStoppingPatience:5`, `epochs = clamp(clusterSize/10, 3, 20)`, 80/20 split | `finalLoss` (**placeholder — `finalLoss: 0 // Would come from training`**), `accuracy: 0.95` (hard-coded) |

**The loss/criterion, honestly:** **no loss function is specified anywhere in the distillation spec.**
Level 4 is plain supervised fine-tuning on (query → fullResponse) pairs; the file records `finalLoss`
but never defines what it is (cross-entropy vs KL against teacher logits is **unverified**). The stated
teacher-side mechanism in the *paper* (§2.3 of `SMP_WHITE_PAPER.md`) — soft probabilities / dark knowledge —
is **not** reflected in the *pipeline spec*, which only ever sees text. This is the single most important
gap between the paper's claim ("knowledge distillation") and the implementable artifact ("SFT on transcripts").

Also note the spec is honest that these are sketches: `extractKVCache` returns `{tokens: [], attention: [], metadata: {}}`
with the comment *"Would use KV-anchor system"*; `trainModel` returns `{id, baseModel, checkpointPath:'/path/to/checkpoint', …}`
with *"Would use actual fine-tuning API"*.

### 4.4 Selection, promotion and retirement

- **Fidelity selection** is by "Pattern complexity, Frequency of use, Cost-benefit analysis, User preferences".
- **Agent candidate scoring** (§2.2): *"1. Repeatability 2. Stability 3. Cost Savings 4. Complexity 5. Value"*.
- **Recommendation engine**: high-confidence → auto-create; medium → user approval; low → monitor only.
- **Agent type inference** by complexity: `<0.4 → TASK_AGENT`, `<0.7 → ROLE_AGENT`, else `CORE_AGENT`.
- **Tile category inference** by frequency: `<50 → EPHEMERAL`, `<200 → ROLE`, else `CORE`.
- **User controls**: three operation modes — *"Always LLM / Prefer Agents / Hybrid smart default"*.
- **Cost tracking**: *"API calls avoided"* and cost savings, per the key-innovation list.

---

## 5. What is **reasoning extraction**?

Source: `docs/research/spreadsheet/REASONING_EXTRACTION_SPECS.md`.

### 5.1 What is extracted, and in what representation

Verbatim framing: *"LLMs output natural language that **contains** reasoning rather than structured reasoning artifacts"*.
Design philosophy, verbatim: *"Every reasoning step is a potential cell in the spreadsheet of intelligence."*

The pipeline diagram, verbatim:

```
LLM Output (Natural Language)
    ↓ [EXTRACTION LAYER]
Reasoning Steps (Structured Cells)
    ↓ [REASSEMBLY LAYER]
Final Answer (with Traceability)
```

**`ReasoningStep`** (the extracted unit) — fields verbatim:
`id ("step-{uuid}-{sequence}")`, `sequence`, `responseId`, `causalChainId`, `rawText` (*"Exact substring for reproducibility"*),
`charOffset{start,end}`, `summary`, `type: StepType`, `subtype?`, `dependsOn: string[]`, `produces: string[]`,
`dependencyType: 'sequential'|'parallel'|'conditional'|'iterative'`, `inputs: ExtractedReference[]`, `outputs: ExtractedReference[]`,
`externalReferences: ExternalReference[]`, `extractionConfidence`, `reasoningConfidence`, `completeness`,
`validationStatus: 'pending'|'validated'|'invalid'|'uncertain'`, `validationErrors: ValidationError[]`,
`extractedAt`, `updatedAt`, `extractionMethod`, `sourceModel`, `tags[]`, `metadata`.

**`StepType` taxonomy** (12+ types, each with its own extraction patterns, validation rules, reuse criteria and
visualisation style): OBSERVATION, ANALYSIS, INFERENCE, ACTION, VERIFICATION, COMPARISON, CONTINGENCY, SYNTHESIS,
DECOMPOSITION, METACOGNITION, CITATION, DEFINITION (…).

**Detection** uses *linguistic markers* per type — a literal lookup table, e.g.
OBSERVATION: 'we observe', 'the data shows', 'noticing that', 'we can see', 'it appears that', 'first', 'initially';
INFERENCE: 'therefore', 'thus', 'consequently', 'as a result', 'we can conclude', 'it follows that', 'so', 'hence';
METACOGNITION: 'but wait', 'questioning', 'reconsidering', 'is this really', 'on second thought'.

**Three extraction algorithms**: (1) pattern-based, (2) LLM-assisted, (3) hybrid. There is a separate
*Step Boundary Algorithm* and *Nested Reasoning Detection* section.

### 5.2 How it is verified

**Not by proof.** Verification is *estimator-based*:
`extractionConfidence` (*"Confidence in extraction accuracy — 0-1 scale, estimated by extractor"*),
`reasoningConfidence` (*"Confidence in reasoning correctness — 0-1 scale, estimated by validator"*),
`completeness` (*"is step self-contained?"*), and `validationStatus` plus a list of `ValidationError`.
The word "validator" here means a validator component, not a proof obligation — in contrast to the tile
algebra, which *does* have Hoare triples.

**Output format**: a full JSON Schema for `ReasoningChain` is given (§8), with per-step
`charOffset`, `inputs[]`/`outputs[]` carrying `{id, type, description, charOffset, confidence, resolved, target}`,
and `externalReferences[]{type, id, content, accessible, verified}`. Plus a Storage Interface and
visualisation/debugging formats.

### 5.3 The adjacent gate: *should this step become a cell?*

`docs/research/spreadsheet/DISCRETIZATION_ENGINE_SPECS.md` answers the "reusable cell vs one-off context"
question with a **scoring rule**, verbatim:

```typescript
interface DiscretizationScore {
  stepId: string;
  reusability: number;      // Can be used in other contexts
  generalizability: number; // Works across domains
  independence: number;     // Doesn't require specific context
  value: number;            // Worth the cost of distilling
  combined: number;         // Weighted average
  recommendation: 'discretize' | 'contextual' | 'skip';
  confidence: number;
}
```

with concrete scoring code (e.g. `scoreReusability` adds `typeGenericness×0.3` for input and output,
subtracts up to 0.5 for domain references, `+0.2` for common algorithms, `+0.1` for purity).

**[inference]** This is the *actual* "deconstruction" mechanism: not the paper's rhetorical
"tokenize/embed/attend/reason/generate", but a four-axis score deciding whether a natural-language
reasoning step earns the right to become a first-class, reusable, traceable cell.

---

## 6. What does **gap detection and filling** mean operationally?

Source: `docs/research/spreadsheet/GAP_DETECTION_FILLING.md`.

### 6.1 The blunt answer

**It is software-engineering gap detection over the LOG tool's own source code — not the system
learning about its own instance.** Verbatim core innovation: *"The spreadsheet LOG tool doesn't just execute
workflows - it actively identifies what's missing and autonomously fills gaps using specialized agents."*

The gap taxonomy is ordinary SE: 8 categories (CODE, LOGIC, DATA, ERROR, DOC, TEST, PERFORMANCE, SECURITY, DESIGN),
~40 concrete gap types in the `GapType` enum. Examples verbatim from the tables:
`MissingFunction` ("Called but not implemented", detected by static analysis, severity HIGH);
`UnconditionalBranch` ("Missing else/switch cases", control flow analysis);
`RaceCondition` (CRITICAL); `SilentFailure` ("Errors caught but ignored");
`OutdatedDoc` ("Docs don't match implementation", diff analysis); `LOW_TEST_COVERAGE`;
`CSRF_VULNERABILITY`; `CIRCULAR_DEPENDENCY`.

Supporting enums: `GapSeverity{CRITICAL,HIGH,MEDIUM,LOW,INFO}`, `GapComplexity{TRIVIAL..VERY_COMPLEX}`,
`GapRisk{IMMEDIATE..NEGLIGIBLE}`, `GapCategory{8 values}`, `FixApproach{9 values}`, `UserImpact{5 values}`.

### 6.2 The operational pipeline

1. **Detect** — *static* (call graph vs definitions → `MISSING_FUNCTION`; AST traversal with placeholder regexes
   `/throw new NotImplementedError/i`, `/// TODO: implement/i`, `/return null;// @todo/i`; linting; TS compiler;
   complexity metrics; schema comparison; diff analysis) and *dynamic* (execution traces with
   `trace.error && !trace.wasHandled` → `UNHANDLED_EXCEPTION`; `trace.value === null && !trace.hasNullCheck` →
   `NULL_DEREFERENCE`; coverage data; call graph).
2. **Classify** — `GapClassifier` producing type/severity/complexity/risk/category/fix-approach/user-impact.
3. **Fill** — `GapFiller` interface with two implementations: **LLM-based** (generate the missing code) and
   **template-based**.
4. **Validate** — `GapValidator`: auto-testing and verification of the filled gap (§5).
5. **Prioritise** — multi-factor (business value, technical debt) ranking.

### 6.3 The part that *is* about "growing knowledge of its own instance"

The **Fractured Boxes Mapping** (§8) ties gaps to the AI-reasoning unit taxonomy:

```
Missing Function     → ObservationBox (detect) → ActionBox (fill)
Incomplete Logic    → AnalysisBox → InferenceBox → ActionBox
Edge Case            → ContingencyBox → VerificationBox
Error Handling       → ContingencyBox → SynthesisBox
Documentation        → CommentBox → DefinitionBox
Tests                → VerificationBox → ValidationBox
Performance          → AnalysisBox → OptimizationBox
Security             → SecurityBox → SandboxBox
```

And the *workflow* (§8.2) is literally: create an `ObservationBox` with `extractionMethod: 'hybrid'`,
execute it, classify, fill, validate. So the "boxes" are the executable reasoning units that gap detection
runs *on*.

**[inference]** The mechanism the user is intuiting — "a system that grows knowledge of its own instance" —
is **not** in GAP_DETECTION_FILLING.md. It is in **PATTERN_INDUCTION_SPECS.md** (§1 above): observe LLM
behavioural traces, induce `Pattern` objects with embedding fingerprints and applicability constraints,
store them as **Hebbian-weighted edges in a pattern graph**, and let the graph strengthen where use succeeds.
Combined with the distillation pipeline (patterns → agents), that closes the loop:
*observe → induce pattern → crystallise into a specialist → route to it → record the outcome → re-weight.*

That loop, not the SE gap filler, is the self-knowledge mechanism.

---

## 7. Which mechanisms survive compilation into neural weights?

### 7.1 Survives — is already weight-shaped or is trivially differentiable

| Mechanism | Where | Why it compiles |
|---|---|---|
| **Hebbian cell↔cell weight graph** | `WEIGHT_SYSTEM_SPECS.md` | Already a weight: `Δw = η·x·y·corr`, exponential decay, transitive reinforcement. Literally a graph-learned parameter set. **The only mechanism in the corpus already written in weight form.** |
| **Pattern memory (embeddings + ANN)** | `PATTERN_INDUCTION_SPECS.md` | `inputEmbedding/outputEmbedding/transformationSignature` + `ANNIndex` — an embedding table with nearest-neighbour retrieval. Compiles to a memory layer. |
| **Tile as a typed function `f`** | `TILE_ALGEBRA_FORMAL.md` | `f: I→O` is a function; a distilled tile is a small network. `c` and `τ` become a confidence head and a trace head. |
| **Confidence cascade with multiplicative composition** | same | `c(chain) = ∏cᵢ` is differentiable; a differentiable surrogate of the three-zone gate is standard (the workspace's own `frontier-theory.md` cites differentiable-voting and proper-scoring-rule literature for exactly this). |
| **Distillation into small experts** | `DISTILLATION_PIPELINE.md` L1–L4, `SMP_WHITE_PAPER.md` | Teacher → student experts with confidence gating and teacher escalation. This is MoE with a fallback. |
| **Cost model / routing policy** | `TILE_COMPILATION_RESEARCH.md` | `Cost(Tile) = α·ComputeOps + β·MemoryBytes + γ·ModelInferenceCost` with online `update_profile` — a learnable router cost function, i.e. the **hardware-centric (Pathos)** role's natural home. |
| **Discrete-vs-contextual decision** | `DISCRETIZATION_ENGINE_SPECS.md` | A 4-axis score → a learned classifier. |
| **Relative frames + cycle constraint + rate-based state** | OCDS | Algebraic constraints are exactly what a learned relative-position representation (or a gauge-fixed attention) needs. |

### 7.2 Does **not** survive — needs external deterministic machinery

| Mechanism | Why it cannot live in weights |
|---|---|
| **Type checking & Hoare-triple verification of tile composition** | A proof obligation over schemas. Could be *approximated* by a learned checker, but the guarantee is external (the spec's own `verifyComposition` is a runtime function over `typesCompatible` and `intersectConstraints`). |
| **Zone gating / circuit-breaker → human escalation** | Control flow and I/O to a human. Must stay external even if the confidence score is internal. |
| **Constraint strengthening / composition safety** | `C(T₁;T₂) ⊆ C(T₁) ∩ C(T₂)` is a set-intersection semantics. A learned approximation loses the guarantee that motivated the mechanism. |
| **Cryptographic provenance & content addressing** | PLATO's `_hash = sha256(question+answer)[:16]`; A2A `lineage.ancestors`; append-only provenance chains. Hashes are external by definition. |
| **CRDT merges, Lamport clocks, consensus, stigmergy evaporation** | Distributed state machines. `research/CRDT_Research/iterations_5_6_7.md` formalises liveness under fairness assumptions (A1–A4) — that is a *system* property, not a weight property. |
| **Static analysis gap detection (AST, call graph, type checker, linter)** | Deterministic tooling by definition. The LLM can *propose* a fill; the detector must stay external. |
| **Sandboxing, IAM, API-key management, audit, zero-trust** | `SECURITY_ARCHITECTURE.md` layers 1–7. Environment, not weights. |
| **Compiler passes (fusion, constant folding, DCE, parallelisation, memory budgeting)** | `TILE_COMPILATION_RESEARCH.md` §132+ — a real optimiser with a cost model. A learned scheduler can *predict* the plan, but the plan must be *executed* by deterministic machinery (and the compiler is already stateful/dynamic: *"Tiles can be added/modified during execution"*). |
| **Sparse/episodic long-term memory store (L4)** | `TileMemory.l4` is `Promise<T>`-based persistent storage with pattern queries — an external store, per the tile memory hierarchy (L1 register / L2 working / L3 session / L4 long-term). |
| **The calibration record (System Three)** | See §8 — requires an append-only ledger of realised-vs-forecast outcomes scored under a proper scoring rule. A weight cannot hold the ledger; it can only be *informed* by it. |

### 7.3 The single mechanism most worth compiling

**The observation→pattern→specialist distillation loop, gated by confidence and with teacher escalation**
(i.e. `DISTILLATION_PIPELINE.md` §1–§3 + `SMP_WHITE_PAPER.md` §6 + `PATTERN_INDUCTION_SPECS.md`), *not* the tile algebra.

Reasoning:
- It is the only mechanism in the corpus that makes the system **accumulate knowledge of its own instance**
  — it is self-referential by construction ("the teacher LLM becomes its own training simulator").
- It already has the three things a neural mechanism needs and the tile algebra lacks:
  a **data format** (`TraceData` → `TrainingExample{input,output,metadata}`), a **criterion**
  (confidence, success rate, `extractionConfidence`/`reasoningConfidence`, three-zone escalation thresholds),
  and a **gradient path** (teacher logits or teacher transcripts → student).
- It maps 1:1 onto a native neural loop: *route to specialist → if confidence < 0.7 route to teacher →
  accumulate the trace → distill → re-weight the routing*. That is a **self-improving MoE with a
  curriculum generated by its own teacher**, and it is where the hardware-centric (Pathos) role's
  "which route produces what is wanted most effectively" objective actually gets a learning signal.
- The tile algebra, by contrast, is mostly *bookkeeping that a compiler already does*: type composition,
  confidence multiplication, zone gating. It is valuable as a **specification language and a verification
  harness**, but it is not where the intelligence lives, and none of it is novel relative to standard
  typed-composition + product-of-experts work.

**Runner-up (and the thing to keep exactly as-is):** the **Hebbian cell↔cell weight graph with exponential
decay** (`WEIGHT_SYSTEM_SPECS.md`). It is already a weight, it is already a learning rule, and it is
the natural substrate for whatever the Pathos role learns. If the neural model needs one thing carried
over *verbatim*, carry that.

---

## 8. Adjacent but load-bearing: the **System Three forecast doctrine**

Source: `system-three-process/research/mcode-pack.md` (2026-10-27). This is the most formally complete
document in the whole corpus and it is *not* about tiles at all. It is a prior-art/verification pack for
the user's "System Three" architecture, with three roles named **Principal / Certifier / Executor**
(this is the closest thing in the repo to the Pathos/Logos/Ethos triad).

The load-bearing formal content:

**Predictive attestation** (Part B) — *"a quantified forecast, issued by an executing party before an engagement,
comprising (i) point values and stated spreads for scope, cost and duration, (ii) the forecaster's internal probability
distribution over the future state, (iii) a reference to the pre-registered specification … and (iv) an explicit undertaking
that the issuing party's standing with the Certifier will be updated by the realised-against-forecast comparison at completion."*

**Calibration deficit** — a real, properly-sourced metric:

```
d_j = E[S(F_j, X_j)] − min_F E[S(F, X)]        (S = strictly proper scoring rule: Brier / Murphy)
calibration standing = monotone fn of  d̄_{1:n} = (1/n) Σ_{j≤n} d_j
```

with the consequence spelled out: *"the load-bearing quantity of the trust chain is not the Executor's conformance
alone but the joint quantity of conformance and calibration, and the calibration component is the one that scales with
the size of the Principal's exposure."*

**Forecast as debt schedule / burn-down conformance test** (Part C):

```
interest paid in time   ι(F) = Σ_i λ_i · d_i     (d_i = delay in discharge of obligation i)
```

with three requirements on the burn-down: *continuous*; *delta surfaced while correction remains cheap*
(a **timing** requirement, not just a measurement requirement); and *continuous measurement subsumes but does not
replace terminal conformance*. Verbatim: *"the only resource that cannot be re-purchased is schedule time, and so delay is
interest paid in time."*

**Why this belongs in a Tripartite-LFM design:** this is the only *forward-looking* accountability mechanism in the corpus.
Every tile mechanism is backward-looking (it records what happened). A calibrated forecast + realised-vs-forecast
scoring is the one thing that would let a compiled neural system be **graded on its forecasts rather than its
answers** — which is exactly what a system that presents to a human (Ethos) or serves an application (Logos)
would need. It also supplies the one thing the tile algebra lacks: a *decision-theoretic* definition of good.

**[inference]** If Tripartite-LFM wants a single formal spine, it should be:
*forward-looking attestation* (mcode-pack) + *relative frames and rate-based state* (OCDS) +
*typed composable tiles with confidence* (SMP) + *self-distillation from traces* (POLLN pipeline),
with the deterministic machinery (types, hashes, CRDTs, sandbox, compiler) kept external and *verified*,
not compiled.

---

## 9. CRDT intra-chip research (assignee file: `research/CRDT_Research/iterations_5_6_7.md`)

Author: James Okonkwo, PhD Fellow, January 2025. Nine deliverables: MESI migration guide, yield analysis
(99.7% functional yield at 28nm), DMA/IO integration, liveness proofs, linearizability equivalence, thermal
analysis, optimal merge scheduling, deadlock-free barriers, NoC congestion.

**Liveness (Theorem 4.1, Strong Progress)** — stated with explicit assumptions, which is good practice:
A1 fair scheduler; A2 bounded message delay `τ_max`; A3 bounded processing `π_max`; A4 no permanent failures.
Merge completes in `≤ τ_broadcast + 2τ_max + n·π_max`.

**Entropy-based merge scheduling (Theorem 7.1)** — `H(s) = −Σ p(vᵢ)log₂p(vᵢ)`,
merge entropy `H(m) = H(s₁∪s₂) − H(merge(s₁,s₂))`, objective
`TWIT = Σᵢ wᵢ · ∫₀^∞ C(mᵢ,t)dt`, assumptions A1 known execution times, A2 `C ∝ H`, A3 no dependencies.

**Defect I found in the proof.** The theorem states that scheduling in *descending entropy gain* minimises TWIT.
The proof compares Case 1 (higher entropy first) vs Case 2 and obtains
`Difference = (H(mᵢ)+H(mⱼ))·(t(mᵢ)−t(mⱼ))`, which is ≤ 0 **only if `t(mᵢ) ≤ t(mⱼ)`**. The proof itself
concedes *"optimal when execution times are comparable"* — but the theorem statement does not carry that
hypothesis. Worse, the paper's own **Lemma 7.3** says that for *equal* entropy the optimal rule is
*weighted shortest-job-first*, i.e. order by `w/t`. Putting those together, the correct rule is a
**ratio** (`H/t`-like), not a pure ordering by `H`. The theorem as stated is **overstated**.
**[unverified]** whether a corrected version exists elsewhere in the repo.

**Deadlock freedom (Theorem 8.1)** — barrier on a CRDT counter `B`: `atomic_increment(B)`; `read(B)`;
`while (local_count < n) { wait_for_update() or yield(); local_count = read(B); }`. Analysis against the
four Coffman conditions (mutual exclusion, hold-and-wait, no preemption, circular wait).

**NoC topology (§9)** — 8×8 2D mesh, 64 nodes (CPU/CRDT pairs; special nodes for MEM, CTRL, DMA, ENG, I/O, BRDG),
128 Gbps per direction, 2-cycle router latency, dimension-ordered (XY) routing with adaptive override;
merge traffic classified as Broadcast / Scatter / Gather / All-to-All.

**Relevance to Tripartite-LFM:** this is the strongest *externally-validated* formal material in the assigned
corpus (it is a doctoral-committee document, not a design sketch). The transferable parts for a compiled
system are: the **explicit progress assumptions** (a compiled model needs a stated liveness/fairness contract),
the **entropy-based merge priority** (a learned merge scheduler — a plausible "hardware-centric" role),
and the **deadlock-free CRDT barrier** (needed for a multi-tile coordinated phase).

---

## 10. Summary of what is real vs. what is aspirational

**Real and specified:**
- the tile algebra (I, O, f, c, τ) with proofs of associativity, identity, distributivity, confidence bounds, zone monotonicity, and the composition paradox;
- OCDS's definitions D1–D5, theorems T1–T3, properties P1–P3, the cycle constraint and the Lyapunov argument;
- the cell anatomy (HEAD/BODY/TAIL/ORIGIN), six sensation types, four logic levels, 16 cell types, lifecycle;
- the Hebbian weight rule and the pattern-induction data structures with explicit thresholds;
- the reasoning-step representation, the 12-type StepType taxonomy, the marker tables, and the JSON Schema;
- the trace data format and the four distillation fidelity levels;
- the CRDT liveness/barrier/NoC formalisation;
- the System Three predictive-attestation and calibration-deficit apparatus.

**Aspirational / stubbed / not implemented:**
- every "training" body in the distillation spec (`// Would use actual fine-tuning API`, `finalLoss: 0`);
- the KD claim itself — no loss function, no logits, no distillation temperature anywhere in the corpus;
- OCDS's 10,000-node benchmark (hardware described as a 100-node cluster);
- the tile compiler's performance claims (10–100×) — a design document with a cost model, no measurements;
- the tile graph IR, the pheromone field, and the visualisation stacks (all specifications);
- any evidence that the deconstruction pipeline has ever been run end-to-end.

**For Tripartite-LFM specifically:** the corpus's own self-description — *"Automatically Deconstruct logic into
Spread Sheet Tiles and Cells, Instances Interconnected w/ Origin-Centric-Math"* — is a fair summary of
§1–§7 above, and the honest reading is that it is a **well-specified architecture with a real algebraic
substrate, an under-specified learning substrate, and no end-to-end validation.**
