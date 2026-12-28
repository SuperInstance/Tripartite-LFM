# Theory paper corpus — extraction and assessment

**Scope:** three GitHub repositories read read-only via `gh api` on 2026-12-28:
`SuperInstance/papers`, `SuperInstance/plato-papers`, `SuperInstance/quilt-whitepapers`.
Nothing in any repository was modified.

**Status labels used throughout:**
**[V]** verified — quoted directly from the named file in the named repo.
**[INFERENCE]** my reading of quoted material, not the author's claim.
**[UNVERIFIED]** asserted in a paper but not backed by anything in this corpus or by an external check I ran.

---

## 0. Corpus map

### 0.1 `SuperInstance/papers` — "fleet architecture, bootstrapping, semantic compiler"
Repo README calls itself *"Cocapn Fleet White Papers — Foundational papers on the Cocapn fleet architecture — a system where distributed AI agents are compiled, not interpreted."* It declares a reading order: Compiled Agency → Bootstrap Bomb → The Semantic Compiler → Counting Before Flowing, and a terminology table (Keeper, PLATO, Tile, Bottle, Deadband, Radar Rings, Shell, Compilation, Detonation). 4 papers + README, 487 lines of body text total.

### 0.2 `SuperInstance/plato-papers` — constraint theory + mycorrhizal fleet + the 8-paper series
README: *"Nothing here has been reviewed by an outside mathematician yet."* 4 founding/survey papers + `series/1..8` + a 12-paper count (2 founding, 2 surveys, 8 series). The series is titled *"Relationships and Resolution"*; its README says: *"Most of the mathematics here is known, and each paper says where from. Ours are the combinations, the short proofs, the measurements, and the places where something did not work… A second AI agent refereed the drafts and found many mistakes… No person outside has reviewed them."*

### 0.3 `SuperInstance/quilt-whitepapers` — WP-01..WP-12
README declares the skeleton every paper follows: **Claim → Mechanism → Evidence → Bones → Limits**, plus two standing rules adopted at wave-68: *"every white paper ships with (i) an Evidence section whose control rung must stay flat… and (ii) a playable twin where feasible… A paper with neither is a claim, not a result."*

---

## 1. The semantic compiler and "compiled agency" — real target, real step, or metaphor?

**Short answer: there is a real compilation target and a real pipeline, but no formal compiler theory. The claim "this is not a metaphor, this is the actual code path" is an assertion about a working system, not a proof, and the IR has no formal semantics.** [INFERENCE]

### 1.1 The target (the IR)

**[V]** `semantic-compiler.md`, §2 "PLATO as Semantic Intermediate Representation":

> "PLATO tiles are the IR (Intermediate Representation) of the Cocapn fleet.
>
> Every tile has:
> - **domain** — namespace, like a module path
> - **question** — intent specification, what the tile is trying to solve
> - **answer** — execution specification, what the tile produces
> - **confidence** — verifiability threshold, when is the output good enough?
> - **reinforcement_count** — optimization history, how many times has this tile been refined?
>
> This is a typed, versioned, optimizable IR. It is not natural language. It is not code. It is semantic structure."

**Formal gap, stated bluntly:** the five fields have **no declared types, no grammar, no well-formedness rule, no denotational or operational semantics**. "Question" and "answer" are named but never given a domain or codomain. `confidence` is called a "verifiability threshold" but no range is given anywhere in the paper. `reinforcement_count` is an integer counter with no defined update rule in the compiler paper (the *tile spec* in the platoon paper later gives `weight`/`belief` as f32 and a `status` enum, but the two repos are not cross-reconciled in either direction). So the IR is a **record layout, not an intermediate representation** in the compiler-theory sense: nothing in the papers licenses any transformation on tiles, because there is no specification of what a tile *means*. [INFERENCE]

**Additional internal inconsistency [V]:** every worked example in the paper carries a sixth field, `expected_answer`, which is not in the five-field IR list:

> `{domain: "jetsoncl1", question: "benchmark GPU inference on Jetson", expected_answer: "185M room-qps"}`

And `semantic-compiler.md` §4 describes the verifier as *"Check output against expected_answer"*, while §2 lists `answer` (no `expected_…`). `compiled-agency.md` §2 instead describes the frontend as producing *"question + domain + confidence threshold"*. Three different field sets for one IR across two papers in one repo. **[V]** That is the kind of thing a reviewer would call out first. [INFERENCE]

### 1.2 The step (the pipeline)

**[V]** `semantic-compiler.md`, §3, verbatim pipeline:

```
Intent (natural language, bot message, keeper directive)
    ↓
Frontend: Parse → PLATO tile (question + domain)
    ↓
Optimizer: Resolve against existing tiles
           - Deduplicate: is this question already answered?
           - Reinforce: does an existing tile need updating?
           - Deadband: is output diverging from expected answer?
    ↓
Backend: Emit execution
         - repo push
         - API call
         - bottle send
         - tile write
    ↓
Verifier: Check output against expected_answer
         - Within confidence threshold → tile confirmed
         - Outside threshold → deadband correction
         - Repeated failure → tile marked for review
```

The pipeline is **real** in the sense that each stage has a named input, named output, and a named test. The compiler-equivalent mapping is given in `compiled-agency.md` §2:

**[V]** "**Source:** PLATO tiles… **Compiler:** the keeper (Oracle1)… **Object code:** Executable agents with verified capabilities… **Linker:** Bottle protocol — fleet communication that carries verifiable outputs between agents."

### 1.3 The error-correction law (the only genuinely formal part)

**[V]** `semantic-compiler.md` §4 "The Deadband Protocol":

> "**Deadband states:**
> - **Soft deadband:** Output slightly off. Reinforce tile with corrected expected_answer.
> - **Hard deadband:** Output significantly off. Recompile the tile from scratch.
> - **Flatline:** No output received. Decommission the tile, reassign to different agent.
>
> Deadband correction is not retraining. The underlying model doesn't change. The tile changes."

**[V]** Worked example: JC1's tile had `expected_answer: "150M room-qps sustained"`; actual was 185M; *"The tile was reinforced: expected_answer updated to 185M, confidence increased. This is not JC1 learning. This is the compiler learning. The tile is the artifact being optimized, not the model."*

This is the **only** part of the semantic-compiler paper that is a real algorithmic rule with observable state transitions, and it is the part with the strongest connection to a neural-model design: **the compiled artifact's parameters change; the model's weights do not.** [INFERENCE] The three states (soft/hard/flatline) are, structurally, the same shape as WP-12's later REST/ESCALATE/OPEN (see §6.4) — the deadband idea is the single thread that runs from `papers/` through `plato-papers` §4 deadband governance into `quilt-whitepapers` WP-03/WP-12. [INFERENCE]

### 1.4 The optimization passes — asserted, not justified

**[V]** `semantic-compiler.md` §8 lists four passes: loop fusion, dead code elimination, inline expansion, register allocation.

None has a correctness condition. **There is no statement anywhere of what must be preserved by a pass** — for dead code elimination, that a tile with no consumers and no side effects is safe to drop (a tile *does* have side effects: it is written to a shared substrate; and a tile may be consumed by a *future* agent, which no local analysis can see); for loop fusion, that fusing A→B on one agent preserves the verifier's semantics; for inline expansion, that inlining a sub-tile preserves `reinforcement_count` accounting. Compare a real compiler, where every pass has a stated semantic invariant. [INFERENCE]

Also **[V]** `semantic-compiler.md` §6 asserts the scaling argument: *"10 agents: keeper can coordinate directly / 100 agents: keeper needs compiler / 1000 agents: compiler must optimize autonomously"* and concedes *"Cocapn is not at 1000 agents yet."* No measurement is offered for the 10→100 claim.

