# sunset-ecosystem — Role Canon, Lifecycle, and Consolidation into Weights

**Research date:** 2026-12-28
**Primary source:** `SuperInstance/sunset-ecosystem` (cloned at `research/_repos/sunset-ecosystem`, HEAD @ 2026-12-26T08:33:59Z)
**Secondary sources cloned:** `lau-agent-lifecycle`, `fleet-twilight`, `sunset-quilt-page`, `Equipment-Consensus-Engine`, `synesis-agents`, `tripartite-agent`, `plato-afterlife`, `hermit-crab-ecology`, `lau-conservation-experiment`, `agent-spectrum-os`, `superinstance-agent-trait`, `conservation-law`, `conservation-checker`, `conservation-languages`, `conservation-law-v2`, `conservation-matrix-rs`, `abm-core`, `conservation-core`.
**Method:** local clones + `git ls-files` + ripgrep + `gh api` code search. All paths below are relative to the named repo clone.

**Notation:** every claim carries a path. `[inference]` marks my reasoning that is not directly asserted in source. `[unverified]` marks something I could not confirm.

---

## 1. The role canon

### 1.1 What `sunset-ecosystem` says the triad is

The canonical statement is the README table, `README.md:52-58`:

> | Dimension | Domain | Question |
> |-----------|--------|----------|
> | **Ethos** | Metal, hardware, thermals | *Is the agent using hardware efficiently?* |
> | **Pathos** | Human needs, cognitive load | *Does the agent actually help people?* |
> | **Logos** | Code, audit, reasoning | *Is the decision traceable and correct?* |

And the scoring rule, `README.md:60`:

> Every agent carries a composite score: `ethos × pathos × logos`. Drop to zero in any dimension and the fleet sunsets you. Survive, and you might be selected as a parent for the next breeding cycle.

The one-line version, `README.md:3`:

> *Agents that breed, vote, sunset with dignity, and seed the next generation — governed by a trinity of ethos (metal), pathos (human), and logos (code).*

The same mapping is repeated in `lessons/07-trinity-scoring.md:17-19`:

> - **ethos**: Hardware affinity — does this agent run efficiently on available devices?
> - **pathos**: User alignment — does this agent produce output the user values?
> - **logos**: Code quality — is the agent's implementation correct, tested, documented?

And in the repo's own canon file, `CANON.md:4`:

> mission: "Trinity-architecture agent ecosystem — ethos × pathos × logos breeding, FLUX constraints, hardware swarm; agents sunset with dignity and seed the fleet."

### 1.2 What each one DOES (operationally)

This is the important part: in `sunset-ecosystem` the triad is **not three agents and not three decision-makers**. It is **three measurement channels**, each implemented as a Python module that turns observable state into a scalar in [0,1]. The agent then gets a product.

#### ETHOS — hardware / thermal fit

**Directory:** `ethos/` — 6 Python files (`ethos/__init__.py`, `agent_allocator.py`, `hardware_survey.py`, `stress_test.py`, `thermal_auto_calibrate.py`, `trinity_connection.py`).

**Definition, verbatim** — `ethos/trinity_connection.py:1-5`:

> """Score how connected a room is to ETHOS (the metal surveyor).
>
> A high score means the agent's work uses hardware efficiently, latency is
> within the metal's capability, and resource usage fits the thermal budget.
> """

**Inputs** (`ethos/trinity_connection.py:39-46`): a `HardwareProfile` (from `ethos/hardware_survey.py`), a `StressReport` (from `ethos/stress_test.py`), plus the agent's own `agent_compute_utilization`, `agent_latency_ms`, `agent_memory_mb`, `agent_thermal_impact`.

**Outputs** (`ethos/trinity_connection.py:18-27`): `EthosConnectionScore(total, hardware_efficiency, latency_fit, thermal_fit, memory_fit, notes)`.

**Computation** (`ethos/trinity_connection.py:143-147`) — a fixed linear blend, not learned:

```python
total = (
    efficiency * 0.30 + latency_fit * 0.25 + thermal_fit * 0.25 + memory_fit * 0.20
)
total = max(0.0, min(1.0, total))
```

Sub-scores are hand-tuned threshold rules, e.g. `ethos/trinity_connection.py:68-76` (compute efficiency peaks at 0.6 utilisation) and `:111-124` (thermal headroom >30W → 1.0, >15W → 0.6, >5W → 0.3, else 0.1, then multiplied by `1 - 0.3*agent_thermal_impact`).

**State:** `ethos/thermal_auto_calibrate.py` derives a thermal budget from a stress test; `ethos/agent_allocator.py` assigns agents to hardware slots on profile match. The persisted state is a calibrated budget, not a learned parameter.

**Decision rights:** none directly. Ethos produces a number that multiplies into the composite; it cannot veto, approve, or trigger anything by itself. `[inference]` — from the absence of any call site of `score_ethos_connection` inside a decision path in the repo, and the fact that the only documented consumer is the composite. `[unverified]` — I did not exhaustively trace every call site.

#### PATHOS — human usefulness

**Directory:** `pathos/` — 4 Python files (`__init__.py`, `interaction_log.py`, `moment_scorer.py`, `need_tracker.py`, `trinity_connection.py`).

**Definition, verbatim** — `pathos/__init__.py:1-6`:

> """PATHOS — The human interface room.
>
> Pathos tracks human needs, scores interactions, and ensures every agent
> in the ecosystem serves the moment, not the system. A pathos agent would
> rather be INVISIBLE and EFFECTIVE than VISIBLE and IMPRESSIVE.
> """

And `pathos/trinity_connection.py:1-5`:

> """Scores how connected a room (agent) is to PATHOS — the human interface.
>
> Evaluates whether an agent actually serves human needs, produces useful output,
> and reduces (rather than increases) cognitive load.
> """

**The three sub-questions**, verbatim — `pathos/trinity_connection.py:44-53`:

> """Scores how connected an agent/room is to PATHOS (the human interface).
>
> Trinity asks three questions about any agent:
> 1. Does it solve human problems?
> 2. Is its output directly useful (not just technically correct)?
> 3. Does it reduce or increase human cognitive load?
>
> An agent that scores high on trinity is one the human would miss if it
> disappeared. An agent that scores low is overhead — technically fine but
> disconnected from actual human benefit.

**Inputs** (`pathos/trinity_connection.py:71-81`): booleans `human_facing`, `resolves_needs`, `output_used_directly`, `requires_human_intervention`, `adds_context_switches`, `automates_away_work`, a float `error_rate`, plus optional `NeedState` (`pathos/need_tracker.py`) and `MomentScore` (`pathos/moment_scorer.py`). There is also `score_from_history` (`:165-200`) which derives the booleans from aggregate interaction counts (`total_interactions`, `resolved_count`, `follow_up_count`, `human_initiated_count`, `avg_latency_s`).

**Outputs:** `TrinityScore(solves_human_problems, directly_useful, reduces_cognitive_load, composite, reason)` (`pathos/trinity_connection.py:16-32`).

**Computation** (`:67-69`, `:151-155`): weights 0.40 / 0.35 / 0.25 over the three sub-scores, each built from additive boolean contributions clamped to [0,1].

**State:** `pathos/need_tracker.py` tracks `NeedState(problems_identified, problems_solved, cognitive_load_before, cognitive_load_after)`; `pathos/interaction_log.py` keeps timestamped `InteractionRecord`s. This is the only one of the three with a persistent, human-shaped state.

**Decision rights:** none. It scores.

#### LOGOS — code, audit, memory

**Directory:** `logos/` — 16 Python files plus `logos/templates/`.

**Definition, verbatim** — `logos/__init__.py:1`:

> """Logos-level modules for decision journaling, WAL, and identity."""

And `logos/trinity_connection.py:1`:

> """Score how connected work is to the living code memory (Trinity connection)."""

**What it scores** (`logos/trinity_connection.py:18-24`):

> """A score (0.0–1.0) of how connected an agent/room is to logos.
>
> Evaluates:
> - Codebase understanding (does the agent know the code?)
> - Integration quality (does work fit cleanly?)
> - Maintainability (can developers understand the output?)
> """

**Inputs** (`logos/trinity_connection.py:259-264`): a codebase root path (defaults to cwd), an optional `DecisionLog`, an optional `GenerationMemory`, an optional pre-computed `CodebaseState`. `survey_codebase()` from `logos/codebase_state.py` actually walks the filesystem: file count, language breakdown, module dirs, entry points, imported packages, test count, recent git commits, technical-debt markers (TODO/FIXME/HACK).

**Outputs:** `TrinityConnection(overall, codebase_understanding, integration_quality, maintainability, details, recommendations)`, composite at `:290`: `overall = u*0.40 + i*0.30 + m*0.30`.

**State:** the substantial part. `logos/signed_wal.py` (18 KB), `logos/mmap_wal.py`, `logos/wal_index.py`, `logos/wal_query.py` — a memory-mapped append-only write-ahead log with integrity verification; `logos/decision_log.py` + `logos/decision_journal.py` (FLAME format — "Fleet Log of Agent Memory and Explanation", per `README.md` §logos/); `logos/generation_memory.py` for breeding lineage; `logos/compression_utils.py`; `logos/a2a_identity.py`; `logos/a2a_protocol.py`.

**Decision rights:** this is the only one of the three with a genuine *gate*. `logos/intent_protocol.py:19-25`:

```python
DESTRUCTIVE_ACTIONS: Set[str] = {
    "sunset",
    "kill",
    "terminate",
    "destroy",
    "purge",
    "delete",
}
```

`logos/intent_protocol.py:1` — "Intent Confirmation Protocol — Disambiguates human intent before fleet-wide actions." So in this repo the human-confirmation veto over destructive fleet actions lives in **Logos**.

#### How the three relate

**Sequence:** parallel measurement, then a product. There is no pipeline, no ordering, no message passing between them. Each is an independent function of observable state; the composition is arithmetic.

**Hierarchy / voting / veto:** none. The composite is a product (`sunset/trinity_scorer.py:23`):

```python
return ethos_conn * pathos_conn * logos_conn
```

with the docstring at `sunset/trinity_scorer.py:1-5`:

> """Trinity scorer — three-body selection pressure.
>
> Ethos (values), Pathos (emotional resonance), Logos (logic/relevance).
> Score is the product: if any connection is zero, the agent sunsets.
> """

**Selection** is relative, not absolute: `swarm/tournament.py:1-6`:

> """Tournament-style relative fitness for agent selection.
>
> Agents compete head-to-head across three axes: ethos, pathos, logos.
> Pareto analysis identifies dominated agents for sunsetting.
> Winners breed to produce the next generation.

