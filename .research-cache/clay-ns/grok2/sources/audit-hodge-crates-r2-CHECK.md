# audit-hodge-crates-r2-CHECK — parent re-read of saved crates.io bodies

Access date 2026-12-30. Parent re-read of `audit-hodge-crates-r2.md` against `sources/converge-20261230/hodge-crates/`. The r2 note and `audit-hodge-crates.md` were left unchanged. No cargo test.

## Matched

- Table has 60 query rows. Saved `.status` files: 35 HTTP 200, 25 HTTP 404, 0 HTTP 403.
- Every 200 row’s crate name, `max_version`, and `updated_at` match the saved JSON.
- The 34 quoted descriptions match the saved JSON descriptions exactly.
- Unique published crate names among the 200s: 34. `hodge-theory` and `hodge_theory` both resolve to `hodge_theory`.
- `hodge_theory` repository is `https://github.com/casey-digennaro/hodge_theory`. `persistent-sheaf` repository field is empty.
- The 404 paragraph lists the same 25 names as the table.
- Grep of the saved 200 descriptions for Navier, Stokes, Leray, continuum, regularity, and incompressible returned no hits.
- `fetch-log.tsv` is present.

## Verdict

No saved description in this set claims a continuum Hodge decomposition, an NS residual, or a Leray projection. `spectral-gap` 0.1.2 and `obstruction-consensus` 0.1.1 remain graph-scoped published claims.
