# Compile Lineage — what "compiled" actually means in the SuperInstance estate

**Role:** compile-lineage scout. **Date:** 2026-12-28.
**Targets:** `SuperInstance/open-mind`, `SuperInstance/engine-ensign`, plus estate-wide search.
**Method:** read-only. `gh api` (repo/tree/contents/code-search), plus shallow clones of the repos
actually inspected, all inside `/home/proart/projects/tripartite-lfm/.research-cache/` (retained on disk
for verification; it is a gitignored scratch directory, reproducible from Appendix A). Nothing on GitHub was created, modified, pushed or deleted. Every code quote
below is verbatim; line numbers are from the file as cloned at the default branch.

**Notation.** `[inference]` marks my reasoning where the code does not state it.
`[unverified]` marks something I could not confirm by running it (usually a missing GPU/torch,
a missing dependency, or a claim in prose I did not execute).

---

## 0. Orientation — what the two targets actually are

| repo | language / size | description (verbatim from GitHub) | pushed |
|---|---|---|---|
| `open-mind` | Python, 92,404 KB | "open-interpreter that KNOWS your code. Ingest any repo → parse every function → build muscle memory → tripartite execution decisions. Multi-language (Python, Rust, C, JS) via tree-sitter." | 2026-08-04 |
| `engine-ensign` | Python + C, 1,693 KB | "ESP32 engine monitoring agent — git-native, tripartite-compiled. The Doctor lives in the repo." | 2026-08-19 |

Both are derivatives of *open-interpreter* (open-mind ships `interpreter/archive/` with the original
open-interpreter files: `interpreter/archive/interpreter.py`, `interpreter/archive/get_hf_llm.py`,
`interpreter/archive/system_message.txt`). **[inference]** The word "compiled" in both descriptions is
marketing for two different, unrelated mechanisms; neither is model compilation.

---

## 1. What does "muscle memory" actually mean in `open-mind`?

### 1.1 The claim

`open-mind/README.md:10`:

> Ingest any repo. Build muscle memory. Flex by intent.

`open-mind/AGENT.md:7`:

> I watch over open-mind. open-interpreter that KNOWS your code. Ingest any repo → parse every function → build muscle memory → tripartite execution decisions. Multi-language (Python, Rust, C, JS) via tree-sitter.

### 1.2 The representation is a *record*, not parameters

The word "muscle memory" appears in `open-mind` only in docs and README (verified: grep for
`muscle` over `*.md,*.py,*.rs,*.sh` hits only `README.md:10`, `README.md:399`,
`README.md:412`, `AGENT.md:7`, `docs/TRIPARTITE-GUIDE.md:3`, `docs/TRIPARTITE-GUIDE.md:164`,
`docs/GETTING-STARTED.md:157/165/167/169/212`). **There is no `muscle` module in `open-mind` at
all.** The implementation lives in a *different repo*: `SuperInstance/openmind` (the standalone package
that `open-mind/README.md:399` points at).

### 1.3 The real implementation: `openmind/muscle.py`

The unit of "muscle memory" is a `Chord` — a **flat dataclass of metadata, serialised as JSON**.

`SuperInstance/openmind/openmind/muscle.py:41-60`:

```python
@dataclass
class Chord:
    """A compressed, callable function shape — the agent's muscle memory.
    ...
    """

    name: str                          # Function name (the "chord name")
    module: str                        # Module path
    signature: str                     # Type signature (shape of the chord)
    intent_keywords: list[str]         # Words that trigger this chord
    decision: str                      # HARDCODE/MODEL/HYBRID/CACHED
    docstring_summary: str             # First line of docstring
    call_count: int = 0                # How many other functions call this
    called_by: list[str] = field(default_factory=list)
    has_tests: bool = False
    source_hash: str = ""              # Hash of source for change detection
```

Note what is **absent**: no weights, no tensors, no gradient, no loss, no checkpoint. The entire
"model" is `name/module/signature/keywords/decision/docstring/callers/tests/md5(source)`.

### 1.4 What is retrieved at runtime, and how

Retrieval is **string matching over the chord table**, not vector search. `muscle.py:62-90`:

```python
    def matches(self, query: str) -> float:
        """How well does a query match this chord? Returns 0.0-1.0.

        Scoring:
        - Exact name match: 1.0
        - Name contains query: 0.8
        - Keyword match: 0.6 per keyword
        - Module contains query: 0.3
        """
        q = query.lower().strip()
        name_lower = self.name.lower()

        if name_lower == q:
            return 1.0
        if q in name_lower:
            return 0.8
        if name_lower in q:
            return 0.7

        # Keyword matching
        kw_matches = sum(1 for kw in self.intent_keywords if len(kw) >= 3 and (q in kw.lower() or kw.lower() in q))
        if kw_matches:
            return 0.6 * min(kw_matches / max(len(self.intent_keywords), 1), 1.0)

        # Module match
        if q in self.module.lower() and len(q) >= 3:
            return 0.3

        return 0.0
```

`muscle.py:131-144` (@recall@) scans **every** chord, scores, sorts, returns the top-k with score > 0.
That is O(n) over the repo's function count with no index — "O(1) lookup" is claimed in the module
docstring at `muscle.py:12-13` ("Index by intent (name, keywords, callers) for O(1) lookup") but the
implementation is a linear scan. **[inference]** The docstring overstates; the code is a linear scan.

The runtime entry point is `flex()`, `muscle.py:151-197`, which returns a `Reflex` (an execution
*plan*, `muscle.py:93-108`) mapping the decision to one of four strategies:

```python
        strategy_map = {
            "HARDCODE": "direct",
            "CACHED": "cached",
            "MODEL": "generate",
            "HYBRID": "hybrid",
        }
```

Unknown intents become a `MODEL` reflex with `confidence=0.0` and a `generator_hint`
(`muscle.py:169-183`). Note that even for `HARDCODE`, `flex()` returns a *plan* — the caller must
still execute the function by importing it. Nothing is inlined into a weight tensor.

### 1.5 The learning rule

`MuscleMemory.build()` (`muscle.py:201-273`) assigns each function a decision via the tripartite
synchronizer, then extracts keywords:

```python
            is_hot = len(func.called_by) >= 2
            app = TriApplicationProfile(
                latency_requirement_ms=10 if is_hot else 200,
                accuracy_requirement=0.95 if func.has_tests else 0.7,
                safety_critical=len(func.called_by) >= 5,
                scale=max(1, len(func.called_by) * 10),
                deterministic=is_hot,
            )

            decision = sync.decide(hw_profile, app, user_profile)
```