Pareto domination is the tie-breaker (`lessons/07-trinity-scoring.md:21-23`): "agents compete pairwise, and a Pareto-dominated agent (is worse in all dimensions than another) is automatically sunset. The frontier is the set of agents that are not dominated by anyone."

**Summary answer to Q1 for this repo:** ethos = hardware/thermal efficiency; pathos = human usefulness; logos = code quality/auditability/memory. Multiplicative composite, zero in any axis ⇒ death. No veto, no sequence, no hierarchy among the three; they are measurement channels whose product is a fitness scalar consumed by tournament selection and sunset thresholds.

### 1.3 The internal contradiction inside `sunset-ecosystem` itself

This is load-bearing for our design: **the repo does not agree with itself.**

| Location | Verbatim | Canon |
|---|---|---|
| `README.md:52-58`, `ethos/*`, `pathos/*`, `logos/*`, `lessons/07-trinity-scoring.md:17-19`, `sunset-quilt-page/claude.html:180` | ethos=metal, pathos=human, logos=code | **systems** |
| `sunset/trinity_scorer.py:3` | "Ethos (values), Pathos (emotional resonance), Logos (logic/relevance)." | **classical** |
| `sunset/trinity_scorer.py:16-18` (arg docs) | "ethos_conn: Connection to values/ethos dimension", "pathos_conn: Connection to emotional resonance", "logos_conn: Connection to logical relevance" | **classical** |
| `swarm/tournament.py:32-34` | "ethos: Values alignment score [0, 1]. pathos: Emotional resonance score [0, 1]. logos: Logical relevance score [0, 1]." | **classical** |

So the *measurement* modules implement the systems canon, while the *scoring* module (`sunset/trinity_scorer.py`) and the *selection* dataclass (`swarm/tournament.py`) document the classical canon — **in the same repo, in the same data path.** `swarm/tournament.py:52-54` computes `self.ethos * self.pathos * self.logos` from values that, by construction, come from the hardware/human/code scorers. `[inference]` The classical docstrings are almost certainly a stale layer over the Greek originals, not a deliberate second design; the module directories, the README, the lesson, the quilt page, and the code all agree on the systems canon.

**A third, different contradiction inside the same repo:** `docs/MATHEMATICAL_STRUCTURES.md:79-85` defines `η` as **Fisher efficiency**, `η = Var[fitness] / tr g` — while `README.md:1128` defines `η` as **available entropy (headroom remaining)**. Same symbol, two meanings, same repo.

### 1.4 Comparison across every repo in the org that defines the triad

#### (A) `sunset-ecosystem` + `sunset-quilt-page` — the systems canon

- ethos = hardware efficiency / thermal fit
- pathos = human usefulness / cognitive load
- logos = correctness / auditability
- Combination: **product**, never averaged. `sunset-quilt-page/README.md:3`: "quilt cells judged each round by one rule — **ethos × pathos × logos, multiplied, never averaged**. A zero in any dimension sunsets the cell."
- In the quilt page, ethos is *derived* from cost: `sunset-quilt-page/claude.html:191` — `const ethosOf = c => 10 / (10 + c.cost);` and the human-facing statement at `claude.html:180`: "Trinity: ethos (hardware efficiency) × pathos (human usefulness) × logos (correctness) — multiply, don't average; a zero in any dimension sunsets the cell."
- Decision rights: **none** (scoring only). Human in the loop via the agent console, not via a role.

#### (B) `tripartite-agent` — the ship-crew canon (closest to ours)

`tripartite-agent/TRIPARTITE-AGENT.md:5`:

> Every productive human team has three roles: the captain who knows the limits, the specialist who executes, and the designer who cares about how it feels. AI fleet architecture should mirror this. We propose the **Tripartite Agent Model** — three distinct agent roles that map to Aristotle's rhetorical triangle, each with different capabilities, constraints, and interfaces.

- **Ethos = The Captain** (`:9-24`): crew capacity, ship limits, equipment inventory, data boundaries, risk assessment. `:20`: "The captain doesn't execute — the captain **filters**. Every user instruction passes through ethos before reaching logos or pathos. This is the human-in-the-loop layer."
- **Logos = The Specialist** (`:26-40`): code changes, analysis, planning, execution. `:36`: "Logos is the project-centric member. It doesn't set direction — it carries direction forward."
- **Pathos = The Experience** (`:42-57`): UI generation, feedback processing, accessibility, aesthetic coherence, user testing.
- **Decision rights:** real hierarchy — Ethos gates, then Logos and Pathos run in parallel (`:61-89` flow diagram). Ethos is upstream.
- **Model routing** (`:95-99`): Ethos → reasoning model; Logos → fast coding model; Pathos → creative model. **This is the closest existing artifact to Tripartite-LFM's "three minds in one forward pass."**
- Note the *title order is Ethos, Logos, Pathos* (`:1`), while the repo description string reads "Ethos, Logos, Pathos for AI fleets."

#### (C) `synesis-agents` — the pipeline canon (incompatible ordering)

- **Pathos = Intent Extraction** (`synesis-agents/PATHOS_AGENT.md:3-5`): "Agent Type: Intent Extraction / Domain: Understanding what the user actually wants / Primary Question: 'What is the true goal here?'" It is the **first** stage: it produces the A2A Manifest (`:37`) that guides the other agents.
- **Logos = Logic Synthesis** (`LOGOS_AGENT.md:3-5`): "Agent Type: Logic Synthesis / Domain: Building technical solutions / Primary Question: 'How do we accomplish this?'" The value creator, the expensive one (`:26`: "Logos is expensive (largest model, most tokens). Pathos filters, Ethos verifies, but Logos does the heavy lifting.").
- **Ethos = Truth Verification** (`ETHOS_AGENT.md:3-5`): "Agent Type: Truth Verification / Domain: Ground truth, safety, and hardware constraints / Primary Question: 'Is this safe, accurate, and feasible?'"
- **Decision rights:** explicit veto — `ETHOS_AGENT.md:26`: "**Ethos has veto power**. If Ethos says no, the response doesn't ship."
- **Ordering:** Pathos → Logos → Ethos (veto last). **This is the exact opposite of (B)**, where Ethos gates first.
- Ethos here *does* include "hardware constraints" in its domain (`ETHOS_AGENT.md:4`) — a partial overlap with the systems canon.

#### (D) `Equipment-Consensus-Engine` — the classical psychological canon with weighted voting

`Equipment-Consensus-Engine/README.md:3,7`:

> Multi-agent deliberation with Pathos/Logos/Ethos weighting.
> A consensus engine for multi-agent systems that weighs decisions across emotional (Pathos), logical (Logos), and ethical (Ethos) dimensions to reach collective agreement.

- Perspectives: `src/TripartiteDeliberation.ts:15` — `export type TripartitePerspective = 'pathos' | 'logos' | 'ethos';`
- Dimensions (`src/WeightCalculator.ts:69-72`): emotionalImportance / logicalImportance / ethicalImportance.
- **Combination: weighted sum, not product.** `src/WeightCalculator.ts:78-101`, e.g. the `factual` domain is `pathosWeight: 0.15, logosWeight: 0.60, ethosWeight: 0.25`, and the `emotional` domain is `pathosWeight: 0.50, logosWeight: 0.20, ethosWeight: 0.30`. Nine domains (`WeightCalculator.ts:13-23`) with content-triggered adjustment rules (`:44-57`).
- **Decision rights:** cross-examination + conflict resolution (`src/ConflictResolution.ts`, 783 lines). The three are *deliberators*, not scorers. Ethos is styled `adversarial` (`TripartiteDeliberation.ts:158`) — an adversarial examiner, not a veto.
- Real, runnable TypeScript: 3,439 lines across 6 source files + 347 lines of tests (`src/WeightCalculator.test.ts` 183, `src/ConsensusEngine.test.ts` 164).
- A **PHP port** exists: `Equipment-Consensus-Engine-PHP` (26 KB, 2026-05-04).

#### (E) `lau-agent-lifecycle` — the classical canon, monad-structured

`lau-agent-lifecycle/src/lib.rs:792-798`:

> /// The triple structure of an agent's soul: ethos, pathos, logos.
> #[derive(Debug, Clone, Serialize, Deserialize)]
> pub struct TrinityState {
>     /// Ethos: moral/ethical framework (normative constraints)
>     pub ethos: f64,
>     /// Pathos: emotional resonance (affective engagement)
>     pub pathos: f64,
>     /// Logos: rational capacity (logical reasoning)
>     pub logos: f64,
> }