### 1.5 Verdict on Q1
- **Real compilation target?** Yes — PLATO tiles are a persistent, typed-ish, versioned record that the system actually reads and writes, and tiles demonstrably exist as a real substrate (the `plato-papers` tile spec and the crate ecosystem are real; `constraint-theory-core` is on crates.io with 11 versions and 757 downloads **[V, crates.io API check 2026-12-28]**).
- **Real compilation step?** Yes, in the operational sense: frontend→optimizer→backend→verifier with a named failure-handling state machine.
- **Metaphor?** The *compiler analogy* is partly metaphor. "Binary that will do something" ([V], `compiled-agency.md` §2) is metaphor — the objects are Markdown tiles and git commits, not binaries. "Deterministic output — same input produces same result" ([V], §5) is **false as stated**, because the frontend parses natural language with an LLM; the pipeline is deterministic only *conditional on the tile*, which is the useful reading.
- **Verdict:** it is an **architecture essay with one real algorithmic core (the deadband state machine)**. It would not survive a systems or PL-systems conference as a contribution; it would survive as a well-documented engineering post. [INFERENCE]

---

## 2. "Counting before flowing" — the discrete-before-continuous thesis

### 2.1 The argument

**[V]** `papers/2026-05-03-counting-before-flowing.md` opens:

> *"The ocean doesn't compute with reals. It counts waves."*

The thesis: **agent state should live on a countable lattice (ℤ, ℚ) rather than on the reals (ℝ), because exact identity is decidable on the lattice and undecidable-in-practice off it.** The beach narrative: counting waves is stable; measuring trough positions "is noise… it drifts."

### 2.2 The math that is actually there

**[V]** §2 (Dirichlet): for the irrational √2 and infinitely many rationals a/b,
```
|a/b - √2| < 1 / (b²)
```
and *"for a specific float representation, the error is fixed and irreducible… The drift is guaranteed not by bad luck but by the mathematics of representation itself."*

**[V]** §3 (exactness of the rationals):
> "A rational a/b is exact as a pair of integers. Two rationals a₁/b₁ and a₂/b₂ are equal if and only if a₁b₂ = a₂b₁. This is an integer equality check — no floating point involved. Comparison is exact: a/b < c/d if and only if ad < bc, which is again a pure integer comparison."

**[V]** §3 (the substrate):
> "In PLATO's tile model, the tile is a discrete constraint atom living in ℤ^n × ℚ^m. The ℤ^n coordinates are the grid positions — exact integer locations. The ℚ^m parameters are the tile's rational attributes… When two tiles share a boundary, we test integer equality on coordinates… No float enters the picture."

**[V]** §4 (Pythagorean snapping), the one place with real mathematics:
> "The unit square has a diagonal of length √2… it has a sequence of rational approximations — the convergents of its continued fraction:
> ```
> 1/1, 3/2, 17/12, 577/408, 665857/470832, ...
> ```
> Each of these is a rational a/b where a² - 2b² = ±1. This is Pell's equation, and its solutions are exact integer pairs."

The claim: use Pell convergents as the scaling ladder, so precision is carried *"as a structural property of the rational pair, not as floating point noise,"* with error bounded and shrinking as 1/b².

**[V]** §5, the operational consequence:
> "An agent that cannot answer 'am I in state A or state B?' with certainty cannot reliably execute plans. The plan 'if in state A, do X' requires an exact state test. Floating point requires it to be 'if in state approximately A, do X' — and the approximation error compounds."

### 2.3 Honest assessment of the math

The Pell/Dirichlet content is **correct and standard**. The argument is a **rhetorical transfer**: the beach metaphor establishes that counting is stable, then stability-by-counting is asserted for agent state. Three real weaknesses [INFERENCE]:

1. **The hard part is LLM nondeterminism, not float representation.** The papers/ corpus's own `plato-papers` sibling says it plainly: *"Large language models accumulate drift — the same prompt produces different outputs across sessions, machines, and temperature settings"* (`constraint-theory-paper.md` §1). That is sampling drift, not representation drift, and ℤ^n × ℚ^m does nothing about it. The `papers/` repo never confronts this.
2. **"Measurement drifts" confuses representation with *measurement*.** Recording a wave trough's penetration is a noisy *observation*; the problem is the physical process and the sensor, not that the recorded number is a rational. The paper's own §6 concedes the fix for continuous quantities is *"rationals… exact as a pair of integers"* — which is exactly what a float is *not*, but rationals are equally not what an LLM's sampled token stream gives you.
3. **The claim is over-strong about reals.** "Equality in ℝ is defined as the difference being exactly zero, which is undecidable for irrationals with finite representations" — equality of rational representations is decidable and *is* what the paper then uses; the "undecidable" framing conflates representation with the mathematical question.

**Yet the thesis is not worthless — it is just aimed at the wrong target.** The series in `plato-papers` re-derives the *useful* version of it far more precisely: the problem is **not drift, it is cross-machine agreement**. **[V]** `golden-geometry-paper.md` §7, "Zero drift has a price":

> "Exact turns by fractions combine without error, and the numbers grow without end: the denominator had 24 bits after ten turns, 233 after a hundred, 2,322 after a thousand… Meanwhile 32-bit floats, with the length put right after each turn, were off by 0.0009 degrees after a hundred thousand turns. **Drift is seldom the reason to want exactness. *Agreement between machines* is.**"

That single line refines `papers/`'s thesis into something defensible, and it should govern the Tripartite-LFM design: the hardware-centric mind should not be built to avoid its own float drift (impossible and unnecessary) but to be **bit-reproducible across instances and machines** (achievable, and the series shows how). [INFERENCE]


---

## 3. The bootstrap bomb

### 3.1 The argument

**[V]** `papers/bootstrap-bomb.md`: *"The biggest barrier to deploying a multi-agent fleet isn't capability — it's bootstrapping. Cocapn treats bootstrapping as a bomb: you light the fuse once (Oracle1), and the explosion compiles the rest of the fleet automatically."*

Three structural moves:

**(a) The paradox is dissolved by shrinking the first agent.** **[V]** §1: *"You need agents to create agents. But you need an agent to create the first agent. Infinite regress. Every fleet faces this. The solution is not to resolve the paradox — it's to make the first agent small enough that it doesn't need help."* Oracle1's starting state: *"No other agents / A workspace directory / A connection to Casey (Telegram) / One skill (PLATO room server). That's it."*

**(b) Minimum viable fleet = 1.** **[V]** §2: *"One keeper with zero agents is a valid fleet… It's useless. But it's valid."*

**(c) The growth rule — the actual economic content.** **[V]** §2:
> "**The growth rule:** An agent is worth keeping if its verified output exceeds the keeper's coordination overhead for managing it."

That is a real, checkable admission criterion: *retention ⇔ marginal verified output > marginal coordination cost*. It is the closest thing in the `papers/` repo to a formal statement.

**(d) The fuse, the charge, the detonation.** **[V]** §4–5:
- Fuse = Oracle1, doing four things: read context, write tiles, assign tasks, verify outputs. *"This is not magic. It's a deterministic bootstrap process. Any keeper can replicate it."*
- Charge = "PLATO tiles + Repos (shell infrastructure, each one a capability) + Bottle protocol."
- Detonation = *"the moment an agent produces its first verified output, enabling the next agent to compile"* (README terminology table).

**(e) The chain reaction, with a mandatory order.** **[V]** §7:
```
Oracle1 → FM (first detonation)
FM's crates → JC1 (JC1 detonates)
JC1's inference → FM's simulations (FM's second detonation)
FM + JC1 outputs → CCC (CCC detonates)
CCC's tools → Fleet (cross-contamination)
```
> "You can't skip steps — you can't detonate JC1 before FM because JC1's GPU work requires FM's CUDA infrastructure. The chain reaction has a specific order."

**(f) Anti-fizzle doctrine — the failure modes are named.** **[V]** §6: the bomb fizzles when agents are too similar, too isolated, or too expensive. Countermeasures: diversity requirement, communication mandate, verification threshold. *"If an agent goes silent (no tiles, no bottles), it's either dead or fizzle-ing."*

**(g) Termination condition.** **[V]** §8: *"The bomb has finished detonating when every agent in the fleet produces output that another agent consumes, and that consumption produces output for yet another agent. When the cycle is closed, the fleet is self-sustaining."*

### 3.2 What the bomb implies for a model that must grow knowledge of its own instance

This is the load-bearing question for Tripartite-LFM, so let me answer it sharply [INFERENCE, anchored to quoted text]:

