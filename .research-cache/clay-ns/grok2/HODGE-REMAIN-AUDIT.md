# HODGE-REMAIN-AUDIT — remaining Hodge and FA names

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:41:09Z–04:44:16Z. Method: raw GitHub file fetches; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

Four remaining names are live on GitHub. `hodge-consensus-rs` `src/lib.rs` is a 34-byte comment. `hodge-theory` crates.io points at a foreign repository. None is a 3D Leray projection or an NS residual certificate.

## Family table `[verified-by-fetch]`

| Name | GitHub Cargo | crates.io | What fetched source shows |
|---|---|---|---|
| `func-analysis` | 0.1.0 | 404 | Banach / Hilbert / Sobolev modules (`src/lib.rs:3-5`); `SobolevSpace` is a 1D grid on `[0,1]` (`src/sobolev.rs:6-8`) |
| `hodge-theory` | package `hodge_theory` 0.1.0 | `hodge_theory` 0.1.0, repository `https://github.com/casey-digennaro/hodge_theory` | Hodge-diamond tables (`src/lib.rs:1-12`); Cargo `repository` field is the foreign GitHub path |
| `lau-hodge-decomposition-agents` | 0.1.0 | 404 | lib comment claims `ω = dα + δβ + h` for agent signals (`src/lib.rs:5-9`); modules include `decomposition`, `betti`, `laplacian` |
| `hodge-consensus-rs` | package `hodge-consensus` 0.1.0 | name `-rs` 404 | `src/lib.rs` is `// Hodge consensus implementation` only (34 bytes). Cargo package name collides with published `hodge-consensus` 0.2.1 |

## Honesty notes `[verified-by-fetch]`

- `hodge-theory` Cargo line 6 and crates.io repository field both name `casey-digennaro/hodge_theory`, not the SuperInstance tree.
- `hodge-consensus-rs` Cargo name `hodge-consensus` collides with the live `hodge-consensus` crate audited in HODGE-EXTRA-AUDIT.md.
- `func-analysis` Sobolev stand-in matches the `lau-functional-analysis` 1D grid pattern.

## Gaps

- Tests were not re-run.
- Module bodies under `lau-hodge-decomposition-agents/src/` besides `lib.rs` were not fetched this pass.
- No crate in this set is a 3D Leray projection.

## Seams

1. `hodge-consensus-rs` cannot be cited as a HodgeRank implementation from the fetched `src/lib.rs`.
2. `hodge_theory` receipts have to name the foreign crates.io repository field.
