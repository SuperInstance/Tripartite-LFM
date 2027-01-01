# ENCLOSURE-ESTATE-REMAIN-AUDIT — live re-open of the enclosure family

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T06:57:39Z`–`06:58:09Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:57:39 GMT`. Last saved `Date` header: `Thu, 31 Dec 2026 06:58:08 GMT`. Cache: `sources/converge-20261230/enclosure-estate-remain/`. Method: `GET https://api.github.com/repos/SuperInstance/<name>`, recursive `git/trees/main?recursive=1`, `raw.githubusercontent.com` README / Cargo.toml / RESULTS.md when the tree lists it, crates.io `/api/v1/crates/<name>`. GitHub calls used `gh api`. User-Agent `grok-desk-research/1.0`. Status, headers, body, err, and url saved for every request. No clone. No git. No `cargo test`. No README edit. `ENCLOSURE-AUDIT.md` and `ESTATE-AUDIT.md` were left unchanged. Claim-binder design files were not read. HTTP 403 is recorded as 403. Status 000 is recorded as 000. Labels: `[verified-by-fetch]`, `[measured]`, `[inferred]`. One-lens evidence, not a Clay verdict.

`ENCLOSURE-ESTATE-REMAIN-AUDIT.md` was absent at write time. Cache `enclosure-estate-remain/` was absent at fetch start, so this pass fetched live. `fetch-end.txt` is `2026-12-31T06:58:09Z`.

Prior notes read: `ENCLOSURE-AUDIT.md` (42 lines) and the current 157-line `ESTATE-AUDIT.md`. Those two files still print the earlier enclosure rows. This remain pass re-opens the seven names `ENCLOSURE-AUDIT.md` tabled. Cap 8. The eighth slot stayed unused. `ESTATE-AUDIT.md` also names `fidelity-cert` as an enclosure pattern and `clipspan` as an interval-trig sibling; those two sit in the motion family and were not opened here.

## Verdict `[verified-by-fetch]`

All seven enclosure-family names are live on GitHub and crates.io. GitHub HEAD Cargo and crates.io max agree on every name. `e-process` is now `0.1.4` on both sides. `ENCLOSURE-AUDIT.md` still prints GitHub `0.1.3` beside crates.io `0.1.4`. That earlier split has moved. The live GitHub versus crates.io version disagreement count on this seven-name set is **0**.

No opened body certifies a continuum Navier–Stokes residual. Case-insensitive scan of the 18 opened raw bodies (7 README, 7 Cargo.toml, 4 RESULTS.md) plus the 7 crates.io JSON bodies: `Navier` 0, `Stokes` 0, `Leray` 0, `incompressible` 0, `continuum` 0. `residual` hits 3, all in `deterministic-transcendental` README `:14` and RESULTS `:28` / `:30`, quoting gridclaw `__sinf/__cosf` 1.7× residual and a Q32.32 residual `2.25e-4`. Those lines are libm / fixed-point residuals. They are not a continuum NS residual.

Width versus `entire()` or a declared band stays a **GAP**. Landed `interval-core` RESULTS.md prints design sentences about `entire()` and about ~1 unit width per irrational endpoint. It does not print a measured width census versus `entire()` or versus a declared residual band.

## Why these seven names `[measured]`

`ENCLOSURE-AUDIT.md` family table lines 13–19 names `interval-core`, `honest-core`, `exact-units`, `continued-fractions`, `deterministic-transcendental`, `e-process`, and `e-fixed`. No later grok2 remain note had opened a remain body cache for this family. `sources/converge-20261230/enclosure-recheck/` is an earlier recheck cache, not a remain audit. `CONTINUUM-SEARCH-HITS-AUDIT.md` opened `continued-fractions` at `2026-12-31T06:51:14Z`–`06:52:35Z` for a continuum-search question. This pass re-fetched that name into the remain cache because the remain cache was empty.

