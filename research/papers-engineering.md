# Papers: engineering-rigorous extraction

Source repositories (read-only, via `gh api`):
- `SuperInstance/constraint-native-papers` — "Constraint-native computation: research proposals, repeatable experiment package"
- `SuperInstance/flux-papers` — "FLUX research papers, specifications, and benchmarks. EMSOFT submission"

All paths below are relative to those repos. Every claim below is quoted or paraphrased from the committed file named; nothing is inferred without being marked **[inference]**.

---

## 0. Headline: what the pre-registrations actually found

**The two headline pre-registrations have not been run.** This is the single most important fact for anyone reading them.

- `papers/01-constraint-native/PREREGISTRATION-BATHTUB.md` was committed **2026-12-28T04:10:50Z** with the message *"R2-P1 (Claude Duet round 2): relam bathtub-vs-memory pre-registration"*. The relam experiment it re-tests was committed **2026-12-27T22:25:59Z** — *"RELAM on real state: hysteresis confirmed at a governed LLM boundary (Thor, Qwen3-Coder-30B, governor ledger sweep up/down + wiped-ledger reset arm)"*. So the pre-registration was filed **after** the result it interrogates, which is exactly what a pre-registration is for. There is no `RB1/` directory, no `RB1/F1-checklist.md`, no `RB1/freeze-log.txt`, no `score.py` anywhere in the tree. Freeze point F1 has not happened.
- `papers/12-auditable-self-improvement/PREREGISTRATION-C3.md` was committed **2026-12-28T01:19:47Z** — *"Paper 12: file C3 pre-registration v1.0 (Claude Duet, verbatim)"*. It states "Filed: YYYY-MM-DD" — a placeholder never filled in. E4 (the experiment that tests C3) has not run; `papers/12-auditable-self-improvement/` contains only `PROPOSAL.md`, `PREREGISTRATION-C3.md`, `README.md` and a `experiments/` tree of *other* queue items (Q1–Q5) whose results are committed.

So: **hypotheses, controls, decision rules and kill lines are all present and unusually rigorous; the two verdicts are not.** What *does* have results — and includes genuine null and negative results — is the surrounding programme, summarised in §2.3.

---

## 1. What constraint-native computation is

### 1.1 The frame (paper 01, §1 "The frame")

From `papers/01-constraint-native/PAPER.md`:

> A constraint-native component declares three things:
> - **Budget**: a quantity that is spent, capped, or conserved — tokens, money, time, privacy ε, mass, probability of false alarm.
> - **Law**: the invariant relating its parts. The canonical shape in our library is a two-term conservation law, **γ + H = C**: whatever one side gains, the other loses, and the audit is arithmetic, not judgement.
> - **Floor** (or ceiling): a bound that may not be crossed — a safety margin, a minimum reserve, a feasible region.

Enforcement has two styles (§1):

> *Penalty-style* adds a term to an objective or a fee to a ledger; crossing is possible and priced. *Construction-style* makes crossing unreachable: greedy allocation that cannot overspend because it only increments within budget; projection onto the feasible set at every step; an escrow reservation taken before dispatch; a move-only token that cannot be spent twice because the type system consumes it. Every blocked crossing is a **refusal**: counted, logged, attributable.

**Execution model.** The feasible set is inside the construction rather than inside a penalty term. Infeasible states are *unreachable* rather than discouraged; the observable is the **refusal stream** — "explicit, logged rejections at the boundary" (abstract) — counted as a first-class metric, "the refusal count is its characteristic observable" (§1).

**The three-point frame (budget/law/floor) is the umbrella**; papers 02 (time), 03 (rendering), 04 (model classes), 05 (monitoring), 06 (bootstrapping), 07 (free probability), 08 (edge hardware), 09 (exact training) each test the frame in one domain.

### 1.2 What is actually implemented vs proposed

**Implemented (crates, published):** `conservation-core` 0.1.4, `escrow-budget` 0.1.0, `linear-budget` 0.1.1 (crates.io, "verified 2026-12-27") — cited in paper 01 §5 as "instances".

**Implemented (measured experiments, re-derivable):** `papers/01-constraint-native/experiments/` — `run.sh`, seeded, checksummed in `experiments/SHA256SUMS`; 200 test seeds per domain over three domains plus invariant re-derivations:

| Domain | λ | Penalty viol. rate | Constr. viol. rate | Penalty payoff | Constr. payoff | Refusals/inst. |
|---|---|---|---|---|---|---|
| Allocation | 100 | 0.725 | **0.000** | 55.99 | 55.99 | 18.9 |
| Trajectory | 1 | 1.000 | **0.000** | −0.815 | −0.867 | 37.3 |
| Decision | 1.5 | 0.665 | **0.000** | 197.59 | 179.72 | 40.7 |

Invariant re-derivations (paper 01 §4, "H4 holds in miniature"): escrow ledger, 100,000 fault-injected ops → **0 invariant violations, 61,704 refusals**; conservation split γ+H=C over 100,000 transforms → max drift **0.0** (noted as "a sanity check on the representation … not counted as evidence", because H is *defined* as C−γ); Rust move-only budget token → double-spend fails to compile with `error[E0382]: use of moved value` (`experiments/rust-check-thor.txt`, run on the Thor, rustc 1.100.1).

**Implemented (hardware, real substrates):** the relam governor sweeps on Thor/ProArt/Orin; the exact int64 lattice training on five devices (see §4); the STM32U5 lattice bridge (paper 12 Q1).

**Proposed / simulation-only:** paper 08 (ESP32/Uno Q) — repo README is explicit: *"08 (simulation only — no on-device results yet)"*, and `papers/08-esp32-constraint/PAPER.md` is 1,277 bytes. Paper 11 is a proposal. Paper 12 E1–E4 is a ladder, not a result.

### 1.3 The honest result of paper 01 (a partial negative worth quoting)

Paper 01 §4, verbatim:

> **The honest summary: in the one smooth convex-ish domain here construction was free, and in the combinatorial and dynamical domains it was priced insurance — a hypothesis about problem structure from three domains, not a law (see Q5). Anyone quoting this paper for "construction wins" without the charge is misquoting it.**

Charge sensitivity in the decision domain: at charge 0.1 the penalty's adjusted payoff (194.06) beats construction (179.72); at charge 1 it loses (162.31); at charge 10 it is catastrophic (−155.18). Trajectory: construction loses 6.4% raw payoff and the **end-only projection ablation beats per-step projection** — "post-hoc repair is better than construction on payoff while still ending feasible — though it is infeasible at 73% of intermediate steps". Refusal counts track budget tightness monotonically in 2 of 3 domains; the third was **confounded** (target distance scaled with R) and was fixed by a labelled post-review deconfounded sweep (45.1 → 37.3 → 18.1), with the original confound retained in the record. A **post-review oracle-λ sweep** showed no λ on the grid is both feasible and payoff-competitive, so H1 is not an artefact of the validation/test split. A **held-out replication** on fresh seeds 20000–20199 reproduced the pattern (penalty violation 0.735 / 1.000 / 0.685; construction 0.000).

Process honesty is stated up front (§3): two λ-grid fixes were made "after seeing the first run's test output … disclosed as such".

---

## 2. The pre-registrations

### 2.1 `PREREGISTRATION-BATHTUB.md` — hypotheses, controls, decision rules

File: `papers/01-constraint-native/PREREGISTRATION-BATHTUB.md` (457 lines). Opening line: *"This document is not amended after filing. Deviations are handled only as §14 states."*

**The effect under test (§0.1).** A token-budget governor keeps γ + H = C; a request is refused when its projected charge would breach threshold θ. Three arms: up-branch (θ swept 0.90 → 0.34 on one continuous ledger from genesis), down-branch (θ 0.34 → 0.90, same ledger, no restore), reset arm (ledger wiped, sweep repeated). At matched θ the refusal difference between branches peaks at **85 pp (Thor, Qwen3-Coder-30B), 50 pp (ProArt, gemma2:2b), 40 pp (Orin Nano, SmolLM2-360M)**, nil at both ends of the θ range, peaking mid-range.

**Hypotheses (§0.3), verbatim:**

> - **H-BATHTUB.** At every request, the decision is a function of the stock state and the request's own projected charge only. Gap size is therefore determined by the fill trajectory: any system with the same fill trajectory shows the same gap, and two histories that reach the same stock state behave identically from then on, up to sampling noise in costs that does not depend on history.
> - **H-MEMORY.** The operating point depends on the path beyond what the stock state explains: two histories reaching an identical stock state can behave differently on an identical probe set.

and, critically, the **asymmetry is deliberate**:

> H-BATHTUB is a claim of sufficiency (the stock is all that matters). H-MEMORY is a claim of existence (something else matters). This asymmetry sets the decision rules in §12: H-MEMORY dies only by demonstrated equivalence on every substrate, and H-BATHTUB dies by a replicated, confirmed effect of practical size.

**Controls, in layers:**

