# DESIGN — niche-lineage (rooms v2 N3/N4 spine)

**Status:** `[design]` for the organ; measurements live in `RESULTS.md`.
**Pre-registration:** `PRE-REGISTRATION.md` sha256 `850953ea8e40986305df84743aeea4f09ae8b7ad819cf49fd622e9f0af4d5560`, frozen 2026-12-31T11:15:39Z before any run.

## Why this organ

Rooms v2 iteration 4 moved the unit of development from the agent to the niche. Lineage is the artifact. Consolidation is sedimentation gated on recognition density, not a nightly cron. This prototype builds that spine (N3 lineage pointers, N4 density + trigger) as a fold over receipts, composing published organs by version.

## Composition

| organ | version | role in this prototype |
|---|---|---|
| `receipt-ledger` | 0.1.0 | the niche context *is* a hash-chained ledger; every act is a receipt |
| `origin-receipt` | 0.1.0 | a recognition's reason is a justification; only `Honest` lateness counts toward density |
| `relay-receipt` | 0.1.1 | a bequest is a relayed fact; a shared fact with no chain is `ViewFromNowhere` and is refused |
| `policy-chain` | 0.1.0 | sedimentation is a sequence: `density-below` then `sediment-request` is a Breach; `cron-tick` then `sediment-request` is a Breach |
| `budget-meter` | 0.1.0 | a sediment dispatch draws quanta; over-budget is Refused with a receipt, nothing drawn |

The leaf crate adds no third-party dependency. Transitive crates are the estate's own (`honest-core`, `weight-journal`, `constraint-gate`, `escrow-budget`).

## Niche as receipt-chain context

Opening a niche appends `niche-open` with attested body:

- `niche_id`
- `parent_niche` (optional lineage pointer)
- `shelf` addresses
- `room`, `prompt_family`

Planting a seed appends `plant-seed`. The agent is a seed; the niche persists on the chain.

## Recognition density as a fold

A favorite appends `favorite` or `tap-favorite`. The attested body carries `niche_id`, `voice`, `criterion`, `seed`, `reason`, `instrumented`, and the origin-receipt justification seq.

The fold reads the ledger plus attested bodies plus the cognition chain:

```
recognition_density(voice) =
  distinct seeds among Honest, instrumented=1 favorites that chose `voice`
```

Tap favorites (`instrumented=0`) are recorded and counted in `tap_excluded`. They never enter the density numerator. Confabulated or unlinked reasons do not count.

Two-number report: `distinct_seeds / recognition_trials`, with `distinct_niches` and `tap_excluded`.

## Sedimentation trigger (not a cron)

`maybe_sediment(voice)` folds density. If `distinct_seeds >= 5` AND `distinct_niches >= 3`, it attempts compression. `advance_tick` appends `cron-tick` and never calls `maybe_sediment`.

Each attempt builds a fresh `policy-chain` engine (sequence matching is an ordered subsequence; a historical `density-below` on a shared chain would poison a later legitimate sediment):

1. If the caller marked the attempt as cron-driven, record `cron-tick`.
2. Record `density-crossed` or `density-below` from the fold.
3. `check_proposal(sediment-request)`.
4. Clear **and** density crossed **and** not cron → compress.
5. Otherwise refuse; evidence stays on the attempt chain and a `sediment-refuse` receipt lands on the niche ledger.

Compression:

- charges `budget-meter` `SEDIMENT_COST` on worker `sedimentor`
- deposits an adapter stub with `adapter.parent`
- deposits a codex entry with `codex.parent_address`
- appends one `sediment` receipt whose body carries those pointers

Rollback is a later receipt, not a deletion. This prototype records the deposit; it does not train weights.

## Lineage in one fold

`fold()` returns `World` with:

- `niches[id].parent_niche`
- `adapters[id].parent`
- `codex[addr].parent_address`

`World::citation_chain(adapter_id)` walks those pointers back to the archive shelf. One fold, then a pointer walk. No second journal scan.

## Frozen threshold

`SEEDS_MIN = 5`, `NICHES_MIN = 3`. See pre-registration. Never re-tuned.

## Honest limits

- No live model. Voices and seeds are labels.
- Adapter deposit is a lineage-bearing stub, not a weight update.
- N5 novel-criterion and N6 cross-model recognition are out of scope.
- Policy-chain engines are per attempt, so Open/Breach is about *this* proposed sequence.
- `Receipt::{actor, action_kind}` are `&'static str`; the organ intern-leaks labels for the process lifetime. That is a prototype intern, documented in `DISCOVERY.md`.