Keywords come from name parts, arg names, docstring words and callees (`muscle.py:324-352`).

**There is no learning rule in the gradient sense.** The only "update" over time is re-ingestion:
`open-mind/interpreter/induction/spreader.py:267-280` (@_pass_5_monitor@) re-clones and re-vectorises
the repo, appending new rows to the SQLite vector DB (`vector_builder.py:201-218`). Nothing is
optimised; nothing is fitted.

### 1.6 The "vectors" are hash projections, not learned embeddings

`open-mind/interpreter/induction/vector_builder.py:46-65`:

```python
def _simple_hash_embed(text: str, dim: int = 128) -> list[float]:
    """Simple deterministic embedding using hash-based projections.

    This is a fallback when no embedding model is available.
    Not semantically meaningful but provides consistent vectors for lookup.
    """
    vector = [0.0] * dim
    # Split into chunks, hash each chunk, project into vector
    words = text.lower().split()
    for i, word in enumerate(words):
        h = int(hashlib.md5(word.encode()).hexdigest(), 16)
        for j in range(dim):
            seed = h + j
            vector[j] += math.sin(seed * 0.1) * (1.0 / (i + 1))
```

The docstring says it plainly: *"Not semantically meaningful but provides consistent vectors for
lookup."* The class docstring (`vector_builder.py:80-85`) says "Can optionally use a real embedding
model via LiteLLM" — but the `embed_fn` hook is **never** wired to a model anywhere in the repo
(verified: grep for `embed_fn` returns only `vector_builder.py` itself; the only LiteLLM imports in
the repo are chat-completion paths in `interpreter/core/respond.py` and `interpreter/llm/*`). So the
*default and only* embedding is the MD5/sine hash above.

The stored vectors live in a local SQLite table `vectors` (`vector_builder.py:104-125`); search is an
**exhaustive scan** with cosine similarity (`vector_builder.py:236-273`) — no ANN index.

### 1.7 Is any of it consumed by the running interpreter?

No. Verified by grep: `search_input` / `search_output` / `VectorBuilder(` appear only in
`demo_full_pipeline.py:116`, `tests/run_all_inductions.py:40`, `tests/test_induction.py:214-227`,
`tests/test_induction_real.py:28`, and inside `spreader.py` itself. **The chat interpreter never
queries the induction vectors.** `interpreter/rag/get_relevant_procedures.py` — the only "RAG" module —
is unrelated: it POSTs to `https://open-procedures.replit.app/search/` (line 10) for third-party
tutorials.

### 1.8 Verdict for Q1

**"Muscle memory" = retrieval over parsed structure.** Specifically: AST-extracted function metadata,
stored as JSON/SQLite rows, retrieved by substring/keyword matching, and used to *route* a call to one
of four execution strategies (call it / cache it / ask an LLM / hybrid). **Nothing is trained.**
There is no parameter, no optimiser, no loss and no adapter anywhere in `open-mind` or in
`SuperInstance/openmind`. The naming ("chord", "muscle", "spinal reflex") is metaphor for
*pre-classified dispatch*.

---

## 2. What does "tripartite-compiled" mean in `engine-ensign`?

### 2.1 The word "tripartite" in the repo is Pathos / Logos / Ethos — three *documents*

`engine-ensign/tripartite/` contains exactly three files: `ethos.md`, `logos.md`, `pathos.md`.
They are prose decision frameworks:

- `tripartite/pathos.md` — presentation: which colours mean what, night-mode rules, buzzer design.
- `tripartite/logos.md` — "the faculty that generates working code from hardware constraints".
- `tripartite/ethos.md` — escalation policy, alert levels, and the trust-score rule.

**There is no code implementing any of the three.** The repo's Python is 4 files
(`tools/ensign_sense.py`, `tools/generate_config.py`, `tools/dashboard_designer.py`,
`tools/sensor_guard.py`); grep for `trust` over `*.py` returns **zero** hits, while
`tripartite/ethos.md:31-41` specifies:

```
Ethos maintains a trust score for each sensor:

trust = 1.0 (initial)
on correct alert: trust += 0.05 (max 0.95)
on false alarm: trust -= 0.15
on missed event: trust -= 0.30
on confirmed accurate: trust += 0.02

A sensor with trust < 0.4 is flagged as unreliable.
```

So the "learning rule" of Ethos exists only as a markdown rule with no implementation.

### 2.2 What *is* compiled: a Python source-code generator

The only real "compiler" in the repo is `tools/generate_config.py`, described in the repo itself as
"the dynamic compiler" (`tools/generate_wiring_diagram.md:5`, `protocol/vessel_mqtt.md:72`):

> The dynamic compiler generates both the firmware code AND the physical wiring diagram from the same config. If you change the config, both update. The twin's wiring IS the human's wiring.

It takes a CLI spec and writes C sources. `tools/generate_config.py` (`main()`, line 729) writes six
files plus a dashboard:

```python
    files = {
        "config.h": generate_config_h(args.engine, sensor_list, display, thresholds, args.platform),
        "sensors.h": generate_sensors_h(args.engine, sensor_list),
        "display.h": generate_display_h(display),
        "main.c": generate_main_c(args.engine, sensor_list, display),
        "platformio.ini": generate_platformio_ini(args.engine, sensor_list, display, args.platform),
        "README.md": generate_readme(args.engine, sensor_list, display, thresholds),
    }
```

Thresholds come from a static table `DEFAULT_THRESHOLDS` (`:139-165`) selected by a name heuristic
(`guess_engine_class`, `:167-174`: "cummins"/"cat"/"6bta" → `diesel_heavy`, etc.). This is
**text templating in the programming-language sense**, with the "source of truth" being a spec dict —
not distillation, not training, not a semantic compiler. `generate_main_c` (`:373`) emits a fixed
`setup()`/`loop()` skeleton with `check_alerts()` comparing `engine.coolant_temp_c >= TEMP_REDLINE`
against `#define`d thresholds.

### 2.3 What runs on the ESP32 versus the host

**ESP32 (firmware):** `firmware/{yanmar_4lh-ste,cummins_6bta,generic_diesel,dual_outboard}/` each hold
`main.c`, `config.h`, `sensors.h`, `display.h`, `platformio.ini`, `README.md`. The ESP32 reads
sensors, evaluates thresholds, drives the display and the buzzer. `generic_diesel/main.c:34,51,63`
calls `init_display()`, `read_all_sensors()`, `update_display()`.