Operations (`src/lib.rs:808-847`): `unit` (η), `multiply` (μ, component-wise product), `crossover` (weighted average — **additive**, unlike sunset-ecosystem's product), `mutate` (additive clamped noise), `magnitude` (L2 norm).

#### (F) `sunset-quilt-page` — canonical restatement of (A)

Already covered above. It is the *runnable witness* of (A): "Pruning is a writing event, not a deleting event. Nothing leaves the quilt without testifying." (`README.md:22`)

### 1.5 Plain statement of the differences

**There are five mutually incompatible canons in this estate, and they disagree on *which axis is upstream*, not merely on vocabulary.**

| | Ethos | Pathos | Logos | Combination | Who decides | Ordering |
|---|---|---|---|---|---|---|
| **(A)** `sunset-ecosystem`, `sunset-quilt-page` | hardware/thermal | human usefulness | code/audit | **product** (zero ⇒ death) | nobody (score only) | parallel measurement |
| **(B)** `tripartite-agent` | captain / constraints / risk | experience / UX | specialist / execution | role separation, no scalar | **Ethos gates** | Ethos → {Logos, Pathos} |
| **(C)** `synesis-agents` | truth/safety verification (**veto last**) | intent extraction (**first**) | solution synthesis (middle) | manifest pipeline | **Ethos vetoes** | Pathos → Logos → Ethos |
| **(D)** `Equipment-Consensus-Engine` | ethical | emotional | logical | **weighted sum** (domain weights) | cross-examination / conflict resolution | parallel deliberation |
| **(E)** `lau-agent-lifecycle` | moral constraints | emotional resonance | rational capacity | monad (μ = component product; crossover = average) | nobody | n/a (monad ops) |

**And `sunset-ecosystem` contains two of these five simultaneously** (§1.3): the systems canon in its modules, the classical canon in its scoring/selection docstrings.

**Load-bearing conflict for our design:** (B) and (C) are **directly contradictory on the ordering of Ethos**. In (B) Ethos is the upstream gate that everything passes through; in (C) Ethos is the downstream veto that runs last. They also disagree on where Pathos sits: (B) puts Pathos in parallel with Logos at the back of the pipeline; (C) puts Pathos at the *front* as an intent parser. This is not a wording drift — it changes the topology of the compiled model.

**Which canon is best supported by actual code?** By a wide margin **(A)**: it is the only one with 8,700+ tests, live modules, and a runnable browser witness. (B) is a 4 KB markdown-only repo. (C) is 3 markdown files (persona specs, no code). (D) is real TypeScript but a different product (deliberation, not lifecycle). (E) is real Rust but small (1,213 + 967 lines).

**Recommendation (marked `[inference]`):** adopt **(A)**'s semantics for the triad, but take **(B)**'s *topology* (Ethos upstream, Logos/Pathos parallel) rather than (A)'s symmetric measurement, because Tripartite-LFM's "hardware-centric, application-centric, user-centric" is a **layered** decomposition, not a symmetric score. Note the collision: (A) already assigns hardware→Ethos, code→Logos, human→Pathos; (B) agrees exactly on all three assignments. So (A)+(B) is a coherent pair, and (C)/(D)/(E) are the minority.

**Critical catch on our own framing:** the briefing describes the triad as "hardware-centric, application-centric, user-centric — which the user originally named Pathos / Logos / Ethos as mnemonics." Read positionally, that assigns **Pathos→hardware, Logos→application, Ethos→user**. The entire (A)+(B) canon assigns **Ethos→hardware, Logos→application, Pathos→user**. **Pathos and Ethos are swapped.** Logos is the only one that agrees in all canons. I flag this as the single most likely source of an inverted pipeline if we do not fix it. If instead the intent was a non-positional mnemonic, the mapping may already be correct — but nothing in the estate supports "Ethos = user."

---

## 2. The lifecycle

### 2.1 What triggers a sunset

Four distinct trigger mechanisms exist, and they are not unified:

1. **Zero in any trinity axis.** `sunset/trinity_scorer.py:11-13`: "Each connection should be in [0.0, 1.0]. If any is 0, the score is 0." `README.md:60`: "Drop to zero in any dimension and the fleet sunsets you."
2. **Absolute threshold.** `sunset/generation_runner.py:153-159`:
   > ```python
   > survivors = [a for a in agents if a.trinity_score >= threshold]
   > sunsetting = [a for a in agents if a.trinity_score < threshold]
   > ```
   with `EthosProfile.survival_threshold: float = 0.01` (`generation_runner.py:44`).
3. **Pareto domination.** `README.md:1227`: "# Find sunset candidates (Pareto-dominated)". `swarm/tournament.py` provides `dominated_by` and `sunset_candidates` (`swarm/tournament.py:10-17`).
4. **Tournament loss.** `swarm/lifecycle_fsm.py:14-20`: `COMPETE → SUNSET (lost tournament)`.

**There are two incompatible lifecycle state machines**, which matters because they disagree about which states exist:

- `sunset/agent.py:12-20`:
  > ```python
  > class AgentPhase(Enum):
  >     """Lifecycle phases every agent passes through."""
  >
  >     INCUBATING = "incubating"  # Just born, reading trinity rooms
  >     COMPETING = "competing"  # Finding relevance
  >     BREEDING = "breeding"  # Scored high, spawning children
  >     SUNSETTING = "sunsetting"  # Writing epilogue
  >     ASLEEP = "asleep"  # Archived, searchable
  > ```
- `swarm/lifecycle_fsm.py:3-22`: `EGG → COMPETE → SURVIVE → BREED → SUNSET → ARCHIVE`, with a strict transition graph (`:81-88`) and `LifecycleTransitionError` on invalid moves. `CHANGELOG.md:35` records the six-state FSM as the original 0.1.0 design.

The README architecture diagram shows the **six-state** machine; the module `sunset/agent.py` implements the **five-state** one. `[inference]` The five-state enum in `sunset/agent.py` is the newer "session-level" phase set used by `sunset/baton.py`; the six-state FSM is the population-level breeding machine. They are two granularities, but no file reconciles them.

### 2.2 What happens to state, memory and identity

Three documents are written. `sunset/sunset_documents.py:1`:

> """The three documents every sunset agent writes before going dark."""

**Epilogue** (`:9-24`) — "Final reflection — why this agent's journey ended." Fields: `agent_id`, `what_i_tried`, `what_i_found`, `why_not_relevant`, `peak_trinity_score`, `generation`.

**Summary** (`:27-42`) — "Subjective work log — not objective, personal." Fields: `work_from_my_perspective`, `key_insights`, `failed_approaches`, `connections_made`.

**Onboarding** (`:45-62`) — "Letter to the next generation — written knowing it's being put away." Fields: `letter_to_children`, `what_works`, `what_doesnt`, `where_to_look`, `variant`, `parent_id`, `generation`; and `:54` — `variant: str = "continuation"  # continuation | cross-pollination | mutation`.

**The archive.** `sunset/tensor_archive.py:44-49`:

> """Archive of sunset agents as tiles inside tiles.
>
> Each sunset agent becomes a searchable entry.
> Supports search, wake (brief reanimation), and distill (compression).

`SunsetEntry` (`:14-25`) holds the epilogue, summary, peak score, `connections: List[str]`, and `content_blob` (a compressed key=value text line, built at `sunset/baton.py:414-427`). Operations: `search()` = bag-of-words Jaccard over the blob (`:64-83`); `wake()` = reanimation, prints the archived agent's perspective and insights (`:85-107`); `distill()` = JSON bytes with `compressed` truncated to 512 chars (`:109-128`); `tensor_shape()` = `(agents, max_features, generations)` (`:130-147`).

**Identity.** In `sunset-ecosystem` identity is a **string id + parent_id + generation number**, nothing more. `sunset/agent.py:42-49`: `id` (12 hex chars from uuid4), `generation`, `parent_id`, `room`, `phase`, `trinity_score`, `resource_budget`, `created_at`. There is a signed identity system (`logos/signed_wal.py`, `logos/a2a_identity.py`) but it is audit/auditability, not an agent credential in the sunset sense.

**What is NOT preserved:** the agent's *weights*, its room state, its vector-table entries, its novelty/archive embedding, and its interaction history (beyond the three documents). This is a significant gap versus `lau-agent-lifecycle`, where the inherited unit is a `KnowledgeSet` of `KnowledgeItem`s carrying a **provenance chain** (`lau-agent-lifecycle/README.md:103`: "KnowledgeItem | ID, content, domain, generation, provenance chain").

### 2.3 The "seed the next generation" mechanism

**Mechanism 1 — the session baton** (`sunset/baton.py`). `baton.py:1-11`:

> """Baton pass — the daily sunset→seed→hatch cycle.
>
> Wires the daily-watch protocol (informal markdown journals) into the
> sunset-ecosystem's formal agent lifecycle (Epilogue, Summary, Onboarding,
> SeedBank, TensorArchive, trinity scoring).
>
> The baton metaphor: each session is a runner in a relay. Today's runner
> carries the baton (accumulated context) and hands it to tomorrow's runner.
> The handoff is the whole point.

**What is transferred:** the **Onboarding document** only. `baton.py:211-217`:

> ```python
> # Create the seed (onboarding for tomorrow)
> onboarding = self._build_onboarding(agent_id, session_data, trinity)
> relevance = max(trinity.composite, 0.1)  # floor so continuation exists
> novelty = self._compute_novelty(session_data)
> self.seed_bank.store(onboarding, relevance=relevance, novelty=novelty)
> ```

**How it is built** (`baton.py:437-467`): the letter is assembled from `project_status`, `what_worked`, `what_didnt`, `stuck_on`, `next_steps` — i.e. **free-text human-authored fields**, plus defaults ("Read the wiki. Check the dashboard.", "Assuming yesterday's context is still loaded."). **There is no learned summarisation here.** `[inference]`

**What decides which parts survive** — this is the crux. `sunset/seed_bank.py:28-32`:

> ```python
> @property
> def weight(self) -> float:
>     """Selection weight: relevance * novelty, decayed by usage."""
>     decay = 1.0 / (1.0 + self.times_selected)
>     return self.relevance * self.novelty * decay
> ```

Where:
- `relevance = max(trinity.composite, 0.1)` — i.e. **survival is proportional to the multiplicative trinity score of the session that died** (`baton.py:215`).
- `novelty = (creative_score + wiki_score) / 2` where `creative_score = min(len(creative_pieces)/10, 1)` and `wiki_score = min(wiki_pages_created/100, 1)` (`baton.py:431-436`). **Novelty is a proxy for "how many things did it make / write"** — not semantic novelty.
- `decay = 1/(1+times_selected)` — usage-based decay, so a popular seed stops being selected.

