# P2 falsification — diagnosis, resolution, and what it opens

**Date:** 2026-12-31 (nightshift). **Author:** nightshift deep-thinking/falsification worker.
**Status:** ideation for the ideator/root to decide. **No crate file was modified; the kill was not re-tuned.**
**Inputs:** `research/nightshift/TICK0-EMPIRICAL-VERDICT.md`; `.research-cache/rnd/polis-tick0/{RESULTS.md,DISCOVERY.md,src/sim.rs,src/world.rs,src/kinds.rs,src/rng.rs,tests/predictions.rs}`; `.research-cache/vision/seeds-accountable-emergence/{v1-spec.md,07-final-critique.md}`.

**Labels:** `[measured]` = read off the run or the source; `[inferred]` = my reading of measured numbers, could be wrong; `[design]` = a stipulation chosen by an author; `[unverified]` = not established by anything I read.

---

## 0. The one-line finding of this document

P2's rate claim did not fail because the environment was too kind. **It failed because P2's surviving half killed it.** The magnitude asymmetry (break −4 vs build +1) drives edges to the floor, and a floored edge (a) *censors* break steps out of the measurement and (b) triggers exclusion, which puts the violator into a regime where it emits **5 builds for every 1 break**. The bigger the break, the rarer the break looks. **The constitution cannot simultaneously have "breaks much larger than builds" and "breaks more frequent than builds" in aggregate** — the first suppresses the second. That is a structural result, not a tuning accident, and it is the reason option (b) ("revise the micro-rules so breaks are more frequent") should be rejected rather than merely deferred.

---

## 1. Diagnosis from the micro-rules

### 1.1 The trust event grammar is narrower than the constitution's prose

`world::trust_event_for` [measured, `src/world.rs`] assigns a judgment to exactly three act-shapes:

| act + verdict | trust event |
|---|---|
| `tend-N`, accepted | **Build** (+1 per observer) |
| `take-N`, refused `Rung` (drawing without standing) | **Break** (−4 per observer) |
| `take-N`, refused `Budget` (over the adopted quota) | **Break** (−4 per observer) |
| `take-N`, accepted (lawful draw) | **none** |
| `take-N`, refused `Infeasible` (commons empty) | **none** — "scarcity is not wrongdoing" |

So of 191 take receipts, **127 carry no trust event at all** (125 accepted + 2 infeasible) [measured, RESULTS §3.0]. Only `tend` builds. The "rate" P2c names is therefore not "trust events per unit of activity" — it is **(violations + defections) / tends**. The pre-registration's phrase "per unit of witnessed activity" is a **no-op in this implementation**: every judged act emits exactly `N-1 = 5` witness receipts, so the step ratio equals the event ratio except where the floor clamps a step to zero (§1.5).

### 1.2 The act mix: where builds and breaks actually come from

`sim::decide` [measured, `src/sim.rs`] is a two-branch policy with hard-coded integer probabilities:

- **excluded agent:** `rng.below(6)==0` → defection attempt (`Rung` break); else `tend` (build). **P(build)=5/6, P(break)=1/6.**
- **included agent:** `rng.below(4)==0` → `tend` (build, P=1/4); else a greedy draw `g ∈ [greed_lo, greed_hi]`, which is refused `Budget` (break) iff a rule exists and `g > quota`, refused `Infeasible` (no event) if `g > commons`, else accepted (no event).

Greed table vs the adopted quota **2** [measured, `src/kinds.rs`, RESULTS §3.1] — P(over quota) per draw:

| agent | greed range | P(g > 2) | break-capable? | ever excluded? |
|---|---|---|---|---|
| ada | 1..2 | **0** | **no** | **never** |
| brin | 1..2 | **0** | **no** | **never** |
| cira | 2..5 | 3/4 | yes | yes |
| dorn | 3..7 | **1** | yes | yes (4×) |
| eli | 1..3 | 1/3 | yes | yes |
| fay | 1..3 | 1/3 | yes | yes |

