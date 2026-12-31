# DISCOVERY — what the tick-0 run taught us

This file records what was **folded into the design**, what was **deferred**,
and what was **discovered** while the simulation was being built and run. It
is the honest lab notebook: what we expected, what the run actually did, and
what we changed as a result. The numbers live in `RESULTS.md`; this file is
about the *shape* of the findings and what they cost.

---

## 1. What we expected

The constitution (the seed specification) makes three predictions and the
final critique's closing instruction was blunt: *"stop amending, run tick
0."* So the discipline for this round was: write the criteria down, run it,
report what came out, and change nothing to make the numbers prettier.

Two things were expected to be hard, and both were:

1. **Making the three patterns reachable at all.** A simulation can easily
   produce a journal in which nothing ever happens — no conflict, no law,
   no exclusion, no redemption — and then "the predictions hold" is
   vacuously true. The first working run was a society that sat still.
2. **Making the failures *honest*.** A prediction that fails is a
   deliverable, and only if the failure is reported with numbers rather
   than patched.

---

## 2. Folded into the design (findings that changed the code)

### 2.1 The trust model had to be re-founded, or nothing was measurable

The original trust model was: trust builds on witnessed lawful acts, and
breaks on witnessed violations. Under that model the *exclusion* criterion
("every incoming trust edge has been dropped to zero") was essentially
unreachable — there was no mechanism by which an edge reliably fell to the
floor, so no agent was ever excluded, so there was no redemption path, so
P3 had nothing to measure.

**Folded in:** trust is *earned by repair* (an accepted `tend` builds the
edge) and *lost by violation* (a `Budget` or `Rung` refusal breaks it).
Lawful draws and `Infeasible` refusals carry **no** judgment at all — they
are not moral events, they are physics.

This was not tuning to pass. It was discovering that the original model
made the constitution's own exclusion criterion unsatisfiable, i.e. the
criterion was vacuous under the rules that were supposed to instantiate it.

### 2.2 The commons must be scarce, or nothing happens

With an abundant commons nobody needs a rule, no draw is refused, no
dispute is declared, and the whole constitution sits idle.

**Folded in:** `stock=20 | regen=6 | cap=20`. The medium regenerates less
than the six parties greedily want, so the stock runs down unless law
restrains it. Scarcity is what makes a conflict *possible*, and a conflict
is what makes law necessary.

### 2.3 The trust rates must be a *parameter*, or the asymmetry claim is vacuous

As long as the build and break rates were constants buried in the code, the
measured asymmetry would just be reading the constants back. The claim
"trust edges are rate-asymmetric" is only interesting if the asymmetry
**goes away** when you remove its cause.

**Folded in:** `world::Rates`, with `run_with_rates(seed, ticks, rates)`.
That is what makes control **C1** possible — and C1 is what turns the
asymmetry from an artifact into a finding.

### 2.4 Exclusion must follow the constitution's own criterion, and be audited

There was a temptation to exclude an agent when "enough" edges had broken.
"Enough" is a threshold invented by the implementer, and an invented
threshold makes the result a property of the implementer rather than of the
constitution.

**Folded in:** exclusion happens exactly when `all_edges_dropped(i)` — every
incoming edge at the floor — *and* the agent has a violation on the record.
The fold audits it (`ExcludeWithoutDroppedEdges`,
`ExcludeWithoutViolation`), so a journal that excludes someone without
that condition is rejected by name rather than quietly believed.

### 2.5 A rule must be co-signed to count as law

Adoption by the proposer alone is not law; it is a preference. The spec
calls adoption a two-party act.

**Folded in:** proposal and adoption must be authored by **different**
agents, and the fold audits it (`AdoptWithoutProposal`).

### 2.6 The quota must be *read off the fold*, not hard-coded

A hard-coded quota would make the law a stipulation rather than an output —
which would destroy the weak-emergence claim at the root.

**Folded in:** the proposer computes `regen_per_tick * 2 / N` from the
medium's own declaration, clamped to `[1, 4]`. The proposer does not know
the answer in advance; it reads it off the world like everyone else.

---

## 3. Discovered (things the run told us that the design did not)

### 3.1 The predictions are *entailed* by the rules — and that cuts both ways

The micro-rules fully determine the macro-pattern. Law, trust asymmetry,
exclusion and redemption are not outcomes the rules *permit*; they are
outcomes the rules *produce*. That is the weak-emergence claim, and it is
also a warning: **a prediction that holds here is not evidence that it
would hold under different rules.**

### 3.2 P2 fails, and the failure is structural

**P2 — trust edges show rate asymmetry — FAILS** on the pre-registered
criterion P2c. The magnitude asymmetry is exactly as designed (mean
downward step 3.08 against mean upward step 1.0), but breaks occur only
0.349× as often as builds where the criterion demanded ≥ 2×.