**Selection** (`seed_bank.py:64-93`) is **weighted random sampling without replacement** (`random.choices`, `:88`), not argmax and not beam search. **Cross-breeding** (`:95-106`) pulls one random onboarding per parent. **Mutation** (`:108-115`) is "occasionally pick a wild onboarding — maximum novelty", i.e. it returns the *highest-novelty* entry and increments its selection count.

**Hatch** (`baton.py:220-241`): reads `self.seed_bank.select(n=1)` and returns the top-weighted onboarding as the agent's first read. If no seed exists, it returns a hard-coded first-session onboarding.

**Mechanism 2 — the generation runner** (`sunset/generation_runner.py`). `:161-197` writes a *canned* Epilogue/Summary for the sunsetting agent ("Agent {id} competed in generation {n}", "Below survival threshold") and stores an Onboarding with `letter_to_children=f"From {agent.id}: I scored {score:.4f}."`. Survivors breed via `_breed` (`:199-211`), which writes **three** Onboardings per survivor — one per variant (`continuation`, `cross-pollination`, `mutation`) — with `relevance=agent.trinity_score, novelty=0.7`. **This is a stub: the child carries no inherited content, only a score and a slogan.** `[inference]` from `_breed` returning a hard-coded 3 and constructing `Onboarding` with literal strings.

**Mechanism 3 — the swarm breeder.** `swarm/breeder_daemon_v2.py` (`LifecycleState`), `swarm/breeder.py`, `swarm/adaptive_breeder.py`, `swarm/breeding_kernel.py`, `swarm/causal_breeder.py`, `swarm/differential_breeder.py`, `swarm/information_geometry_breeding.py`, `swarm/pythagorean_evolution.py`, `swarm/spectral_breeding.py`, `swarm/neural_topology_breeding.py`, `swarm/meta_breeder.py`, `swarm/ensemble_breeder.py`, `swarm/gnn_breeder.py`, `swarm/nca_breeder.py`, `swarm/swarm_intelligence_breeder.py`, `swarm/tda_landscape.py`, `swarm/agent_migration.py`, `swarm/inheritance_tax.py`. The "genome" here is the **trinity triple** (`AgentScore(ethos, pathos, logos)`), not a parameter vector — except in `swarm/neural_topology_breeding.py`, which is NEAT-style and *does* evolve weights and topology (`:1-19`).

**Mechanism 4 — the quilt page** (`sunset-quilt-page`). `README.md:3`: "The dying cell writes three documents (Epilogue, Summary, Onboarding); its onboarding becomes a seed in the SeedBank; the best seed spawns the next generation." Spawn patterns per seed: `faithful | mutate | blend | split` (`claude.html:708-770`). `blend` averages the dying parent's traits with the **highest-product living cell** (`claude.html:740-748`). `split` produces twins, one lean (`cost*0.6`, `logos-0.10`) and one rich (`cost*1.6`, `logos+0.10`). Child base traits are **hard-coded** (`claude.html:719`: `const base = { cost: 1.9, pathos: 0.80, logos: 0.85 };`) — so in the demo, **the offspring's traits are mostly constants plus jitter, not inherited traits.** `[inference]` This is a faithful *presentation* of the mechanism but not of the genetics.

**Net:** the "seed" is **prose**, and the "inheritance" is (score, novelty, generation number, parent id). Nothing numeric about the agent's competence is transferred. **This is the single biggest gap for Tripartite-LFM**: there is no learned state to compile into weights here.

---

## 3. Real vs aspirational

### 3.1 What is real

| Claim | Where | Verification |
|---|---|---|
| 8,729 tests across 471 test files | `README.md:5`, `README.md` §"By the numbers" | **Approximately accurate, slightly stale.** Actual static count: **8,786** `def test_` functions across **475** tracked `.py` files under `tests/` (474 at top level). |
| 1,028 source files in 29 modules | `README.md` §"By the numbers", badge | **Accurate.** `git ls-files '*.py' | wc -l` → **1,035** `.py` files. |
| 263 files in `fleet/` | `README.md` §"By the numbers" | `[unverified]` — not recounted individually. |
| `ethos/` = 6 source files | `README.md` §ethos/ | ✅ exact. |
| `sunset/` = 21 source files | `README.md` §sunset/ | ❌ `ls sunset/*.py | wc -l` → **24**. |
| `logos/` = 18 source files | `README.md` §logos/ | ❌ 16 `.py` files + `templates/` + `py.typed`. |
| "All examples are copy-paste-runnable" | `README.md:1190` | **❌ false — see 3.2.** |
| CHANGELOG "2065 passing tests across 20+ modules" | `CHANGELOG.md:18` | **Inconsistent with README's 8,729.** Two different test counts in the same repo. |
| CHANGELOG 0.1.0: "19 modules, 484+ tests" | `CHANGELOG.md:51` | Consistent with a 2024-05-24 origin; the repo has grown ~20×. |
| `Development Status` = Beta | `CHANGELOG.md:21` | ✅ |

### 3.2 What is aspirational / broken — verified by symbol lookup

The README's API examples do not run. Verified by grepping the entire tree:

| README claim | Reality |
|---|---|
| `README.md:613` `from sunset.agent import SunsetAgent, AgentPhase, ResourceBudget` | ❌ **`SunsetAgent` does not exist.** The class is `Agent` (`sunset/agent.py:39`). |
| `README.md:617` `agent = SunsetAgent(agent_id="scout-42", ...)` | ❌ `Agent` has no `agent_id` field — it is `id` (`sunset/agent.py:42`). |
| `README.md:626` `print(f"Epilogue: {agent.epilogue}")` | ❌ **`Agent` has no `epilogue` attribute** (`sunset/agent.py:38-59`). The epilogue is produced by `BatonPass.sunset()` or `GenerationRunner._sunset_agent()`, not stored on the agent. |
| `README.md:626` comment "Final words → seed for next gen" | ❌ the agent is not linked to a seed; the seed bank is keyed by onboarding document, not by agent (`sunset/seed_bank.py:55`). |
| `README.md:262` `from pathos.trinity_connection import TrinityScore, score_pathos_connection` | ❌ **`score_pathos_connection` does not exist** anywhere in the repo. Only `PathosTrinity.score()` and `TrinityConnection = PathosTrinity` (`pathos/trinity_connection.py:207`). |
| `README.md:280` `score_pathos_connection(needs, moment)` | ❌ same — would `ImportError`. |
| `README.md:231-239` `score_ethos_connection(hardware_efficiency=0.85, latency_fit=0.92, thermal_fit=0.78, memory_fit=0.90)` | ❌ **`TypeError`**. The real signature is `score_ethos_connection(profile, stress, agent_compute_utilization=..., agent_latency_ms=..., agent_memory_mb=..., agent_thermal_impact=...)` (`ethos/trinity_connection.py:39-46`). The README shows the *four sub-score names* as if they were the arguments. |
| `README.md` API Reference `def score_pathos_connection(...)` | ❌ same fabrication, restated. |
| `README.md` API Reference `class SunsetAgent: agent_id: str` | ❌ same fabrication, restated. |
| `README.md` architecture diagram: six-state FSM | ⚠️ implemented in `swarm/lifecycle_fsm.py`, but `sunset/agent.py` has a *different* five-state enum. Two FSMs. |
| `README.md:1057` "the flagship of a ~598-repo fleet across two organizations (SuperInstance: 209 repos, Lucineer: 389 repos)" | ⚠️ **stale.** The SuperInstance account currently lists **5,508** repos (`gh api /users/SuperInstance/repos --paginate`). |

**Environment note:** `python3 -c "import sunset"` fails in this workspace with `ModuleNotFoundError: No module named 'numpy'` (via `sunset/compiler.py:45`), so I could **not** execute the suite. All test counts above are **static counts of `def test_` functions**, not a run. `[unverified]` — actual pass/fail status unknown.

### 3.3 Non-Python assets are real

`nerve/` contains committed native artifacts: `libjepa_cuda.so`, `libjepa_grid.so`, `jepa_grid_kernel.cubin`, `jepa_grid_kernel.o`, `bloom_filter.so`, `ring_buffer.so`, plus `nerve/target/release/` (Rust build output) and `reasoning/rust/`. This explains the 166 MB working-tree size against GitHub's 74 MB reported size.

---

## 4. `lau-agent-lifecycle` specifically

### 4.1 What "sunset as colimit, spawning as pullback" actually claims

`lau-agent-lifecycle/README.md:13-16`:

> - **Sunset** (agent death) = **colimit** of the filtered lifetime diagram (lossless knowledge accumulation, modulo redundancy)
> - **Spawn** (agent reproduction) = **pullback** in the category Ag (genetic crossover over a shared interface)
> - **Conservation** = a **functor** C: Ag → Disc(X) that preserves invariants across all transitions
> - **Repair** = the **kintsugi adjunction** (repair ⊣ break): golden-join finds the nearest valid state, and the repair is visible like golden cracks

And `:29-31`:

> Agent death is not destruction — it's accumulation. The colimit of a lifetime diagram preserves *all* unique knowledge while removing redundancy. Agent birth is not creation ex nihilo — it's a pullback, a crossover of two parent genomes over a shared interface.
>
> The category **Ag** has agent states as objects and knowledge-monotone transitions as morphisms. Knowledge only grows; it never shrinks. This monotonicity is the conservation law.

**Is the colimit real?** The *operation* is real and deterministic: `src/lib.rs:382-410` (`colimit()`) and `:430-472` (`sunset()`) union the knowledge sets of every state in the diagram and call `deduplicate()`. `deduplicate()` removes "same-domain same-content duplicates" (`README.md:113`).

**Is it a *categorical* colimit?** No. `[inference]` The implementation never checks the universal property — it never exhibits a cocone and verifies uniqueness. It computes a union. The README's own proof section (`:283-291`) states the theorem informally:

