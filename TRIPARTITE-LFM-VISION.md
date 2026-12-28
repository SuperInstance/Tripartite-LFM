# Tripartite-LFM — Reframe: three minds as objectives, not experts

**Status:** design proposal, 2026-12-28. Supersedes the 3+1 content-MoE framing in
`TRIPARTITE-LFM-DESIGN.md` §2.2. Written after the user explained that Pathos / Logos / Ethos are
mnemonics for hardware-centric, application-centric, and user-centric minds.

**Evidence weighting.** The primary evidence for this design is the working code: `synesis` — the
harness actually being compiled — the tripartite lineage (`tripartite-rs`, `tripartite-rs-archive`,
`tripartite-agent`, `Tripartite1`, `Equipment-Consensus-Engine`, `tripartite-room`, `baton-system`),
`sunset-ecosystem`, and the code-ingestion work (`open-mind`, `engine-ensign`). The paper corpus —
`SuperInstance-papers`, `plato-papers`, `quilt-whitepapers` — is **secondary**: it is rough, much of it
is notation or metaphor by its own reviewers' account, and it is worth reading only for nuggets the
code does not state and negative results the code does not record. Two exceptions are load-bearing
and are *not* sketches: `constraint-native-papers` (executed pre-registrations, a bit-identical
lattice trainer across five devices) and the `plato-papers/series` proofs. Where §2 cites a paper,
read it as a pointer to be checked against code — not as the finding itself.

---

## 1. The reframe, and why it matters

The v0.1 design treated the triad as three **content experts**: three FFN branches producing three
candidate answers, mixed by a router. That was the wrong shape.

The user's description is three **adaptation loops**. Each mind accumulates knowledge — of the
instance it runs on, of the purpose of its loop, of who is reading — and changes how the system
behaves. That is not a mixture of experts. It is one body with three objectives and three private
memories.

The evidence forces this. **Experts are substitutable**: quantization changes 0.53 of 8 selected
experts per token, yet replaying exactly those routes at full precision reproduces only 2.7% of the
quality loss. A 3+1 content MoE would spend real parameters and real bandwidth to buy almost
nothing. But three *objectives* are not substitutable. Cost, correctness, and fit are genuinely
different axes, and they conflict — which is the entire reason a consensus mechanism exists.

## 2. What each mind actually is

| Mind | What it knows | Private state | Supervision signal | Where the signal comes from |
|---|---|---|---|---|
| **Hardware-centric** (τ) | The instance: thermal headroom, bandwidth, queue depth, kernel latency, which precision/shape combination actually pays off *here* | Cost model over execution strategies | Measured cost, latency, energy per token per route | **The machine measures itself.** Free, continuous, no labels |
| **Application-centric** (H) | The purpose: goal, success criteria, what "done" means for this loop | Objective embedding + success model | Loop outcome | Declared-and-checked predictions; `Outcome.measure ∈ {sealed_prediction, owner_keep, owner_undo, critic}` |
| **User-centric** (γ) | The audience: agent or human, consumption pattern, register, what they do with the output | Audience model | Consumption behaviour | Used as-is / edited / re-asked / ignored |

**This is the finding that unlocks the project.** All three supervision signals exist at runtime
without human labelling. The static corpus is tiny — ~70,000 interaction records and 61,168 tiles —
but the *stream* is not. The system does not need a big training set; it needs instrumentation that
turns its own operation into supervision. That is how a model grows knowledge of the instance it
inhabits, and it is why "the ideal system does not exist yet" is a solvable problem rather than a
data problem.

### 2.1 The three minds are three forecasters

The paper corpus supplies something the code corpus never did: a **decision-theoretic definition of
good**. `system-three-process/research/mcode-pack.md` (System Three: Principal / Certifier /
Executor) defines *predictive attestation* — a quantified forecast issued **before** an engagement,
carrying point values and stated spreads for scope, cost and duration, the forecaster's internal
distribution, a reference to a pre-registered specification, and an undertaking that the issuing
party's standing will be updated by the realised-against-forecast comparison at completion.

Its central metric is the **calibration deficit** under a strictly proper scoring rule:

```
d_j  = E[S(F_j, X_j)] - min_F E[S(F, X)]        S = Brier or Murphy
standing = monotone function of  mean(d_1..d_n)
```

with the consequence stated plainly: *"the load-bearing quantity of the trust chain is not the
Executor's conformance alone but the joint quantity of conformance and calibration, and the
calibration component is the one that scales with the size of the Principal's exposure."*

This unifies the three supervision signals. Each mind issues a forecast before acting, and is scored
on it afterwards:

| Mind | Forecasts | Scored against |
|---|---|---|
| Hardware-centric | cost, latency, energy for this route on this instance | measured cost |
| Application-centric | whether the loop's outcome will meet the success criterion | the outcome |
| User-centric | how the output will be consumed | consumption behaviour |

**This is the training signal, and it is principled.** A strictly proper scoring rule cannot be
gamed by misreporting confidence, which is exactly the failure mode the estate documented in
`d1-omni-600M` — mean confidence 0.973 at 0.415 accuracy, with 72% of errors in the top confidence
band. Calibration is the thing to train, not confidence.

System Three also supplies a *timing* requirement that most designs miss: the forecast must be
burned down **continuously**, with the delta surfaced *while correction is still cheap* — *"the only
resource that cannot be re-purchased is schedule time, and so delay is interest paid in time."*

### 2.2 Private state is already written in weight form

`docs/research/spreadsheet/WEIGHT_SYSTEM_SPECS.md` states the rule verbatim — *"The intelligence is
in the WEIGHTS, not in the cells themselves"*:

