# Claim survival ledger — paper-derived claims in TRIPARTITE-LFM-VISION.md §2

**Purpose.** The paper corpus was over-weighted relative to the working repositories. This ledger
recorded, for every paper-derived claim standing in §2, what would confirm it against code and what
would kill it. The code scouts have now landed, so the table below carries the verdict rather than the
prediction. §2 of the vision document has been revised to match.

**Status key.** `HOLDS` — confirmed against code. `NARROWS` — true, but must be restated more
narrowly. `DIES` — contradicted by code. `UNCLAIMED` — no repository implements it; the claim is a
proposal with no prior art, which is a stronger position than a claim that collides with existing code.

**Source type.** *sketch* = `SuperInstance-papers` / `plato-papers` / `quilt-whitepapers` design
documents. *working* = a repository with real commits, experiments or CI.

**Evidence.** `research/compile-lineage.md`, `research/sunset-ecosystem.md`, and — for §2.0 — direct
verification against a local copy of `synesis`. Line numbers below are the scouts'; every one is
traceable to a committed report or to the source file named.

---

## Outcomes

| # | Claim in §2 | Verdict | What the code actually says | Evidence |
|---|---|---|---|---|
| 2.0 | *(new)* The harness has behaviour worth compiling | **DIES** | `synesis`'s three agents never call a model; `ConsensusEngine::run` has no call site; `Council` is `#[allow(dead_code)]`; the CLI returns constants; the workspace does not build | `pathos.rs:28-33, 84-92`; `logos.rs:22-27, 374-394`; `ethos.rs:182-184, 374-378`; `council.rs:158`; `ask.rs:157-172`; `Cargo.toml:98` |
| 2.1 | The three minds are forecasters scored under a strictly proper rule | **UNCLAIMED** | Nothing in the estate scores a forecast against an outcome. Confidence is a literal or a hand-written formula | `ask.rs:166-171`; `logos.rs:397-430` |
| 2.2 | Private state is already in weight form (Hebbian, decay `e^(−λt)`) | **NARROWS** | Hebbian weight graphs exist in code; every implementation decays **linearly**, not exponentially | `flux-tensor-midi/hebbian_layer.py:708-709, 767-774, 880-884`; `papers/simulations/meta/plasticity.py:115-127`; `sunset-ecosystem/swarm/hebbian_mesh.py:44-48` |
| 2.3 | The hardware mind needs no global clock | **UNCLAIMED** | No implementation of origin-relative frames or the cycle constraint anywhere | — |
| 2.4 | The corpus already supplies the cost model and the L0–L3 ladder | **NARROWS** | A frozen cost model exists (`sunset-ecosystem`'s ethos scorer) and a real ladder exists (`open-mind`); neither fits anything. `synesis` does **not** supersede it — its hardware limits are TODO stubs | `ethos/trinity_connection.py:143-147, 68-76, 111-124`; `openmind/muscle.py:201-273, 151-197`; `synesis ethos.rs:337, 356, 458` |
| 2.5 | The observe→induce→crystallise→route loop is what compiles | **NARROWS** | The loop is real in `zeroclaw-arena`, but induction is Monte-Carlo statistics and `open-mind`'s routing half never consults its own compiled artefact | `zeroclaw-arena/experiments/tile_compiler.py:208-217, 525-560`; `compiled-policy-c/compiled_policy.h:27-40` |
| 2.6 | The corpus has never run its own pipeline | **NARROWS — and it was the most fragile claim** | True of the distillation pipeline, false of the estate: `agent-world` trains a behaviour-cloning student with a real cross-entropy loss and 0.951 held-out agreement | `agent-world/gym/agent_world_gym/student.py:149-159, 204, 225`; `NOTES.md:615-618` |
| 2.7 | The private-state ablation is pre-registered and unrun | **HOLDS** | Unchanged. Nothing runs the pre-registrations; no `RB1/`, no freeze log, no `score.py` | `constraint-native-papers` |
| 2.8 | Budget / law / floor with a refusal stream makes three minds commensurable | **NARROWS** | Vocabulary is real, the law is absent, and no refusal stream exists. The nearest artefact is a destructive-action confirmation gate | `sunset-ecosystem/logos/intent_protocol.py:19-25` |
| 2.9 | The band law's OPEN verdict is the one designs get wrong | **UNCLAIMED, and the most portable** | Every threshold in the estate is a constant with no null branch; nothing distinguishes *no priors* from *low confidence* | `open-mind`, `sunset-ecosystem`, `synesis` thresholds |
| 2.10 | Exactness buys cross-machine agreement, not drift-freedom | **HOLDS** | The measurements stand. The estate's one deployed exact artefact agrees with the rule: exactness in addresses and boundaries, not weights | `papers/09-exact-training`; `compiled-policy-c/compiled_policy.h:27-40` |
| 2.11 | The triad vocabulary is not in the corpus | **NARROWS, as predicted** | Absent from the papers, pervasive in code — but as *scores and documents*, never as three minds with separate decision rights. Three minds with decision rights is new work | `sunset-ecosystem/{ethos,pathos,logos}/trinity_connection.py`; `sunset/trinity_scorer.py:23`; `engine-ensign/tripartite/*.md` |
| 2.12 | Four conservation laws share γ, and `C = log₂(3)` is entailed by the alphabet | **HOLDS, and worsens** | Three different meanings of γ and three of η live in the code; the 1.283 constant is a regression over ecosystem statistics; `lau-agent-lifecycle`'s "conservation" is a monotonicity predicate with vacuously verified adjunctions | `sunset-ecosystem` `lessons/03`, `lessons/17`, `README.md:1128`; `conservation-languages/README.md`; `lau-agent-lifecycle/src/lib.rs:648-663, 786-789, 990-992` |
| 2.13 | Frozen weights are δ = 0, so a compiled model needs a live channel | **HOLDS, with three witnesses** | `agent-world` retrains its student; `compiled-policy-c` is exactly frozen; `frozen-model-rl` learns constraint weights instead of model weights; `nerve/room_grid.py` is a 3.4K-parameter forward-only MLP that nothing connects to the three minds | `compiled-policy-c/compiled_policy.h:27-40`; `frozen-model-rl`; `sunset-ecosystem/nerve/room_grid.py:117-129` |
| 2.14 | *(new)* Our own runtime-wiring assumptions | **DIES** | `open-mind`'s compiled output is never consumed by the interpreter; `engine-ensign`'s firmware cannot link as committed | `compile-lineage.md` §1.7, §4.2 |

---

## Expected outcomes, scored against what the scouts found

Recorded before the scouts reported, so the revision could not be rationalised after the fact.

1. **"§2.11 will narrow, not die."** — **Confirmed.** The triad is absent from the papers and pervasive
   in the code, and the narrowing has teeth: what exists is a *product of three scores*, not three
   minds. That makes the role-canon question answerable rather than open.

2. **"§2.6 is the most fragile claim and the most important."** — **Confirmed, and it broke.** The
   estate does contain a real loss function and training loop. §5's central claim has been rewritten:
   the unclaimed contribution is not *a* loss but the loss for compiling a harness.

3. **"§2.4 will likely be superseded by `synesis-manifests` tiering."** — **Refuted.** `synesis` has
   no working hardware tiering; its hardware checks read limits from a manifest that is never
   populated. The closest code is `sunset-ecosystem`'s ethos scorer, and it is frozen. The paper's
   cost model is not superseded by anything.

4. **"§2.7, §2.8 and the `papers/09-exact-training` half of §2.10 should survive intact."** — **Two of
   three.** §2.7 and §2.10 survive; §2.8 narrows, because the refusal stream has no implementation at
   all and the "law" half of it is the same symbol collision §2.12 documents.

5. **"§2.1, §2.2, §2.3 and §2.13 are paper-only arguments with no code behind them."** — **Half wrong.**
   §2.2 has code (with linear rather than exponential decay) and §2.13 has three witnesses. §2.1 and
   §2.3 are genuinely paper-only — and §2.1 turns out to be the *strongest* claim in the set precisely
   because nothing implements it, so there is no prior art to collide with.

---

## Still open

- **The role canon is settled by decision.** The estate's canon is Ethos = hardware,
  Logos = application, Pathos = user, and the vision document adopts it throughout; §2.11 records the
  change and the inverted mnemonic the document was first written against. `TRIPARTITE-LFM-DESIGN.md`
  (v0.1) uses Pathos / Logos / Ethos only as *synesis's* agent names — code-level identifiers — so no
  rename applies there, and its open question about the canon is answered by this decision. What
  remains unsettled is the veto's *home*: `sunset-ecosystem` puts it in Logos, `synesis` in Ethos, and
  §7 has to state this design's own.
- **Two sweeps were still in flight** when this table was written: `research/synesis-council.md` and
  `research/tripartite-lineage.md`. They may add a second, different consensus implementation in the
  `tripartite-rs` standalone crate and settle the canon in code. Rows 2.0 and 2.11 are the ones most
  likely to move.
- `TRIPARTITE-LFM-DESIGN.md` (v0.1) still leans on the PLATO conservation law as a law. §2.12 shows
  it is a scaling relation over ecosystem statistics. The design doc's corrections table needs an
  entry.
- §3 architecture, §4 ablation criterion, §6 real-world situations, §8 precision, §9 external layer
  remain design proposals rather than corpus claims; §8's precision table should still be re-checked
  against the measured Thor results in `research/papers-engineering.md` §4.
