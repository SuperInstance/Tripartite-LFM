# CONTINUUM-SEARCH-HITS-AUDIT — lau-solid-mechanics, lau-tensor-analysis, continued-fractions

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T06:51:14Z`–`06:52:35Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:51:42 GMT`. Cache: `sources/converge-20261230/continuum-search-hits/`. Method: `GET https://api.github.com/repos/SuperInstance/<name>`, recursive tree, `raw.githubusercontent.com` README and implementing bodies, crates.io `/api/v1/crates/<name>`. GitHub calls used `gh api`. User-Agent `grok-desk-research/1.0`. Status, headers, body, err, and url saved for every request. No clone. No git. No `cargo test`. No GPU compile. Claim-binder design files were not read. Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

`CONTINUUM-SEARCH-HITS-AUDIT.md` was absent at write time. Cache `continuum-search-hits/` was absent at fetch start, so this pass fetched live. `fetch-end.txt` is `2026-12-31T06:52:35Z`.

## Verdict `[verified-by-fetch]`

No opened body certifies a continuum operator. No opened body certifies a continuum Navier–Stokes residual.

`lau-solid-mechanics` README and crate text describe continuum mechanics. The opened `.rs` bodies compute f64 solid-mechanics maps: Cauchy stress algebra, isotropic Hooke maps, Mohr geometry, Euler–Bernoulli closed forms, and a 1D bar `Ku = F` solve. `FemAssembler1D::check_equilibrium` returns the f64 norm `‖Ku − F‖` (`src/fem.rs:172-182`). That scalar is a 1D bar residual. A continuum-mechanics description stays a description until a body computes the operator; these bodies compute solid-mechanics maps and still emit no enclosure, interval, or NS residual certificate.

`lau-tensor-analysis` opened bodies compute pointwise f64 Christoffel, covariant-derivative, Riemann, Ricci, and Lie maps from caller-supplied derivatives. `src/lib.rs:3` names continuum mechanics. No opened body assembles a fluid residual.

`continued-fractions` opened bodies compute exact `i128` continued fractions, best rational approximation, Stern–Brocot walks, and exact dyadic reconstruction of a stored `f64`. Dyadic float forensics reconstructs bits. That reconstruction is a rational of the stored double.

| Name | Continuum operator certificate | Continuum NS residual certificate |
|---|---|---|
| `lau-solid-mechanics` | no | no |
| `lau-tensor-analysis` | no | no |
| `continued-fractions` | no | no |

## Why these three names `[measured]`

`CONTINUUM-RUNTIME-FAMILY-AUDIT.md` recorded two searches and did not open the extra hits. Saved search bodies, HTTP 200:

| Query | Saved body | `total_count` | Hit names |
|---|---|---:|---|
| `user:SuperInstance continuum` | `continuum-runtime-family/search/continuum.body` | 3 | `continuum-runtime`, `lau-solid-mechanics`, `lau-tensor-analysis` |
| `user:SuperInstance dyadic` | `continuum-runtime-family/search/dyadic.body` | 2 | `dyadic-exact`, `continued-fractions` |

This pass opened the two continuum hits the family pass left closed, plus `continued-fractions`, the dyadic hit beside `dyadic-exact`. `continuum-runtime` and `dyadic-exact` stay in their earlier caches. This pass did not re-run those searches.

Saved 5600-name listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` contains all three names. Listing `pushed_at` and language match the live repo lookups below `[measured]`.

## Live / dead HTTP `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/<name>`. All three returned HTTP 200. Dead HTTP 404: **0**. HTTP 403: **0**. Status 000: **0**. Hosts stayed open.

| Name | GitHub | default branch | language | `pushed_at` | tree HTTP | tree SHA | blobs | crates.io |
|---|---|---|---|---|---|---|---:|---|
| `lau-solid-mechanics` | 200 | `master` | Rust | 2026-07-12T04:43:49Z | 200 | `aed9dc56c0a1e8c4c6b45798defe9ad692b46de6` | 18 | **404** |
| `lau-tensor-analysis` | 200 | `master` | Rust | 2026-12-28T09:18:47Z | 200 | `67f44b5383f4041efc609faacb1557228a1bf066` | 18 | **200** `0.1.0` |
| `continued-fractions` | 200 | `main` | Rust | 2026-12-31T05:00:47Z | 200 | `0abdd4736f4956694386bcf08d7bb97113916d93` | 20 | **200** `0.1.1` |

All three recursive trees returned `truncated: false`. crates.io `lau-solid-mechanics` HTTP 404 body is `{"errors":[{"detail":"crate \`lau-solid-mechanics\` does not exist"}]}`. crates.io `lau-tensor-analysis` repository field is `https://github.com/SuperInstance/lau-tensor-analysis`. crates.io `continued-fractions` repository field is `https://github.com/SuperInstance/continued-fractions`.

