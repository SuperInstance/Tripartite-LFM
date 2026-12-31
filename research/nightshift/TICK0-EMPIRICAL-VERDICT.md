# Tick-0 empirical verdict — the constitution's first falsification

Date: 2026-12-31 ~05:15 UTC (2026-12-30 ~20:15 AKST). Crate: `polis-tick0` 0.1.0
(published; repo SuperInstance/polis-tick0). This is the empirical leg the final
critique demanded — "stop amending, run tick 0 … the first time the constitution
gets to be wrong about something other than itself." It ran. **One of three
pre-registered predictions failed.**

The honest one-line status of the accountable-emergence edifice changes from
*"a syntactically disciplined, semantically honest specification of an unverified
claim"* to *"a gated specification with two predictions confirmed and one (trust
rate-asymmetry) empirically falsified, not re-tuned."*

## The three verdicts (standard run: seed 0x7010_0000_0000_0001, 60 ticks, rates +1/−4)

| prediction | verdict | deciding number |
|---|---|---|
| **P1** law sediments from conflict over the commons | **HOLDS** | 1 dispute (j18, tick 1) → dorn proposes quota 2 (j21) → ada co-signs (j22, tick 2) → **38** later draws refused `REFUSE-BUDGET` → final fold carries `rule == Some(2)` |
| **P2** trust edges show **rate** asymmetry | **FAILS** (killed by pre-registered **P2c**) | 845 build steps vs 295 break steps = **0.349×** as often; bar was **2×**. *Magnitude* asymmetry holds (mean down 910/295 ≈ 3.08 vs mean up 845/845 = 1.0) |
| **P3** exclusion finds the redemption path | **HOLDS** | 16 exclusions, 14 reinstatements, **14** constructible paths, each banking ≥ 24 repair units, each verified by replaying the journal prefix |

Controls: **C1** equal rates 4/4 → asymmetry collapses (mean up 4.0, mean down 4.0);
**C2** 18 tests firing all 15 `FoldError` variants; **C3**, **C4** pass.

## P2's failure is structural, not a seed artifact

Across all 8 swept seeds the break/build ratio stays between **0.30 and 0.35** — never
near the 2× bar. `tests/predictions.rs` carries a deliberate tripwire `assert!(!m.c)`
that will FAIL the suite if a future change makes P2c hold, forcing the pre-registration
to be re-opened rather than silently passed. The kill statement, thresholds, and failure
condition were frozen in RESULTS.md §0 before the numbers were looked at; P2 was not
re-tuned. **The negative is the deliverable.**

What this means for the spec: the *rate* claim ("trust breaks faster than it builds")
is not supported by this micro-rule set; the *magnitude* claim ("a break moves trust
further than a build") is. The constitution should narrow P2 to magnitude asymmetry, or
change the micro-rules and re-run — but that is a spec decision for the ideator, not a
silent re-tune. This is exactly the kind of failure the critique said would come from
the simulation, not from another prose pass.

## A real measuring-instrument bug (found and fixed, disclosed)

The P3 redemption extractor used a single "currently excluded party" slot, so overlapping
exclusions clobbered each other's repair totals — it reported **2** paths where the journal
contains **14**. The *simulation* was correct throughout (the fold's reparation accounting
is per-party); this was a measuring-instrument bug, not a simulation bug. Fixed with one
authoritative per-party extractor mirroring the fold; P3 held before and after, only the
number moved 2 → 14. Documented in RESULTS.md §3.6 and DISCOVERY.md §3.4.

## Gates (root re-verified on the delivered tree)

57/57 stable + 1.70 (lock byte-identical sha256 dfe66881…), clippy 0.1.99 + 1.101 clean,
fmt clean. Pre-registration §0 byte-stable. Goldens pinned from a real run; two-run
determinism + 8-seed robustness sweep asserted.

## Provenance / recovery

The first builder (Alibaba) died mid-build on a billing 400; re-dispatched on MiniMax
M3.1-Flash to finish from the 1082 lines of existing src. Weak-emergence framing is
explicit (macro-patterns determined by micro-rules but not deducible without running them;
not strong emergence). The spec remains empirically *partial*: P1/P3 confirmed, P2 falsified.

## Next

- Ideator decision on P2: narrow to magnitude asymmetry, or revise micro-rules and re-run
  (a spec amendment, receipted — not a re-tune).
- The v1 semantic-vacuity lint (lint_v1.py) gates the spec's form; tick-0 gates its
  empirical content. Both now exist.