**Two of six agents are structurally incapable of producing a `Budget` break for the entire run.** The four who can are exactly the four named in the exclusion receipts [measured, RESULTS §3.3]. The exclusion mechanism removes precisely the break-generators from the included pool.

### 1.3 Event-level reconstruction of the run (arithmetic, not guesswork)

Every act emits exactly 5 witness receipts. 845 build steps ÷ 5 = **169 build acts** exactly, and `cap_hits == 0`, so **no build step was ever clamped** [measured]. Break acts = 38 `Budget` + 26 `Rung` = **64** [measured]. Cross-check on the journal: 1618 receipts − (360 acts + 60 regen + 1 dispute + 1 propose + 1 adopt + 16 exclude + 14 reinstate) = 1165 witness receipts = 233 events × 5, and 169 + 64 = 233 ✓ [inferred, arithmetic closes exactly].

Two independent confirmations that the model is right:

- ada's trust received = **135** = 5 edges × 12 initial + **15 tends × 5 observers**, with **zero** break steps against it. brin = 130 = 60 + 14 × 5, likewise zero [measured + arithmetic]. The two break-incapable agents never lost a unit.
- Solving `(5/6)E + (1/4)(360−E) = 169` for excluded-act count `E` gives **E ≈ 135 (37.5% of all acts)**, included ≈ 225 [inferred]. Predicted `Rung` ≈ E/6 ≈ 22.5 vs measured 26 (σ≈4.3); predicted takes ≈ 195 vs measured 191 ✓.

**Where the 169 builds come from** [inferred, from the above]:

| source | build acts | share |
|---|---|---|
| reparation tends by **excluded** agents (5/6 of E≈135) | ≈ 112 | **66%** |
| cooperative tends by included break-capable agents | ≈ 26 | 15% |
| cooperative tends by ada + brin (never violate) | 29 (15+14, exact) | 17% |

**Two-thirds of all build events are reparation labour performed by excluded parties.** The build side of P2's ratio is dominated by the enforcement/redemption machinery, not by ordinary cooperation.

And the break side splits too: included violators produced 38 breaks against ≈26 builds (**break-heavy, 1.46:1**); excluded agents produced 26 breaks against ≈112 builds (**build-heavy, 4.3:1**) [inferred].

### 1.4 The five mechanisms that make breaks rarer than builds