```
Δw = η · sourceActivity · targetActivity · correlation     (η = 0.1 default)
w(t) = w(0) · e^(−λt)                                      (λ = 0.001 default)
triggers: value change | formula execution | user reward | time decay | propagation
transitive reinforcement: A→B, B→C ⇒ reinforce A→C by ab·bc·factor
```

That is a Hebbian graph with exponential decay — **already a weight, already a learning rule, and the
only mechanism in the whole corpus written in weight form.** It is the natural substrate for each
mind's private state: a small graph whose edges strengthen when a route succeeds and decay when it
does not, with decay giving the forgetting that a long deployment needs.

The self-knowledge loop lives next to it, in `PATTERN_INDUCTION_SPECS.md` — *"Memory is Structural,
Not Representational"*: store input/output behavioural fingerprints, the connections between them,
statistical reliability, and applicability constraints. Gates are explicit: `minExamples 5`,
`similarityThreshold 0.85`, `confidenceThreshold 0.7`. The loop is
**observe → induce pattern → crystallise into a specialist → route → record outcome → re-weight**,
and it is the concrete mechanism behind "grows knowledge of its own instance."

### 2.3 The hardware mind needs no global clock

`white-papers/07-Origin-Centric-Data-Systems.md` (OCDS) is a real formalism with definitions,
theorems and a Lyapunov argument — and its core is small and portable:

```
S = (O, D, T, Φ)          origins, relative data, local time manifold, evolution operator
R_{i→j} = T_{i→j} · R_j    nodes relate through transformations, not absolute positions
Δ_i = (dD/dt, dT/dt, dΦ/dt)  rate-based update: track rates, not just states
g_i(t1,t2) = |t1−t2| + λ_i · clock_drift_i    local time, no global clock required

CYCLE CONSTRAINT:   T_{i→j} ∘ T_{j→k} ∘ T_{k→i} = I
```

That cycle constraint is precisely the holonomy condition this project keeps reaching for, already
formalized. And the rate-based state is exactly what thermal throttling and queue buildup look like
from inside a model. Relative frames mean the hardware mind can reason about its instance without a
global coordinate system — which is the right shape for something that must run on a Thor, a cloud
node, and an edge device with no shared clock.

**Honest defects, carried forward:** Φ's signature is inconsistent between definition D3 and the
proof of T3 (the proof uses a two-argument application of a one-argument map); T1's O(log n) rests on
an unstated "well-connected network" hypothesis; and the 10,000-node benchmark is reported under a
stated 100-node AWS cluster. The algebraic core survives all three; the distributed-systems claims
do not.

### 2.4 The corpus already specifies the ladder and the cost model

The hardware mind's objective is written down already. `docs/research/smp-paper/TILE_COMPILATION_RESEARCH.md`
gives a linear cost model over three terms with an online profile update:

```
Cost(Tile) = α·ComputeOps + β·MemoryBytes + γ·ModelInferenceCost
update_profile(...)      // online, fitted from measured runs
```

The design does not need to invent the hardware mind's supervision signal. It needs to instrument the
instance and fit the coefficients *per instance* — which is exactly what "grows knowledge of the
hardware it resides on" means in practice.

The corpus also supplies the routing ladder the three minds sit on. `CELL_ONTOLOGY.md` defines four
logic levels — `L0_LOGIC` pure computation, `L1_PATTERN` cached pattern match, `L2_AGENT` distilled
agent, `L3_LLM` full model — and `SMP_WHITE_PAPER.md` §6.2 attaches confidence thresholds to escalation
between them. And `DISCRETIZATION_ENGINE_SPECS.md` supplies the promotion rule the application mind
needs: a four-axis score (`reusability`, `generalizability`, `independence`, `value`) deciding whether a
reasoning step has earned the right to become a reusable cell rather than one-off context. That is the
real deconstruction mechanism — not the paper's rhetorical "tokenize / embed / attend / reason /
generate".

### 2.5 What survives compilation, and what does not

The scout's central judgement is worth stating plainly, because it contradicts the obvious reading of
the corpus: **the tile algebra is bookkeeping a compiler already does.** Type composition, confidence
multiplication, zone gating — valuable as a specification language and a verification harness, but not
where the intelligence lives, and not novel relative to standard typed composition and
product-of-experts work.

The mechanism most worth compiling is instead the loop already described in §2.2 — **observe → induce
pattern → crystallise into a specialist → route → record outcome → re-weight**, gated by confidence with
teacher escalation. It is the only mechanism in the corpus that is self-referential by construction,
and it is the only one that has the three things a neural mechanism needs and the algebra lacks: a data
format (`TraceData` → `TrainingExample{input, output, metadata}`), a criterion (confidence, success
rate, three-zone escalation), and a gradient path.

What must stay external gains its reasons from the corpus rather than from taste: type checking and
Hoare-triple verification (a proof obligation over schemas), zone gating and human escalation (control
flow plus I/O), constraint strengthening (set-intersection semantics that a learned approximation
loses), cryptographic provenance and content addressing, CRDT merges and clocks, static analysis,
sandboxing, compiler passes, the L4 long-term store, and the calibration ledger — a weight cannot hold
an append-only record of realised-versus-forecast, only be informed by it.

### 2.6 The corpus has never run its own pipeline

This is the most important correction the papers make to the plan, and it changes what this project
should claim.