**Host (Python):** `tools/` — `generate_config.py` (codegen), `dashboard_designer.py` (JSON layout
edits), `ensign_sense.py` (906 lines; a signal-processing "room" with a pure-Python fallback mirroring
an external "elephant" package), `sensor_guard.py` (NaN/Inf rejection).

**The agent itself is prose.** `README.md` and `PHILOSOPHY.md` describe "The Doctor" living in the repo
(`agent/identity.md`, `agent/maintenance_log.md`, `agent/design_decisions.md`, `agent/preferences.md`,
`agent/alerts/history.md`). Those are markdown files. `README.md`:

> The ESP32 displays a number. The agent tells a story. Same data, different dimension.

There is no agent runtime in this repo that reads those files and acts. **[inference]** The "agent" is
the repository itself plus an LLM pointed at it — the mechanism is prompt-context, not code.

### 2.4 Verdict for Q2

"Tripartite-compiled" = **a codegen step plus three markdown documents named Pathos/Logos/Ethos.**
The compilation target is C source text and dashboard JSON, produced by string templates from a
Python dict. The ESP32 runs the generated firmware; the host runs the Python tools. No model is
involved on either side. Nothing is trained, nothing is distilled, and the "tripartite" faculties have
zero code behind them.

---

## 3. Is anything in this estate actually trained?

This is the load-bearing question (it corresponds to `claim-survival-ledger.md` row **2.6**, which the
ledger predicts "will not narrow" and marks as "the most fragile claim and the most important").
**The answer is: yes, in three places — but not where the estate's own distillation claims live.**

### 3.1 Yes — `agent-world`: a real behaviour-cloning student with a real loss

`SuperInstance/agent-world` (JavaScript + Python) runs a Minecraft world on the **Jetson AGX Thor**
with four builder bots, a served small model on the box ("d1-2B :8094 (the reflex)", `README.md:19`),
and a "gym" lab that records the community's play as Minari datasets and trains a student on it.

`agent-world/gym/agent_world_gym/student.py:1-9` (module docstring):

```python
"""The smoke student: behaviour cloning, in numpy.

The question the desk asked: **does a student that watches the community
beat a student that does not?** The smoke version of that question is a
behaviour-cloning student — a softmax linear policy over the state's
facts, trained on the recorded frames by maximum likelihood — measured
against a random policy on the same episodes, with the world's own
achievements-equivalent as the score: **projects and gathers per
episode**.
```

The training loop, `student.py:133-164` — a genuine cross-entropy loss, gradient computation, gradient
step, L2 regularisation, deterministic seed:

```python
    def fit(self, features: np.ndarray, actions: np.ndarray) -> dict[str, Any]:
        """Maximum likelihood, full batch, plain gradient descent.

        Full batch on purpose: the frames are a few thousand at most, the
        matrix work is milliseconds, and a deterministic optimiser means a
        number can be reproduced from the seed alone.
        """
        x = np.asarray(features, dtype=np.float32)
        y = np.asarray(actions, dtype=np.int64)
        ...
        onehot = np.zeros((n, self.n_actions), dtype=np.float32)
        onehot[np.arange(n), y] = 1.0

        for _ in range(self.iterations):
            probabilities = self._softmax(x @ self.weights + self.bias)
            error = probabilities - onehot
            gradient_w = (x.T @ error) / n + self.l2 * self.weights
            gradient_b = error.mean(axis=0)
            self.weights -= self.learning_rate * gradient_w
            self.bias -= self.learning_rate * gradient_b
            loss = float(
                -np.mean(np.log(np.clip(probabilities[np.arange(n), y], 1e-12, 1.0)))
            )
            self.history.append(loss)
```

