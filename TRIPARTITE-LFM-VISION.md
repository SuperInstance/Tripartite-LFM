# Tripartite-LFM — Reframe: three minds as objectives, not experts

**Status:** design proposal, 2026-12-28. Supersedes the 3+1 content-MoE framing in
`TRIPARTITE-LFM-DESIGN.md` §2.2. Written after the user explained that Pathos / Logos / Ethos are
mnemonics for hardware-centric, application-centric, and user-centric minds.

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

## 5. What would be genuinely new

A model that carries its own deployment context as first-class state. It knows what machine it is
on, why it is running, and who is reading — and it trades those against each other explicitly,
inside the forward pass.

Today those are three separate systems: a scheduler, a configuration, and a prompt. Each is blind
to the others. Compiled into one pass, the system can make a decision none of them can reach
alone — for example, degrade presentation fidelity to protect correctness when the instance
throttles, without a human having written that rule. That is the capability that does not exist
today, and it is the one worth building toward.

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
2. **The private-state ablation** (§4) on a small model. If three minds do not separate, stop
   building three minds.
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

- The deepinfra ideation panel did not run: every call returned **HTTP 402 Payment Required**,
  account-wide (verified against a small Llama, a mid Qwen, and Seed-2.0-pro). The prompt is saved
  at `research/ideation/prompt.md`; re-running it needs credit on the account, not a code change.
- The four paper-corpus scouts were still running when this was written; their findings belong in
  §2 and §5, which are where the estate's own theory would most change this design.
- The veto policy, role canon, and wire-format questions from v0.1 remain open. §7 answers the
  arbitration question; the other three still need a decision.

