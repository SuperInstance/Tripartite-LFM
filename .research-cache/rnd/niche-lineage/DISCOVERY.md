# DISCOVERY — niche-lineage

## Fold needs attested bodies

`receipt-ledger` receipts carry `payload_digest` only. Recognition density, Tap exclusion, and lineage pointers live in attested bodies. The fold re-hashes each body and refuses a digest mismatch. Same shape as receipt-explorer's journal+bodies fold.

## Policy-chain matches ordered subsequences

A forbidden pattern matches steps in order, not necessarily adjacent. A historical `density-below` on a shared governance chain would Breach a later legitimate `sediment-request`. Each sediment attempt therefore builds a fresh `PolicyEngine`. The attempt's verdict is bound into the niche ledger as `sediment` or `sediment-refuse`.

## Receipt labels are `'static`

`Receipt::{actor, action_kind}` require `'static` strings. The organ intern-leaks each distinct caller label once (`Box::leak`, safe). Documented prototype intern.

## Honest reasons are origin-receipt lateness

A recognition origin is pushed, then a justification. Density counts the favorite only when `query_lateness` returns `Honest`. Confabulated reasons stay on the cognition chain and in `dishonest_excluded`.

## Clock receipts are not a trigger

`advance_tick` appends `cron-tick` and returns. `maybe_sediment` is the density trigger. A cron-marked proposal records `cron-tick` then `sediment-request` on the attempt engine and Breaches rule `SEDIMENT-FROM-CRON`.