**Discovered:** the asymmetry the constitution had in mind was a claim about
*frequency*, and the rules do not produce it. Breaks are rare because
breaks require violations, and violations are rare — only 38 of the 191
draw receipts were refused under the rule. **The edges that break break hard; they just
do not break often.**

The failure is robust: across eight seeds the break/build ratio stays
between 0.30 and 0.35 (`RESULTS.md` §6). It is a property of the rules,
not of the standard seed.

### 3.3 P2c's failure is now a *tripwire*, not just a note

The test that carries P2 asserts `!m.c` — it *fails* if the criterion ever
starts holding. That inverts the usual test: instead of quietly encoding
"this is true today", the suite encodes "this is false today, and you must
re-open the pre-registration before changing that". It is the cheapest
possible guard against the failure mode that matters most in a
pre-registration exercise — the criterion being quietly satisfied by a
later edit.

### 3.4 Exclusions overlap heavily, and that broke the measuring instrument

Several parties can be excluded at the same time. The first redemption
extractor tracked a single "currently excluded party", so it silently
discarded the repair work of everyone but the most recent exclusion — and
reported 2 redemption paths where the journal contains 14.

**Discovered:** the simulation was right and the *measuring instrument* was
wrong. The fold's own reparation accounting is per-party and was always
correct. The extractor was moved into the crate (`world::redemption_paths`)
so that it tracks each party independently and mirrors the fold exactly.
The criterion did not change and the verdict did not change — only the
number did, because the old number was wrong.

The general lesson: **the observer is part of the experiment.** A
measurement that silently drops cases will report a confident, wrong
number.

### 3.5 Two more measurement bugs, both fixed without touching a criterion

- A proposal and its co-signed adoption are written in the *same tick*, so
  "the proposal precedes the adoption" is a statement about **journal
  order**, not about tick numbers.
- Standing receipts are authored by `polis`, so the *affected* party is
  named in the **action kind** (`exclude-dorn`), not in the actor field.

Both were fixed by changing how the run is *read*, never by changing what
is asserted.

### 3.6 Redemption restores standing faster than it restores trust — so
### re-exclusion is the default

Reparation rebuilds a party's *standing* (it banks the 24 units the
re-instatement requires) but does not rebuild the *trust edges* that caused
the exclusion. A reinstated party that resumes violating is excluded again:
dorn is excluded and reinstated four times in the standard run.

**Discovered:** "redemption" here means *a way back exists*, not *a way back
that sticks*. This is a property of the stipulation — reparation repairs
standing, not reputation — and it is recorded as a limit in `RESULTS.md`
§5 rather than smoothed over.

### 3.7 A failed prediction can be the most informative output in the set

P2's failure is the reason the trust model (§2.1) and the rates-as-parameter
decision (§2.3) had to be right. If P2 had passed on the first run, the
negative control would have looked like a formality, and the question
"is the asymmetry caused by the run or by the instrument?" would never have
been asked. **The negative control earns its keep exactly when the
prediction it guards is in trouble.**

---

## 4. Deferred (known, recorded, not done)

- **A seed sweep.** Eight seeds is a spot check (§6). A sweep over the
  seed space, and over the rate parameters, is the natural next
  measurement and was not run.
- **Parametric quotas.** The quota is derived from the medium's
  regeneration rate; the *rule of derivation* (`2 * regen / N`) is
  constitutional and untested against alternatives. Nothing in the run
  compares two derivations.
- **Multiple simultaneous disputes.** The protocol declares a dispute only
  while no rule exists (`world.disputes == 0`), so the run has exactly one
  conflict by construction. Whether law *revises* under later conflict is
  untested.
- **Trusted parties.** The rules make trust *earned*, which means a party
  can never begin excluded. The "the city excludes you on arrival"
  scenario — and its redemption — is outside the current model.
- **A real-society reading.** Nothing here is evidence about real
  societies, real trust or real law. It is evidence about *these rules*.

---

## 5. What we would tell the next person

1. **Pre-register before you measure, and leave the criteria alone.** The
   one prediction that failed here is the one that cost the most to
   measure and the most to report.
2. **Build the negative control before the claim.** C1 is what turned
   "trust is asymmetric" from a reading of two constants into a finding
   about a run.
3. **Make the observer part of the design.** The redemption bug (§3.4) was
   in the measuring instrument, and it would have been reported as a
   finding about the simulation if nobody had cross-checked the fold.
4. **A scarce commons is not a detail.** Everything downstream — conflict,
   law, exclusion, redemption — depends on it, and it is a stipulation
   hiding in a one-line genesis string.
5. **Write the failure down in the same document as the successes.** A
   results file that only contains passes is not a measurement.