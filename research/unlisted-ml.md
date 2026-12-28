# Unlisted ML / architecture / quantization work — and the prior negative results

**Scout brief:** find the machine-learning work in `SuperInstance` (5,539 owned repos) that the
original project brief did *not* name; capture reusable primitives, existing MoE-routing work,
ternary/BitNet code, early-exit/confidence-gating code, execution-trace → training-pair pipelines,
and every documented dead end.

**Method (read-only):** triage of `research/inventory-full.jsonl` (all 5,539 rows: description,
lang, size, pushed, topics), then `gh api repos/<owner>/<repo>/git/trees/HEAD?recursive=1` file maps
and `gh api repos/<owner>/<repo>/contents/<path>` file reads. Org listings pulled for
`purplepincher`, `patchwork-quilt`, `si-ready`, `SI-Thor`. No repo was cloned, modified, pushed
or deleted; no credentials were read or printed.

**Owner:** `SuperInstance`. Org owners: `SI-Thor` (Jetson AGX Thor work), `purplepincher`,
`patchwork-quilt`, `si-ready`. Note `SuperInstance/synesis` was **Tripartite1** — the earlier
tripartite-consensus attempt, and `builder-ide` lives under `SI-Thor`.

---

## 0. The five findings that matter most

1. **The architecture brief was already designed once, in Rust, as a *tripartite council of LLM
   agents*, not as a neural MoE.** `SuperInstance/synesis` (a.k.a. Tripartite1) implements
   Pathos / Logos / Ethos with a weighted-consensus engine. The consensus rule is
   *weighted sum of three scalar confidences ≥ threshold* — **not** a differentiable router, and
   **not** a learned gate.
2. **The closest architectural twin is `SuperInstance/plato-mythos`** — a Recurrent-Depth Transformer
   whose README maps *Room → MoE expert group, Tile → MLA compressed KV, Curriculum → loop depth,
   Deadband → ACT halting, Shell → depth-wise LoRA*. It has no trained weights and its own verdict
   is "the bottleneck is entirely data — not model design."
3. **The quantization prior art for Jetson AGX Thor is `SI-Thor/thor-fp4`**, with real measured
   numbers on sm_110 (NVFP4 up to 405 TFLOPS at 2048³, 2.5–4.3× over BF16 under a locked sweep,
   a shape-aware crossover at K ≥ 1280 **and** N ≥ 1280, and a measured *failure* for MXFP4×MXFP4).
   **There is no MXFP6 path in-repo** and no 6-bit pythagorean trust head anywhere.
4. **The confidence-gating / early-exit machinery is unusually mature and unusually honest** in
   `SI-Thor/builder-ide/core/judge` — calibrated τ per (backend, model, task), three confidence
   definitions, Brier/ECE, escalation sweeps, bootstrap intervals, and a *standing* gate that cut
   flickers from **66 in 240 ticks to 1**. This is the most reusable thing in the whole inventory.
5. **The honest-negative-result culture is real and specific.** `synesis-status`,
   `builder-ide/docs/research/liquid-study.md`, `jev-lab`, `e-process`, `quilt-quantum-canary`,
   `tensor-spline` and `cellgraph` all contain explicit, dated, quantified failures. Section F
   collects them verbatim. A documented dead end here is worth more than an unverified success.

---

## A. Reusable primitives (repo → file → symbol → what it does → reuse or avoid)

### A1. Quantization / mixed precision — Jetson AGX Thor (sm_110)

| repo | file | symbol / entry point | what it does (measured) | reuse? |
|---|---|---|---|---|
| `SI-Thor/thor-fp4` | `src/thor_fp4/convert.py` | `convert(model, policy="auto"/"mx8")` | shape-aware FP4/BF16 per-layer policy from `src/thor_fp4/shape_table.json`; crossover `min_k=1280 min_n=1280` | **REUSE** — the auto-policy idea is directly portable |
| | `src/thor_fp4/certify.py` | certification against an FP64 reference computed from the same codes+scales | relRMS 1.6–1.7e-3 (i.e. bf16 output rounding) | **REUSE** — mandatory for a mixed-precision claim |
| | `src/thor_fp4/cascade.py`, `fused.py` | fused chain, cascade | fused MXFP8-activation × FP4-weight layers | **REUSE** (shapes only) |
| | `csrc/thor_fp4_core.cu`, `csrc/cutlass_kernels.cu` | CUTLASS 4.4.1 sm_110a block-scaled collectives (11 tile/cluster variants behind one ABI), `patches/cutlass-4.4.1-sm110.patch` | best NVFP4 variant 128×256×256 c(2,1,1) → 5.67 ms / **194 TFLOPS** at 8192³; mxfp8×mxfp4 128×256×128 → 169–190 TFLOPS | **REUSE** — the two-line sm_110a patch is the hard-won bit |
| | `benchmarks/results/gemm.txt`, `quality.txt`, `cutlass*.txt`, `cutlass-mx8-tune.txt` | raw outputs | full GEMM/layer/quality matrices | **REUSE** as the measurement baseline |
| | `BENCHMARKS.md`, `DIRECTIONS.md`, `NOTES.md` | prose + next steps | methodology, contention discipline, energy numbers | **REUSE** |
| `SuperInstance/clip-quantize` | `src/lib.rs` | clip + uniform quantization | range clipping then B-bin uniform quantization; the PTQ/QAT primitive | **REUSE** — small, exact |
| `SuperInstance/ternary-llm` | `src/lib.rs` | `bitnet_quantize()`, `bitnet_dequantize()`, `TernaryLinear`, `TokenEmbedding`, `TernaryAttentionHead`, `TernaryFFN`, `TernaryTransformerBlock`, `KvCache`, `TernaryLM` | BitNet b1.58: scale = mean(\|w\|), `w̃ = clamp(round(w/s), −1, +1)`; storage `32n/(1.585n+32) ≈ 20.2×`; KV-cache ~20× reduction | **REUSE (shape only)** — no measured accuracy anywhere in-repo |
| `SuperInstance/ternary-tnn` | `src/lib.rs` | LUT matmul, STE, 1.58-bit | layer primitive: forward does no FP multiplies, only add/sub/skip; one f32 scale per output neuron | **REUSE** |
| `SuperInstance/ternary-grad` | `src/lib.rs` | STE + ternary Adam/SGD, gradient clipping in trit space, cosine LR | the training half of BitNet | **REUSE** |
| `SuperInstance/ternary-transformer` | `src/lib.rs` | full ℤ₃ transformer | **note the trap**: in ℤ₃ the residual `x ⊕ x` wraps to `-x` — a different inductive bias from FP32 residuals | AVOID as-is; a finite-field transformer is not the brief's model |
| `SuperInstance/ternary-attention` | `src/lib.rs` | scaled dot-product / MHA / cross-attention over ternary inputs | attention arithmetic, no training | **REUSE** (reference impl) |
| `SuperInstance/ternary-accumulator` | `src/lib.rs` | majority vote / momentum-ternarization, Shannon entropy, checkpoint/restore | gradient accumulation that does not destroy sign | **REUSE** |
| `SuperInstance/ternary-tensor-parallel` | `src/lib.rs` | column/row partitioning, all-gather / reduce-scatter | **exact** for ternary weights (integer adds, no FP drift between 1 and N devices) | **REUSE** — the exactness argument is worth reusing verbatim |
| `SuperInstance/cuda-neural-compiler` | `src/lib.rs` | INT4/INT8/FP16/Mixed weight quantization, METL binary generation, layer scheduling | inference-silicon compiler | read-only reference; 7 KB, no measurements |
| `SuperInstance/SageAttention` (fork of `thu-ml/sageattention`) | `FLEET-RESEARCH.md`, `bench/` | INT8 QK^T + FP16/FP8 PV attention; SageAttention3 = FP4 (Blackwell) | 2–5× over FlashAttention (upstream claim) | **CAUTION**: "RTX 4050 (FM) and Jetson Orin (JC1) need verification"; FP4 variant needs Blackwell |
| `SuperInstance/DeepGEMM` (fork of `deepseek-ai/DeepGEMM`) | `csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp` | FP8/FP4 GEMM, JIT, grouped GEMM for MoE | 1550 TFLOPS on H800 (upstream) | **PATTERNS ONLY**: "Requires SM90 (Hopper) or SM100 — won't run on FM's RTX 4050 (Ada) or JC1's Jetson" — and **not** on Thor sm_110 |
| `SuperInstance/onebit-edge` | `src/worker.ts` | mock Cloudflare Worker | "Simulate quantization process"; benchmarks are **hardcoded literals** (ESP32-S3 "12.4ms", "45mA", "7.8x"; Jetson Nano "3.2ms", "4.2x"; marine "142 hours"); sizes are `Math.random()` | **AVOID** — fabricated numbers, no implementation |