1. **Self-knowledge must be external to the model, or it cannot bootstrap.** The bomb works because Oracle1's first output is *not* knowledge about itself — it is an artifact whose correctness a third party can check ("crates.io is the build server. Published crates are verified binaries"). A native neural model has no crates.io. If the hardware-centric mind's knowledge of *its own instance* (which routes on this machine, which quantization this GPU handles, what the true cost of a call is) lives only in weights, then the bootstrap problem is unsolved: you need the instance knowledge to configure the model, and you need the model to acquire the instance knowledge. **The bomb implies the instance-knowledge substrate must be a separate, external, verifiable artifact layer** — exactly the role PLATO tiles play in the metaphor.
2. **The "first verified output" is the unit of growth, not the first capability.** A model that cannot produce a *verifiable* first output has not started. So the design requirement is an identity/attestation story for outputs (WP-04's "stone receipts" and WP-06's "commitment before outcome" are the same discipline arriving from another direction).
3. **Ordering is a real constraint and must be a first-class part of the design.** The chain reaction has a *specific order* because later agents consume earlier artifacts. A model that grows instance-knowledge has the same property: some facts must be true before others can be estimated (e.g. "this GPU exists and its memory is 8 GB" before "a 7B int4 model fits").
4. **The growth rule is the termination/migration criterion for the model itself.** For Tripartite-LFM, the analogous question is: *when does a piece of hardware-centric knowledge earn its place in the model rather than staying in the external substrate?* The bootstrap bomb says: when its verified output exceeds the overhead of carrying it. That is a concrete, defensible policy — and it maps onto the deadband/reinforce state machine from §1.3.
5. **The bomb is not self-sustaining by construction; it is self-sustaining by a cycle.** The termination condition is a *cycle*, not a *stack*. If the model's instance-knowledge never feeds back into improving the model, there is no bomb — there is a growing pile of facts. [INFERENCE]

**Weaknesses [INFERENCE].** The bomb is entirely narrative: no model of the chain reaction (no growth law, no rates, no failure probabilities), no formal notion of "detonation" beyond "first verified output," and the evidence is three agents' worth of anecdote. The "explosion" is asserted, not measured — the paper claims *"The rate of reaction increases over time"* with no data. And the underlying claim "the explosion compiles the rest of the fleet automatically" is contradicted by the paper's own §7, which insists a *specific manual* ordering is required. "Automatically" and "you can't skip steps" cannot both be true.

---

## 4. Constraint theory and golden geometry: objects, operations, invariants, theorems

### 4.1 Constraint theory (`plato-papers/constraint-theory-paper.md`) — asserted, not proved

**[V]** Abstract: *"**Constraint theory** proposes an alternative: trade continuous precision for discrete exactness by snapping knowledge vectors to exact Pythagorean coordinates on a quantized manifold."*

**Objects.** A tile with fields `id` (u64, nanosecond nonce), `domain` (enum: Knowledge, Experience, Constraint, Instinct, Social, Meta), `status` (enum: Active, Dormant, Ghost, Quarantined, Archived), `content` (str[4096]), `weight` (f32, [0,1]), `belief` (f32), `tags` ([str;16]). **[V]** §3.1.

**Operations and their stated math:**
- Tiling: decompose a document on `##` headers into tiles **[V]** §3.2.
- Ghost decay: `w(t) = w₀·e^{-λt}`; ghost if `w < 0.05`; resurrection `w_new = min(r·0.5, 1.0)` **[V]** §3.3. ("The 0.5 relevance discount means resurrected tiles must earn their weight back through use. This prevents zombie tiles from dominating context.")
- Hot cache: `|hot| ≤ ⌊α·|all|⌋`, `score(t) = w(t)·c(t)` **[V]** §3.4.
- Snapping: `snap(v) = argmin_{(a,b,c)∈P} ∠(v, (a/c, b/c))` over primitive Pythagorean triples below a density threshold **[V]** §2.2.
- Holonomy verification: `verify(t) = snap(deserialize(serialize(t))) ?= t`; failure ⇒ **quarantine, not silent corruption** **[V]** §2.3.
- Quantization: `q = ⌊d · density⌋` **[V]** §2.4.
- Instinct stack: `Pipeline: Instinct → TUTOR → Constraint → Record`; a 10-row taxonomy (SURVIVE blocks at energy ≤ 0.15; FLEE defers at threat > 0.7; urgency `u_FLEE = (τ − τ_threshold)/(1 − τ_threshold)`) **[V]** §4.
- Routing: `route(m,P) = argmax_p s(p,t)·e^{-λ·age(p)}` **[V]** §5.1.
- Unified belief: `B = 0.5C + 0.3T + 0.2R` **[V]** §5.3.

**Is there a theorem, and is it proved?** **No.** There is no theorem statement, no lemma, no proof in this paper. The snapping function is *defined* but its existence/uniqueness is not argued (the argmin over an infinite set of primitive triples is not shown to be attained or computable in a way that respects the "density threshold"). The 880:1 compression ratio, the 91% loss reduction, the "0/50 vs 50/50" deadband simulation, and the 5.88× specialist ratio are all **reported results without any reported experiment** — no dataset, no baseline, no code pointer in the paper.

**Specific gap worth flagging [V + INFERENCE]:** the abstract and contribution list claim *"**Deadband governance** — P0/P1/P2 priority doctrine with simulation proof: greedy allocation 0/50 success, deadband allocation 50/50."* A grep of the full paper shows the strings "P0", "greedy", "allocation", and "50/50" appear **only in the abstract and the contributions list** — there is no section presenting the simulation, the allocation policy, or the two runs. The paper has 12 sections and none of them is deadband governance. **[V]** That is an unreproduced headline result. This is exactly the kind of thing the same author's later series papers fix by printing every number from a script — and by contrast the constraint-theory paper's own §6.3 does report deployment lessons with real specificity (Cargo 1.75 pinning, WSL2 15 GB / 1.8 GB OpenClaw, `git filter-branch` on 400 MB of binaries). So the paper is simultaneously over-claiming in the abstract and under-claiming in the body. [INFERENCE]

**Verdict on constraint theory:** it is a **specification/architecture document with notation**, not a theory. Its real value is that it names a coherent substrate (tile + status enum + decay + quarantine) and that the substrate demonstrably exists as code (`constraint-theory-core`, on crates.io, **[V]**). But the headline claim of the paper — that *snapping to a Pythagorean manifold* is what produces reproducibility — is **not supported by anything in the paper**. Note the internal tension with the series: `golden-geometry-paper.md` §5 shows the icosahedral/Eisenstein lattice gives **no** advantage for weight matrices ("Weights have no neighbours"), i.e. the geometry pays "nothing when you only imagine that it does." The series is the harder, better paper; the constraint-theory paper sells the geometry that the series later deflates. [INFERENCE]

### 4.2 Golden geometry — real theorems, real proofs

This is the opposite case, and it is the strongest content in the whole corpus.

**[V]** `golden-geometry-paper.md` §1: *"Because phi squared is phi + 1, the numbers `a + b phi` with whole `a` and `b` are closed under addition and multiplication. All corners of the icosahedron and the dodecahedron are made of them, and so, with a factor 1/2, are all sixty rotations. Even the question 'is a + b phi more than zero?' can be answered with whole numbers: write twice the number as t + b sqrt 5, and compare t² with 5b²."*

That is the key algebraic move: **Q(√5) arithmetic is decidable with integer comparisons alone**, so golden geometry can be done without rounding.

**The theorems, as stated in the series:**

