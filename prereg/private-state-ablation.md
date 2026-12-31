# Pre-registration: private-state ablation

Filed 2026-12-30 on host `thor`, before any ablation number exists.
Status: **sealed, not run.**

This filing follows vision §4 and §12. It does not replace the estate's
`PREREGISTRATION-BATHTUB.md` or `PREREGISTRATION-C3.md`. Those remain unrun.
This document is the equivalent filing for the compiled triad, written so the
first number cannot be chosen after the fact.

## Hypothesis

Each mind's private state predicts a target the other two minds cannot predict
from the shared trunk alone.

| Mind | Private state | Target only that mind should predict |
|---|---|---|
| Ethos | cost-model state | measured latency and energy of the next request, given the machine snapshot |
| Logos | goal and success state | whether the declared check passes |
| Pathos | audience state | which presentation form the consumer uses, without changing content |

## What does not count

The reference harness in `tripartite/` keeps separate state by construction.
That is an architectural control, not this test. A harness that hides sensors
from Logos has not shown that trained private state carries information.

A prompt-lens play-test is also not this test.

## Arms

Same trunk, same requests, same budget.

1. **Full.** All three private states intact.
2. **Ethos ablated.** Hardware private state zeroed or swapped with a stale snapshot from another interval. Logos and Pathos untouched.
3. **Logos ablated.** Goal state zeroed or swapped. Ethos and Pathos untouched.
4. **Pathos ablated.** Audience state zeroed or swapped. Ethos and Logos untouched.
5. **Swap control.** Each private state is replaced with the state of a different request. If performance holds, the state was not carrying the request's context.

## Frozen constants

- Trunk for the first run: the trunk named in the run receipt. On this Thor, until a larger LFM is present, that trunk is `LFM2-350M-Q4_K_M`.
- Minimum requests per arm: 40.
- Ethos score: mean Gaussian negative log likelihood of latency, plus Brier score of the on-time forecast.
- Logos score: accuracy on declared checks.
- Pathos score: form-match rate, with content hash required to stay identical to the Logos content.
- Decode temperature and max tokens are fixed in the run receipt before the first request.

## Kill and survive rules

- **Survive.** Ablating Ethos worsens only the Ethos score, by a margin larger than the swap control. Ablating Pathos worsens only form-match. Ablating Logos worsens only check accuracy. Cross-effects stay inside the swap-control band.
- **Kill.** Ablating any one private state worsens all three scores beyond the swap-control band. The minds have collapsed. Stop building three minds.
- **UNDECIDED.** Any arm finishes under 40 requests, any content hash changes under a Pathos ablation, or the swap control itself moves a score by more than the ablation. UNDECIDED is not a pass.

## Blinding

The scorer sees arm labels only after the receipts are written. The run receipt records the policy hash, the trunk digest, and the witness tip before scoring.

## Verdict vocabulary

`SURVIVE`, `KILL`, `UNDECIDED`. No other verdict is reported.
