# CONTINUUM-SEARCH-HITS-AUDIT-CHECK

Parent-check UTC: **2026-12-31T06:58Z**. Lane: grok2. Note: `CONTINUUM-SEARCH-HITS-AUDIT.md`. Cache: `sources/converge-20261230/continuum-search-hits/`. Search bodies re-read from `sources/converge-20261230/continuum-runtime-family/search/`. Destination `CONTINUUM-SEARCH-HITS-AUDIT-CHECK.md` was absent at write time. Original note left unchanged. Claim-binder design files were not read. No git. No clone. No push. No README edit. No new HTTP fetch. HTTP 403 is not 404. Status 000 is neither. First line of a `*.status` file is the HTTP code. Raw bodies are `*.body` files. Search bodies in the family cache are stored as `continuum.body` and `dyadic.body`. `all-names.json` is a list of dicts; membership uses the `name` field. Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens parent-check, not a Clay verdict.

## Note identity `[measured]`

- Path: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/CONTINUUM-SEARCH-HITS-AUDIT.md`
- Line count: **201**
- sha256: `f3a847b58151bc74ac43ac0678ed43af16e8a0ea0c887c1e71ab482a5df78d51`
- Bytes: 17890
- mtime UTC: `2026-12-31T06:54:26Z`

## 1. Status sidecar recount `[measured]`

Every `*.status` sidecar under this cache. First line of each file is the code. Each status file is one line. Every status sidecar has paired `*.body`, `*.headers`, `*.err`, and `*.url`. `meta/fetch-log.jsonl` has 46 rows, statuses `200` and `404` only.

| Surface | Files | 200 | 404 | 403 | 000 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `repos/*.status` | 3 | 3 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 3 | 3 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 37 | 37 | 0 | 0 | 0 | 0 |
| `crates/*.status` | 3 | 2 | 1 | 0 | 0 | 0 |
| **Total** | **46** | **45** | **1** | **0** | **0** | **0** |

The note table **46 = 45 HTTP 200 + 1 HTTP 404** matches. `meta/http-counts.json` matches the same census. The single HTTP 404 is `crates/lau-solid-mechanics.status`. HTTP 403: **0**. Status 000: **0**. `meta/host-stop.json` records `api.github.com`, `raw.githubusercontent.com`, and `crates.io` as `false`.

Opened raw `*.body` files: **37** = 3 README + 34 implementing (`lau-solid-mechanics` 11, `lau-tensor-analysis` 11, `continued-fractions` 12). Note line 66 matches.

## 2. Three GitHub lookups, trees, blob counts `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/<name>`. All three saved repo bodies are HTTP 200. Dead HTTP 404: **0**. All three tree sidecars are HTTP 200. All three tree bodies have `truncated: false`.

| Name | GitHub | default branch | language | `pushed_at` | tree HTTP | tree SHA | blobs | crates.io |
|---|---|---|---|---|---|---|---:|---|
| `lau-solid-mechanics` | 200 | `master` | Rust | 2026-07-12T04:43:49Z | 200 | `aed9dc56c0a1e8c4c6b45798defe9ad692b46de6` | 18 | **404** |
| `lau-tensor-analysis` | 200 | `master` | Rust | 2026-12-28T09:18:47Z | 200 | `67f44b5383f4041efc609faacb1557228a1bf066` | 18 | **200** `0.1.0` |
| `continued-fractions` | 200 | `main` | Rust | 2026-12-31T05:00:47Z | 200 | `0abdd4736f4956694386bcf08d7bb97113916d93` | 20 | **200** `0.1.1` |

The note live table matches. GitHub descriptions on the saved repo bodies:

- `lau-solid-mechanics`: `Continuum mechanics library — stress, strain, deformation, beam mechanics, FEM basics, and yield criteria for solids`
- `lau-tensor-analysis`: `Tensor analysis on manifolds — tensors, metric tensors, Christoffel symbols, covariant derivatives, Riemann curvature, Ricci tensor, scalar curvature, and Lie derivatives for general relativity and continuum mechanics.`
- `continued-fractions`: `Exact continued fractions over i128: convergents, semiconvergents, best approximation with proven error bounds, Stern-Brocot walks, dyadic float forensics. no_std, zero deps, forbid(unsafe), MSRV 1.70.`

Note lines 50-52 quote the first description in full and the endings of the other two. Those endings match.

Unread tree blobs match the note Gaps lists:

- `lau-solid-mechanics`: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`
- `lau-tensor-analysis`: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`
- `continued-fractions`: `.github/workflows/ci.yml`, `.gitignore`, `CHANGELOG.md`, `Cargo.lock`, `LICENSE-APACHE`, `LICENSE-MIT`, `RESULTS.md`

Implementing-candidate counts on the saved trees: 11, 11, 12. Note line 66 “at most 12 implementing candidates” matches. `[measured]`

## 3. crates.io statuses `[verified-by-fetch]`

| Name | status first line | Saved body |
|---|---|---|
| `lau-solid-mechanics` | 404 | `{"errors":[{"detail":"crate \`lau-solid-mechanics\` does not exist"}]}` |
| `lau-tensor-analysis` | 200 | `max_version` `0.1.0`, repository `https://github.com/SuperInstance/lau-tensor-analysis` |
| `continued-fractions` | 200 | `max_version` `0.1.1`, repository `https://github.com/SuperInstance/continued-fractions` |

crates.io `continued-fractions` description: `Exact continued fractions for rationals: canonical expansion, convergents, semiconvergents, provably best rational approximation with exact error bounds, and Stern-Brocot paths. Zero dependencies, no_std, forbid(unsafe_code).` That string omits the GitHub phrase `dyadic float forensics`. Note line 130 and disagreement line 184 match.

HTTP 404 on `lau-solid-mechanics` is a crates.io miss. It is not HTTP 403.

## 4. Saved search bodies `[verified-by-fetch]`

Family-cache search sidecars, first line of each `*.status`:

| Query | Saved body | HTTP | `total_count` | `incomplete_results` | Hit names |
|---|---|---:|---:|---|---|
| `user:SuperInstance continuum` | `continuum-runtime-family/search/continuum.body` | 200 | 3 | false | `continuum-runtime`, `lau-solid-mechanics`, `lau-tensor-analysis` |
| `user:SuperInstance dyadic` | `continuum-runtime-family/search/dyadic.body` | 200 | 2 | false | `dyadic-exact`, `continued-fractions` |

Note `total_count` 3 and 2 and the hit names match. Search URLs: `https://api.github.com/search/repositories?q=user:SuperInstance%20continuum&per_page=100` and `https://api.github.com/search/repositories?q=user:SuperInstance%20dyadic&per_page=100`. Saved continuum-hit descriptions use continuum-mechanics vocabulary for `lau-solid-mechanics` and `lau-tensor-analysis`. Saved dyadic-hit description for `continued-fractions` includes `dyadic float forensics`.

This pass did not re-issue those searches. Provenance is the saved family-pass bodies. `[measured]`

## 5. Listing membership `[measured]`

`sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` is a list of **5600** dicts. Membership by the `name` field: `lau-solid-mechanics`, `lau-tensor-analysis`, and `continued-fractions` are present. Listing `pushed_at` and language match the live repo lookups: `2026-07-12T04:43:49Z` / Rust, `2026-12-28T09:18:47Z` / Rust, `2026-12-31T05:00:47Z` / Rust. Unique `name` values: **5598**, because `lau-agent-shell` and `repo-docs` each appear twice. The note’s “5600-name listing” matches list length.

## 6. Token scan `[measured]`

Independent case-insensitive scan of the 37 opened `raw/**/*.body` files for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`. Recompute from `meta/token-scan.json`.