Weights are checkpointed (`student.py:204` `save`, `student.py:225` `load`), the split is by
**whole episode** to prevent leakage (`student.py:64-79`; `train_student` at `student.py:254`), and
there are two measured scores: *agreement* (held-out frames where the student's greedy choice matches
the community's) and *projects/gathers per episode* (`student.py:19-27`).

Measured results, `agent-world/NOTES.md:615-618` and `:717-720`:

```
The students: `bc-community`: 48,163 training frames,
24,225 held out (whole episodes), held-out agreement **0.951**,
training agreement 0.733.
...
The rollouts (gathers per 6-step episode, the world's own units):
**bc-community 6.00** (seeds 6, 6, 6), **random 4.00** (seeds 3, 5,
4), **bc-private 2.00** (seeds 0, 0, 6).
```

This is the closest thing in the estate to Tripartite-LFM: **record an agent's behaviour → build a
dataset → train a policy with a real loss → deploy the trained artefact as the fast path**, with the
held-out measurement and an honest negative in the same file ("Projects 0.00 for every arm: the
gatherer never builds, so the other half of the achievements-equivalent needs the builder's role
rolled out").

Its own framing is the most useful sentence in the estate for our purpose (`student.py:11-17`):

```python
Why numpy and not a framework: the point of this stage is the *pipeline*
(the world's frames → a dataset → a student → a score in the world's own
units), not the student's capacity. A linear softmax policy is the
honest floor: it can only read the state facts and pick an option, so a
number that moves is evidence about the data and the contract, not about
the model class. Stable-Baselines3 is the next step, on the same
datasets, and the datasets are what it would read.
```

### 3.2 Yes — `SuperInstance-papers/simulations/`: real training loops with real losses

These are *simulations*, not production, but they are genuine gradient code with committed
implementations. Search evidence: org-wide code search `org:SuperInstance "loss.backward()"` returns
56 hits, `"torch.optim"` 46 hits; `"from transformers import" "Trainer"` returns exactly 1.

| file | what is trained | objective (verbatim) |
|---|---|---|
| `simulations/dreaming/vae_training.py:133-163` | a VAE (encoder/decoder, reparameterize) | `recon_loss = F.mse_loss(x_recon, x, reduction='mean')`; `kl_loss = -0.5 * torch.sum(1 + log_var - mean.pow(2) - log_var.exp())`; `total_loss = recon_loss + self.config.beta * kl_loss`; trained by `VAETrainer` (Adam, `:262-310`) |
| `simulations/meta/maml_vs_reptile.py:193-203` | a meta-learner | `meta_loss = torch.stack(task_losses).mean()` then `meta_loss.backward()`; `RegressionTask.compute_loss` is MSE (`:100-101`) |
| `simulations/dreaming/mb_rl.py:185-229, 353-397` | Dyna & Dreamer policies | `value_loss = F.mse_loss(value_pred, target)`; `policy_loss = -action_log_prob * advantage` (Dyna) / `-(action_log_probs * advantages).mean()` (Dreamer) |
| `simulations/federated/convergence.py:86-121` | a FedAvg colony | `criterion = nn.CrossEntropyLoss()`; `loss.backward(); optimizer.step()`; `fedavg_aggregation` at `:171` |
| `simulations/lora/composition.py:76-131, 415-470` | **LoRA composition weights** | `recon_loss = torch.norm(delta_target - delta_combined) ** 2`; `reg_loss = lambda_reg * torch.sum(w ** 2)`; `loss = recon_loss + reg_loss`; Adam over composition weights |
| `simulations/meta/plasticity.py:115-127` | a synaptic weight matrix under Hebbian/Oja/RPRO/BCM rules | `delta = eta * np.outer(pre, post)` (Hebbian); Oja adds `- alpha * post_j**2 * w_ij` |
| `simulations/advanced/metalearning/quickstart.py:96-186` | MAML & Reptile quickstart | `loss = nn.functional.mse_loss(...)`; `loss.backward()` |
| `production/distributed_training/example_cifar10.py:28-201` | a CIFAR-10 CNN with checkpoints | `criterion = nn.CrossEntropyLoss()`, `trainer._save_checkpoint(...)` |
| `research/phase8_validation/pytorch_models.py:114-230` | ResNet/BERT/GPT validators | `loss = criterion(outputs, targets)`; note `_simulate_training` / `_simulate_finetuning` (`:220-232`, `:421-432`) fabricate losses as `2.0 - 1.5*(epoch+1)/num_epochs` — this file mixes real and simulated |

**[unverified]** I could not execute these (no torch in this environment). They are real gradient code
by inspection; whether the runs were ever executed, and with what seeds, is not established here.

### 3.3 Yes — `flux-tensor-midi`: a Hebbian weight layer, in production shape

`SuperInstance/flux-tensor-midi/hebbian_layer.py` implements exactly the weight-graph idea the estate's
papers only sketch, including a CUDA kernel for hot-path updates.

`hebbian_layer.py:62-66`:

```python
# Hebbian hyperparameters (tunable at runtime via HebbianRouter)
DEFAULT_LR: float = 0.01          # learning rate η
DEFAULT_DECAY: float = 0.001      # weight decay λ  (prevents runaway growth)
DEFAULT_NOVELTY_THRESHOLD: float = 0.15   # freq below this → novel tile
DEFAULT_HABITUATION_THRESHOLD: float = 0.70  # freq above this → habituated tile
```

`hebbian_layer.py:708-709` (CUDA source):

```
# Formula: w_new[i,j] = w[i,j] + lr * pre[i] * post[j] - decay * w[i,j]
#        = w[i,j] * (1 - decay) + lr * pre[i] * post[j]
```

`hebbian_layer.py:880-884` (numpy fallback):

```python
    def _update_numpy(self, pre: np.ndarray, post: np.ndarray) -> None:
        # outer product: delta[i,j] = lr * pre[i] * post[j]
        delta = self.lr * np.outer(pre, post)
        self._weights += delta - self.decay * self._weights
```

This is the `Δw = η·x·y` with decay that `claim-survival-ledger.md` row 2.2 calls "paper-only".
**[unverified]** Whether this layer is load-bearing in that repo's running services (it ships
`fleet_hebbian_service.py`, `bin/fm-hebbian-daemon`) is not established here.

### 3.4 No — the *distillation* code has no loss function (the estate's papers are right about themselves)

This is where the estate's own negative claim holds.

**TypeScript LoRA pipeline** (`SuperInstance-papers/src/core/lora/pipeline.ts`). The CLI exposes
`polln lora train` with `--teacher gpt-4` (`src/cli/commands/lora.ts:96-140`), and prints
`Final loss: $result.finalLoss.toFixed(4)}`. The teacher is simulated (`pipeline.ts:110-119`):

```typescript
  /**
   * Simulate teacher model output
   * In production, call actual LLM API
   */
  private async simulateTeacherOutput(prompt: string, expertise: string): Promise<string> {
    // Placeholder - simulate processing delay
    await new Promise(resolve => setTimeout(resolve, 10));

    // Return simulated output
    return `[Simulated $expertise} output for: $prompt.substring(0, 50)}...]`;
  }
```

The loss is an arithmetic function of the epoch counter (`pipeline.ts:183-184`):

```typescript
          loss: 1.0 - (epoch / totalEpochs), // Simulated decreasing loss
          valLoss: 1.0 - (epoch / totalEpochs) - 0.1,
```

and the batch step is an empty placeholder (`pipeline.ts:296-308`):

```typescript
  /**
   * Process a single batch
   * In production, actual forward/backward pass
   */
  private async processBatch(batch: TrainingExample[], matrices: LoRAMatrices): Promise<void> {
    // Placeholder - simulate processing
    await new Promise(resolve => setTimeout(resolve, 10));

    // In production, this would:
    // 1. Forward pass with LoRA applied
    // 2. Compute loss
    // 3. Backward pass (only update A, B)
    // 4. Update matrices
  }
```

**The distillation engine**
(`SuperInstance-papers/SuperInstance_Ecosystem/repos/Equipment-Teacher-Student/src/DistillationEngine.ts`)
is a pattern cache with a confidence update rule, not a trainer. `DistillationEngine.ts:449-475`:

```typescript
  private updateKnowledge(
    patterns: { inputPattern: KnowledgePattern; outputPattern: KnowledgePattern },
    response: TeacherResponse
  ): DistilledKnowledge[] {
    const patternKey = this.getPatternKey(response.query, response.context);
    const responses = this.teacherResponses.get(patternKey) ?? [];

    // Check if we have enough examples to create/update knowledge
    if (responses.length < 2) {
      return [];
    }

    // Calculate consensus from responses
    const consensus = this.calculateConsensus(responses);
    ...
    if (knowledge) {
      // Update existing knowledge
      knowledge.confidence = this.updateConfidence(
        knowledge.confidence,
        response.teacherConfidence
      );
```

Its "learning rate" is a scalar on a confidence counter (`DistillationEngine.ts:118-125`:
`learningRate: config.learningRate ?? 0.1`). There is no parameter vector, no loss, no gradient.