### A2. Attention / MoE / sparse structure

| repo | file | symbol | what it does | reuse? |
|---|---|---|---|---|
| `SuperInstance/cuda-ghost-tiles` (+ `ghost-tiles-c/c/cpp/cuda/csharp`) | `src/` | 8×8 attention-tile grid; weight learning → prune → decay → merge | learned sparse attention patterns | **REUSE as a pattern**; **no measured numbers found in any of the five ports** |
| `SuperInstance/cellgraph` | `multilayer.py`, `test_localization.py`, `test_findfault.py` | `find_fault()`, `tensor_digest` | a transformer forward pass *is* a DAG of typed cells; digests localize a perturbed weight to the first consuming cell (Wq→`q_proj`, 14 cells move; Wlog→`logits`, 2 cells) | **REUSE** — the strongest argument for per-activation witness in the design doc |
| `SuperInstance/plato-mythos` | `README.md`, `RESEARCH.md`, `scripts/validate_architecture.py` | `MythosConfig`, recurrent injection `get_A()` | the RDT + MoE + ACT-halt + depth-LoRA blueprint | **REUSE the mapping**; see A5 for the caveats |
| `SuperInstance/tensor-spline` | `docs/SHAPES.md`, `benchmarks/RESULTS.md`, `SplineLinear`, `SplineLoRALinear` | Eisenstein-lattice control points, low-rank factorisation, adapter form | compressed layers with an honest benchmark harness | **AVOID the spline as a weight codec** — see Section F; **REUSE the benchmark harness style** |
| `SuperInstance/graph-neural` | `src/graph.rs` | normalized Laplacian, power-iteration eigendecomposition, spectral filters, readout, Cheeger estimate | pure-Rust spectral GNN primitives | **REUSE** if the model ever sees a graph |
| `SuperInstance/logtensor` | `logtensor/decomp/*` (cp, tucker, svd, qr, schur, eig, tensor_train) | decompositions + `reports/novel_findings.py` | guidance-system-inspired attention narrative + a real decomposition toolbox | **REUSE the decompositions**; the missile-guidance framing is metaphor, not mechanism |
| `SuperInstance/tiny-neural` / `lau-neural-networks` | `src/{tensor,layer,backprop,init,conv,agent}.rs` | `DenseLayer`, `Conv1D/2D`, SGD/Adam, Xavier/He, dropout, batchnorm | from-scratch Rust NN reference | **REUSE as a correctness reference only** — a naive `nalgebra::DMatrix<f64>` stack is not a path to a trained LFM |
| `SuperInstance/neural-plato` | `fortran/sparse_memory.f90`, `amnesia_curve.f90`, `intent_snap.f90` | UltraMem-style sparse memory, forgetting curve, Eisenstein snap | sparse memory + forgetting curves in Fortran | niche; note the forgetting curve as a candidate for a decay/retirement schedule |
| `SuperInstance/Quanta` | C++ / Hnswlib | three-tier (time + tag + RAM) partitioning, TTL eviction, LRU query swapping, WAL async merge | streaming vector store for embeddings | **REUSE** if the trust-head embedding store lands on Thor |
| `SuperInstance/cuda-swarm-tiler` | `src/` | Monte Carlo wafer yield, GOLD/SILVER/BRONZE/SCRAP die grading, **MoE expert → die routing** | MoE here means *silicon die allocation*, not neural experts; "Expected speedup: 100-1000x" (expected, not measured) | **AVOID** as neural MoE; interesting only as a naming collision to not confuse |

### A3. Confidence gating / early exit / adaptive depth

| repo | file | symbol | what it does | reuse? |
|---|---|---|---|---|
| `SI-Thor/builder-ide` | `core/judge/gate.py` | `ConfidencePolicy`, `EscalationLadder`, `StandingGate`, `StandingConfig`, `CALIBRATED_TAUS`, `DEFAULT_TAU` | τ per (backend, model, task); act-at-or-above-τ else escalate; hysteresis standing (band + dwell) for state that persists across ticks | **REUSE — primary** |
| | `core/judge/calibration.py` | Brier score, ECE over reliability bins, reliability curve, escalation sweep, bootstrap (2,000 seeded draws), temperature/isotonic recalibration, drift detection | one definition of confidence + the calibration tracked against it | **REUSE — primary** |
| | `core/judge/shortlist.py` | `JudgePriorChooser` | the judge supplies the *cold-start prior* of a contextual bandit; bandit keeps its own ε-greedy + propensity arithmetic | **REUSE** — this is the differentiable-router-adjacent pattern |
| | `core/judge/models.py`, `events.py` | `Question`, `Judgment`, `JudgeCost`, `judge.verdict` row | one row per *attempt*, recording distribution, confidence + definition, τ + `tau_source`, gate word, cost, latency, state/pack hashes, rung | **REUSE** — the row schema is the audit trail the brief wants |
| | `core/coldstart/gate.py` | `ColdStartGate`, `MELT_AT=2`, `MIN_OBSERVATIONS_FOR_CERTAINTY=3`, `HIGH_CONFIDENCE_RATIO=0.75` | per builder × reason code: ask→act, guess→claim, silence→speech, all flipped at the same threshold; confidence as *denominator*, never a bare percentage | **REUSE** — the "no evidence, no claim" rule |
| | `core/hysteresis/gate.py` | `HysteresisGate`, split enter/exit thresholds, asymmetric dwell, caller's clock | the temporal gate (13 tests, "built, measured, none of its three named call sites wired") | **REUSE** |
| `SuperInstance/confidence-cascade` | `src/` | GREEN ≥ 0.90 / YELLOW 0.75–0.89 / RED < 0.75; sequential multiplies, parallel weighted-averages | multi-validator confidence propagation | **REUSE** for the 3+1 experts' agreement math |
| `SuperInstance/e-process` | `src/` | `EValue::guarded(eps)` = `(1−ε)·e + ε ≥ ε` | anytime-valid confidence sequences with a bet cap on outside e-values | **REUSE** — the guard is the answer to a known failure (Section F) |
| `SuperInstance/othismos-llm` | `othismos_llm/` | `ContextPressureGauge`, `js_distance` | JS distance between next-token distributions with/without truncated context; separates structural from redundant tokens | **REUSE** — a measured way to ask "did the context actually matter?" |
| `SuperInstance/substrate-llm-client` | `src/` | `LlmClient` with JEV gating + Pincher cache | multi-provider client with a judge gate | reuse the gating seam |
| `SuperInstance/flashrt` (`SuperInstance/…` vendored) | — | FlashRT execution-state capsules | the reference implementation for snapshot/restore of pipeline state on Thor | read as external prior art (cited inside liquid-study, N7) |

