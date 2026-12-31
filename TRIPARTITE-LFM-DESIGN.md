# Tripartite-LFM — Architecture Design

**Status:** v0.1 synthesis, 2026-12-28. Superseded as the architecture by `TRIPARTITE-LFM-VISION.md`, including §15 after the first Thor run. Built from eight research passes over 5,539 SuperInstance
repositories plus the external literature. Every design decision below cites either a repository
file/symbol or a paper. Where the evidence contradicts the original brief, the brief loses.

**Companion evidence files** (all in `research/`): `p1-consensus.md`, `p2-substrate.md`,
`p3-silicon.md`, `unlisted-math.md`, `unlisted-ml.md`, `frontier-arch.md`,
`frontier-hw-quant.md`, `frontier-theory.md`, `inventory-full.jsonl`.

---

## 0. What the evidence changed

The brief is a good instinct wrapped in roughly a dozen claims that the estate's own measurements
contradict. These are the corrections that drive every design decision downstream.

| # | Brief claim | What the evidence says | Consequence |
|---|---|---|---|
| 1 | LIV gated short conv **k=7** | k=7 is **LFM3** (arXiv:2612.00514); LFM2 uses **k=3**. "LIV" appears **0 times** in either report — it is Liquid's umbrella term (STAR, arXiv:2411.17800). | Adopt LFM3's block layout, drop "LIV" from the spec. |
| 2 | **O(1)** rolling state, eliminating KV-cache bloat | The rolling state is **O(k) = 6 taps**. LFM2 keeps a KV cache in its attention blocks; "what LFM2 removes is *most* of the sequence, not the cache." | Claim bounded-window state, not O(1) memory. |
| 3 | MXFP6 (E2M3) for gates, GQA, heads | PTX-legal on `sm_110a` but **no published Thor FP6 rate**, no verified NVIDIA sm_110 MXFP6 kernel, and a different scale layout (32-elem UE8M0 vs NVFP4's 16-elem UE4M3). | Gates and heads go **FP8/BF16**. |
| 4 | Ternary 1.58-bit reflex core | **No Blackwell tensor-core path.** CUDA cores only. Best published W1.58A4 (~1.42×) is on RTX 4090 / Orin Nano. BitNet-class results require from-scratch training. | Drop from v1. Offline research track. |
| 5 | `tcgen05.mma` on Thor | **Confirmed available** on `sm_110a` per NVIDIA CCCL (SM_100a/f, SM_103a/f, SM_107a/f, SM_110a/f). The box's local header predates it, which is why `thor-fp4` needed a CUTLASS patch. | Upgrade JetPack 7.2 (CUDA 13.2.1); retire the patch. |
| 6 | `pythagorean48-codes` `0..47` 6-bit trust head | Two incompatible codebooks. `pythagorean48-codes` is **48 directions in a u8** (5.585 bits) and only **1,688/2,304** pairs compose closed. `pythagorean48` is **60 directions + NONE in exactly 6 bits** with an exact closure tracker. | Emit `Way` (60+1, 6 bits). Verify closure with `Trail`, never by adding codes. |
| 7 | `the-rotation` uses pythagorean48 holonomy | `the-rotation` has **zero** pythagorean48 references. Its closure check is a 4×4 float Frobenius norm `‖T−I‖_F`. | Holonomy moves to exact rational arithmetic, external. |
| 8 | Conservation law γ+H = 1.283 − 0.159·log(V) as a regularizer | Three variants coexist (1.283 code / **1.364 live daemon** / 0.870−0.232·log V). Slope **not derived**; universality **fails** across coupling classes (~1.2× spread at V=30). Measurement functions live in `fleet_health_v2`, absent from every repo. | Do not use as a loss. Use a per-stage information-loss check instead. |
| 9 | Bayesian-confidence early exit | The literature now calls this deficient: "calibration alone is not sufficient" (arXiv:2508.21495 v3). And `flux-trust` **withdrew** its own Bayesian claim. | Use Early-Exit Failure Prediction plus a certified numeric bound. |
| 10 | `quilt-mhs` memory-mapped matrix state | It is an adapter to Anthropic's unpublished MHS over a `BTreeMap<String, SheetCell>`. Its own audit: "Telemetry history — Does not exist." | The real fixed-stride formats are **QUF** and **QuiltWire**. |
| 11 | `moe-sheaf` H¹ predicts generalization | The conjecture was **never tested**: no results file, synthetic generalization score, uniform-routing fallback. No external paper applies sheaf theory to MoE routing. | Diagnostics only, pre-registered against controls. |
| 12 | Polyrhythmic LCM layer schedules | **No external precedent whatsoever** — but the estate has an implementation: `agent-polyrhythm`'s `PolyrhythmicScheduler` with `groove_point` = LCM. | Cut from v1, keep as an ablation. Evaluate the internal scheduler; do not assume it works. |
| 13 | Pathos / Logos / Ethos as PLATO's agents | On disk PLATO's triad is **γ (Human), H (Application), τ (Hardware)**. Pathos/Logos/Ethos live in only three small repos, and **no Synthesizer agent exists anywhere**. | The 3+1 block is a *synesis* concept, not a PLATO one. Do not claim PLATO provenance for it. |
| 14 | `plato-mythos` as the data-bottleneck precedent | It uses **γ+η=C**, a *different* law from γ+H, and believes its corpus is 1,009 tiles. Verified: **61,168 tiles across 162 rooms**. Its 8,800-tile target is already met. | Its "bottleneck is data" verdict is about its own file, not the estate's corpus. |

Three further findings shape the design without contradicting the brief:

- **Experts are substitutable, not specialized.** INT4 quantization changes 0.53 of 8 selected
  experts per token, yet replaying exactly those routes at full precision reproduces only **2.7%**
  of the quality loss (arXiv:2608.26612). Typed experts are therefore an *auditability and
  orthogonality* mechanism, not an accuracy mechanism — but orthogonality is exactly what makes
  sparse routing tractable (the Coherence Barrier, arXiv:2601.03577). That is the honest case for
  Pathos/Logos/Ethos.
- **Protecting the router does not pay.** Full-precision routing replay recovers a constant 8–17%
  of quantization damage — 0.75% of base perplexity at shipping depth — and turns *harmful* past a
  damage cliff (arXiv:2612.13752). Spend precision on uniform expert precision; instrument the
  routing-change rate.
- **The corpus is a demonstration, not a training set.** ~70,000 agent-world plays and 1,009
  PLATO tiles. `plato-mythos` — the closest architectural twin — has no weights and concludes
  "the bottleneck is entirely data — not model design."

---

## 1. Cross-repo synthesis matrix

Selected mappings. Full tables (78 rows) live in the companion files.

### 1.1 Consensus, roles, handoff

| Repo → file → symbol | What it does | Neural module | Shape / loss |
|---|---|---|---|
| `synesis-core/src/consensus/mod.rs` → `AgentWeights`, `calculate_aggregate` | Fixed weights P .25 / L .45 / E .30, threshold 0.85, `max_rounds` 3 | Router column-marginal targets | `m ∈ ℝ⁴`, enforced by OT projection, not learned |
| same → `evaluate` | Ethos `verdict == Veto` short-circuits **before** aggregation | **External hard gate.** Model emits a verdict token; runtime enforces | non-differentiable, by design |
| same → `generate_feedback` | Names *every* agent tied at minimum confidence | Tie-aware credit assignment | per-expert gradient weight |
| `synesis-core/src/manifest.rs` → `A2AManifest` (19 fields) | Per-round state carrier | Rolling state slot | `[B, S, d_state]` |
| `synesis-core/src/council.rs` → `Council::process` | Pathos runs round 1 only; Logos ∥ Ethos-prefetch | Adaptive depth: Pathos is cheap, Logos is expensive | depth budget |
| `Equipment-Consensus-Engine-PHP/src/WeightCalculator.php` → `WeightProfile` ×10 | Domain-conditional weight triples + content-conditioned adjustment rules | **Domain head** setting OT marginals | `[B, T, 4]` |
| `baton-protocol/core.py` → `Baton{state,next,meta}` | Flat state, ordered next actions, TTL 168 h. **No confidence field** | Handoff serialization | 6-bit `Way` block + discrete actions |
| `Baton/src/baton/validator.py` → `Validator::validate` | 1 env change → STALE, confidence ×0.5; ≥2 → EXPIRED, ×0.1 | Trust decay schedule | scalar, external |
| `flux-trust/src/lib.rs` → `TrustTable` | Additive asymmetric +0.1 / −0.3, decay 0.01/h, permanent revoke | Trust head semantics | 6-bit code + external table |
| `the-rotation/crates/rotation-core` → `BetaPosterior` | Beta posterior with forgetting factor | Recurrent belief state | `[B, S, 2]` |
| `the-rotation/crates/pid-cascade` → `CascadePID` | Resource 5.0/0.5/0.2, cognitive 2.0/0.3/0.1 | Depth/compute budget controller | external controller |
| `the-rotation/crates/log-tensor` → `CycleState` | 30 links, `‖T_cycle − I‖_F`, adaptive ε | Cycle-closure diagnostic | 30×4×4, external |
| `flux-mesh/SPEC.md` → `Port`, `PortPhysics`, `B(a,r)` | Blind-width drives context size, speed, threshold, port bias; **B2: B→0 as coverage grows** | **Blind-width head** — the organizing idea of this design | `[B, T, 1]` |

### 1.2 Exact arithmetic, codebooks, lattices

| Repo → file → symbol | What it does | Neural module | Shape / loss |
|---|---|---|---|
| `pythagorean48/src/way.rs` → `Way` (`COUNT=60`, `NONE`) | 60 exact directions + sentinel in 6 bits; `FIRST` 15 triples/quarter, every hypotenuse a product of 5·13·17·29 | **Trust head** output space | 61-way classifier, 6-bit emit |
| `pythagorean48/src/way.rs` → `HALFWAY`, `Way::nearest` | Division-free, trig-free nearest direction via 15 half-plane tests | Quantizer from continuous head to code | exact integer |
| `pythagorean48/src/pack.rs` → `pack`/`unpack` | 8 directions in 6 bytes; `quarter_all` rotates all 8 in bit ops | Serialization of 8 trust decisions | `[u8; 6]` |
| `pythagorean48/src/trail.rs` → `Trail{parts[4], quarter}` | Unbounded exact closure via four prime counters | **External** long-horizon closure check | 4 counters |
| `rational-rotations/src/lib.rs` → `Rot2/Rot3`, `holonomy3` | Exact SO(2,ℚ)/SO(3,ℚ) in reduced `i128`; 10⁶ cycles exact vs f64 drift 4.7e-11 | **External** per-block closure (54-composition bound) | exact rational |
| `holonomy-consensus` → `HolonomyConsensus` | `Hol(γ)=∏gᵢ` over GL(9), float | Specification of *what* to check; honest about failure modes | float twin |
| `zhc-consensus/docs/THEORY.md` | `holonomy(C)=ΣT mod 2π`, `E≥2V−3`, `β₁=E−V+C` | Geometric consensus alternative to voting | diagnostic |
| `eisenstein-quantize/src/lattice.rs` → `HexPoint` | A₂ lattice, 6 neighbours, exact `i64`; claims 3.9% lower MSE than square (repo's own figure, unverified) | 2-D quantization grid for planar weight pairs | exact integer |
| `constraint-theory-core/src/quantizer` | Ternary (BitNet rounding), Polar, Turbo, Hybrid; `k=⌈log₂(1/ε)⌉` | Reference quantizers; bit-width formula | — |
| `snap-lut` → `snap_lut.h` | 1024-entry LUT, 65 triples, Q4.12, zero FP, deterministic WCET | **Certifiable** trust path (alternative to learned head) | integer, WCET-bounded |

### 1.3 Substrate, formats, conservation

| Repo → file → symbol | What it does | Neural module | Shape / loss |
|---|---|---|---|
| `plato-tile-core/src/lib.rs:735` → 384-byte codec | `id(64) question(128) answer(128) domain(32) tags(20)`, `confidence f32@372`, `ghost f32@376`, `use_count u32@380` | Per-token fixed-width state cell | 384 B |
| `plato-tile-library` (162 rooms, 61,168 tiles) | `_hash = sha256(question+answer)[:16]` (recomputed and confirmed) | Corpus schema — note only 0.1% carry `_hash` | — |
| `quilt-c/include/quilt/quf.h` → `quilt_quf_dial_row_t` | 32 B: u16 int, u16 **Q15.15**, 4-bit type tag, 24 B pad; sections power-of-2 aligned (32); zero-copy; FNV-1a-64 hash | Per-token cell with a mixed-precision analog slot + 4-way role tag | 32 B |
| `quilt-rust/.../quilt-wire/src/lib.rs` → QuiltWire v0 | Pinned 16 B frame, CRC16-CCITT-FALSE; deliberately no timestamps, quality reports, routing headers | Inter-expert message format | 16 B |
| `forge-conservation/src/lib.rs` → `conservation_ratio` | `CR = min(H(out)/H(in), 1)`; overall = **product** of stage CRs; `worst_stage` | **Per-block information-loss check**, composes across the stack | scalar per block |
| `neural-conservation/experiment.py` → `conservation_ratio` | `CR = 1 − Var(L·f)/Var(f)` over a gradient-correlation graph. Measured r = −0.41 vs accuracy, −0.25 vs gen gap | Weak training regularizer (honest: weak) | scalar |
| `plato-ng/core/conservation_v2.py` | slope −0.159, intercept **1.283** (R²=0.9602); daemon uses **1.364**; 3σ gate; 4 anomaly classes | **Not a loss.** Optional runtime monitor only | — |
| `exocortex-embed-mojo` → `random_proj`, `quantize` | JL projection + f64→i8 scalar quantization, SIMD | Retrieval-side projection for external memory | — |

### 1.4 Gating, Mixture, sheaf

| Repo → file → symbol | What it does | Neural module | Shape / loss |
|---|---|---|---|
| `lau-conservation-matrix/src/sinkhorn.rs` → `SinkhornBalancer` | Differentiable projection onto doubly stochastic matrices | **Router feasibility** — prescribed marginals | `[B·T, 4]` |
| `lau-conservation-matrix/src/birkhoff.rs` | Greedy permutation decomposition (heuristic, not certified) | Discrete routing codebook | — |
| `lau-sheaf-spectrum/src/neural.rs` → `SheafNNLayer` | `X' = σ((I − tL)·X·W)`, `L = DᵀD` | **Synthesizer** mixing operator | `[4, 4]` + `W` |
| `moe-sheaf/src/moe_sheaf/cohomology.py` → `compute_h1` | `H¹ = dim(ker ∂₁) − rank(∂₂)`; **not differentiable** (`matrix_rank`) | Router diagnostic only | — |
| `persistence-landscape` | Bubenik landscapes: Lp-comparable, averagable | Makes the diagnostic diffable *after* the fact | fixed-length |
| `lau-tropical-agent/src/attention.rs` → `TropicalAttention` | Temperature-controlled hardmax; max-plus limit | Hard routing at deployment; temperature curriculum | — |
| `lau-eigenfunction-policy/src/dirichlet.rs` | Hopf–Cole `z=e^{−V/λ}` → linear eigenproblem; Rayleigh quotient | Candidate exit signal (ground-state desirability) | power iteration |
| `lau-reward-hacking-detector` → `compute_holonomy_dec` | Holonomy of the value 1-form around a loop | Cycle-hacking penalty on the router loop | scalar, bounded |
| `SI-Thor/builder-ide/core/judge/gate.py` → `ConfidencePolicy`, `StandingGate` | Canonical `top_probability`, τ per (backend, model, task), band 0.15 / dwell_up 2; 66→1 flickers; 196/196 correct above τ=0.5 | **Reference implementation for the exit gate** | scalar + hysteresis |
| `SI-Thor/thor-fp4` → `certify.py`, DIRECTIONS §1 | FP64 reference certification; `Σ\|xᵢ\|·εᵢ` bound via one extra FP4 GEMV (externally unverified) | **Hard branch of the exit gate** | scalar |
| `kev-substrate-mojo/src/substrate/cell.mojo` → `Cell` | `id\|conv\|prev_hash\|type\|state\|source\|ts`, FNV-1a-64 (offset `0xcbf29ce484222325`, prime `0x100000001b3`) | **External** witness chain; model emits the tuple fields | — |
| `flux-vm-core` → `Profile::THOR` | `fuel_used + fuel_remaining == budget`, conserved and auditable | Per-block compute ledger | scalar |
| `cuda-instruction-set/src/lib.rs` | 128 opcodes; `fuse = 1/(1/a+1/b)`, `chain = a·b`; **does not execute** | Confidence algebra for a tool-call head | — |
| `cellgraph` | Witness defect: float64→float32 cast before hashing blinded a 9.8e-10 change | **Hash the array you have; put dtype in the digest** | — |

## 2. Architecture and dataflow

### 2.1 Backbone

LFM3's tri-hybrid layout, because the evidence says **recall — not perplexity — determines the
optimal mix** (arXiv:2507.06457, 72 models: going 24:1 → 3:1 nearly doubles RULER recall), and
every published hybrid lands at 25–37% global attention.

```
24 layers  =  13 gated short-conv (k=7, caches k-1 = 6 taps)
           +   5 sliding-window attention (window 256)
           +   6 global GQA anchor layers
```

Global anchors are distributed, not stacked at the end — retrieval lives in *full* attention and
sliding-window layers exhibit measurable "Large-Window Laziness" (EMNLP 2026). LFM2's own
hardware-in-the-loop search found that adding linear-attention or SSM branches to a conv+GQA stack
"does not improve aggregate quality and typically worsens device metrics," so **no SSM branch**.
Sandwich norm, sigmoid head gates, 50% partial RoPE (base 10⁶).

### 2.2 The 3+1 block

Each block replaces the anonymous FFN with three typed branches plus a shared synthesizer:

```
                     h_t  (d = 2048)
                      |
        +-------------+---------------------------+
        |             |                           |
   [domain head]  [router z = W_r h_t]      [conv / attention state]
        |             |
   10-way softmax   4 logits  (Pathos, Logos, Ethos, Synth)
        |             |
   marginals mu_t   S_t = Sinkhorn(softmax(z/tau), rows=1, cols=T*mu_t)
        |             |
        +------+------+------+-----------+
               |             |           |
          E_Pathos       E_Logos     E_Ethos        <- NVFP4 weights, FP8 acts
               |             |           |
               +------+------+-----+-----+
                      |            |
                [Synthesizer]  <-----+  sheaf diffusion over 4 stalks
                      |
              h'_t = sum_r S_t[r] * e_r
                      |
        +-------------+--------------+---------------+
        |             |              |               |
   [LM head]    [trust head]   [exit/failure]   [blind-width]
   next token   61-way Way     p_fail + bound   B in [0,1]
        |             |              |               |
        |        6-bit code     gate decision    route to external
        |             |              |               |
        +------+------+--------------+---------------+
               |
      ======== EXTERNAL DETERMINISTIC RUST/HOST ========
      veto gate | Trail closure | rational holonomy | witness chain | fuel ledger | tile store
```

**One complete forward pass, token t, block l:**

1. State: the conv block consumes its rolling 6-tap window; SWA/global layers read their KV cache.
2. Domain head reads `h_t` and emits a 10-way distribution over the PHP weight profiles.
3. Router emits 4 logits; entropic Sinkhorn projects the batch assignment matrix onto
   {rows sum to 1, columns sum to `T·μ`}, where `μ` is the doctrine marginal for that domain.
4. The three expert branches run in parallel (they are independent FFNs — the one place where
   "many legs, no coordinator" is literally true).
5. The Synthesizer runs sheaf diffusion `X' = σ((I − tL)·X·W)` over the four expert hidden states,
   with restriction maps derived from routing co-activation.
6. Consensus mixing produces `h'_t`.
7. Heads fire: LM head, trust head (61-way), failure-prediction head, blind-width head.
8. Exit gate: if `p_fail < τ_f` **and** certified numeric bound `B_num < ε`, skip remaining
   deliberation blocks for this token.
9. External layer: veto enforcement, exact closure verification, witness hashing, fuel accounting.

### 2.3 Why the Synthesizer is a sheaf diffusion

`lau-sheaf-spectrum/src/neural.rs` already implements `X' = σ((I − tL)·X·W)` over `L = DᵀD`. With
four stalks it is a 4×4 operator — essentially free. It inherits a spectrum with meaning: `λ₂` is
how fast experts mix, `dim H⁰` is how many independent global modes survive, and Hodge
decomposition splits consensus (exact) from differentiation (coexact).

**Honest framing:** this is a regularizer and a readout, not extra capacity. A learned 4-way mixing
would express the same function class. The design doc should not claim otherwise.

---

## 3. Mathematical formulations

### 3.1 Differentiable consensus gate as entropic optimal transport

Let `Z ∈ ℝ^{T×4}` be router logits, `τ` temperature, and `μ ∈ Δ³` the doctrine marginal
(`μ = Σ_d m_d · w_d`, `m` = domain posterior, `w_d` = the ten PHP weight profiles padded with a
fixed Synthesizer share). The assignment is the entropic OT solution

```
S* = argmin_{S ∈ U(1, T·μ)}  <S, C> - tau * H(S),
U(1, T·mu) = { S >= 0 : S 1 = 1 , S^T 1 = T * mu }
```

solved by Sinkhorn iterations (differentiable, `lau-conservation-matrix`). The cost matrix
`C[t, r]` is the expert's own declared price: `C[t,r] = 1 − cos(e_r(h_t), h_t)`, so an expert that
disagrees with the current representation is expensive to route to.

**The doctrine becomes a constraint, not an initialization.** `μ` is exactly Pathos .25 / Logos .45
/ Ethos .30 in the balanced domain, and the PHP profiles in the other nine. Training cannot drift
the council's weights without changing the domain head.

Routing loss:

```
L_route = <S*, C> + tau * H(S*)        (no auxiliary load-balance loss needed)
```

This is the structure of the two 2026 OT-routing papers (arXiv:2511.08972, arXiv:2612.40052), which
report exact quality-weighted balance without an auxiliary loss.

**Tropical limit.** As `τ → 0`, entropic OT degenerates to a hard assignment — the max-plus limit
that `lau-tropical-agent` implements and that arXiv:2601.09775 proves for softmax attention. Use
`τ` as a curriculum from soft (training) to hard (deployment dispatch).

### 3.2 Information-loss check, replacing the PLATO conservation law

The brief's γ+H law is not usable as a loss: the slope is un-derived, universality fails across
coupling classes, and the measurement code is absent from the estate. Replace it with a per-block
check that composes:

```
CR_l = min( H(h'_l) / H(h_l), 1 )        per block
CR_stack = prod_l CR_l                    overall
loss_l = 1 - CR_l                         information lost in block l
```

This is `forge-conservation`'s tile-pipeline CR, and its product form is the right composition
law for a stack. It is a **monitor and an alarm**, not a training objective — entropy ratios are
noisy and the honest measured precedent (`neural-conservation`, `CR = 1 − Var(L·f)/Var(f)`) shows
the neural analogue correlates only weakly with what you care about (r = −0.41 with accuracy,
−0.25 with generalization gap).

If a training-time regularizer is wanted anyway, use the `neural-conservation` form over a
gradient-correlation graph of the router, with a small weight, and **pre-register the null
hypothesis**: arXiv:2604.14419 shows routing topology buys ~1% perplexity across 62 controlled
experiments, so anything above noise is a surprise.

### 3.3 Pythagorean-48 alignment loss

The trust head emits `ℓ ∈ ℝ^{61}` (60 directions + `NONE`). Let `q = normalize(W_q h_t) ∈ S¹` be
the continuous pre-quantization direction. The target is the exact nearest code,
`ŵ = Way::nearest(q_x, q_y)` — division-free, trig-free, 15 half-plane tests.

```
L_trust = CE(ℓ, ŵ) + λ_align * ( 1 - cos(q, point(ŵ)) )
```

The second term is the geometric alignment loss: it pulls the continuous representation onto the
exact rational point `(a/c, b/c)`. Because `point(ŵ)` is exact, the target is a fixed rational
point on the unit circle and the loss has no float drift in its target. Discrete emission uses a
straight-through estimator through `Way::nearest` (a hard argmax over half-plane tests).

**The algebra stays external.** `quarter`, `opposite`, and `mirror` are exact on the code
(`way + 16`, `way + 32`, bit ops), so downstream trust arithmetic is closed. Closure over long
chains is verified by `Trail{parts[4], quarter}` — four prime counters, unbounded — and per-block
cycles are verified in reduced `i128` by `rational-rotations` (`holonomy3`), which is immune to
the surrounding NVFP4 numerics. `i128` holds exactly 54 compositions of a 3-4-5 rotation, which
bounds per-block verification but not the stack; that is what `Trail` is for.

### 3.4 Cycle-hacking penalty (router loop)

For a closed loop of router decisions `t → P → L → E → Synth → t`, let `dV` be the value
1-form along the loop. Penalize relative holonomy:

```
L_holo = | sum_loop dV | / sum_loop |dV|      in [0, 1]
```

This is `lau-reward-hacking-detector`'s bounded form. **Caveat carried forward:** its
`from_state_pair` is a segment-gradient approximation, not a true line integral — treat the number
as a heuristic penalty, never as a rigorous holonomy.

### 3.5 Certified exit gate

Two independent conditions, both required:

```
exit(t)  <=>  p_fail(t) < tau_f   AND   B_num(t) < eps
B_num(t) = sum_i |x_i| * eps_i          (one extra FP4 GEMV; thor-fp4 DIRECTIONS §1)
```

`p_fail` is an **Early-Exit Failure Prediction** head, not a calibrated confidence — "calibration
alone is not sufficient" (arXiv:2508.21495 v3). `B_num` is a numeric certificate: it bounds how far
the quantized answer can be from the exact one. Only the second is a proof.

Hysteresis (band + dwell) is applied **only if measured warranted**: on d1-3B the standing gate was
a net loss because no decision in 240 sat within 0.10 of a flip. Measure the flip-margin
distribution first; if it is empty near the threshold, do not build the gate.

```
Hysteresis(τ, band b, dwell_up k):
  enter "act"  when p_fail <= tau - b  for k consecutive ticks
  exit  "act"  when p_fail >  tau      immediately
```

**Veto interaction — non-negotiable.** Early exit may skip Logos-scale compute. It may **never**
skip the Ethos verdict path, or the veto guarantee is void. Ethos is the cheapest branch and its
regex pre-veto layer is deterministic; keep it in the always-run set.

### 3.6 Blind-width head

```
B_t = sigmoid(w_B^T h_t)  in [0,1]
```

Trained to predict whether the external harness would change the outcome, supervised from traces
where the harness actually intervened. `flux-mesh` invariant B2 says `B → 0` as compiled coverage
grows — this design's thesis is exactly that limit, and `B` is its runtime thermometer. When
`B_t > θ`, the runtime routes the token to deterministic Rust instead of trusting the weights.

This is the mechanism that answers "what should be compiled versus what must stay external"
*dynamically and per token*, rather than as a static partition in a document.

## 4. Upcycling and training pipeline

### 4.1 Base model: re-partition, do not re-train

The data forbids training new experts. The right move is to **re-partition an existing MoE's
experts into three role groups plus a shared group**, because the substitutability result says the
partition costs almost nothing and BTX/BTS show specialization survives upcycling.

Base candidates:

| Model | Why |
|---|---|
| **LFM2-8B-A1B** (preferred) | Already MoE: 32 experts, top-4, normalized sigmoid router with adaptive load-balancing bias, first 2 layers dense. Re-partition 32 → 3 groups + shared. |
| LFM2-24B-A2B | Same family, "roughly 1:3" global:conv ratio, if the 8B proves too small. |
| LFM3-1.7B | The tri-hybrid shape (13 conv / 5 SWA / 6 global, k=7) if the backbone layout matters more than MoE maturity. |

### 4.2 Stages

**Stage 0 — Harvest.** Freeze the base checkpoint. Extract expert FFNs and the existing router.
Build the probe corpus: ~70,000 `agent-world` plays (Minari datasets; SQLite `tile.played` rows with
JSON payload, `propensity` recorded at the choice) plus the PLATO corpus — **61,168 tiles across 162 rooms** in `plato-tile-library` (`plato-mythos`'s own `tiles.jsonl` holds only 1,009, and it mistakenly treats that as the whole corpus). Two label rules carried
forward verbatim from the estate's own corrections: **partial ⇒ no label** (a fabricated 0.5 reward
once sat in the signal for 18,066 plays) and **keep every frame** (the teaching-moment filter kept
98.8% of decisive frames and taught nothing beyond its own selection). Split by episode, never by
frame.

**Stage 1 — Partition.** Cluster the 32 experts by routing co-activation on the probe corpus into
three role groups plus a shared remainder. Use `moe-sheaf`'s `compute_h0`/`compute_h1` as
*diagnostics* for the clustering, never as a loss. Add an orthogonality term between group
representations — this is the Coherence Barrier result, and it is the concrete mechanism by which
typing makes sparse routing tractable.

**Stage 2 — Consensus router, unsupervised.** Replace the top-4 sigmoid router with the 4-way
entropic-OT router over groups. Initialize column marginals to the doctrine weights
(.25/.45/.30 plus a Synthesizer share); initialize group logits as the mean of member logits.
Train router + domain head **with experts frozen**. This stage needs no outcome labels — the
marginals are prescribed, the cost matrix is self-supervised (`1 − cos(e_r, h_t)`). This is what
makes the design trainable on a 70k-row corpus.

**Stage 3 — Heads.** Trust head (61-way, targets from `Way::nearest` on synthetic directions
derived from tile provenance), failure-prediction head, blind-width head (supervised from rows
where the external harness intervened). Small data, small heads, frozen backbone.

**Stage 4 — Experts, only if data allows.** LoRA on group experts, or nothing. At 70k rows, full
expert training is not available; say so rather than implying otherwise.

**Stage 5 — Calibrate.** Failure-prediction threshold `τ_f` from an escalation sweep; Brier and ECE
per (backend, model, task) cell; bootstrap intervals (2,000 seeded draws); **time-ordered** held-out
split; recalibrate by temperature or isotonic map only if held-out Brier improves. Adopt
`builder-ide/core/judge` as the reference implementation — it is the only measured
confidence-gating evidence in the estate (196/196 correct above τ=0.5 on the d1-2B action gate,
100% of errors caught at 2% of traffic, flickers 66 → 1 with a standing gate).

**Stage 6 — Quantize off-Thor, certify.** NVFP4 PTQ then quantization-aware distillation, on
datacenter Blackwell or a GB10-class box. Certify every kernel against an FP64 reference computed
from the same codes and scales. Apply the shape table, never a blanket policy.

**Stage 7 — Adapt and deploy on Thor.** LoRA/QLoRA adaptation (Thor: full SFT to ~4–9B, LoRA to
~9–14B, QLoRA to ~27B), then deploy via TensorRT Edge-LLM.

**Stage 8 — Controls, pre-registered.** Before claiming any of the speculative mechanisms work,
run them against arXiv:2604.14419's controls: random-fixed routing, hash routing, and top-1 routing
at matched parameter count. A null result must be interpretable.

### 4.3 The rescaling control to run early

arXiv:2612.19886 argues the NVFP4 format-training advantage may be a storage artifact. Run the
rescaling control before committing to NVFP4 format training — it is cheap and could invalidate a
whole stage of the pipeline.

---

## 5. Quantization blueprint for Jetson AGX Thor

**Target:** `sm_110a`, 128 GB LPDDR5X at 273 GB/s, 40–130 W, JetPack 7.2 (CUDA 13.2.1,
TensorRT 10.16.2). `tcgen05` confirmed available on `sm_110a` — upgrade JetPack and retire the
CUTLASS 4.4.1 `arch::Sm110` patch.

| Component | Format | Why |
|---|---|---|
| Pathos / Logos / Ethos FFN bodies | **NVFP4** weights (E2M1 + UE4M3/16 + FP32/tensor, 4.5 bpp) via `tcgen05 … .kind::mxf4nvf4`; **FP8** activations | Only path with NVIDIA-supported sm_110 kernels and published rates |
| Shared Synthesizer (4×4 sheaf operator) | FP8 / BF16 | Tiny; precision matters more than bytes |
| Consensus router, domain head, all gates | **FP8 E4M3 or BF16** | Router protection is not worth it (8–17% recovery, 0.75% ppl); gates are negligible in bytes |
| Global GQA projections | FP8 | Retrieval-critical; keep off the 4-bit path |
| Conv rolling state (6 taps) | FP8 / BF16 | Small, high sensitivity |
| KV cache | FP8, or ternary K/V with per-entry scales as a memory option | Ternary KV is unmeasured for accuracy |
| Trust / failure / blind-width heads | FP8 / BF16 | Exactness of the emitted code is structural, not numeric |
| **MXFP6** | **not used** | No published Thor FP6 rate; no verified sm_110 kernel; second scale layout to maintain |
| **Ternary core** | **not used in v1** | No Blackwell tensor-core path; needs from-scratch training |

**Shape rule, from measurement:** apply FP4 only where `K ≥ 1280` **and** `N ≥ 1280`. Small-K FP4
layers measured 2.4–3× *slower* than BF16 end to end. Fuse activation quantization into the previous
expert's epilogue rather than dequant→matmul→requant; the composed chain measured 0.82× (slower)
than two-pass.

**Certification:** every quantized kernel is certified against an FP64 reference from the same codes
and scales. Reported local quality: BF16 61.1% top-1 → FP4 PTQ 57.8% (78.4% keep) → **FP4 weights
with exact GEMV activations 59.3% (85.0% keep)** → QAT 55.1% (63.9%). The best configuration is FP4
weights with exact activations, not W4A4.

**Expect memory, not speed.** On this box, precision changes no accuracy (0 of 27 within-size pairs
significant) and Q4 ran 1.3–1.5× slower than BF16 for small models — "the decision path is not
matmul-bound, so quantisation buys memory and costs time." Precision-promotion-on-uncertainty is
therefore dead on arrival.

**Roofline.** Decode is bandwidth-bound: ~60 tok/s for 8B resident at NVFP4, ~160–280 tok/s if
2–3B is active per token. Isolated-kernel speedups shrink inside a serving engine (3.19× → 2.21×
measured on datacenter Blackwell), so treat 405 TFLOPS as a bare-GEMM number on a contended box,
not a deployable speedup.

**No repo in the estate documents AGX Thor unified-memory sizing** — `plato-jetson` targets Orin Nano at 8 GB. The 128 GB / 273 GB/s figures here come from NVIDIA's datasheet, not from any prior deployment in this ecosystem.

**Runtime.** TensorRT Edge-LLM is the officially supported path and ships sm_110 NVFP4 MoE runners.
TensorRT-LLM does not work on Jetson. vLLM works only from a source build
(`TORCH_CUDA_ARCH_LIST="11.0a"`; pip wheels carry no sm_110 kernels) and Triton's bundled
`ptxas-blackwell` rejects `sm_110a`. SGLang is partial. llama.cpp is prototype-only: an open
sm_110 bug produces garbage for IQ-quantized MoE past 8 layers on GPU.

---

## 6. What must stay external

Deterministic Rust/host code, not weights. Each of these is either cryptographic, exactly integer,
or a hard safety stop — all three are things a quantized network cannot be trusted to do.

1. **Veto enforcement.** A hard boolean short-circuit before aggregation, in every implementation.
   The model emits a verdict token; the runtime enforces. A differentiable router cannot preserve
   veto semantics as a soft term.
2. **Cycle-closure verification.** `Trail` (four prime counters, unbounded) for long horizons;
   `rational-rotations` `holonomy3` in reduced `i128` for per-block cycles. Exact in integers,
   therefore immune to the surrounding NVFP4 numerics.
3. **Witness chain.** `prev_hash` over `id|conv|prev_hash|type|state|source|ts`, FNV-1a-64. The model
   emits the tuple fields; the host hashes. **Hash the array you have, and put the dtype inside the
   digest** — `cellgraph` caught its own witness casting float64→float32 before hashing and going
   blind to a 9.8e-10 change: "a witness log that cannot see a change is worse than one that does
   not exist."
4. **PLATO tile storage.** 162 rooms, 61,168 tiles, UPSERT on `(domain, question)`, FTS5. Retrieval
   is not a vector database and should not be turned into one inside the forward pass.
5. **Fuel ledger.** `flux-vm-core`'s `fuel_used + fuel_remaining == budget` — conserved, auditable,
   THOR profile at 100M. This is the conservation law as a checkable runtime invariant, which is
   strictly stronger than a training loss.
6. **Blind-width routing.** The decision to hand a token to deterministic code is a runtime policy,
   informed by the model's `B` head but never delegated to it.
7. **Quantization certification.** FP64 reference comparison, per kernel, per shape.

---

## 7. Trade-offs and failure modes

**Typed experts may not improve accuracy.** The substitutability result (0.53 of 8 experts changed,
2.7% of the loss) says role typing is not where quality comes from. Mitigation: treat orthogonality
as the real mechanism, and validate the split on a multi-domain benchmark in the GuardZoo style
rather than on aggregate accuracy — distinct domains need distinct decision boundaries.

**Do not over-engineer the router.** Full-precision routing replay recovers 8–17% of quantization
damage and turns harmful past a damage cliff (−42% under 2-bit GPTQ). Spend the precision budget on
uniform expert precision, and instrument the **routing-change rate** per token as a first-class
metric.

**The data ceiling is the binding constraint.** ~70k plays and 1,009 tiles is a demonstration corpus.
The router must be trained unsupervised (prescribed marginals, self-supervised cost), the heads with
small supervised data, and the experts frozen or LoRA-only. Any plan that assumes expert training
is fiction.

**NVFP4 may not be a training format.** Run the rescaling control (arXiv:2612.19886) first.

**Confidence can be anti-correlated with correctness.** On the sea-state task, d1-2B's AUC was
0.2815 — the gate's *sign* was wrong, and no threshold fixed it; the fix was upstream, in canonical
prompt ordering (→ 0.5766). A failure-prediction head inherits this risk, which is exactly why the
certified numeric bound is the second condition.

**Hysteresis can be a net loss.** On d1-3B, every margin that reduced flips also cost accuracy,
because no decision in 240 sat within 0.10 of a flip. Measure the flip-margin distribution before
building the gate.

**Codebook collapse is the known failure mode.** `syzygy-forge`'s learned codebook collapsed to a
one-symbol device on real data (codeword 2 took 99.94% of cells). Sinkhorn's prescribed marginals
are the guard.

**Highest-risk coupling:** ternary role experts plus a learned consensus router has no
single-system precedent anywhere in the literature. Removing ternary removes half of that risk at
no measured cost.

**LFM3's own docs warn that long-context retrieval remains weak at 2B.** The global-anchor layers
are load-bearing; do not thin them to save bytes.

---

## 8. Open decisions that need you

1. **Veto and `NotReached` policy.** In the original engine, `NotReached` still ships the Logos
   output — only a veto blocks. Should the compiled model faithfully reproduce "disagreement is
   fine, ship anyway," or internalize something stricter?
2. **Role canon.** `tripartite-room` says Physics/Constraint/Communication; `tripartite-agent`
   says Ethos=captain, Logos=specialist, Pathos=UX; `synesis-agents` says intent/logic/truth.
   These become expert labels and the OT marginals. Which is authoritative?
3. **Wire compatibility.** `pythagorean48-codes` (48, u8) has live consumers — `fleet-coordinate`,
   `holonomy-consensus`, `aboracle`. `pythagorean48` (60, 6-bit) is the one with exact closure.
   Transcode at the boundary, or migrate the consumers?
4. **Synthesizer authority.** It has no counterpart in any repo. Can it override Ethos? `court`
   offers one model (a constitution that overrides all votes); `ConflictResolution` offers another
   (a 4-way strategy selector).
5. **Where training happens.** Thor fine-tunes but cannot pretrain. Confirm the off-Thor budget for
   Stages 4–6.

---

## 9. Suggested first spike

Two days, on the Thor: cuBLASLt NVFP4 grouped-GEMM for a three-way expert fan-out at `sm_110a`,
gates in FP8/BF16, routing-change rate logged per token, decode measured against the 273 GB/s
roofline. That single measurement tells you whether the memory budget, the shape rule, and the
expert geometry are real before any training is committed.

---

## 10. Evidence index

| File | Contents |
|---|---|
| `research/p1-consensus.md` | Roles, weighted consensus, baton schemas, the-rotation, pythagorean48 (597 lines) |
| `research/p2-substrate.md` | PLATO rooms/tiles, conservation law variants, QUF/QuiltWire, JL+i8, rhythm (420 lines) |
| `research/p3-silicon.md` | CUDACLAW, kev/flux, ternary stack, PTX reality, thor-fp4 (760 lines) |
| `research/unlisted-math.md` | 15 ranked math repos + second tier + not-usable list (700 lines) |
| `research/unlisted-ml.md` | ML primitives, negative results, data pipeline, confidence gating (606 lines) |
| `research/frontier-arch.md` | LFM2/LFM3, upcycling, adaptive depth, hybrid ratios, discrete heads (98.8 KB) |
| `research/frontier-hw-quant.md` | Thor specs, PTX on sm_110a, NVFP4/MXFP6/ternary verdicts, deployment (149 lines) |
| `research/frontier-theory.md` | Consensus layers, sheaf routing, transport, invariants, evidence grading (84.8 KB) |
| `research/inventory-full.jsonl` | All 5,539 owned repos with descriptions, languages, dates |


