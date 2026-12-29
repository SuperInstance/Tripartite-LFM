# Claim survival ledger — paper-derived claims in TRIPARTITE-LFM-VISION.md §2

**Purpose.** The paper corpus was over-weighted relative to the working repositories. This ledger
recorded, for every paper-derived claim standing in §2, what would confirm it against code and what
would kill it. The code scouts have now landed, so the table below carries the verdict rather than the
prediction, and §2 of the vision document has been revised to match.

**Status key.** `HOLDS` — confirmed against code. `NARROWS` — true, but must be restated more
narrowly. `DIES` — contradicted by code. `UNCLAIMED` — no repository implements it; the claim is a
proposal with no prior art, which is a stronger position than a claim that collides with existing code.

**Source type.** *sketch* = `SuperInstance-papers` / `plato-papers` / `quilt-whitepapers` design
documents. *working* = a repository with real commits, experiments or CI.

**Evidence.** `research/compile-lineage.md`, `research/sunset-ecosystem.md`,
`research/tripartite-lineage.md`, and — for §2.0 and §2.4 — direct verification against a local copy
of `synesis`. Line numbers are the scouts'; every one is traceable to a committed report or to the
source file named.

---

## Outcomes

| # | Claim in §2 | Verdict | What the code actually says | Evidence |
|---|---|---|---|---|
| 2.0 | *(new)* The harness has behaviour worth compiling | **DIES** | `synesis`'s three agents never call a model; `ConsensusEngine::run` has no call site; `Council` is `#[allow(dead_code)]`; the CLI returns constants; the workspace does not build. The whole Rust lineage agrees: zero model calls, zero loss functions, zero training loops, not one learned parameter | `pathos.rs:28-33, 84-92`; `logos.rs:22-27, 374-394`; `ethos.rs:182-184, 374-378`; `council.rs:158`; `ask.rs:157-172`; `Cargo.toml:98`; `tripartite-lineage.md` §6 |
| 2.1 | The three minds are forecasters scored under a strictly proper rule | **UNCLAIMED** | Nothing in the estate scores a forecast against an outcome. The consensus is a **weighted sum of self-reported confidences**, not a calibration measurement: no mind forecasts before acting, and no outcome is ever scored against one | `ask.rs:166-171`; `logos.rs:397-430`; `agents/mod.rs:8-46` |
| 2.2 | Private state is already in weight form (Hebbian, decay `e^(−λt)`) | **NARROWS** | Hebbian weight graphs exist in code; every implementation decays **linearly**, not exponentially. The Rust lineage has none at all — its only "weights" are hand-written constants and its only `update()` is a no-op | `flux-tensor-midi/hebbian_layer.py:708-709, 767-774, 880-884`; `papers/simulations/meta/plasticity.py:115-127`; `sunset-ecosystem/swarm/hebbian_mesh.py:44-48` |
| 2.3 | The hardware mind needs no global clock | **UNCLAIMED, with prose prior art** | No implementation of origin-relative frames or the cycle constraint. The closest thing in the estate is `tripartite-room`'s TSC-cycle formulation, which sidesteps wall-clock entirely, paired with a rate-based EMA at `α = 0.001` — prose, but the only implementation-shaped prior art §2.3 has | `tripartite-room/TRIPARTITE-ROOM-ARCHITECTURE.md:301-305, 369-374` |
| 2.4 | The corpus already supplies the cost model and the L0–L3 ladder | **NARROWS — and our first pass was wrong** | A frozen cost model exists (`sunset-ecosystem`'s ethos scorer) and a real ladder exists (`open-mind`); neither fits anything. **`synesis` does have a real hardware layer**, in `crates/synesis-models/src/hardware.rs`: real detection (`sysinfo`, `nvidia-smi`, `rocm-smi`, Apple, Intel) and an explicit tier ladder. It is wired to nothing that decides, and it compiles — the `privox` breakage is confined to three other crates | `synesis-models/src/hardware.rs:38-46, 147, 276-375`; `ethos/trinity_connection.py:143-147, 68-76, 111-124`; `openmind/muscle.py:201-273, 151-197`; `agents/ethos.rs:337, 356, 458` |
| 2.5 | The observe→induce→crystallise→route loop is what compiles | **NARROWS** | The loop is real in `zeroclaw-arena`, but induction is Monte-Carlo statistics and `open-mind`'s routing half never consults its own compiled artefact | `zeroclaw-arena/experiments/tile_compiler.py:208-217, 525-560`; `compiled-policy-c/compiled_policy.h:27-40` |
| 2.6 | The corpus has never run its own pipeline | **NARROWS — and it was the most fragile claim** | True of the distillation pipeline and of the **entire Rust lineage** (zero loss functions, zero training loops). False of the estate: `agent-world` trains a behaviour-cloning student with a real cross-entropy loss and 0.951 held-out agreement — outside the tripartite lineage | `agent-world/gym/agent_world_gym/student.py:149-159, 204, 225`; `NOTES.md:615-618`; `tripartite-lineage.md` §6 |
| 2.7 | The private-state ablation is pre-registered and unrun | **HOLDS** | Unchanged. Nothing runs the pre-registrations; no `RB1/`, no freeze log, no `score.py` | `constraint-native-papers` |
| 2.8 | Budget / law / floor with a refusal stream makes three minds commensurable | **NARROWS** | Vocabulary is real, the law is absent, and no refusal stream exists. The nearest artefact is a destructive-action confirmation gate | `sunset-ecosystem/logos/intent_protocol.py:19-25` |
| 2.9 | The band law's OPEN verdict is the one designs get wrong | **UNCLAIMED, and the most portable** | Every threshold in the estate is a constant with no null branch; nothing distinguishes *no priors* from *low confidence*. The Rust lineage's three-verdict enum and the TS engine's three-way outcome are unrelated — do not confuse them | `open-mind`, `sunset-ecosystem`, `synesis` thresholds; `consensus/mod.rs:556-560` |
| 2.10 | Exactness buys cross-machine agreement, not drift-freedom | **HOLDS** | The measurements stand. The estate's one deployed exact artefact agrees with the rule: exactness in addresses and boundaries, not weights | `papers/09-exact-training`; `compiled-policy-c/compiled_policy.h:27-40` |
| 2.11 | The triad vocabulary is not in the corpus | **NARROWS, as predicted** | Absent from the papers, pervasive in code — but as *scores and documents*, never as three minds with separate decision rights. Three minds with decision rights is new work | `sunset-ecosystem/{ethos,pathos,logos}/trinity_connection.py`; `sunset/trinity_scorer.py:23`; `engine-ensign/tripartite/*.md`; `agents/mod.rs:8-46` |
| 2.12 | Four conservation laws share γ, and `C = log₂(3)` is entailed by the alphabet | **HOLDS, and worsens** | Three different meanings of γ and three of η live in the code; the 1.283 constant is a regression over ecosystem statistics; `lau-agent-lifecycle`'s "conservation" is a monotonicity predicate with vacuously verified adjunctions | `sunset-ecosystem` `lessons/03`, `lessons/17`, `README.md:1128`; `conservation-languages/README.md`; `lau-agent-lifecycle/src/lib.rs:648-663, 786-789, 990-992` |
| 2.13 | Frozen weights are δ = 0, so a compiled model needs a live channel | **HOLDS, with three witnesses** | `agent-world` retrains its student; `compiled-policy-c` is exactly frozen; `frozen-model-rl` learns constraint weights instead of model weights; `nerve/room_grid.py` is a 3.4K-parameter forward-only MLP that nothing connects to the three minds | `compiled-policy-c/compiled_policy.h:27-40`; `frozen-model-rl`; `sunset-ecosystem/nerve/room_grid.py:117-129` |
| 2.14 | *(new)* Our own runtime-wiring assumptions | **DIES** | `open-mind`'s compiled output is never consumed by the interpreter; `engine-ensign`'s firmware cannot link as committed | `compile-lineage.md` §1.7, §4.2 |
| 2.15 | *(new)* What the Rust lineage is worth | **finding, not a claim** | The lineage contributes a portable agent contract, a prompt contract, one consensus algorithm, a real hardware tier layer, `tripartite-room`'s folding order — the only parameterisable hardware-mind update rule in the estate — and `baton-system`'s protocol skeleton. It contributes no learning of any kind | `tripartite-lineage.md` §6 |

---

## Expected outcomes, scored against what the scouts found

Recorded before the scouts reported, so the revision could not be rationalised after the fact.

1. **"§2.11 will narrow, not die."** — **Confirmed.** The triad is absent from the papers and pervasive
   in the code, and the narrowing has teeth: what exists is a *product of three scores*, not three
   minds. That makes the role-canon question answerable rather than open.

2. **"§2.6 is the most fragile claim and the most important."** — **Confirmed, and it broke.** The
   estate does contain a real loss function and training loop. §5's central claim has been rewritten:
   the unclaimed contribution is not *a* loss but the loss for compiling a harness.

3. **"§2.4 will likely be superseded by `synesis-manifests` tiering."** — **Partly confirmed, and our
   first scoring of this was wrong.** We initially recorded it as refuted, having read only
   `synesis-core/src/agents/*` — where the hardware checks are stubs reading an unpopulated manifest.
   The lineage sweep found the real thing in a different crate: `crates/synesis-models/src/hardware.rs`
   does real detection with an explicit tier ladder. The *tiering* half of the expectation holds — and the synesis sweep then found the repo it
   named, `synesis-manifests`, shipping a real per-device `jetson-orin-nano.json`. The *cost model*
   half does not hold: nothing fits anything, the agent that should use the detector does not, and the
   manifest and the check contradict each other.

4. **"§2.7, §2.8 and the `papers/09-exact-training` half of §2.10 should survive intact."** — **Two of
   three.** §2.7 and §2.10 survive; §2.8 narrows, because the refusal stream has no implementation at
   all and the "law" half of it is the same symbol collision §2.12 documents.

5. **"§2.1, §2.2, §2.3 and §2.13 are paper-only arguments with no code behind them."** — **Half wrong.**
   §2.2 has code (with linear rather than exponential decay) and §2.13 has three witnesses. §2.1 and
   §2.3 are genuinely paper-only — and §2.1 turns out to be the *strongest* claim in the set precisely
   because nothing implements it, so there is no prior art to collide with.

---

## What the Rust lineage sweep added

From `research/tripartite-lineage.md` §7, condensed. These are not ledger rows; they are corrections
to things we believed.

- **The code canon and the prose canon are the same.** `agents/mod.rs:8-46` puts Pathos on *"what the
  user truly wants"*, Logos on *"synthesize solutions"*, and Ethos on *"validating hardware
  constraints"* and *"checking thermal limits"*. The inversion is implemented, not a documentation
  accident. The vision document now adopts that canon.
- **There is one consensus algorithm in the Rust lineage, not two.** The standalone crate's
  `src/consensus.rs` and the monorepo's `consensus/mod.rs` are byte-identical in `src/`, differing
  only in genericity and `privox` plumbing. Our earlier note that the standalone crate held "a second,
  different implementation" was wrong on the math and right only on the type system.
- **`synesis` is a rename-and-rehome of the `tripartite-rs` monorepo** — five identical blob SHAs,
  and `tripartite-rs`'s own `Cargo.toml` already named `synesis` as the repository. Port from
  `synesis`; treat `tripartite-rs` as its history. The standalone-crate lineage was dropped in the move.
- **The nested standalone crate is dead code inside the monorepo** — not a workspace member, never
  built. The `tripartite-rs-archive` copy is the newer, maintained one.
- **`Equipment-Consensus-Engine` is complete but wired to nothing.** Ten domain-conditional weight
  profiles, keyword-matched adjustments, a strategy-table conflict resolver — and no LLM client, no
  `bin`, zero import sites in the org. Its PHP port is not faithful (it gates weighted voting at 0.7
  where the TS maps by conflict type first); the Ruby port is. Treat it as a design reference.
- **`baton-system` has the best protocol skeleton in the estate and no parameters.** Zero matches for
  `weight` or `parameter`; `REFLECT` / `PROMOTE` are declared and unimplemented. The protocol is worth
  inheriting; the parameter payload has to be built.
- **`tripartite-room`'s folding order is the highest-value unimplemented artefact** — a five-stage
  variance-stripping estimator over hardware timing with an EMA at `α = 0.001`. Prose, but the only
  place in this lineage where a hardware mind has an explicit, parameterisable, weight-shaped update
  rule.
- **Two of the estate's "triads" are not ours.** `tripartite-room`'s is Ground Truth / Constraint
  Satisfaction / Communication, and `trinity-marine-station`'s is a JEPA world model / ring buffer /
  LLM narrator. The latter is the only repo here with real inference — and its "world model" is an
  untrained identity matrix with a no-op `update()`. Do not let it contaminate the triad analysis; do
  steal its testing discipline.

---

## What the synesis sweep added

From `research/synesis-council.md` §7. The sweep built the workspace and ran both paths, so these are
measurements rather than readings.

- **It builds, once `privox` is supplied.** Upstream `SuperInstance/privox` exists — "PII/PHI
  redaction library for LLM pipelines (Rust)", `size: 0` — and its tree returns `Git Repository is
  empty` with status 409. With a shim built from the workspace's own `crates/synesis-privacy`,
  `cargo check --workspace` checks all six crates clean and `cargo test -p synesis-core --lib`
  passes **92 tests**. The blocker is packaging, not correctness.
- **The tests do not cover the interesting path.** All 24 `consensus::tests::*` call
  `engine.evaluate(...)` with mock `AgentOutput` values; **no test calls `ConsensusEngine::run`**.
  The algorithm is tested as a pure function over three floats while the plumbing that connects it to
  the agents is untested — which is exactly why the broken path survived.
- **Row 2.1's kill condition is met verbatim in `synesis`.** `pathos.rs:565` and `logos.rs:545` are
  `vote: None`, and grepping `synesis-core` for `forecast`, `Brier` or `calibrat` returns nothing.
- **Row 2.5 dies for `synesis`.** No pattern induction, no crystallisation, no specialist routing, no
  outcome recording, no re-weighting. What stands in its place is Pathos's keyword classifier and
  Logos's empty vault.
- **`synesis-manifests` is real, and it is the mechanism expectation 3 predicted**: per-device JSON
  with per-agent model recommendations and thermal limits, shipping `jetson-orin-nano.json`. The
  profile says 8 GB unified, 15 W and 85 °C — while Ethos's hardcoded check assumes 8192 MB, 30 W and
  45 °C, so the manifest and the check contradict each other. The schema has no fields for power mode,
  NPU scheduling or thermal derating, so an AGX Thor manifest must be authored rather than derived.
- **Row 2.13 takes a small qualification.** In `synesis` the weights are frozen constants, but the
  agents' confidences *do* vary with the input — so there is a live channel at the level of scalar
  confidences, with no learning rule anywhere to update it.
- **`synesis`'s Ethos blends two of our three minds**: hardware constraints *and* truth-checking *and*
  the veto, in one agent.
- **Provenance risk.** `privox` cannot be obtained from upstream at all, so anyone building `synesis`
  needs a private copy — a real risk for a project whose premise is to compile this harness.
- **What survives:** the triad vocabulary is pervasive in code; the weighted-aggregate-with-threshold
  mechanism is real, tested and configurable; the veto precedence is a genuine three-tier rule
  (veto → threshold → rounds) worth compiling; and the manifest/round/feedback loop is a clean protocol
  skeleton. **What does not:** any claim that `synesis` demonstrates a working three-mind consensus,
  that its Ethos gate is live in the consensus path, that its minds are models, that its hardware mind
  observes the machine, or that the harness runs at all as shipped.

---

## Still open

- **The role canon is settled by decision.** The estate's canon is Ethos = hardware,
  Logos = application, Pathos = user, and the vision document adopts it throughout; §2.11 records the
  change and the inverted mnemonic the document was first written against. `TRIPARTITE-LFM-DESIGN.md`
  (v0.1) uses Pathos / Logos / Ethos only as *synesis's* agent names — code-level identifiers — so no
  rename applies there, and its open question about the canon is answered by this decision. What
  remains unsettled is the veto's *home*: `sunset-ecosystem` puts it in Logos, `synesis` in Ethos, and
  §7 has to state this design's own.
- **All four sweeps have now reported.** `research/synesis-council.md` landed last and added the
  empirical proof behind row 2.0: built in an isolated copy with `privox` substituted — the upstream
  repository exists but is empty (HTTP 409) — the consensus path returns
  `Err(AgentError("No Logos response to verify"))` while the council path returns `Ok` with an
  aggregate of 0.7375, below the 0.85 threshold, so a *failed* consensus is returned to the caller as a
  success. It also established that the three confidences share no scale, that Pathos and Logos do not
  vote, and that the revision loop cannot revise because no agent reads `manifest.feedback`. No further
  sweeps are outstanding.
- `TRIPARTITE-LFM-DESIGN.md` (v0.1) still leans on the PLATO conservation law as a law. §2.12 shows
  it is a scaling relation over ecosystem statistics. The design doc's corrections table needs an
  entry.
- §3 architecture, §4 ablation criterion, §6 real-world situations, §8 precision, §9 external layer
  remain design proposals rather than corpus claims; §8's precision table should still be re-checked
  against the measured Thor results in `research/papers-engineering.md` §4.