| Token | Note line hits | Note files | Independent line hits | Independent files | `token-scan.json` |
|---|---:|---:|---:|---:|---|
| `navier` | 0 | 0 | 0 | 0 | 0 / 0 |
| `stokes` | 0 | 0 | 0 | 0 | 0 / 0 |
| `leray` | 0 | 0 | 0 | 0 | 0 / 0 |
| `incompressible` | 0 | 0 | 0 | 0 | 0 / 0 |
| `continuum` | 7 | 6 | 7 | 6 | 7 / 6 |
| `residual` | 0 | 0 | 0 | 0 | 0 / 0 |

The seven `continuum` file:line hits match the note table:

1. `lau-solid-mechanics/Cargo.toml:6`
2. `lau-solid-mechanics/README.md:3`
3. `lau-solid-mechanics/README.md:21`
4. `lau-solid-mechanics/src/lib.rs:3`
5. `lau-solid-mechanics/src/tensor.rs:1`
6. `lau-tensor-analysis/Cargo.toml:7`
7. `lau-tensor-analysis/src/lib.rs:3`

`continued-fractions` opened bodies: 0 hits on all six tokens. `lau-tensor-analysis/README.md`: 0 hits on all six tokens. Occurrence counts equal line-hit counts.

`#[test]` recount on opened `.rs` bodies: `lau-solid-mechanics` **61**, `lau-tensor-analysis` **63**, `continued-fractions` **21**. Note counts match. Tests were not run. Pass/fail stays `[unverified]`.