GitHub descriptions, as returned `[verified-by-fetch]`:

- `lau-solid-mechanics`: “Continuum mechanics library — stress, strain, deformation, beam mechanics, FEM basics, and yield criteria for solids”
- `lau-tensor-analysis`: “…for general relativity and continuum mechanics.”
- `continued-fractions`: “…Stern-Brocot walks, dyadic float forensics. no_std, zero deps, forbid(unsafe), MSRV 1.70.”

## HTTP counts `[measured]`

Recount of every `*.status` sidecar under this cache. First line of each status file is the code. Saved: `meta/http-counts.json`.

| Surface | Files | 200 | 404 | 403 | 000 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `repos/*.status` | 3 | 3 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 3 | 3 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 37 | 37 | 0 | 0 | 0 | 0 |
| `crates/*.status` | 3 | 2 | 1 | 0 | 0 | 0 |
| **Total** | **46** | **45** | **1** | **0** | **0** | **0** |

Opened raw bodies: **37** (3 README + 34 implementing). Every tree had at most 12 implementing candidates, so the 12-body cap did not drop an implementing path. Unread paths are non-implementing blobs listed under Gaps.

## What each fetched body actually computes `[verified-by-fetch]`

### `lau-solid-mechanics`

README.md:3: “**Continuum mechanics in Rust** — stress and strain tensors, constitutive relations, Mohr's circle, beam mechanics, 1D finite elements, yield criteria, plane stress/strain, energy methods, and agent structural analysis.” README.md:21: “Continuum mechanics provides a mathematical framework for describing how materials deform and fail under load.” README.md:29: install line `lau-solid-mechanics = "0.1.0"`. README.md:296: “61 tests across all modules.”

`Cargo.toml:2-6`: name `lau-solid-mechanics`, version `0.1.0`, description matches the GitHub continuum-mechanics sentence. Dependencies: `nalgebra` 0.33, `serde`.

`src/lib.rs:3`: “Continuum mechanics library implementing stress, strain, and deformation of solids.” Modules: tensor, constitutive, mohr, beam, fem, yield_criteria, plane, energy, agent_analysis.

`src/tensor.rs:1`: “Stress and strain tensors for continuum mechanics.” `:11-13` `StressTensor` stores a `nalgebra` `Matrix3<f64>`. `:19-21` construction symmetrizes by averaging. `:40-48` hydrostatic `trace/3` and deviatoric `σ − σ_m I`. `:51-58` von Mises from the Frobenius norm of the deviator. `:78-80` principal stresses from `symmetric_eigen`.

`src/constitutive.rs:45-51` `stress_from_strain`: `σ = λ tr(ε) I + 2μ ε`. `:54-61` `strain_from_stress` is the isotropic compliance map. `:64-80` 6×6 Voigt stiffness from `E` and `ν`.

`src/mohr.rs:25-33` `from_2d`: center `(σ_xx+σ_yy)/2`, radius, principal stresses, `θ_p = ½ atan2(2τ_xy, σ_xx−σ_yy)`.

`src/beam.rs:64-73` simply-supported point-load deflection closed form. `:78-82` `δ_max = PL³/(48EI)`.

`src/fem.rs:25-28` bar stiffness `k = EA/L`. `:84-100` global `K` assembly. `:134-151` `solve` reduces fixed DOFs and solves `K_red u = f` by LU. `:172-182` `check_equilibrium` returns `‖Ku − F‖`.

`src/yield_criteria.rs:20-31` von Mises equivalent stress, yield flag, safety factor `σ_y / σ_vm`. Tresca starts at `:41`.

`src/plane.rs:23-30` plane-stress 2D strain from stress. `src/energy.rs:11-14` density `u = ½ σ:ε`.

`src/agent_analysis.rs:1-4`: maps agent architecture to structural analogies. `:71-85` `analyze_component` builds uniaxial stress from `load`, then strain, safety factor, yield flag, and energy from the analysis-level `HookeIsotropic` and `VonMises`. `:97-107` `analyze_as_beam` returns two cantilever deflections. `:110-122` `analyze_pipeline` solves a uniform 1D bar and returns element stresses. `AgentComponent.stiffness`, `.capacity`, and `.throughput` are stored (`:21-25`) and written in tests; the opened analysis methods do not read those three fields `[measured]`.

Opened `.rs` bodies contain **61** `#[test]` attributes, matching README.md:296. This pass did not run them. `[measured]` count; pass/fail `[unverified]`.

