# SuperInstance-papers — Core Ideas Extracted

Source: `SuperInstance/SuperInstance-papers` (read-only; nothing created/modified/pushed on GitHub).
Method: `gh api` content fetch of every named document, plus tree listing, plus independent verification of
implementation claims against sibling repos (`gh api repos/...`, code search). All quotes below are verbatim
from the fetched files. Where I could not verify something I say so explicitly.

Priority docs read: `TOPICS.md` (full structure + every section bearing on the triad, conservation, cells,
compiled models), `seed-proto/seed{1,3,4}.md`, `seed-proto/seed-{essay,arch,edu}.md`,
`01`–`05` root papers, `LEDGER.md`, `CHARTER.md`, `ARCHITECTURE.md`, `DOCKSIDE-EXAM.md`,
`ai-writings-papers/paper_38.md`, `paper_40.md`. Additional documents pulled for cross-checking:
`concept-papers/system-three.md`, `concept-papers/the-mural-and-plato.md`, `concept-papers/CODE_IS_THE_LAST_MILE.md`,
`research-papers/fm-papers/COGNITIVE-CONSERVATION-LAW.md`, `research-papers/fm-papers/UNIFIED-TRIPARTITE-SIMULATION.md`,
`research-papers/fm-papers/PAPER-REVIEWS.md`, `TERNARY-DESIGN-PATTERN.md`,
`papers/57-anomalous-conservation/paper.md`, and `SuperInstance/AI-Writings/THE_RIGHT_MOMENT.md`.

---

## 0. The single most important negative finding first

**The triad vocabulary is not in these papers.** A code search across the whole `SuperInstance` org for
`hardware-centric` / `application-centric` / `user-centric` returns exactly one file, and it is *not* in
`SuperInstance-papers`: `SuperInstance/AI-Writings/THE_RIGHT_MOMENT.md`. Its single occurrence is in a
different sense — a design directive about backends, quoted exactly:

> "Be user-centric by being git-agent-centric in your backend technologies instead of code or hardware centric."
> — `THE_RIGHT_MOMENT.md` (line 66, under the heading "Git-Agent-Centric vs Hardware-Centric")