## 7. Sharp cites re-opened against saved bodies

### Cites that match

- `lau-solid-mechanics` README.md:3, :21, :29, :296 match the quoted continuum sentences, install line `lau-solid-mechanics = "0.1.0"`, and `61 tests across all modules:`. `[verified-by-fetch]`
- `Cargo.toml:2-6`: name `lau-solid-mechanics`, version `0.1.0`, description matches the GitHub continuum-mechanics sentence. Dependencies `nalgebra` 0.33 and `serde` sit on lines 10-11. `[verified-by-fetch]`
- `src/lib.rs:3`: `Continuum mechanics library implementing stress, strain, and deformation of solids.` Modules listed in the note are the `pub mod` lines 16-24. `[verified-by-fetch]`
- `src/tensor.rs:1`, `:11-13`, `:19-21`, `:40-48`, `:78-80` match. `[verified-by-fetch]`
- `src/constitutive.rs:45-51`, `:54-61`, `:64-80` match Hooke, compliance, and Voigt stiffness. `[verified-by-fetch]`
- `src/mohr.rs:25-33` `from_2d` matches. `[verified-by-fetch]`
- `src/beam.rs:64-73` and `:78-82` match. `[verified-by-fetch]`
- `src/fem.rs:25-28` is `BarElement1D::stiffness` `k = EA/L`. `:84-100` global `K` assembly. `:134-151` `solve` reduces fixed DOFs and solves by LU. `[verified-by-fetch]`
- **`src/fem.rs:172-182`** is `FemAssembler1D::check_equilibrium`. Landed lines:

```172:182:sources/converge-20261230/continuum-search-hits/raw/lau-solid-mechanics/src__fem.rs.body
    /// Verify equilibrium: K * u = F (external force check).
    pub fn check_equilibrium(
        &self,
        displacements: &[f64],
        forces: &[f64],
    ) -> f64 {
        let k = self.assemble_global_stiffness();
        let u = nalgebra::DVector::from_vec(displacements.to_vec());
        let f = nalgebra::DVector::from_vec(forces.to_vec());
        (k * u - f).norm()
    }
```

The note’s `‖Ku − F‖` reading matches. The method uses the unreduced global `K` and the supplied `forces`. `[verified-by-fetch]`

- `src/yield_criteria.rs:20-31` von Mises equivalent stress, yield flag, safety factor. Line 41 is `#[derive(Debug, Clone, Serialize, Deserialize)]` immediately above `pub struct Tresca` on line 42. `[verified-by-fetch]`
- `src/plane.rs:23-30` and `src/energy.rs:11-14` match. `[verified-by-fetch]`
- `src/agent_analysis.rs:1-4`, `:21-25`, `:71-85`, `:97-107`, `:110-122` match. `analyze_component` reads `component.name` and the scalar `load`. Opened methods do not read `stiffness`, `capacity`, or `throughput`. Tests write those three fields. `[measured]`
- `lau-tensor-analysis` README.md:3 and :21 match. README body has none of the six scan tokens. `[verified-by-fetch]`
- `Cargo.toml:3` version `0.1.0`. `Cargo.toml:7` description ends `for general relativity and continuum mechanics.` `[verified-by-fetch]`
- **`src/lib.rs:3`**: `//! Tensor analysis on manifolds — the language of general relativity and continuum mechanics.` `[verified-by-fetch]`
- `src/christoffel.rs:21-34` builds first-kind symbols from caller-supplied `dg`. `src/metric.rs:32-36` contains `try_inverse().expect("Metric must be invertible")` on line 34. `[verified-by-fetch]`
- `src/covariant.rs:12-27` and `:42-60` match. Line 26 is `val += gamma.get(i, j, k) * dt.get1(j); // Note: dt.get1(j) isn't right for partial derivatives`. Lines 28-29 continue that comment. Sibling `:42-60` uses `v.get1(j)`. Seam cite `src/covariant.rs:26-29` matches. `[verified-by-fetch]`
- Landed `sources/audit/lau-tensor-analysis.md:6` and `lau-tensor-analysis-r2.md:6` name HEAD `67f44b5383f4041efc609faacb1557228a1bf066`. Landed `lau-tensor-analysis.md:157`: `crates.io publication was not checked on this pass. [unverified]`. Landed notes record 63 `#[test]` and the missing finite-difference engine. `[measured]`
- `continued-fractions` README.md:3-6, :8-11, :115-116 match. Live crates.io is HTTP 200 `0.1.1`. `[verified-by-fetch]`
- `src/lib.rs:55-56`: `#![no_std]`, `#![forbid(unsafe_code)]`. `[verified-by-fetch]`
- `src/dyadic.rs:1-5` and `:53-89` match bit unpack, non-finite reject, and `OutOfRange`. `[verified-by-fetch]`
- `src/rational.rs:1-10` and `src/cf.rs:1-17` match. `[verified-by-fetch]`
- Opened `lau-tensor-analysis` `.rs` bodies include Riemann, Ricci, and Lie module headers. No opened body in this cache contains `navier`, `stokes`, `leray`, `incompressible`, or `residual`. `[verified-by-fetch]`