`src/` bodies were not opened this pass. The fetch list was GitHub repo, recursive tree, README, Cargo.toml, RESULTS.md if present, and crates.io.

## HTTP census `[measured]`

Saved status files: **39**. HTTP 200: **39**. HTTP 403: **0**. HTTP 404: **0**. Status 000: **0**. Host-stop flags stayed false.

| Kind | Count | HTTP |
|---|---:|---|
| GitHub repo lookup | 7 | 200 |
| Recursive tree | 7 | 200 |
| crates.io API | 7 | 200 |
| raw README.md | 7 | 200 |
| raw Cargo.toml | 7 | 200 |
| raw RESULTS.md | 4 | 200 |

RESULTS.md was fetched only where the recursive tree listed `RESULTS.md`: `interval-core`, `exact-units`, `continued-fractions`, `deterministic-transcendental`. Trees for `honest-core`, `e-process`, and `e-fixed` list no `RESULTS.md`. Those three RESULTS.md URLs were not requested.

## Live-version table `[verified-by-fetch]`

GitHub Cargo is the default-branch `Cargo.toml` `version` line. crates.io max is `crate.max_version`. All seven crates.io max versions have `yanked: false`.

| Crate | GitHub Cargo | crates.io max | GitHub vs crates.io | RESULTS.md | Tree `sha` for `main` | `pushed_at` |
|---|---|---|---|---|---|---|
| `interval-core` | 0.1.2 (`Cargo.toml:5`) | 0.1.2 | agree | present | `d6754bec47e37b56f0a7d3631da03fafede78ebe` | 2026-12-31T05:00:42Z |
| `honest-core` | 0.1.2 (`Cargo.toml:16`) | 0.1.2 | agree | absent | `d78a1309e620893d96524dc80cbffdc1e72c939f` | 2026-12-31T02:18:44Z |
| `exact-units` | 0.1.2 (`Cargo.toml:5`) | 0.1.2 | agree | present | `7b0a813c1b6f00d7c57aae39ddc60610e1e2b9f1` | 2026-12-30T16:42:16Z |
| `continued-fractions` | 0.1.1 (`Cargo.toml:6`) | 0.1.1 | agree | present | `0abdd4736f4956694386bcf08d7bb97113916d93` | 2026-12-31T05:00:47Z |
| `deterministic-transcendental` | 0.1.2 (`Cargo.toml:18`) | 0.1.2 | agree | present | `1005f3ba0c03f0f1d7c2876be1771fedc1f4ee6e` | 2026-12-31T04:58:18Z |
| `e-process` | 0.1.4 (`Cargo.toml:3`) | 0.1.4 | agree | absent | `0701aa46dd739218704f1324bb42dc0738111c99` | 2026-12-31T05:00:06Z |
| `e-fixed` | 0.1.1 (`Cargo.toml:3`) | 0.1.1 | agree | absent | `270c16d71875898700981eeacb17dd232681beaf` | 2026-12-30T07:26:07Z |

All seven repo lookups returned default branch `main`, language `Rust`, fork `false`. All seven recursive trees returned `truncated: false`.

crates.io `updated_at` and max-version checksums `[verified-by-fetch]`:

| Crate | crates.io `updated_at` | max checksum |
|---|---|---|
| `interval-core` | 2026-12-30T14:59:46.959636Z | `a79aca16aecd590678f5f89743b423c415e499921a7f69973480413842a32375` |
| `honest-core` | 2026-12-30T23:47:00.157033Z | `1fadb8ae8566dec99ffaa2a59133844d53e8469182cc49fe32cc7471af01001f` |
| `exact-units` | 2026-12-30T15:00:09.823861Z | `ef17e46eb3081e4df38a2e36418bb2acd2932dd31cfff5b7b4452ae7dcfcd71c` |
| `continued-fractions` | 2026-12-30T14:59:16.63246Z | `5b5a70a982fb84a40e2e3b404ba2d91fdc83bf945e419140af3398459a498eb9` |
| `deterministic-transcendental` | 2026-12-30T14:58:37.699268Z | `a2388b64843db1a56992330349195d73835822c1e8235d750d38a39f910b97c2` |
| `e-process` | 2026-12-29T10:07:52.603899Z | `81ac2c217f2f8beaf0ad7311b68b92918f1237d4594f252749cc95b73ca30050` |
| `e-fixed` | 2026-12-29T20:08:51.954407Z | `455139ef411d90fdd4c943eb3801b86d2f2fc8d1fc586c4755625e6cc93953b9` |