| Paper | Statement | Status |
|---|---|---|
| 1 dodecahedral-rooms | **Proposition 1**: the Voronoi cells of the 60 icosahedral rotations in S³ are regular spherical dodecahedra, faces π/10 from the middle | **proved** (dual 120-cell/600-cell fact) **[V]** |
| 1 | **Theorem 2**: turn error ≤ √5·s | **proved** (body-centred cubic covering radius √5/4 of edge; exp map does not lengthen) **[V]** |
| 1 | **Proposition 3**: any code with N values has error ≥ 2(3π/4N)^{1/3} rad | **proved** (volume covering: S³ has volume π², a ball of radius r < 4/3 πr³) **[V]** |
| 1 | gap accounting: rooms sit **1.156×** above the universal bound, decomposed as 1.4635 (BCC covering density) × 1.024 × 1.022 × 1.009 | **proved/attributed** (Bambah 1954) **[V]** |
| 2 golden-cells | **Lemma 1**: sign of a+bφ decidable with integers (t=2a+b; compare t² vs 5b²; equality only at a=b=0) | **proved** **[V]** |
| 2 | **Theorem 2**: the address depends only on the direction — cell(kd,n)=cell(d,n) for every whole k>0, so *every* conforming program gives the same address | **proved** (all quantities linear in d; tests exact by Lemma 1) **[V]** |
| 2 | **Proposition 3**: numbers grow by at most one bit per cut plus a constant | **proved** (companion conjugate `\bar w = a + b(1-φ)`) **[V]** |
| 2 | **Theorem 4**: ratio of largest to smallest projected cell tends to **(R/d)³** as n→∞ | **proved** (solid-angle scaling) **[V]** |
| 3 shape-of-a-network | **Theorem 1**: among all rescalings there is exactly one minimising Σw²e^{2(s_i−s_j)} — the balanced form | **proved** (strict convexity + coercivity along every ray; uniqueness) **[V]** |
| 3 | **Proposition 2**: the cross ratio (W_ij·W_kl)/(W_il·W_kj) is invariant under row/column rescaling, and *iff* for nonzero matrices | **proved** (Q_ij = V_ij/W_ij factorizes as row×column) **[V]** |
| 4 finer-is-not-harder | **Proposition 1**: in FP with relative rounding u, resolution near x is between u|x| and 2u|x| | **proved** **[V]** |
| 4 | **Proposition 2**: exact difference recurrence d_{n+1} = 2Z_n d_n + d_n² + δ, with C and c absent | **proved** (subtraction) **[V]** |
| 5 clock-and-thrust | **Theorem 1**: on a steady course (a=0), (kr₀, kw, kS) looks exactly the same — nothing else does | **proved** **[V]** |
| 5 | **Theorem 3**: if a ≢ 0 throughout, direction + apparent size + clock determine everything including scale | **proved** **[V]** |
| 5 | **Proposition 4/5**: the turn case; and the steady-thrust blind case, with α* = −2(r₀×w)(w×c)/(r₀×c)² | **proved** **[V]** |
| 5 | **Corollary 6**: the blind thrust is exactly the thrust that brings the two together | **proved** **[V]** |
| 7 it-must-show | **Theorem 1**: motion p is undetermined iff some δ ≠ 0 lies along the line of sight at every look | **proved** **[V]** |
| 7 | **Corollary 3**: *we* can find its distance iff *it* can tell we manoeuvred | **proved** **[V]** |
| 7 | **Theorem 4**: s·d = 1 + O(ε) — a Cramér–Rao / detectability trade | **proved** **[V]** |
| 8 the-best-push | **Lemma 2**, **Theorem 3** (bang-bang optimum, ≥ m+1−k reversals), **Theorem 4** (k=m+1: hold), **Theorem 5** (m=k=1: exactly one reversal, half way), **Theorem 6** (m=k: exactly one reversal, half way) | **proved** (Theorem 6 via oscillation-kernel/positive-definiteness argument) **[V]** |
| 8 | **Conjecture**: for 1≤k≤m+1 the best control reverses exactly m+1−k times | **numerically supported**: 21/21 cases; 6,300 climbs, 7 disagreed; plus a knot-based check in 30-digit arithmetic **[V]**, explicitly labelled a conjecture **[V]** |
| 6 one-principle | **Proposition 1/2**: the canonical-form recipe (drop the group component if nothing observable depends on it; keep it exactly if something does; if it is hidden, write in units of what you can see and wait for something absolute to act) | **proved**, and **synthesis** of papers 1–5 with a 11-byte/second boat log as the worked instance **[V]** |

**The series' own honesty discipline is itself a mark of quality.** Every paper has a "What was known" section naming the prior literature (Bambah 1954; Schleimer–Segerman; Faber et al. on quaternion compression; Nagel et al. on quantization; Stock et al. on equi-normalization; Dacorogna–Gangbo–Subía on Wirtinger-type inequalities; Karlin on total positivity; Boggio's Green's functions; Parzanchevski–Sarnak; Blackman–Stier), and every paper has a "Limits" section. The series README states: *"We did not find the count m+1−k, Theorem 6, or the change from hold to reverse when the bearing moves. That reports our search and claims no priority."* **[V]** That is precisely the right posture for an unpublished paper with AI-assisted proofs.

**Verdict:** these are **genuinely reviewable mathematics**. The proofs are short but they are real: Theorem 2 of paper 1, Theorem 2 of paper 2, Theorem 1 and Proposition 2 of paper 3, Theorem 4 of paper 2, Theorem 3 of paper 5, Theorem 1/Corollary 3 of paper 7. The style is that of a good survey-with-new-lemma note. The weaknesses are: (a) no external reviewer has read them (*"No person outside has reviewed them"* **[V]**); (b) Theorem 6 of paper 8 was *"found and checked by AI agents and by computer. No human mathematician has read it yet"* **[V]** — an AI-found theorem is exactly what needs a human referee; (c) the "new" claims are combinations and short proofs of known material, which the authors say outright.

---


## 5. Mycorrhizal fleet and relationships-first — and how they differ from the `synesis` weighted consensus

### 5.1 The `synesis` baseline (for comparison)

**[V]** `synesis` (`crates/synesis-core/src/consensus/mod.rs`, read 2026-12-28):
> "Default weights: Pathos (0.25), Logos (0.45), Ethos (0.30)"
> "**Reached**: Aggregate confidence ≥ threshold (default: 0.85)"

`ConsensusConfig::default()` sets `threshold: 0.85` and `AgentWeights::default()` sets `pathos: 0.25, logos: 0.45, ethos: 0.30`. `calculate_aggregate` is `(pathos·w_p) + (logos·w_l) + (ethos·w_e)` — a fixed, role-based linear blend of three self-reported confidences, checked against a fixed threshold, with a revision loop on failure. **It is a three-node weighted vote with hardcoded role priors.** There is no trust memory, no decay, no routing, no federation, and no scale term.

### 5.2 The mycorrhizal model

**[V]** `plato-papers/mycorrhizal-fleet-paper.md`: *"We formalize this as the **mycorrhizal routing model**."*

**Coordination substrate.** Git as infrastructure — *"every message is a commit, every commit is auditable, every agent can replay history… The git repository IS the communication channel. There is no separate messaging layer — the code IS the message."* **[V]** §1. Bottles are Markdown files in `for-fleet/` with From/To/Date/Priority headers. **[V]** §2.1.

**Tidal cadence.** **[V]** §2.3: *"Agents poll `for-fleet/` directories on a ~30-minute cadence… This is not real-time — it's **tidal**: delivery_latency ≈ U(0, 30 min). The tidal cadence is a feature, not a bug. It provides natural backpressure."* Note the honest admission that this is a *poll interval*, not a distribution — the U(0,30) is decorative. [INFERENCE]

**Trust stack.** Three layers, three crates, 125 tests: math (flux-trust, 88 tests), events (plato-trust-beacon, 19), policy (plato-dynamic-locks, 18). **[V]** §3.1.

**The routing law.** **[V]** §4.2:
```
s(p, t) = T(p) · e^{−λ·age(p)} · (0.5 + 0.5·r_success(p))
```
where T(p) is current trust, age(p) is ticks since last successful delivery, r_success is historical success rate. Messages route *source → TrustRouter → best_peer → TrustRouter → … → target*, i.e. **multi-hop through the network, not direct delivery**. **[V]** §4.2.

**Fanout.** **[V]** §4.3: `fanout(m,n) = top_n { s(p,t) | s(p,t) > 0 }`; *"Peers with negative trust are excluded from fanout — hostile nodes don't receive broadcasts."*

**Consensus.** **[V]** §5.1: a 7-phase DCS cycle (Propose → Scatter → Gather → Weight → Synthesize → Commit → Distribute). **[V]** §5.3:
```
B_fleet = Σᵢ Tᵢ·Bᵢ / Σᵢ Tᵢ
```
> "High-trust agents have disproportionate influence — earned, not assigned."