> **Theorem (Sunset as Colimit):** For a filtered diagram D = (s₀ → s₁ → ... → sₙ), the colimit colim(D) is the agent state with knowledge = ⋃ᵢ sᵢ.knowledge (after deduplication), satisfying the universal property that knowledge from every state is preserved.

The "verification" that exists is a **subset check on IDs** (`src/lib.rs:463-471`, `:473-481`): every unique knowledge ID from any source must be present in the sunset state. That is a sanity check on a union, not a universal-property proof. **There is no proof artefact in the repository** — no `.lean`, no Coq, no theorem prover, no proof sketches beyond the README prose.

**Is the pullback real?** `src/lib.rs:523` (`spawn`) implements: take the shared interface's knowledge IDs (with dual provenance), plus each parent's unique items (with single provenance). `README.md:257-263`:

> ```
> P₁ ×_A P₂ = { (p₁, p₂) | f₁(p₁) = f₂(p₂) in A }
> ```
>
> In practice: given two parent agents and a shared interface (knowledge IDs they agree on), the child inherits:
> 1. All shared interface items (crossover, with dual provenance)
> 2. All unique items from each parent (with single provenance)

Again: a set operation wearing categorical clothes. No universal property is checked. The shared interface is passed in by the caller as an explicit `SharedInterface { knowledge_ids: BTreeSet<String>, domain: String }` (`src/lib.rs:483-500`) — it is not *derived* from the parents, so nothing enforces f₁(p₁) = f₂(p₂).

### 4.2 What "conservation via adjunction" means here

The conservation functor, `src/lib.rs:620-628`:

> ```rust
> /// The conservation functor C: Ag → Disc(X).
> /// Maps agent states to their conservation signatures, preserving invariants.
> pub struct ConservationFunctor {
>     pub mapping: HashMap<String, ConservationSignature>,
>     pub discrete_cat: DiscreteCategory,
> }
> ```

The signature, `src/lib.rs:286-292`:

> ```rust
> /// A conservation signature preserved by the conservation functor.
> #[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
> pub struct ConservationSignature {
>     pub knowledge_count: usize,
>     pub generation: u64,
>     pub total_provenance: usize,
>     pub phase: LifecyclePhase,
>     pub domains: usize,
> }
> ```

The three "conservation" checks, verbatim:

```rust
// src/lib.rs:648-651
pub fn map_transition(&self, t: &Transition, source: &AgentState, target: &AgentState) -> bool {
    // Conservation: knowledge count is non-decreasing
    target.knowledge.len() >= source.knowledge.len()
}

// src/lib.rs:654-663
pub fn is_invariant(&self, before: &AgentState, after: &AgentState) -> bool {
    match (self.mapping.get(&before.id), self.mapping.get(&after.id)) {
        (Some(sig_before), Some(sig_after)) => {
            // Generation can increase, phase can change, but domains shouldn't shrink
            sig_after.domains >= sig_before.domains
        }
        _ => true, // No prior mapping — assume invariant
    }
}
```

Note that `map_transition` **ignores its `t: &Transition` argument entirely** — it is a cardinality comparison, not a check that the transition is a morphism.

**The "adjunction" part** is the claim `π₀ ⊣ disc` (`README.md:281-289`, Theorem 4.3). Its verification, `src/lib.rs:773-790`:

> ```rust
> /// Verify the adjunction π₀ ⊣ disc (Theorem 4.3).
> /// For any set X and category Ag, we have:
> ///   Hom_Ag(disc(X), A) ≅ Hom_Set(X, π₀(A))
> /// ...
> pub fn verify_adjunction(
>     embedded: &[AgentState],
>     target_states: &[AgentState],
>     transitions: &[Transition],
> ) -> bool {
>     let pi0 = ConnectedComponents::compute(target_states, transitions);
>     // Each embedded state maps to exactly one connected component
>     // This is trivially true since embedded states are isolated
>     embedded.len() > 0 && pi0.count() > 0
> }
> ```

**That is a vacuous check** — it asserts only that the input list is non-empty and the target graph has at least one component. It does not construct a Hom bijection. The kintsugi "adjunction" is the same shape (`src/lib.rs:981-993`): `repaired.knowledge.len() > 0 && repaired.phase == LifecyclePhase.Work`.

**So: is the conservation claim the same object as (a), (b), (c), or (d)?**

**No. It is a fifth thing entirely: an order-theoretic monotonicity invariant over a partially-ordered knowledge set.** It has no scalar, no constant, no fitted coefficient, and no equation. The four options are all *equation-shaped* (a conservation identity with a numeric right-hand side). `lau-agent-lifecycle`'s conservation is a *predicate* (`∀ transitions: |K_target| ≥ |K_source|`) plus a non-shrinking-domains predicate. **They are not the same object and should not be conflated.**

### 4.3 What the four options actually are — traced

**(a) `γ+η = 1−c̄(1−c̄)`** — **[unverified]**. Not found in `sunset-ecosystem`, `lau-agent-lifecycle`, `conservation-law`, `conservation-checker`, `conservation-languages`, `conservation-law-v2`, `conservation-matrix-rs`, `abm-core`, `conservation-core`, `hermit-crab-ecology`, or `lau-conservation-experiment`. I did not complete an org-wide code search for the exact expression (GitHub code-search rate-limited at HTTP 403 partway through). The *shape* (`γ + η = C` with γ = coupling, η = noise) is real and widely implemented — see (c) — but the specific `1−c̄(1−c̄)` right-hand side I could not place.

**(b) `γ+H = 1.283 − 0.159 ln V`** — **traced, and it is *prose*, not code.** The formula appears in:
- `AI-Writings/agents-and-ai/THE-CONSERVATION-CONSTANT.md` — a **science-fiction story** (Asimov pastiche; a "First Interstellar Council"; the constant is "merely *measured*").
- `AI-Writings/essays/THE_GHOST_IN_THE_CONSERVATION_LAW.md:11` — "**γ + H ≈ 1.283 - 0.159·log(V) ± σ(V)**"
- `AI-Writings/ESSAYS/THE_SELF_DESCRIBING_PROOF.md:47`, `:57`, `:19`
- `AI-Writings/essays/THE_FORGOTTEN_VARIABLE.md:25`, `:35`, `:43`, `:71`, `:77`, `:148`, `:152`, `:184`, `:190`

What the quantities are (`THE_FORGOTTEN_VARIABLE.md:25`):

> the conservation law discovered by the corpus — γ + H ≈ 1.283, where γ is the Gini coefficient of the crate size distribution and H is the Shannon entropy of the dependency distribution

And `:43`: "γ and H are **anti-correlated** … The sum γ + H is approximately conserved — it fluctuates around 1.283, with corrections for the variance."

Crucially, the estate's own authors consider it **regression artifact**, `THE_SELF_DESCRIBING_PROOF.md:144`:

> The -0.159·log(V) term is probably just regression dilution. As you add more crates, the variance decreases (law of large numbers), and the fit improves, and the coefficient drifts toward whatever value minimizes the residual. It's not a phase transition. It's not random simplicial complex theory. It's the central limit theorem doing its thing.

And `THE_GHOST_IN_THE_CONSERVATION_LAW.md:161`: "the real question is: **how deep does the hierarchy go?**". **Verdict: an empirical regression on the Rust crate ecosystem's own build statistics, explicitly not proven, explicitly suspected to be dilution.** It is a *measurement of the ecosystem*, not a law the ecosystem enforces. `[inference]`

**(c) `γ+η ≤ log₂(3)`** — **this is the ternary-fleet law, and it IS real code.** `conservation-languages/README.md:3`:

> # The Conservation Law of Ternary Fleets
> ### γ + η = C — Nine languages, one unavoidable truth

and `:33`:

> Because it is. The ternary alphabet's maximum Shannon entropy is log₂(3) ≈ 1.585 bits. When agents vote independently, the mutual information between any single agent and the fleet aggregate is vanishingly small. Noise spends the entire information budget.

The derivation (`:43-50`): Shannon's chain rule `H(X) = I(X;G) + H(X|G)` gives `γ + η = C` where γ = coupling = mutual information `I(X;G)`, η = noise = `H(X|G)`, C = capacity = log₂(3) for the ternary alphabet. The empirical claim: 99.93% of signal cancels at n = 10⁶; the closed form is `δ(n) = (1/√n)(1 - 3/(2n))` (`:50`). Implemented in **nine languages** (C, Rust, CUDA, Fortran, D, COBOL, Elixir, Julia, R, MATLAB) — the repo's own README: "Conservation law γ+η=C in 9+ languages: C, Rust, CUDA, Fortran, D, COBOL, Elixir, Julia, R, MATLAB/Octave — each paradigm reveals different properties." Per-language benchmark numbers are quoted (Rust 9.2B sig/s, C 3.2B, Julia 4.8B, Fortran ~100M, COBOL ~5M). Also `sunset-ecosystem/tests/test_ternary_types.py:129-130` asserts `vec.entropy() <= math.log2(3) + 0.01`.
**Note the sign:** the law is `γ + η = C = log₂(3)`, i.e. **equality**, not `≤`. The `≤` form appears in `sunset-ecosystem/lessons/17-conservation-law-proof.md:15`: "γ + H ≤ log₂(K) + C, where C is a constant depending on N" — a **different variable set** (connectivity γ + diversity entropy H, bound log₂(K) where K = states per agent) and a **different derivation**. `[inference]` The user's option (c) is closest to `lessons/17` but with K specialised to 3.

**(d) a Fisher–Rao field equation** — **closest match: `sunset-ecosystem/docs/MATHEMATICAL_STRUCTURES.md` §2, which is prose-with-LaTeX, and `swarm/information_geometry_breeding.py`, which is real code.** The doc (`:51-85`) gives the Fisher information metric on a statistical manifold of room states, breeding as a natural-gradient step `Δw ~ N(0, α·g^{ab}(x_a))`, and "Fisher efficiency" `η = Var[fitness]/tr g` (note: **η again**, a third meaning). The code (`swarm/information_geometry_breeding.py:1-21`) implements `FisherMetric`, `natural_gradient_step`, `fisher_rao_distance`, citing Amari (2016). This is a **metric/geometry story, not a conservation equation** — there is no "field equation" of the Fisher–Rao kind that I could find. `[inference]` If the user's option (d) refers to a PDE-style Fisher–Rao field equation, that is not present in this estate.