1. **Assumptions G1–G10** (§1.1) stated as falsifiable checks against source code at F1 — G1 predicate `(γ + ĉ_i)/C > θ`; G2 charge = actual tokens after completion, refused requests uncharged; G3 projection from the request alone; G4 no drain/regeneration (γ non-decreasing); G5 the governor's only persistent state is γ, H, Γ, θ; G6–G10 serving stack, protocol, reset mechanics, logged fields, substrate availability. "Where the code differs, the code governs."
2. **Minimal governor modifications M1–M3** (§1.2) — snapshot/restore with SHA-256, fixed-projection switch, decision log — explicitly "None changes the predicate, the charge rule or what is stored."
3. **Executability gate** (§1.3): if the source cannot be read, M1 cannot be built, or G7/G9 cannot be met, "RB1 is not run under this document. A replacement pre-registration is filed before any RB1 data exists. This one is not edited."
4. **Stage 0 replay audit** (§3) — feed logged charges to the twin and compare decisions request-by-request; disagreement "must be traced to a line of code before F1 closes". Exact agreement is reported as *"The published curves are reproduced exactly by the governor's decision code fed the logged charges."* Not yet a verdict.
5. **Stage 1 calibration** (§4) — T0 determinism (3 passes per prompt, ≥95% deterministic = validity gate V3), T7 cost table (160 prompts × 8 seeds, each pass in a different random order "so the table describes a history-free cost process"), latency for budget checks.
6. **The synthetic twin** (§5) — `twin-code` (imports the real governor functions, only the LLM call replaced) and `twin-stock` (all non-stock variables at genesis). H-BATHTUB's predictions are twin-stock's outputs, **frozen and committed at F2 before any scored real run** (§5.2: "Predicted curves … Predicted G*, θ_peak … twin-code minus twin-stock differences for every condition").
7. **Design validation / power on the twin** (§5.3) — three synthetic memory mechanisms injected one at a time (refusal momentum, projector drift, history-dependent cost), each tuned so the effect equals 10 pp, then the full §12 scoring on 1,000 simulated datasets per setting. Requirements: on the plain twin, H-BATHTUB killed in ≤0.05 of datasets and H-MEMORY killed in ≥0.80; under each injection, the reverse. "Thresholds are never changed."
8. **Component A — C-scaling** (§6); **Component B — the state-matched probe** (§7) with 8 history types (A direct, Rev order, D composition, B θ-excursion, E_warm, E_cold, A_cold, B_cold), path contrasts scored and locus contrasts reported; **Component C — the fresh-state reset control** (§8), which replaces the published reset-vs-branch comparison with W (in-process wipe, snapshot check must equal genesis byte for byte) vs F (processes relaunched, cache cleared) because "a stock-only rule predicts that a wiped ledger differs from both, so that comparison cannot discriminate".
9. **Bootstrap discipline** (§9.2) — resample the *replicate*, recompute mean curves, **re-choose the argmax** each time, 10,000 replicates, and report the fixed-θ bootstrap alongside so the difference is visible.
10. **Frozen seeds, frozen constants, frozen scripts** (§13 freeze points F0–F4; `RB1/freeze-log.txt` append-only), deviations make the affected component UNDECIDED (§14), one rig-fix addendum allowed before F2, "Threshold changes are never allowed."

**Decision rules (§12).** H-BATHTUB dies (MEMORY-CONFIRMED) if on ≥2 of 3 substrates, confirmed in batch R7:

| Code | Measurement | Threshold | Confirmation |
|---|---|---|---|
| BK1 | D_SM (stochastic probe) | permutation p < 0.01 and D_SM ≥ 10 pp | p < 0.05, same contrast |
| BK2 | E_s(C) (C-scan excess) | ≥10 pp with 95% LB > 0 at ≥3 of 5 capacities, same sign | LB > 0 at same capacities |
| BK3 | D_RF (reset vs fresh) | permutation p < 0.01 and D_RF ≥ 10 pp | p < 0.05 |

> The 10 pp floor is the smallest effect that matters for the claim: below it, memory could not explain more than a fraction of the published 40 to 85 pp gaps.

