# HODGE-AUDIT — discrete Helmholtz and graph-spectral siblings

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:22:35Z–04:24:56Z and 04:25:52Z–04:27:02Z. Method: `gh api repos/SuperInstance/<name>` and contents. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

Six live names compute discrete Hodge, sheaf, graph-spectral, graph-wave, or monitoring objects. None is a continuum Navier–Stokes object. `hodge`, `hodge-star`, and `discrete-hodge` returned HTTP 404. The only exact split with a `verify` checker in this set is `hodge-exact`.

## Family table `[verified-by-fetch]`

| Name | Exists | Version | What source computes | Arithmetic | Certificate / verify |
|---|---|---|---|---|---|
| `hodge-exact` | live | 0.1.0 | `src/lib.rs:1-5` exact Hodge split over Q; `Hodge::verify` `src/lib.rs:219-220` | exact i128 rationals | yes: sum equals input, pairwise orthogonal, no epsilon |
| `sheaf-laplacian` | live | 0.1.0 | `src/lib.rs:222` `L₁ = δᵀδ`; Hodge via 100 gradient-descent steps (`src/lib.rs:311`); `exact` set to `lap_x` (`src/lib.rs:321-322`) | f64 | no verify checker in fetched `src/lib.rs` |
| `graph-spectral` | live | 0.1.0 | `src/laplacian.rs:8` `L = D - A`; Fiedler power-iterates `L` after projecting out ones (`src/fiedler.rs:43-46`); Cheeger `λ₂/2 ≤ h ≤ √(2λ₂)` (`src/cheeger.rs:19`) | f64 | `exact_cheeger` returns 0.0 when `n > 20` (`src/cheeger.rs:107`) |
| `wave-conservation` | live | 0.1.2 | `src/wave.rs:2` `d²u/dt² = -L·u - γ·du/dt`; `src/lib.rs:10` `Wave speed = √λ₂` | f64 | no certificate checker |
| `plato-spectral` | live | 0.1.0 | `src/alert_dft.rs:21` DFT of alert counts; `src/conservation.rs:6-18` tile-flow sums within `1e-9`; `src/fisher_rooms.rs:4` symmetric KL | f64 | conservation helpers return bool |
| `si-hodge-consensus-demo` | live | 0.1.0 | `src/hodge.rs:3-8` claims `ω = dα + δβ + γ`; 100 Gauss–Seidel steps (`src/hodge.rs:94`); remaining flow assigned to curl iff the edge sits in a cycle (`src/hodge.rs:129-137`) | f64 | no verify checker |
| `hodge` | 404 | — | — | — | dead |
| `hodge-star` | 404 | — | — | — | dead |
| `discrete-hodge` | 404 | — | — | — | dead |

## Honesty notes `[verified-by-fetch]`

- `sheaf-laplacian` README line 171 names `hedge_decompose`; source exports `hodge_decompose`. The `exact` component is `L₁ x`, not a projection onto `im(δᵀ)`.
- `graph-spectral` and `wave-conservation` Fiedler helpers power-iterate the Laplacian after projecting out constants (`graph-spectral/src/fiedler.rs:43`; `wave-conservation/src/spectral.rs:111`). Power iteration on a PSD Laplacian converges toward the largest remaining eigenvalue.
- `si-hodge-consensus-demo` curl/harmonic split is cycle membership, not a coexact projection. Last push `2026-07-12T05:10:15Z`.
- `plato-spectral` `src/fisher_rooms.rs:1-4` names a Fisher metric and then returns symmetric KL.

## Gaps

- Tests were not re-run.
- `graph-spectral` `exact_cheeger` returning 0.0 for n>20 is a silent sentinel, not a typed refusal.
- No crate in this set is a 3D Leray projection.

## Seams

1. `hodge-exact` is the discrete projector a 2-complex residual demo can call today.
2. Graph Fiedler helpers in `graph-spectral` and `wave-conservation` need a named λ₂-identification check before any wave-speed claim is reused.
