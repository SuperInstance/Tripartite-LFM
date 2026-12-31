# Arbitration policy

Version `2026-12-30.1`. The runtime loads `policy/arbitration.json` and writes that file's SHA-256 into every witness record. A human amends this document and the JSON together. Training does not.

## Priority

```
external veto  >  hardware feasibility  >  application correctness  >  user preference
```

The veto sits outside all three minds. Ethos does not hold it, and Logos does not hold it. Either placement would let a mind veto the others from inside the thing being judged.

## What each mind may publish

| Mind | Publishes | Keeps private |
|---|---|---|
| Ethos | feasible / refuse / OPEN, token budget, cost forecast | raw sensors, cost-model parameters, residual history |
| Logos | PASS / FAIL / OPEN on the declared goal, and the content | goal text, success checks, outcome history |
| Pathos | presentation form | audience model, consumption history |

No mind may expand what another mind permits. Pathos may change form. Pathos may not change content.

## OPEN

OPEN means the mind has no priors for this judgment. OPEN is a different state from low confidence. An answer whose correctness was not checked ships as OPEN. It is never labeled PASS.

## Admission

A request is refused when available memory is under 512 MiB, junction temperature is over 90 C, the fuel ledger cannot cover the forecast, or no reachable trunk can run the probe. While Ethos has fewer than 3 observations for the chosen trunk, the request may run only as a probe, and the Ethos verdict stays OPEN.