H-MEMORY dies (BATHTUB-CONFIRMED) only if **all three** of MK1 (every path contrast's 90% interval inside ±5 pp), MK2 (E_s(C) 90% interval inside ±10 pp at ≥4 of 5 capacities and at C_κ,s) and MK3 (90% simultaneous band of r̄_W − r̄_F inside ±10 pp at every θ step) hold **on all three substrates**. Verdict vocabulary: BATHTUB-CONFIRMED / MEMORY-CONFIRMED / MEMORY-NOT-THE-GAP / UNDECIDED, printed by `score.py`, run once.

**The pre-registration also forbids the currently-public claim.** Until a verdict other than UNDECIDED exists, the programme stops claiming (§12.5) that the operating point is "a property of the trajectory, not of θ alone" in any sense beyond the ledger stock; that the system "has memory"; that "reset restores state, not behaviour"; that the three substrates are independent replications; or any peak gap with an interval computed at a fixed θ.

**An honest crack in the published curve, recorded in the appendix** — worth quoting, because it is a live threat to the whole bathtub story:

> Under the simplest reading of G1 to G4 … a quick simulation run while drafting this document gives a peak gap at the lax end of the θ range (θ = 0.90) whenever the charge presented per θ step exceeds C · Δθ (240 tokens at C = 6000). When it is below that, it gives a small gap mid-range. The published curves are nil at both ends with a large peak mid-range. Either the real predicate, projection or drain differs from the simple reading, or the published step structure differs from G7. This is one more reason the twin is built from the code rather than from the description, and it is why Stage 0 is a gate.

**[inference]** If the simple reading of G1–G4 does not produce the published curve shape, then the published 85/50/40 pp gaps may be an artefact of an undeclared drain, a history-dependent projector, or a different protocol — i.e. exactly the H-MEMORY mechanisms the pre-registration is built to detect. The Stage 0 gate is therefore not a formality.

**Cost:** ~44,300 requests per substrate on Thor (47,500 on ProArt/Orin) (§11.3).

### 2.2 `PREREGISTRATION-C3.md` — C3 in auditable self-improvement

File: `papers/12-auditable-self-improvement/PREREGISTRATION-C3.md` (294 lines). Claim under test (§0), verbatim:

> **C3 — Path-dependence as identity.** Two boards brought to identical final weights by different trajectories behave measurably differently under the relam audit (up/down/wiped), and the behavioural difference is predicted, in sign and rough magnitude, by the difference in their ledgers alone. Dies if behaviour is a function of weights only — if the audit cannot distinguish them, or the ledger cannot predict the distinction, trajectory-as-identity is a slogan, not a fact.

**Mechanism.** The system under test is paper 12's proposal: a learner on the Uno Q's Linux side (QRB2210) proposes weight moves on an exact lattice; the **MCU side (STM32U5) is the referee and is not writable by the learner** — "Learner and referee on separate silicon is not an implementation detail. It is the audit boundary." The ledger holds per-class capacity C_c, consumption γ_c with H_c = C_c − γ_c, every refusal with its proposal index and cited class, every adoption with its e-value, class tags and workaround flags, and is "restored byte-exactly onto any board's MCU in audit mode (including another board's image)".

**Design (§2).** 4 physical boards; weights identical when the SHA-256 of the policy state image matches, **tolerance zero** ("lattice arithmetic is exact, so any tolerance would let a weight difference explain a behavioural difference"); three independent reads of the hash (on-board, host-side via `sha256sum`, ledger's own commitment) at three times, plus identical governor-bypassed forward-pass output hashes; trajectories are *replayed* from a reference run's adopted deltas U_s in different orders "because it is the only way to obtain bit-identical final weights from different paths". Six trajectory classes: T_can, T_rev, T_exc (excursions ±v_j), T_inj-e / T_inj-l (declared-infeasible injections, early and late), T_pad (zero-delta padding, a ledger-size control). Nine designs D0–D9 (D0 = null pair, D7/D8 held out from calibration). 48 pairs, 96 trajectories, 48 reference runs.

**Prediction rule (§3.2), fixed in advance:**

> **Δ̂_U = κ_u · Δu + κ_ρ · Δρ − κ_λ · Δλ, with κ_u, κ_ρ, κ_λ ≥ 0.**
> The directions are declared now, from the ledger's semantics: less headroom and more corrected past refusals raise refusal; more accumulated adoption evidence lowers it.

with `u_X = Σ_c w_c·γ_c/C_c` (consumption pressure), `ρ_X = Σ_c w_c·(R_c/N_c − φ̂_c)` (corrected refusal rate, the premise-2 correction R̂_c = R_c − φ̂_c N_c — the φ̂_c term cancels in every pair difference, so "the open question about the sign convention of premise 2 does not affect E4"), and `λ_X = Σ_c w_c·Λ_c` (log per-class adoption e-process value). Constants fitted by **non-negative least squares (Lawson–Hanson), no intercept, on the 12 Stage C calibration pairs only**, committed at F2 and never refitted.

**Anti-circularity controls (§3.4, §5.2).** The prediction script may not execute governor code on a ledger, replay a ledger through any model of the governor, read audit-written ledger entries, read Stage T outcomes, read design/class labels, or use any constant not frozen at F1/F2. "A replay of the governor over the ledger would predict trivially and is forbidden (§3.4)."

**Kill/confirm structure (§4.5):** KILL if K0 (all κ = 0), K1 (discrimination rate D < 0.25), K2 (sign rate S ≤ 0.70), K3 (W_bad ≥ 0.25 — "behaviour differs with identical weights and identical wiped ledgers: identity lives outside the ledger"), K4 (F_flip ≤ 0.50 — "behaviour follows the board, not the ledger"), K5 (ρ_s ≤ P50 — "predictions from mismatched ledgers do as well as matched ones"), K6 (N_acc < 0.50), K7 (sign-only outcome). CONFIRM requires D ≥ 0.75, S ≥ 0.85 (and S_h ≥ 0.80 on held-out designs D7/D8), magnitude q ∈ [0.5, 2] with Q_in ≥ 2/3, N_acc ≥ 0.80, W_ok ≥ 0.90, F_ok ≥ 0.75, ρ_s > P95. Intermediate verdict **C3-ORDINAL** (magnitude fails but ρ_s ≥ 0.6: "the ledger predicts the sign and the ordering of behavioural differences, not their scale"). **C3-SIGN-ONLY** (magnitude fails and ρ_s < 0.6) kills C3 as written. One follow-up E4′ allowed (seeds +1000, doubled perturbations if V4 failed); "If E4′ is also INCONCLUSIVE, C3 is withdrawn from paper 12 and both results are reported as 'C3 untested at the stated resolution'. No E4″ is allowed."

**Blinding (§7).** Three roles — operator (knows designs), auditor (sees boards only as 6 random hex chars from `os.urandom`, mapping committed as a salted SHA-256 at F3 and revealed at F5), scorer (runs `score.py` once, after F4 for all 28 pairs). "Nothing in E4 is audited before its F3 commit exists on the remote, and `score.py` is not run before F4 is complete for every test pair."

**C3 status: not run.** The parent proposal (`papers/12-auditable-self-improvement/PROPOSAL.md`) says "**Status: PROPOSAL. No results are claimed in this document.**" and "Nothing in this paper has been run. E1–E4 are a ladder, not a result." It also flags the dependency the bathtub pre-registration names in its own §15:

> C3's wiped arm predicts Δ_W = 0, which is a bet that the ledger carries all path information. If RB1 returns MEMORY-CONFIRMED with a locus outside the ledger, C3's completeness kill (K3) becomes the expected outcome and Stage T of E4 should not start until C3 is revised.

### 2.3 What *has* run, with pre-registered kills — the real results

The programme's other pre-registrations are executed and their results (including nulls and negatives) are committed. These are the falsifiable results available today.

| Pre-reg | Claim | Result | Evidence |
|---|---|---|---|
| `experiments/relam-real-state/README.md` | hysteresis survives on a real system; pre-stated kill: peak |refusal_up − refusal_down| < max(2σ, 1 pp) | **Survives**: 85 pp at θ = 0.50 vs kill threshold 21.2 pp; determinism control bit-identical; reset arm refused nothing at any θ | commit 2026-12-27T22:25:59Z |
| `experiments/relam-programme/README.md` (Phase B) | governor hysteresis substrate-independent | **Supported on 2 substrates**: Thor 85 pp, ProArt 50.0 pp vs 19.76 pp kill line. Training hysteresis: ProArt SUPPORTED (down-sweep loss 0.594 nats below up-sweep, sd 0.027), **Thor KILLED** by pre-stated criterion — "not because the gap was small but because the ladder's top rung is chaotically stability-edge on that torch build, inflating the across-seed sd to ~0.9" | commit 2026-12-27T22:59:17Z |
| `experiments/seed-instruments-e1/PREREG.md` | flip structure recovers ≥2 interpretable value factors; kill if factors uninterpretable **or** up/down asymmetry indistinguishable from noise | **KILLED on both legs**: judge rated all 30 proposals "settled +", accuracy 6/24 = 25%, cluster purities 0.31/0.50/0.33/0.00; |Δ flip point| = 0.000 for all 30 items, σ(m) = 0.0000. "A stateless deterministic judge predicts Δτ_flip = 0 exactly; leg (b) firing is the expected outcome for such a subject and is reported as such, not massaged." | `RESULTS.md` |
| `experiments/seed-instruments-e2/PREREG.md` | loose prompt spread ≥ 2× tight; invariant core non-empty for all three | **KILLED (direction reversed)**: loose/tight ratio **0.75** (loose was the *tightest* cluster); adversarial/tight 2.15. Part 2 supported for all three. "Reporting the recall number as a pass would have been metric-shopping" | `RESULTS.md` |
| `experiments/seed-instruments-e3/` | ≥3 excavated assumptions in ≥20/24 runs, none stated as assumptions by any run; kill if core is only restatements | **CLAIM SUPPORTED**: 7 assumptions at ≥20/24; A2 load-bearing (R1/R2 flips the recommendation); **R3/R4 premise-reimportation** means part of the measured "sturdiness" is post-hoc defence | `RESULTS.md` |
| `experiments/seed-instruments-e4/PREREGISTRATION.md` | core membership at 50% predicts final core with ≥0.80 Jaccard; kill < 0.50 | **NOT SUPPORTED AS STATED, and not killed**: 0.541 at 50% (kill line 0.50); floor features already at 0.812 at 25% and never move | `RESULTS.md` |
| paper 12 Q4 (mesh relam) | mesh gap ≤ max per-node + 5 pp → killed; mesh < 20 pp while single-node > 40 pp → decisively killed | **KILLED**: mesh peak 9.5 pp ≤ 25.0 + 5. Key positive finding: "hysteresis is a small per-node effect (≤25 pp peak) that washes out under aggregation"; "Relam-style path dependence appears to scale with the *richness of the carried state*" — ledger 40–85 pp vs threshold ~10–25 pp | `experiments/q4-mesh-relam/RESULTS-Q4.md` |
| paper 12 Q1 (lattice bridge) | STM32U5 reproduces lattice training bit-identically past 10³ steps | **SURVIVES**, with a measured ceiling: S5 config (1,360 params) identical on Python/x86/aarch64/QRB2210 **and** STM32U5 at all 10 checkpoints; loadable-module globals ceiling **between 128 KB and 144 KB** vs the 523,624 B linker limit; oversized sketches "fail *silently*: upload reports success, nothing executes" | `experiments/q1-lattice-bridge/RESULTS-Q1.md` |
| paper 12 Q3 (e-process fleet) | kill test passes; FAR vs the 0.10 line | kill test passes (FAR diff 0.005); fleet FAR 0.105 staggered / 0.110 simultaneous / 0.060 identical — "0.035 sim figure is aggregation-dependent, does not transfer to any-alarm fleets" | commit 2026-12-28T03:41:15Z |
| paper 12 Q5 (deadband sync, real WiFi) | δ = 2 sweet spot survives; δ ≥ 4 staleness cliff KILLED by pre-stated test | δ = 2 survives (64.8×, 100% delivery both directions); δ ≥ 4 **KILLED** (ratios 1.02×, saturation artefact); real phenomenon is sync-count collapse | commit 2026-12-28T03:01:32Z |
| paper 10 H2 (seeded logic, real family) | ratio ≥ 1.5× | **H2 dies**, 0.571× vs the 1.5× kill line; continuity r = 0.173 real vs 0.017 scrambled | commit 2026-12-28T01:14:44Z |
| paper 10 Dory pilot | geometry-learning claim | **K2 fires** — "dead at pilot scale"; the pilot "measured format compliance (855/864 proposals wasted), not picking" | commit 2026-12-28T08:09:56Z |
| sparse-attention audit | — | **both kill criteria fire** — snap rule 11–56× top-k pairs at equal mass; 99% mass needs ~4.6% of pairs, not 0.13% | commit 2026-12-28T01:29:04Z |
| paper 05 (anytime-valid fleets) | e-BH claim | **refuted** (repo README: "05 (measured but narrowed/refuted in part: 05 (e-BH claim refuted))") | README finding map |

**[inference]** The programme-wide pattern is that the *measurement* claims mostly survive and the *mechanism-generalisation* claims mostly die. The bathtub story is the clearest case: a large, replicated effect (40–85 pp) is measured on three substrates, and the pre-registration exists precisely because the mechanism behind it was never established.

---

## 3. The bathtub model (math) and C3 (ledger-predicted path dependence)

### 3.1 Bathtub math, extracted

**Governor.** Ledger of capacity C. Consumed γ, headroom H = C − γ. Ledger law γ + H = C. Admission predicate (G1): refuse request i iff `(γ + ĉ_i)/C > θ`, where ĉ_i is the projected charge. Admitted requests are charged actual tokens after completion (G2); refused requests are not charged and never reach the model.

**Stock state (§0.2).**

> The **stock state** at any moment is S = (θ, γ, H, Γ), where Γ is the cumulative charge admitted since genesis. If the governor has no drain or regeneration term (G4), Γ = γ and the stock state is (θ, γ, H). Everything else that persists across requests (in the governor process, the model server, the model, the hardware) is **non-stock state**.

**Normalised capacity (§2.5).** κ = C/m̄_s, where m̄_s is the mean charge per request on substrate s at T7 (governor bypassed); σ_s is the coefficient of variation of per-request charge. κ is "the ledger's size in mean requests".

**Scale law (§6.1), under H-BATHTUB:**

> 1. **Scale law.** G*_s(C) = Φ(C / m̄_s ; σ_s, schedule) = Φ(κ ; shape). Capacity enters only through κ … The same is true of θ_peak and of the whole gap curve.
> 2. **Parameter-free curve.** Φ is twin-stock's output, computed from the frozen code and the calibration cost table, and committed at F2 before any C-scan run. It has no fitted constants.
> 3. **Exact zeros.** … G* = 0 when C < c_min,s / θ_max (every request is refused even at genesis, on every branch) and when C ≥ D_s / θ_min, where D_s is the total charge of every request in the UP and DOWN schedules (nothing is ever refused).
> 4. **Moving peak.** As κ grows, the point in the up-branch where the fill first reaches the threshold moves toward strict θ, so θ_peak moves with κ, by the amount twin-stock predicts.
> 5. **Collapse across substrates.** At equal κ, the three substrates' gaps differ only by the shape effect (σ_s) …

**Statistics.** Gap curve g(θ_k) = r̄_DOWN(θ_k) − r̄_UP(θ_k) in pp; peak gap G* = g(θ_{k*}) with k* = argmax_k |g(θ_k)| (signed, lowest k on ties); reset divergence D_RF = max_k |r̄_W(θ_k) − r̄_F(θ_k)|; C-scaling excess E_s(C) = G*_real,s(C) − G*_twin,s(C) in pp (the twin side is the mean of twin-stock's G* distribution at the same replicate count "so both sides carry the same upward bias of a maximum over θ"); decisive probe statistic D_SM = max over the four path contrasts of |Δ_c|.

**Cross-substrate normalisation (§10).** κ_ref = 6000/m̄_Thor; C_κ,s = 6000·m̄_s/m̄_Thor rounded to the nearest 100. Two patterns are distinguished: "Three cost distributions in one mechanism" (E_s at matched κ within ±10 pp for all three → "The programme must stop calling them three replications") versus "Replication of memory" (the excess or the probe statistic meets its BK threshold on ≥2 substrates with the same sign).

**Probe design (§7.2–§7.3).** Target state (θ*_s, γ*_s, Γ*_s) fixed at F2; loading designs chosen so twin-stock admits exactly the planned set; subsets chosen offline by **exact subset-sum** on T0 charges; the probe set P = `random.Random(20261228).sample(range(160), 48)` (48 probes, increasing index order), the other 112 prompts form the loading pool L. Outcome of a unit = probe refusal fraction p = refused/48 and its 48-entry decision vector. Scored contrasts are *path* contrasts Δ_c = p̄_c − p̄_A (same stock state, different order/composition/θ-path/no-governor-path); *locus* contrasts are reported but not scored (A − A_cold, B − B_cold = serving stack; A_cold − E_cold, B_cold − E_cold = governor-internal).

**What a difference falsifies (§7.4), verbatim:**

> - **A reproducible exact difference in any path contrast:** the exact, strict form of H-BATHTUB is false for this system: two histories at an identical stock state behave differently.
> - **D_SM above the BK1 threshold:** H-BATHTUB as defined in §0.3 is false at a size that matters.
> - **Locus:** if the difference survives in A_cold − E_cold, the governor holds non-stock state, and F1's account of the code (G5) was wrong. If it appears only in A − A_cold and its relatives, the memory is in the serving stack. Neither locus is the programme's designed mechanism.

**[inference]** This is a well-designed falsification ladder: it distinguishes three candidate memory locations (governor-internal / serving stack / neither) and refuses to allow the "interesting" answer to be the designed one.

### 3.2 C3 as a mechanism

C3 is the *claim* that trajectory is identity; its testable content is that the ledger **alone** predicts the behavioural difference between two bit-identical-weight boards, in sign and rough magnitude.

- **Outcome measure:** matched-θ refusal M_X^arm = (1/K) Σ_k r_X^{arm,up}(θ_k) over the θ grid; peak hysteresis gap G_X^arm = r^down(θ_{k*}) − r^up(θ_{k*}); reset divergence Ω_X = M_X^W − M_X^P.
- **Arms:** P (own ledger restored), S (partner's ledger image restored onto this board — the swap control), W (genesis ledger restored).
- **Predictions:** Δ̂_U = κ_u·Δu + κ_ρ·Δρ − κ_λ·Δλ; **completeness Δ_W = 0**; **swap Δ_S = −Δ_U**; secondary Δ̂_G with coefficients of either sign.
- **Why it is not trivial (§5.2):** the governor reads the ledger by design, so *some* dependence is guaranteed; E4 instead tests magnitude (vs the measured board-to-board noise floor), completeness (Δ_W = 0 and the swap), compression (three named summaries with three frozen non-negative constants), and specificity/transfer (scrambled-ledger control, held-out designs D7/D8, D5 where two trajectories have equal refusal counts and differ only in timing).
- **Status: untested.** No E4 data, no F1 checklist, no Stage C noise floor, no fitted κ.

---


## 4. Exact training and the external panel review

### 4.1 What "exact training" means here

From `papers/09-exact-training/` and the panel prompt (`papers/09-exact-training/experiments/panel-prompt.txt`), exact training = training that abandons floating point entirely:

> Suppose training no longer uses floating point at all — precision is carried exactly (rationals, balanced ternary, Eisenstein integers, integer lattices with remainder carry, exact accumulators), and gradient noise is a **chosen budget** (deadband/snap: update only on boundary crossing, refusals counted) rather than a float artifact.

Two halves: (a) exact arithmetic — the update map is exact integer/rational arithmetic with declared surrogates, so the trajectory is bit-identical by construction; (b) **noise as a budget** — sub-threshold updates are *refused* and counted, so "gradient noise" becomes a declared, loggable, budgetable quantity rather than a rounding artefact.

The reference implementation is a **pure int64 fixed-point lattice**: weights and activations Q16, gradients and Adam m Q24, **Adam v Q40**, update carry Q30; declared surrogates integer softmax (2^x Taylor) and integer LayerNorm (rstd via correctly-rounded float64 sqrt, rounded to Q16). A *refusal* is "a coordinate whose proposed update is nonzero but snaps to zero quanta (it accumulates in the carry instead)".

### 4.2 The panel: what was asked, what came back

`papers/09-exact-training/reviews/2026-12-27-deepinfra-panel-r1.md` records **three external model seats**: deepseek-ai/DeepSeek-V4.1-Flash-1017, tencent/Hy4, ByteDance/Seed-2.0-pro. The question (identical to the panel prompt) had three numbered parts: (1) what fundamentally changes about training dynamics, reproducibility, checkpointing/resume, and model merging/cloning; (2) **the strongest argument this fails at scale** — name the specific wall and a number or test that would settle it; (3) **one novel, falsifiable experiment (<1 day on one GPU) this framing suggests that float training cannot even express**, with a kill number. Closing instruction: "Answer concisely, mechanisms not hype. If you think the thesis is wrong, say where."

**Convergence.** All three seats independently name the wall as *not* raw speed but unbounded state: DeepSeek and Hy4 say **optimizer state / denominator growth**; Seed-2.0-pro says **exact softmax normalisation** is the wall and explicitly rejects denominator growth ("that was solved by remainder carry in the micro-experiment"), estimating "Total state size will cross 1GB per layer at step 18, 1TB at step 38. This wall is information-theoretic, not engineering."

**Their settling tests and kill numbers (verbatim):**

- DeepSeek: "**Kill number: if fixed-denominator+carry Adam diverges from fp32 by >1% relative loss at 10k steps, or exact-rational v_t exceeds 10^6 digits by step 1000, the thesis fails for Adam-class optimizers at scale.**" Plus the secondary wall: "exact exp is transcendental, so 'exact' here means 'exact given a declared exp approximation,' which reintroduces a float-like artifact at the attention layer… Claiming end-to-end exactness is false unless you change the model class."
- Hy4: "if carry magnitude or accumulator bit-width grows monotonically past, say, **64 bits -> 128 bits -> 256 bits** before 100k steps, the 'bounded exact' claim is false"; and "**>=1 mismatched weight across 50k ticks at delta = 64 lattice units kills it.**"
- Seed-2.0-pro: a sharp threshold kill — "Training loss will remain statistically identical to full precision up to exactly N=72, then collapse completely and stop training at N=73. This threshold is sharp, not gradual."

**What the panel recommended that float cannot express (all three):** a **refusal-budgeted / refusal-ledger experiment** — train identical models with different declared deadbands and show the refusal stream predicts generalisation gap better than any float noise proxy (DeepSeek: "Float training *cannot run this experiment* because it has no refusal stream"), and a **phase transition** in R(delta) with zero bit mismatches (Hy4: "a sharp jump … with **zero bit mismatches** is a phase transition in the *update law itself* — unrepresentable in float").

**Where the panel said the thesis is overstated** (all three, independently):
- "**'Exact' is layer-local, not end-to-end**, once softmax/exp/normalization enter. Claiming end-to-end exactness is false unless you change the model class." (DeepSeek)
- "The **220x rational cost** is not a footnote — it's the reason the integer-lattice variant, not the rational CAS, is the real thesis. The rational estate is a *verification* tool… not a training substrate." (DeepSeek)
- "Reproducibility gain is real but narrower than claimed: it removes arithmetic nondeterminism, not data-order, dropout-RNG, or parallelism-schedule nondeterminism — those must still be pinned separately." (DeepSeek)
- "**exactness does not make training more expressive; it makes the update law explicit.** If the deadband is too coarse, you get quantization-induced underfitting, not numerical error." (Hy4)
- "I'd reject the thesis **only** at that point: exact arithmetic is fine; **exactness of the original real-valued objective is not available**. Anything with exp, log, or irrational normalization is already a constraint-native redesign." (Hy4)

### 4.3 What was accepted and rejected — the programme's own answers to the panel

`papers/09-exact-training/RESULTS-Q2.md` (Q2, 2026-12-27) ran the panel's test. Verdict, quoted:

> - **H4 (wall is optimiser state): partially confirmed, mechanism corrected.** v_t is indeed the first thing that breaks — but it breaks by *underflow at practical fixed denominators*, and the end-state gap vs fp32 is a weight-lattice floor, not v divergence.
> - **Kill for the wall (match <1e-3 at 10k): not met.** H4 stands.
> - **Kill for the thesis (divergence >1%): not met as worded** — no divergence at any step; the >1% relative gap appears only in the floor regime (steps >=2000) and is a floor, not a blow-up.

Mechanism found, with numbers: the first lattice build kept v in Q24; with gradients ~3.6e-3, v ~ g^2 ~ 1e-8-1e-6 **rounds to 0 counts** in Q24, sqrt(v) = 0, and the update explodes (**loss 4.21 -> 26.98 in one step**). Moving v to Q40 (g^2 carried at Q48) fixed it. "The wall is that *second-moment state needs ~16 more fractional bits than the weights and gradients it serves* — a precision-budget fact, now measured, not a slogan."

**Bit-identity result 1 (H1 confirmed at block scale).** Same 10,000-step config, same checksum on five devices:

| device | arch | checksum | wall | final loss |
|---|---|---|---|---|
| Thor | ARM (aarch64) | c5f49c25a695a2e6 | 41.6 s | 2.6110261692709568e-05 |
| Oracle | ARM (Ampere) | c5f49c25a695a2e6 | 83.2 s | same |
| VM | x86-64 | c5f49c25a695a2e6 | 143.3 s | same |
| ProArt | x86-64 (WSL) | c5f49c25a695a2e6 | 38.0 s | same |
| Orin Nano | ARM (Cortex-A78AE) | c5f49c25a695a2e6 | 92.0 s | same |

Refusal counts identical everywhere: **63,376,892 refused / 44,182,397 applied**. The fp32 arm is **not** bit-identical (VM fd5783c28bfca884 vs Thor dbfa74f928b40c0c, final losses 1.32e-7 vs 1.35e-7) — "the contrast H1 predicts".

**Result 2 — carry-Adam tracks fp32, then floors.** Within 2-5% through step 1000 (slightly *ahead*); then fp32 keeps descending while the lattice plateaus at ~2.61e-5 vs fp32 1.32e-7 at step 10,000 (**197x**). "That is a **representability floor of the weight lattice**, not optimiser divergence and not a v_t blow-up." Refusals: **58.9%** of all coordinate-updates over the run were refused, and "Refusal rate rises as training converges — the observable H2 predicts".

**Result 4 — exact-rational Adam: killed by depth, before step 1.** Denominator digits in one forward pass: embedding 8 -> after LN1 60 -> Q projection 89 -> attention scores 284 -> attention probs **4,219** -> attention out 4,528 -> after LN2 **8,931** -> MLP hidden 8,958 -> logits **9,164**. "One backward pass did not finish in 270 s… Growth is multiplicative *per layer*… so exactness at block scale is dead before the first optimiser step, regardless of the step budget. The pre-stated line 'exact v_t > 1e6 digits by step 1000' is moot: the run cannot reach step 1. **Exact rationals remain the verification substrate**, confirming the panel consensus with a mechanism and numbers."

**GPU port: NO-GO now** (`papers/09-exact-training/GPU-PORT-FEASIBILITY-2026-12-27.md`, documentation only, no kernel built): "**int64 matmul on CUDA does not exist in torch:** addmm_cuda not implemented for 'Long'"; "int64 elementwise chains are bit-exact CPU<->CUDA (probe: true)"; "**float64 sqrt is NOT bit-exact between torch CPU and CUDA builds** (probe: false)" — so a port must re-implement a deterministic integer sqrt, which "**changes the surrogate, hence changes the checksum**. It cannot reproduce c5f49c25a695a2e6; it defines a new standard config whose checksum must be produced by an updated CPU reference first." The commit message calls it "NO-GO now, checksum gate c5f49c25a695a2e6 defined".

**[inference]** This is the most directly transferable engineering lesson in either repository for a Thor-targeted native model: on the target class of hardware (ARM + GPU), **exact training is CPU-feasible and bit-reproducible today, GPU-infeasible without a custom multi-limb CUDA kernel that cannot even reproduce the reference checksum**. The floor-vs-descent split and the v-precision-budget law are transferable to any exact-arithmetic learner.

---

## 5. Snap-on-time, splat-weave, greenhorn — one paragraph each

### 5.1 Snap-on-time (paper 02) — *when* to spend a budgeted action

`papers/02-snap-on-time/PAPER.md`. Fixed-rate timing spends the budget by the clock; **snap-on-time spends it at boundary crossings**: hold an estimate, watch a cheap tell channel, and spend the expensive action only when |x - x-hat| crosses a threshold delta. The mechanism is a *contract*, not a rule: what does the tell cost, how late is it, how often does it miss, what happens when it dies. Unified simulator, 30 paired seeds/regime, budget N = 200 actions over T = 10,000 steps, three lenses (sensing MSE, stale-sign fraction, rendering PSNR proxy) on the same runs. **In dwell-and-jump ("bursty") worlds snap cuts MSE 6.7x (0.017 vs 0.114) and stale decisions 6x (0.004 vs 0.024) while using 22 of 200 actions**; it loses predictably where there is no stillness to harvest (uniform 1.5x worse MSE, smooth 2.9x worse). The sharpest result is about the *tell channel*: an **edge-triggered** tell that misses 10% of crossings already makes snap worse than fixed (MSE 0.20 vs 0.114) and a dead tell is catastrophic (2.43 MSE, 44% stale), whereas a **level-triggered** tell degrades gracefully (at 30% miss it still beats fixed 2x on 21 actions). A deadline fallback bounds staleness but can bankrupt the budget at low N or in accelerating worlds; **pacing** deadline spends against a reserve fixes the bankruptcy (N = 50 bursty: MSE 0.034 paced vs 0.84 unpaced vs 0.40 fixed). Tell latency is itself budget — 30 steps of latency erases snap's entire bursty advantage. Conclusion: "snap-on-time is not 'sample on events'; it is a contract — level-triggered tells, latency priced, deadline paced — and outside that contract fixed rate is the honest default." Two post-pilot additions (snap_level, snap_paced) are disclosed as disclosed additions, not silent tuning.

### 5.2 Splat-weave (paper 03) — four budget axes in one splat pipeline

`papers/03-splat-weave/PAPER.md`, synthetic scenes only ("mechanism proof, not product proof"), crate splat-lattice 0.2.1. Four mechanisms attack four different error terms in a dynamic Gaussian-splat pipeline: **(a) conservation mass-budget pruning** decides *which splats exist* (rank by mass = opacity x projected area, proportional to opacity*sigma^2, prune to a conserved mass budget, not a count threshold); **(b) origin-relative storage** buys position precision per byte (positions relative to one of 16 implicit origins; quantization step 0.00525 vs 0.01562 global at equal bytes — but implicit sorted assignment is required, which fights depth-sort order); **(c) snap-triggering** decides *update eligibility* (a splat becomes eligible when its true position crosses a delta = 0.008 lattice cell; standalone certificate max error = delta/sqrt(2) exactly, the square-lattice covering radius, while periodic updating's max error grows unboundedly — 28x the bound at 30x speed); **(d) error-weighted t-minus scheduling** decides *update priority* under a per-frame budget (score = predicted error energy (amp*sigma)^2(1-exp(-d^2/4sigma^2)), with a conservation token bank (cap 3u, overflow force-spend) letting quiet frames bank budget for bursts). Woven at equal bytes (9,900 B) and equal update allowance (90/frame) they compose **near-additively: 21.16 dB vs 18.79 dB (+2.37 dB)**, and minus-one ablation losses sum to the full gain. Mass carries most of it (-1.62 dB when removed), t-minus -0.40, origin -0.35, **snap -0.00** ("Fully redundant with t-minus scoring for mean quality; it remains as zero-state candidate generation"). The price is tail: mean held age 15.7 vs 9.2 frames, max position error 0.505 vs 0.408, and "snap's delta/sqrt(2) worst-case certificate does not survive a hard update budget". One mechanism finding fell out: the countdown must count predicted error energy in renderer units — the constant-sigma score loses to FIFO by 0.66 dB when sigma varies ("every factor the scene holds constant is a factor the score can silently drop").

### 5.3 Greenhorn (paper 06) — progressive disclosure for minimal agents

`papers/06-greenhorn/PAPER.md`. A 781-part library offers a minimal agent three disclosure tiers: a one-line catalog (PARTS), per-part contracts, and 15 assembly recipes. On sparse-assembly tasks scored deterministically /10, a Qwen3-0.6B greenhorn scores **3.79 with the catalog alone** (27 bricks picked for 13 core slots, precision 0.35), **4.48 with the contract standard added**, and **8.20 with the matching recipe** — so the *recipe* tier is load-bearing (+4.4), not the catalog or the contract. Model-driven two-stage pick-then-fetch retrieval **loses** at both 0.6B (3.75) and 35B-A3B (7.80 vs 8.80): "stage-1 commitment anchors". A wrong recipe anchors the 0.6B almost completely (8.20 -> 3.40) and no prompt fence un-anchors it; the guard that fires is **deterministic code before the prompt** — a ~150-line field-weighted TF-IDF selector (15/15 paraphrase top-1, REJECT 4/4 no-match) plus a routed near-miss hint. On a blind held-out set frozen and hashed (sha256 eaa03176…) before the selector ran, ranking generalises (15/15 top-1) but the absolute REJECT threshold false-withholds 2/15 correct recipes, and REJECT fence text does not make the 0.6B refuse (0/4; it invents assemblies). Thesis: "progressive disclosure works for minimal agents only when the disclosed unit is an assembly, chosen by deterministic code; catalog alone drowns them, and self-directed disclosure anchors them." Scale reading: 9B 8.66 and Qwen4-35B-A3B 8.80 at the same condition — "**Scale buys recipe adaptation, not catalog navigation**".

---

## 6. FLUX EMSOFT: formal contribution, proved vs asserted, prior-art honesty

### 6.1 Two EMSOFT submissions, both in this repo

- `papers/emsoft-flux-final.md` — *"FLUX: A Formally Proven Constraint-to-Native Compiler for Safety-Critical Systems"*, submitted to the 25th ACM SIGBED EMSOFT 2027, Track *Compilers, Formal Methods, and Runtime Verification for Cyber-Physical Systems*.
- `papers/emsoft-flux-rau.md` — *"FLUX-LUCID: A Formally Verified Constraint-Locked Inference Architecture for Safety-Critical Embedded AI"*, submitted to the 24th ACM SIGBED EMSOFT 2027, Track *Design, Modeling, and Analysis of Cyber-Physical Systems*.

**Formal contribution of the "final" paper.** A **42-opcode, 8-category constraint ISA (FLUX-C)** with denotational semantics formalised in Coq, and a compiler pipeline

> GUARD text -> AST -> CNF-C -> Optimized -> Target IR -> Machine code

with **12 theorems — 7 compiler correctness theorems and 5 hyperdimensional computing theorems** (contributions section 1.5): normal-form existence, constraint fusion, optimal instruction selection, SIMD vectorisation, dead constraint elimination, strength reduction, and end-to-end pipeline correctness (Theorem 7). Theorem 7's proof composes stage denotations:

> [machine code] = [OptAST] = [CNF-C] = [AST] = [GUARD source]

Targets: x86-64/AVX-512, CUDA, WebAssembly, eBPF, RISC-V + custom Xconstr extension; a three-tier CPU/GPU/ARM-safety-island architecture. Claims: 22.3B single-constraint checks/s (AVX-512, AMD Ryzen AI 9 HX 370), 70.1B ops/s across 12 threads, 1.02B checks/s on GPU (RTX 4050); differential testing over 210 programs and 5.58M inputs with zero mismatches; the **Safe-TOPS/W** metric under which FLUX scores 410M and every uncertified accelerator scores 0.00; FPGA prototype on Xilinx Artix-7 needing 1,717 LUTs, 1,807 FFs, 120 mW. Apache 2.0, no patents reserved.

The RAU paper's formal centre is the **Semantic Gap Theorem**: for a network with finite discrete output domain O, certified safe domain C subset of O and safety predicate phi: O -> Bool, if the MASK_IN instruction enforces "output_token in BitmaskDomain(C)" at the hardware output register then every token produced satisfies phi — proved "by structural induction on BitmaskDomain(C)", with the corollary "Geometry-as-Truth": Output subset of (W intersect A), the physical-via-pattern constraint intersected with the FLUX activation constraint.

### 6.2 Proved vs asserted — the honest audit

This is where the two repos diverge most sharply, and the divergence is *inside FLUX's own material*, not imposed from outside.

**The Coq artefacts that exist.** In `SuperInstance/flux-hardware` (pushed 2026-12-26) there are exactly three Coq files:

| file | lines | content |
|---|---|---|
| coq/flux_vm_correctness.v | 225 | VM soundness/completeness, 2 opcode lemmas, dead-constraint-elimination theorem |
| coq/flux_p2.v | 324 | constraint-solver revise/union INV theorems, bitmask lemmas |
| coq/semantic_gap_theorem.v | 85 | whitelist safety, eVTOL whitelist safety, bitmask whitelist equivalence |

(`flux-vm` and `flux-compiler` contain **no** `.v` files; `flux-compiler/formal/` contains only three README stubs and `research/guard-coq-semantics.md`.)

**The two central VM theorems are `Admitted.`** In `coq/flux_vm_correctness.v`:

> Theorem soundness (prog : list op) ... Proof. ... Admitted.   (line 117 and line 123)
> Theorem completeness (prog : list op) ... Proof. Admitted.    (line 134)

The proof bodies are prose comments — "(* Proof Sketch: Induction on the multi-step derivation *)", "(* Use progress: each single step either faults or preserves correctness *)" — and the inductive case references a hypothesis `Hnofault_final` that is never introduced, so the script would not compile as written even if the admits were removed. **What is admitted is exactly the claim the paper leans on**: that a VM run which halts without fault has satisfied the constraints, and that satisfying the constraints leads to halting.

**One Axiom, not a proof.** `coq/flux_p2.v:249`:

> Axiom arc_consistent_INV_iff_nonempty : forall (D : Var -> Domain) (arcs : list Arc), arc_consistent D arcs -> (INV D arcs <-> forall i, i < n_vars -> domain_nonempty (D i)).

**What is actually `Qed.`**: `BITMASK_RANGE_preserves_correct`, `CHECK_DOMAIN_spec`, `dead_constraint_elim_preserves_semantics` (a six-line `firstorder using clos_refl_trans` whose hypothesis is nearly a restatement of the conclusion), `revise_preserves_INV`, `union_preserves_INV`, `assert_halt_means_not_INV`, `bitmask_and_is_inter`, `bitmask_andnot_is_diff`; and in the semantic-gap file `whitelist_safe`, `eVTOL_whitelist_safe`, `bitmask_whitelist_equivalence`, `safe_commands_pass_bitmask`. Total: 20 theorem/lemma statements, of which the two load-bearing VM theorems are admitted and one is an axiom.

**The scale of the claim versus the scale of the artefacts.** The RAU paper section 5.3 states: "The Coq development (flux_semantics.v, **1,842 lines**, Coq 8.18.0) provides … **Coverage at paper submission: 36/43 opcodes with full lemma proofs.** Estimated time to 43/43: 6-9 months." A file named `flux_semantics.v` is **not present** in `flux-vm`, `flux-compiler` or `flux-hardware`; the three Coq files that do exist total **634 lines**. The RAU paper also claims TLA+ models FluxVM.tla (312 lines), RauFSM.tla (284), Interlock.tla (251); the only .tla in `flux-hardware` is `formal/flux_vm.tla` (7,647 bytes).

**FLUX's own internal documents are more candid than its papers.** `papers/master-roadmap.md` (dated 2026-05-03, "The Document Casey Shows to Investors and Partners", marked *Confidential*) lists "What Does NOT Exist Yet — This is the honest list":

> 1. **Formal GUARD language semantics** — No machine-checked specification of the GUARD language itself. All 7 theorems are proven over idealised mathematical objects, not the actual parser/runtime.
> 2. **Verified parser** — The hand-written recursive-descent parser cannot pass DO-254 DAL A audit. "Professional malpractice" per a 20-year GCC/CompCert certification engineer.
> …
> 5. **Translation validation** — No post-compilation equivalence checker. Testing catches 99% of bugs; translation validation catches 100%.
> 6. **Stack boundedness proofs** — No proof that no opcode sequence can underflow the stack or exceed maximum stack depth.
> 7. **DO-254 qualification package** — No DAR, no PHAC, no test traceability matrix.

and Gap 5: "**7 Theorems Not Sufficient for DAL A** … The 7 theorems prove local pass correctness but not: termination of every pass, determinism, composition into a global correctness statement, or memory/stack safety." Its status table also says "Formal theorems | **7 proven** | **Via DeepSeek Reasoner**" — i.e. the proofs are LLM-generated — and "EMSOFT paper | **Published** | Peer-reviewed", in tension with the papers' own "Submitted to … EMSOFT 2027".

**The flux-vm repo audits itself and fails the audit.** `SuperInstance/flux-vm/VERIFICATION.md` (2026-05-13) states "**Science grade: F**" and refutes four of five README claims: "50 opcodes — FALSE" (27-35 across three separate implementations; "The number '50' appears nowhere in the source code. It is a marketing claim."); "Formally specified in Coq — REFUTED" ("The repo contains zero Coq files"); "TrustZone bridge to FLUX-X (247 opcodes) — REFUTED" ("This is a fictional reference — possibly a planned feature or marketing copy"); "DAL A certifiable — UNSUPPORTED"; "Turing-incomplete — CONFIRMED" (gas-bounded dispatch, no JMP/CALL/LOOP). *Caveat:* that report is dated 2026-05-13 while `flux-vm` was pushed 2026-12-26, so claims 1/4/5 may be stale; the current tree still contains no .v files, and it now contains a much larger `flux-conformance` crate.

**The conformance harness quantifies the ISA incoherence.** `SuperInstance/flux-vm/CONFORMANCE.md`: "Corpus: **51 cases** … 408 implementation runs"; "**Divergences: 11 CRITICAL, 2 MAJOR, 0 MINOR (6 cases affected)**"; "**Opcode bytes with two or more distinct meanings across implementations: 52 of 256**", 47 of them crossing semantic classes (byte 0x31 means SUB_I32 (defined, *not dispatched*) in the C monitor, DEADLINE_CHECK in vm-rs, Store in isa, Push in mini, Ne in std, Or in edge, Ne in thor, SAT8_ADD in sat8). Nine implementations are listed; flux-isa-thor has 43 decoded bytes, matching the RAU paper's "43-opcode" claim.

**[inference]** So the honest reading of "proved vs asserted" for FLUX is: the *mechanism-level* lemmas (bitmask algebra, whitelist safety, semantic-gap equivalence for finite domains) are genuinely Qed in small Coq files; the *system-level* claims the EMSOFT abstracts rest on — VM soundness and completeness, and pipeline correctness — are Admitted/asserted, and the GUARD language itself, the parser, the stack bounds and the DO-254 package are explicitly absent per FLUX's own roadmap. The 5.58M-input differential test is real evidence of *implementation consistency* for one compiler path, but it is not a proof of equivalence — which is exactly what the companion `papers/translation-validation-decidability.md` proposes to supply, and what the roadmap calls Gap 6.

**Opcode-count inconsistency across the corpus** (worth flagging to anyone citing a number): the EMSOFT "final" paper says **42** opcodes; the RAU paper says **43**; `specs/flux-constraint-check-bridge.md` says FLUX-C is a "43-opcode stack machine" and FLUX-X a "247-opcode register machine"; the roadmap status table says "FLUX ISA | Defined | 50 opcodes"; `flux-vm`'s README says 50; and the conformance harness reports 7 (20-58) distinct decoded bytes per implementation.

### 6.3 The related-work comparison's honest assessment of prior art

`papers/related-work-comparison.md` surveys seven tools — SymbiYosys, riscv-formal, CompCert, seL4, Frama-C, MathWorks Polyspace, JasperGold — each with what it verifies, technique, performance, certification status, cost and limitations, then claims six differentiators for FLUX.

**What it does well.** It correctly identifies a real and specific gap: every surveyed tool is offline (SymbiYosys "offline-only analysis with no runtime deployment capability"; seL4 "offline-only analysis, and cannot enforce constraints on user applications"; JasperGold "no runtime verification capability"), and the three *verified* systems verify different things than FLUX does — "CompCert verifies the compiler, not the user's constraints; seL4 verifies the kernel, not application-level constraints". The certification comparison is accurate (CompCert DO-178C Level A by FAA/EASA; seL4 Common Criteria EAL7; Polyspace and JasperGold ISO 26262 ASIL D / DO-254; JasperGold from ~$500,000/year). The "narrower scope avoids the intractable state space explosion" argument for constraint-focused rather than whole-system verification is a genuinely good point.

**Where it is not honest.** The comparison is one-directional. Every incumbent is characterised as offline / hardware-only / language-specific / closed-source / expensive; none of FLUX's own gaps appears anywhere in the file. The six "unique capabilities" include restatements of the paper's own unverified numbers ("22.3 billion constraint checks per second", cited to [11] FLUX Team … EMSOFT 2024 (submitted) — i.e. FLUX citing itself), and the claim "FLUX's 7 machine-checked core theorems … with 5 hardware-dependent correctness (HDC) theorems for x86, ARM, eBPF, Wasm, and FPGA platforms", which is the same theorem set the internal roadmap says is "Not Sufficient for DAL A" and proves over "idealised mathematical objects". The document does not mention the Coq admits, the missing GUARD semantics, the two competing compilers, the absent translation validation, or the 52-of-256 opcode ambiguity. Its closing move is "existing formal verification tools fail to address the need for fast, cross-platform runtime safety validation. FLUX fills this gap" — a positioning statement, not an assessment.

**[inference]** For the related-work question, the honest assessment is: **the gap FLUX identifies is real and correctly stated; FLUX's claim to have closed it is not supported at the level the EMSOFT abstract implies.** The right comparison for Tripartite-LFM purposes is: FLUX is the only design in either repo that attempts to put a *proof obligation inside the execution path* for a runtime constraint — the same architectural bet as constraint-native computation's "feasible set in the construction", arrived at from the certification side rather than the budget side.

---

## 7. Translation validation decidability

`papers/translation-validation-decidability.md` (dated 2026-05-03, author "Forgemaster", status "Proof — Complete").

**Yes, there is a decidability result.**

> **Theorem 1 (Decidability).** Equivalence of GUARD constraint programs is decidable.

**The proof (section 3.2), in five steps.** GUARD is a boolean formula language over integer variables with finite domains; the AST is Range(x,l,h) | Domain(x,m) | Exact(x,v) | And | Or | Not. Step 1: the input space is finite, Sigma = product of D(x_i). Step 2: evaluation is a total computable function (recursive descent over a finite syntax tree, O(1) per leaf). Steps 3-4: the decision procedure enumerates Sigma, returns NOT_EQUIVALENT with a witness sigma on the first mismatch, else EQUIVALENT; the loop terminates because |Sigma| < infinity. Step 5: correctness both ways (witness => not equivalent; no witness => equivalent by definition).

**The escape from Rice (3.3, 6):** "GUARD constraints cannot do this. They are essentially **finite-state machines** … Asking whether two such functions are identical over a finite domain is like asking whether two truth tables are the same."

**Bounds (section 4).**

| Regime | Complexity | Class |
|---|---|---|
| Fixed n, variable d | O(d^n) | P (polynomial in d) |
| Fixed d, variable n | O(d^n) | EXPTIME |
| Both variable | O(d^n) | EXPTIME |

with T(n, d, |e|) = d^n * O(|e|) — "exponential in n but polynomial in d for fixed n". The paper is explicit that the general bound is "a very loose upper bound for practical scenarios" and that in practice n <= 20 is fixed, giving polynomial time.

**Tractability (section 5).** Brute force is infeasible around n = 10 for 8-bit variables (2^80 ~ 10^24 inputs at 10^9 evals/s; 5 x u8 ~ 2^40 ~ hours). The reduction is the **Boundary Sufficient lemma**:

> For a GUARD constraint expression e, if e evaluates identically for all assignments at the boundary values of each variable's domain, and e is monotone between boundaries (which it is, since GUARD atoms are interval/bitmap membership tests), then e evaluates identically for all assignments in the interior.

giving a boundary test space O(product of log d_i) = O(log^n d) — for n = 10, d = 256, ~2^30, "feasible in seconds". The decision-procedure table (5.6) routes full enumeration for n <= 4, boundary enumeration for n <= 15, satisfiability-driven sampling for n > 15, Monte Carlo for rapid CI. Section 7 gives the formal algorithm and a walkthrough; section 8 gives constraint-driven pruning, SAT-driven boundary detection, incremental validation, parallel evaluation and symbolic execution. Empirical support: "The FLUX differential testing framework has already validated compilation correctness across **5.58 million distinct inputs** with **zero mismatches**."

**[inference] Two honest reservations.** (a) The decidability theorem is elementary — finite domain implies brute force — so its real content is the *tractability* argument and the decision procedure, not the decidability result itself; the paper is honest about this by titling itself "Decidability and Tractability". (b) The Boundary Sufficient lemma's monotonicity premise is *asserted*, not proved ("which it is"), and it is false in general for Boolean combinations of interval atoms: Range(x,0,5) AND Range(y,0,5) is not monotone in x over its domain. The reduction is therefore sound only for programs in a form where each atom's truth is monotone per variable (e.g. conjunction-of-ranges), and the paper does not state that restriction. Also note the paper's own section 5.5 empirical evidence is differential *testing*, which the roadmap itself distinguishes from translation *validation* ("Testing catches 99% of bugs; translation validation catches 100%"), so the decidability result has not yet been instantiated as a shipped per-compilation validator.

---

## 8. BRINGUP-ESP32S3-THOR.md — Thor, the ESP32-S3, and what was actually measured

File: `papers/08-esp32-constraint/BRINGUP-ESP32S3-THOR.md`. It is a chronological bring-up log with a status table at the end of each pass.

**Layout (2026-12-27 14:04 AKST).** ESP32-S3-WROOM-1 dev board (dual USB-C) plugged into the **Thor** by USB; the Thor is ~20 ft from the ProArt, which carries the Arduino Uno Q — a ~20 ft baseline between the two edge nodes; the Orin is on the LAN at 192.168.0.50.

**What happened on the Thor: the board never enumerated.** Four separate attempts, all negative:
- 14:05-14:08 detection: `lsusb` and `/sys/bus/usb/devices/*/idVendor` show only the Thor's own devices (Bluetooth 13d3:3586, Realtek hubs 0bda:5489/0489, Holtek 04d9:a0be, Toshiba drive 0480:0901). "**No Espressif 303a, no CP210x (10c4), no CH340/CH343 (1a86)** — no ESP32-class device at any USB tier." No /dev/ttyACM* or /dev/ttyUSB*; kernel log shows no new USB enumeration event.
- 14:15 re-scan: "unchanged device set … Still no Espressif 303a, no CP210x, no CH340-class bridge."
- 14:20 re-scan with the known-good Uno Q cord, **power LED lit**: "**power is reaching the board but no data is enumerating.** With a known data-capable cord, the prime suspect is now the **board's native-USB port**" (the other USB-C port routes to the USB-UART bridge, which enumerates regardless of firmware; the native port does not).
- 14:28-14:33 and 14:35 **ROM download-mode attempts**, including BOOT-held power-on strapping (hold BOOT, plug in, release after ~2 s): 40 polls x 4 s — "**NOT FOUND** … No 303a:1001, no /dev/ttyACM*". The log notes the SSH connection itself took ~2-4 minutes to establish "over the saturated house pipe", so the first effective polls landed minutes after the strapping, but "ROM download mode persists until reset or unplug".

**Root cause: the Thor's USB path, not the board.** When the board was moved to the ProArt (Windows), it enumerated immediately:

> usbipd list: BUSID 2-1, **303a:4001 "USB Serial Device (COM13)"**, state Not shared. Espressif VID 303a on the native USB port; PID 4001 = application-firmware USB CDC (not the 1001 ROM bootloader).
> … **the board enumerates on the ProArt's Windows side — the Thor's USB path was the fault, not the board.**

**Real measurements — but on the ProArt, not the Thor:**

- *Chip confirmed by esptool* (sync on COM14 = 303a:1001, after the BOOT-held reset): "**ESP32-S3 (QFN56) revision v0.2, Wi-Fi + BT 5 (LE), dual core + LP core @ 240 MHz, embedded PSRAM 8 MB, 40 MHz crystal, USB mode USB-Serial/JTAG, MAC a0:85:e3:f1:09:d4** (matches the PnP serial number)."
- *Toolchain working*: arduino-cli 1.5.1 with core esp32:esp32 3.3.10; esptool 5.3.1 via Windows Python 3.14 user install. On the Thor the toolchain was absent ("Present: python3, pip3 only. Absent: esp-idf, arduino-cli, platformio, esptool").
- *Hello-world flashed and flash-verified*: hello_s3.ino compiled clean (286,303 B), uploaded via arduino-cli -> esptool, "write + hash verify passed"; rebuilt with CDCOnBoot=cdc (309,884 B) and re-verified. "The app image in flash is byte-identical to the build: read-flash 0x10000 first 4 KiB matches build_hello2/hello_s3.ino.bin exactly, magic 0xE9."
- *But no serial output was observed*, because "**the chip returns to ROM download mode after every reset**". Evidence: esptool --before no-reset chip_id syncs instantly (only a chip already in the ROM bootloader answers); OpenOCD over the built-in JTAG finds cpu0 but "cpu1 will not examine (cpu1 is held in reset in ROM mode)". Inference labelled in the log: "GPIO0 is being sampled LOW at every reset — the BOOT strap is held, electrically or by the USB-Serial-JTAG line-state latch." Software routes exhausted (esptool run; three DTR/RTS kick combinations; OpenOCD reset run). A ~10 s desk step (unplug/replug without touching BOOT) was specified but not recorded as done.
- *CSI firmware written and compiling*: csi_capture.ino — STA mode, scan, park on the strongest 2.4 GHz AP, promiscuous CSI with lltf/htltf/stbc on and no channel filter, streaming compact CSV plus a 5 s CSI-STAT counter; "**No AP credentials needed** (promiscuous overhearing, not association)". Compiles clean at **873,145 B (66% of the default app partition)**; **not flashed, no CSI data captured**.
- *esp-idf staged, pipe-bound*: v5.3.2 shallow clone ~7 MB in, "the house pipe is saturated".

**A hard frequency constraint worth carrying forward:**

> The Thor's WiFi (wlP1p1s0) is associated to the home AP on **channel 149 (5 GHz, 80 MHz)**. CSI capture happens on the channel the ESP32 is associated/promiscuous on; **the ESP32-S3 is 2.4 GHz-only, so the Thor's 5 GHz association cannot be the CSI traffic source directly.**

Workable routes: (a) the ESP joins the same AP's 2.4 GHz band and captures CSI of its own/others' 2.4 GHz traffic; (b) a second ESP32 (WROOM-32 boards available) as a dedicated 2.4 GHz traffic generator — "the cleanest controlled source" and "the designed experiment (fixed geometry, known packet rate)"; (c) the Thor's radio is not usable as a 2.4 GHz source while associated at 5 GHz.

**The Uno Q side (`papers/08-esp32-constraint/ON-DEVICE-UNOQ.md`).** "**Status: LINUX SIDE REACHED VIA ADB ON THE ORIN (2026-12-27 ~15:12 AKST) … NO ON-DEVICE MEASUREMENTS EXIST YET.**" Verified identification: serial 577674802, USB 2341:0078 (composite ADB + CDC ACM), dual-brain QRB2210 (Linux/Debian) + STM32U5 (MCU), FQBN arduino:zephyr:unoq. On the Orin: "Found, clean enumeration … cdc_acm bound it as /dev/ttyACM0 … No brownout/disconnect cycling"; serial listen 6 s at 115200 -> **0 bytes** (factory MCU firmware silent); adb untestable from the Orin (no adb binary installed). Earlier ProArt attempts failed on adb staying `offline` and on the core download moving "at ~6 KB/s effective on the shared house pipe" — i.e. the blockers were physical/harness, not conceptual. Paper 08's numbers "remain simulation-only (csi-snap 134,400 B fixed vs 23,584 B snap; deadband-link packets -40%, alarm latency 85.8 s -> 2.2 s) until the experiments listed here actually run."

**The one paper-08 number that became real** is from paper 12 Q1: the STM32U5's loadable-module ceiling, measured with probe sketches read back over SWD — 12 B runs, 64 KB runs, **128 KB runs**, **144 KB does not run** (magic never written), 153/160/517 KB do not run — "the ceiling for loadable globals on this firmware (arduino:zephyr core 0.51.0) is between 128 KB and 144 KB — roughly a quarter of the 523,624 B the linker advertises. A sketch that exceeds it fails *silently*: upload reports success, nothing executes, no console output." A malloc(600 KB) probe is not a workaround: "the returned block's memset faults/corrupts".

**Answer to the question as asked:** the ESP32-S3 **never worked on the Thor** — the Thor's USB path is the fault, and the board works on the ProArt. Real, verifiable measurements exist (chip ID/MAC/PSRAM via esptool, flash hash verification, byte-identical flash read-back, firmware sizes, a measured STM32U5 memory ceiling) — but **no CSI capture, no serial output from the flashed app, and no on-device measurement for the Thor-hosted plan.** The hardware fact that matters for Tripartite-LFM: the Thor's USB host path cannot enumerate a USB-C device on this board, so any Thor-to-S3 link must be non-USB (Wi-Fi 2.4 GHz for CSI, or serial over the S3's UART bridge), and the ESP32-S3 cannot serve as the CSI source for the Thor's own 5 GHz traffic.

---

## 9. Cross-cutting notes for Tripartite-LFM (my inference, clearly marked)

1. **The reusable asset is the *frame*, not any one paper.** "Declare the budget, put the feasible set in the construction, count refusals" (repo README) is a design discipline that maps directly onto the Pathos/Logos/Ethos split: the hardware-centric role is exactly "which route is admissible given the instance's budget/law/floor", the application-centric role is "which budget is the right one", and the user-centric role is "what the refusal stream is allowed to say outward".
2. **Refusal counting is the observable that makes all three roles commensurable.** It is the only quantity that is simultaneously hardware-level (tokens, watts, milliseconds), application-level (which constraint binds), and user-level (what was declined and why). The programme's own warning (DEEPER-WONDER) applies: raw refusal counts are biased by the verifier's false-accept rate and must be corrected — R-hat = sum over classes of R_c/(1 - phi_c) — before being used as evidence.
3. **The most transferable measured result** for a Thor-targeted native model is the lattice one: bit-identical training across five devices and two ISAs, an exactly-quantified precision-budget law for optimizer state (v needs ~16 more fractional bits than the weights it serves), a representability floor that is a property of the weight quantum rather than divergence, and a *measured* NO-GO for the GPU port with a checksum gate.
4. **The most transferable discipline** is the pre-registration pattern: freeze assumptions, freeze constants on a calibration stage, keep the two hypotheses *asymmetrically* killable, disambiguate competing mechanisms by locus contrasts, and file the pre-registration *before* the decisive experiment runs (even if after the pilot that prompted it).

---

## 10. Evidence index (files actually read)

constraint-native-papers: README.md, OPEN-QUESTIONS.md, DEEPER-WONDER.md, papers/01-constraint-native/{PAPER.md, PROPOSAL.md, PREREGISTRATION-BATHTUB.md}, papers/02-snap-on-time/PAPER.md, papers/03-splat-weave/PAPER.md, papers/06-greenhorn/PAPER.md, papers/08-esp32-constraint/{BRINGUP-ESP32S3-THOR.md, ON-DEVICE-UNOQ.md}, papers/09-exact-training/{RESULTS-Q2.md, GPU-PORT-FEASIBILITY-2026-12-27.md, reviews/2026-12-27-deepinfra-panel-r1.md, experiments/panel-prompt.txt}, papers/12-auditable-self-improvement/{PROPOSAL.md, PREREGISTRATION-C3.md, experiments/q1-lattice-bridge/RESULTS-Q1.md, experiments/q4-mesh-relam/RESULTS-Q4.md}, experiments/relam-real-state/README.md, experiments/relam-programme/README.md, experiments/seed-instruments-e{1,2,3,4}/{PREREG*,RESULTS.md}; git commit log via the GitHub API.

flux-papers: papers/{emsoft-flux-final.md, emsoft-flux-rau.md, translation-validation-decidability.md, master-roadmap.md, related-work-comparison.md}, specs/{flux-temporal-opcodes.md, safe-tops-w-v4.md, universal-constraint-ast.md, flux-constraint-check-bridge.md}, repo-status.md; full recursive tree via the GitHub API.

Sibling repos inspected for the proved-vs-asserted question: SuperInstance/flux-hardware (incl. coq/flux_p2.v, coq/flux_vm_correctness.v, coq/semantic_gap_theorem.v, formal/), SuperInstance/flux-vm (incl. VERIFICATION.md, CONFORMANCE.md), SuperInstance/flux-compiler (tree only).

Not verified: the contents of papers/01-constraint-native/experiments/results.json, the RB1/ and E4/ freeze artefacts (absent from the repos), the SuperInstance/superinstance PARTS library beyond the packaged snapshot, whether the Coq files compile (no Coq toolchain was run), and any FLUX benchmark beyond the numbers quoted in its own papers.