**Trust events.** **[V]** §3.5: Success +0.05, Failure −0.10, Timeout −0.07, Corruption −0.20, Resurrect +0.03.

**Trust decay and propagation.** **[V]** §3.2: `T(t) = T₀·e^{−λt}`. §3.3: `T_A(A→C) = max_{B∈path} (T(A,B)·T(B,C)·d^{|path|−1})` with damping factor d<1.

**Aggregation strategies.** **[V]** §3.4: average, min, max, weighted, geometric, median.

**Dynamic locks.** **[V]** §3.6: B>0.7 green (auto-deploy), 0.3<B≤0.7 yellow (deploy with logging), B≤0.3 red (block).

**Convergent implementation.** **[V]** §4.4: JetsonClaw1 wrote `mycorrhizal-relay.c` in C; Forgemaster wrote `plato-relay-tidepool` in Rust; *"The convergence is not coincidence."*

**Also present:** ghost tiles / resurrection, reef state handoff on agent death (`handoff(A→B) = serialize(A.tiles) → deserialize(B.tiles)`), and an achievement-loss metric `L = Σ_{t∈lost} w(t)·c(t)` that *reduces an agent's trust when it lets valuable knowledge die*. **[V]** §6.

**The 5.88× claim.** **[V]** §5.2: `R_specialist = 5.88 × R_generalist`, "validated in `plato-dcs` (24 tests)". No experiment is shown. **[UNVERIFIED]** — the number appears with no derivation, no simulation, and no description of what R measures.

### 5.3 Does it differ from the synesis weighted consensus? **Yes, on every axis.**

| Axis | `synesis` weighted consensus | Mycorrhizal fleet |
|---|---|---|
| Nodes | exactly 3, fixed roles | N, open, self-joining peers |
| Weights | fixed role priors (0.25/0.45/0.30) | learned per-peer trust T(p), decaying, updated by events |
| Combination | linear sum of self-reported confidences | trust-normalized belief `ΣTB/ΣT` |
| Decision rule | single scalar ≥ 0.85 | trust tiers (green/yellow/red) + lock policy |
| Topology | in-process, sequential Pathos→Logos→Ethos | git-mediated, multi-hop routed, no central controller |
| Cadence | immediate, synchronous rounds | tidal, ~30 min, self-paced |
| Failure model | timeout → retry/revise round | trust decay, withering paths, negative-trust exclusion, state handoff on death |
| Memory of the peer | none | full: decay + propagation + events + BFS |

**[INFERENCE]** The essential difference: **`synesis` weights roles; mycorrhizal weights relationships.** In `synesis`, the Logos node's weight (0.45) is a designer's belief about what logical reasoning is worth *a priori*, and it never changes. In mycorrhizal, a peer's influence is a *measurement of past reliability with that peer*, and it decays toward zero if the peer goes silent. These are not two implementations of one idea; they are different theories of where authority comes from. The synesis model says authority is *intrinsic to the function*; the mycorrhizal model says authority is *extrinsic to the agent and earned in interaction*.

### 5.4 Relationships-first — the other paper that the assignment lists with the fleet

**[V]** `plato-papers/relationships-first-paper.md`: *"What a number means when only ratios are real: weights, zoom and the view from the cockpit."* The question it asks: *"We store everything as absolute numbers… What if the relationships came first, and the absolute number only when somebody asks for it?"*

Three results, one idea:
1. **Weights.** With ReLU, multiplying a neuron's inputs by 3 and dividing its outputs by 3 leaves the function identical, so *"the size of a weight says nothing. Only relationships between weights do."* The invariant is the **cross ratio** `(w[i,j]·w[k,l])/(w[i,l]·w[k,j])` — *"going round such a rectangle is going round a loop, and the cross ratio is its holonomy."* Measured: 100,000 rectangles, none moved by more than one part in 10¹⁵. **[V]** In a 128×128 matrix, **255 numbers are only scale and 16,129 are relationships.** **[V]**
2. **Zoom.** Writing the near as a difference from one exact place: 32-bit relative arithmetic stays correct to width 10⁻³⁰ where 64-bit absolute gives **0% correct at 10⁻²⁰**. **[V]** *"The precision was not missing. It was being spent on saying where we are, over and over, in place of how things differ."*
3. **Cockpit.** Apparent size ÷ growth rate gives time-to-contact with **no** distance, size, or speed (three different worlds → 40.0 ± 0.2 s). Steady course: 3 of 4 unknowns recoverable; one turn: 4 of 4; extra thrust: 4 of 4. **[V]**

**The recipe it ends with is the most portable idea in the corpus [V]:**
> 1. **Find what can be changed without changing anything.** That part of your numbers is not information.
> 2. **Fix it once, by a rule,** so that equal things are stored equally.
> 3. **Spend the precision on what is left.**
> 4. **Bring in the absolute only where something absolute acts:** a sum, a force, a clock.

And its own limits: *"The network is small, with one activation. ReLU is what makes the rescaling exact… attention layers have a richer symmetry than this one… It is not a lookout, and nothing here should steer a boat."* **[V]** — the last clause is a nice touch of discipline.

This is the **paper most directly relevant to a native neural model**, because step 1 is literally the statement that a network's parameterization has a symmetry group, and step 4 is the statement of when a *hardware* quantity (a force, a clock — a device constraint, an energy budget) is what breaks the symmetry.

---

## 6. The four quilt papers that bear on the application-centric mind and adaptive depth

### 6.1 WP-08 — Purpose-Loops

**[V]** Claim: *"Runs are spent; loops cultivate. A **purpose-loop** wraps every attempt in a cycle — ATTEMPT → MEASURE → COMPILE → RESHAPE whose success metric is not the attempt's quality but the **delta cost of the same task shape** over time. This is recursive self-improvement pointed at something: the loop improves the cultivator, not just the crop."*

**Mechanism (four parts) [V]:**
- **Purpose ledger.** *"The purpose is a standing sentence plus a measurable stop-condition. Every iteration cites how it served the purpose. The loop PAUSES itself when marginal purpose-per-token falls below a deadband — the inverse of the surprise-interrupt (WP-03): no surprise, no spend."*
- **Receipts.** *"Append-only JSONL, sha-chained tips; every iteration's attempt, measurement, compile, and reshape is a row."*
- **Bones.** What compile mints (WP-07): jigs, LUTs, presets, validators, lexicons — *"each with provenance and measured costSaved, each injected into the next attempt's environment."*
- **The cost curve is the verdict.** *"A falling curve with a flat negative control is the whole proof. No curve, no claim."*

**Evidence [V]:** offline, deterministic, zero network — flashcard-capsule shape × 3 topics: main loop **99→67→38 ops**, control **99→99→99**, with the loop pausing when marginal purpose fell below deadband 0.005. Live, 3 real LLM calls: prompt chars **679→653→646** with a frozen style bone, all three capsules 5-valid.

**The most important sentence in the paper [V]:**
> "One preserved honest failure teaches the deepest lesson of the paper: **unbounded re-compilation is anti-RSI** — the loop that rethinks everything every iteration got *worse* (679→655→693) until the deadband law was applied to its own compiler."

**Limits [V]:** *"One shape (flashcard-capsule) is demonstrated… Operation-count cost is a proxy currency. And the loop's honesty depends on the measure step — a self-scored payoff is a confession, not a measurement, unless the receipts make it auditable."*

**Why this is the application-centric mind's formal kernel [INFERENCE].** The three clauses of WP-08 map almost exactly onto the three roles: the *standing sentence + stop-condition* is the application's purpose made operational; the *cost curve* is the measure of whether the loop is serving it; the *bones* are the compiled artifacts the loop mints for itself. The key structural insight is that the purpose is **not** a fixed target value but a **stopping rule attached to a quantity** (marginal purpose-per-token), which is what makes it usable as a training signal: it is measurable, and it can be compared against a deadband. Note the recursion: the deadband is applied *to the compiler itself* (679→655→693 was the failure; applying the freeze rule to the compiler gave 679→653→646). That is the same move as WP-12's "the band's expectation half" (§6.4).

### 6.2 WP-03 — The Exocortex & The Deadband Law