The estate describes a distillation pipeline in four fidelity levels, and **every training body in it
is a stub**. `trainModel` returns `{checkpointPath: '/path/to/checkpoint'}` with the comment "Would use
actual fine-tuning API"; Level 4 records `finalLoss: 0` — a placeholder — beside `accuracy: 0.95`,
hard-coded. **No loss function is specified anywhere in the distillation spec.** The paper claims
knowledge distillation — soft probabilities, dark knowledge — but the pipeline only ever sees text, so
what is actually specified is supervised fine-tuning on transcripts. There is no logit path, no
temperature, and no KL term anywhere in the corpus.

Three further defects carried forward:

- **Two conflicting confidence gates.** The tile algebra's three-zone model (GREEN ≥ 0.90,
  YELLOW 0.75–0.90, RED < 0.75) and the SMP escalation bands (HIGH ≥ 0.9, MEDIUM 0.7–0.9, LOW < 0.7)
  disagree on the 0.70–0.75 interval. One gate has to be chosen; the corpus does not choose.
- **The tile compiler's 10–100× claims** are a cost model with no measurements behind them.
- **CRDT Theorem 7.1** (entropy-ordered merge scheduling) is **overstated**: the proof's own difference
  term is non-positive only when execution times are comparable — a hypothesis the theorem statement
  omits — and the paper's Lemma 7.3 implies the correct rule is a ratio (`H/t`-like), not an ordering by
  `H`.

The honest reading of the whole papers repository: **a well-specified architecture with a real
algebraic substrate, an under-specified learning substrate, and no end-to-end validation.** That makes
the learning substrate — the loss, the gradient path, the three objectives — the actual research
contribution available here, not the algebra.

### 2.7 The private-state question is already pre-registered — and unrun

The estate has already designed the experiment §4 asks for, at a far higher standard than a fresh
ablation would reach. Two pre-registrations in `constraint-native-papers` test exactly the question
*does carried state matter beyond the shared substrate?*

**H-BATHTUB vs H-MEMORY** (`PREREGISTRATION-BATHTUB.md`). A token-budget governor keeps `γ + H = C`
and refuses a request when `(γ + ĉᵢ)/C > θ`. H-BATHTUB claims **sufficiency** — the stock state
`(θ, γ, H, Γ)` is all that matters, so any two histories reaching the same stock behave identically.
H-MEMORY claims **existence** — something beyond the stock matters. The kill rules are deliberately
asymmetric: H-MEMORY dies only by demonstrated equivalence on every substrate, while H-BATHTUB dies
by a replicated effect of practical size (≥10 pp, permutation p < 0.01, on ≥2 of 3 substrates). The
effect it interrogates is 40–85 pp of refusal hysteresis, measured on Thor, ProArt and Orin.

**C3 — path-dependence as identity** (`PREREGISTRATION-C3.md`). Two boards brought to **bit-identical
final weights** by different trajectories behave measurably differently, and the difference is
predicted in sign and rough magnitude by the ledger difference alone:
`Δ̂_U = κ_u·Δu + κ_ρ·Δρ − κ_λ·Δλ`, with constants fitted by non-negative least squares on 12
calibration pairs and then frozen. Two of its kill conditions name precisely the failure modes that
matter here — **K3**, behaviour differs with identical weights *and* identical wiped ledgers, so
identity lives outside the ledger; and **K4**, behaviour follows the board rather than the ledger. A
swap control restores the partner's ledger image onto each board, weights are compared by SHA-256 at
tolerance zero because "lattice arithmetic is exact, so any tolerance would let a weight difference
explain a behavioural difference", and the scorer is blind, seeing boards only as random hex.

**Neither has been run.** There is no `RB1/` directory, no freeze log, no `score.py`, no E4 data, and
C3's parent proposal says outright: *"Status: PROPOSAL. No results are claimed in this document."*
Until a verdict other than UNDECIDED exists, the pre-registration **forbids** the programme from
claiming that the operating point is "a property of the trajectory, not of θ alone", that the system
"has memory", or that the three substrates are independent replications.

One measured result from the same programme bears directly on whether three private states can
survive. Paper 12's Q4 mesh experiment was **killed as stated** — mesh hysteresis peaked at 9.5 pp
against a 25 pp per-node ceiling — and returned the useful positive finding that hysteresis is "a
small per-node effect that washes out under aggregation", and that path dependence "appears to scale
with the *richness of the carried state*" (ledger 40–85 pp versus threshold ~10–25 pp). Rich private
state is what makes path dependence visible; aggregation is what erases it. That is evidence for
giving each mind a substantive private state, and a warning against letting the three collapse into
one shared readout.

### 2.8 What makes three minds commensurable: budget, law, floor, and the refusal stream