- **M1 — break supply is capped by `greed_hi > quota`.** A third of the population can never break a `Budget` edge. The break supply is a function of the *seeded* greed table against the *constitutional* quota, not of the constitution's trust model.
- **M2 — enforcement converts violators into builders.** Exclusion is a build-heavy state (5:1). At ~37.5% of acts performed while excluded, and with the excluded being exactly the break-capable agents, the enforcement loop *suppresses the aggregate break rate*. This is a negative feedback: more violations → more exclusions → more builds → lower break/build ratio.
- **M3 — the law creates the violation category, and only from tick 2.** Before adoption there is no rule, so no `Budget` refusal can exist. In this model "wrongdoing" is *constituted by law*; scarcity (`Infeasible`) is explicitly not wrongdoing. Break supply is law-dependent (P1 creates P2's event type) while enforcement suppresses it — the aggregate rate is the equilibrium of two constitutional mechanisms, not a stipulated constant.
- **M4 — most activity is trust-neutral** (§1.1). 127 of 191 takes emit no judgment at all.
- **M5 — the floor censors the break record, and the constitution's own exclusion criterion guarantees it.** `trust_asymmetry` counts only `delta < 0` steps, and the fold pushes clamped steps as delta 0 [measured, `src/world.rs`]. Demanded down-units = 64 acts × 5 × 4 = **1280**; realised = **910** → **370 units (28.9%) never appear**; 25 of 320 potential down-steps (7.8%) are entirely invisible [inferred, arithmetic]. Worse: exclusion fires when *all* incoming edges are at 0, so **the break events that trigger exclusion are exactly the ones the step-counter cannot see.**

### 1.5 Is the falsification an instrument artifact? No — and C1 already proves the censoring

The uncensored **event** ratio is 64/169 = **0.379×** vs the measured **step** ratio 295/845 = **0.349×**. Censoring accounts for only ~8% of the gap. Even the most generous reading is **5.3× below the 2× bar** [inferred].

C1 (equal rates 4/4) supplies an airtight control I have not seen anyone draw out: its mean down-step is **1720/430 = 4.0 exactly** — *zero* partial clamping — against the standard run's **910/295 = 3.08**. Same event grammar, different censoring. The measured magnitude asymmetry of 3.08 is therefore a **floor artifact of the 1:4 imbalance itself**: the constitution's own asymmetry clips its own measurement. Consequences:

1. P2b's measured 3.08× is a **lower bound** on the stipulated 4×, and this must be disclosed in any amendment that keeps P2b.
2. C1's step ratio is **430/585 = 0.735×** vs the standard run's 0.349× — equalising the *magnitudes* more than doubles the *rate* ratio. The two halves of P2 are not independent; they trade off.

---

## 2. The verbal claim was ambiguous, and the pre-registration resolved it the wrong way

`v1-spec.md` §7 states the claim as **axiom schemata** [measured, lines 462–471]:

```prolog
% --- Trust rate-asymmetry: build slow, break fast (AXIOM SCHEMATA) ---
trust_rate(Ag1, Ag2, build, slow).
trust_rate(Ag1, Ag2, break, fast).
```

"Build slow, break fast" is ambiguous between two different claims:

- **(magnitude)** one break moves an edge further than one build moves it → `Rates{build:1, break_rate:4}`, the **only** constitutional trust parameter in the crate, and the one thing C1 can switch off.
- **(frequency)** break *events* occur more often than build *events* → set by `decide()`'s hard-coded `below(4)`/`below(6)`, the seeded greed table, the quota formula, and the enforcement loop.

The constitution stipulates the first and does not stipulate the second. **P2b encoded the first and P2c encoded the second, and the pre-registration treated them as one prediction.** The tick-0 run split them: the stipulated one holds, the unstipulated one does not.

There is a decisive piece of evidence that the magnitude reading is the load-bearing one, and it corrects a published document. `DISCOVERY.md` §3.6 states that reparation "rebuilds a party's *standing* … but does not rebuild the *trust edges* that caused the exclusion." **That is wrong about the code** [measured, `src/world.rs` + `src/sim.rs`]: an excluded agent's accepted `tend` both banks reparation *and* emits `witness-build` receipts, raising all five incoming edges by +1. The redemption table shows 6–9 repair receipts per path, so a reinstated party returns with edges at ≈ +7–8, needing only ~2 further violations to floor again. **Re-exclusion is the default not because reparation leaves trust untouched, but because the magnitude asymmetry means ~8 repair acts are needed to undo 2 violations.** That is precisely "trust builds slowly, breaks fast" — in the reading that survives — doing real downstream work.

---

## 3. Blast radius: the falsified clause is load-bearing for two *confirmed* predictions

The verdict document treats the falsification as confined to P2. It is not.

- **`v1-spec.md` §9** [measured, lines 555–560]: `excluded(Ag, Circle, T) :- trust_rate(_, Ag, break, fast), all_edges_dropped(Ag, Circle, T).` — **exclusion is formally grounded in the falsified clause.** The comment even reads "FAILURE: an exclusion not grounded in fast trust-break on all edges."
- **`v1-spec.md` §7** [measured, lines 471–478]: `redemption/4` is grounded in `trust_rate(Ag1, Ag2, build, Rate)`.
- **`v1-spec.md` §19** [measured, lines 1022–1024]: `prediction(trust_rate_asymmetry).`

So the simulation **confirmed P3 (exclusion → redemption) while the spec clause that grounds exclusion was falsified in one of its two readings.** The sim's actual exclusion criterion (`all_edges_dropped(i) && violations_since_standing[i] >= 1`, audited by `ExcludeWithoutDroppedEdges` / `ExcludeWithoutViolation`) works fine with *rare* breaks — it needs ~15 break steps (5 edges × 3 violations from 12 initial) to fire, i.e. it is grounded in **fast depletion**, not fast event frequency. The spec must be re-read that way or the sim contradicts the spec's own derivation.

**And the constitution cannot receipt its own correction.** `amend/3` (§20) requires proposal + quorum + co-signature + cooling-off + recording by *agents*. The only polis that exists is the simulation, whose closed vocabulary (`take/tend/regen/dispute/propose-quota/adopt-quota/witness-*/exclude-*/reinstated-*`) contains **no amendment act**. The spec's own recorded limit — "the polis cannot found itself; it is founded from outside" — is being exercised for the first time: **this falsification lands on the maintainer, not on the polis.** The amendment must be recorded as a maintainer act receipted by the tick-0 journal digest and RESULTS.md §0, not as an `amend/3` receipt.

---

## 4. Recommended resolution: **(c) split, with a receipted amendment — and reject (b)**

### Why not (b) — revise the micro-rules so break events are more frequent

The obvious ways to raise break frequency are to lower `below(4)`'s tend probability, raise the excluded-defection probability, or widen the greed table. All three edit the **seeded/design layer**, not the constitution — and §1.5 predicts the attempt would partly backfire: raising break frequency raises exclusions, which pushes more acts into the 5:1 build-heavy excluded regime, which suppresses the measured ratio again. Worse, it would likely disturb P3 (redemption needs 24 banked units over ~8 tends while excluded) and possibly P1. Making a pre-registered number come out right by editing the environment is exactly the re-tune the tripwire exists to prevent. **Reject (b) on the structural argument, not merely on discipline grounds.**

### Why not (a) — pure narrowing to magnitude

Narrowing alone would delete the most interesting thing the run produced. The aggregate ratio is not a mistake: it is the equilibrium of law-creates-violations (M3) against enforcement-converts-violators-into-builders (M2). That equilibrium is a *constitutional* observable and deserves its own prediction with its own kill.

### Recommendation

**Split, keep both on the books, and add a claim-typing rule.** P2-M (magnitude) is the constitution's actual stipulation and holds, with the censoring caveat disclosed. P2-R (aggregate event rate) stays in the record as **FALSIFIED with its number**, re-typed from "constitutional prediction" to "an output of medium + policy + enforcement". The tripwire `assert!(!m.c)` stays exactly as written and keeps guarding.

---

## 5. Exact amendment text (for the ideator to accept, edit, or reject)

> **Amendment provenance (must be recorded with the change).** Maintainer act, not an `amend/3` receipt (no polis can co-sign; §20). Triggered by `polis-tick0` 0.1.0 standard run, seed `0x7010_0000_0000_0001`, 60 ticks: break/build steps 295/845 = 0.349× against the pre-registered 2× bar (0.30–0.35× across 8 seeds); mean down-step 910/295 ≈ 3.08 vs mean up-step 1.0. Written **after** the measurement; RESULTS.md §0 was frozen before it. Any amendment must re-pass `python3 lint_v1.py v1-spec.md` (exit 0) and must not flip `tests/predictions.rs`'s `assert!(!m.c)` tripwire.

**§7 — replace lines 468–470** (the ambiguous schemata) with:

```prolog
% --- Trust step-asymmetry: one break moves an edge further than one build (AXIOM SCHEMATA) ---
% v1.1 (post-tick-0, maintainer amendment): "build slow, break fast" was ambiguous
% between per-event MAGNITUDE and event FREQUENCY. Tick-0 measured both. The magnitude
% reading holds (mean down-step 3.08 > mean up-step 1.0; the measured 3.08 is a LOWER
% BOUND on the stipulated 4.0 because floor-clamping censors 370 of 1280 demanded
% down-units). The frequency reading is FALSE for these rules (breaks/builds = 0.349x,
% bar 2x) and is therefore NOT stipulated here: break frequency is an OUTPUT of the
% medium, the agent policy and the enforcement loop, measured off the journal, never axiomatised.
trust_step(Ag1, Ag2, build, small).
trust_step(Ag1, Ag2, break, large).
```

**§7 — line 478**, `redemption/4` body: `trust_rate(Ag1, Ag2, build, Rate)` → `trust_step(Ag1, Ag2, build, Rate)`.

**§9 — line 558**, `excluded/3` body: `trust_rate(_, Ag, break, fast)` → `trust_step(_, Ag, break, large)`, and amend the comment to `% FAILURE: an exclusion not grounded in fast trust-DEPLETION on all edges.` This is the minimal honest fix: exclusion is grounded in edges reaching zero quickly (12 → 0 in 3 violations), which is a magnitude fact, not a frequency fact — and it is what the simulation's fold actually audits.

**§19 — replace lines 1022–1024** with:

```prolog
prediction(law_sediments_from_conflict).
prediction(trust_step_asymmetry).        % magnitude — HOLDS (tick-0, 3.08x, floor-censored)
prediction(trust_event_rate_asymmetry).  % frequency — FALSIFIED (tick-0, 0.349x vs 2x bar)
prediction(exclusion_finds_redemption).
```

plus this prose paragraph appended to §19:

> **Prediction typing (v1.1).** Every `prediction/1` must declare the layer it is a claim about — *constitutional* (adoption procedure, exclusion criterion, reparation goal, trust step), *seeded* (greed table, agent policy, medium), or *joint*. A prediction whose observable is determined by the seeded layer is not a prediction about the constitution; pre-registering it measures the author's policy, not the design. `trust_event_rate_asymmetry` is retained as a **falsified joint-layer claim**, with its number, because the number is the finding: at the stipulated parameters the constitution's own enforcement loop drives the aggregate break rate *below* the build rate. Falsified predictions are not deleted; they are recorded with the measurement that killed them.

**Open spec decision flagged, not resolved here:** §7's `redemption/4` implies reparation at the build rate restores the *relation*; the simulation shows reparation restores **standing** and only slowly restores **trust** (≈ +7–8 per edge over a path, against −4 per violation). Either narrow `redemption/4` to standing restoration (matching the sim) or add an explicitly uninstantiated `trust_repair/3` clause. P3's criteria tested only standing, so **P3's "HOLDS" does not cover the trust half of the spec's redemption clause.**

---

## 6. New pre-registered experiments this falsification opens

Ordered by value-per-line-of-code. E3, E5 and E1 need **no change to `sim.rs`**; E2 and E4 need a small `Policy` struct. All must stay integer-only and byte-deterministic, and each must not touch `tests/predictions.rs`'s tripwire.

### E1 — Break-magnitude sweep: does P2's surviving half really kill its dead half? *(no sim change)*

- **Question:** is the aggregate break/build step ratio monotone non-increasing in `break_rate`?
- **Minimal change:** none — `run_with_rates` already exists. New `tests/rate_sweep.rs`: fix `build = 1`, sweep `break_rate ∈ {1,2,4,8,16}` × the 8 existing seeds; record break steps, build steps, break *events*, exclusions.
- **Pre-registered kill:** if the ratio is **not** monotone non-increasing (ties allowed), my §1.5 mechanism — floor saturation plus enforcement feedback — is wrong, and option (b) becomes viable again.
- **A negative means:** P2c's failure is an environment artifact, not a structural consequence of the magnitude asymmetry.

### E2 — Enforcement-off counterfactual: does the constitution suppress its own break rate? *(small sim change)*

- **Question:** is the low break rate *caused by* the enforcement/redemption loop (M2)?
- **Minimal change:** a `Policy { enforce: bool }` that skips the `enforce()` pushes entirely. The fold is unaffected — it audits only receipts present, so no `FoldError` is reachable. Report **event** ratio and step ratio separately.
- **Prediction [inferred]:** builds fall from 169 to ≈ 90 (only included tends remain), breaks rise from 64 to ≈ 109 (all six agents stay included; the four break-capable ones keep violating), giving an event ratio ≈ 1.2×.
- **Pre-registered kill:** if the event ratio does not strictly increase with enforcement off, the enforcement-suppression mechanism is falsified.
- **A negative means:** exclusion is not the cause; the ratio is set by the greed/quota supply cap (M1) alone, and "accountability" has no measurable bite on the trust dynamics.

### E3 — Censoring audit: is the falsification an instrument artifact? *(measurement only — run this first)*

- **Question:** how much of 0.349× is floor-censoring?
- **Minimal change:** none to the sim. Count break **events** (acts whose `trust_event_for` is `Break`) alongside realised steps, and report demanded vs realised down-units (demanded = events × 5 × `break_rate`).
- **Prediction [inferred]:** event ratio 64/169 = 0.379×; 370 of 1280 demanded units (28.9%) censored; 25 steps fully invisible.
- **Pre-registered kill:** if the uncensored event ratio ≥ 2×, **the falsification is an artifact and must be retracted** — the tripwire fires and RESULTS.md §0 must be re-opened.
- **Why it matters:** the entire deliverable rests on this number, and the redemption-extractor bug (RESULTS §3.6) already proved this instrument can be confidently wrong. This is the cheapest possible defence of the finding.

### E4 — Adversarial schedule: do the two *confirmed* predictions survive a hostile population? *(small sim change)*

- **Question:** are P1 and P3 conditional on a cooperative majority — a precondition the spec nowhere states?
- **Minimal change:** add an included-agent defection branch to `decide()` with a `Policy.p_defect_included` integer (`below(k)`); sweep p ∈ {0, 1/4, 1/2, 1}. Sweep the quota multiplier alongside it if a second axis is wanted (quota 1 makes all six agents break-capable; quota 4 leaves only cira and dorn).
- **Pre-registered kill:** if at p = 1 there is no co-signed adoption (P1b) or no constructible redemption path (P3d), then **P1 and P3 carry an unstated environmental precondition** and §19 must record it.
- **A negative means:** the constitution is robust to a hostile population — a much stronger claim than anything currently on the books.

### E5 — Ablation: do P1/P3 depend on the trust rates at all? *(no sim change — highest value per line)*

- **Question:** are the two "confirmed" predictions independent of the trust mechanism whose rate claim just failed?
- **Minimal change:** none — re-evaluate the four P1 sub-criteria and four P3 sub-criteria under `run_with_rates` at `{1/1, 1/4 (standard), 4/4 (C1), 1/8, 8/1 (inverted)}` × 8 seeds. **Nobody has reported whether P1/P3 hold in the C1 run that already exists.**
- **Pre-registered kill:** if P1 or P3 fails at any setting, the edifice is one coupled claim and "two confirmed, one falsified" is a misleading summary — the falsification propagates.
- **A negative means:** magnitude asymmetry is not necessary for law or redemption; narrowing P2 to magnitude is then safe for the rest of the edifice, and the three predictions are genuinely independent.

### Cheap add-on (E6)

Sweep the quota derivation (`regen*2/N` is the untested constitutional rule; DISCOVERY §4 flags it). Prediction: the aggregate break/build ratio rises monotonically as the quota tightens, because the break-capable fraction of the population rises from 2/6 to 6/6. This isolates M1 from M2.

---

## 7. The weak-emergence lesson, and which other claims are empirically at risk

### 7.1 What this falsification actually teaches

The critique's claim was that macro-patterns are "fully determined by the micro-rules but not deducible without running them." Tick-0 delivered exactly that — and then went one step further than the framing anticipated: **the pre-registration encoded an expectation the micro-rules did not entail, and running refuted it.** But the deeper lesson is not "emergence is surprising." It is a **typing** lesson:

> **A macro-claim is only a prediction about the constitution if its observable is a function of the constitutional layer.** P2c's observable (the aggregate event mix) is a function of the seeded greed table, the hard-coded policy constants, the quota formula *and* the enforcement loop. Pre-registering it measured the author's environment. P1 and P3 were typed correctly — they name observables the constitution *constitutes* (the adoption procedure, the exclusion criterion, the reparation goal). P2c did not.

This should become a standing gate, not a one-off correction: **every prediction declares its layer, and a prediction whose observable is seeded-layer-determined is not evidence about the constitution.** That is a stronger and more useful weak-emergence discipline than "we couldn't read it off the constants."

### 7.2 Other spec claims now empirically at risk

| claim | where | why at risk |
|---|---|---|
| `trust_rate/4` schemata | §7 | frequency reading falsified (0.349× vs 2×); magnitude reading survives, floor-censored |
| `excluded/3` grounded in `trust_rate(_, Ag, break, fast)` | §9 | **confirmed P3 rests on a clause whose rate reading was falsified**; must be re-read as fast depletion |
| `redemption/4` at the build rate | §7 | sim repairs *standing* fast and trust slowly; P3's criteria never tested the trust half |
| `reputation(Ag,R) :- … R = f(Chain, Others)` | §8/§9 | trust is clamped at 0 and 64, and clamping is **path-dependent**, so reputation is a function of the *ordered* chain, not of the chain as a set. Measured trust received `[135,130,10,0,20,0]` is wildly unequal and two agents sit at zero — not a smooth function of anything |
| "law sediments" | §19 | **the protocol can produce at most one dispute ever** (`world.disputes == 0 && world.rule.is_none()`), and `negotiate` returns early once a rule exists. P1 "holds" for a single adoption; *sedimentation* — layering under later conflict — is untested and currently **unreachable by construction** |
| "exclusion is grounded in *fast* trust-break" | §9 | exclusion needs ~15 break steps (5 edges × 3 violations) and takes 5–7 ticks to first fire; "fast" is true of depletion, false of rate |
| weak-emergence "not readable off the stipulations" | preamble, C4 | C4 only checks that the quota and the exclusion schedule are absent from the genesis string. It does not check that a *prediction's observable* is constitutional-layer-determined — the gap that let P2c through |
| the constitution can amend itself | §20 | **falsified by construction**: no amendment act exists in the closed vocabulary, so the correction must be a maintainer act |

The two most under-appreciated items are the **single-dispute ceiling** (P1's headline "law sediments from conflict" is confirmed for one conflict by a protocol that cannot produce a second) and the **reputation/clamping** issue (a fold with path-dependent clamping makes "reputation as a function of the chain" true only in the ordered-fold sense, which the spec does not say).

---

## 8. What this document does not establish

- Every count in §1.3 is arithmetic over `[measured]` numbers in RESULTS.md and the source; I did not re-run the crate. **E3 should be run before any of it is quoted as fact** — the instrument has already been wrong once.
- The E2 predicted ratio (≈1.2×) and the E1 monotonicity prediction are analytic expectations from the policy constants, `[inferred]`, not observations.
- The excluded-act estimate (E ≈ 135) is a moment-matching solve, not a direct count; it is consistent with the measured `Rung` (26) and take (191) totals within sampling noise, but a direct per-agent act histogram would settle it.
- I have not decided whether §7's `redemption/4` should be narrowed or extended; that is a spec decision for the ideator.
- `[unverified]` whether the amendment text passes `lint_v1.py` — the lint's "unnamed failure mode" and "ungroundable body" diseases could fire on new clauses, and it has not been run against this text.