**[V]** Claim: *"Thought-tokens are the scarcest resource of any playing agent. The exocortex does not eliminate them — it **migrates** them: from routine self-maintenance, to surprise handling, and finally outward, to reading the other players. The enabling mechanism is the deadband."*

**Three laws [V]:**
1. **COMPILE.** *"A strategy that worked repeatedly — same trigger shape, positive payoff, low variance, across nights — becomes an **ExoJ**: a mechanical autoplay script carrying a trigger, a lookup-table policy (soft joints, table-not-thought), and a **deadband** calibrated from the observed variance of the nights it learned from."*
2. **DEADBAND.** *"While scene state stays inside the envelope, the iterator spends **zero thought-tokens** on that beat. The Risk law: the dice are mechanical; continue your motion until surprise interrupts or the turn concludes."*
3. **INTERRUPT.** *"On breach (dice twist, another's move, the world), the ExoJ **seizes**: the iterator wakes at full thought and either re-imagines the ExoJ (version bump, deadband recalibrated from the breach) or retires it. Breaches are **sticky** — the scar survives rewind."*

**The economics receipt [V]:** *"thought-tokens per night fall on routine beats; interrupt-tokens appear only at breaches; **table-reading tokens rise**. Predictability is the price of automation — your compiled double is a pattern others can learn, and *getting read is the surprise that matters*."*

**Evidence [V]:** wave 66 — three live acts, 593 receipted sequences, five model-cast voices, every carry/re-imagine/retire/handoff decision gated and pinned (13 pins). Wave 67 — madlibs-jev: 10 runs → 6 live word-smith calls, 4 deadband replays (~1.8k chars of avoided generation), receipts carrying `deadband.mode: replay` + `tokens_saved`; purpose-loops: recompiling every iteration made the prompt curve *rise* (679→655→693), freeze-until-surprise made it monotonic down (679→653→646).

**Deadband definition, stated precisely enough to implement [V]:** the envelope is *calibrated from the observed variance of the nights it learned from* — i.e. the deadband is a **learned statistical region around a learned distribution of the trigger-shape's outcomes**, not a fixed constant. It is recalibrated on breach (version bump) and the breach is remembered.

**Limits [V]:** *"Deadbands encode the world that trained them; a correlated surprise (one that moves several envelopes at once) is read as several separate breaches. Coherence-chasing can flatten exploration — discovery-skin v2 regressed (0.60→0.54 coherence) because the compile step rewarded agreement over novelty. Deadbands need a diversity term, not just a variance band."*

**This is the adaptive-depth mechanism [INFERENCE].** Read strictly, WP-03 is a **two-level compute-allocation policy**: a cheap mechanical path (lookup table, zero thought-tokens) inside a learned envelope, and an expensive path (full thought) outside it. That is adaptive depth with a *learned, revisable* boundary. For Tripartite-LFM it is the natural fit to the hardware-centric mind: the routing decision for "which hardware route produces what is wanted" is exactly a deadband question (is the observed state inside the envelope where route A was validated?), and the "seize" event is exactly the moment to escalate to a more expensive route or a different one. The **sticky** property also matters: after a breach, the envelope has changed, so the model should not silently return to the cheap path.

### 6.3 WP-04 — The JEPA Latent Grid

**[V]** Claim: *"A tiny JEPA can live **inside** a cell grid — each cell holding its own latent and predicting its own future — and the valuable part is not the prediction quality but the **ceremony**: predictions registered and sealed before runs, receipts that fail closed, and honest FAIL as a valid verdict."*

**Mechanism [V]:**
- *"The text-rendering cell grid **is** the latent space. Each cell holds a 4-dim latent; a tiny per-cell world model (4×4 context encoder + predictor, EMA target τ=0.999, clipped SGD) predicts its latent future."*
- *"A Perona-Malik **anisotropic mesh** diffuses prediction-surprise across the grid — energy flows along edges, pools in flat regions, and is never minted nor destroyed (conservation receipted)."*
- Ceremony: (1) **Pre-registration** — *"claims are written and sealed (masked self-hash + mtime binding) before any run"*; (2) **Stone receipts** — *"every run emits a verify-chain; the CLI exits 0 only if everything re-hashes. Same seed ⇒ byte-identical receipts"*; (3) **Honest FAIL** — *"a failed claim is a **published result** with root-cause analysis, not a hidden embarrassment."*

**Evidence (wave 49) [V]:** EMA stationarity 1.07e-4 PASS; determinism byte-exact across runs PASS; mesh energy conserved to 1.2e-8 relative with strict variance contraction PASS; and then — **learning claim, anomaly claim, fault-injection claim — honest FAIL each**, with root causes ("the world was too easy, mean-surprise diluted the signal, flat-loss fault injection taught nothing"). By wave 11: 11 registered rounds, 24/31 claims sealed in round 11, *"the FAILs are on the README, not in a drawer."*

**Limits [V]:** *"A 16×16 wave field with a bouncing ball is a toy… Anisotropic diffusion with λ=0.2 sits inside the stability bound — push λ and the receipts fail closed (by design)."*

**Why it matters for the hardware-centric mind [INFERENCE].** Two things, and the second is the valuable one. First, the *architecture* (per-cell latents, per-cell predictor, surprise diffusing through a mesh with a conserved quantity) is a plausible substrate for "a model that knows its own instance": each cell of the grid is a locality (a device, a route, a workload class) with its own latent and its own short-horizon predictor, and the mesh is how surprise moves between adjacent capabilities. Second, and much more important for a research program: **the ceremony is transferable and the prediction is not.** The paper says so itself: *"the valuable part is not the prediction quality but the ceremony."* Pre-registration + fail-closed receipts + honest FAIL is a complete discipline for a hardware-centric mind that must not fool itself about which route is better. That is a reusable method with a measured failure taxonomy ("easy world / diluted signal / flat loss") that applies to any experiment about routing.

### 6.4 WP-12 — The Band Law

**[V]** Claim: *"The fleet derived the same mechanism three times without noticing… The law is `decide(x, R) = (x inside R) ? REST : ESCALATE`. REST means zero thought-ops; ESCALATE opens the expensive path."*

**The three derivations [V]:**
- **Surface A (madlibs-jev).** Coherence inside a band learned from prior same-shape runs ⇒ word-smith skipped entirely, prior words replayed with a light morph; outside ⇒ word-smith re-opens; **no similar prior at all ⇒ a third verdict, OPEN**: *"with no region there is nothing to rest against; the surface must observe."*
- **Surface B (purpose-loops).** Before spending an op, predict marginal purpose-per-op; under the floor, pause. *"The inversion is the clue the derivation missed: purpose-loops' region is not a band around observed behavior but a **value floor** — rest while predicted value is under the floor, spend the moment value appears."*
- **Surface C (reflex-router, atlas lane).** Consecutive outside-band observations escalate severity instead of re-waking from zero. **"This surface is cited, not proven here."** **[V]**

**The formal content [V]:**
- `decide(x, R)` — REST iff x inside R; ESCALATE otherwise; **OPEN when R is null**.
- `regionTwoSided(priors, {k, floor, singleHalf})` — the deviation band: **mean ± max(floor, k·sd)**, mirrored from the engine's `bandFor` (n=0 → null; n=1 → ±singleHalf; learned bands override). **Ends inclusive** — a value exactly at the band edge is still expected behavior.
- `regionOneSided(deadband)` — the value floor `[0, deadband)`. **Upper end exclusive**: `marginal === deadband` already spends.
- *"The boundary convention is **declared by the region** (`hiInclusive`), not hardcoded per surface — one comparator, two conventions, each region carrying its own semantics."* And the honest record of the one bug this caused: the first draft *"stored the deadband but built the region from [0, ∞), which made x = 0 REST and x = deadband REST — both wrong. The proof tests caught it before any receipt carried it."*