### Cite misses and landed lines

- Note line 130 cites `continued-fractions` `Cargo.toml:5` version `0.1.1`. Landed line 5: `name = "continued-fractions"`. Landed line 6: `version = "0.1.1"`. Lines 1-3 of that body are blank.
- Note line 128 cites `continued-fractions` README.md:41-46 for rational reconstruction of a stored `f64`. Landed line 41 is blank. Landed lines 42-46 hold the reconstruction bullet, including `0.1f64` as `3602879701896397 / 2^55`.
- Note line 132 cites `continued-fractions` `src/lib.rs:17-19` rational reconstruction from a float via `dyadic`. Landed line 17 is `//!`. Landed line 18: `* **Rational reconstruction.** Given a floating point value, recover the`. Landed line 19: `small rational that produced it (see `dyadic`).`
- Note line 136 cites `src/approx.rs:8-18` first-kind `best_approximation` scan. Landed line 8 is `//!`. Landed lines 9-16 describe the scan. Landed line 18: `The scan costs `O(max_den)` iterations of checked integer arithmetic and`.
- Note line 136 cites `src/approx.rs:21-32` second-kind `best_convergent` and the bound. Landed line 21 is `//!`. Landed lines 22-32 hold the second-kind heading, `best_convergent`, and `|x - p_k/q_k| < 1/(q_k * max_den)`.
- Note line 78 cites `src/tensor.rs:51-58` “von Mises from the Frobenius norm of the deviator.” Landed lines 51-58 compute von Mises from the component sum of the deviator matrix. The word `Frobenius` is absent from every opened `lau-solid-mechanics` body.

## 8. Fetch window and Date header `[measured]`

- `meta/fetch-start.txt`: `2026-12-31T06:51:14Z`
- `fetch-end.txt` and `meta/fetch-end.txt`: `2026-12-31T06:52:35Z`
- First GitHub `Date` header: `repos/lau-solid-mechanics.headers` `Thu, 31 Dec 2026 06:51:42 GMT`
- First fetch-log row: `2026-12-31T06:51:42Z` `GET https://api.github.com/repos/SuperInstance/lau-solid-mechanics` status 200
- Last fetch-log row: `2026-12-31T06:52:34Z`
- `meta/summary.json` `started` `2026-12-31T06:51:38Z`, `finished` `2026-12-31T06:52:35Z`

Note line 3 fetch window `2026-12-31T06:51:14Z`–`06:52:35Z` and first Date match those sidecars. Note line 5 `fetch-end.txt` matches.

Saved response headers do not record the request User-Agent or the `gh api` client. Those two method sentences stay `[unverified]` on this cache. The claim that the cache directory was absent at fetch start is also `[unverified]` now that the directory is present.

## 9. Family-pass and estate provenance

`CONTINUUM-RUNTIME-FAMILY-AUDIT.md` lines 47-49 record three searches: `continuum` `total_count` 3, `dyadic` `total_count` 2, `opencl` `total_count` 4. Line 51 and line 189 say that pass did not open `lau-solid-mechanics` or `lau-tensor-analysis`. Note line 25: “`CONTINUUM-RUNTIME-FAMILY-AUDIT.md` recorded two searches and did not open the extra hits.” The unopened-hits half matches. The search-count half names two; the family note table has three queries.

