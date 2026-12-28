# Tripartite-LFM — what would make this genuinely new? (v2)

You are helping design a system that does not exist yet. Be concrete, be willing to be wrong, and
prioritize what would be genuinely new over what is merely plausible. Prefer three deep ideas to ten
shallow ones. Do not flatter the design. If a part of it is wrong, say where.

## The idea

A single native neural model containing three "minds" inside one forward pass, sharing one trunk:

1. **HARDWARE-CENTRIC** — grows knowledge of the instance it resides on (a Jetson AGX Thor, a cloud
   server, an edge device, a workstation partition) and learns which hardware routes produce what is
   wanted most effectively and efficiently.
2. **APPLICATION-CENTRIC** — the reason for its loop: the application's purpose and goal. The code's
   logic gets more effective at doing its job.
3. **USER-CENTRIC** — who it is presenting to: a human or another agent. Output becomes custom-fit. If
   the consumer is an agent, emit exactly what it needs. If a human with a preferred manner of
   speaking, the first attempt gets better.

These are mnemonics for hardware / application / user. They are **not** three content experts. The
current design treats them as three *objectives* sharing one trunk, each with private recurrent state
the others cannot read. The falsifiable criterion: if ablating one mind's private state degrades only
its own objective, the separation is real; if ablating one degrades all three, the minds have collapsed
into one mind with three heads, and the honest move is to say so and simplify.

## What is already measured (treat as established)

- Backbone: LFM3-style tri-hybrid, 24 layers = 13 gated short convolutions (k=7) + 5 sliding-window
  attention (window 256) + 6 global GQA anchors. Global attention share ~25%, because recall — not
  perplexity — determines the optimal mix.
- Hardware: Jetson AGX Thor, sm_110a, 128 GB LPDDR5X at 273 GB/s, NVFP4 dense 1035 TFLOPS.
  **Precision is not a lever:** 0 of 27 within-size pairs showed an accuracy change, and 4-bit ran
  1.3–1.5x SLOWER than 16-bit for small models because the decision path is not matmul-bound.
  Decode is bandwidth-bound: ~60 tok/s with 8B resident.
- **Experts are substitutable, not specialized:** quantization changes 0.53 of 8 selected experts per
  token, yet replaying exactly those routes at full precision reproduces only 2.7% of the quality loss.
  This is why the three minds are objectives, not experts.
- The training corpus is tiny: ~70,000 interaction records and 61,168 knowledge tiles. Any router must
  be trained unsupervised; expert bodies stay frozen or LoRA-only.
- All three supervision signals exist at runtime without human labelling: the machine measures its own
  cost, the loop produces an outcome, and the consumer's behaviour is observable.
- The external harness being compiled has a hard boolean veto and still ships the strongest branch's
  output when consensus is not reached.

## What the existing literature and codebase already established

- **Predictive attestation.** The corpus already defines a calibration deficit under a strictly proper
  scoring rule: `d_j = E[S(F_j, X_j)] − min_F E[S(F, X)]` with S = Brier or Murphy. Each mind can be
  treated as a forecaster scored on realised outcomes. Untested against any model.
- **A tile algebra with proofs.** Tiles are `(I, O, f, c, τ)`; sequential composition multiplies
  confidence, parallel averages it, `min(cᵢ) ≤ ∏cᵢ ≤ max(cᵢ)`, and zone gating is monotonic (GREEN
  ≥0.90, YELLOW 0.75–0.90, RED <0.75). Constraint strengthening `C(T₁;T₂) ⊆ C(T₁) ∩ C(T₂)` says no
  component may expand what another permits. Two individually safe tiles can compose into an unsafe
  one (round-then-multiply vs multiply-then-round: 3.14159 → 314 vs 314.16).
- **The private-state question is already pre-registered and unrun.** One pre-registration tests whether
  a governor's behaviour is a function of its stock state alone (sufficiency) or depends on path
  (existence), with deliberately asymmetric kill rules. Another tests whether two boards with
  bit-identical final weights but different trajectories behave measurably differently, with the
  difference predicted by the ledger alone. Neither has been run. A related measured result: path
  dependence "appears to scale with the richness of the carried state" (40–85 pp for a rich ledger vs
  ~10–25 pp for a threshold) and "washes out under aggregation".
- **A deadband with three verdicts, not two:** `decide(x,R) = (x inside R) ? REST : ESCALATE`, and
  **OPEN when R is null** — no priors yet, so observe rather than rest.
- **A measured warning about self-improvement:** a purpose-loop that recompiled every iteration got
  *worse* (679→655→693) until the deadband law was applied to its own compiler (679→653→646).
  Unbounded re-compilation is anti-RSI.
- **Exact arithmetic results.** An int64 fixed-point lattice trainer is bit-identical across five
  devices and two ISAs (same checksum, identical refusal counts), while the fp32 arm is not. The
  optimizer's second moment needs ~16 more fractional bits than the weights it serves. Lattice
  training has a representability floor rather than divergence. Exact rationals are unusable as a
  training substrate (denominator digits reach 9,164 in one forward pass) and remain a verification
  substrate. **int64 matmul does not exist in torch CUDA and float64 sqrt is not bit-exact CPU↔CUDA,
  so a GPU port of exact training is currently a measured NO-GO.**
- **No loss function exists anywhere in the corpus.** The distillation pipeline it describes has stub
  training bodies, a placeholder `finalLoss: 0`, a hard-coded `accuracy: 0.95`, and no logit path. It
  claims knowledge distillation but specifies only supervised fine-tuning on transcripts.
- **Across executed pre-registrations, measurement claims mostly survive and mechanism-generalisation
  claims mostly die.**

## What we want from you

1. **What would make this genuinely new** — not a better mixture-of-experts, not a better agent
   framework, but something that could not exist before these three objectives share one forward
   pass? Name the capability and say what it lets someone do that they cannot do today.
2. **Design the loss.** This is the thing nobody has specified. Three objectives — measured cost, loop
   outcome, consumption behaviour — on one trunk, ideally scored under strictly proper rules so that
   confidence cannot be gamed. What is the objective, what are the terms, what is the gradient path,
   and how do you stop the three from collapsing into one? If you think a single scalar loss is the
   wrong shape, propose the alternative and say why.
3. **What does each mind actually LEARN**, concretely — the training signal, the state it accumulates,
   how it improves, and how you would know it improved? If the answer for one of them is "nothing
   measurable", say so plainly.
4. **What real-world situations break this?** Consider: the instance changes under it (thermal
   throttling, a partition resized, a network dropping); the purpose changes mid-loop; the audience
   turns out to be a different agent than assumed; an adversarial user; a long deployment that must not
   regress. For each, name the mechanism that handles it, or admit there is none.
5. **What must stay outside the weights, and why?** Include anything you believe we are wrongly
   planning to compile.
6. **The strongest objection to the whole idea.** Do not soften it. If the honest verdict is that this
   should be one mind with three heads, or three separate small models, or nothing at all, say so.

Where you propose a mechanism, give its shape: what is the input, what is the output, what is the loss
or the invariant, and what measurement would falsify it. Be specific enough that an engineer could build
it and a referee could kill it.