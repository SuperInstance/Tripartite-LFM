# PRE-REGISTRATION — niche-lineage sedimentation organ (rooms v2 N3/N4)

**Frozen:** 2026-12-31, before any prototype run.
**Status:** thresholds below are structural, taken from `research/nightshift/ROOMS-V2-PLANNING.md` §4 N3/N4 and idea 6 in `research/nightshift/ESTATE-SCOUT-SYNERGY-IDEATION.md`. They are not fitted to a measurement. They will not be re-tuned after a run.
**Scope:** bounded prototype at `.research-cache/rnd/niche-lineage/`. Root gates and publishes. This lane publishes nothing.

## Claim

A niche is a receipt-chain context. Recognition density is a fold over recognition receipts. Sedimentation is a policy-chain-gated compression that fires when density crosses the pre-registered threshold. Lineage is the artifact: `adapter.parent`, `codex.parent_address`, and `niche.parent_niche` are queryable in one fold.

Sedimentation is triggered by recognition density. A clock, a tick counter, or a nightly schedule is not a trigger.

## Pre-registered threshold (never re-tuned)

A voice sediments if and only if all of the following hold, computed by the fold:

| symbol | frozen value | meaning |
|---|---|---|
| `SEEDS_MIN` | **5** | distinct seeds that recognized the voice |
| `NICHES_MIN` | **3** | distinct niches in which those recognitions landed |
| Tap | excluded | `instrumented = 0` favorites never enter density |
| reason | Honest | origin-receipt lateness must be `Honest`; Confabulated / NoOrigin do not count |
| trigger | density | `try_sediment` / post-recognition check; `advance_tick` never sediments |

Density is reported as two numbers: `distinct_seeds / recognition_trials`, with `tap_excluded` beside them.

## Pre-registered kill

The prototype is **falsified** if either arm fails:

| arm | setup | required outcome |
|---|---|---|
| **K-LOW** | one voice recognized by **1** seed (any number of repeats, any niches) | must **NOT** sediment |
| **K-HIGH** | one voice recognized by **5 distinct seeds in 3 niches**, each recognition Honest, none Tap | **MUST** sediment |

A failed prediction is a deliverable. The threshold is not moved to make a run pass.

## Additional frozen controls (not the kill; still never re-tuned)

| id | control | required outcome |
|---|---|---|
| C-TAP | 5 distinct seeds × 3 niches, all Tap (`instrumented = 0`) | density stays 0; must **NOT** sediment |
| C-CRON | density already at K-HIGH; `advance_tick` 100 times; no `try_sediment` | must **NOT** sediment from the clock |
| C-CRON-GATE | density at K-HIGH; sediment proposed after a `cron-tick` receipt | policy-chain **Breach**; must **NOT** sediment |
| C-SAME-SEED | 5 Honest favorites, same seed, 3 niches | distinct_seeds = 1; must **NOT** sediment |
| C-CONFAB | 5 seeds × 3 niches, reasons stamped at the origin (Confabulated) | must **NOT** sediment |
| C-LINEAGE | adapter deposited from a child niche whose parent holds a shelf address | one fold returns `adapter.parent`, `codex.parent_address`, `niche.parent_niche`, and the citation chain back to the shelf |
| C-BUDGET | K-HIGH density, meter remaining < `SEDIMENT_COST` | budget-meter Refused; nothing drawn; must **NOT** sediment |
| C-NOWHERE | bequest presented as a shared fact with no relay chain | relay-receipt `ViewFromNowhere`; bequest refused |

## Composition (by version, pinned)

- `receipt-ledger` `=0.1.0`
- `origin-receipt` `=0.1.0`
- `relay-receipt` `=0.1.1`
- `policy-chain` `=0.1.0`
- `budget-meter` `=0.1.0`

Zero third-party dependencies at the leaf. `#![forbid(unsafe_code)]`. MSRV 1.70.

## What this prototype does not claim

- It does not run a live LLM or dianoia mind.
- It does not implement N5 novel-criterion promotion or N6 cross-model recognition.
- It does not train adapters; sedimentation deposits a lineage-bearing stub whose parent pointers are the load-bearing artifact.
- "Alive" is not a code claim.