The corresponding paper, `research/ecosystem_papers/P43_Deadband_Knowledge_Distillation.md`, reports
quantitative results (lines 551-555: "Code | Deadband | 298 | 70% | ... | Pass@1: 64.7% | 95% | 69%")
and claims "Open Source Implementation: Complete TypeScript implementation as
`@superinstance/equipment-teacher-student`" (line 57). **[unverified]** I did not locate any script in
that implementation that trains a student model; the student is described as an external LLM
("CodeLlama 7B", line 508) and the deadband logic governs *when to call the teacher*, not how to
update weights.

**Also absent org-wide:** `"get_peft_model"` → 0 hits; `"kd_loss" OR "distillation_loss" OR
"DistillationLoss"` → 0 hits; `"teacher_model" "student_model"` → 0 hits. There is no PEFT/LoRA
training harness anywhere in the org, and no distillation loss function anywhere in the org.

### 3.5 The verdict for Q3, stated precisely

**Does anything in this estate actually train anything? Yes — but the training is orthogonal to
"compile a harness into weights".**

1. `agent-world/gym` trains a behaviour-cloning student **from observed agent behaviour** with a real
   cross-entropy loss, gradient descent, held-out-by-episode evaluation, checkpointed weights and
   measured numbers. This is the single load-bearing instance, and the closest structural analogue to
   Tripartite-LFM in the whole estate.
2. `SuperInstance-papers/simulations` and `production/distributed_training` contain genuine
   gradient code with genuine losses (VAE+KL, MAML meta-loss, MBRL value/policy losses, FedAvg CE,
   LoRA-composition reconstruction+reg, Hebbian/Oja plasticity, CIFAR-10) — but they train *simulated
   research models*, not agents or harnesses, and they live in the *papers* repo.
3. `flux-tensor-midi/hebbian_layer.py` implements a Hebbian weight graph with a CUDA kernel.
4. Everything that *claims* to distil an agent/prompt into weights — `src/core/lora/pipeline.ts`,
   `DistillationEngine.ts`, the `POLLN` distillation pipeline docs — is **stubbed**: simulated
   teacher, arithmetic loss, placeholder backward pass. **The estate's papers are right about their
   own distillation code.**

---

## 4. Real vs aspirational

### 4.1 `open-mind`

**Real and working:**
- The induction ingest/parse path. `interpreter/induction/ingester.py:17` (`import ast`) and
  `_parse_python_file` (`:126-157`) use the stdlib `ast` for Python; `multi_lang_parser.py:44-63`
  adds tree-sitter for Rust/C/C++/Python when installed.
