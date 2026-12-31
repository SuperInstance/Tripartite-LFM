# Law sedimentation — diagnosis, redesign, and a pre-registered test

**Date:** 2026-12-31 (nightshift). **Author:** nightshift deep-thinking worker.
**Status:** ideation for root to decide. **No file in `polis-tick0` was modified; no kill was re-tuned; the published tripwire stands.**
**Inputs:** `research/nightshift/TICK0-EMPIRICAL-VERDICT.md`; `research/nightshift/P2-FALSIFICATION-IDEATION.md`; `research/nightshift/TICK0-EXPERIMENTS-E1-E3-E5.md`; `.research-cache/rnd/polis-tick0/src/{sim.rs,world.rs,kinds.rs,rng.rs}`; `.research-cache/rnd/polis-tick0/tests/predictions.rs`; `research/accountable-emergence/v1-spec.md` (§5, §8, §19, §20).

**Labels.** `[measured]` = read off the published crate's source or its recorded run. `[inferred]` = my reading of measured things; could be wrong. `[design]` = a stipulation I am choosing. `[unverified]` = not established by anything I read or ran. **`[scratch]` = counted off the throwaway feasibility model in `.research-cache/rnd/sediment-scratch/`, which is NOT the crate** (no journal/fold, no trust, no witnesses, no exclusion; Python MT19937, not SplitMix64). Scratch numbers are evidence about *the design's mechanism*, never about the published crate.

---

## 0. The finding, in one line

Sedimentation is blocked by **three independent caps, only one of which is syntactic** — and the two non-syntactic ones are the ones that matter: after the first adoption the law flips the commons from a **deficit regime to a surplus regime**, so the conflict that generates law *cannot recur*; and law is made **only at the moment of crisis**, so even a fluctuating medium yields a monotone (tightening-only) rule sequence. **The tick-0 protocol cannot sediment; but the naive fix — remove the guards and shake the medium — does not sediment either.**

---

## 1. Diagnosis: why at most one dispute, ever

### 1.1 Cap 1 — the syntactic guard (a one-line `&&` in the simulator)

`sim.rs`, step 7 of `run_with_rates` [measured]:

```rust
if !accepted
    && verdict.refusal() == Some(Refusal::Infeasible)
    && world.rule.is_none()      // <- no dispute once law exists
    && world.disputes == 0       // <- no second dispute, ever
{
    push(&mut ledger, POLIS, "dispute", Verdict::Accept, ...);
}
```

Two conjuncts, either of which alone caps disputes at 1. And `negotiate()` [measured]:

```rust
if w.disputes == 0 || w.rule.is_some() { return; }
```

So **disputes ≤ 1 and adoptions ≤ 1 are both written into the simulator's control flow.** This is the `cannot(polis_tick0, sediment_law_under_later_conflict)` limit already named in v1.1 §19 — confirmed, with the exact lines.

### 1.2 Cap 2 — the fold can *hold* only one rule (and its co-signature audit has a hole)

`World` carries `rule: Option<u64>` and `adopted: Option<(u64, u64)>` [measured, `world.rs`] — one slot, no history, no stack, no repeal, no version. `first_dispute_tick` and `tends_after_dispute` are likewise **first-dispute-only** counters [measured]. So even if the simulator emitted ten adoptions, the folded world-state could report only the last one.

**The fold is not the cap, though — and this matters for the redesign.** `Kind::AdoptQuota` simply overwrites [measured]:

```rust
Kind::AdoptQuota(q) => {
    let adopter = actor_agent.expect("audited above");
    match proposal {
        Some((pq, proposer)) if pq == q && proposer != adopter => {}
        _ => return Err(FoldError::AdoptWithoutProposal { index }),
    }
    if accepted { w.rule = Some(q); w.adopted = Some((tick, q)); }
}
```

A second propose/adopt pair **would fold cleanly** and silently *amend* the first rule. Two consequences:

