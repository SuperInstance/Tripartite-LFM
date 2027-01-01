# ENCLOSURE-ESTATE-REMAIN-AUDIT-CHECK — parent re-read of the enclosure remain audit

Parent-check UTC: **2026-12-31T07:06:05Z**. Original: `ENCLOSURE-ESTATE-REMAIN-AUDIT.md` (122 lines, sha256 `1104c03fea6f61ccf947debdae6b876ce9bfd4586dac3c2a89cc8f424a25eac4`, 13,428 bytes). Parent re-hash matches the saved sha256. Original left unchanged. `ENCLOSURE-AUDIT.md` left unchanged (42 lines, sha256 `c55b7e8e5b92fb8a6e751019591fb0e06b44b4eb899c8400339e558fb8081f11`). `ESTATE-AUDIT.md` left unchanged (157 lines, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`). Cache: `sources/converge-20261230/enclosure-estate-remain/`. Claim-binder design files were not read. No git. No clone. No cargo test. No README edit. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 000 is neither. Status first line is the HTTP code. One-lens evidence, not a Clay verdict.

`ENCLOSURE-ESTATE-REMAIN-AUDIT-CHECK.md` was absent before this write.

## Status recount `[measured]`

Saved `*.status` files: **39**. First-line codes: 39 × `200`. HTTP 403: **0**. HTTP 404: **0**. Status 000: **0**. Each status file is one line, four bytes, text `200`. `meta/fetch-log.jsonl` has 39 rows, all status `200`. `meta/host-stop.json` and `meta/summary.json` host-stop flags are false for `api.github.com`, `raw.githubusercontent.com`, and `crates.io`. All 39 `.err` files are empty.

| Kind | Count | First-line HTTP |
|---|---:|---|
| GitHub repo lookup (`repos/`) | 7 | 200 |
| Recursive tree (`trees/`) | 7 | 200 |
| crates.io API (`crates/`) | 7 | 200 |
| raw README.md | 7 | 200 |
| raw Cargo.toml | 7 | 200 |
| raw RESULTS.md | 4 | 200 |

RESULTS.md was saved only for `interval-core`, `exact-units`, `continued-fractions`, and `deterministic-transcendental`. Trees for `honest-core`, `e-process`, and `e-fixed` list no `RESULTS.md`. No RESULTS.md status file exists for those three names.

Fetch clocks on the saved cache: `meta/summary.json` `started` `2026-12-31T06:57:39Z`, `finished` `2026-12-31T06:58:09Z`. `fetch-end.txt` and `meta/fetch-end.txt` are `2026-12-31T06:58:09Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:57:39 GMT` on `repos/interval-core.headers`. Last saved `Date` header: `Thu, 31 Dec 2026 06:58:08 GMT` on `raw/e-fixed/README.md.headers` and `raw/e-fixed/Cargo.toml.headers`. First fetch-log row `2026-12-31T06:57:39Z`. Last fetch-log row `2026-12-31T06:58:08Z`.

## Seven names and live versions `[verified-by-fetch]`

The seven names are `interval-core`, `honest-core`, `exact-units`, `continued-fractions`, `deterministic-transcendental`, `e-process`, and `e-fixed`. All seven repo bodies: default branch `main`, language `Rust`, fork `false`. All seven recursive trees: `truncated: false`. GitHub Cargo is the default-branch `Cargo.toml` `version` line. crates.io max is `crate.max_version`. All seven max versions have `yanked: false`.

| Crate | GitHub Cargo | crates.io max | Tree `sha` | `pushed_at` |
|---|---|---|---|---|
| `interval-core` | 0.1.2 (`Cargo.toml:5`) | 0.1.2 | `d6754bec47e37b56f0a7d3631da03fafede78ebe` | 2026-12-31T05:00:42Z |
| `honest-core` | 0.1.2 (`Cargo.toml:16`) | 0.1.2 | `d78a1309e620893d96524dc80cbffdc1e72c939f` | 2026-12-31T02:18:44Z |
| `exact-units` | 0.1.2 (`Cargo.toml:5`) | 0.1.2 | `7b0a813c1b6f00d7c57aae39ddc60610e1e2b9f1` | 2026-12-30T16:42:16Z |
| `continued-fractions` | 0.1.1 (`Cargo.toml:6`) | 0.1.1 | `0abdd4736f4956694386bcf08d7bb97113916d93` | 2026-12-31T05:00:47Z |
| `deterministic-transcendental` | 0.1.2 (`Cargo.toml:18`) | 0.1.2 | `1005f3ba0c03f0f1d7c2876be1771fedc1f4ee6e` | 2026-12-31T04:58:18Z |
| `e-process` | 0.1.4 (`Cargo.toml:3`) | 0.1.4 | `0701aa46dd739218704f1324bb42dc0738111c99` | 2026-12-31T05:00:06Z |
| `e-fixed` | 0.1.1 (`Cargo.toml:3`) | 0.1.1 | `270c16d71875898700981eeacb17dd232681beaf` | 2026-12-30T07:26:07Z |

Live GitHub Cargo versus crates.io max disagreement count on this seven-name set: **0**.

crates.io `updated_at` and max-version checksums match the note:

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

## Token scan `[measured]`

Opened raw bodies: **18** (7 README, 7 Cargo.toml, 4 RESULTS.md). crates.io JSON bodies: **7**. Case-insensitive scan of those 25 bodies: `Navier` 0, `Stokes` 0, `Leray` 0, `incompressible` 0, `continuum` 0. `residual` hits **3**, all in `deterministic-transcendental`:

- README `:14`: `1.7× residual`
- RESULTS `:28`: `__sinf/__cosf` diverge at step 1 (`1.7× residual`)
- RESULTS `:30`: Q32.32 bit-exact 1e6 steps, residual `2.25e-4`

Those three lines are libm / fixed-point residuals. No opened body certifies a continuum Navier–Stokes residual.

## Sharp cites re-opened `[verified-by-fetch]`

- `interval-core` README `:3-4` enclosure and determinism. README `:12` `v0.1.2`. README `:46-51` defines `Interval::entire()` as `[i128::MIN, i128::MAX]` and says division by an interval containing zero is `DivByZero`, with `entire()` available if the caller asks for it.
- `interval-core` RESULTS `:31` design cost `up to ~1 unit width per irrational endpoint`. RESULTS `:32-33` empty/entire sentinel and never-silent-`entire()`. RESULTS `:43` `ops=2634`, `violations=0`, `errors_matched=370`, `exp_band_fallbacks=0`. RESULTS `:53` crates.io HTTP 404 and `not published`. RESULTS `:62` geometric-tail width `~2.4e-8`.
- `honest-core` Cargo.toml `:1-10` is the cargo-normalized header. Version line `:16` is `0.1.2`. Tree lists `Cargo.toml.orig`. That orig file is absent from this remain cache. README prints typed certificates, a closed refusal vocabulary, and a SHA-256 chain. README has no `interval` token.
- `exact-units` README `:9` still says `v0.1.0`. README `:41` catalog `147` entries. RESULTS header `:1` still says `exact-units 0.1.0`. RESULTS `:47` still prints crates.io HTTP 404.
- `continued-fractions` README `:9-11` two `f64` helpers. README `:115-116` crates.io name was free (HTTP 404) when built. RESULTS header `:1` still says `continued-fractions 0.1.0`. RESULTS `:56` still prints crates.io HTTP 404.
- `deterministic-transcendental` README `:3` NOT exact. README `:11` `v0.1.2`. README `:71-72` sin/cos interval Q64 width `≤ 2^-56`; exp interval width scales with result magnitude. RESULTS `:22` crates.io HTTP 404. RESULTS `:98-105` worst `|truth−center|/(half-width)` against a 100-digit oracle.
- `e-process` README `:13` bet-cap fix shipped in `0.1.3`. README `:38` pin `e-process = "0.1.4"`. README `:99` and `:629` observations in `[0, 1]`. README `:384-387` type-I rates `0.0303`, `0.0365`, `0.0260`, `0.0276`. README `:404-409` confidence-sequence widths against a fixed-n Wald width on one Bernoulli run. README `:430` narrates an example for `0.1.3`. README `:649-650` measured type-I rates `0.026–0.037` at `α = 0.05`. README `:658` needs `std`. Tree lists no `RESULTS.md`.
- `e-fixed` Cargo.toml `:21` `honest-core = "0.1.1"`. README `:21` depends only on `honest-core`. Tree lists `rounding-budget/results/*.json` and `rounding-budget/results_run.log`. Those files are absent from this remain cache. Tree lists no `RESULTS.md`.

`src/` bodies are listed on the seven trees and are absent from this remain cache.

## Width versus `entire()` or a declared band `[measured]`

Width versus `entire()` or a declared band stays a **GAP**. No saved README, Cargo.toml, RESULTS.md, or crates.io JSON body prints a measured census of enclosure widths versus `entire()` or versus a declared residual band. The opened width lines named above are design sentences, hull-tightness prints, a geometric-tail width, and an `e-process` confidence-sequence width table. None of those lines is that census.

## `ENCLOSURE-AUDIT.md` `e-process` row

`ENCLOSURE-AUDIT.md` still prints `e-process` GitHub `0.1.3` beside crates.io `0.1.4`. Family table line 18: `| `e-process` | 0.1.3 | 0.1.4 |`. Drift line 23: `e-process` GitHub Cargo 0.1.3 vs crates.io 0.1.4. Live remain-cache GitHub Cargo `:3` is `version = "0.1.4"`. Live crates.io max is `0.1.4`. `ESTATE-AUDIT.md:54` prints `0.1.4` / `0.1.4`.

## Splits left unsmoothed

These splits are on the landed files. They are recorded here as printed.

1. `ENCLOSURE-AUDIT.md:18` still prints `e-process` GitHub Cargo `0.1.3` and crates.io `0.1.4`. Live GitHub Cargo is `0.1.4`. `ESTATE-AUDIT.md:54` already prints live `0.1.4` / `0.1.4`.
2. `e-fixed` `Cargo.toml:21` depends on `honest-core = "0.1.1"`. Live `honest-core` GitHub Cargo and crates.io max are `0.1.2`. `ESTATE-AUDIT.md:41` already records this dependency split.
3. `exact-units` README `:9` still says `v0.1.0`. Live Cargo is `0.1.2`. RESULTS header `:1` still says `exact-units 0.1.0`. RESULTS `:47` still prints crates.io HTTP 404.
4. `continued-fractions` RESULTS header `:1` still says `continued-fractions 0.1.0`. Live Cargo is `0.1.1`. RESULTS `:56` still prints crates.io HTTP 404. README `:115-116` still says the crates.io name was free (HTTP 404) when the crate was built.
5. `interval-core` README `:12` says `v0.1.2`. RESULTS `:53` still prints crates.io HTTP 404 and `not published`. Live crates.io max is `0.1.2`.
6. `deterministic-transcendental` README `:11` says `v0.1.2`. RESULTS `:22` still prints crates.io HTTP 404.
7. `honest-core` GitHub `Cargo.toml` is cargo-normalized (`:1-10`). Tree lists `Cargo.toml.orig`. Version line is `0.1.2`.
8. `e-process` README `:13` still says the bet-cap fix shipped in `0.1.3`. README `:38` pins `0.1.4`. Line `:430` still narrates an example for `0.1.3`.
9. GitHub repository descriptions and crates.io descriptions disagree in wording on `honest-core`, `exact-units`, `continued-fractions`, and `e-process`. Version numbers on those four names still agree. Descriptions agree on `interval-core`, `deterministic-transcendental`, and `e-fixed`.

## Parent versus note

No recount disagreement was found between `ENCLOSURE-ESTATE-REMAIN-AUDIT.md` and the saved remain cache on the 39-status census, the seven live versions, the token scan, the re-opened sharp cites, the width GAP, or the `ENCLOSURE-AUDIT.md` `e-process` 0.1.3 / 0.1.4 print.

## Verdict

The 39-status HTTP 200 census, the seven live versions, the token scan, the sharp cites including `interval-core` README `:46-51`, the RESULTS lines, the `deterministic-transcendental` residual lines, and `e-process` README `:404-409` match the saved cache. `ENCLOSURE-AUDIT.md` still prints `e-process` GitHub `0.1.3` beside crates.io `0.1.4`. Width versus `entire()` or a declared band stays a GAP. Commit-safe: **yes**, as one-lens evidence beside the unchanged note. The original note was not edited. Tests were not re-run. Not a Clay verdict.