The continuum sentences in README, `Cargo.toml`, `src/lib.rs`, and `src/tensor.rs` describe the crate. The `.rs` bodies compute the solid-mechanics maps named above.

### `lau-tensor-analysis`

This name was already in the thin six-repo certificate walk. Landed notes: `sources/audit/lau-tensor-analysis.md` and `sources/audit/lau-tensor-analysis-r2.md`. This pass did not restart that walk, did not re-open CI job logs, and did not re-grade honesty.

What this pass newly opened `[verified-by-fetch]`:

- Live `GET repos/SuperInstance/lau-tensor-analysis` HTTP 200 into this cache.
- Live recursive tree HTTP 200, `truncated: false`, tree SHA `67f44b5383f4041efc609faacb1557228a1bf066`, 18 blobs. Landed notes already named that hex as HEAD.
- crates.io `/api/v1/crates/lau-tensor-analysis` HTTP 200, `max_version` `0.1.0`. Landed `lau-tensor-analysis.md:157` left crates.io publication `[unverified]`.
- Live raw README plus 11 implementing bodies into `continuum-search-hits/raw/lau-tensor-analysis/`.
- Case-insensitive NS-token scan of those 12 opened bodies.

README.md:3: “**Tensor analysis on manifolds in pure Rust**”. The opened README body contains none of the six scan tokens. README.md:21: “All computations are exact for known metrics and numerical (finite difference) for arbitrary ones.” Landed notes already recorded that no fetched `.rs` file finite-differences a metric.

`Cargo.toml:3` version `0.1.0`. `Cargo.toml:7` description ends “for general relativity and continuum mechanics.”

`src/lib.rs:3`: “Tensor analysis on manifolds — the language of general relativity and continuum mechanics.”

`src/christoffel.rs:21-34` builds first-kind Christoffel symbols from a caller-supplied `dg`. `src/metric.rs:32-36` inverts the metric with `try_inverse().expect("Metric must be invertible")`.

`src/covariant.rs:12-27` `covariant_derivative_vector` adds `gamma.get(i,j,k) * dt.get1(j)` and comments `dt.get1(j) isn't right for partial derivatives`. `:42-60` sibling `covariant_derivative` uses `v.get1(j)`. Landed notes already recorded that mismatch. This pass re-read those lines on the live raw body.

Opened bodies contain **63** `#[test]` attributes, matching the landed notes. This pass did not run them.

The continuum wording sits in GitHub description, `Cargo.toml:7`, and `src/lib.rs:3`. The opened `.rs` bodies compute tensor-calculus maps. Those maps are continuum-geometry arithmetic in f64. They are not an NS residual certificate.

### `continued-fractions`

Recorded as the `user:SuperInstance dyadic` hit beside `dyadic-exact`. Earlier grok2 notes already audited this crate (`sources/audit/continued-fractions.md`, enclosure notes). Live `pushed_at` is `2026-12-31T05:00:47Z`. Landed estate audit named HEAD `e23291e9851e6b89de1517ee584eca0f35063e52` and push `2026-12-30T16:42:20Z`. This pass opened the live tree SHA `0abdd4736f4956694386bcf08d7bb97113916d93`.

README.md:3-6: exact continued-fraction arithmetic, `no_std`, `forbid(unsafe_code)`. README.md:8-11: core arithmetic uses no floating point; `dyadic::f64_to_rational` and `Rational::to_f64` convert at the boundary. README.md:41-46: rational reconstruction of a stored `f64` as the exact dyadic it is. README.md:115-116: “The crates.io name `continued-fractions` was free (HTTP 404) when this crate was built.” Live crates.io this pass is HTTP 200, version `0.1.1`.

`Cargo.toml:5` version `0.1.1`. crates.io description omits the GitHub phrase “dyadic float forensics.”

`src/lib.rs:55-56`: `#![no_std]`, `#![forbid(unsafe_code)]`. `:17-19` rational reconstruction from a float via `dyadic`.

`src/dyadic.rs:1-5`: recover the exact dyadic `m * 2^e` behind an `f64`. `:53-89` `f64_to_rational` unpacks bits, rejects non-finite values, and returns `OutOfRange` outside the documented magnitude window.

`src/approx.rs:8-18` first-kind `best_approximation` scan. `:21-32` second-kind `best_convergent` and the bound `|x − p/q| < 1/(q max_den)`.

`src/rational.rs:1-10`: canonical `i128` rationals; “No floating point is used anywhere in this module.” `src/cf.rs:1-17`: canonical continued-fraction expansion.

Opened bodies contain **21** `#[test]` attributes. `RESULTS.md` was not opened this pass. This pass did not run tests.

## NS-token scan `[measured]`