- **The fold already implements amendment-by-overwrite, with no receipt distinguishing "first law" from "amended law".** The published vocabulary has no amendment act, but the published *fold* has an undocumented amendment semantics. (§6.)
- **The co-signature audit only binds the first adoption.** `let mut proposal: Option<(u64, usize)> = None;` is set by `ProposeQuota` and **never cleared** [measured]. After the first proposal at tick 2, an `adopt-quota-2` at tick 50 by any other agent folds successfully **against a stale proposal**. The tamper test `adoption_by_the_proposer_is_not_co_signed` only covers self-signature. `[inferred]` from the source; I did not run it. **This is a live defect in the fold's anti-vacuity discipline, sitting exactly where sedimentation would need it**, and it is why the amendment act in §6 must *consume* the proposal token.

### 1.3 Cap 3 — the dynamic cap: the law flips the commons from deficit to surplus

This is the cap that survives removing the guards. Expected units drawn per tick, from the seeded greed table and `decide()`'s `rng.below(4)` [inferred, arithmetic over `kinds.rs` + `sim.rs`; ignores exclusion, which removes heavy drawers and therefore *lowers* pressure further]:

| regime | ada | brin | cira | dorn | eli | fay | **total/tick** | regen | verdict |
|---|---|---|---|---|---|---|---|---|---|
| **no law** (every draw accepted) | 1.125 | 1.125 | 2.625 | 3.750 | 1.5 | 1.5 | **11.6** | 6 | **1.94× deficit** → drains, `Infeasible` within ~2 ticks |
| **quota 2** (adopted at tick 2) | 1.125 | 1.125 | 0.375 | **0** | 0.75 | 0.75 | **4.125** | 6 | **0.69× surplus** → commons pins at `cap=20` |

`GENESIS = "polis-tick0/v1|stock=20|regen=6|cap=20"` [measured]; `propose_quota(w) = (w.regen_per_tick * 2 / N).clamp(1, QUOTA_MAX)` = `(6*2/6).clamp(1,4)` = **2** [measured]; `Kind::Regen` applies `w.commons = (w.commons + n).min(w.cap)` [measured].

So **the first law is a permanent fix, not a stratum.** After adoption the commons sits at its cap and cannot produce another `Infeasible` refusal; and the dispute trigger requires `Infeasible` specifically. Post-adoption over-quota draws are refused `Budget` — **38 of them in the standard run** [measured, TICK0-EMPIRICAL-VERDICT] — and a `Budget` refusal is *not* a dispute. The law converts the conflict it was born from into routine violations.

### 1.4 Cap 4 — the conceptual cap: "dispute" is defined pre-law only

The constitution's conflict concept is *"a draw refused for want of stock, while there is no law yet to resolve conflicts by procedure"* — that is the literal comment at `sim.rs` step 7 [measured]. **Conflict-under-law is invisible by definition.** A society whose law is wrong cannot have a dispute about it. This is the same shape as the P2 lesson: the observable was defined in a way that made the interesting case unreachable.

### 1.5 Removing the syntactic caps alone buys almost nothing

Scratch model, tick-0 rules with R1+R2 applied (disputes on any `Infeasible` while none unresolved; negotiation per unresolved dispute), regen **constant 6**, 200 seeds × 60 ticks [scratch]:

| treatment | disputes (mean) | layers (mean) | seeds with ≥2 layers |
|---|---|---|---|
| T0 tick-0 baseline | 1.00 | 1.00 | **0 / 200** |
| T1 caps removed, regen constant | 1.08 | 1.08 | **16 / 200** |

**The published protocol reproduces exactly (1 dispute, 1 layer, 200/200 seeds), and removing both guards changes the outcome in 8% of seeds.** Cap 3 is the real cap.

---

## 2. What actually makes law sediment (four mechanisms, all counter-intuitive)

### 2.1 Crisis-bias: law derived at the moment of failure is systematically the tightest available

`propose_quota` reads `w.regen_per_tick`, which `from_genesis` parses once and **the fold never updates** [measured — `Kind::Regen` touches only `commons`]. In tick-0 that is harmless (regen is the constant 6). Make the medium fluctuate and it becomes a bias: a dispute fires on a tick whose regen draw was *low* (that is what caused the scarcity), so a law derived from "the medium's state now" is derived from the worst-looking moment in the record.

First-layer quota distribution, cyclical medium, 400 seeds [scratch]:

| derivation | quota 1 (the floor) | quota 2 | quota 3 |
|---|---|---|---|
| **last realised regen** (tick-0 style) | **148 (37%)** | 246 | 6 |
| **running mean of the journal's regen receipts** | **0 (0%)** | 156 | 244 |

