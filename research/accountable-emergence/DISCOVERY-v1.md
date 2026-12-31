# DISCOVERY-v1 — what semantic vacuity means operationally, and what the gate can/cannot catch

This is the dog-food record for `lint_v1.py` + `v1-spec.md`. The brief was to *discover*
what semantic vacuity means operationally, not to summarize the dialectic. The discovery
happened two ways: (1) by turning round 05's discipline — *"a constraint is only as strong
as the failure mode it names"* — into executable checks, and (2) by letting those checks bite
me on my own first merge. They caught **15 real defects** in the first draft of v1 before it
passed. That is the evidence the gate has teeth.

---

## 1. The operational definition I arrived at

A clause is **semantically vacuous** when it *looks like it constrains the world but cannot
actually fail*. Concretely, four diseases (all observed in the dialectic, all reproduced in
`vacuous-fixture.md`):

1. **Ungroundable body.** A constraint references a predicate that is never defined and never
   declared primitive. Under negation-as-failure an undefined predicate just *fails silently*,
   so `:- state(W), \+ world_state(W)` (with `state/1` undefined) can never fire. The ban is empty.
2. **Tautology by definition.** `:- effect(E), \+ effect_via(_,E)` where `effect/1` is *defined as*
   `record(R,_), effect_via(R,E)`. Anything satisfying the positive conjunct already satisfies the
   negated one, so the constraint forbids nothing. Redundancy masquerading as totality.
3. **Hollow rights.** A "right" that is *derived by a rule* is a default setting, not an entrenched
   right (it can be un-derived by a config change). A right *without a subject* (arity 1) is a
   property of a record, not a relation held by a party. Both make "entrenchment" a mood.
4. **Unnamed failure mode.** A rule/constraint with no constructible failure it is guarding against
   cannot be checked, reviewed, or falsified. It is rhetoric, not structure.

Plus two *over-advertising* diseases the final critique named:

5. **Strong-emergence language** ("no designer wrote it", "not designed") where the honest claim is
   weak emergence (macro-patterns entailed by micro-rules, traceable to the designer's stipulations,
   not deducible without running them).
6. **Missing converged commitments** — a "v1" that omits the weak-emergence framing, the three-way
   taxonomy, the forgetting scope, the one-limit-three-registers, the unwitnessed avowal, or the
   falsifiability posture is not the merged artifact.

**The discipline, operationalized:** every rule and constraint must (a) carry a `% FAILURE:`
annotation naming a constructible failure, and (b) have a *groundable, non-tautological* body.
Rights must be primitive and have subjects. That is the semantic gate, on top of the syntactic one.

---

## 2. The two layers of the gate

**Syntactic (S):** S1 singletons (head-only vars = "anything goes"); S2 arity drift; S3 undefined
predicate; S4 circular definition with no base case. These are the cheap, mechanical, non-negotiable
checks round 05 demanded.

**Semantic (M):** M1 unnamed failure mode; M2 tautological/vacuous constraint (one-step definitional
unfolding); M3 derived right; M4 right without subject; M5 strong-emergence over-advertising; M6
missing required v1 commitments (markers + the verbatim forgetting-scope sentence); M7 compound
negation in a constraint (the inverted-contestability pattern — rights must be *permitted*, not
*required*).

The semantic layer is the part that "didn't exist" before. It is what makes this a *semantic-vacuity*
gate rather than a syntax linter.

---

## 3. The dog-food evidence (the gate bit me)

First merge of v1 → lint reported **15 findings**, all real:

- `seal` used at arity 3 (§10 privacy) and arity 4 (§4) — arity drift + undefined `seal/3`.
- Head-only singletons in seven constraints (`forced_self_revision(Ag,_)`, `private_jurisdiction(Ag,_)`,
  `produces_external_standing(P,_)`, `claims_totality_without_boundary(Medium)`, `produced_by(E,Ag)`,
  `capable(Ag,slow,…)`) and `Open` in `channel/4`.
- Three constraints whose `% FAILURE:` comment had attached to the *preceding rule*, leaving the
  constraint itself unnamed (M1).
- The forgetting-scope sentence was split across blockquote lines, so it was not present verbatim (M6).

I fixed all 15 and v1 passed. This is the discovery: **semantic vacuity is not abstract — it is the
specific ways a well-intentioned clause fails to constrain.** Writing the gate forced me to name each
failure mode, and running it caught the places where I had not.

The self-test then proves the gate is not itself vacuous: `vacuous-fixture.md` (which reproduces the
exact diseases of rounds 03–05) fails with **34 findings spanning every check class** (S1/S3/S4,
M1/M2/M3/M4/M5/M6/M7), while v1 passes.

**Observed exit codes (real runs):**
- `python3 lint_v1.py v1-spec.md` → **0** (PASS)
- `python3 lint_v1.py vacuous-fixture.md` → **1** (FAIL, 34 findings)
- `python3 lint_v1.py --self-test` → **0** (fixture=1 as expected, v1=0 as expected)

---

## 4. Honest limits — what the lint CANNOT catch

This is a **sound-but-incomplete** gate: what it flags is real, but it will miss some vacuity. Per
round 06 §2c, the linter is *necessary but not sufficient*; full semantic vacuity needs a model-finder
or human review. Specifically:

1. **One-step unfolding only (M2).** It detects `\+ Q` entailed by a positive `P` when `P`'s definition
   *directly* contains `Q`. A constraint vacuous via a **two-or-more-hop** derivation slips through.
   Catching that needs a Datalog-fragment model-check ("does a model exist where the body is true?").
2. **Arg-insensitive unfolding (M2).** It matches on predicate *name/arity*, not argument unification.
   It can therefore *over-flag* (false positive) when the args would not actually unify, and it does
   not reason about which arguments are bound. v1 happens to be clean under it, but it is a heuristic.
3. **`% FAILURE:` is a proxy (M1).** It checks a failure is *named*, not that the named failure is
   actually *constructible* or that the constraint truly forbids it. A well-worded but wrong annotation
   passes. The annotation makes the clause *reviewable*; it does not make it *correct*.
4. **Compound negation is flagged, not proved (M7).** It raises the inversion risk for `\+ (A ; B)` but
   does not fully analyze whether the constraint requires exercise of a right. A human still confirms.
5. **Phrase-based emergence detection (M5).** Strong-emergence phrases with a negator heuristic; novel
   paraphrases slip through, and an innocuous line could false-positive. It is a tripwire, not a proof.
6. **Rights-with-subject is arity≥2 (M4), not a type check.** It does not verify the first argument is
   actually an agent in every use.
7. **Required markers check presence, not correctness (M6).** They verify the converged commitments are
   *stated*, not that they are *true* or *well-integrated*.
8. **It does not run the spec.** It cannot confirm the empirical predictions (law sediments from conflict,
   trust rate-asymmetry, exclusion finds redemption). That is the **tick-0 simulation**, deliberately out
   of scope here. The gate makes the spec *checkable*; only the field makes it *verified*.

**The honest bottom line:** the gate closes the "semantic vacuity doesn't exist" gap with a concrete,
runnable, self-testing check — but it is the *syntactic + shallow-semantic* layer. Deeper semantic
vacuity still needs a model-finder or review, and the real remaining defects will be found by the
simulation, not by this lint. That is exactly the posture round 06 and 07 converged on: freeze the spec,
gate the deltas, then run tick 0.