`interval-core` and `e-process` tree `sha` values match the HEADs printed in `ESTATE-AUDIT.md` lines 19–20. `continued-fractions` tree `sha` `0abdd473…` differs from the enclosure-recheck HEAD prefix `e23291e9`. `deterministic-transcendental` tree `sha` `1005f3ba…` differs from the enclosure-recheck HEAD prefix `411a5645`. Cargo versions on those two names stayed `0.1.1` and `0.1.2`.

## Version splits left unsmoothed `[verified-by-fetch]`

Live GitHub Cargo versus crates.io max: all seven agree. Other splits remain on the landed files.

1. `ENCLOSURE-AUDIT.md:18` still prints `e-process` GitHub Cargo `0.1.3` and crates.io `0.1.4`. Live GitHub Cargo `:3` is `version = "0.1.4"`. Live README install pin `:38` is `e-process = "0.1.4"`. `ESTATE-AUDIT.md:54` already prints live `0.1.4` / `0.1.4`. The enclosure note and the estate synthesis disagree with each other on that GitHub row.
2. `e-fixed` `Cargo.toml:21` depends on `honest-core = "0.1.1"`. Live `honest-core` GitHub Cargo and crates.io max are `0.1.2`. `ESTATE-AUDIT.md:41` already records this dependency split.
3. `exact-units` README `:9` still says `v0.1.0`. Live Cargo is `0.1.2`. RESULTS header `:1` still says `exact-units 0.1.0`. RESULTS `:47` still prints crates.io HTTP 404 for the name.
4. `continued-fractions` RESULTS header `:1` still says `continued-fractions 0.1.0`. Live Cargo is `0.1.1`. RESULTS `:56` still prints crates.io HTTP 404. README `:115-116` still says the crates.io name was free (HTTP 404) when the crate was built.
5. `interval-core` README `:12` now says `v0.1.2`, matching live Cargo. RESULTS `:53` still prints crates.io HTTP 404 and `not published`. Live crates.io max is `0.1.2`.
6. `deterministic-transcendental` README `:11` says `v0.1.2`, matching live Cargo. RESULTS `:22` still prints crates.io HTTP 404.
7. `honest-core` GitHub `Cargo.toml` is the cargo-normalized published form (`:1-10`). The tree also lists `Cargo.toml.orig`. That orig file was not opened this pass. The version line is still `0.1.2`.
8. `e-process` README `:13` still says the bet-cap fix shipped in `0.1.3`. The same README `:38` pins `0.1.4`. Line `:430` still narrates an example for `0.1.3`.
9. GitHub repository descriptions and crates.io descriptions disagree in wording on `honest-core`, `exact-units`, `continued-fractions`, and `e-process`. Version numbers on those four names still agree.

## What the opened bodies certify `[verified-by-fetch]`

| Crate | Opened bodies say | Continuum NS residual |
|---|---|---|
| `interval-core` | Checked `i128` intervals, outward rounding, empty/entire first-class. README `:3-4` enclosure and determinism, not exactness. README `:12` v0.1.2. | no |
| `honest-core` | Typed certificates, closed refusal vocabulary, SHA-256 chain. README has no interval kernel and no NS residual. | no |
| `exact-units` | Exact-rational unit conversion. README `:9` still v0.1.0. Catalog 147 entries. | no |
| `continued-fractions` | Exact `i128` continued fractions and best approximation. README `:9-11` two `f64` helpers. | no |
| `deterministic-transcendental` | Pinned-rounding Q64.64 hulls. README `:3` NOT exact. README `:71` sin/cos interval Q64 width `≤ 2^-56`. | no |
| `e-process` | Anytime-valid e-values, betting, Ville threshold. README `:38` pin `0.1.4`. Observations in `[0, 1]` (`:99`, `:629`). Needs `std` (`:658`). | no |
| `e-fixed` | Integer Q16 betting e-process. README `:21` depends only on `honest-core`. No RESULTS.md on the tree. | no |