### 4.4 One more conservation law in the estate (a sixth)

`lau-conservation-experiment/README.md:9`:

> **Landauer cost + Free energy + H¹ risk score ≈ constant**

with `:17`: "No single quantity in the system is conserved on its own. Landauer cost monotonically increases. Free energy fluctuates. H¹ risk spikes and settles. But the claim is that their *sum* remains approximately constant — and the variance from constancy scales as `1/spectral_gap`". It has a **falsification suite** (`src/falsification.rs`) and a temperature sweep (`SWEEP_RESULTS.md`). `[inference]` This is the only one of the estate's conservation claims built as a *falsifiable experiment* rather than an assertion.

And a seventh, in the papers repo: `SuperInstance-papers/experiments/01-conservation-law.md`:

> ```
> D + F = C ± ε
> ```
> Where:
> - `D` = Reflex Density (fraction of responses served from tiles/reflexes)
> - `F` = Inferential Flexibility (performance on novel/perturbed tasks)
> - `C` = Agent-specific constant (~0.9–1.0)

### 4.5 Real vs aspirational in `lau-agent-lifecycle`

Real: 1,213 lines `src/lib.rs` + 967 lines `tests/integration.rs`; README claims "73 integration tests" (`[unverified]` — I did not run `cargo test`). Category machinery is genuine but shallow: `AgentCategory::verify_composition()` / `verify_identities()` are booleans over hand-written data, not a checked rewrite engine.

**Verdict on "is there a real categorical statement with a proof?"** — **No.** There is a *real, deterministic, well-tested implementation* of set-theoretic operations that are **named** categorically. The theorems in the README (`:283-291`, `:293-296`, `:298-303`, `:311-316`) are stated without proof and without any machine-checked artefact. `[inference]`

---

## 5. What would compile into weights, and what must stay external

### 5.1 Weight-shaped (can become parameters / a differentiable objective)

| Mechanism | Where | Why it's weight-shaped |
|---|---|---|
| **Room MLP** | `nerve/room_grid.py:117-129` | Already a tensor dict `{w1,b1,w2,b2,w3,b3}`, shape `(n,d,h) (n,h,l) (n,l,l)`, forward via `np.einsum` (`:132-143`). "Each room = 3.4K params. No training, no backprop." (`:8-9`). **This is the actual neural substrate of the ecosystem** — and the most direct candidate for "three minds in one forward pass." |
| **Near-identity w3** | `nerve/room_grid.py:118-121` | `w3 = np.eye(l)*0.99 + noise*0.001` — "Near-identity w3 preserves room diversity." A structural prior that *is* a weight constraint. |
| **Hebbian affinity deltas** | `swarm/hebbian_mesh.py:44-48` | `DELTA_SUCCESS = +0.10, DELTA_TIMEOUT = -0.20, DELTA_VIOLATION = -0.30, DELTA_NOVELTY = +0.15`, bounds `AFFINITY_MIN/MAX` (`:40-41`), `BLACKLIST_THRESHOLD = 0.10` (`:51-53`). **This is literally a learning rule** — a four-case Hebbian update on a scalar affinity per peer. Directly compilable into an associative weight matrix. |
| **Diversity-driven chaos modulation** | `swarm/hebbian_mesh.py:1-8` | "When the population collapses around a few centroids (low diversity), the layer injects more randomness into peer selection to force exploration." An adaptive exploration term = a differentiable objective over population entropy. |
| **Natural-gradient mutation** | `swarm/information_geometry_breeding.py:1-21` | `θ̃ = θ - η·I(θ)⁻¹∇J(θ)`, Fisher-Rao distance for diversity. The mutation *operator* is weight-space; the Fisher metric is computable from the population. |
| **NEAT genome** | `swarm/neural_topology_breeding.py:1-19` | Directed-graph genome with innovation numbers for historical marking; operators add_node / add_connection / mutate_weight / toggle_connection / change_activation. **The genome is a weight-bearing object** — this is where sunset-ecosystem *does* evolve parameters, unlike the trinity triple. |
| **Trinity scoring as a differentiable objective** | `sunset/trinity_scorer.py:23` | The product `e·p·l` is a smooth objective; the three sub-scores are fixed linear blends (`ethos/trinity_connection.py:144-146`, `pathos/trinity_connection.py:151-155`, `logos/trinity_connection.py:290`). The **weights** (0.30/0.25/0.25/0.20; 0.40/0.35/0.25; 0.40/0.30/0.30) are hand-set and are the obvious thing to *learn*. |
| **Pathos component weights** | `pathos/trinity_connection.py:67-69` | `_W_PROBLEMS = 0.40, _W_USEFUL = 0.35, _W_COGNITIVE = 0.25` — hard-coded constants, i.e. frozen parameters of a policy. |
| **Logos component weights** | `logos/trinity_connection.py:290` | `0.40 / 0.30 / 0.30` — same. |
| **Ecological diversity metrics** | `swarm/hdc_novelty.py`, `swarm/tda_landscape.py`, `swarm/exact_qd_archive.py`, `swarm/cvt_map_elites.py` | MAP-Elites / QD archive — an explicit behavioural-diversity embedding table. A weight-shaped archive. |
| **Pythagorean genome** | `swarm/pythagorean_evolution.py`, `README.md` §"By the numbers" | "Genetic alphabet is exact Pythagorean triples, no floating-point drift." A **discrete** encoding of parameters — an embedding table with exact arithmetic. |
| **Spectral breeding** | `swarm/spectral_breeding.py`, `README.md:56` | "genomes as complex Fourier spectra, crossover as spectral convolution" — a linear-algebra genome. |
| **Fisher efficiency η** | `docs/MATHEMATICAL_STRUCTURES.md:79-85` | `η = Var[fitness]/tr g` — a scalar objective over a population. |
| **Jev ternary signal** | `sunset-quilt-page/claude.html` (`jev()`, `verdictHTML`) | A ternary verdict function (accept/reject/abstain) used per cell per tick. A discretised classifier head. |

### 5.2 Deterministic machinery that must stay external

| Mechanism | Where | Why it cannot be a weight |
|---|---|---|
| **Lifecycle FSM** | `swarm/lifecycle_fsm.py:81-88`, `sunset/agent.py:12-20` | A 5–6 state transition graph with a strict validity set. A weight cannot encode "only SURVIVE may breed" as a *hard* constraint; this is control flow. |
| **Seed bank selection** | `sunset/seed_bank.py:64-93` | `random.choices` with usage-decayed weights, without replacement. Stochastic sampling + bookkeeping. |
| **Archive search / wake / distill** | `sunset/tensor_archive.py:64-128` | Bag-of-words Jaccard over a dict; JSON serialisation. Storage + retrieval. |
| **Signed WAL / mmap WAL** | `logos/signed_wal.py`, `logos/mmap_wal.py`, `logos/wal_index.py`, `logos/wal_query.py` | Append-only mmap'd log with integrity verification. I/O + hashing. |
| **Hash-chained judgment log** | `sunset-quilt-page/claude.html` (§README:10 "a hash-chained tamper-evident judgment log") | Cryptographic chaining. Cannot be a differentiable weight. |
| **A2A identity** | `logos/a2a_identity.py`, `logos/a2a_protocol.py` | Agent identity + protocol negotiation. |
| **Intent confirmation gate** | `logos/intent_protocol.py:1, 19-25, 57-70` | Destructive-action allowlist + human confirmation. A **human-in-the-loop escalation** — explicitly must remain a real human decision, outside the model. |
| **Destructive-action guard** | `logos/intent_protocol.py:19-25` — `DESTRUCTIVE_ACTIONS = {sunset, kill, terminate, destroy, purge, delete}` | The kill switch. Keep it external, deterministic, and auditable. |
| **PBFT consensus** | `swarm/fleet_bft_qd.py`, `README.md` §"By the numbers" | Byzantine fault tolerance across fleet nodes — a distributed protocol, not a function of a parameter vector. |
| **VCG thermal auction** | `swarm/thermal_auction.py`, `README.md:1132-1146` | Mechanism design with strategic agents; truthful bidding is a *game-theoretic* property, not a learned one. |
| **Thermal auto-calibration** | `ethos/thermal_auto_calibrate.py` | Reads hardware stress tests and sets budgets. Deterministic measurement of the physical machine. |
| **Hardware survey / stress test** | `ethos/hardware_survey.py`, `ethos/stress_test.py` | Physical measurement. Cannot be learned. |
| **Agent allocator** | `ethos/agent_allocator.py` | Scheduling agents onto hardware slots. Resource management. |
| **Crossover / mutation operators on the trinity triple** | `lau-agent-lifecycle/src/lib.rs:826-843` | Arithmetic on three scalars. |
| **Colimit / pullback set operations** | `lau-agent-lifecycle/src/lib.rs:382-410, 523` | Set union/intersection over `KnowledgeSet`. Deterministic. |
| **Conservation checkers** | `lau-agent-lifecycle/src/lib.rs:648-663`; `conservation-checker/`; `conservation-enforcer/` | Assertions about invariants. Belong in a verifier *around* the model, not inside it. |
| **Kintsugi break/repair** | `lau-agent-lifecycle/src/lib.rs:940-993` | Controlled damage + golden patch. A repair *procedure*. |
| **Compiler hot-swap** | `sunset/compiler.py`, `compiler/` | Runtime monkey-patching + A/B gate + rollback. Infrastructure. |
| **FLUX VM / bytecode** | `sunset/flux_vm_bridge.py`, `sunset/flux_ast_compiler.py` | Constraint VM. Deterministic execution substrate. |

