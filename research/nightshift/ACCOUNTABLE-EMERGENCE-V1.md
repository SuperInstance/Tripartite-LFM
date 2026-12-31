# Accountable Emergence — v1 spec + semantic-vacuity gate (delivered)

Status: **delivered and root-verified** 2026-12-31 ~04:30 UTC (2026-12-30 ~19:30 AKST).
Worker: qwen4-max (v1-spec-merge). This closes the two gaps the final critique
(seeds-accountable-emergence/07-final-critique.md) named: the unmerged amendment
stack and the missing semantic-vacuity gate. The critique's command was "stop
amending, run tick 0" — this is the merge pass; the tick-0 simulation (polis-tick0)
is the separate empirical leg, in flight.

## Working artifacts (gitignored .research-cache, tracked pointer here)

All in `.research-cache/vision/seeds-accountable-emergence/`:
- `v1-spec.md` — merged v1, **1122 lines**, Prolog spec + prose, auditable amendment ledger.
- `lint_v1.py` — Python 3 stdlib-only semantic-vacuity gate (no third-party deps).
- `vacuous-fixture.md` — deliberately vacuous spec the lint must fail on.
- `DISCOVERY-v1.md` — operational definition of semantic vacuity + honest limits.

## Root verification (re-run this pass, real exit codes)

| command | exit | meaning |
|---|---|---|
| `python3 lint_v1.py v1-spec.md` | **0** | v1 passes the gate |
| `python3 lint_v1.py vacuous-fixture.md` | **1** | vacuous spec caught (34 findings, S1/S3/S4 + M1–M7) |
| `python3 lint_v1.py --self-test` | **0** | fixture=1, v1=0 as expected |

The gate is not itself vacuous: it fails on a constructed vacuous spec and passes v1.

## What was merged

**35 amendment ledger rows**, each mapped to its source round (03/04/05/06 + 07):
- *Mechanical:* inverted contestability fixed (permit ≠ require), definitional circles
  broken (primitive vs derived declared), head-only singletons bound, arity/consistency
  slips (`act/5`, `judgment/4`, `recorded`, `deontic_mode` vs `right`), union-of-perspectives
  relocated to a derivable view, totality demoted to primitive+fold+build-gate.
- *Normative:* rights renamed `can_*`→`may_*`, made primitive **with subjects**, entrenched
  via named revocation mechanisms (`withdraws_right/3`, `config_narrows_right/2`),
  entrenchment clause made transcendental, rights-conflict adjudicated via authorship,
  contestability survives sealing.
- *Meta:* one limit in three registers (existence/normativity/recognition), unwitnessed
  maintainer avowal as regress terminus, limits recorded as the structure's shape
  (`cannot/2`), freeze-vs-`amend/3` layer split, falsifiability posture.

## The two v1 completions (folded verbatim from 07)

1. **Forgetting-right scope** (v1-spec.md §17): *"facts (origins) are permanent; meanings
   are contestable and sealable by the subject; avowals are retractable by the author;
   joint records deactivate by unilateral revocation, never by unilateral sealing."*
   Closes the `may_forget` hole; adds the joint-record `deactivated/2` operation + origin
   unsealability.
2. **Three-way taxonomy**: `taxonomy(seeded|constitutional|emergent, …)`.

**Weak-emergence framing** added explicitly (preamble, `WEAK-EMERGENCE`): macro-patterns
fully determined by micro-rules but not deducible without running them; traceable to the
designer's stipulations; **not strong emergence**.

## Dog-food evidence + honest limits

The lint caught **15 real defects in the worker's own first merge** (seal arity drift,
head-only singletons, FAILURE comments attaching to the wrong clause, scope sentence split
across lines) before v1 passed — the gate exercised on its author. DISCOVERY-v1.md
operationalizes semantic vacuity as four diseases (ungroundable body, tautology-by-definition,
hollow rights, unnamed failure mode) + two over-advertising diseases. **Honest limits:**
sound-but-incomplete — one-step arg-insensitive unfolding, `% FAILURE:` is a reviewability
proxy not a correctness proof, phrase-based emergence tripwire, and it cannot run the spec.
The spec remains **empirically unverified until tick-0 runs** (polis-tick0, in flight).

## Empirical leg — RAN (see TICK0-EMPIRICAL-VERDICT.md)

The tick-0 simulation (polis-tick0 0.1.0, published) ran: **P1 law-sedimentation HOLDS,
P2 trust RATE-asymmetry FAILS** (0.349× vs the 2× bar, structural across 8 seeds, not
re-tuned, tripwire-guarded), **P3 redemption HOLDS** (14 replay-verified paths). The
constitution is now empirically partial: two predictions confirmed, one falsified. P2's
failure is a deliverable; the ideator decides whether to narrow P2 to magnitude asymmetry
(which holds) or revise the micro-rules and re-run — a receipted spec amendment, not a
re-tune. The v1 lint gates the spec's form; tick-0 gates its empirical content. Both exist.
- Deeper semantic vacuity needs a model-finder/review (documented in DISCOVERY-v1.md).