`constraint-native-papers` frames every component with three declarations: a **budget** that is spent
or conserved, a **law** relating its parts (canonical shape `γ + H = C` — "the audit is arithmetic,
not judgement"), and a **floor** that may not be crossed. Enforcement is either *penalty-style*
(crossing is possible and priced) or *construction-style* (crossing is unreachable, because the
feasible set is inside the construction rather than inside a penalty term). The characteristic
observable of construction-style is the **refusal stream** — explicit, logged, attributable rejections
at the boundary, counted as a first-class metric.

The mapping onto the triad is close to exact. The hardware mind decides which route is *admissible*
given the instance's budget, law and floor. The application mind decides *which budget is the right
one*. The audience mind decides what the refusal stream is allowed to say outward.

**Refusal counting is the one quantity that makes all three commensurable** — simultaneously
hardware-level (tokens, watts, milliseconds), application-level (which constraint bound) and
user-level (what was declined and why). With the programme's own correction attached: raw refusal
counts are biased by the verifier's false-accept rate and must be corrected (`R̂ = Σ_c R_c/(1−φ_c)`)
before being used as evidence.

### 2.9 The band law gives three verdicts, and the third is the one designs get wrong

`quilt-whitepapers/WP-12` states a decision function with an explicit null case:

```
decide(x, R) = (x inside R) ? REST : ESCALATE          R = null  →  OPEN
```

REST spends zero thought-ops; ESCALATE opens the expensive path; **OPEN means there are no priors yet,
so neither rest nor escalate — observe.** This is the one quilt paper with a proof, and the proof is
checkable: 10/10 and 7/7 receipted decisions reproduced against real ledgers, byte-matched band
bounds, a 200-case property test, a sha256-pinned vendored module whose drift fails CI, and CI-pinned
control rungs. Two details are worth taking verbatim — the boundary convention is **declared by the
region** (`hiInclusive`) rather than hardcoded in the comparator, and the null case is named rather
than left as a bug.

For a model that must grow knowledge of a new instance or a new audience, OPEN is the state that
matters most and the one a two-state deadband gets wrong: the temptation is to rest on the cheap path
when priors about *this* user are empty. The rule that follows is simple — **never take the cheap
path on a state you have no priors for; spend to acquire priors, then freeze.**

Two companion results constrain any self-improving loop. WP-03's deadband is *calibrated from the
observed variance of the nights it learned from* and recalibrated on breach, and breaches are
**sticky**: after a breach the envelope has changed, so the system must not silently return to the
cheap path. And WP-08's preserved honest failure is the most transferable warning in the corpus —
**unbounded re-compilation is anti-RSI.** A purpose-loop that rethought everything every iteration
got *worse* (679→655→693 prompt characters) until the deadband law was applied to its own compiler
(679→653→646). The compiler is subject to the same law as the thing it compiles.

### 2.10 Exactness where it buys agreement, and nowhere else

The corpus contains **two incompatible accounts of what drift is**, and choosing the wrong one wastes
the design. `papers/` says drift is representation error and must be eliminated by discreteness
(`ℤⁿ × ℚᵐ`, Pell convergents, "no float enters the picture"). `plato-papers/series/` says drift is
negligible and what actually matters is **agreement between machines** — *"Drift is seldom the reason
to want exactness. Agreement between machines is."* The series is the harder, better work and comes
from the same author; it deflates the geometry the earlier paper sells, reporting that an
icosahedral/Eisenstein lattice gives **no** advantage for weight matrices ("weights have no
neighbours") and that E8 storage gains no accuracy (96.2% vs 96.6%).

So the rule here: **exactness belongs in addresses, canonical forms and decision boundaries — not in
weights.** The series supplies the theorems that make it work: an address depending only on the
direction, so every conforming program agrees (paper 2, Theorem 2); the sign of `a + bφ` decidable by
integer comparison alone (paper 2, Lemma 1); worst-case turn error `≤ √5·s` against a universal lower
bound no code can beat, with the 1.156× gap decomposed into four named factors (paper 1); a unique
balanced rescaling of a network with cross-ratio invariance (paper 3). The float-disagreement table
is the empirical payload: 0.01% disagreement at 12 cuts, rising to **46% at 24 cuts**.

And these measured facts from `papers/09-exact-training` constrain the Thor plan:

- An int64 fixed-point lattice trainer is **bit-identical across five devices and two ISAs** — Thor,
  Oracle, an x86 VM, ProArt and Orin Nano all produce checksum `c5f49c25a695a2e6`, with 63,376,892
  refusals and 44,182,397 applied updates identical everywhere. The fp32 arm is not bit-identical.
- The precision budget is a law, not a slogan: `v` needs **~16 more fractional bits than the weights
  and gradients it serves**. Held in Q24 it underflows to zero counts, `sqrt(v) = 0`, and loss goes
  4.21 → 26.98 in one step; moved to Q40 it trains.
- Lattice training has a **representability floor**, not divergence: it tracks fp32 within 2–5% to
  step 1000, then plateaus at 2.61e-5 against fp32's 1.32e-7 (197×). 58.9% of coordinate updates were
  refused over the run, and the refusal rate rises as training converges.
- **Exact rationals are dead as a training substrate before step 1.** Denominator digits grow
  multiplicatively per layer — 8 at the embedding, 4,219 at attention probabilities, 9,164 at the
  logits — and one backward pass did not finish in 270 s. Exact rationals remain the *verification*
  substrate, which is the right job for them.
- **The GPU port is a measured NO-GO.** `int64` matmul is not implemented in torch CUDA, and
  `float64 sqrt` is not bit-exact between CPU and CUDA builds. A port would have to change the
  surrogate, which changes the checksum — it cannot reproduce the reference. Exact-integer training
  on the Thor is CPU-feasible today and GPU-infeasible without a custom multi-limb kernel.

That last point is the sharpest constraint the papers place on this project, and it sharpens §8:
6-bit exact integer codes remain right for the **emitted** trust algebra, where they are checked
rather than trained, while the trunk's NVFP4 weights stay floating-point. The corpus has now
measured, rather than assumed, where exact arithmetic pays and where it does not.

### 2.11 The triad is not in the corpus; only the mechanisms are

The most useful negative result of the sweep: **an org-wide search for `hardware-centric` /
`application-centric` / `user-centric` returns exactly one file, and it is not in the papers.** That
single hit uses "user-centric" to mean something else entirely — a directive about backends. And
`UNIFIED-TRIPARTITE-SIMULATION.md` uses "tripartite" for three *room agents* (Ground Truth / Physicist,
Engineer, Diplomat), which is not the triad either. The three-minds framing is ours. The corpus has to
be mined for mechanisms per role.

That mining changes one mapping. System Three's parties — desiring party / certifier / executing party
— map cleanly onto **user** and **application**, and badly onto hardware: the certifier is a standards
body holding a standing specification, not the instance the mind resides on. The hardware leg's real
mechanisms are elsewhere:

- **Predict → confirm → recalibrate.** The folding-order crate "builds temporal models of hardware
  behavior. It knows, *before an operation runs*, what the expected timing should be"; a room files
  "Expected: 4.3ms ± 0.08ms at 52°C, RTX 4050"; on mismatch the prediction is superseded and the
  profile recalibrated after three consecutive mismatches. The consequence is that "the live
  measurement is no longer discovery — it's confirmation", and PLATO writes drop ~95% because only
  surprises generate tiles.
- **Empirically learned dispatch thresholds** (`seed-arch.md`): a `Dispatcher` over
  `Backend { CpuScalar, CpuSimd, Gpu(wgpu), Wasm, Embedded }` whose rule is "Below this, use CPU.
  Above, use GPU."
- **A Hodge decomposition of drift** (`paper_40.md` §6): `ω = dα + δβ + γ` splits a substrate's
  behavioural difference into *resolvable* drift — precision, timing and resource usage that do not
  change semantic content — and *unresolvable* drift — output types, the set of handled inputs, the
  semantic contract. That is the formal statement of when a learned route has stopped being valid,
  and it is the hardware mind's failure detector.

The user leg has the corpus's **only measured user-side result**: 50 trials × 5 agents, *"Timing-aware
agents beat blind agents 50 out of 50 times"*, median advantage 2.46×, with the sharpest datum being
that "a mediocre agent (quality 0.48) with timing awareness beat a high-quality agent (0.83) without
it". For a mind whose job is custom-fitting output to a consumer, that says timing is not a detail —
it can outweigh quality.

The delivery machinery is real and verified: `quilt-engine` @ `b36d67c`, 28 tests green — a
`TransmissionEnvelope` and `JevPair` with a SPEC v1.1 deadband, sovereign log and ledger state, and a
two-process demo. Its anatomy is the corpus's concrete answer to custom-fit output without a shared
store: two active items (a log of dated readings, a ledger of crossings), no third item, shared
reality minted only by agreement, disagreements kept verbatim and unaveraged, the receiver judging
comparatively rather than absolutely, and a three-outcome steering deadband (Hold / HoldWatch / Act).

### 2.12 Four conservation laws share one symbol, and none of them is a law

The design inherited "the conservation law" from the estate. There is no such single thing. There are
four different objects sharing the letter γ:

| | γ means | form | status |
|---|---|---|---|
| Paper 01 | mean certainty `c̄` | `γ+η = 1−c̄(1−c̄) ∈ [0.75,1]` | conjecture; the deviation carries meaning; derivation rests on code that is not findable |
| PLATO | normalised algebraic connectivity | `γ+H = 1.283 − 0.159 ln V`, R²=0.9602 | empirical fit on random coupling matrices |
| Quilt / seed | coordination cost over committed compute | `γ+η ≤ C`, C = log₂(3) ≈ 1.585 bits | CI-enforced by a real `conservation-action` |
| seed4 | Fisher–Rao kinetic energy | `γ+η ≤ log₂(3)` on the simplex | field-theoretic derivation with a definitional bound |

The corpus's own critics are blunter than any outside reading. `PAPER-REVIEWS.md` on the PLATO law:
*"an empirical fit, not a derived theorem … Rename 'conservation law' to 'scaling relation'."*
`TERNARY-DESIGN-PATTERN.md` on the ternary family: *"The identity γ + η = C holds by definition. It is
an accounting discipline … Nobody calls double-entry bookkeeping a 'conservation law' or a 'theorem.'"*

**One finding here is not in the corpus, and it matters most.** In `seed4.md` the bound `C = log₂(3)`
is entailed by the model's own choice of output cardinality: `η ≤ log₂(N)` by construction, and the
derivation is explicitly conditioned on "a single qutrit (N = 3)". So C is a property of the alphabet
that was chosen, not a discovered constant — change the vocabulary and the law rescales to `log₂ N`.
For a language model with N ≫ 3 the constraint as stated is vacuous. Any use of "conservation" in this
design must re-derive C from something that is not the output alphabet's entropy ceiling.

The defensible claim is narrow: **a bounded resource budget with a meaningful deviation signal,
enforced by an implementation** — not a law of nature.

### 2.13 Frozen weights are δ = 0

`papers/57-anomalous-conservation` inverts Paper 01's deviation. δ = 1 − (γ+η) is not noise but "the
primary signal encoding a system's adaptive capacity", with `E[T_recovery] ∝ 1/δ` and the Adaptation
Theorem's consequence that δ = 0 implies infinite recovery time. It identifies Gumbel-Softmax
temperature annealing as an implicit optimisation of δ — explaining a 5.3× recovery speedup — and
derives an optimal `δ*` with `δ*(0)=0` and `δ*(∞)→1/4`.

**This conflicts directly with the plan to keep expert bodies frozen or LoRA-only**, and it is the
corpus's own argument rather than an outside objection. A compiled model whose weights are frozen sits
at δ = 0: zero adaptive capacity, infinite recovery time. Whatever this project freezes, it must leave
a live, non-crystallised channel with a measurable δ — and the natural candidates are exactly the
private per-mind states of §2.2 and §4. That reframes the private state from "memory the minds keep"
to **the only adaptive capacity the system has**.

## 3. The architecture that follows

```
        one trunk: LFM3 tri-hybrid (13 conv k=7 / 5 SWA-256 / 6 global GQA)
                              |
        +---------------------+---------------------+
        |                     |                     |
   [state tau]          [state H]            [state gamma]     <- private, per-mind
   cost model           purpose model        audience model        recurrent state
        |                     |                     |
   [tau head]            [H head]             [gamma head]      <- objectives, not content
   execution policy     correctness/goal     presentation form
        |                     |                     |
        +----------+----------+----------+----------+
                   |
            [arbitrator]  fixed priority, auditable, NOT learned
                   |
              output + execution decision
                   |
   ======== EXTERNAL: veto | exact closure | witness chain | tile store | fuel ledger ========
```

The three minds no longer compete to produce an answer. They compete to decide **how much to spend,
what counts as correct, and what form the answer takes** — and the trunk is shared.

## 4. The falsifiable criterion

If all three minds' knowledge lives in the shared trunk, they are an illusion: three heads reading
one representation, and the "minds" are a naming convention.

So each mind gets **private recurrent state that the others cannot read**. The trunk is the only
shared channel. The test is sharp and cheap:

> Does each mind's private state predict something the other two cannot?

If ablating the hardware state degrades only cost efficiency, and ablating the audience state
degrades only presentation fit, the separation is real. If ablating one degrades all three, the
minds have collapsed into one, and the honest move is to say so and simplify.

**This test is already specified, and already pre-registered — see §2.7.** The estate's
`PREREGISTRATION-BATHTUB.md` and `PREREGISTRATION-C3.md` ask the same question with asymmetric kill
rules, blinding, frozen constants, a swap control and a named UNDECIDED verdict, and neither has been
run. The right first move is not to invent a new ablation. It is to run those, or to file a
pre-registration of our own to the same standard before the first number exists.

## 5. What would be genuinely new

A model that carries its own deployment context as first-class state. It knows what machine it is
on, why it is running, and who is reading — and it trades those against each other explicitly,
inside the forward pass.

Today those are three separate systems: a scheduler, a configuration, and a prompt. Each is blind
to the others. Compiled into one pass, the system can make a decision none of them can reach
alone — for example, degrade presentation fidelity to protect correctness when the instance
throttles, without a human having written that rule. That is the capability that does not exist
today, and it is the one worth building toward.

**The papers sharpen what "new" means here.** The estate already owns the algebra — tile composition,
confidence laws, cycle constraints — and already owns the loop, in the weight system and pattern
induction of §2.2. What it does not own is a **loss function**. It specified everything around one and
never specified the thing itself. So the genuinely new contribution is narrower, and far more
defensible, than "compile the harness into weights":

1. **A loss for the whole thing.** Three objectives — measured cost, loop outcome, consumption
   behaviour — scored under strictly proper rules, on one trunk, with the trade made inside the forward
   pass. Nobody has specified that objective. The corpus specified the pipeline, the data format, the
   escalation bands and the verification harness, and left the criterion blank.
2. **Grading a model on its forecasts rather than its answers.** System Three's calibration deficit is
   the only forward-looking accountability mechanism in the corpus, and it has never been attached to a
   model. A model scored on `E[S(F,X)]` *before* it acts is a different artefact from one scored on
   output quality afterwards — and it is the only version of this system that can be trusted with the
   hardware mind's cost claims.
3. **Deployment context as first-class state**, which is the headline above and remains the headline.

The tile algebra stays. It was never the intelligence, and it does not need to be — it is the
specification language and the verification harness for what the weights are *allowed* to do, which is
exactly what the corpus intended it for.

**The engineering corpus changes what "new" can honestly mean.** Across the executed
pre-registrations in `constraint-native-papers` a clear pattern holds: **the measurement claims mostly
survive and the mechanism-generalisation claims mostly die.** Hysteresis survives on three substrates
at 40–85 pp, but substrate-independence of *training* hysteresis was killed on Thor; the
flip-structure instrument was killed on both legs; the loose-versus-tight prompt-spread prediction was
killed *with the direction reversed* (0.75×, loose was the tightest cluster); paper 10's H2 died at
0.571× against a 1.5× kill line; the Dory geometry pilot died at pilot scale; the sparse-attention
snap rule failed both kill criteria (99% of mass needs ~4.6% of pairs, not 0.13%); paper 05's e-BH
claim was refuted. What survives is what was measured. What dies is the story about why.

That pattern sets a stricter standard than the one in §11, and this project has to meet it:

1. **The contribution must be a measurement with a pre-registered kill, not a mechanism with a
   narrative.** The estate's best work is a hypothesis, an asymmetric kill rule, a frozen constant
   set, a locus contrast able to locate the effect somewhere other than the designed place, and a
   verdict vocabulary that includes UNDECIDED. A native model that cannot be scored that way is not
   ready to be claimed.
2. **The verification apparatus is the real asset, and it transfers wholesale.** Pre-registration,
   seal-before-run, fail-closed receipts, honest FAIL as a published result, byte-pinned vendored
   modules with drift-fails-CI, negative controls with flat rungs, refusal counting with a
   false-accept correction. WP-04 says it about itself — *"the valuable part is not the prediction
   quality but the ceremony"* — and that is the correct reading of the whole corpus.
3. **The strongest caution the corpus offers is that it is better at *how to verify* than at *what is
   true*.** WP-12's proof is a proof about decision consistency with a ledger, not about correctness
   of decisions; the series papers prove bounds, not usefulness. Borrow the apparatus; be suspicious
   of the habit of treating a verified mechanism as a valuable one.
4. **One design constraint is now measured rather than argued: any self-improving loop needs a
   deadband on its own compiler** (§2.9). Unbounded re-compilation made the loop worse. Whatever this
   model does to grow knowledge of its instance, its purpose and its audience, the growth mechanism
   itself has to stop when marginal purpose-per-token falls below a floor.

**The fourth scout supplies the strongest evidence yet that the contribution is real: the corpus has
no answer to it.** Nothing in `SuperInstance-papers` proposes three heads or three routing regions
inside one network, or any objective that mixes them. The nearest candidate is an
orthographic-projection pattern in `paper_38.md` §3.1 — "Object = Top ⊕ Front ⊕ Side", three
projections of the same data where "no single view is sufficient, all three are necessary". And
`seed4.md`'s own "What We're Missing" section lists ten absent theories headed by **"We Have No Theory
of Desire"** and **"We Have No Theory of the Observer"** — which are, precisely, the
application-centric and user-centric roles. The triad is ahead of the corpus, not behind it. That is
the honest position to publish from: the estate built the algebra, the ledger, the pre-registrations
and the verification ceremony, and left the three-minds objective unclaimed.

## 6. Real-world situations, and the mechanism for each

| Situation | Mechanism |
|---|---|
| **The instance changes under it** — thermal throttling, a partition resized, a network dropping | Forgetting-factor bandit over execution strategies (`the-rotation`'s `BetaPosterior` with decay). Detect drift, adapt in tens of observations, never retrain. |
| **The purpose changes mid-loop** | Outcome surprise triggers a goal re-read; the application state is re-embedded rather than overwritten. |
| **The audience was misidentified** — assumed an agent, got a human | Detect within 2–3 turns from consumption behaviour; correct *presentation*, never content. |
| **An adversarial user** | Hard architectural constraint: **the audience model can change how things are said, never what is true.** |
| **A long deployment that must not regress** | Canary strings, anytime-valid monitors (`e-process` with the `guarded(eps)` fix), and rollback on the witness chain. |
| **Two minds genuinely conflict** | The arbitrator, below. Never a learned tie-break. |

## 7. Arbitration — the answer to the open question

**The Synthesizer may not override the veto. It may arbitrate among the three objectives, under a
fixed priority that a human can read and change:**

```
veto (hard, external)  >  hardware feasibility (hard constraint)
                       >  application correctness
                       >  user preference
```

User preference is the first thing sacrificed. That ordering is the point: if the audience model
could move content, it would be an attack surface — a user could shape what the system believes by
consuming selectively. If it can only move form, it is a feature. The policy belongs in a document,
not in weights.

The corpus's own tile algebra supplies the formal reason, and it is stronger than an appeal to taste.
Two individually safe tiles can compose into an unsafe one — the **Composition Paradox**: `round to 2dp`
then `×100` turns 3.14159 into 314, while `×100` then `round` gives 314.16, and the paper notes the 0.16
gap "can cause accounting discrepancies". The resolution the corpus proves is **constraint
strengthening**:

```
C(T₁;T₂) ⊆ C(T₁) ∩ C(T₂)      each tile may only RESTRICT the valid input space, never expand it
```

That is the arbitration rule in one line: **no mind may expand what another mind permits.** The
hardware mind may restrict the application mind's options; the audience mind may never widen them.

The confidence laws are proven rather than asserted, and they are the right shape for a three-way
combination. Sequential composition multiplies (`c = c₁ × c₂`); parallel composition averages
(`c = (c₁ + c₂)/2`); the chain bound is `min(cᵢ) ≤ ∏cᵢ ≤ max(cᵢ)` — *"long chains naturally degrade
confidence. This is a FEATURE, not a bug"* — and zone composition is monotonic, so a gate can only hold
or worsen, never recover. A combined decision that falls into RED cannot climb back out by averaging
with a confident mind.

## 8. Precision — the answer to the second open question

6-bit and NVFP4 are not competitors. They are different kinds of thing.

**6 bits is the width of an exact integer codebook** — the 60-way `Way` plus `NONE` — not a
floating-point format. **NVFP4 is a weight format.** So the answer is not "either", it is "both, in
different places":

| Where | Format | Why |
|---|---|---|
| Trunk weights | **NVFP4** (E2M1 + UE4M3/16 + FP32/tensor), shape rule `K ≥ 1280 AND N ≥ 1280` | The only path with NVIDIA-supported `sm_110a` kernels and published rates |
| Trunk activations | FP8 | Best measured quality was FP4 weights with exact activations, not W4A4 |
| Heads, private mind state, router | **FP8 / BF16** | Tiny and sensitivity-critical; MXFP6 has no published Thor rate |
| Emitted codes | **6-bit exact integers** | No float anywhere in the trust algebra; closure verified externally |

And the standing caveat: on this box precision buys memory, not speed.

## 9. What must stay external

Unchanged from v0.1 — veto enforcement, exact cycle closure (`Trail` for long horizons,
`rational-rotations` per block), the `prev_hash` witness chain (hash the array you have; put the
dtype in the digest), PLATO tile storage, and the fuel ledger.

**Added:** the arbitration policy itself. It should be a versioned document a human can amend, not a
weight that training can drift.

## 10. The strongest objection

Three objectives on one shared trunk may not be three minds at all. They may be one mind with three
readouts, and the "private state" may be three slots the trunk learns to ignore because sharing is
cheaper than separating.

The ablation test in §4 is the answer, and it must be run before anything else is built on this
foundation. If the separation is fake, the honest result is a single-mind model with three heads —
which is still useful, and much cheaper to build.

**Second objection, from the evidence:** two of the three supervision signals do not exist yet at
scale. The hardware cost model needs instrumentation nobody has written, and audience consumption
telemetry exists only in `agent-world`'s outcome measures. The first real build may therefore be
**one genuine mind and two placeholders**. Plan for that rather than discovering it.

## 11. Ways of working

The estate has already learned, expensively, most of the process lessons this project needs. They
are worth stating as working rules rather than rediscovering.

**Pre-register every speculative mechanism.** `constraint-native-papers` contains real
pre-registrations with controls and null results — that culture is the most valuable asset in the
whole corpus for this project. The sheaf/holonomy regularizer, the polyrhythmic schedule, and the
private-state separation all get a pre-registered hypothesis, a control condition, and a stated
null result *before* they earn a place in the architecture.

**Measurement discipline, taken from the estate's own failures:**

- Never report a number that was not measured. `onebit-edge` shipped hardcoded benchmark literals.
- Never ship a witness that cannot see. `cellgraph` cast float64 to float32 before hashing and
  went blind to a 9.8e-10 change, then reported "no fault."
- **Partial ⇒ no label.** A fabricated 0.5 reward sat in a training signal for 18,066 plays.
- **Keep every frame.** A teaching-moment filter kept 98.8% of decisive frames and taught nothing
  beyond its own selection.
- **Measure before building a gate.** Hysteresis was a net loss on d1-3B because no decision in 240
  sat within 0.10 of a flip.
- **Say when the hardware does not support the plan.** Precision is not a lever on this box; that
  was measured, not assumed.

**Division of labour.** Breadth is cheap and depth is expensive. Use read-only scouts on
M3.1-Flash for repository and literature sweeps; keep synthesis, architecture, and judgement in one
head. The eight-scout pass over 5,539 repositories worked because each scout had a narrow scope, a
budget, and a required evidence format — and because I verified their load-bearing claims myself
rather than trusting the summaries. Two scout conflicts were caught that way, and both mattered.

**Push often.** The repo is the working record, not the deliverable. Research, design, spikes, and
decisions all land in git as they happen, so a future reader can reconstruct *why*, not just *what*.

**Decision records.** The open questions become short ADRs: the veto policy, the role canon, the
wire format, the arbitration priority, the training location. Each one records the options, the
evidence, and who decided. A project that compiles doctrine into weights should be able to show
where the doctrine came from.

## 12. Build order

Sequenced so that the cheapest experiment falsifies the most expensive assumption.

1. **Instrumentation before architecture.** Emit per-token cost, latency, energy, and route; emit
   consumption behaviour for every output. Without these, two of the three minds have no
   supervision and the whole design is unfalsifiable. This is unglamorous and it is first.
2. **The private-state ablation** (§4) — which the estate has already pre-registered (§2.7). Run
   RB1 or E4, or file an equivalent pre-registration to the same standard, before any architecture is
   built on the answer. If three minds do not separate, stop building three minds.
3. **The Thor spike**: NVFP4 grouped GEMM at `sm_110a`, gates in FP8, decode against the 273 GB/s
   roofline. Confirms the memory budget and the shape rule before any training.
4. **One mind, end to end.** The hardware mind is the best candidate: its supervision is free and
   self-measured, so it can be trained and evaluated without labels or a corpus.
5. **The application mind**, using the outcome measures that already exist.
6. **The audience mind**, last — it is the most valuable and the most dangerous, because it is the
   one an adversary can push on.
7. **Arbitration and the external layer**, wired from the start as deterministic code, never weights.

## 13. What to publish, and how

The estate's canon culture is a genuine strength, with one documented failure mode: a fork whose
name promised work the contents did not keep. The rule that follows from it is simple — **the name
has to be a promise the contents keep.** A repo called `tripartite-lfm` should contain the thing,
not a plan for it.

What is worth publishing from this work, in order of durability:

- The **evidence corpus** — 5,539 repositories triaged, eight research files, every claim carrying a
  file path or a URL. This ages well because it is checkable.
- The **corrections** — fourteen places where the plan and the measurements disagreed. Negative
  results are the most reusable artifact here, and the estate already values them.
- The **three-signal insight**: that a deployed model can supervise itself on cost, outcome, and
  consumption without human labels. That is the idea most likely to matter to whoever finds this
  later.
- The **arbitration ordering** as a design principle: an audience model may change form, never
  content.

## 14. Open items carried forward

- The deepinfra ideation panel is **deferred, not cancelled**. After the top-up the configured key
  still returned `You need positive balance to do inference` for both `ByteDance/Seed-2.0-pro` and
  `tencent/Hy4.1-flash` (both model ids confirmed present in the live model list), so nothing was run
  and no substitute model was used. The prompt is saved at `research/ideation/prompt.md`; re-running
  it needs balance on the account behind that key, not a code change.
- All four paper-corpus scouts are integrated: §2.1–§2.13, §4, §5, §7 and §12. Two follow-ups the
  core scout named remain open — re-derive or drop the conservation framing (§2.12), and resolve the
  conflict between frozen expert bodies and δ = 0 adaptive headroom (§2.13).
- **The paper corpus was over-weighted and the working repos under-weighted.** Four scouts are now
  reading the code that actually matters: `synesis` and its satellites (the harness being compiled —
  until now we had read one file of it), the tripartite lineage and its competing role canons,
  `sunset-ecosystem`, and the code-ingestion work (`open-mind`, `engine-ensign`). Expect §2 to be
  revised against what they find; the paper-derived subsections are the ones most likely to move.
- The veto policy, role canon, and wire-format questions from v0.1 remain open. §7 answers the
  arbitration question; the other three still need a decision.

