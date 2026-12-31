# RESULTS — niche-lineage prototype

**Date:** 2026-12-31
**Pre-registration:** `PRE-REGISTRATION.md` sha256 `850953ea8e40986305df84743aeea4f09ae8b7ad819cf49fd622e9f0af4d5560`, frozen 2026-12-31T11:15:39Z **before** the first `cargo test`. Hash re-checked after the run: unchanged.
**Thresholds:** `SEEDS_MIN = 5`, `NICHES_MIN = 3`. Not re-tuned.

## Verdict

**Kill did not fire.** `[measured]`

| arm | setup | outcome |
|---|---|---|
| K-LOW | 1 seed, 3 niches, 3 Honest instrumented favorites | density `1/3` seeds, `3` niches; `maybe_sediment` → `BelowThreshold`; no adapter |
| K-HIGH | 5 distinct seeds, 3 niches, 5 Honest instrumented favorites | density `5/5` seeds, `3` niches, `tap_excluded = 0`; sedimented; 1 adapter |

## Controls `[measured]`

| id | outcome |
|---|---|
| C-TAP | 5 Tap favorites: `distinct_seeds = 0`, `tap_excluded = 5`; did not sediment |
| C-CRON | K-HIGH density, 100 `advance_tick`s: tick = 100, no adapter; density trigger afterwards still sedimented |
| C-CRON-GATE | K-HIGH density, `Trigger::Cron`: `SedimentRefused` naming cron; no adapter |
| C-SAME-SEED | 5 favorites, 1 seed, 3 niches: `distinct_seeds = 1`, `recognition_trials = 5`; did not sediment |
| C-CONFAB | 5 seeds × 3 niches, reasons stamped at origin: `distinct_seeds = 0`, `dishonest_excluded = 5`; did not sediment |
| C-LINEAGE | one fold: `adapter.parent = niche:a`, `codex.parent_address = voice:ten-forward/bottle`, `niche:b.parent_niche = niche:a`, citation chain shelves include `shelf:archive` |
| C-BUDGET | worker allowance 50 < `SEDIMENT_COST` 100: refused, `total_drawn` unchanged, no adapter |
| C-NOWHERE | bequest with empty origin/relayer: `ViewFromNowhere`; chained bequest accepted |

## Gates `[measured]`

- `cargo test` stable 1.99.1: **14/14**
- `cargo +1.70.0 test`: **14/14**
- `cargo clippy --all-targets -- -D warnings`: clean
- `cargo fmt --check`: clean
- `cargo tree`: only estate crates (`receipt-ledger 0.1.0`, `origin-receipt 0.1.0`, `relay-receipt 0.1.1`, `policy-chain 0.1.0`, `budget-meter 0.1.0`, plus transitive `honest-core 0.1.2`, `weight-journal 0.1.2`, `constraint-gate 0.1.0`, `escrow-budget 0.1.1`)
- two-run ledger bytes identical
- ledger verifies against its anchor
- `#![forbid(unsafe_code)]`

## Two-number density (K-HIGH) `[measured]`

`5/5` distinct seeds / recognition trials, `3` niches, `0` Tap excluded, `0` dishonest excluded.

## Two-number density (K-LOW) `[measured]`

`1/3` distinct seeds / recognition trials, `3` niches, `0` Tap excluded.

## What this does not establish

- No live model was run. Voices and seeds are labels. `[design]`
- Adapter deposit is a lineage stub, not a weight update. `[design]`
- N5 novel-criterion and N6 cross-model recognition were not tested. `[unverified]`
- Per-attempt policy engines are a design choice forced by subsequence matching; a shared governance chain would need payload-constrained steps. `[inferred]`