Case-insensitive scan of the 37 opened raw bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`. Saved: `meta/token-scan.json`.

| Token | Line hits | Files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 7 | 6 |
| `residual` | 0 | 0 |

file:line hits:

| file:line | Token | Line |
|---|---|---|
| `lau-solid-mechanics/Cargo.toml:6` | continuum | description = “Continuum mechanics library — stress, strain, deformation…” |
| `lau-solid-mechanics/README.md:3` | continuum | “**Continuum mechanics in Rust** — stress and strain tensors…” |
| `lau-solid-mechanics/README.md:21` | continuum | “Continuum mechanics provides a mathematical framework…” |
| `lau-solid-mechanics/src/lib.rs:3` | continuum | “Continuum mechanics library implementing stress, strain, and deformation of solids.” |
| `lau-solid-mechanics/src/tensor.rs:1` | continuum | “Stress and strain tensors for continuum mechanics.” |
| `lau-tensor-analysis/Cargo.toml:7` | continuum | “…general relativity and continuum mechanics.” |
| `lau-tensor-analysis/src/lib.rs:3` | continuum | “…the language of general relativity and continuum mechanics.” |

`continued-fractions` opened bodies: 0 hits on all six tokens. `lau-tensor-analysis/README.md`: 0 hits on all six tokens.

## Continuum operator / NS residual certificate `[verified-by-fetch]`

A continuum-mechanics description is a description until a body computes the operator. After opening the bodies:

- `lau-solid-mechanics` computes Hooke maps, beam closed forms, and 1D bar `Ku = F`. `check_equilibrium` returns an f64 1D residual norm. No opened body certifies that residual, and no opened body writes a Navier–Stokes residual.
- `lau-tensor-analysis` computes Christoffel and covariant-derivative maps from caller-supplied derivatives. No opened body certifies those maps, and no opened body writes a Navier–Stokes residual.
- `continued-fractions` computes exact rational and dyadic reconstruction. No opened body computes a continuum operator or an NS residual.

## Disagreements left unsmoothed

- `lau-solid-mechanics` README.md:29 install line names version `0.1.0`. crates.io lookup is HTTP 404.
- `lau-solid-mechanics` `src/agent_analysis.rs:21-25` stores per-component `stiffness`, `capacity`, and `throughput`. `:71-85` `analyze_component` uses the analysis-level material and yield stress plus the scalar `load`. The three component fields are unread by the opened methods.
- `lau-tensor-analysis` GitHub description and `Cargo.toml:7` say “continuum mechanics.” The opened README.md body does not contain that token.
- `lau-tensor-analysis` README.md:21 claims finite-difference numerics. Landed notes already recorded the missing finite-difference engine; this pass re-opened the same claim on the live README.
- `continued-fractions` README.md:115-116 still records crates.io HTTP 404 at build time. Live crates.io is HTTP 200 `0.1.1`.
- GitHub description of `continued-fractions` includes “dyadic float forensics.” crates.io description stops at Stern–Brocot paths.
- Live `continued-fractions` `pushed_at` `2026-12-31T05:00:47Z` is later than the landed estate-audit push `2026-12-30T16:42:20Z`.
- Family-pass search descriptions used continuum-mechanics vocabulary for the two continuum hits. Opened bodies confirm solid-mechanics and tensor-calculus code. Vocabulary in a description is search evidence.

## Gaps

- Unread `lau-solid-mechanics` paths: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`. `[unverified]` for those files.
- Unread `lau-tensor-analysis` paths: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`. CI logs stay in the earlier walk cache; this pass did not reopen them.
- Unread `continued-fractions` paths: `.github/workflows/ci.yml`, `.gitignore`, `CHANGELOG.md`, `Cargo.lock`, `LICENSE-APACHE`, `LICENSE-MIT`, `RESULTS.md`. README validation counts that cite `RESULTS.md` stay `[unverified]` on this pass.
- Tests, `cargo test`, and clippy were not run.
- crates.io tarball README was not fetched. GitHub HEAD README was used.
- `dyadic-exact` was not re-opened here.
- Search queries were not re-issued; hit provenance is the saved family-pass search bodies.

## Seams

1. A continuum-mechanics receipt that cites `lau-solid-mechanics` can quote `src/constitutive.rs:45-51` and `src/fem.rs:134-151`. The receipt has to say those bodies compute f64 solid-mechanics maps, and that `src/fem.rs:172-182` returns `‖Ku − F‖` for a 1D bar.
2. `lau-tensor-analysis` crates.io is now HTTP 200 `0.1.0` on this cache. The landed estate note’s crates.io `[unverified]` cell can be updated from `crates/lau-tensor-analysis.body`. The covariant-derivative comment at `src/covariant.rs:26-29` still has to travel with any tensor receipt.
