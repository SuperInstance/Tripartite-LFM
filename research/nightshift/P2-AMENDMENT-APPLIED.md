# P2 amendment applied to the accountable-emergence v1 spec

**Date:** 2026-12-31 (nightshift). **Author:** nightshift spec-maintenance worker.
**Status:** the amendment is applied and the spec re-gates clean. This is a **MAINTAINER ACT**,
not an `amend/3` receipt — the closed vocabulary of the only existing polis contains no
amendment act, so no polis can co-sign it (§20). The correction is made from outside, by the
maintainer, and recorded.

**Inputs:** `research/nightshift/TICK0-EMPIRICAL-VERDICT.md` (the original verdict);
`research/nightshift/P2-FALSIFICATION-IDEATION.md` (§1–§5: the diagnosis and the exact amendment
text, recommendation option (c) — split, do not revise micro-rules);
`research/nightshift/TICK0-EXPERIMENTS-E1-E3-E5.md` (E3 confirms the censoring arithmetic, E1
confirms the monotone decrease, E5 confirms P1/P3 hold under equal rates and that exclusion
needs break-ward **depletion**).

**Target:** `.research-cache/vision/seeds-accountable-emergence/v1-spec.md`
**Gate:** `.research-cache/vision/seeds-accountable-emergence/lint_v1.py` (unmodified)

---

## 1. What changed — the exact clauses

### §7 — `trust_rate/4` → `trust_step/4` (magnitude is the stipulated parameter)

The ambiguous axiom schemata

```prolog
trust_rate(Ag1, Ag2, build, slow).
trust_rate(Ag1, Ag2, break, fast).
```

were replaced by the ideation's exact text:

```prolog
trust_step(Ag1, Ag2, build, small).
trust_step(Ag1, Ag2, break, large).
```

with the ideation's six-line disambiguating comment (magnitude holds; the frequency reading is
FALSE for these rules at 0.349x against the 2x bar and is therefore *not* stipulated; break
frequency is an OUTPUT of the medium, the agent policy and the enforcement loop). A blockquote
**v1.1 amendment** note above the block records the maintainer-act provenance. §7's heading prose
now reads "Trust **step**-asymmetry".

`redemption/4`'s body changed `trust_rate(Ag1, Ag2, build, Rate)` → `trust_step(Ag1, Ag2, build,
Rate)`; its failure-mode comment now says "at the build **step** rate".

### §8 (the ideation's "§9") — exclusion re-grounded in fast DEPLETION

```prolog
% FAILURE: an exclusion not grounded in fast trust-DEPLETION on all edges.
excluded(Ag, Circle, T) :-
    trust_step(_, Ag, break, large),
    all_edges_dropped(Ag, Circle, T).
```

`trust_rate(_, Ag, break, fast)` → `trust_step(_, Ag, break, large)`; the comment now reads
"fast trust-DEPLETION" and cites **E5's 0/8 finding** (at build 8 / break 1, inverted, P3 holds
0/8 — no exclusion ever fires, because an edge starting at 12 no longer reaches the floor).
A matching prose note follows §8's block.

> **Section-label note.** The ideation and the task briefing both call the exclusion clause
> "§9". The clause physically lives in **§8** ("Rites and Institutions — emergent order")'s
> Prolog block — §9 is "The Field — population, ecology, standing". The ledger row 36 records
> the true location and flags the ideation's label.

### §19 — P2 split into P2-M and P2-R, plus a prediction-typing rule

```prolog
prediction(law_sediments_from_conflict).
prediction(trust_step_asymmetry).        % magnitude — HOLDS (tick-0, 3.08x, floor-censored)
prediction(trust_event_rate_asymmetry).  % frequency — FALSIFIED (tick-0, 0.349x vs 2x bar)
prediction(exclusion_finds_redemption).
```

New, with named failure modes so the lint's semantic-vacuity gate stays satisfied:

```prolog
% FAILURE: a prediction that does not declare the layer it is a claim about.
:- prediction(P), \+ prediction_layer(P, _).

% FAILURE: a prediction recorded as falsified without the measurement that killed it.
prediction_falsified_by(Pred, StepRatio, EventRatio, Bar) :-
    falsified(Pred),
    measured_ratio(Pred, StepRatio),
    measured_event_ratio(Pred, EventRatio),
    pre_registered_bar(Pred, Bar).