`e-process` README `:649-650` prints measured type-I rates `0.026–0.037` at `α = 0.05`. Table `:384-387` prints `0.0303`, `0.0365`, `0.0260`, `0.0276`. Those are sequential-test rates on `[0, 1]` streams. They are crate self-reports. Tests were not re-run.

`e-fixed` tree lists `rounding-budget/results/*.json` and `rounding-budget/results_run.log`. Those files are not `RESULTS.md`. They were not opened this pass.

## Width versus `entire()` or a declared band `[verified-by-fetch]`

The asked comparison stays a **GAP**.

`interval-core` README `:46-51` defines `Interval::entire()` as `[i128::MIN, i128::MAX]` and says division by an interval containing zero is `DivByZero`, with `entire()` available if the caller asks for it. RESULTS `:32-33` repeats the empty/entire sentinel and the never-silent-`entire()` rule as design. RESULTS `:31` prints the design cost `up to ~1 unit width per irrational endpoint`. RESULTS `:43` prints `exp_band_fallbacks=0` inside the 2634-op conformance row. RESULTS `:62` prints a geometric-tail width `~2.4e-8` for the exact-rational `exp` reference. None of those lines is a measured table of enclosure widths versus `entire()` or versus a declared residual band.

`deterministic-transcendental` README `:71-72` prints sin/cos interval Q64 width `≤ 2^-56` and says exp interval width scales with result magnitude. RESULTS `:98-105` prints worst `|truth−center|/(half-width)` against a 100-digit oracle. Those lines measure hull tightness against a true transcendental value. They do not print width versus `entire()` or versus a declared NS residual band.

`e-process` has no RESULTS.md. README `:404-409` prints confidence-sequence widths against a fixed-n Wald width on one Bernoulli run. That table is a CS-width print. It is not an enclosure width versus `entire()`.

`honest-core`, `exact-units`, `continued-fractions`, and `e-fixed` opened bodies print no width-versus-`entire()` census and no declared residual-band width table.

## Gaps

- Tests were not re-run. RESULTS and README numbers stay crate self-reports.
- `src/` implementing files were listed on the trees and were not opened this pass.
- `honest-core` `Cargo.toml.orig` was listed and was not opened.
- `e-fixed` `rounding-budget/results/` files were listed and were not opened.
- `fidelity-cert` and `clipspan` are named in `ESTATE-AUDIT.md` as enclosure / interval siblings and were left unopened under the eight-repo cap after the seven `ENCLOSURE-AUDIT.md` names.
- crates.io tarballs were not fetched. Version comparison used the crates.io API max version and the GitHub default-branch Cargo.toml.
- Width versus `entire()` or a declared band remains a GAP.

## Closing verdict

Live enclosure-family versions, GitHub Cargo / crates.io max: `interval-core` 0.1.2 / 0.1.2; `honest-core` 0.1.2 / 0.1.2; `exact-units` 0.1.2 / 0.1.2; `continued-fractions` 0.1.1 / 0.1.1; `deterministic-transcendental` 0.1.2 / 0.1.2; `e-process` 0.1.4 / 0.1.4; `e-fixed` 0.1.1 / 0.1.1. HTTP census: 39 requests, 39 HTTP 200, 0 HTTP 403, 0 HTTP 404, 0 status 000. No opened body certifies a continuum Navier–Stokes residual. Width versus `entire()` or a declared band stays a GAP. One-lens evidence, not a Clay verdict.