### 5.3 The three-way split, stated concretely

**Into weights:**
1. The room MLP (`nerve/room_grid.py`) — this *is* the forward pass, and it is already a parameter dict. The "three minds" would be three subspaces of the 3.4K params (`d=64, h=32, l=16` per room), or three heads on the shared `w1/w2/w3`.
2. The **frozen-but-learnable** trinity weights — the eight hand-set coefficients (`ethos: 0.30/0.25/0.25/0.20`; `pathos: 0.40/0.35/0.25`; `logos: 0.40/0.30/0.30`) are exactly the parameters a Tripartite-LFM would *learn* rather than hard-code.
3. The Hebbian affinity update (`swarm/hebbian_mesh.py:44-48`) — a genuine four-case learning rule over a scalar affinity matrix. Compiles directly into an associative weight matrix.
4. The NEAT/Pythagorean/spectral genomes — parameter-space encodings already designed for crossover.
5. The QD archive — a behavioural-diversity embedding table.

**Must stay external (deterministic machinery):**
1. The lifecycle FSM and its transition guard.
2. The seed bank (sampling + decay bookkeeping) and the archive (storage + retrieval).
3. The WAL, hashing, and identity — audit trail.
4. The VCG auction and PBFT consensus — the *governance* of who breeds and who dies.
5. The intent-confirmation gate and the destructive-action allowlist — human escalation, and the actual kill switch.
6. Hardware survey and thermal calibration — measurement of the physical machine.
7. The conservation *checkers* — they should wrap the model, verifying it, not be inside it.

**The genuinely awkward middle:** the sunset/seed mechanism currently transfers **prose**, not parameters (`sunset/baton.py:437-467`). To make "agents sunset with dignity and seed the next generation" compile into weights, the seed must carry a **weight payload** — a compressed parameter delta or a behaviour vector — rather than an Onboarding document. The one repo that already does this is `lau-agent-lifecycle`, where the inherited unit is a `KnowledgeSet` of `KnowledgeItem`s with **provenance chains** (`README.md:103`). `[inference]` — that is the mechanism worth porting.

---

## 6. Dependents

**Code-level dependents of `sunset-ecosystem`: none found in the org.**

Evidence:
- `gh api 'search/code?q=sunset-ecosystem+user:SuperInstance'` → **50 hits, all prose** in `AI-Writings` (`seed-canon/fleet/sunset-ecosystem.md`, `docs/cross-system/sunset-ecosystem.md`, `invitation/examples/sunset.md`, `the-18-bridges.md`, …), `SuperInstance/SuperInstance` (`fleet-canon/tier1.txt`, `docs/essays/`), and `SuperInstance/flux-tensor-midi/SYNERGY.md`.
- `gh api 'search/code?q=SuperInstance/sunset-ecosystem+filename:pyproject.toml'` → **0 hits**. Same for `filename:Cargo.toml` → **0**, `filename:package.json` → **0**.
- `gh api 'search/code?q=sunset_ecosystem+user:SuperInstance'` → **1 hit**, `AI-Writings/journals/project-the-engineer.md` (prose).
- `gh api 'search/code?q=lau-agent-lifecycle+user:SuperInstance'` → **0 hits**.
- `gh api 'search/code?q=SeedBank+user:SuperInstance'` → **2 hits**, both prose: `AI-Writings/seed-canon/papers/paper-154.md`, `SuperInstance-papers/docs/MICROBIOME_ARCHITECTURE.md`.
- `gh api 'search/code?q=trinity_score+user:SuperInstance'` → **1 hit**, prose: `AI-Writings/fleet-essays/2026-05-23-06-07/fleet-synergy-audit-2026-05-23.md`.

**Conclusion: `sunset-ecosystem` is a leaf.** It integrates *outward* (it declares Tier-1/2/3 dependencies on `constraint-theory-core`, `flux-os`, `plato-agent-academy`, `cocapn-plato`, `cocapn-health`, `git-agent-standard`, `fleet-consciousness-dashboard`, `Equipment-Swarm-Coordinator`, `oracle1-vessel`, `conservation-law-rs`, `spectral-fleet-rs`, `SuperInstance`, `si-cli`, `si-fleet-api`, `si-core-c`, `si-runtime-*` — `README.md:1059-1093`), but **nothing in the org depends on it.** `[inference]`

### 6.1 Related / adjacent repos (what each adds)