**The fix is constitutional and cheap: law should read the record, not the emergency.** Replace `w.regen_per_tick` with a fold-accumulated `regen_sum / regen_count` over every `Regen` receipt — integer-only, and the fold already sees every one of them.

### 2.2 The quota formula is the sedimentation rate constant

The multiplier in `regen * 2 / N` decides whether the law is *sustainable on average*. Sweep it, everything else fixed (drawn regen `[0,8]`, running-mean derivation, min-binding, 200 seeds × 60 ticks) [scratch]:

| formula | disputes | layers | distinct rules | seeds with ≥2 distinct |
|---|---|---|---|---|
| `mean*2/N` (**tick-0's**) | 1.18 | 1.18 | 1.03 | **7 / 200** |
| `mean*3/N` | 2.77 | 2.73 | 1.39 | 73 / 200 |
| `mean*4/N` | 6.85 | 6.71 | 1.42 | 73 / 200 |

**tick-0's own derivation is over-tight**: it produces a law so successful that conflict stops. Sedimentation depth is a function of *how wrong the law's derivation is* — a looser law conflicts more and therefore legislates more. That is an uncomfortable but real result: **a well-tuned law stops sedimenting.**

### 2.3 Stationary fluctuation is not enough — sedimentation of *distinct* rules needs a secular trend

[scratch], 200 seeds × 60 ticks, running-mean derivation:

| medium | disputes | layers | **distinct** rules | seeds with ≥2 distinct |
|---|---|---|---|---|
| drawn `[0,8]` (stationary) | 1.18 | 1.18 | 1.03 | **7 / 200** |
| declining `r0=8, −1 every 6 ticks` | 10.99 | 10.21 | **2.00** | **200 / 200** |
| declining + noise | 8.97 | 8.22 | **2.00** | **200 / 200** |

A stationary fluctuating medium produces *repeated conflict with the same rule* — law **re-ratifies**. A secularly declining medium produces distinct tightening layers in every seed. **This is the sharpest design result in this document: recurrence of conflict is necessary but not sufficient; sedimentation of *distinct* rules requires the medium to trend.**

### 2.4 The rule menu caps M — and tick-0's formula caps it at 2

With `clamp(1, QUOTA_MAX=4)` and `mean*2/N`, distinct binding rules never exceed **2.00** under any medium I tried [scratch, 200/200 seeds]. Widening the menu (labels already support suffixes 0..15 — `MAX_SUFFIX = 15` [measured]) and loosening the derivation reaches 3.4 distinct binding layers in 200/200 seeds (`mult=3`, `qmax=8`, declining medium). **M is bounded by the stipulated rule menu, not by the constitution** — so "law sediments without bound" is not a claim any finite menu can support.

### 2.5 Accumulation and amendment are *empirically indistinguishable* — because law is only made in a crisis

MIN-binding (all layers bind; law can only tighten) vs LATEST-binding (top layer binds) produced **identical** layer counts, quota sequences, and per-tick binding quotas in **200/200 runs** under a cyclical medium — *even with a windowed (non-monotone) derivation* [scratch]:

```
ticks where MIN and LATEST binding quota differ: mean 0.0 of 120; runs with any divergence: 0/200
MIN    qs=[3,2,2,1,1,1] final_q=1
LATEST qs=[3,2,2,1,1,1] final_q=1
```

**Why:** disputes are declared only on `Infeasible` refusals; scarcity occurs only in the downswing; so law-making is *crisis-triggered*, and crises are asymmetrically distributed in time. The rule sequence is therefore monotone non-increasing even when the medium cycles and the derivation does not. **Amendment is unreachable by construction for the same structural reason sedimentation was: both need a second trigger, and the protocol has exactly one (scarcity).** This is the answer to §6's question, and it is the deepest thing I found.

---

## 3. The revised micro-rule set (`polis-tick1`, for root to accept/edit/reject)

Six changes. **Nothing in the trust, witness, exclusion, reparation or P2/P3 machinery is touched** — the redesign is confined to the medium's schedule, the dispute/negotiation coupling, the rule container, and one new act family. All integer-only, deterministic, fixed-seed; no float, no allocation in the decision path.

| # | change | where | exact |
|---|---|---|---|
| **R1** | a conflict is declared on **any** `Infeasible` refusal while no dispute stands unresolved — dropping both `rule.is_none()` and `disputes == 0` | `sim.rs` step 7; `world.rs` | guard becomes `verdict.refusal() == Some(Refusal::Infeasible) && world.disputes_open == 0`. Fold: add `disputes_open: u64` (++ on `Dispute`, =0 on `AdoptQuota`/`AmendAdopt`); keep `disputes` as the total census. At-most-one-per-tick falls out for free, because the sim re-folds per agent. **Conflict-under-law becomes visible.** |
| **R2** | negotiation opens per **unresolved dispute**, not per run | `sim.rs::negotiate`; `world.rs` | `if w.disputes_open == 0 { return; }`. Fold: `tends_after_dispute` → `tends_since_dispute`, **reset on each `Dispute`** (today it is first-dispute-only). `CONSENT_TENDS = 3` and `EMERGENCY_STOCK = 6` unchanged. |
| **R3** | rules **accumulate as a stack** | `world.rs` | `rule: Option<u64>` → `rules: Vec<(u64 /*tick*/, u64 /*quota*/)>`; `rule` becomes `min` over the stack (**entrenchment-by-accumulation**: law may only tighten, no layer is ever repealed). `adopted` → `adopted: Vec<…>`. The **LATEST-binding arm** (top layer binds, record retains all) is the control, not the treatment. |
| **R4** | the medium is **non-stationary**, and law reads the **record** | `sim.rs`, `world.rs` | the medium draws regen per tick from the seeded stream inside a **deterministic declining envelope** (e.g. `r = max(0, R0 − t/K)`, `R0=8`, `K=6`, ±1 uniform noise). Fold: accumulate `regen_sum`/`regen_count` from `Regen` receipts; `propose_quota` reads `regen_sum / regen_count`, **not** `regen_per_tick` and **not** the last tick. The derivation multiplier becomes a **swept parameter** (2 = tick-0, 3, 4), not a constant. |
| **R5** | the rule menu is widened so M can exceed 2 | `sim.rs` | `QUOTA_MAX` 4 → 8 (label tables already cover 0..15 [measured]); `propose_quota` clamps to `[1, QUOTA_MAX]`. This is a **stipulated menu**, and M is bounded by it — say so in any claim. |
| **R6** | the amendment act (§6) — **only if root wants the MIN/LATEST distinction to be observable at all** | new kinds + fold | see §6. Without it, R3's two arms are provably indistinguishable (§2.5) and the constitution's central choice is untestable. |

**Deliberately not changed:** `GENESIS` stock/cap, the greed table, `decide()`'s `below(4)`/`below(6)` policy, `TRUST_BUILD`/`TRUST_BREAK`, `REPAIR_GOAL`, the exclusion criterion, witness obligations, the `Rates` control. The redesign must not become a re-tune of P2 or P3.

**Cost.** R1+R2 are ~10 lines. R3 is the largest (a Vec plus a min-fold plus the verdict audit's rule lookup). R4 is ~15 lines plus two fold counters. R5 is two constants. R6 is the only substantial addition (two kind families, one consumed proposal token, quorum/cooling-off/entrenchment checks, 3–4 new `FoldError` variants).

---

## 4. Pre-registered experiment **P1-S** — "law sediments from recurring conflict"

> **Freeze posture.** The thresholds below are structural (M>1, load-bearing, conflict-under-law), not fitted to any number in this document. The scratch model informed the *design* (R1–R6) and that must be disclosed: **this is not a blind pre-registration of an untouched design.** `PRE-REGISTRATION.md` must be written and hashed before the first `polis-tick1` run, exactly as `RESULTS.md` §0 was.

**Prediction.** In a `polis-tick1` run (R1–R5, MIN arm, `mult=3`, declining envelope), 120 ticks, standard seed `0x7010_0000_0000_0001`:

- **S1 — conflict recurs *under* law.** ≥ 2 dispute receipts, of which ≥ 1 occurs while a rule is already in force. *(This is the criterion tick-0 cannot satisfy by construction.)*
- **S2 — each layer answers a distinct conflict.** ≥ 2 co-signed adoptions, each preceded *in the journal* by a dispute that arose after the previous adoption.
- **S3 — the layers are distinct and load-bearing.** ≥ 2 adopted layers with **different quota values**, each **load-bearing** by the ablation fold (§4.1).
- **S4 — accumulation, not churn.** In the MIN arm every adopted layer remains in force to the end and the binding rule is their minimum. *(LATEST arm: the top layer binds and the record retains all layers — reported, not a kill.)*

**Pre-registered kill.** P1-S is **falsified** if, at the standard seed **and** in ≥ 2 of the 8 robustness seeds, any of S1–S3 fails. Each failure mode is named:

| failure | what it would mean |
|---|---|
| ≥ 2 disputes, ≤ 1 distinct load-bearing rule | **law re-ratifies; it does not sediment.** Conflict recurrence is not sufficient. The bottleneck is the procedure (consent/quorum/emergency), not the environment. |
| ≥ 2 rules, 1 dispute | law without conflict — sedimentation is not *from* conflict; the derivation, not the crisis, is generating layers. |
| ≥ 2 rules, none load-bearing | **paper law** — the fold changes nothing when a layer is removed; "sedimentation" is bookkeeping. |
| ≥ 2 rules, but S4 fails (a layer stops binding) | the layers **churn**; the constitution's word "sediment" is the wrong metaphor and the spec should say "law is repeatedly re-made". |

### 4.1 The instrument: the **ablation fold** (and why it is free)

The fold reads **only `entry.receipt`** — never the hash chain [measured, `world.rs`]. So a spliced `Vec<Entry>` still folds. For each adopted layer *i*, re-fold the journal prefix with layer *i*'s adoption receipt removed:

- prefix **fails to fold** (`VerdictMismatch` / `AdoptWithoutProposal`) ⇒ layer *i* was **load-bearing** (its absence changes which verdicts are legal);
- prefix **folds to a different binding quota** ⇒ layer *i* was load-bearing at some tick;
- prefix **folds identically** ⇒ layer *i* was **decorative**.

This reuses the crate's own auditor as the measuring device, and it is the same discipline P3d already uses (replaying journal prefixes). It is also the only instrument I know that distinguishes *accumulated* law from *bookkeeping about* law.

### 4.2 Controls

| control | what it must show |
|---|---|
| **C0 — published tick-0, unmodified** | exactly 1 dispute / 1 layer (the scratch baseline reproduced this 200/200). Confirms the redesign actually enlarged the reachable set. |
| **C1 — R1+R2 only, medium stationary** (regen constant 6) | ≤ 1 layer in most seeds (scratch: ≥ 2 layers in 16/200). **If C1 yields ≥ 2 layers, the non-stationary medium is not necessary and R4's premise is wrong.** |
| **C2 — schedule vs draw** (same mean and variance of regen, deterministic periodic envelope instead of a seeded draw) | if C2 matches the treatment's layer counts, the sedimentation *cadence* is authored by the designer's schedule, not by the medium's stochasticity. **A weak-emergence downgrade, not a kill.** |
| **C3 — MIN vs LATEST arms**, identical otherwise | scratch prediction: **indistinguishable** (§2.5). If they diverge, accumulation-vs-amendment is empirically load-bearing; if not, it is a distinction without a difference *in this rule set* — which is itself the finding that motivates R6. |
| **C4 — instrument check, runnable today** | on the **published** standard run, delete the single `adopt-quota-2` receipt and re-fold: expect `VerdictMismatch` at the first later over-quota take. **If the published run still folds without its only law, the instrument is broken and S3 is unmeasurable.** This needs no sim change and no new crate. |
| **C5 — quota-multiplier sweep** (`mult` ∈ {2,3,4}) | monotonic in layer count (scratch: 1.18 → 2.73 → 6.71). A non-monotone result falsifies §2.2's claim that the derivation is the sedimentation rate constant. |

**Budget.** 120 ticks (60 suffices for ≥ 2 layers; 120 gives the cycle room to expose MIN/LATEST divergence if R6 is added). 8 seeds — the published robustness set (`0x7010000000000001..3`, `0x0`, `0x2a`, `0xdeadbeef00000001`, `0xffffffffffffffff`). Integer-only, byte-deterministic, two-run determinism asserted, `#![forbid(unsafe_code)]`, MSRV 1.70, clippy/fmt gates as published. The published `tests/predictions.rs` and its `assert!(!m.c)` tripwire are **out of scope and untouched**.

### 4.3 Layer typing (v1.1's `prediction_layer/2`, applied honestly)

- **P1-S as stated is a JOINT claim.** *Recurrence* of conflict is seeded-layer (medium envelope, greed table, `decide()` policy); the *conversion* of a conflict into a persistent binding rule is constitutional (dispute→negotiation coupling, co-signature, the binding rule over the stack). Pre-registering it as constitutional would repeat exactly the P2c mistake.
- **The constitutional sub-claim must be extracted and pre-registered separately:** **P1-Sc — *given* ≥ 2 disputes, the constitution produces ≥ 2 co-signed adoptions, each answering a distinct dispute, each load-bearing.** Its observable conditions on the dispute count instead of predicting it, so it is a claim about the constitution. **This is the version that can falsify the spec.**
- **Seeded, not emergent, and must be declared as such:** the rule *menu* (R5), the derivation formula and multiplier (R4), the envelope (R4), the greed table, the policy constants.
- **Emergent in the weak sense:** the *number, timing and depth* of layers; which conflicts become law; whether the society locks at the floor; the exclusion and redemption schedules.

---

## 5. Weak emergence: what is stipulated, what is emergent, what a negative means

**Stipulated by the designer (and therefore not evidence about the constitution):** the rule menu's *size*; the derivation formula; the medium's envelope; the greed table; `below(4)`/`below(6)`; the seed. Under R4 the envelope is a *deterministic schedule* — I am stipulating a decline. **A declining medium makes sedimentation nearly certain (200/200 seeds, §2.3); that is a fact about my stipulation, not about the constitution.** This is the single largest weakness of the redesign, and C2 exists precisely to measure it.

**Genuinely emergent:** whether a given conflict becomes law at all (consent/quorum/emergency timing); the depth of the stack; the tick at which the society locks at the floor; the interaction with exclusion (excluded agents stop drawing, which *relieves* scarcity and can end a conflict sequence — an emergent feedback the scratch model does not contain).

**What each negative would mean:**

| negative | meaning |
|---|---|
| **disputes recur, rules do not** | the constitution's *procedure* is the bottleneck, not its environment. The most interesting possible result: it would say law does not sediment even when conflict is handed to it on a schedule. |
| **rules accumulate but the medium is stationary (C1)** | sedimentation is driven by the designer's trend, not by conflict; "law sediments from conflict" should be re-typed as a claim about a declining commons. |
| **MIN ≡ LATEST (C3)** | accumulation-vs-amendment is not a constitutional choice in this rule set; §20's `amend/3` is untestable here and the spec should stop implying the polis can amend. |
| **layers are decorative (S3 fails)** | the journal can record law that binds nothing — the fold's audit is not sufficient to certify sedimentation. |
| **the instrument check C4 fails** | the measuring device is broken; **no** sedimentation claim may be made from this crate until it is fixed. Run C4 first. |

**The weak-emergence lesson, stated once.** Tick-0 taught that a macro-claim is only a prediction about the constitution if its observable is constitutional-layer-determined. This investigation adds the mirror: **an observable can also be unreachable because of the *stipulated* layer** — the medium's stationarity and the derivation's over-tightness made sedimentation impossible *before* any constitutional question arose. Both failure modes are the same discipline: name the layer that determines the observable, and check that the layer leaves the observable reachable at all.

---

## 6. Amendment: does sedimentation require it? (No — but it is unreachable for a *related* reason)

**Answer, with evidence: sedimentation does not require an amendment mechanism.** R1–R5 with MIN-binding accumulate layers using only the existing `propose-quota`/`adopt-quota` pair — no new act. What *does* require amendment is **error-correction**: a min-binding stack can only tighten, so a society that can only accumulate **cannot fix a rule that turned out wrong**. The P2 falsification is the worked example: the constitution's own correction had to be a maintainer act because no polis could co-sign it (v1.1, AMENDMENTS-APPLIED row 36).

**But amendment is unreachable by construction too, and for the same reason sedimentation was** (§2.5): law is made only in a crisis, crises occur only in the downswing, so the rule sequence is monotone and MIN ≡ LATEST in 200/200 runs. **An amendment act without a non-crisis trigger is dead code.** So the minimal amendment act must ship *with* its trigger:

| # | element | exact |
|---|---|---|
| **A1** | **a non-crisis trigger — the governed may petition** | an agent whose draws have been refused `Budget` ≥ `PETITION_THRESHOLD` times since the last law-change may emit `amend-propose-N`. Uses the existing census (`refusals_under_rule`, `refused_budget_last_tick` [measured]). **Dissent-triggered, not schedule-triggered** — so it is law-generated, not designer-authored. |
| **A2** | **a consumed proposal token** | the fold must set `proposal = None` on adoption, and require freshness: `tick − proposed_tick ≤ FRESHNESS`. **Today the token is never consumed** (§1.2), so `AdoptWithoutProposal` does not catch a stale re-adoption. |
| **A3** | **quorum, as receipted labour** | ≥ `QUORUM` accepted `tend` receipts from agents **other than the proposer**, since the amendment was proposed — generalising `CONSENT_TENDS = 3` rather than inventing a co-signature vocabulary. |
| **A4** | **cooling-off** | `tick − proposed_tick ≥ COOLING_TICKS` (e.g. 2), mirroring `amend/3`'s `T > T0` and `cooling_off/2`. |
| **A5** | **entrenchment, as an unreachable clause** | `amend-adopt-N` may not raise the binding quota above the **first** layer's value (or may not touch layer 0 at all), returning a new `FoldError::EntrenchedAmendment`. This mirrors §5's transcendental `entrenchment_clause` (`:- amend(entrenchment_clause,_,_)`) — a rule the polis can see and cannot reach. |

**What R6 buys, and its pre-registered test.** Under MIN with A1–A5, agents at the floor quota (1) dissent and petition to loosen; the amendment is *adopted* but **blocked by entrenchment**. That produces a measurable pathology the tick-0 vocabulary cannot express: **adopted-but-non-binding amendments** — the polis legislates and its law does not move. Pre-register: *"under MIN, ≥ 1 adopted amendment fails to change the binding quota, while the identical run under LATEST changes it"* — if that contrast does not appear, A5's entrenchment is not load-bearing and the whole `amend/3` clause is decoration.

---

## 7. What this document does not establish

- **Every number in §1.5 and §2 is `[scratch]`** — a model without trust, witnesses, exclusion or a journal. It omits exclusion, which *removes heavy drawers from the pool* and therefore **overstates** conflict pressure. Treat all layer counts as upper bounds pending a real `polis-tick1` run.
- The §1.3 demand arithmetic (11.6 vs 4.125 units/tick) is `[inferred]` from the seeded tables and `decide()`; it ignores exclusion and cap truncation.
- The stale-proposal defect (§1.2) is `[inferred]` from reading `world.rs`; **I did not construct a tampered journal to demonstrate it.** It should be demonstrated before it is published as a defect.
- The ablation-fold instrument (§4.1) is `[design]`; **C4 is the cheap test that validates it against the published crate with zero changes, and it should be run before anything else here.**
- `[unverified]` whether the `Refusal` enum in `honest-core` admits a code for closure-style rules; the design avoids needing one.
- I have not decided whether P1-S should be added to §19 as a new prediction or whether v1.1's `cannot(polis_tick0, sediment_law_under_later_conflict)` should be **narrowed** to "unreachable *in the tick-0 rule set*" rather than deleted. **That is a spec decision for root, and the `cannot/2` fact is currently stated without that qualifier.**
- Scratch artefacts: `.research-cache/rnd/sediment-scratch/sediment_model{,2,3,4}.py` (untracked, reproducible, ~15 s total runtime).

## 8. Decision points for root

1. **Adopt R1–R5 as `polis-tick1`?** (R6 optional but required for any amendment claim.)
2. **Run C4 first** — it is free, needs no sim change, and validates the only instrument S3 depends on.
3. **Freeze `PRE-REGISTRATION.md` before the first run**, disclosing that the design was informed by a scratch model (this document).
4. **Narrow the v1.1 `cannot/2` fact** to the tick-0 rule set — the limit is real but it is a limit of *that* micro-rule set, not of sedimentation.
5. **Record the stale-proposal hole** in the fold as a defect, with a tamper test, independent of whether tick1 is built.