### A4. Execution-trace → training-pair pipelines

| repo | file | symbol | record format / volume / label derivation | reuse? |
|---|---|---|---|---|
| `SuperInstance/agent-world` | `gym/agent_world_gym/recorder.py` | `GymRecorder.record_env_episodes`, `record_community_episodes`, `TeacherActionCallback` | writes **Minari** datasets; the callback records *the community's own action* for the frame even when the replay env was handed a student's action | **REUSE — the exact record format the brief needs** |
| | `gym/agent_world_gym/ledger.py` | `WorldLedgerReader`, `LedgerPlay`, `LedgerEpisode` | SQLite read-only (`file:…?mode=ro`), `SELECT seq, at, payload FROM audit WHERE type='tile.played' ORDER BY seq`; a **play** = seq, at, bot, role, skill_id, facts (context), outcome; an **episode** = one bot's run split by `gap_seconds=600`; **volume: "70,000-odd" plays by 2026-11-02** | **REUSE** — this is the upcycling source |
| | `gym/agent_world_gym/student.py` | `BCStudent`, `train_student`, `agreement`, `evaluate_in_env` | numpy softmax-linear behaviour cloning, full-batch MLE (lr 0.5, l2 1e-4, 600 iters); **split by episode, never by frame**; measures *agreement* plus *projects/gathers per episode* | **REUSE** — the honest floor to beat |
| | `reflex/agent_world_reflex/models.py` | `Skill`, `Prediction`, `Outcome`, `PlayRecord`, `PlayCost`, `FeedbackPacket`, `content_id` | skill id = `"skill_" + sha256(canonical_json)[:12]` over {family, kind, role, title, source, api, preconditions, predict} (author/timestamps excluded); `Prediction.kind ∈ {inventory_delta, block_placed, block_broken, moved_to, none}`; `Outcome.measure ∈ {sealed_prediction, owner_keep, owner_undo, critic}`; `PlayRecord` carries **propensity** measured at the choice | **REUSE** — label derivation is *declared-and-checked*, not heuristic |
| | `reflex/agent_world_reflex/chooser.py` | `Chooser`, `Choice` | contextual bandit + judge prior: `w = prior/(plays+prior)`; ε 0.15, decay 0.995, floor 0.02; `propensity = (1−ε)(score/total) + ε/|eligible|` | **REUSE** — off-policy evaluable by construction |
| `SuperInstance/plato-neural-kernel` (\"Synapse\") | `src/plato_neural_kernel/kernel.py` | `TraceEvent(type, content, timestamp, metadata)`, `TrainingPair(prompt, completion, source, quality)`, `NeuralKernel.extract_pairs`, `frame_event` | `state_change` → context; `command` + following `response` → a pair; `error` → a **negative example** with empty completion; a lone `response` → framed alone | **REUSE** — cheapest trace→pair mapping in the inventory |
| `SuperInstance/experience-pipeline` | `src/pipeline.py` | `ExperiencePrimitive`, `ExperienceBuffer`, `ExperienceTier`, `capture`, `curate`, `get_training_batch`, `export_for_federation` | fields: vessel_id, environment_state, task_specification, actions_taken, outcome, reward, learned, source; tiers 1 auto-train / 2 human review / 3 archive; LoRA export `{"messages": [system, user, assistant], "weight": 0.9}`; federated aggregation | **REUSE** — the tiering and the LoRA message schema |
| `SuperInstance/plato-mythos` | `data/tiles.jsonl` (1.7 MB) | `{"messages": [{"role","content"}], "domain", "confidence"}` | **volume: 1,009 unique tiles** (37 raw domains, ~25 canonical), 396 (39.3%) carry a confidence, mean confidence 0.52; target 8,800+ across 913 rooms → **88.5% missing** | reference for a Q/A-format corpus |
| `SuperInstance/plato-training` | `README.md` | training rooms, scenarios, metrics, evaluation rubrics | the room/scenario framing | reference |
| `SuperInstance/synesis-benches` | `agent_execution.rs`, `consensus.rs`, `consensus_engine.rs`, `knowledge_vault.rs` | Criterion benches | see Section F — **the agent benches simulate word-counting, and the vault uses placeholder 384-dim embeddings** | AVOID as measurement |

### A5. The prior tripartite implementation (`SuperInstance/synesis` = Tripartite1)

| file | symbol | what it is |
|---|---|---|
| `crates/synesis-core/src/consensus/mod.rs` | `ConsensusEngine`, `ConsensusConfig`, `AgentWeights` | **weighted voting**: Pathos 0.25 / Logos 0.45 / Ethos 0.30; threshold 0.85; max_rounds 3; outcomes **Reached / Vetoed (Ethos safety) / Needs Revision / Not Reached**; revision rounds re-ask below threshold; privacy redaction integrated |
| `crates/synesis-core/src/agents/{pathos,logos,ethos}.rs` | `PathosAgent` (intent), `LogosAgent` (RAG), `EthosAgent` (verification) | the three experts as **agents** (LLM calls + retrieval), not as expert FFNs |
| `synesis-agents/{PATHOS,LOGOS,ETHOS}_AGENT.md` | persona specs | the expert personas the brief's names come from |
| `synesis-architecture/{HIGH,MEDIUM,LOW}_LEVEL.md` | architecture specs | the design that was built |
| `synesis-tools/CONSENSUS_ENGINE_TOOL.md` | engine reference | the consensus algorithm as a tool doc |

**Measured (synesis-status/BENCHMARKING_COMPLETE.md):** Pathos 180 ms · Logos 1.85 s · Ethos 220 ms ·
consensus engine 1.12 s average · query processing 2.5–4.2 s · knowledge-vault search 8–15 ms ·
privacy redaction 0.85 ms per doc. Parallel agent execution via `tokio::join!` gave a
**25–33 % latency reduction per consensus round**.

**Gap to the brief:** the router here is a hard threshold on a scalar weighted sum. There is **no
differentiable router, no learned gate, no gradient path through expert selection, and no shared
"Synthesizer" expert** anywhere in the inventory.

---

## B. Existing MoE routing work

### B1. `moe-sheaf` — the DeepSeek conjecture was **never actually tested**
`src/moe_sheaf/{routing,cohomology,conjecture,analysis,expert}.py`, `tests/test_moe_sheaf.py`.

Mechanics: each expert is a point on a weight manifold (`Expert.manifold_point()` = flattened weight
matrix); the stalk holds the weight vector + activation stats; the restriction map is
`overlap · (p_i/‖p_i‖)·(p_j/‖p_j‖)`; topology from a Vietoris–Rips filtration on pairwise expert
distances; persistent H⁰ (connected clusters) and H¹ (routing obstruction); the conjecture is
"higher H¹ per activated parameter → better generalization".

**What the code actually does (read, not inferred):**
- `evaluate_conjecture(experts, routing_weights, generalization_score)` bootstraps by perturbing
  expert weights and computes `synth_gen = diversity * generalization_score`, where
  `_expert_diversity` is the mean distance from the centroid normalised by the max distance.
  **The "generalization score" in the bootstrap is synthetic** — it is the supplied scalar times a
  diversity proxy, never a measured validation accuracy.
- `confidence` is `|pearson_r|` over that synthetic bootstrap; `correlation_sign` is the sign of
  that synthetic r.
- `MoEAnalysis._build_routing` returns **uniform routing** (`np.ones((1, n_experts))/n_experts`)
  whenever the state dict has no key containing `routing` or `gate` — in which case the H¹ is
  computed on a degenerate object.
- `routing.py` top-k selection is `rw > np.sort(rw, axis=1)[:, [-2]]`, i.e. strictly-greater than
  the second-largest ⇒ top-2 (or top-1) per token.
- `memory/JOURNAL.md` ends at **"Status: Operational / Connected to fleet: ✅ / Next duty: Awaiting
  instructions."** There is no results file, no experiment log, no trained model, no accuracy number.

**Verdict:** the repo is a *toolkit* for testing the conjecture, and the conjecture was **not tested**.
Any design document must not cite `moe-sheaf` as evidence for or against H¹↔generalization.
Reuse: the sheaf/H¹ machinery and the `Expert`/`MoESheaf` API are reusable as an *analysis* pass
over a trained model; the bootstrap must be replaced with real held-out accuracy.

### B2. `Patchwork-experts` — patch-in-experts, and what it is not
`SPEC.md` (v0.1), `experts.json`, `patches/<slug>/{patch.md, meta.yaml}`, `patches/<slug>/probes/`,
`compiler/{distill,study,freeze}.md`, `PROBES.md`, `run-probes.sh`.

An "expert" is a **frozen Markdown + YAML document** (`Identity`, `What I know`, `How I work`,
`Stances`, `Limits`; meta carries `name/slug/version/author/description/capabilities/limitations/`
`lineage/changelog`), patched into a conversation as a system prompt. **There is no weight, no
router, no gate, no learning.** It is a *knowledge-artifact* protocol, not a MoE layer.

Transferable rules worth adopting verbatim:
- "Provenance is non-negotiable. Every patch records what went into it and what changed between
  versions. An expert you can't audit is just somebody's opinions with extra steps."
- "A probe that can't fail is a compliment, not a probe. If you can't write the failure case first,
  you don't have a probe yet." (probe = claim + how to run + what failure looks like; `FAIL <name>:
  <reason>`, exit non-zero)
- "Payload is optional — the patch must read cleanly without running anything. Payload is readable
  text, never binaries."
- Versioning discipline: major bump when *stances/method* change, minor when knowledge is refined,
  every bump gets a changelog entry, no silent edits.

### B3. `plato-mythos` — the architectural twin, and its own verdict
See A5 and Section F. Key mapping (verbatim from `README.md`):

```
PLATO Room     → MoE Expert Group   (routing, not random gates)
PLATO Tile     → MLA Compressed KV  (knowledge = latent representation)
PLATO Curriculum→ RDT Loop Depth    (more rounds = deeper reasoning)
PLATO Deadband → ACT Halting        (stop when confident)
PLATO Shell    → Depth-wise LoRA    (same base, different adapter per loop)
```

Variants: `edge-tiny` 1B / dim 512 / 8 experts / 4 loops / 4k ctx (Jetson Orin 2 GB VRAM) ·
`fleet-standard` 3B / 3072 / 64 experts / 16 loops / 4k (A100) · `research-heavy` 10B / 4096 /
128 experts / 24 loops / 8k (4090/H100). Config: `n_experts_per_tok=2`, `n_shared_experts=1`,
`expert_dim=2048`, `attn_type="mla"`, `n_kv_heads=8`, `kv_lora_rank=64`, `q_lora_rank=128`.
Update rule: `h_{t+1} = A·h_t + B·e + Transformer(h_t, e)` with **`ρ(A) < 1`** as the stability
constraint and `e` re-injected every loop to prevent drift. Built on the *external* repo
`kyegomez/OpenMythos` — **no weights, no training run, no accuracy number**.

Its routing is **deterministic room membership** (`tile_domain_affinity(token, room_experts)`),
explicitly contrasted with `scores = softmax(x @ W_gate)`. That is the opposite of the brief's
differentiable weighted-consensus router — the gap to close, and the prior art to *not* copy blindly.

### B4. Other routing-adjacent repos
- `synesis` — see A5. Weighted scalar consensus, three agents, hard threshold.
- `cuda-swarm-tiler` — MoE as wafer-die routing (silicon, not neural).
- `SuperInstance/ternary-search-index` — "Negative demotes, positive promotes, compiles to
  XNOR+popcount" (retrieval, not routing).
- `SuperInstance/quilt-pincher`, `SuperInstance/pincher` (purplepincher org) — a **reflex engine**
  that fires known intents in < 50 ms with no LLM call and escalates to an LLM only on a genuine
  miss. That *is* a confidence-gated cascade, at the policy level rather than the model level.

---

## C. Ternary / BitNet-style work, and what is actually measured

**Implementation (Rust, no GPU):** `ternary-llm` (BitNet b1.58: trits + one f32 scale per tensor,
`32n/(1.585n+32) ≈ 20.2×` vs FP32, KV-cache ~20× reduction), `ternary-tnn` (LUT matmul, STE),
`ternary-grad` (STE + ternary Adam/SGD + trit-space clipping + cosine LR), `ternary-transformer`
(whole transformer in ℤ₃), `ternary-attention`, `ternary-accumulator` (majority-vote gradient
accumulation + Shannon entropy + checkpoints), `ternary-tensor-parallel` (exact for trits),
`ternary-warp` (`clamp/quantize/fold/warp`), `eisenstein-quantize` (hexagonal A₂ lattice for
balanced ternary), `ternary-compress` (sparse ternary format + RLE), `ternary-search-index`.

**Measured accuracy: none found.** `ternary-llm/INSIGHT_GPU.md` is an *analysis* ("16 repositories
studied, ~7,300 lines of Rust, 300+ tests") that maps ternary math to GPU execution; it reports no
accuracy or throughput for any ternary model. The claimed "~4–8× wall-clock speedup" in
`ternary-llm/README.md` is a **projection** ("same asymptotic order as dense FP32, but with a
~4-8× wall-clock speedup from eliminating floating-point multiplication") — no benchmark file exists.

**The measured throughput that *does* exist is on the Thor and it is the opposite lesson**
(`SI-Thor/builder-ide/docs/research/liquid-study.md` §1.4, lab-cascade's E1):
- "Precision changes no accuracy. 0 of 27 within-size pairs significant (smallest p = 0.18); on T1
  all nine cells are identical to the fourth decimal."
- "Q4 is 1.3–1.5× slower than BF16. Pass B p50 on T1: 600M 41.9 vs 27.8 ms; 2B 129.2 vs 99.0 ms.
  The decision path is not matmul-bound, so quantisation buys memory and costs time."
- The exception is NVFP4 through cuBLASLt's block-scaled path (371–456 TFLOPS measured), and the
  exception's exception is **shape**: FP4 only wins at `K ≥ 1280 AND N ≥ 1280` at M = 4096; small-K
  FP4 layers were 2.4–3× slower than BF16 end to end.
- Quality cost of FP4 (thor-fp4 `benchmarks/results/quality.txt`): BF16 baseline top1-teacher
  61.1 %; real FP4 PTQ 57.8 % (top1-keep 78.4 %); QAT 55.1 % (63.9 %); FP4 weights with exact
  GEMV activations 59.3 % (keep 85.0 %); MXFP8-activation × FP4-weight 56.1 % (keep 75.4 %).

**MXFP6 does not exist in-repo.** thor-fp4 documents the sm_110a block-scaled MMA kinds as
`mxf4nvf4` (e2m1 codes; UE4M3-per-16 or UE8M0-per-32 scales) and `mxf8f6f4` (e4m3/e5m2/e2m1
mixes, UE8M0-per-32). The `f6` element's exact format (presumably e3m2) is **not stated**
— unverified. Implemented paths are NVFP4×NVFP4, MXFP8×MXFP4, MXFP4×MXFP4 (broken), and FP8.
The brief's "mixed NVFP4 / MXFP6 / ternary" therefore has **no prior art for the MXFP6 leg**, and
ternary-in-the-mix has no Thor measurement either.

---

## D. Early exit, adaptive depth, confidence gating

**`SI-Thor/builder-ide/core/judge/`** is the mature implementation. Measured facts, all from
`core/judge/README.md`, `core/judge/gate.py` and `docs/research/liquid-study.md`:

- **Canonical confidence definition**: `top_probability` (p_max) — "it is a probability *of the
  answer* … it is the quantity the Brier score is computed against". Two alternatives kept for
  comparison: `normalised_margin` `(p_max − 1/K)/(1 − 1/K)` (the LFM2 formula) and
  `entropy_normalised` `1 − H(p)/log K`. The judge **recomputes** confidence from the returned
  distribution rather than trusting the backend's own number.
- **Shipped thresholds**: `DEFAULT_TAU = 0.5`; `CALIBRATED_TAUS = {("d1","d1-2B","sea-state.v1"):
  0.7, ("d1","d1-3B","sea-state.v1"): 0.76}`; standing `band = 0.15`, `dwell_up = 2.0`,
  `dwell_down = 0.0`. The 3B's margin-0.7 τ is **restated** as top-probability 0.76 on a 5-way
  question via `1/K + m·(1 − 1/K)` — "the restatement is the same gate, not a new one".
- **The E1 measurement**: "on the action gate **every** d1-2B error sat below confidence 0.5 —
  above 0.5 the model was 196/196 exactly right, and a gate at 0.5 caught 100 % of the errors with
  2 % of the traffic." d1-2B 0.985 vs d1-3B 0.880 (22 discordant items vs 1, McNemar p = 6×10⁻⁶).
- **The counterexample**: d1-omni-600M "mean confidence 0.973 at 0.415 accuracy, and **72 % of its
  errors sit in the [0.9, 0.995) band** — its uncertainty is not where its errors are, so no
  threshold on its confidence can gate anything."
- **Hysteresis**: at the calibrated τ the raw threshold "flickers 66 times in 240 ticks"; the
  standing (band 0.15, dwell_up 2, dwell_down 0) leaves **1**, "with the raw gate's catch of the
  model's misreadings and its agreement kept" and "a drop latency of zero and an act latency of at
  most two ticks".
- **Latency budget** (d1-3B = `lfm2-d1`, Q8_0, llama-server, fresh state per request): standalone
  p50 **49.00 ms** / p90 58.84 ms; pack-of-3 p50 116.94 ms; pack-of-5 194.58 ms; marginal cost of an
  extra question in a shared-prefix pack **34.0 ms**; d1-2B 32.21 / 35.77 ms on the sea-state task.
  "A decision costs **~49 ms**, not 16 ms."
- **Calibration surface**: per (backend, model, task) cells with accuracy, Brier score over the whole
  vector, ECE over reliability bins, reliability curve, an **escalation sweep** (at each τ: share of
  wrong judgments caught, share of right ones taxed), bootstrap intervals (2,000 seeded draws) and a
  **paired** bootstrap for improvements; recalibration by temperature or isotonic map, kept only if
  it improves the **held-out** Brier score on a **time-ordered** split; drift measured by AUC of the
  newest window falling to the coin-flip line, by ECE moving beyond the cell's own history, or by a
  stale scale no longer improving the newer window. The calibration was measured over **1,470
  recorded judgments**.
- **Escalation ladder**: local d1-2B → cloud Clef / Jev → a cloud LLM work order; a judgment still
  below τ at the end of the ladder is **surfaced, not acted on**; a judgment with **no confidence at
  all** "never passes and leaves the standing untouched".
- **Every attempt is a row**: author, distribution, confidence + the definition it was computed
  under, the backend's own number, scope, τ and `tau_source` (calibrated/configured/default), gate
  word, cost, latency, hashes of state/questions/pack, the rung escalated from; refusals are rows
  too, with `refusal_then_escalate`.
- **Cold-start gate** (`core/coldstart/gate.py`): `MELT_AT = 2` flips ask→act, guess→claim and
  silence→speech together, per builder × reason code; confidence levels are **ratios with
  denominators** (`HIGH_CONFIDENCE_RATIO = 0.75`, `MEDIUM = 0.5`, `MIN_OBSERVATIONS_FOR_CERTAINTY = 3`).
- **The judge's own negative**: on the sea-state task the d1-2B's AUC is **0.2815** — confidence
  *anti*-correlated with being right, because the prompt names the decoy first in 35 % of steps.
  "On that task the gate's **sign** is wrong … and no τ fixes it; the fix is upstream, in the
  prompt." Fixing the prompt (canonical ordering) moved the same cell to AUC **0.5766 [0.5050,
  0.6457]**, and the d1-3B from accuracy 0.3292 → 0.4875 (decoy-first 0.0 → 0.4634).
- **Both-order diagnostic**: on a 240-step reversed replay it catches 24.6 % of d1-2B errors and
  2.5 % of d1-3B's, costs two calls per judgment, and "inside a 10–30 % escalation budget it
  catches no more than the τ gate does".

**Adaptive depth** specifically: `plato-mythos`'s ACT-halt mapping and `core/hysteresis`'s dwell
are the only depth-control mechanisms found; there is **no** learned early-exit head, no
confidence-head-with-budget, and no per-token layer-skip implementation in the inventory.

**Other candidates (weaker)**: `confidence-cascade` (GREEN/YELLOW/RED zones; sequential confidence
multiplies, parallel averages with weights); `e-process` (anytime-valid, with a bet cap —
`EValue::guarded(eps)` replaces each factor `e` by `(1−ε)·e + ε ≥ ε`); `jev-lab` (a measured
characterisation of the judge, largely negative — Section F).

---

## E. Negative results and dead ends (verbatim where quoted)

Ordered by how much they constrain the design.

### E1. Precision promotion on uncertainty — **dead on arrival** on this hardware
`SI-Thor/builder-ide/docs/research/liquid-study.md` §1.2, I1:
> "**Why it is dead on arrival, on our box.** lab-cascade's E1 found precision changes **no
> accuracy** (0 of 27 within-size pairs significant …). If the 4-bit answer and the 16-bit answer is
> the same answer, promoting on uncertainty promotes to *the same answer*. There is no accuracy to
> recover. Worse, 4-bit is *slower* than 16-bit on this Thor (600M: BF16 82 ms p50 vs Q4 109 ms;
> 2B: 273 vs 313 ms) — so promotion costs time and buys nothing."

### E2. The text route to a golden-core validator — **measured dead**
> "E1's T2 also lands on this document: the critic's 51-member reference set, as text, is at or
> below the 0.706 majority baseline for **every** cell (macro-F1 0.17–0.48; `missing_object` and
> `texture_swap` never detected) — the text route to the golden core (I2) is measured dead, and the
> live route is the vision cell."

### E3. The state-snapshot check — **crashed before measuring anything**
> "The third, §4.2 (the state-snapshot check), **crashed before measuring anything**: a one-line bug
> in its probe — `scripts/exp_b_state.py` unpacking `decide()`'s three-tuple into two values —
> fired seconds after its server came up … `results/exp_b_state.json` therefore **does not exist**,
> and every '§4.2' sentence in this document that read as a box measurement has been re-worded to
> what the llama.cpp source establishes."
>
> "The restore's exactness on this box is not measured … until it is re-run 'bit-exact restore' is
> the mechanism's design claim, not this box's result."

### E4. A hysteresis gate is **not a general technique**
> "**On d1-3B the gate is a net loss.** Every margin that reduces flips also costs accuracy (−1.25 pp
> at 0.20, −1.67 pp at 0.30), because **no d1-3B decision in 240 was within 0.10 of a flip** … The
> decisive number is the margin … If the share of decisions within 0.10 of a flip is near zero, the
> gate is a no-op and should not be built."

### E5. Hardware claims about the Thor that are **false for this box** (same document §1.1.1)
- H6: **no MIG** — "`nvidia-smi` has **no `mig` subcommand at all** on this box".
- H8: **tcgen05 / TMEM does not exist on sm_110** — "NVIDIA's own header on this box says
  `tcgen05.mma … PTX ISA 86, SM_100a, SM_100f, SM_103a, SM_103f` … **tcgen05 does not exist on
  sm_110**; it is datacenter Blackwell". The Thor's tensor cores "use the Ada-style `mma.sync`
  path, **not** `tcgen05`/TMEM".
- H2: "2070 TFLOPS is **sparse FP4**; dense FP4/FP8/INT8 is 1035 … Measured on our box: BF16
  **100–109 TFLOPS**, FP8 **178–236**, NVFP4 **371–456** … the reachable dense FP4 figure is
  ≈**456 TFLOPS max, ~44 % of the dense spec and ~22 % of the sparse headline**".
- H13/H16: no DriveOS, no GDS on unified memory, **no NVLink-C2C** (CPU and GPU share the same
  128 GB LPDDR5X); H7: "`0x3F000000` is not a device on this box … There is no public MMIO
  programming model here."
- H15: no NVDLA, no OFA. H12: no NVMedia capture buffers, no sensors.

### E6. MXFP4 × MXFP4 **does not work** on sm_110a (thor-fp4 `BENCHMARKS.md`)
> "**MXFP4×MXFP4 does not work:** relRMS ≈ 1.0 (garbage) at every shape and every configuration
> tried — alignment 128 and 32, clusters (1,1,1) and (2,1,1), K-tiles 256 … while the SF layouts
> CUTLASS builds for it have the correct vec-32 shape (cosize verified) and the same data path
> validates for NVFP4×NVFP4 and MXFP8×MXFP4. Conclusion: a CUTLASS-4.4.1-on-sm_110a gap for
> e2m1×e2m1 with UE8M0 scales; cuBLASLt refuses MXFP4 outright, so pure MXFP4 is not usable on this
> box today."
>
> And on the library path: "cuBLASLt refuses every operand mix except NVFP4×NVFP4-TN on this box
> (measured: status 7/15 for MXFP4 and all FP8/FP4/BF16 combinations)."

### E7. Blanket FP4 policies lose end to end (thor-fp4 `BENCHMARKS.md`)
> "**Why a blanket FP4 policy fails:** at small K the quantize pass and the GEMM's fixed tile costs
> dominate … Small-K FP4 layers were 2.4–3× slower than BF16 end to end." → derived crossover:
> **FP4 for K ≥ 1280 AND N ≥ 1280 at M = 4096**.

### E8. A spline cannot represent a trained dense layer (`tensor-spline/docs/SHAPES.md`)
> "**For the weights of an ordinary trained layer, the shape does not matter.** … | Rank 4, 1,024
> numbers | 47.8 % | … Rows and columns of such a layer are in no order, so neighbours have no
> reason to be alike, and a spline is a statement about neighbours. This is why a trained layer
> cannot be *converted* into a spline."
>
> Spectral reordering: "No reordering 0.00519 (0.995) → Spectral reordering 0.00503 (0.963) …
> the reordering bought 3 percentage points." And "A function of six variables does not survive
> projection to three. On average 69 % of the variance was lost."
> Measured adapters (`benchmarks/RESULTS.md`, 2026-12-26, CPU, torch 2.16.0+cpu):
> task 3 (adapter fine-tuning of a tiny transformer) — plain LoRA rank 4 **0.7133**, SplineLoRA
> matched **0.6833**, SplineLoRA tiny **0.6867**; task 2 (synthetic vision) — dense 0.8440,
> LowRank rank 4 0.8550, SplineLinear eisenstein 0.8030, bspline 0.4720, hierarchical **0.2440**.

### E9. The Rotational-Transformer's "WikiText-2" win is not reproducible from the repo
`Rotational-Transformer/`: README claims "WikiText-2 … Val Perplexity 29.1 vs 33.4 … a **13 %
> improvement** — with **~34 % fewer FFN parameters**". The repo's own result files do not contain
> that run:
- `result1.md` — a **synthetic cyclic Base-12 dataset** (2,000 sequences, vocab 12, seq_len 32);
  final loss 0.3421, PPL 1.41, snap fidelity 97.8 %, "Baseline Comparison (standard Transformer,
  same setup, 200 epochs for fairness): Final PPL **3.85**".
- `results2.md` — "TinyShakespeare (character-level)" on a **hardcoded ~800-token excerpt**;
  GTR-12 PPL 15.0 vs baseline 22.6 ("34 % lower perplexity"), snap fidelity 96.4 %, and
  "FFN Parameter Reduction **99.9 %** (384 rotor angles vs 393k standard weights)" — a comparison
  that changes the unit of work, not just its size.
- `schema-experiment.md` — repeats the 13 %/34 %/78 % figures as "we have already proven … 5
  executed PyTorch experiments", and names the WikiText-2 run — but **no WikiText-2 raw result
  file exists in the repo** (only `result1.md`, `results2.md`, `schema-experiment.md` and three
  PDFs). **The WikiText-2 number is unverified in-repo.**
Also note `Rubiks-Tensor-Transformer` is a **6 KB stub**: README claims "Rotational tensor
transformations … Novel attention mechanisms" with no code, no results, no measurements.

### E10. A witness log that cannot see a change (`cellgraph`)
> "**Then it caught a bug in its own witness, which is the part worth reading.** `tensor_digest` was
> casting every cell output to `float32` before hashing. The outputs are `float64`. So a weight
> perturbation that moved 5 activations by **9.8e-10** produced two arrays that were genuinely
> different and **byte-identical after the cast** — and the canary reported *no fault*. The tool was
> blind, and not because the hash was weak: the blindness was upstream, in the precision handed
> *to* the hash."
>
> "A witness log that cannot see a change is worse than one that does not exist, because it reports
> 'no fault' with the same confidence as everything else."
Fix rules now pinned by tests: (1) hash the array you have, not a narrower version of it;
(2) put the dtype inside the digest.

### E11. A fabricated reward sat in the training signal for a day
`agent-world/reflex/agent_world_reflex/models.py`:
> "**The arithmetic that stood here before scored a partial as 0.5**, which read 'we could not
> measure this' as 'this wins half the time': a fabricated, constant reward, and a high one — higher
> than any working gatherer's true rate. A skill that cannot be scored sat at 0.5 on every play,
> taught the bandit nothing, and held its role on a number nobody measured (**the scout's survey
> played 18,066 times at exactly 0.5 on 2026-11-01**). A partial is not half a win; it is no
> measurement."

### E12. The teaching-moment filter is not worth its compute
`agent-world/gym/agent_world_gym/recorder.py`:
> "Crafter round 2 … settled which frames a student should learn from: **all** of them, at the
> largest gradient budget available. A subset is a compute-saving shortcut for a small budget, not a
> way to pick better lessons — the round-2 verdict was that the teaching-moment filter keeps
> 98.8 % of the decisive frames anyway and teaches nothing beyond its own selection."

### E13. Jev cannot adjudicate a rule (`jev-lab`, measured 2026-10-18 against `jev-latest`)
> "Jev is a **surface-form matcher**. … It **cannot adjudicate a rule**, and it **cannot be trusted
> with a bare result** — asked to pick between two result objects for the spec's own hardest case,
> it picked the wrong one **9 times out of 9, in every arrangement of the options**, for a content
> reason rather than a position one. Its one solid capability is **semantic triage**: over 24 real
> fleet READMEs it ranked them at **precision 0.909 / recall 0.909** against a grep-verifiable
> ground truth, and the three disagreements were the useful output — in two of three, **Jev was
> right and grep was the artefact**."
> Also: the empty-state launder rose from a recorded 0.610 to **0.99** ("A harness whose state
> fetch fails reports *perfect confidence*"), and the noise band on contradictory state is
> **0.040**, twice the recorded band.

### E14. One bad sample blinds a naive monitor (`e-process`)
> "**One bad sample blinds the naive monitor.** … a single confidently-wrong sample can carry a
> factor of exactly 0 (in the recorded case, a materialised probability that underflowed to 0.0 in
> float32). The product hits zero and stays zero … the naive process had climbed to `log10 E ≈ 113`
> before the bad sample arrived."
> Fix (0.1.3): `EValue::guarded(eps)`; measured end `log10 E = 110.8`, worst single-step drop
> 2.00 dex at ε = 0.01, in-distribution cost 0.82 %, no extra steps to threshold.

### E15. Quantum canon: 0/5 and 0/15
`quilt-quantum-canary` (inventory description): "Quantum polyformalism canary — empirical finding:
**0/5 quantum schemes match fleet canary**. Quantum polyformalism is speculative."
`quilt-quantum-canary-bridge`: "**0/15 bridging strategies** match fleet canary."
(the mechanism is documented: canary string → audio 16 kHz → quantum state → 8-bit measurement →
FNV-1a → compare against `0x024a555471370b18d`.)

### E16. A repo deleted against its own precondition check (`quilt-gpu-lab-witness`)
> "On 2026-10-03 I deleted `play/quilt-gpu-lab` (702 MB: 222 MB of `.git`, 317 MB of a `target/`
> directory with no `.gitignore`) during a workspace cleanup. **My own precondition check printed
> `STOP` and I deleted it anyway.**" — local HEAD `fb9a723`, remote main `ca664ce`, "NOT on
> remote - STOP ← the check said stop".

### E17. A fork that promises Quilt work and contains none (`quilt-ml-architecture/ARCHITECTURE.md`)
> "`SuperInstance/llama3-from-scratch-in-quilt` — **public**, 16 MB, last pushed **2024-05-23** … Two
> commits, both upstream's … There is no SuperInstance commit. No divergence. The innovation was
> never brought in. … That is worse than having no repo, because the name is a promise the contents
> don't keep."
> And the doctrine worth stealing: "**Its design target is legibility, and it achieved competitiveness
> anyway.** 950 lines you can read end to end, versus vLLM's hundreds of thousands … **the unit has to
> fit in someone else's head.**"
> Its own honest risks: "**A transformer block is not a cell.** … The mapping is a *design proposal*
> until the witness story is real"; "**E-processes need a forecast, not a point prediction.** … Until
> cells emit genuine predictive distributions, the e-process is not available."

### E18. The 72.9M local model failed its own battery (`si1-runner`)
> "A narrow, real, unverified clerk — not a parlour trick, not a cell mind. Fit for a board only
> behind a verification gate." Fresh grade-school math **11/20**; Gettysburg-domain arithmetic
> **2/5**; WinoGrande-style commonsense **1/10** — "Not wrong answers — *no* answers: on 9/10 it
> deflects, apologizes, or echoes the question instead of committing to a choice. Below chance
> because it won't play."

### E19. Archived, never-developed attempts
- `attention-daemon-early-version`: "Salience attention experiment. **1KB scaffolding — never
  developed beyond initial concept.**" (description: "[ARCHIVED] Early salience experiment.")
- `LLMs-from-scratch-early-version`: "Early experiment wiring LoRA adapters into PLATO rooms.
  **Missing critical pieces: weight persistence (safetensors), real PLATO client, adapter reload.**"
  → superseded by `plato-training`.
- `quilt-mojo-lab` exists as a measured substrate comparison; `micro-onnx` reports "up to **186×
  speedup** on SplineLinear layers" and "for typical multi-layer models, expect **1.5–3×**".

### E20. The synesis era's own audit trail (`synesis-status/`)
- `FINAL_STATUS_REPORT.md` (2026-01-02): 20/22 sessions complete; 115/115 tests; **1 remaining
  issue requiring architectural decision** (thread safety, "CLI Polish … thread safety WIP").
- `BUILD_STATUS.md`: **Phase 2 Cloud Mesh 0 % — Not Started**; Phase 1 Local Kernel 100 %.
- `PERFORMANCE_AUDIT_REPORT.md`: consensus engine 25–33 % latency reduction from `tokio::join!`;
  embedding "uses deterministic SHA256 hashing (fast but **not semantic**)"; and an unresolved
  inconsistency — the docs say parallel execution was implemented, "The sequential pattern seen here
  may be an older version or may have been reverted for safety."
- Bug ledger: "**Relevance scoring calculation (was inverted, now correct)**"; "Agent process calls
  using AgentInput wrapper"; "Constraint extraction assertions".
- The **bench suite measures simulations, not the system**: `synesis-benches/agent_execution.rs`
  implements "Pathos processing" as `query.split_whitespace().filter(len>4).count()`, "Logos" as
  `words.len() * 2`, "Ethos" as `query.matches('?')`; `knowledge_vault.rs` uses "Placeholder
  embeddings (384 dims)". The `consensus.rs` bench defaults (pathos 0.25 / logos 0.45 / ethos 0.30,
  threshold 0.85, max_rounds 3) are, however, the authoritative record of the intended router rule.

### E21. The 98.8 %-filter / no-learning verdict and the 0.5-reward verdict together
Both belong to the agent-world gym: the *shape* of the trace→pair pipeline is sound, but two label
rules were wrong and were corrected in code and comments (E11, E12). A design doc should carry
these two rules forward verbatim: **partial ⇒ no label** and **keep every frame**.

### E22. What the earlier Liquid/LFM work itself concluded
`liquid-study.md` §1.1.5, "The claims that survive contact with the box":
> "1. **Decision models are the right shape.** … 2. **Snapshots of model state are a real, supported
> mechanism** … 3. **Precision is not a lever. Size is.** 4. **The chats' hardware layer is a
> different product.**"
And L7: the three d1 sizes report confidence by **three different formulas**, so "a confidence
column putting the three sizes side by side is comparing a margin against a probability against
another margin. **Anyone comparing confidence across d1 sizes must fix the definition first.**"
And L13: "LFM2 is a **hybrid**: 10 double-gated short-range convolution blocks + 6 grouped-query-attention
blocks … The attention blocks keep a KV cache; what LFM2 removes is *most* of the sequence, not the
cache." — i.e. the brief's "LIV gated short conv (k=7) + sparse global GQA" is *exactly* LFM2's
recipe, which the ecosystem has already named and measured.

---

## F. What the brief asks for that does **not** exist in this inventory

| brief element | status | closest thing found |
|---|---|---|
| differentiable weighted-consensus router | **absent** | `synesis` weighted *scalar* consensus (0.25/0.45/0.30, τ 0.85); `plato-mythos` *deterministic* room routing; no gradient path through expert selection found anywhere |
| LIV gated short conv, k = 7 | **absent as an implementation** | the *concept* is LFM2's (10 double-gated short-range conv blocks), measured only via llama.cpp serving; no local implementation, no k value verified |
| sparse global GQA anchor layers | **absent** | `cuda-ghost-tiles` (8×8 learned tile sparsity, no measurements); `ternary-attention`; `SageAttention` (quantized attention, needs verification on Jetson) |
| pythagorean48 6-bit trust head | **absent** | `pythagorean-quantize`, `triple-snap`, `proof-vector-search` (PythagoreanManifold, 50 % memory cut, recall preserved) — but **no 6-bit head, no "pythagorean48", no trust head** |
| conservation-law regularization in a training loop | **absent** | γ + η = C exists as a *ledger constraint* (`fleet-budget`: "D1 ledger that enforces γ+η≤C at the database level — conservation law as CHECK constraint"), as an architecture invariant (`plato-mythos` ρ(A) < 1) and as a CUDA primitive (`native-conservation-core`) — never as a loss term |
| MXFP6 | **absent** | thor-fp4 implements NVFP4, MXFP8, MXFP4; the `mxf8f6f4` kind is named but the f6 format (e3m2?) is **not stated**; MXFP4×MXFP4 is measured broken |
| ternary in the mixed-precision mix, on Thor | **absent** | ternary crates are CPU/Rust only; no ternary measurement on sm_110 |
| trained weights of any kind | **absent** | `plato-mythos` has no weights; `si1-runner`'s 72.9M was measured and failed; the d1 models are GGUF served by llama.cpp |
| trace→training-pair data at LLM scale | **partial** | ~70,000 plays (agent-world) and 1,009 Q/A tiles (plato-mythos) — tiny by SFT standards |

## G. Unverified / risks

- **No result file exists for the Rotational-Transformer's WikiText-2 claim** (E9) — unverified.
- The **exact f6 (MXFP6) element format** on sm_110a is unverified from the repo text.
- **`moe-sheaf`'s conjecture was never tested** — any statement about H¹ and generalization from
  this ecosystem would be unfounded.
- All Thor numbers are **shared-box numbers**: thor-fp4's own tables report load 4.2–9.0 on a
  14-core box with "other seats' GPU jobs", and mark starred BF16 ratios as **upper bounds**
  ("the lab's locked, interleaved sweep measured BF16 at 104–171 TFLOPS … giving **FP4/BF16 =
  2.5–4.3×**; treat the starred ratios as upper bounds"). Quote the locked 2.5–4.3×, not the 8.3×.
- The liquid-study's own §4.2 numbers do not exist (E3); its §4.1 and §4.3 do, and the drift check
  was +0.61 ms on a 49 ms median (1.2 %).
- **`Rotational-Transformer`'s "Base-12 quantized rotors"** and **`logtensor`'s guidance framing**
  are analogies with measured toy-scale outcomes; neither is a Liquid/LFM mechanism.
- `patchwork-quilt` (org) is about git substrates (`git.pp`, `stitch`, `gitpp-app`) — **no ML
  content**; `si-ready` holds one item (`wsl-npu-bridge`, an NPU bridge) — **no ML content**;
  `purplepincher` is edge tooling — the only ML-adjacent item is `pincher` (the reflex engine).

## H. Suggested next steps for the architect

1. **Adopt `SI-Thor/builder-ide/core/judge` as the confidence-gating reference implementation** and
   port its four ideas verbatim: one canonical confidence definition (top probability) recomputed
   from the distribution; τ per (backend, model, task) with a shipped calibrated table and a
   `tau_source` on every row; a calibration cell (Brier, ECE, escalation sweep, bootstrap) per
   cell; and a *standing* gate (band + dwell) for state that persists across ticks. Its own
   numbers (100 % error catch at 2 % traffic; 66 → 1 flickers) are the only measured confidence-gating
   evidence in this ecosystem.
2. **Treat `thor-fp4` as the quantization ground truth** and inherit three rules: certify every
   kernel against an FP64 reference from the same codes+scales; use the shape table, never a blanket
   policy (crossover K ≥ 1280 **and** N ≥ 1280); and assume MXFP4-only and any f6 path are
   unavailable until measured.
3. **Do not reuse the synesis consensus rule as-is.** A weighted sum of three scalar confidences with
   a hard τ is not a router; the brief's differentiable weighted-consensus router should be built
   as a *new* component, and the synesis weights (0.25/0.45/0.30) and threshold (0.85) should be
   cited as the historical prior, not as the design.
4. **Build the data pipeline on the agent-world format, not on an invented one.** The record format
   (`tile.played` SQLite rows with a JSON payload; skills content-addressed; a declared-and-checked
   `Prediction`; `Outcome.measure`; `propensity` recorded at the choice) plus the two rules
   (*partial ⇒ no label*, *keep every frame*) are the pieces that make the corpus usable. Note the
   volume ceiling: ~70,000 plays is a demonstration corpus, not an SFT corpus — state the target.
5. **Write the dead ends into the design document**, not just the successes. The precision-promotion
   result, the text-golden-core result, the crashed snapshot check, the MXFP4 failure, the spline-
   can't-represent-a-trained-layer result, the 0.5-reward incident, the witness-precision defect,
   and the 0/5 quantum-canary are all cheap, dated, and directly constrain choices the brief makes.