No document in `SuperInstance-papers` contains those three terms. So the triad as *three kinds of mind* is
yours, not the corpus's; the corpus must be mined for the **mechanisms** that could instantiate each role.
(Also note: `research-papers/fm-papers/UNIFIED-TRIPARTITE-SIMULATION.md` uses "tripartite" for something
entirely different — three *room agents*: Ground Truth/Physicist, Engineer, Diplomat. Don't conflate them.)

---

## 1. TOPICS.md — the master index (296 KB, 1036 lines)

**What it is.** A topical index of the whole library, not an argument. Header states the method:

> "Topical view of the SuperInstance-papers library, using the corpus's own vocabulary. Papers cross-list freely:
> a paper may sit under several topics. Each entry links the paper with its date (marked `(git)` or `(inferred)`
> where the date is not stated in the document) and a one-line summary."
> — `TOPICS.md` (lines 1–3)

Twenty-two sections, in this order: Quilt and cells; Ledgers, agreement and attestation; Decision models;
Agents and the fleet; Voice; Games; Maritime and the vessel edge; Memory and forgetting; Constraint theory and
exact arithmetic; **Conservation laws**; Geometry and tilings; Tiles and seeds; Language models; Intelligence
theory; Rendering and ASCII; Learning, play and education; Energy and thermodynamics; Infrastructure and tooling;
Fleet records (status, audits, verification); Research process and method; Translation and localisation; plus
four ad-hoc sections (Holodeck, Retrocomputing, Room acoustics, Room mapping).

**How to read it for this project.** Each entry is a one-line gloss, so the file is a *map*, not a source. The
three sections that bear directly on Tripartite-LFM are "Quilt and cells" (lines 5–68), "Conservation laws"
(lines 504–546) and "Tiles and seeds" (lines 602–649); "Memory and forgetting" (403–445) matters because
forgetting is what a compiled model must decide about. Two glosses are load-bearing as pointers:

- "the gamma+eta=budget conservation law is DoubleEntry" — `white-papers/29-Spreadsheet-as-Cell.md`
  (i.e. the corpus itself identifies the conservation law with a *primitive*, not with a theorem)
- "gamma+eta<=C alignment (C=log2(3))" — `seed3.md`, restated as a developer-guide alignment mechanism

**Implementation status as recorded by TOPICS.md.** Mixed and mostly "architecture doc": e.g. `tripartite-room`
and `fleet-memory` are listed as "📐 Architecture doc" / "📐 Content-addressable store" in the tripartite
paper's own status table; `quilt-engine` is described in `04-objective-intelligence.md` as "a suite of 28 tests".

---

## 2. The conservation-law family — four *different* laws, one overloaded symbol

This is the most consequential finding for Tripartite-LFM: `γ` means at least three incompatible things across
the corpus, and "the conservation law" is not one thing.

### 2.1 Paper 01 — `01-conservation-law-of-intelligence.md` (Aug 2026)

**Claim (author's words).**

> "We define a conserved quantity $C = \gamma + \eta$ representing the total intelligence budget of a computational
> agent, where $\gamma$ is *crystallized intelligence* (compiled reflexes, cached pathways, learned encodings) and
> $\eta$ is *liquid intelligence* (inferential flexibility, online reasoning capacity)."
> — `01-conservation-law-of-intelligence.md` §Abstract (lines 11–15)

Formally: γ, η ∈ [0,1]; Conjecture 1.1 asserts γ(A,t)+η(A,t) = C_A for all t during steady state, "no external
learning injection".

**Math.** The conservation is *not* exact, and the paper says so:

- Thm 2.1: γ(A,t) = c̄(t) — mean certainty across positions (so crystallized intelligence **is** certainty).
- Thm 2.2: η(A,t) = (1 − c̄)² — the active-layer fraction, from `L(c) = ⌊L_max·(1−c̄)²⌋`.
- Thm 2.3: γ+η = 1 − c̄(1−c̄), hence **1 − 1/4 ≤ γ+η ≤ 1** (AM–GM, max deviation at c̄ = 0.5).
- Remark 2.1: "The deviation from exact conservation is *meaningful*: it quantifies the 'overhead of uncertainty'".
- §2.5: switching to *linear* layer removal `L(c)=L_max(1−c̄)` makes γ+η = 1 **exactly**.
- Thm 3.1 (router): ρ(x) ∈ {0,1,2} from thresholds 0.7/0.3, η(x) = ρ(x)/2.
- Thm 3.2 (fog bound): ρ(x) ≥ ⌈f(x)/(σ√(2 ln(1/θ_C)))⌉ − 1.
- Thm 4.1: chain length bound n ≤ ln θ / ln c₀ (≈5.6 steps at c₀=0.95 for θ=0.75) — sequential cascade is *multiplicative*.
- Thm 4.2: parallel cascade is a convex combination, so it preserves the budget.
- Thm 7.1 (fleet): Σᵢ(γᵢ+ηᵢ) ≤ M, equality only if every agent sits at c̄ ∈ {0,1}.
- §5 Eisenstein: N(z) = a² − ab + b², multiplicative ⇒ exact constraint propagation with no float drift; D₆ invariance.

**Implementation.** Partly real, partly unlocatable. Verified real: `SuperInstance/batten-spline` contains
`src/batten_spline/spline.py` (Nadaraya–Watson with `fog_scale`/`half_life`, age-weight × Gaussian — exactly
Thm 3.1's setting) and `router.py` with `LOCAL threshold 0.7` / `CASCADE threshold 0.3`; `SuperInstance/confidence-cascade`
exists (TypeScript); `SuperInstance/eisenstein` is a real Rust crate whose `src/lib.rs` computes
`(a*a - a*b + b*b)` as the norm. **Not verifiable:** the proofs of Thm 2.1–2.3 rest on `murmur/transforms/permutation.py`
and `rubiks.py` (AdaptiveLayerController, `pathway_strength`, certainty update at "line 281/295/437"). A code search
for `filename:rubiks.py` and for `filename:permutation.py`+`AdaptiveLayerController` across the `SuperInstance` org
returns **zero hits**; `SuperInstance/Murmur` is a Next.js/TypeScript app with no `logtensor` Python tree. So the
conservation law's central derivation points at source that is not publicly findable. That does not make it
false — it makes it unreproducible, which for a compiled model is the same problem.

### 2.2 The PLATO law — `research-papers/fm-papers/COGNITIVE-CONSERVATION-LAW.md` (May 2026)

> "We report an empirical conservation law governing coupling matrices in distributed cognitive networks. For any
> symmetric coupling matrix C of dimension V, the sum of its normalized algebraic connectivity γ and its spectral
> entropy H satisfies γ + H = 1.283 − 0.159 · ln V, R² = 0.9602, across 35,000 Monte Carlo samples spanning
> V ∈ {5, 10, 20, 30, 50, 100, 200}."

Definitions (§1.1): γ = (λ₁ − λ₀)/(λₙ − λ₀) on the graph Laplacian — "γ → 1 indicating a complete graph and γ → 0
indicating fragmentation"; H = normalized spectral entropy of the *coupling matrix's* eigenvalue distribution — "H → 1 when
all eigenvalues are equal (maximally diffuse coupling); H → 0 when a single eigenvalue dominates (hub topology)".
Other findings: Hebbian learning shifts the conserved quantity up ~13% "while preserving the functional form";
the law is read as "a cognitive analogue of Carnot's efficiency bound" with "cognitive heat death" as V→∞; and a
**negative result** on LLM attention proxies (proxy metrics from token co-occurrence "lack the spectral normalization
that makes the law tractable").

### 2.3 The Quilt/seed law — `γ + η ≤ C`, C = log₂(3)

`seed3.md` §3 (lines 52–88) states it as the alignment mechanism:

> "The conservation law `γ + η ≤ C` (where C = log₂(3) ≈ 1.585 bits) is the alignment mechanism. It is not a constraint
> bolted on. It is physics of the sheet." … "Alignment is not a policy the agent negotiates. It is a conservation
> invariant. There is no opcode for violation."

with γ = coordination cost / committed compute, η = entropy produced, and candidate per-component definitions given
as a table (sensorimotor action, language utterance, tool call, memory consolidation, stage transition) — followed by
the author's own caveat: "**These are not final.** They are starting points. Your team should derive the correct γ and η
from the information-theoretic foundations of the conservation law, not inherit my guesses." (§3.1)

This one *is* implemented as CI: `SuperInstance/conservation-action` contains `action.yml` with a composite step
calling `superinstance-mcp`'s `conservation_check` and failing the job when "γ + η > C" (defaults γ=0.5, η=0.5).

### 2.4 The field theory — `seed4.md` "The Bedrock Math: A Developmental Field Theory" (lines 1336–1560)

State = probability distribution p(t) on the simplex Δ^{N−1}; metric = Fisher information metric (claimed "the unique
(up to scale) Riemannian metric … invariant under sufficient statistics", with JEV's calibration as the sufficient
statistic); γ(t) = ½ g_ij ṗⁱ ṗʲ (kinetic energy = "instantaneous compute rate"), η(t) = H(p(t)) (Shannon entropy of the
decision distribution); constraint γ+η ≤ C = log₂(3); action S[p] = ∫₀ᵀ [½ g ṗ ṗ + H(p)] dt minimised subject to the
constraint; Euler–Lagrange with a Lagrange multiplier λ(t) enforcing it ("when the constraint is inactive … the equation
is the geodesic equation … accelerated by the entropy gradient"); Hamiltonian H(p,π) = ½ g^ij π_i π_j − H(p); and a
quantum generalisation via the **Bures metric**, von Neumann entropy and quantum Fisher information:
(1/2)F_Q(ρ) + S(ρ) ≤ log₂(3).

**Load-bearing caveat, which the corpus itself supplies.** `TERNARY-DESIGN-PATTERN.md` (post-mortem across 1,596 repos)
says of this family of claims:

> "The identity γ + η = C holds by definition. It is an **accounting discipline** … This is analogous to double-entry
> bookkeeping … Nobody calls double-entry bookkeeping a 'conservation law' or a 'theorem.'" … "In the accounting identity
> case, conservation is true by definition. … The gauge theory version would be a theorem. The accounting version is a
> tautology."

And `PAPER-REVIEWS.md` on the PLATO law specifically:

> "The paper calls γ+H = C − α·ln(V) a 'conservation law' — but it's an empirical fit, not a derived theorem. Conservation
> laws in physics are derived from symmetries (Noether's theorem). This is more accurately a 'scaling relation' or
> 'empirical law.'" … "Rename 'conservation law' to 'scaling relation'."

**My own finding, not in the corpus.** In `seed4.md` the bound C = log₂(3) is *entailed* by the model's own choice of
output cardinality: η ≤ log₂(N) by construction, and the derivation is explicitly conditioned on "For a single qutrit
(N = 3)". So C is a property of the alphabet you chose (N=3), not a discovered constant — change the output
vocabulary and the "law" rescales to log₂ N. For a compiled model with N ≫ 3 (a language model's vocabulary), the
constraint as stated is vacuous. Any Tripartite-LFM use of "conservation" must therefore re-derive C from something
that is not the output alphabet's entropy ceiling.

---

## 3. Answers to your five questions

### Q1 — Is there a conservation law, and is it the PLATO law γ+H = 1.283 − 0.159·log(V)?

**Yes, there is a conservation law; no, the PLATO law is not it, and it is not even close to Paper 01's.**

| | Paper 01 (root) | PLATO law (fm-papers) | Quilt/seed law | seed4 field theory |
|---|---|---|---|---|
| γ means | mean certainty c̄ ∈ [0,1] | normalized algebraic connectivity | coordination cost / committed compute | Fisher–Rao kinetic energy |
| second term | η = (1−c̄)² (liquid) | H = spectral entropy of coupling matrix | η = entropy produced | η = H(p) of decision distribution |
| form | γ+η = 1 − c̄(1−c̄) ∈ [0.75,1], approximate | γ+H = 1.283 − 0.159 ln V, R²=0.9602 | γ+η ≤ C, C = log₂(3) ≈ 1.585 | γ+η ≤ log₂(3) on the simplex |
| size term | none | **ln V** | none | none |
| status | conjecture + theorems over code I could not locate | Monte Carlo fit on random coupling matrices | CI-enforced invariant (real `conservation-action`) | derivation with a definitional bound |
| objection in corpus | deviation δ is the "overhead of uncertainty"; paper 57 *reverses* this and treats δ as adaptive headroom | "an empirical fit, not a derived theorem… rename to scaling relation" | "accounting identity… a tautology" | bound follows from choosing N=3 |

So the honest answer to "is it the same law": **no, and the two are not even measuring the same kind of thing.**
Paper 01's law is about *one agent's internal budget* (crystallized vs liquid capacity) and is bounded, with the
deviation carrying meaning. The PLATO law is about *the spectral shape of a coupling network* and scales
logarithmically with fleet size. They share the symbol γ and the word "conservation" and nothing else. Any design
that treats them as one law will be wrong.

Two further points for Tripartite-LFM:

1. **Paper 57 inverts Paper 01's deviation.** `papers/57-anomalous-conservation/paper.md` (Aug 2026) argues δ = 1 − (γ+η)
   is "not noise but the **primary signal** encoding a system's adaptive capacity", with the Adaptation Theorem
   E[T_recovery] ∝ 1/δ and "δ = 0 implies infinite recovery time"; it identifies Gumbel-Softmax temperature annealing
   as an implicit optimisation of δ (explaining a 5.3× recovery speedup) and derives an optimal δ* with
   δ*(0)=0, δ*(∞)→1/4. This matters enormously for a *compiled* model: a model whose weights are frozen has
   δ→0, which in this framework means **zero adaptive capacity**. That is a first-class design constraint, and it
   is the corpus's own argument for why a compiled Tripartite-LFM needs a live, non-crystallized channel.
2. **"Conservation" here means budget, not physics.** The corpus's own best critic says so (§2.4 above). The
   defensible claim is: *a bounded resource budget with a meaningful deviation signal, enforced by an
   implementation*, not *a law of nature*.

### Q2 — What is "system three", and does it map onto the triad?

There are **two** documents called "system three", and only one of them has the triad-shaped content.

**(a) `05-system-three.md` — "System Three: External Processing, Attestation Chains and the Forecast as Predictive
Attestation"** (working paper, 27 Oct 2026, "Drafted by the Claude Code seat"). Formal structure:

- **Definition 1–5 (layers).** A layer is characterised jointly by *locus* (internal/external), *latency* and *function*.
  System 1 = internal, compiled procedures, sub-second, "any verbal justification follows it". System 2 = internal,
  serial, working-memory limited, *adjudicates* System 1 and 3 outputs, re-frames, compiles. System 3 = external layer
  producing finished outputs, with the **mediation condition**: outputs "affect action only through adjudication and
  compilation". Definition 8 splits System 3 into **3a fixed-function resource** (a calculator: fixed I/O contract, "can be
  a step of a compiled procedure and cannot alter its task") and **3b delegated reflective resource** (an LLM agent:
  accepts tasks as objectives, appraises its own work, "may compose fixed-function resources in combinations the
  delegating agent did not specify").
- **Definition 9 (parties).** Desiring party / certifier / executing party / relying parties. And the explicit mapping:

  > "In agentic software, the user, the platform operator and the agentic application are respectively the desiring
  > party, the certifier and the executing party."
  > — `05-system-three.md` §4.1 (Definition 9)

- **Definition 11 + Proposition 11 (desireless execution).** An executing party is *desireless* if its objective depends
  on the outcome "only through conformance to the engagement and standing specifications"; "Unless conformance is fully
  observable, reliance by parties who cannot inspect an executing party requires desireless execution."
- **Definition 16–17 + Proposition 12–14 (predictive attestation).** Before execution, the executing party attests what
  the receipt will show: "point values and intervals at stated probabilities for scope, cost and duration", the predictive
  distribution summarising them, a reference to the specification, and "an undertaking, entered with the certifier, that
  the calibration record will be updated by the score of (ii) against the realisation. By (iv) the issuer pledges its
  certified standing as security for the forecast". Calibration is a strictly proper scoring rule over engagements.
  Prop 13: "Estimation accuracy is therefore the quantity on which every exposure in the chain jointly depends."
  Prop 14: calibration standing is *renewable* — degraded standing can be restored by later calibrated forecasts.
- **Definition 18–20 + Prop 16–18 (continuous conformance).** Obligations denominated against the forecast form a
  "discharge schedule" with due times τᵢ; lateness Lᵢ = max(0, tᵢ − τᵢ); delay cost C = Σ wᵢLᵢ; the "zero-slack set" is the
  longest path of the dependency network. A burn-down "must be *continuous* … *timely* … and *baseline-fixed*". Prop 18:
  conformance requires **two** tests — terminal verification against the specification *and* a continuous burn-down
  against the forecast, because "recovery is infeasible once r < v/κ, so at completion (r = 0) only compensation remains".
- Honest limits (§6): "Propositions 3, 9 and 18 have elementary derivations; the rest are scoped arguments, none
  tested. Calibration differences are established only for human forecasters … and no records for software executing
  parties are presented."

**(b) `concept-papers/system-three.md` — "System Three: Intelligence Outside the Head"** (undated). The looser essay that
carries the trust architecture and the distillation doctrine: S1 "the trained scripts: fast, compiled, running below
deliberation", S2 "the reflector in the head", S3 "everything intelligent that sits *outside* the head". Its key claims:
"The intelligence is a property of the circuit, not of any component in it — including the skull"; the household
analogy (homeowner holds the desire; building department holds the code as a standing specification; contractor holds
execution and is "certified by the department, trusted by the bank *because* of that certification"); "**Ignorance is
load-bearing**"; "the contractor has no desired house in mind" (desireless execution in prose); and "the contractor's
single most important product is not the building — it is the **estimate**". Four named failure modes: System 3
colonising the reaction loop; the skipped reflector; "the swamp" (external memory without structure or ledger
discipline — "grows while you sleep until re-reading it costs more than redoing the work"); and dependence asymmetry
("hand steering with no electricity at the bottom — the deepest layer must be able to run, reduced but real, with
System 3 entirely dark").

**(c) A third, unrelated "three"**: `04-objective-intelligence.md` §1's "Three layers of the real" — nature's state
(traces), perspectival phenomena (rainbows), and the super instance (each self's own simulation). Not the triad, but
it is the corpus's best account of *why* per-perspective minds exist at all.

**Does system three map onto the triad? Partially — and this is where the design work is.** The triad is three *kinds of
mind*, each with its own growth objective; System Three is three *layers of processing* plus three *parties of a trust
relation*. Mapping:

- **User-centric ↔ desiring party.** Strong. The desiring party holds the objective and commits exposure; the corpus's
  sharpest user-side mechanism is not the triad at all but "custom-fit output" via the *log*: `LEDGER.md` line 357 on
  `The Log Is the Product` — "the human operator's questioning curriculum — not the stateless agent — is what improves;
  the documented log is the transferable research product". And `THE_RIGHT_MOMENT.md` gives the only measured
  user-side result I found: 50 trials × 5 agents, "**Timing-aware agents beat blind agents 50 out of 50 times**",
  "The median advantage: 2.46×", and "a mediocre agent (quality 0.48) with timing awareness beat a high-quality agent
  (0.83) without it". That is a real, falsifiable result about *when* to speak to a consumer.
- **Application-centric ↔ executing party.** Strong, and formal. Prop 11 (desireless execution) + Prop 13/14
  (estimation accuracy as the common dependency; renewable calibration standing) are exactly "the code's logic gets
  more effective at doing its job", expressed as *forecast quality that is scored over time*.
- **Hardware-centric ↔ certifier.** Weak and, in 05-system-three, *not what the triad wants*. The certifier is a
  standards body holding a standing specification, not the instance the mind resides on. The hardware role's real
  mechanism in this corpus lives elsewhere: `UNIFIED-TRIPARTITE-SIMULATION.md` (folding-order) — "The folding-order crate
  builds temporal models of hardware behavior. It knows, *before an operation runs*, what the expected timing should be";
  the Ground-Truth agent files "Expected: 4.3ms ± 0.08ms at 52°C, RTX 4050"; on mismatch the prediction is superseded
  and the profile recalibrated ("if consecutive_mismatches > 3: profile.recalibrate()"); and `seed-arch.md`'s Dispatcher
  with "**Empirically learned thresholds.** Below this, use CPU. Above, use GPU."

So: **use System Three for the application and user roles (it is a genuine formalisation of the trust and forecast
relation), and do not use it for the hardware role — there the corpus's mechanism is hardware profiling plus learned
dispatch thresholds, which is a different thing entirely.**

### Q3 — What is the hermit-crab protocol, and does it describe how a mind adapts to the instance it inhabits?

**What it is** (`03-hermit-crab-protocol.md`, Aug 2026). The nesting "agent ⊂ harness ⊂ room ⊂ SuperInstance" formalised:

- **Category CSPersist** (Def 2.1–2.3): objects are triples (S, C, E) — state space, Boolean-valued constraints,
  constraint-preserving encodings; morphisms are constraint-preserving and encoding-equivariant.
- **Shell functor** (Def 2.4): H(S,C,E) = (S×H, C∪C_H, E∪E_H); Thm 2.1 it is an endofunctor.
- **Molting** (Def 3.1): μ(s,h_old) = (s,h_new) — agent state preserved, shell state replaced. Thm 3.1: Id(A) = ⋂c⁻¹(true)
  is invariant; π₁∘μ = id. §3.2–3.3: what survives the molt is the *BattenSpline* (battens persist; `state_dict`/
  `from_state_dict` reconstruct knowledge independent of environment) and the PTT `EncodingLibrary` with its
  `pathway_strength` "muscle memory".
- **Kan extension** (Thm 8.1): HC = Lan_J(F) — "the hermit crab pattern is the *universal* way to extend the agent into
  nested shells. Any other extension factors uniquely through it." Cor 8.1: "there is only one correct way to molt, up
  to isomorphism."
- **Theorem 6.2 "Molting Inevitability"**: as crystallisation increases η→0, "the agent cannot adapt to novel inputs.
  Molting (shell replacement) is the only escape." Heidegger reading: ready-to-hand = high pathway strength;
  present-at-hand = the shell that has become too small.

**Does it describe adaptation to the instance? Partly — it describes *changing* the instance while preserving identity,
but it does not describe *learning the instance*.** Concretely:

- What it supplies: the identity-preserving shell transition; the specific memory that survives it (battens, encodings,
  pathway strengths); the trigger for a molt (η→0 ⇒ must move); a topological vocabulary (Hausdorff, path-connected,
  D₆ automorphism, π₁ = ℤ₆).
- What it does **not** supply: (i) any *objective* over shells — no "which shell is better", no fitness, no comparison
  criterion, so "the only escape" is a constraint, not a strategy; (ii) any mechanism for acquiring knowledge of the new
  shell's affordances — molting as defined *discards* h_old and installs h_new without a learning step; (iii) any
  hardware-specific content at all — the shells are abstract products S×H, so "the instance it resides on" never appears.
  Its own open-problem list (§12) and the paper's §4 base-60 navigational section remain the substance.

The hardware-role mechanism therefore has to come from other documents (§2.4 above and §5 below): hardware profiling
(folding-order: predict → confirm → recalibrate) and empirically learned dispatch thresholds (seed-arch Dispatcher),
plus the drift decomposition of `paper_40.md` (§6) which separates *resolvable* drift (exact component dα — "changes in
numerical precision, changes in timing, changes in resource usage that do not affect the semantic content") from
*unresolvable* drift (harmonic component γ — "changes in output types, changes in the set of handled inputs, changes in
the semantic contract of the primitive"). That is precisely the "which hardware routes produce what is wanted" question,
expressed as: *has the route changed in a way my mapping cannot absorb?*

### Q4 — What does DOCKSIDE-EXAM criticise, and which criticisms survive?

**First, the premise needs correcting: `DOCKSIDE-EXAM.md` in `SuperInstance-papers` is not a critique at all.**
It is an **unfilled checklist template** — seven sections (Identity, Code Quality, Testing, Fleet Integration,
Documentation, Safety, Operational), every box `- [ ]` unchecked, a scoring rubric ("7/7 = Seaworthy 🟢, 5-6/7 =
Conditional 🟡, <5/7 = Needs Work ⚠️"), and "## Exam Date 2026-04-14". There is no assessment, no verdict, no criticism
in it. The substantive version of the exam lives in a sibling repo: `SuperInstance/Murmur/DOCKSIDE-EXAM.md`, "Coast
Guard Dockside Exam — Fleet Certification Checklist … Every repo in the Cocapn fleet must pass this exam", with
sections on GitHub hygiene, CI/CD, package/registry readiness, etc.

**The criticism that survives is a documentation-integrity one, and it is verifiable.** `CHARTER.md` asserts:

> "## Status
> Score: 85/100 | Lang: TypeScript | Size: 35585MB"

and its Fleet Integration section claims "Dockside Exam ready". But the exam file sitting in the same repository has
**zero checked boxes** and no score line at all. So the certification is self-asserted and the instrument is blank —
the repo declares seaworthiness it has not demonstrated. Two supporting facts I verified directly: `STATE.md` returns
404 (checklist §4 requires "STATE.md tracks current status"), and `ARCHITECTURE.md` self-reports status "Phase 2
Infrastructure | 82 TypeScript Errors" with a "Current Limitations" section naming TypeScript errors, backend
completeness and production readiness. `LEDGER.md` separately records the ledger's own honest dating caveats.

**The document-level criticisms that survive** (these are the ones that actually change how you should read the corpus):

1. **The conservation laws are not theorems** — `PAPER-REVIEWS.md` on PLATO ("an empirical fit, not a derived theorem …
   rename to 'scaling relation'"); `TERNARY-DESIGN-PATTERN.md` on the ternary family ("conservation is true by definition …
   the accounting version is a tautology"; and on isomorphism language: "Every bijection between two three-element sets
   is invertible. This is trivially true and says nothing about the internal structure of the domains"). *Survives
   fully.* Anything you cite as a law must be re-derived or relabelled as an invariant/budget.
2. **`05-system-three.md` §6** — "Argued, not established"; no empirical records for software executing parties;
   desiderata fail "where agents verify same-family agents" (LLM evaluators favour their own outputs). *Survives
   fully* — this is the paper's own admission and it is the load-bearing caveat for the whole trust architecture.
3. **`04-objective-intelligence.md` §8 "Limits and open seams"** — the mirage problem ("By the letter of §2, a mirage is
   objective intelligence performing flawlessly… The paper currently has no error theory"); the vacuity test ("If the lens
   is objectively intelligent, the coined term covers every optical instrument ever ground, and a term that covers
   everything explains nothing"); and the evolution problem (the eye that renders the rainbow "was itself originated by a
   configuration containing no self"). *Survives fully.* The paper declares itself unfinished.
4. **Paper 02's internal inconsistency** (mine, from reading it): §3.3 derives Δ* = √(1 − e^(−H_max)) while Thm 9.1
   states "the exact optimum at Δ* = √(1 − e^(−H_max/2))" — different exponents. The §3.3 proof also visibly
   self-corrects mid-derivation ("Wait — more carefully.") and the first branch produces u = C^(−1/2) ≈ 2.74 > 1, i.e.
   outside the domain, after which the branch is abandoned. The headline "0.4 ≤ Δ ≤ 0.6" is therefore reverse-engineered:
   H_max ∈ [ln(5/4), ln(3/2)] is *assumed* in order to land on the observed band. *Survives* — the band is a fit, not a
   derivation.
5. **Paper 01's Eisenstein density figure** (mine): the text claims "6.8× higher density than Pythagorean triples at the
   same bound (59,841 vs 10,428)". 59,841/10,428 = **5.74×**, not 6.8×; the asymptotic ratio the paper itself derives is
   2/√3 ≈ 1.155 "per unit area"; and the crate's own README reports a different comparison entirely — "274 primitive ones
   versus 158 with c ≤ 1000" (≈1.7×). The experiment section (Exp 3) then predicts "6.8× density advantage" from a
   density argument that does not support it. *Survives*; treat the number as unreliable.
6. **The conservation law's derivation rests on unfindable code** (§2.1 above). *Survives* as a reproducibility
   criticism: the theorems' premises (mean certainty, layer-removal function) point at `murmur`/`rubiks.py` files that
   do not appear anywhere in the org's current code search.

### Q5 — Which ideas are load-bearing for compiling an external harness into weights, and which are metaphor?

**Load-bearing (mechanism-grade: implemented, or falsifiable with a stated test):**

1. **Confidence cascade + three-zone + deadband — the one genuinely implemented substrate.** GREEN ≥0.90 /
   YELLOW 0.75–0.89 / RED <0.75 (from `ARCHITECTURE.md`), sequential cascade = product, parallel = convex
   combination (Thm 4.1/4.2), chain-length bound n ≤ lnθ/ln c₀. Code exists: `SuperInstance/confidence-cascade`
   (TypeScript) and `SuperInstance-papers/src/spreadsheet/tiles/confidence-cascade.ts` (21.5 KB, verified present).
   *Why it matters for compiling:* this is the natural **verifier head** and **escalation policy** of a compiled
   model, and the only part of the corpus with real code behind it. Also see `WP-12 — The Band Law: one comparator,
   three derivations`, which unifies deadband replay / purpose pause / reflex-router escalation into one comparator
   `decide(x, R)` with REST/ESCALATE/OPEN verdicts, "proven byte-exact against two real ledgers".
2. **DoubleEntry ledger as the conservation primitive.** `γ + η ≤ C` enforced in CI by `SuperInstance/conservation-action`
   (real `action.yml`, calls `superinstance-mcp` `conservation_check`, fails the job on violation). *Why it matters:*
   it is the only place where "the budget is not negotiable" is enforced by code rather than argued in prose — exactly
   the property you want for a compiled model's resource allocation.
3. **Substrate-agnostic primitives + learned dispatch thresholds — the hardware role's real mechanism.** Eight primitives
   (`Z_in, Z_out, JEPA, DoubleEntry, Vibe, GC, Murmur, Graph`) with real crate `SuperInstance/quilt-cell`
   (JavaScript, has `CANON.md`); `seed-arch.md`'s `Dispatcher` with `Backend { CpuScalar, CpuSimd, Gpu(wgpu), Wasm,
   Embedded }`, "**Empirically learned thresholds.** Below this, use CPU. Above, use GPU", and a seven-target build
   matrix ("One source, six targets, all bit-identical", Q32 type, "The build system runs the same test suite against
   every target"); `paper_38.md` §4 "The 8 Primitives Survive Translation" with the per-language table (C `read(fd,buf)`,
   Rust `rx.recv()`, Go `ch ←`) and the distinction that "the primitive is the same" while the mechanism and substrate
   differ. *Why it matters:* this is the closest existing answer to "one model, many instances" — but note it is
   **runtime dispatch, not weight compilation**: the same source is re-targeted, not the same weights made
   hardware-aware.
4. **Predictive attestation + calibration record + burn-down** (`05-system-three.md` §4.3–5). The application role as a
   *forecasting executor* whose forecast is scored over time, with obligations denominated against the forecast and
   continuous conformance (two-test rule). *Why it matters:* it is the only formal machinery in the corpus for "the
   first attempt gets better" — Prop 14 (renewable calibration standing) plus Prop 12(d)'s caveat that the issuer partly
   controls the realisation. Empirically untested, but structurally the right shape.
5. **The ledger/agreement anatomy** — `04-objective-intelligence.md` §7's "minimal working anatomy": two active items
   (an active **log** of dated readings, an active **ledger** of crossings booked as SEND/RECEIVE under the identity of
   the governing contract); "The claim of minimality is the absence of a third item. There is no shared store, no common
   book"; shared reality is only what both ledgers agree on, minted by the match, "constituted by that agreement and
   exists nowhere else"; disagreements are kept "verbatim — both accounts, unaveraged"; the receiver never scores
   absolutely, it picks *comparatively*; steering is a three-outcome deadband (Hold / HoldWatch / Act). Reference
   implementation is real and I verified the commit: `SuperInstance/quilt-engine` @ `b36d67c` — "quilt-engine v0:
   TransmissionEnvelope + JevPair with SPEC v1.1 deadband, sovereign log/ledger state, two-process demo (28 tests
   green)". *Why it matters:* this is the corpus's concrete answer to "custom-fit output for the consumer" and to
   multi-agent agreement without a shared store — i.e. the **user-centric leg** and the inter-agent seam.
6. **Prediction-before-execution for hardware behaviour** (`UNIFIED-TRIPARTITE-SIMULATION.md`): predict → confirm →
   remember, "the live measurement is no longer discovery — it's confirmation"; PLATO writes drop "~95%" because only
   surprises generate tiles; profiles self-heal after 3 consecutive mismatches; and prediction doubles as a trust anchor
   ("Two rooms that predict each other's behavior accurately have verified each other's hardware identity — no keys
   exchanged"). *Why it matters:* the hardware role as "know which route is fast/correct *here*" rather than "know the
   hardware's name".
7. **Drift decomposition** (`paper_40.md` §6): Hodge decomposition ω = dα + δβ + γ of a substrate's *behavioral
   difference form*, splitting resolvable / partly resolvable / unresolvable drift; plus the instrument set (Health
   Layer, Compatibility Matrix, Bridge Registry, Cost Meter, β₁ Meter, Watch Protocol) and the 4th Impossibility
   (observation is a chart on the manifold; "The instrument cannot see the whole shape. The instrument cannot see itself
   seeing"). *Why it matters:* it is the formal statement of *when a learned route has stopped being valid* — the
   hardware role's failure detector. Note the paper's own baseline: "18 substrates. 51 bridges. 0 instruments. 0 health
   checks. 0 drift detectors. 0 cost meters."

**Metaphor, or metaphor-in-the-clothing-of-theorem:**

1. **The Kan-extension "universal solution" of the hermit crab (most metaphor-like load-bearing-looking claim).** The
   proof is a "proof sketch" that lists three conditions and asserts they "are exactly the conditions for the left Kan
   extension"; the universal property is close to definitional given the diagram; the π₁ = ℤ₆ claim (Thm 5.4) is
   asserted from the D₆ action without a real computation. "There is only one correct way to molt, up to isomorphism"
   is rhetoric. Use the *engineering* content (identity preserved across shell change; which memory survives) and ignore
   the category theory as proof.
2. **The Egg / Platonic-layer imagery** (`seed4.md` lines 2009+, 2448+): "The platonic solids are not imposed. They
   **emerge** from binary composition. They are the **only** closed shapes that can form from the base case. There are
   exactly five in 3D, and there is a reason: the closure condition admits exactly five solutions." That is a fact about
   *regular convex polyhedra*, asserted as a fact about *binary composition* — the causal step is missing. Likewise
   "H¹(Egg, F) = 0" is written in sheaf language with no sheaf specified. Metaphor with mathematical cosplay.
3. **Heideggerian dressing in Paper 03** — Zuhandenheit/Vorhandenheit maps onto pathway-strength thresholds; the
   philosophy adds no predictive power beyond "high strength = reflex, low strength = search" (Thm 6.1, which is
   essentially the LOCAL/CLOUD routing threshold restated). Keep the threshold, drop Heidegger.
4. **The four "impossibility proofs"** (`paper_38.md` §1) are explicitly not proofs — "Let me explain each one. Not as a
   theorem—there are no theorems here. As a watch explains itself: by showing you its works." Three of the four are
   genuinely useful constraints (budget cannot be created; perfect observation impossible; composition has a tax);
   "Substrate-agnosticism requires all layers" is stated without derivation.
5. **"Objective intelligence" and the rainbow** — philosophically interesting and it *does* carry a real design
   consequence (the two-ledger anatomy, comparative judgement, deadband steering — all implemented in quilt-engine), but
   the headline concept is, by the paper's own §8, not yet decidable between "coherence owned by no one" and "a term
   that covers everything and explains nothing". Treat the label as unsettled; treat the anatomy as real.
6. **The "qutrit bound" as conservation law** — as argued in §2.4, C = log₂(3) is entailed by choosing a 3-state output
   alphabet; it constrains nothing once the vocabulary is larger. It is a *definition wearing the clothes of a bound*.
   This is the one I would most want a fresh derivation of before letting it into a design.
7. **The observer-effect framing** ("the observer is always at a point") is a legitimate intuitive gesture but is doing
   rhetorical work, not derivational work.

---

## 6. Consolidated map: which document supplies which part of Tripartite-LFM

| Tripartite-LFM need | Best source in corpus | Status |
|---|---|---|
| Budget/conservation invariant that survives scrutiny | `seed3.md` §3 + `SuperInstance/conservation-action` | Implemented (CI-enforced), but label as invariant not law |
| Verifier / escalation head | confidence-cascade + `WP-12` Band Law | Implemented, TypeScript, byte-exact tests claimed |
| User leg: custom-fit output, consumer-shaped delivery | `04-objective-intelligence.md` §7 anatomy + `quilt-engine` @ b36d67c + `THE_RIGHT_MOMENT.md` (50/50 trials, 2.46×) | Implemented + one measured result |
| Application leg: doing the job better over time | `05-system-three.md` §4.3–5 (predictive attestation, calibration record, burn-down) | Formal, untested |
| Hardware leg: which route is right *here* | folding-order predict/confirm/recalibrate + `seed-arch.md` Dispatcher learned thresholds + `paper_40.md` §6 Hodge drift | Partly implemented (folding-order v0.3.0, 20/20 tests), instruments proposed |
| Instance/identity across substrates | `03-hermit-crab-protocol.md` §3 (molting preserves Id(A); battens and encodings survive) | Formal + implemented memory substrate |
| Substrate portability | `seed-arch.md` compute substrate (7-target bit-identical build), `paper_38.md` §4 polyformalism | Implemented |
| Compiled-model *learning* / adaptivity | `papers/57-anomalous-conservation` (δ = adaptive headroom; δ→0 ⇒ no recovery) + `seed4.md` Fisher–Rao field theory | Conceptual; the δ→0 argument is the strongest argument in the corpus for why a frozen compiled model needs a live channel |
| Seed → grown organism | `seed4.md` "The Egg" (binary seed → grammar → nursery → shell → breaking out), `seed1.md` DBA stages 0–6 | Blueprint, with real seed-agent code sketches |

**The gap I could not close from these documents.** None of them specifies how a *compiled* Tripartite-LFM keeps its three
roles distinct in the weights themselves: nothing proposes three heads or three routing regions inside one network, nor
any objective that mixes them. The nearest candidate is the orthographic-projection pattern in `paper_38.md` §3.1
("Object = Top ⊕ Front ⊕ Side" — three projections of the same data, "no single view is sufficient, all three are
necessary"), and the corpus's own statement of the constraint you will hit: `seed4.md`'s "What We're Missing" section
lists ten missing theories, headed by "We Have No Theory of Desire" and "We Have No Theory of the Observer" — which are,
respectively, your application-centric and user-centric roles. That is an honest signal that the triad is ahead of the
corpus, not behind it.

---

## 7. Recommended next steps

1. **Re-derive or drop the conservation framing.** Get one honest number for γ and η per role from
   `seed3.md` §3.1's own warning, and if C cannot be derived from something other than the output alphabet, say so in
   the design rather than quoting log₂(3).
2. **Pin the hardware leg to two concrete mechanisms** — hardware profiling with confirm-and-recalibrate, and Hodge-style
   drift detection — and drop the hermit-crab category theory from the mechanism column (keep the identity-preservation
   discipline).
3. **Read next, in this order** (each is cited above and not yet read end-to-end): `white-papers/27-8-Primitive-Cell.md`
   and `white-papers/29-Spreadsheet-as-Cell.md` (the canonical eight-primitive and DoubleEntry-is-the-law statements);
   `white-papers/WP-12-band-law.md` (the one comparator unifying deadband replay / purpose pause / reflex-router);
   `white-papers/WP-03-exocortex-deadband.md` ("Compiled autoplay scripts … migrate thought-tokens from routine beats to
   surprise handling" — the closest thing in the corpus to "compiling a harness into weights"); `WP-01-the-quilt.md`
   ("Typed-cell reactive sheet with caller-aware memoisation and append-only receipts suffices to host sensors, LLM calls
   and federation; eleven adversarial probes found seven engine bugs"); and `research-papers/fm-papers/dissertation/ch09-local-knowledge.md`
   ("Local Knowledge at Hardware Speed" — 100 ms remote queries collapsed to 0.1 µs lookups, 0.101 ms semantic search over
   14,000 tiles via AVX-512), which is the hardware-leg benchmark a compiled model would have to beat.
4. **Ask the two questions the corpus cannot answer** — what is the *objective* over shells in the hermit-crab framing
   (Q3 gap), and what separates the three roles *inside the weights* (final gap above). Both are yours to decide; the
   corpus's own answer to the second is that it has "no theory of desire" and "no theory of the observer".

---

### Uncertainties / risks in this document

- The `murmur`/`rubiks.py` absence is a **code-search negative** (zero hits for those filenames org-wide as of
  2026-12-28). The files may exist in a private repo or under different names; I did not exhaustively clone every
  `SuperInstance` repo.
- I read `TOPICS.md` selectively (structure + the triad/conservation/cells/seed-relevant sections), not all 1,036 lines;
  and `LEDGER.md` selectively (header, Oct 2026, undated, plus greps). `paper_38.md` and `paper_40.md` were read in
  depth for §1/§2/§3/§4/§6 but not every code block.
- `seed-essay.md` was read only structurally (its headings and the "One Sentence" passage, lines 85–120); its
  narrative content is reported as uncharacterised.
- The `05-system-three.md` paper's own §6 limitations and the `PAPER-REVIEWS.md` critique are the corpus's verdict on
  those documents; I did not independently verify the PLATO law's Monte Carlo run (the underlying code/study was not
  located), so I report its R² and sample counts as *claims*.
- Search-API rate limits truncated two org-wide searches (`application-centric`, `user-centric`, `MNEMONICS`); the
  negative finding in §0 therefore rests on `hardware-centric` returning exactly one file plus a local grep of every
  fetched document, not on an exhaustive org-wide sweep of all three terms.