**The proofs [V]:**
- *Surface A:* `madlibs-jev/tests/band-law.test.mjs` rebuilds each of the 10 real runs' bands exactly as the engine saw them at append time and asserts the unified comparator reproduces every decision — **10/10 decisions reproduced**; band bounds **byte-match** the receipted 4-decimal bounds; plus a **200-case property test** against `bandFor` on seeded prior arrays (n=0..5, learned overrides mixed in), branch-identical.
- *Surface B:* a **byte-identical vendored copy** of the canonical module (sha256 `1e3cb4d2df1677f4461e8744615b8617898f96fc84108b2241ce50ead0f4f318`, pinned in a test, drift fails CI), then proves the comparator reproduces **every receipted gate decision in both demo ledgers** — main (3 goes at marginals 1, 0.010101, 0.014925 + 1 pause at marginal 0) and control (3 goes at 1, 0.010101, 0.010101), **7/7**, *"with the deadband read from each ledger's own `loop.open` receipt (0.005), not from memory."*
- *Control rungs:* `mismatches: 0` over the ledger as a CI gate; battery 41/41; and the negative control's cost curve pinned at 99 → 99 → 99.

**Interpretation offered by the paper [V]:** *"the band's novelty-dispersion floor (WP-03's limit, 'deadbands need a diversity term') is the same region idea applied to the band's own training data — refuse to learn a band from collapsed evidence."* And: *"a region is a pre-registered expectation about observations, and the seal discipline… is what keeps a region honest."*

**Limits [V]:** *"Three surfaces, but surface C is cited-only… Regions are 1-D and static: a correlated surprise still reads as several separate breaches, and multi-dimensional regions are unbuilt. **REST is not inaction:** on surface A the mechanical replay still *acts* — the law gates thought-ops, not motion… Finally, the unification is post-hoc: it explains three derivations and prevents a fourth, but it was derived from working code, not before it."*

**Why this is the single most directly reusable formal object in the corpus for Tripartite-LFM [INFERENCE].** It is a **decision function with an explicit null case**, and the null case is the interesting one: **OPEN — with no priors yet, do not rest, do not escalate, observe.** That is a formal statement of the bootstrap problem from §3: a model that has no instance-knowledge yet cannot take the cheap path, and must spend to acquire priors. Any architecture for a hardware-centric mind needs this third state, and most designs that copy "deadband" from WP-03 alone will get it wrong by having only two states. The second thing worth stealing is the **declared boundary convention per region** (inclusive vs exclusive stated in the data, not in the comparator) — a small but real design lesson for anything with a threshold.

---


## 7. Which of these are genuinely rigorous, and which are essays?

Blunt classification. "Rigorous" here means: there is a statement whose truth is argued, the argument can be checked by a reader, and the numbers are produced by code that is identified.

### 7.1 Would survive peer review (with normal revisions)

**Tier 1 — real mathematics, publishable as short papers/notes.**
1. **`plato-papers/series/3-the-shape-of-a-network.md`** — "One Network, Many Costumes." Theorem 1 (unique balanced rescaling; strict convexity + coercivity, uniqueness) and Proposition 2 (cross-ratio invariance, with the converse) are short, correct, and *useful*, and the demonstrations carry controls that fail where they should (tanh/SiLU controls correctly show the rescaling is no longer function-preserving). This is the paper that most cleanly makes the case that **a network has a symmetry group, and the quotient has a canonical representative**. For a native neural model this is directly load-bearing. The only real weakness: no external referee, and the registry recipe is engineering rather than theory.
2. **`plato-papers/series/1-dodecahedral-rooms.md`** — "Dodecahedral Rooms." Theorem 2 (worst-case turn error ≤ √5·s) with a proved bound, Proposition 3 (the volume-covering lower bound no code can beat), and — the mark of serious work — a **decomposition of the 1.156× gap** into four named factors, with the third one identified as recoverable waste ("we found it by writing this table"). Plus honest negatives (mean error is *worse* at 16 bits; "smallest three" wins on a boat that only rolls about upright; the code costs 1.7 MB of table and 250 ns to write). A reviewer would ask for the outside-reviewer line and for the "we did not find this used as a code, and we did not search exhaustively" claim to be qualified — the authors already qualify it.
3. **`plato-papers/series/2-golden-cells.md`** — "Golden Cells." Lemma 1 (signs decidable with integers) and Theorem 2 (the address depends only on the direction, so *every* conforming program agrees) are the cleanest statement of the "exactness buys cross-machine agreement" idea anywhere in the corpus; Theorem 4 (cell-size ratio → (R/d)³) is a genuinely nice asymptotic. The float-disagreement table (0.01% at 12 cuts → **46% at 24 cuts**) is the empirical payload.
4. **`plato-papers/series/5-clock-and-thrust.md`** — "The Clock and the Thrust." Theorems 1 and 3 with Propositions 4 and 5 and Corollary 6 (the blind thrust is exactly the collision-course thrust) is a complete, self-contained observability analysis with the right scope limits. The three-worlds-one-view table is the cleanest illustration in the corpus of "what is convention vs what is real."
5. **`plato-papers/series/7-it-must-show.md`** — "It Must Show to Teach." Theorem 1, Corollary 3 (*you can find its distance iff it can tell you manoeuvred* — a genuinely elegant symmetry), and Theorem 4 (s·d = 1 + O(ε), a Cramér–Rao/detectability trade) are publishable-quality, with the dragonfly/motion-camouflage connection as a striking corollary.
6. **`plato-papers/series/8-the-best-push.md`** — "The Best Push." Theorems 3–6 with the Boggio/positive-kernel argument and the oscillation-kernel positive-definiteness step for Theorem 6, plus the **conjecture** (reversals = m+1−k) explicitly labelled as a conjecture and supported by 21/21 cases, 6,300 climbs with only 7 dissenters, and a knot-based check in 30-digit arithmetic. Peer review here means the AI-authored Theorem 6 must be human-verified; the paper says so itself.
7. **`plato-papers/series/6-one-principle.md`** — "One Principle, Five Places." Proposition 1/2 plus the table that unifies papers 1–5, demonstrated by an 11-byte/second boat log where three different worlds produce **byte-identical** logs until the engine pushes. As a synthesis paper this is the most valuable thing in the corpus for design purposes, even though each lemma is elementary.
8. **`quilt-whitepapers/WP-12-band-law.md`** — "The Band Law." This is the one quilt paper with a **proof**, and the proof is checkable: 10/10 and 7/7 reproduced decisions against real ledgers, byte-match on band bounds, a 200-case property test, a sha256-pinned vendored copy with drift-fails-CI, and CI-pinned control rungs. It is a small formal result (one comparator, two region families, one explicit boundary convention, one named null case) with real evidence attached.

### 7.2 Rigorous in method, thin in content
- **`plato-papers/golden-geometry-paper.md`** — "What the Icosahedron Is Good For." The *method* is exemplary (16 claims, each tested, each with a verdict; every number printed by a script; negative results kept: "Weights have no neighbours", "Quasicrystal removes aliasing — False", "Six dimensions into three — False in general"; a plain statement of the exactness/compactness price in §7). But it is a survey of results proved elsewhere in the series, and its own headline "E8 for storing weights" gains 0.099 vs 0.117 error with **no accuracy gain** (96.2% vs 96.6%). Read it as an honest negative-results report.
- **`plato-papers/relationships-first-paper.md`** — "Relationships First." The cross-ratio invariance result, the relative-zoom table, and the three-places-one-idea synthesis are strong; the recipe at the end is the most portable idea in the corpus. But each proof lives in the series papers (it says so: *"Where they differ from the series, the series is newer"*).
- **`quilt-whitepapers/WP-04-jepa-latent-grid.md`** — rigorous *method* (pre-registration, seal, fail-closed receipts, honest FAIL, a published failure taxonomy) on a toy domain, with the paper stating the domain's ceiling is low. Its value is the discipline, not the architecture.