- The tripartite decision engine, `interpreter/induction/synchronizer.py:280-354` — a clean,
  deterministic, fully-readable rule cascade (@safety_critical → HARDCODE`, `deterministic →
  HARDCODE`, `latency<10ms → CACHED/HARDCODE`, `creativity>0.7 → MODEL/HYBRID`, …), with
  `decide_batch` (`:356-360`) and a `record()` history hook (`:362-376`) that is written but never
  consumed.
- The SQLite vector store and the hash embedder.

**Aspirational / stale:**
- The "muscle memory" name lives in a *different repo* (`openmind`), not here.
- Nothing in the interpreter runtime consumes the induction output (§1.7). The induction engine is a
  side-car, not wired into the product.
- The committed results are partly placeholders. `induction-results/intelligent-terminal/vectors.json`
  is **66 bytes**:

```json
{
  "count": 11528,
  "vectors": "auto-generated from functions"
}
```

  There are no vectors in it, while `induction-results/lever-runner/vectors.json` (129 KB) does carry
  real entries.
- `induction-results/lever-runner/summary.md` shows the decision distribution degenerating to one
  bucket: "**hardcode**: 195 functions" (out of 221) — the rule cascade plus the `is_hot` heuristic
  collapses nearly everything to HARDCODE, so the four-way split is not discriminating in practice.
  **[inference]**
- `docs/TRIPARTITE-GUIDE.md:145-166` quotes a headline for the "SuperInstance ternary fleet (303 Rust
  crates)": "Total functions parsed: 6,000+", "HARDCODE: 3,200 (53%)", "Muscle memory: 4,000 functions
  (67%)", "Context savings: 4,000 × 250 = 1,000,000 tokens freed". The committed artefacts do **not**
  include that fleet: the three result sets are `lever-runner` (221 fns), `pincherOS` (833),
  `intelligent-terminal` (11,528). The 6,000-function claim is not backed by a committed artefact.
- The Rust `src/lib.rs` (31 KB) is a **capability-discovery engine** for `CAPABILITY.toml` files, not
  part of the induction engine at all (`src/lib.rs:1-14`); `Cargo.toml` names the package
  `open-mind-capability-discovery`. **[inference]** The Rust side and the Python induction side are
  unrelated halves of one repo.
- Dependencies: `pyproject.toml` does **not** list `tree-sitter` (or the grammar packages), although
  the README and `docs/INDUCTION-ENGINE.md` say multi-language support needs them. On a clean install,
  Python still parses (stdlib `ast`) but Rust/C/C++ do not.
- Test status, measured here: `pytest tests/test_induction.py` → **19 failed**, all from
  `ModuleNotFoundError: No module named 'appdirs'` (a dependency listed in `pyproject.toml` but
  imported by `interpreter/cli/cli.py:8`, which the induction tests pull in transitively). This is an
  environment/packaging defect, not a logic failure. **[unverified]** The suite presumably passes in a
  properly provisioned environment.
- TODO density in `interpreter/induction/`: **0** `TODO`/`FIXME` markers. The code is tidy; the
  gaps are architectural, not unfinished lines.

### 4.2 `engine-ensign`

**Real and working:**
- The code generator and the tools are genuinely tested: `pytest tests/` → **217 passed** in 0.20 s
  (5 test files: `test_dashboard_designer.py` 31 tests, `test_edge_cases.py` 49,
  `test_ensign_sense.py` 30, `test_generate_config.py` 50, `test_sensor_guard.py` 31).
- `tools/generate_config.py` is real, self-consistent codegen with a sensible CLI.
- `tools/ensign_sense.py` (906 lines) has a documented pure-Python fallback matching the external
  "elephant" package's math, "verified equal in the tests" (`README.md`).

**Aspirational:**
- **The ESP32 firmware cannot link as committed.** `firmware/generic_diesel/` contains
  `main.c`, `config.h`, `sensors.h`, `display.h`, `platformio.ini`, `README.md` — and **no
  `.c` file defines any of the declared functions.** `firmware/generic_diesel/sensors.h:20-30`
  declares `init_tachometer`, `read_rpm`, `read_coolant_temp`, `read_oil_pressure`,
  `read_battery_voltage`, `estimate_fuel_rate`, `read_all_sensors`; `display.h:17-20` declares
  `init_display`, `update_display`, `show_alert`, `draw_splash`; `main.c` calls all of them
  (`:34,51,63`). Grep across `firmware/` finds only *declarations and calls*, never a definition.
  A `pio run` would fail at link. **[inference]** The firmware is a specification with a plausible
  surface, not a buildable artefact. (PlatformIO is not installed here, so this is a static conclusion,
  not an observed build failure.)
- The generated firmware has the same problem: `generate_config.py` writes `config.h`, `sensors.h`,
  `display.h`, `main.c`, `platformio.ini`, `README.md` — again no implementation of the
  sensor/display functions it calls.
- The "agent" is markdown only (`agent/*.md`, no runtime). The Ethos trust-score rule has no code
  (§2.1). "Tripartite" = three markdown files.
- TODO density in `*.py`: **0**. GitHub metadata: 0 stars, 0 open issues, 1,693 KB, no releases.

### 4.3 `agent-world` (the estate's most serious repo for our purposes)

**Real:** the gym lab (real datasets, real training loop, real held-out numbers), a Gymnasium env over
a live Paper server, a Minari recorder, a reflex skill library (`reflex/skills/seed/*.json` — the
deterministic machinery, as JSON tiles), a served small model on the Thor, and a `NOTES.md` that
records failures honestly (e.g. the `serve.d1-2B-old` lease failure at `NOTES.md:59-61`, and
"480 of 486 asks failed in 3 ms"). The test suite asserts the training actually works, not merely runs:
`gym/tests/test_gym_student.py:55-56` checks `report["loss"] < 0.1` and
`report["accuracy"] > 0.95`. **[unverified]** I could not execute it here:
`ModuleNotFoundError: No module named 'numpy'` (the README requires a `uv`-built venv with
gymnasium/minari/jax).

### 4.4 `cog-lab` — the estate's most honest negative result

`SuperInstance/cog-lab` (JavaScript, 12 files) is a pre-registered experiment on exactly our
question: *when is a cellular component learnable from simulated data?* `cog-lab/README.md`:

> A component inside a cellular system is learnable from simulated data when its role is
> computable from its own input/output contract — and not otherwise.

It reports a measured transfer gap per cell (router 0.001, formula 0.483, api 0.152, listener 0.005),
four priced contract gaps, and an honest negative (the "H-1 — the harness finding"):

> Under the R4 exact-match learner with heavy-tailed inputs, train/test inputs rarely
> collide and every arm falls back to the prior on unseen points — so the **null control
> cannot widen the gap** … **Wave 2 must pre-register a generalizing model class**
> (feature-based or small neural) before re-running the arm.

Its rules are committed *before* the runs (`RULES.md`: "RULES.md committed before any run (R1–R8)"),
every output carries a MEASURED / SYNTHETIC / CITED / PREDICTED mark, and the results are committed
JSON. **This is the methodological template Tripartite-LFM should copy** — and it is also the
strongest prior warning for us: an exact-match learner over a behavioural trace does not generalise.

---

## 5. What transfers to compiling a harness into weights

### 5.1 The closest analogue in the estate, and exactly what to take

**`agent-world/gym` is the closest analogue**, and the thing to take is *the pipeline shape*, not the
model:

```
recorded frames → dataset (Minari) → train a policy with a real loss → checkpoint the weights
→ held-out split by episode → two scores (agreement + task outcome) → deploy as the fast path
```

Concretely, four transferable mechanisms:

1. **Behaviour → supervised dataset.** `student.py:61-90` (@dataset_frames@) turns an agent's
   trajectory into (features, teacher action, episode id). This answers "what gets absorbed into
   weights" concretely: **the teacher's action at each state**, not the teacher's prose, not its
   prompt, not its tool calls.
2. **A deliberately minimal student first.** `student.py:11-17`: "A linear softmax policy is the
   honest floor … a number that moves is evidence about the data and the contract, not about the model
   class." Take this as a rule: for Tripartite-LFM, establish that the *harness behaviour* is
   learnable at all with a linear model before scaling to an LFM.
3. **Episode-wise held-out splits.** `student.py:64-79`: "a split by frame would put a student's own
   next frame in the training set." Any distillation of a harness must split by trajectory/session.
4. **Two scores, not one.** Agreement (cheap competence proxy) *and* task outcome in the world's own
   units ("Agreement can be high and the score zero; only the second one is the world's opinion",
   `student.py:25-27`). `NOTES.md:717-724` then reports the honest failure: "Projects 0.00 for every
   arm".

### 5.2 The second-closest: `zeroclaw-arena` + `compiled-policy-c` — compile-out-of-weights

This pair is the cleanest existing statement of "train, then compile into deterministic machinery":

- `SuperInstance/zeroclaw-arena` trains a tile field by Monte-Carlo self-play and then **compiles**
  it — `experiments/tile_compiler.py:208-217`:

```python
def compile_tile_field(field):
    """
    Compile the tile field into a deterministic lookup table.

    For each tile (state), find the TOP action (argmax of scores).
    For unknown states, use nearest-neighbor by Hamming distance.
    Output: a self-contained Python function with ZERO dependencies.
    """
```

  and `tile_compiler.py:525-552` names the split explicitly:

```python
          "innovation": {
              "concept": "Learn with gradients/simulation, deploy with lookups",
              "tile_field_is": "TRAINING algorithm (needs numpy, random, simulation)",
              "compiled_policy_is": "DEPLOYED artifact (zero dependencies, O(1) lookup)",
              "deployment targets": ["microcontrollers", "browsers", "paper", "any Python"],
          }
```

- `SuperInstance/compiled-policy-c` is the deployment half: a C99 header-only library that hashes the
  state with BLAKE2b-64 and looks up the action in an FNV-1a hash table (`compiled_policy.h:27-40`),
  with softmax sampling for stochastic policies, targeting ESP8266/STM32 (<5 KB RAM).

**Caveat we must not repeat:** `compiled-policy-c/README.md` says "**Train with gradients in
Python**, deploy as O(1) hash lookups in C99" and attributes the policy data to
`zeroclaw-arena` ("trained on 1,000 games of tic-tac-toe, 1,644 tiles learned, 1,174 compiled, 81.2%
win rate"). But `zeroclaw-arena/README.md` states the opposite method: "tile-based Monte Carlo
self-play … **no neural networks required**", and `zeroclaw-arena/experiments/zeroclaw.py:662` says
"No neural networks. No training loops." The training there is **evolutionary/Monte-Carlo statistics,
not gradients**; the phrase "learn with gradients/simulation" (`tile_compiler.py:548`) papers over
this. **[inference]** Do not cite `compiled-policy-c` as evidence of gradient-trained compilation.

### 5.3 What to take from `open-mind` / `openmind`

Take the **dispatch taxonomy and the decision-rule cascade**, and nothing else:

- The four-way decision `HARDCODE / CACHED / HYBRID / MODEL` (`synchronizer.py:42-47`) is a usable
  answer to "what must stay deterministic vs what can be absorbed". `docs/TRIPARTITE-GUIDE.md:9-90`
  gives the neuro-analogy (spinal reflex / cerebellum / basal ganglia / prefrontal cortex) and the cost
  table ("0 tokens, ~1ms, 100% deterministic").
- The **tripartite** factorisation — hardware × application × user (`synchronizer.py:141-168`) — is
  directly reusable for a Jetson Thor target: the same rule can answer "on the Thor, with its unified
  memory and power budget, does this piece of harness behaviour become weights, a cache, a lookup, or
  a model call?"
- The **artefact boundary** is the transferable idea: `HARDCODE` = "call the deterministic function",
  `CACHED` = "replay a precomputed artefact", `MODEL` = "think". That is precisely the
  weights-vs-machinery split Tripartite-LFM needs, expressed as a per-capability routing decision
  rather than as a global "compiled or not".

Do **not** take: the "muscle memory" naming (it is metadata compression), the hash "embeddings", or
the claimed token savings ("Context savings: 4,000 × 250 = 1,000,000 tokens freed",
`docs/TRIPARTITE-GUIDE.md:165`) — no committed artefact supports that run.

### 5.4 What to take from `engine-ensign`

Take the **split of "the display" from "the judgement"** and the explicit statement of what runs where
(`README.md` architecture diagram: FIRMWARE / DASHBOARDS / TRIPARTITE / HARDWARE). For a Thor
deployment this maps onto: on-device deterministic sensing and actuation; host-side narrative and
memory. Also take the *repo-as-agent-memory* idea (`agent/maintenance_log.md`,
`agent/design_decisions.md`) as the correct home for anything that must be auditable and mutable.

Do **not** take: "tripartite" as a claim about compilation. In this repo, tripartite = three markdown
documents naming three faculties, with no code. The trust-score rule (`ethos.md:31-41`) is a *spec*,
not a mechanism.

### 5.5 Ceremony, naming with nothing behind it — the explicit list

| artefact | where | what is actually there |
|---|---|---|
| "muscle memory" | `openmind/muscle.py` | JSON metadata records of parsed functions, retrieved by substring match |
| "chord" | `openmind/muscle.py:41-60` | a dataclass of 10 metadata fields |
| "O(1) lookup" | `openmind/muscle.py:12-13` | a linear scan over all chords (`:142-144`) |
| "vectors" | `openmind/induction/vector_builder.py` | MD5+sine hash projections; the docstring itself says "Not semantically meaningful" |
| "learning rate" (distillation) | `DistillationEngine.ts:118-125` | a scalar on a confidence counter |
| "LoRA training" | `papers/src/core/lora/pipeline.ts:183, 296-308` | `loss = 1.0 - epoch/totalEpochs`; a placeholder that sleeps 10 ms |
| "final loss" printed to the user | `papers/src/cli/commands/lora.ts:130-131` | a number derived from the epoch index |
| "tripartite" (engine-ensign) | `engine-ensign/tripartite/*.md` | three prose files; zero code |
| "trust score" | `engine-ensign/tripartite/ethos.md:31-41` | a markdown rule; no implementation anywhere |
| "the Doctor lives in the repo" | `engine-ensign/README.md`, `PHILOSOPHY.md` | markdown memory files; no agent runtime |
| "train with gradients" | `compiled-policy-c/README.md` | the referenced training is Monte-Carlo, not gradients |
| "distillation pipeline" | `papers/docs/research/spreadsheet/DISTILLATION_PIPELINE*.md` | TypeScript *interface* sketches and prose |

---

## 6. Corrections to our assumptions

Mapped to `research/claim-survival-ledger.md`.

**2.6 — "The corpus has never run its own pipeline — no loss function, stub training bodies."
→ NARROWS, and it is the most important correction in this report.**
The claim is true *of the distillation pipeline* and false *of the estate*. `open-mind`/`openmind`
and `engine-ensign` do not train anything, but `agent-world/gym` does: a softmax linear policy trained
by maximum likelihood on 48,163 recorded frames, with a cross-entropy loss
(`gym/agent_world_gym/student.py:149-159`), gradient steps (`:154-155`), checkpointed weights
(`:204`, `:225`), episode-wise held-out evaluation, and measured held-out agreement of 0.951
(`NOTES.md:615-618`, `:717-720`). Separately, `SuperInstance-papers/simulations` contains real
gradient code with real losses (VAE+KL, MAML meta-loss, MBRL policy/value, FedAvg CE,
LoRA-composition reconstruction+regularisation, Hebbian/Oja plasticity). **Our design must therefore
stop claiming that the loss function is an unclaimed contribution.** The honest claim becomes:
*the loss function for distilling a multi-agent orchestration harness into a single native model on a
Thor is unclaimed; the estate has trained individual models (BC students, VAEs, meta-learners, Hebbian
weight graphs) and one distillation-shaped pipeline with a stub trainer, but nothing that compiles a
harness.*

**2.2 — "Private state is already written in weight form (Hebbian Δw = η·x·y·corr, decay e^(-λt))"
→ NARROWS: "paper-only" is wrong in one direction, right in another.**
The Hebbian rule *is* implemented: `flux-tensor-midi/hebbian_layer.py:708-709, 767-774, 880-884`
(`w_new[i,j] = w[i,j] + lr*pre[i]*post[j] - decay*w[i,j]`, with a CUDA kernel and a numpy fallback)
and in `papers/simulations/meta/plasticity.py:115-127`. But the decay there is **linear**
(`- decay*w`), not the exponential `e^(-λt)` our claim states, and the layer's load-bearing status
is **[unverified]**. Revise to: "Hebbian weight graphs exist in code; the specific exponential-decay
form in the papers does not."

**2.5 — "The tile algebra is bookkeeping a compiler already does; the observe→induce→crystallise→route
loop is what compiles" → NARROWS.**
There *is* a real compile step in the estate, but it is narrower than the loop: `zeroclaw-arena`
implements observe (record frames) → induce (tile statistics) → crystallise (compile to a
zero-dependency lookup) → route (O(1) lookup), with evaluation and edge-case tests
(`experiments/tile_compiler.py:208-217, 525-560`). The missing half of the loop is that the induction
is *Monte-Carlo statistics*, not gradient learning, and the "route" half of it (`open-mind`'s
four-way decision) does **not** consult the compiled artefact. Our design should adopt the *four*
stages as the compile contract and be explicit that the estate's version has no learned stage.

**2.13 — "Frozen weights are δ = 0, so a compiled model needs a live non-crystallised channel"
→ survives, with a new witness.**
No repo found contradicts it, and the two strongest artefacts point the same way: `agent-world`'s
trained student is *not* frozen (it is retrained from recorded frames and re-scored), and
`compiled-policy-c`'s compiled policy is *exactly* frozen (`compiled_policy.h:27-40` — a const table
of hash → action → score). A third witness is `frozen-model-rl` (Rust), a whole repo built on
"optimize navigation, not territory": contextual bandits (LinUCB, Thompson), IRO and KPO that learn
*constraint weights* instead of model weights. **[inference]** This is the cleanest available
statement of the alternative to weight-compilation and should be read before we commit to the weights
path.

**New correction (not in the ledger) — our own runtime-wiring claims are wrong.**
(a) `open-mind`'s induction output is **not** consumed by the running interpreter — the "compile" step
is a side-car with no product integration (§1.7).
(b) `engine-ensign`'s ESP32 firmware **cannot link as committed** — every sensor and display function
is declared and called but never defined (§4.2). Any citation of "the firmware" as a working artefact
must be downgraded to "a specification with a buildable surface".

**And one correction to our own framing of this estate's honesty.**
We should keep crediting `cog-lab`: it is the model for how this project should report. Pre-registered
rules in the same commit as the code (`RULES.md`), measured numbers, an explicit "what wave 1 does NOT
claim" section, and a recorded negative result ("the transfer gap as measured prices per-point sim/real
agreement, not learned generalization"). Its warning applies to us directly: a learner over exact-match
traces falls back to the prior on unseen points, and the fix is to pre-register a *generalising* model
class before claiming a transfer gap. For Tripartite-LFM that means: pre-register the student model
class (and its loss) in the same commit as the harness compiler, or the transfer-gap measurement will
not mean what we want it to mean.

---

## Appendix A — commands used (all read-only)

```bash
gh api /users/SuperInstance/repos --paginate -q '.[] | [.full_name,.language,.size,.pushed_at,.description] | @tsv'
gh api /repos/{open-mind,engine-ensign}/git/trees/HEAD?recursive=1
gh api -X GET search/code -f q='org:SuperInstance "loss.backward()"'
gh api -X GET search/code -f q='org:SuperInstance "torch.optim"'
gh api -X GET search/code -f q='org:SuperInstance "from transformers import" "Trainer"'
gh api -X GET search/code -f q='org:SuperInstance "get_peft_model"'                        # 0 hits
gh api -X GET search/code -f q='org:SuperInstance "LoraConfig"'
gh api -X GET search/code -f q='org:SuperInstance "kd_loss" OR "distillation_loss" OR "DistillationLoss"'   # 0 hits
gh api -X GET search/code -f q='org:SuperInstance "teacher_model" "student_model"'                          # 0 hits
gh api repos/SuperInstance/SuperInstance-papers/contents/<path> -H 'Accept: application/vnd.github.raw'
git clone --depth 1 https://github.com/SuperInstance/<repo>.git     # local, inside .research-cache/
python3 -m pytest tests/ -q                                        # engine-ensign: 217 passed
python3 -m pytest tests/ -q                                        # openmind: 18 failed, 76 passed
python3 -m pytest tests/test_induction.py -q                       # open-mind: 19 failed (missing appdirs)
```

## Appendix B — repositories inspected in depth

```
SuperInstance/open-mind            (target; Python + Rust)
SuperInstance/engine-ensign        (target; Python + C)
SuperInstance/openmind             (the actual "muscle memory" implementation)
SuperInstance/agent-world          (the only real behaviour-cloning trainer in the estate)
SuperInstance/zeroclaw-arena       (the only real train→compile→deploy pipeline in the estate)
SuperInstance/compiled-policy-c    (the compiled deployment half)
SuperInstance/cog-lab              (the estate's most rigorous negative result)
SuperInstance/chronicle-engine     (distillation into a 16-float style embedding)
SuperInstance/frozen-model-rl      (learning constraint weights instead of model weights)
SuperInstance/cellforge            (cellular-substrate training substrate)
SuperInstance/cocapn-colora        (description claims "value-conditioned LoRA adapters"; the repo is a 2-line colour package)
SuperInstance/SuperInstance-papers (distillation pipeline docs, LoRA pipeline TS, simulations/, production/distributed_training/)
SuperInstance/flux-tensor-midi     (hebbian_layer.py — Hebbian weight graph with CUDA kernel)
```

## Appendix C — one-line glossary of the estate's terms as actually used

| term | actual referent | repo |
|---|---|---|
| muscle memory | JSON metadata records of parsed functions, retrieved by substring match | openmind |
| chord | one such record | openmind |
| vector | MD5+sine hash projection of a function's name/signature/docstring | open-mind |
| tripartite (decision) | hardware × application × user → hardcode/cached/hybrid/model | open-mind |
| tripartite (faculty) | Pathos / Logos / Ethos — three markdown documents | engine-ensign |
| tripartite-compiled | a Python source-code generator for ESP32 firmware + dashboard JSON | engine-ensign |
| distillation (engine) | pattern cache keyed by task hash, with a confidence counter | papers/Equipment-Teacher-Student |
| distillation (paper) | prose architecture with TypeScript interface sketches | papers/DISTILLATION_PIPELINE.md |
| compiled policy | BLAKE2b-64 hash → FNV-1a table → action (frozen) | compiled-policy-c |
| tile compiler | Monte-Carlo tile statistics → generated zero-dependency lookup source | zeroclaw-arena |
| student | softmax linear policy trained by maximum likelihood on recorded frames | agent-world/gym |