| Repo | Adds | Evidence |
|---|---|---|
| `sunset-quilt-page` | The **runnable witness** of the sunset canon. Two zero-dependency HTML pages (891 + 490 lines) implementing the trinity product, the three documents, the SeedBank, and four spawn patterns. `README.md:24`: "From the [sunset ecosystem](https://github.com/SuperInstance/sunset-ecosystem)". It is the only place the "dignity" framing is *shown* rather than asserted. | `sunset-quilt-page/README.md:3-24` |
| `lau-agent-lifecycle` | The **categorical formalisation** of the same lifecycle: colimit/pullback/kintsugi/monad, with real Rust and ~70 tests. Adds the *proof vocabulary* sunset-ecosystem lacks, and the only **provenance-carrying inheritance** in the estate. | `lau-agent-lifecycle/src/lib.rs:382-993` |
| `synesis-agents` | The **agent-shaped** triad with explicit I/O contracts and veto rights (EthosResult / A2AManifest / LogosResult). The best source for "what does each mind consume and emit" — but with an incompatible ordering. | `synesis-agents/*_AGENT.md:30-56` |
| `tripartite-agent` | The **layered ship-crew topology**: Ethos upstream gate, Logos ‖ Pathos, plus a model-routing table (reasoning / coding / creative model per role). The closest prior art to Tripartite-LFM. | `tripartite-agent/TRIPARTITE-AGENT.md:9-99` |
| `Equipment-Consensus-Engine` | The **weighted-voting** variant of the triad, with domain-adaptive weights and cross-examination. Real TypeScript (3,439 lines). | `Equipment-Consensus-Engine/src/*.ts` |
| `plato-afterlife` | **Decaying ghost tiles** — knowledge survives agent death but loses confidence unless reinforced by living agents; reanimation by adopting ghost knowledge. A *graduated* preservation model vs sunset-ecosystem's binary archive/sunset. | `plato-afterlife/README.md:7-14` |
| `hermit-crab-ecology` | The **prose theory** of molting/shell-swapping, and a rigorous formalisation of `γ + η = C` where γ = KL(prior‖uniform) and η = conditional entropy. The most mathematically careful treatment of the conservation idea in the estate — but it is *math-and-metal/*.md essays, not code. | `hermit-crab-ecology/math-and-metal/01_CONSERVATION_MATH.md:11-70` |
| `lau-conservation-experiment` | The **falsification harness** for conservation claims (Landauer + free energy + H¹ ≈ const), with adversarial break-the-law tests and temperature sweeps. | `lau-conservation-experiment/README.md:9-19` |
| `conservation-law` | The **γ + H = C meta-law** as a Rust crate with Noether / Kirchhoff / thermodynamics framings, violations, and scaling analysis. | `conservation-law/README.md:1-70` |
| `conservation-languages` | The **ternary fleet law** `γ + η = log₂(3)` in nine languages with benchmarks. The real, code-backed member of the option-(c) family. | `conservation-languages/README.md:1-50` |
| `fleet-twilight` | **Nothing** — it is a 28-line Cloudflare Worker serving a static HTML page (`src/worker.ts` has no sunset logic at all; the word "sunset" appears once, in the page title). A stub. | `fleet-twilight/src/worker.ts` (28 lines) |
| `superinstance-agent-trait` | A two-method `Agent` trait with enforced lifecycle transitions. Small (16 KB). A candidate *interface* to borrow for the Tripartite-LFM boundary. | org listing: "Two-method Agent trait with enforced lifecycle transitions and structural conservation for the SuperInstance fleet" |
| `superinstance-agent` | Vessel traits, lifecycle, orchestration types. The natural place to define a shared trait across the estate. | org listing: "Agent abstractions for the SuperInstance fleet — vessel traits, lifecycle, and orchestration types" |
| `SuperInstance-papers` | **Vendors a copy** of `Equipment-Consensus-Engine` at `SuperInstance_Ecosystem/repos/Equipment-Consensus-Engine/` (including `src/ConsensusEngine.ts`, `src/ConflictResolution.ts`) — a mirror, not a fork with independent history. Also holds `experiments/01-conservation-law.md` (D + F = C). | `gh api 'search/code?q=from+ethos+import'` hits |
| `AI-Writings` | The **narrative home** of the estate's math: `agents-and-ai/THE-CONSERVATION-CONSTANT.md` (the 1.283 constant, as fiction), `essays/THE_SELF_DESCRIBING_PROOF.md`, `essays/THE_GHOST_IN_THE_CONSERVATION_LAW.md`, `essays/THE_FORGOTTEN_VARIABLE.md`, `seed-canon/fleet/sunset-ecosystem.md`, `docs/cross-system/sunset-ecosystem.md`. | file paths above |

---

## 7. Corrections to our assumptions

1. **Our Pathos/Logos/Ethos ordering is very likely inverted.** Read positionally, the briefing's "hardware-centric, application-centric, user-centric" = Pathos/Logos/Ethos means Pathos=hardware, Ethos=user. The estate's dominant canon — `sunset-ecosystem` (README + all three modules + `lessons/07`), `sunset-quilt-page`, and `tripartite-agent` — assigns **Ethos=hardware/constraints, Logos=code/execution, Pathos=human/UX**. Logos is the only axis that agrees across canons. **Fix: Ethos=hardware, Logos=application, Pathos=user.**

2. **"Trinity" in this estate means a *multiplicative score*, not a *decomposition*.** The dominant reading (`sunset/trinity_scorer.py:23`, `swarm/tournament.py:52-54`, `sunset-quilt-page/claude.html:180`) is one product, three measurement channels, zero-kills. The *decomposition* reading (three distinct minds with separate I/O and separate decision rights) exists only in `tripartite-agent` and `synesis-agents`, both of which are **documentation-only** — no code. **If Tripartite-LFM needs three minds with separate decision rights, that is new work, not a port.**

3. **The two estates' Ethos ordering is contradictory, not merely different.** `tripartite-agent`: Ethos gates upstream, before Logos and Pathos. `synesis-agents`: Ethos runs *last* with veto power, after Pathos has already scoped the request and Logos has already produced a solution. These cannot both be compiled. One must be chosen. **We recommend the `tripartite-agent` ordering** (Ethos upstream), because it matches the hardware-centric framing and because upstream gating is cheaper than post-hoc veto — a downstream veto has already paid for the solution.

4. **"Agents sunset with dignity" transfers prose, not state.** The seed is an `Onboarding` **document** (`sunset/sunset_documents.py:45-62`), built from free-text fields (`sunset/baton.py:437-467`). Weights, room state, and interaction history are **not** inherited. `sunset/generation_runner.py:199-211` is a stub: children are three literal strings with a score attached. If Tripartite-LFM wants "seed the next generation" to mean anything at the level of weights, **the seed must carry a parameter payload** — and the only prior art for that is `lau-agent-lifecycle`'s `KnowledgeItem` with a **provenance chain** (`README.md:103`).

5. **"What decides which parts survive" is a two-scalar rule, not a rich one.** `sunset/seed_bank.py:28-32`: `weight = relevance × novelty / (1 + times_selected)`, where `relevance = max(trinity_composite, 0.1)` and `novelty = (creative_count + wiki_count)/2` (`sunset/baton.py:215, 431-436`). **"Novelty" is a count of things produced, not semantic novelty.** Selection is weighted random sampling (`seed_bank.py:88`), not argmax.

6. **The conservation claim in `lau-agent-lifecycle` is none of (a)–(d).** It is a **monotonicity predicate** (`src/lib.rs:648-663`): knowledge count non-decreasing, domains non-shrinking. No scalar, no constant, no equation. Calling it "conservation" alongside `γ+η=log₂(3)` or `γ+H=1.283−0.159 log V` is a category error. **Its two "adjunctions" are verified vacuously** (`src/lib.rs:786-789` asserts only `embedded.len() > 0 && pi0.count() > 0`; `:990-992` asserts only `knowledge.len() > 0 && phase == Work`). The categorical theorems in the README have **no proof artefacts** in the repo.

7. **Option (b), `γ+H = 1.283 − 0.159 ln V`, is prose about a regression — and the estate's own authors think it's dilution.** It lives in `AI-Writings` essays and in a science-fiction story (`THE-CONSERVATION-CONSTANT.md`). The variables are **ecosystem statistics**: γ = Gini coefficient of crate size distribution, H = Shannon entropy of the dependency distribution, V = number of crates (`THE_FORGOTTEN_VARIABLE.md:25`). It is a measurement *of* the codebase, not a constraint *on* it. `THE_SELF_DESCRIBING_PROOF.md:144` says the `-0.159 log V` term "is probably just regression dilution." **Do not compile this into weights.**

8. **Option (c) is the only one of the four with real code, but it is a *different variable set*.** `γ + η = C` with γ = mutual information (coupling) and η = conditional entropy (noise), C = log₂(3) for the ternary alphabet — Shannon's chain rule (`conservation-languages/README.md:33-50`), implemented in nine languages. Note it is **equality**, not ≤. Meanwhile `sunset-ecosystem/lessons/17-conservation-law-proof.md:15` has `γ + H ≤ log₂(K)` where γ = **connectivity** and H = **Shannon entropy of agent states** — a *different* γ, a *different* H, and a *different* derivation (information budget vs. channel capacity). **Three different meanings of γ live in this estate:** compute entropy (README:1128), connectivity (lessons/03, lessons/17), and coupling (conservation-languages). η is even worse: headroom (README:1128), Fisher efficiency (MATHEMATICAL_STRUCTURES.md:82), and noise (conservation-languages).

9. **The "sunset" in `sunset-ecosystem` is heavily *relative*, not absolute.** The dominant trigger is **Pareto domination** (`lessons/07-trinity-scoring.md:21-23`, `swarm/tournament.py`), with the absolute product-zero rule and the 0.01 threshold as secondary. `sunset/agent.py:61-63` shows `advance()` is an **unvalidated** transition (`self.phase = new_phase` — no guard), while `swarm/lifecycle_fsm.py:139-142` *does* raise on invalid transitions. **If the FSM is a safety property, use the strict one.**

10. **The repo's own documentation is unreliable in its API examples.** `SunsetAgent`, `score_pathos_connection`, and `agent.epilogue` **do not exist**; `score_ethos_connection` is called with the wrong signature in the README (`README.md:231-239` vs `ethos/trinity_connection.py:39-46`). Three separate invented APIs appear twice each (usage + API Reference). **Do not port from the README — port from the module source.** Test counts are also inconsistent *within* the repo (README: 8,729; CHANGELOG: 2,065; actual static count: 8,786 across 475 files), and the fleet-size claim (598 repos / 209 SuperInstance) is off by ~27× (actual: 5,508 repos).

11. **There is no neural substrate in the sunset path — but there IS one in the fleet.** The substrate is `nerve/room_grid.py`: a 3.4K-parameter forward-only MLP per room, random-initialised (`:117-129`), with a near-identity `w3` for diversity preservation. `README.md` §nerve/: "Hardware-aware adaptive forward engine. Each room = 3.4K params. **No training, no backprop.**" The only *learning* rule in the whole estate is the Hebbian affinity delta (`swarm/hebbian_mesh.py:44-48`). **The trinity score is not computed by the room MLP** — it is computed by three separate Python scorers over hardware surveys, interaction logs, and codebase surveys. **Nothing in `sunset-ecosystem` connects the three minds to the 3.4K-param forward pass.** That missing link is precisely Tripartite-LFM's job.

12. **Nothing depends on `sunset-ecosystem`.** Zero dependents in `pyproject.toml`, `Cargo.toml`, or `package.json` across the org; all 50 code-search hits are prose in `AI-Writings`. It is a leaf, so porting from it carries **no migration risk** — and equally, it carries **no ecosystem adoption**.

13. **`fleet-twilight` is a stub.** 28-line Cloudflare Worker, no sunset logic, despite the description "Graceful degradation and sunset planning for vessels." **Its description, not its code, is what it contributes.** Do not cite it as evidence of a sunset mechanism.

14. **The most valuable unexploited prior art is `lau-agent-lifecycle`'s inheritance model**, not its category theory. The `KnowledgeSet`/`KnowledgeItem` with **provenance chain** (`README.md:103-114`) is the only artifact in the estate where *what a dead agent knew* is a first-class, queryable, inheritable object with dual/single provenance. Its "categorical" dressing is mostly notation over set operations.

---

## Appendix: files read

**`sunset-ecosystem`** (1,435 tracked files, 1,035 `.py`):
`README.md` (1,600+ lines), `CANON.md`, `AGENT.md`, `CHANGELOG.md`, `ethos/{__init__,trinity_connection,hardware_survey,stress_test,thermal_auto_calibrate,agent_allocator}.py`, `pathos/{__init__,trinity_connection,need_tracker,moment_scorer,interaction_log}.py`, `logos/{__init__,trinity_connection,intent_protocol,codebase_state,decision_log,decision_journal,signed_wal,mmap_wal,generation_memory,compression_utils,a2a_identity,a2a_protocol}.py`, `sunset/{__init__,agent,seed_bank,sunset_documents,tensor_archive,generation_runner,baton,trinity_scorer}.py`, `swarm/{tournament,lifecycle_fsm,hebbian_mesh,information_geometry_breeding,neural_topology_breeding}.py`, `nerve/room_grid.py`, `fleet/conservation_spectral_bridge.py`, `fleet/hamiltonian_constraints.py`, `lessons/03-conservation-law-γ-+-h.md`, `lessons/07-trinity-scoring.md`, `lessons/17-conservation-law-proof.md`, `docs/MATHEMATICAL_STRUCTURES.md`, `docs/SPEC-TUTOR.md`.

**Other clones read:** `lau-agent-lifecycle` (`README.md`, `src/lib.rs` 1,213 lines, `tests/integration.rs` 967 lines), `fleet-twilight` (`src/worker.ts`), `sunset-quilt-page` (`README.md`, `claude.html` 891 lines, `minimax.html` 490 lines), `Equipment-Consensus-Engine` (`README.md`, `src/WeightCalculator.ts`, `src/TripartiteDeliberation.ts`, `src/index.ts`), `synesis-agents` (`ETHOS_AGENT.md`, `PATHOS_AGENT.md`, `LOGOS_AGENT.md`), `tripartite-agent` (`TRIPARTITE-AGENT.md`), `plato-afterlife` (`README.md`), `hermit-crab-ecology` (`README.md`, `math-and-metal/01_CONSERVATION_MATH.md`), `lau-conservation-experiment` (`README.md`), `conservation-law` (`README.md`), `conservation-languages` (`README.md`), `agent-spectrum-os`, `superinstance-agent-trait` (listings).

**Fetched via raw.githubusercontent:** `AI-Writings/agents-and-ai/THE-CONSERVATION-CONSTANT.md`, `AI-Writings/essays/THE_GHOST_IN_THE_CONSERVATION_LAW.md`, `AI-Writings/ESSAYS/THE_SELF_DESCRIBING_PROOF.md`, `AI-Writings/essays/THE_FORGOTTEN_VARIABLE.md`, `AI-Writings/plans/COMPETITION-VERDICT.md`, `SuperInstance-papers/experiments/01-conservation-law.md`.

**Scratch artefacts left in `research/`:** `_all_repos.tsv` (5,508-row org repo listing), `_repos/` (18 cloned repos), `conservation_constant.md` (fetched AI-Writings file), `tmp.md` (last fetch). Deletable.