falsified(trust_event_rate_asymmetry).
measured_ratio(trust_event_rate_asymmetry, 0.349).
measured_event_ratio(trust_event_rate_asymmetry, 0.379).
pre_registered_bar(trust_event_rate_asymmetry, 2.0).
```

`prediction_layer/2` facts type all four predictions: `constitutional` for
`law_sediments_from_conflict`, `trust_step_asymmetry` and `exclusion_finds_redemption`;
**`joint`** for `trust_event_rate_asymmetry` — i.e. P2-R is re-typed from a constitutional
prediction to a joint seeded+constitutional output. The ideation's exact **Prediction typing
(v1.1)** paragraph was appended to §19, plus a status table and the **named limit**.

**P2-R's measured number is recorded in two places:** the Prolog facts above
(0.349 step / 0.379 uncensored event / 2.0 bar) and the §19 status table
(295/845 = 0.349x step; 64/169 = 0.379x uncensored event; bar 2x; 28.9% of demanded down-units
censored). **P2-R was NOT re-tuned** — the paragraph states so explicitly.

### Named limit — `law sediments` is unreachable by construction

Recorded, not silently fixed:

```prolog
cannot(polis_tick0, sediment_law_under_later_conflict).
```

with a §19 prose paragraph: the tick-0 protocol can produce **at most one dispute ever**, so P1
is confirmed for a single adoption only; sedimentation *under later conflict* is unreachable by
construction.

### Load-bearing finding recorded

§7 and §8 each gained a prose note recording that before v1.1 the falsified clause was
load-bearing: `excluded/3` and `redemption/4` were both grounded in `trust_rate/4`'s
*frequency* reading, so the tick-0 falsification bore on clauses that two **confirmed**
predictions depended on. The remainder that tick-0 does *not* settle (reparation restores
standing fast and trust slowly, so P3's "HOLDS" covers the standing half of `redemption/4` and
not its trust half) is recorded as open, not resolved.

### Weak-emergence framing

Unchanged. The amendment introduces no strong-emergence claim; the spec's weak-emergence framing
and `WEAK-EMERGENCE` marker are untouched.

---

## 2. The AMENDMENT LEDGER row

Added as **row 36** of the AMENDMENTS-APPLIED ledger (`.research-cache/vision/seeds-accountable-emergence/v1-spec.md`),
dated **2026-12-31**, typed as a **maintainer act**:

> | 36 | **v1.1 (maintainer act, 2026-12-31)** — P2 split into **P2-M** (magnitude, HOLDS) and **P2-R** (rate, FALSIFIED, re-typed from a constitutional prediction to a joint seeded+constitutional output); `trust_rate/4` → `trust_step/4`; exclusion re-grounded in fast **depletion**; prediction-typing rule added; `law sediments` limit named | tick-0 empirical verdict + P2-FALSIFICATION-IDEATION §1–§5 + TICK0-EXPERIMENTS-E1-E3-E5 (E1, E3, E5) | §7 `trust_step/4` + `redemption/4`; §8 `excluded/3` (the ideation's "§9"); §19 `prediction/1` split + `prediction_layer/2` + `prediction_falsified_by/4` + `cannot(polis_tick0, sediment_law_under_later_conflict)` |

The ledger intro now names row 36 as the **v1.1 maintainer act** — the first amendment made from
outside the polis, recorded because `amend/3` has no amendment act in the closed vocabulary.
A closing **v1.1 maintainer act — justification** paragraph records the three justifying
documents, the two further findings (load-bearing falsified clause; `law sediments` unreachable
by construction), and the statement that no simulation kill was re-tuned.

---

## 3. Lint exit codes (real)

Run from `.research-cache/vision/seeds-accountable-emergence/`:

| command | exit code | output |
|---|---|---|
| `python3 lint_v1.py v1-spec.md` | **0** | `[PASS] v1-spec.md: no semantic vacuity detected.` |
| `python3 lint_v1.py --self-test` | **0** | `vacuous fixture exit code: 1 (expected 1)` / `v1 spec exit code: 0 (expected 0)` |
| `python3 lint_v1.py vacuous-fixture.md` | **1** | `[FAIL] vacuous-fixture.md: 34 finding(s)` |

**Lint-driven fixes to the amendment text: none were needed.** The first lint run after the
amendment already exited 0. This was by construction: the two new rules/constraints
(`:- prediction(P), \+ prediction_layer(P, _).` and `prediction_falsified_by/4`) each carry a
named `% FAILURE:` mode (M1), every new predicate used in a body is defined or declared
(S3), every head variable is non-singleton (S1), no arity drift was introduced (S2), no
dependency cycle was created (S4), and no constraint is tautological (M2) or compound-negated
(M7). **The lint was not weakened** — `lint_v1.py` is byte-identical to its pre-session state
(mtime `2026-12-30 19:21:17`), and the vacuous fixture still fails.

Two insertion defects were caught and removed during the edit, by a duplicate-paragraph scan
(not by the lint): two overlapping anchors on the §19 freeze-posture paragraph had duplicated
the §19 status block and the "v1.1 and the freeze posture" note. Both duplicates were removed
and the scan now reports 0 duplicated paragraph blocks and 0 repeated long lines.

---

## 4. What was NOT touched

- **`polis-tick0` was not modified.** No file under `.research-cache/rnd/polis-tick0/` was written
  (newest mtime in the tree is `2026-12-30 20:20`, before this session). The pre-registered kill
  statement, its frozen thresholds, and its tripwire stand exactly as published.
- **The tripwire is still armed.** `.research-cache/rnd/polis-tick0/tests/predictions.rs:226`
  still reads `!m.c,` inside `assert!( !m.c, "P2c NOW HOLDS ... re-open RESULTS.md §0 ..." )`.
- **No simulation kill was re-tuned.** The amendment changes the *spec's claim*, not the
  simulation's thresholds. P2-R stays FALSIFIED with its number on the books.
- **`lint_v1.py` was not weakened.**
- **No converged framing was re-opened** beyond this specific amendment. §16's limits register
  was left alone; the `law sediments` limit was recorded inside the amended §19 so the amendment
  stays atomic.