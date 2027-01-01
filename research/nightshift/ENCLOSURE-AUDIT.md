# ENCLOSURE-AUDIT — interval, units, e-process

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:22:35Z–04:24:56Z. Method: `gh api` Cargo.toml / `src/lib.rs`; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

All seven names are live on GitHub and crates.io. Six GitHub HEAD versions match crates.io. `e-process` GitHub HEAD is 0.1.3; crates.io max is 0.1.4. None of the seven evaluates a Navier–Stokes residual. `interval-core` is the integer enclosure kernel a residual pipeline can call after scaling.

## Family table `[verified-by-fetch]`

| Crate | GitHub Cargo | crates.io max | no_std | What the source certifies |
|---|---|---|---|---|
| `interval-core` | 0.1.2 | 0.1.2 | yes | checked `i128` intervals, outward rounding (`src/lib.rs:3-8`) |
| `honest-core` | 0.1.2 | 0.1.2 | yes | typed certificate / verdict vocabulary |
| `exact-units` | 0.1.2 | 0.1.2 | yes | exact-rational unit conversion |
| `continued-fractions` | 0.1.1 | 0.1.1 | yes | exact CF / best approximation |
| `deterministic-transcendental` | 0.1.2 | 0.1.2 | yes | pinned-rounding transcendental hulls |
| `e-process` | 0.1.3 | 0.1.4 | no | anytime-valid e-values, betting, Ville threshold (`src/lib.rs:1-10`) |
| `e-fixed` | 0.1.1 | 0.1.1 | yes | integer Q16 betting e-process (`src/lib.rs:1-10`) |

## Drift `[verified-by-fetch]`

- `e-process` GitHub Cargo 0.1.3 vs crates.io 0.1.4.
- `e-fixed` `Cargo.toml:21` depends on `honest-core` 0.1.1 while `honest-core` HEAD and crates.io are 0.1.2.
- `interval-core` `src/lib.rs:8-9` says no floating point is used anywhere in this crate. That sentence is about the library source fetched here; tests were not re-read this pass.

## What a residual can use today `[verified-by-fetch]`

- Enclosure arithmetic: `interval-core` integer hulls. Endpoints are integers, so a PDE residual needs a declared scale.
- Certificate envelope: `honest-core` can wrap a verdict. It does not compute the residual.
- `e-process` and `e-fixed` monitor bounded or binary evidence. They do not ingest a PDE residual without an adapter those crates do not ship.

## Gaps

- Tests were not re-run.
- README/RESULTS unpublished-language drift was reported by the enclosure subagent and was not fully re-read in this parent pass.
- No crate in this set emits an NS residual band.

## Seams

1. `ns-residual-cert` can wrap `interval-core` + `honest-core` once a 2D snapshot residual exists.
2. An `e-process` residual monitor needs a declared map from residual magnitude into the crate’s bounded-mean interface.