Note line 126: “Landed estate audit named HEAD `e23291e9851e6b89de1517ee584eca0f35063e52` and push `2026-12-30T16:42:20Z`.” Those two values are on `sources/audit/continued-fractions.md:6-7`. Live `ESTATE-AUDIT.md` at this check does not contain that hex. Live line 52 is `| `continued-fractions` | 0.1.1 | 0.1.1 | CFL / float audit |`. `ESTATE-AUDIT-pre-converge.md` also lacks that hex. Live tree SHA on this cache is `0abdd4736f4956694386bcf08d7bb97113916d93`. Live `pushed_at` `2026-12-31T05:00:47Z` is later than `2026-12-30T16:42:20Z`.

## 10. Verdict sentence `[verified-by-fetch]`

Note lines 8-9: “No opened body certifies a continuum operator. No opened body certifies a continuum Navier–Stokes residual.”

Independent re-open of the 37 saved raw bodies supports that sentence for this opened set. `navier` / `stokes` / `leray` / `incompressible` / `residual` hits are 0. `continuum` hits are description and module-doc wording. `FemAssembler1D::check_equilibrium` returns the f64 norm `(k * u - f).norm()` for a 1D bar. `lau-tensor-analysis` opened maps take caller-supplied derivatives. `continued-fractions` reconstructs the dyadic rational behind a stored `f64`. `[inferred]` only for unread blobs listed in Gaps.

## Disagreements left unsmoothed

- Status total 46 = 45×200 + 1×404 matches. The 404 file is `crates/lau-solid-mechanics.status`. HTTP 403: 0. Status 000: 0.
- Three GitHub lookups 200, dead 0, trees `truncated: false`, blob counts 18/18/20, tree SHAs, branches, languages, and `pushed_at` match.
- crates.io 404 / 200 `0.1.0` / 200 `0.1.1` and the three repository/error bodies match.
- Search `total_count` 3 and 2 and hit names match the saved family-pass bodies.
- Token line hits and file counts match. `continuum` 7-in-6 matches.
- `src/fem.rs:172-182` and `lau-tensor-analysis` `src/lib.rs:3` match.
- `continued-fractions` `Cargo.toml:5` is `name = "continued-fractions"`. Version `0.1.1` is landed line 6.
- `continued-fractions` README.md:41 is blank. Reconstruction text is lines 42-46.
- `continued-fractions` `src/lib.rs:17` is `//!`. Reconstruction text is lines 18-19.
- `src/approx.rs:8` and `:21` are `//!`. First-kind text is lines 9-18. Second-kind text is lines 22-32.
- `src/tensor.rs:51-58` print the von Mises component formula. The cited lines do not say Frobenius.
- Note line 25 says the family audit recorded two searches. `CONTINUUM-RUNTIME-FAMILY-AUDIT.md` lines 47-49 record three searches.
- Note line 126 attributes HEAD `e23291e9851e6b89de1517ee584eca0f35063e52` and push `2026-12-30T16:42:20Z` to the landed estate audit. Those values are on `sources/audit/continued-fractions.md:6-7`. Live `ESTATE-AUDIT.md` and `ESTATE-AUDIT-pre-converge.md` do not print that hex.
- Note disagreements about README install `0.1.0` versus crates.io 404, unread `AgentComponent` fields, `lau-tensor-analysis` README missing the continuum token, README finite-difference claim, `continued-fractions` README HTTP 404 versus live HTTP 200, and GitHub versus crates.io description remain as the note left them. This check re-opened those lines and they still disagree with each other.
- Verdict sentence matches the opened bodies.
- Request User-Agent, `gh api` client, and cache-absent-at-fetch-start stay `[unverified]` on the saved sidecars.

## Commit-safe

**no**

The note’s HTTP recount, three repo lookups, tree SHAs and blob counts, crates.io statuses, search `total_count` 3 and 2 with hit names, NS-token zeros, `continuum` 7-in-6, `src/fem.rs:172-182`, `lau-tensor-analysis` `src/lib.rs:3`, fetch window, and the no-certificate verdict match the saved bodies. Commit-safe stays **no** because sharp cites and provenance sentences do not all match: `continued-fractions` `Cargo.toml:5` is the crate name, not version `0.1.1`; README.md:41, `src/lib.rs:17`, and `src/approx.rs:8` / `:21` are blank or `//!` at the cited starts; `src/tensor.rs:51-58` do not say Frobenius; note line 25 says two family searches where the family note records three; and the HEAD hex named as landed estate audit is on `sources/audit/continued-fractions.md`, not on live `ESTATE-AUDIT.md`. The original note was not edited. Tests were not re-run. Not a Clay verdict.
