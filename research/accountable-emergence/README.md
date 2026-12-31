# Accountable Emergence — the gated specification (v1.1)

A constitution for synthetic subjects, written as a Prolog-style specification and
gated by a semantic-vacuity lint that ships with it. This is the tracked, version-
controlled home of the mature deliverable; the raw ideator/critique dialectic that
produced it lives (gitignored) at `.research-cache/vision/seeds-accountable-emergence/`
(01-spec-prolog → 02-mechanisms → 03-critique → 04-fixes-deeper → 05-linter →
06-assessment → 07-final-critique).

## Files

| file | what |
|---|---|
| `v1-spec.md` | the specification (v1.1), Prolog + prose, with an auditable amendment ledger (36 rows). |
| `lint_v1.py` | the semantic-vacuity gate (Python 3 stdlib only). Runs on the spec; exits nonzero on vacuity. |
| `vacuous-fixture.md` | a deliberately vacuous spec the lint MUST fail on (proves the gate is not itself vacuous). |
| `DISCOVERY-v1.md` | operational definition of semantic vacuity + the lint's honest limits. |

## Run the gate

```bash
python3 lint_v1.py v1-spec.md          # exit 0 — the spec passes
python3 lint_v1.py vacuous-fixture.md  # exit 1 — vacuity caught (34 findings)
python3 lint_v1.py --self-test         # exit 0 — fixture=1, v1=0
```

The lint catches syntactic diseases (singletons, arity drift, undefined predicates,
circularity) and semantic ones (a constraint naming no failure mode, a tautological
constraint, a right derived from its own subject, a right without a subject,
strong-emergence overclaim, missing converged commitments). It is sound-but-incomplete;
`% FAILURE:` comments are a reviewability proxy, not a correctness proof. It cannot run
the spec — that is the simulation's job.

## The empirical leg (freeze → lint → simulate)

The specification's predictions are tested by `polis-tick0` (published crate), a
deterministic tick-0 simulation. The first run **falsified P2** (trust *rate* asymmetry):

- **P1** law sediments from conflict — HOLDS (for a single adoption; sedimentation under
  later conflict is unreachable by construction, recorded as a named limit).
- **P2** split by the v1.1 maintainer act into **P2-M** (trust *step/magnitude* asymmetry —
  HOLDS) and **P2-R** (trust *event-rate* asymmetry — FALSIFIED, 0.349× step / 0.379×
  uncensored event vs the 2× bar, re-typed as a joint seeded+constitutional output, NOT
  re-tuned; a tripwire in the sim forces re-opening if it ever passes).
- **P3** exclusion finds the redemption path — HOLDS; exclusion is re-grounded in fast
  trust *depletion* (not frequency).

The structural finding: the rate claim failed *because* the magnitude claim holds — the
−4/+1 asymmetry floors edges, censoring breaks and triggering exclusion (5 builds per
break). Confirmed by experiments E1/E3/E5. See the nightshift notes:
`research/nightshift/TICK0-EMPIRICAL-VERDICT.md`, `P2-FALSIFICATION-IDEATION.md`,
`TICK0-EXPERIMENTS-E1-E3-E5.md`, `P2-AMENDMENT-APPLIED.md`, `ACCOUNTABLE-EMERGENCE-V1.md`.

## Status

Syntactically clean (lint-gated), semantically honest (limits recorded as limits,
weak-emergence framing), and empirically partial (two predictions confirmed, one
falsified and receipted). The honest one-line status: a gated specification with one
empirically falsified prediction, not re-tuned. The largest remaining risks are practical
(can it be built at sane cost; does the control-plane buyer fund the garden), not
constitutional polish.