### 7.3 Essays / engineering reports — would not survive peer review as research contributions
- **`papers/semantic-compiler.md`** and **`papers/compiled-agency.md`** — architecture essays using compiler vocabulary without compiler semantics. No types, no grammar, no semantic preservation conditions on the four proposed optimization passes, no determinism argument, and an inconsistent IR field set across the two papers (§1.1 above). Genuinely useful as design narrative; not research.
- **`papers/bootstrap-bomb.md`** — a narrative. The growth rule is the one real idea; the "explosion" is asserted and its "automatic" nature is contradicted by the paper's own mandatory ordering.
- **`papers/2026-05-03-counting-before-flowing.md`** — an essay with real number theory attached to a claim it does not support. The Pell/Dirichlet content is correct; the transfer to "therefore agents should use ℤ^n×ℚ^m" is rhetoric, and the paper never confronts LLM sampling drift, which is the actual source of the drift it invokes. Its best sentence is the negative one ("not a limitation, this is a discipline"). It is also, notably, **superseded by the same author's later series**, which reframes the goal as cross-machine agreement rather than drift-freedom.
- **`plato-papers/constraint-theory-paper.md`** — a specification with notation, no theorem, no proofs, and a headline "simulation proof" (0/50 vs 50/50) that **appears nowhere in the body**. Over-claims in the abstract, under-claims in §6.
- **`plato-papers/mycorrhizal-fleet-paper.md`** — a competent engineering report: git-as-transport, trust decay/propagation/aggregation/locks are all specified with formulas, the DCS 7-phase cycle is concrete, the production lessons are concrete. But no experiment is shown for the 5.88× specialist ratio, and the routing law's parameters (λ, the 0.5+0.5r_success shape) are unjustified. It is a *design document with equations*, not a paper.
- **`quilt-whitepapers` WP-01, WP-02, WP-05, WP-06, WP-07, WP-08, WP-09, WP-10, WP-11** — **all nine are engineering reports / doctrine notes, not research.** Their standard is the repo's own: Claim → Mechanism → Evidence → Bones → Limits, with receipts. That standard is genuinely good practice and the receipts make most claims *auditable*, which is more than most whitepapers achieve. But WP-07 ("the Jig Law"), WP-10 ("the Fleet"), and WP-11 ("Beyond the Horizon") are pure doctrine and roadmap. WP-08 is the strongest of them because it has a *negative control* and a *measured cost curve* and a *preserved honest failure* (unbounded re-compilation is anti-RSI) — but it is one task shape, three topics, no external baseline, and operation counts as the currency. WP-02 and WP-06 are frankly the weakest: their central claims (a non-parametric field that "deforms" with judging; quantum-certified fairness as a collaboration device) are asserted, not measured.

### 7.4 Overall verdict
- **Real mathematics, unreviewed:** the eight `plato-papers/series/` papers and, in a different register, WP-12. Roughly a dozen proved statements plus one open conjecture. This is a genuine, publishable body of work — short papers, workshop-note register, with the standard of "correct, useful, and honestly bounded" rather than "novel and deep."
- **Specification with notation:** constraint-theory-paper, mycorrhizal-fleet-paper.
- **Essays:** everything in `papers/`, plus WP-01/02/05/06/07/09/10/11.
- **The single most important structural observation about the corpus:** it contains **two incompatible accounts of what drift is** — `papers/` says drift is representation error and must be eliminated by discreteness; `plato-papers/series/` says drift is negligible and what actually matters is agreement between machines, achievable by exactness *in the right places* (address, canonical form, decision boundaries) and *not* in others (weights). A design that follows the first will chase a phantom; a design that follows the second has a working plan.

---

## 8. What this means for Tripartite-LFM (three inferences)

**[INFERENCE throughout, anchored to quoted material above.]**

1. **The hardware-centric mind should be built for cross-instance agreement, not for drift-freedom.** Take `golden-geometry-paper.md` §7 verbatim ("Drift is seldom the reason to want exactness. *Agreement between machines* is.") and series/2's Theorem 2 (an address that depends only on the direction, so every conforming program agrees). The design implication: the *decision surfaces* of the hardware-centric mind — which route, which precision, which addressing — should be **exactly specified and reproducibly computed**, while the *weights and continuous internals* stay whatever they need to be. This is also the sharpest correction to the `papers/` corpus, and it comes from the same author.
2. **The application-centric mind needs a purpose ledger with a measurable stop condition, and its own compiler needs a deadband.** WP-08's failure mode (recompiling every iteration made things *worse*: 679→655→693) is the single most transferable warning in the corpus for anyone building a self-improving loop. The lesson is not "don't recompile" but "**the compiler is itself subject to the deadband**" — WP-03's law applied to the loop's own compiler, which is exactly what turned 679→655→693 into 679→653→646.
3. **The user-centric mind needs the third verdict.** Everything in the corpus that presents a deadband presents *two* states (rest / escalate). WP-12 adds OPEN — no priors yet, so you must observe. For a model presenting to a human or another agent, the OPEN state is the one that is most often wrong in practice: the temptation is to rest on the cheap path when the system's priors about *this* user are empty. The design rule that follows: **never take the cheap path on a state you have no priors for; spend to acquire priors, then freeze.**
4. **A cross-cutting caution.** The whole corpus is markedly better at *how to verify* than at *what is true*. WP-12's proof is a proof about **decision consistency with a ledger**, not about correctness of decisions. The series papers prove bounds, not usefulness. A Tripartite-LFM design should borrow the verification apparatus wholesale (pre-registration, receipts, negative controls, honest FAIL, byte-pinned vendored modules, control rungs) and be suspicious of the corpus's habit of treating a verified mechanism as a valuable one.

---

## 9. Unknowns / risks

- **[UNVERIFIED]** All `papers/` empirical claims (185M room-qps, the crates.io detours, the 880:1 ratio, 5.88×, the 0/50 vs 50/50 deadband simulation, 11,000+ tiles) were not verified against code or logs. I confirmed only that `ct-demo`, `plato-afterlife` and `constraint-theory-core` exist on crates.io (**[V]**, crates.io API, 2026-12-28).
- **[UNVERIFIED]** Whether the `plato-papers` claims about `plato-tile-spec::Tile`, `flux-trust`, `plato-dcs`, etc. correspond to real crates with the stated test counts. The `plato-papers` repo contains its own experiment scripts (`golden/`, `series/experiments/`, `relative/`) but I did not execute them.
- **[UNVERIFIED]** Whether the numbers in the `series/` papers reproduce. The papers print them from scripts I did not run (the authors state runtime: `golden/run.sh` ≈ 5 min on two cores).
- **[UNVERIFIED]** Series Theorem 6 (paper 8) — the paper states no human mathematician has read it.
- **Not read:** `plato-papers/demo/`, `series/playtests/` (11 tester implementations), `quilt-whitepapers/playable/WP-12/`, and the other two `plato-papers` founding files' supporting `golden/` and `relative/` Python. The playtests directory likely contains the most practically informative material and is the natural next target.
- **Risk of mis-mapping:** the three repos describe at least four partly-overlapping architectures (`papers/` = Cocapn/Oracle1; `plato-papers` = PLATO/fleet of 9; `quilt-whitepapers` = the quilt/wave fleet). I mapped them by content, not by any authoritative cross-reference; `constraint-theory-paper.md` and `semantic-compiler.md` use "PLATO" and "tile" differently (`semantic-compiler.md`'s tile has `question`/`answer`/`confidence`/`reinforcement_count`; `constraint-theory-paper.md`'s tile has `id`/`domain`/`status`/`content`/`weight`/`belief`/`tags`). **These are not the same tile type and the papers do not reconcile them.** [V]
- **Factual correction worth recording:** `papers/2026-05-03-counting-before-flowing.md` §2 argues that floats "are rational approximations" to irrationals and that therefore *any* measurement of a continuous quantity is a perturbation; but §6 simultaneously prescribes rationals for continuous quantities, which is the same approximation under a different name. The argument does not distinguish "the representation is exact-as-a-rational" from "the measurement is noisy." [V + INFERENCE]

---

## 10. Suggested next step

Read the **`plato-papers/series/playtests/`** directory (11 tester implementations: atlas, blackbox, buoys, drone, firmware, gimbal, microscope, registry, robot, thruster, whales) plus `series/experiments/`. That is where the corpus's claims meet hostile implementers, and it is the only place likely to contain either (a) independent reproduction of the proved bounds, or (b) concrete failures that would sharpen the Tripartite-LFM design decisions above. If that is out of scope, the second-most-valuable target is `quilt-whitepapers/playable/WP-12/` (the "playable twin" convention) to see whether the Band Law's comparator survives a reader perturbing it.

---

*Compiled 2026-12-28 by read-only inspection of `SuperInstance/papers`, `SuperInstance/plato-papers`, `SuperInstance/quilt-whitepapers`, and `SuperInstance/synesis`. No repository content was modified.*

