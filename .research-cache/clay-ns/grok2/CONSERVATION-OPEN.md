# CONSERVATION-OPEN — four previously open conservation repos

Access date: 2026-12-31. Lane: grok2. Fetch window: 2026-12-31T04:33:08Z–04:36:49Z. Live SHA recheck: 2026-12-31T04:49:31Z–04:49:39Z. Method: `gh api repos/SuperInstance/<name>` and contents API; crates.io with User-Agent `grok-desk-research/1.0`. No clone. No git. `cargo test` was not re-run. Cache: `sources/conservation-open-20261231/`. In-flight `sources/converge-20261230/conservation-missing/` was read only. One-lens file evidence, not a Clay verdict.

`CONSERVATION-AUDIT.md` had left `conservation-spectral-v2`, `lau-conservation-spectral`, and `conservation-sheaf-flow-rs` unread. `ESTATE-AUDIT.md` later folded a short missing-name note. This file closes the four names with README-vs-code, panic inventory, test inventory, honesty grade, and the NS/Leray/certificate question.

Per-repo notes: `sources/conservation-open-20261231/conservation-spectral-topology-rs.md`, `conservation-spectral-v2.md`, `lau-conservation-spectral.md`, `conservation-sheaf-flow-rs.md`.

## Verdict `[verified-by-fetch]`

None of the four implements 3D incompressible Navier–Stokes. None implements a Leray projector. None implements a continuum regularity certificate. None is an NS residual certificate.

The fetched bodies are f64 graph Laplacians, spectral-graph ratios, tile/call-graph diagnostics, graph heat steps, and a finite sheaf heat flow. The only implementing use of `residual` in these four trees is `conservation-spectral-topology-rs` `src/ecosystem.rs:64-65`, where `residual = L f` on a graph Laplacian.

A source grep of the fetched `.rs`, `.py`, and README files for `Navier`, `Stokes`, `incompressible`, `Leray`, `regularity`, and `continuum` returned no hits.

## Live identity `[verified-by-fetch]`

Repo JSON at 04:33Z returned HTTP 200 for all four. Trees truncated false. Commit SHAs at 04:49Z matched the 04:33Z HEADs. Repo metadata lookups at 04:49Z returned HTTP 403 rate limit; those 403s are not 404s.

| repo | HEAD | branch | pushed (UTC) | Cargo | crates.io |
|---|---|---|---|---|---|
| conservation-spectral-topology-rs | `99081a2d361bbcc2dca9e04ef5048948c504fdc0` | master | 2026-06-13T21:12:04Z | package `conservation-spectral-topology` 0.1.0 | `-rs` 404; sibling `conservation-spectral-topology` 0.1.0 points at the other repo |
| conservation-spectral-v2 | `ef86131a22bd718c200b3e0c82a09a4d84f2f991` | main | 2026-07-12T03:53:15Z | 0.2.0 | 0.2.0, this repo |
| lau-conservation-spectral | `054931b9974a3b2620ff419a0cb2ef82490f62e3` | master | 2026-12-28T20:58:10Z | 0.1.0 | 0.1.0, this repo |
| conservation-sheaf-flow-rs | `8c3acf35d7e5e924e89633582b3f30d14a6bbad9` | master | 2026-12-27T11:07:09Z | package `conservation-sheaf-flow` 0.2.3 | `-rs` 404; `conservation-sheaf-flow` 0.2.3 points at this repo |

GitHub descriptions: topology-rs names mod-2 homology; sheaf-flow-rs names sheaf-theoretic conservation laws. topology-rs license SPDX is `NOASSERTION`; the other three are MIT.

## 404 record

| path | topology-rs | v2 | lau | sheaf |
|---|---|---|---|---|
| `pyproject.toml` | 404 | 404 | 404 | 404 |
| `RESULTS.md` | 404 | 404 | 404 | 404 |
| crates.io repo-name crate | 404 | 200 | 200 | 404 |

Repo-name GitHub 404 record: empty. Every listed README, `Cargo.toml`, `.rs`, and `.py` contents fetch returned HTTP 200.

## Compact grades

| repo | honesty | tests counted | NS / Leray / continuum cert | NS residual cert |
|---|---|---:|---|---|
| conservation-spectral-topology-rs | C | 120 `#[test]` | no / no / no | no |
| conservation-spectral-v2 | C | 0 | no / no / no | no |
| lau-conservation-spectral | B | 98 `#[test]` | no / no / no | no |
| conservation-sheaf-flow-rs | B | 63 `#[test]` | no / no / no | no |

---

## conservation-spectral-topology-rs

Note: `sources/conservation-open-20261231/conservation-spectral-topology-rs.md`.

Fetched and read `[verified-by-fetch]`: `Cargo.toml`, `README.md`, six `src/*.rs`, two examples, three experiment `.py`, `tools/parallel_callgraph.py`.

### (a) README claim vs code `[verified-by-fetch]`

README sells Laplacian spectra, Cheeger sweep-cut, SVD, compiler passes, and ecosystem health. Those APIs exist. GitHub description names mod-2 homology; fetched README/src/py have no homology or Betti body. README Cheeger uses \(|\partial S|\); `src/lib.rs:77` does `cut += 1.0`. `verify_cheeger_inequality` checks only the lower bound (`src/lib.rs:139-160`). C3 test comment says `λ₂=1.5` (`src/lib.rs:247`) while C3 eigenvalues are asserted `0,3,3` (`src/lib.rs:230-233`). README:132 claims SVD reconstruction-error checks; `test_svd_identity` asserts `rank==2` and `variance_explained>0` (`src/compiler.rs:396-404`). `src/cycles.rs:1-6` says spectral eigenvalues are not the real invariant. `verify_ecosystem` uses `eigenvalues[1]` (`src/ecosystem.rs:60`) and defines spectral gap as `λ_max-λ₂` (`src/ecosystem.rs:67-68`).

### (b) Inventory `[verified-by-fetch]`

No `sorry` / `TODO` / `unimplemented!` / `panic!`. Panic-capable library sites: `src/lib.rs:30,51,59,148` `unwrap` on sorts; `src/conservation.rs:50` and `:130` `assert_eq!`; `src/ecosystem.rs:60` indexes `eigenvalues[1]`.

### (c) Tests `[verified-by-fetch]`

120 `#[test]`: lib 47, compiler 20, conservation 15, cycles 12, ecosystem 8, holographic 18. They assert canonical eigenvalues, trace identities, selected Cheeger values, Cheeger-inequality booleans, Hotelling deflation, compiler counts, synthetic scaling-law fits, cycle metrics, a 6-agent leakage check, and synthetic holographic coverage. Python scripts print and save JSON. Tests were not re-run.

### (d) Honesty **C**

Homology claim absent. Cheeger/README mismatches. Internal contradiction with `cycles.rs`. Several tests only check that a boolean verifier returned true.

### (e) NS question

Not 3D incompressible NS. Not a Leray projector. Not a continuum regularity certificate. Not an NS residual certificate. `residual = L f` at `src/ecosystem.rs:64-65` is a finite-graph kernel check.

---

## conservation-spectral-v2

Note: `sources/conservation-open-20261231/conservation-spectral-v2.md`.

Fetched and read `[verified-by-fetch]`: `Cargo.toml`, `README.md`, eight `src/*.rs`, `benches/spectral_bench.rs`.

### (a) README claim vs code `[verified-by-fetch]`

README claims 10× speedup, SIMD, and an Ada proptest suite. The tree has zero `#[test]` functions. `proptest` is a unused-looking dev-dep (`Cargo.toml:18`). `src/conservation.rs:3` points property tests at `benches/`; the bench file times kernels and asserts nothing. Cheeger is stored as `λ₂/2` (`src/conservation.rs:116-118`). Spectral gap is `λ₃-λ₂` (`src/eigen.rs:63-69`). Lanczos recovers eigenvectors from an identity placeholder (`src/eigen.rs:419-428`). `quick_analyze` always uses Lanczos (`src/conservation.rs:251`).

### (b) Inventory `[verified-by-fetch]`

- `src/laplacian.rs:194` `panic!("shifted matrix not built — call build_shifted() first")`
- `src/eigen.rs:131` `unreachable!()`
- `src/eigen.rs:141` and `:202` `expect("shifted matrix required")`
- `src/eigen.rs:419-428` placeholder eigenvectors; comment “for now”
- No `sorry` / `TODO` / `unimplemented!`

### (c) Tests `[verified-by-fetch]`

No unit tests. Five Criterion benches time Laplacian build, Lanczos, full pipeline, matvec variants, and batch analysis. No assertion of eigenvalue accuracy, Cheeger, or the 10× claim. Benches were not run.

### (d) Honesty **C**

No tests. Placeholder Lanczos eigenvectors. 10× and proptest claims unsupported by the fetched tree.

### (e) NS question

Not 3D incompressible NS. Not a Leray projector. Not a continuum regularity certificate. Not an NS residual certificate.

---

## lau-conservation-spectral

Note: `sources/conservation-open-20261231/lau-conservation-spectral.md`.

Fetched and read `[verified-by-fetch]`: `Cargo.toml`, `README.md`, nine `src/*.rs`.

### (a) README claim vs code `[verified-by-fetch]`

Graphs, three Laplacians, nalgebra eigen, fingerprints, T1–T5, heat step, and CRC messaging exist. README Kirchhoff \(K_f = n\sum 1/\lambda_i\) with P2 example \(K_f=1\) (`README.md:437-439`) disagrees with `src/eigen.rs:115-125`, which computes \(\sum 1/\lambda_i\); the test expects `0.5` (`src/eigen.rs:233-238`). T2 only checks CR in `[0,1]` (`src/conservation.rs:100-118`). T4 on non-complete graphs only checks nonzero multiplicity (`src/conservation.rs:171-183`). Decode returns the payload after CRC; spectral coefficients are unused (`src/agent.rs:125-130`). `SpectralWave::step` is the heat equation (`src/wave.rs:144-164`). Random-walk L is not symmetric (`src/laplacian.rs:76-93`) but decompose uses `symmetric_eigen` (`src/eigen.rs:49`). README:486 “bit-exact” conformance is an epsilon compare to hardcoded closed forms (`src/conformance.rs:19-107`).

### (b) Inventory `[verified-by-fetch]`

No `sorry` / `TODO` / `panic!` / `unimplemented!` in fetched `src/*.rs`.

### (c) Tests `[verified-by-fetch]`

98 `#[test]`: graph 11, laplacian 10, eigen 14, fingerprint 9, conservation 8, wave 8, agent 12, conformance 26. They assert closed-form eigenvalues, CR, Laplacian structure, fingerprint match/mismatch, T1–T5 booleans, heat-step energy drop, payload round-trip, and CRC tamper reject. Decode tests check payload bytes. Tests were not re-run. README proving-ground note claims 98 passed on 2026-12-28; that run was not repeated here.

### (d) Honesty **B**

APIs and the 98-test count match the source. Theorem names, Kirchhoff formula, bit-exact wording, and spectral decode overclaim what the code checks.

### (e) NS question

Not 3D incompressible NS. Not a Leray projector. Not a continuum regularity certificate. Not an NS residual certificate.

---

## conservation-sheaf-flow-rs

Note: `sources/conservation-open-20261231/conservation-sheaf-flow-rs.md`.

Fetched and read `[verified-by-fetch]`: `Cargo.toml`, `README.md`, `src/lib.rs`, `tests/checks.rs`, three examples.

### (a) README claim vs code `[verified-by-fetch]`

README states one restriction map per edge, weighted vector diffusion, forward Euler `dq/dt=-Lq`, and a trivial static-gap “theorem”. Code matches: `build_laplacian` `src/lib.rs:244-292`; `step` `src/lib.rs:361-384`; `track_spectral_gap` records a constant gap `src/lib.rs:654-674`; evolving tracker is EXPERIMENTAL `src/lib.rs:677-709`; `transport_plan` is vertex-order bookkeeping `src/lib.rs:549-587`. GitHub description still says sheaf-theoretic conservation laws. README:143 says “exact-arithmetic”; the code is f64. `Graph::path/cycle/complete` clamp `n` to `MAX_DIM` (`src/lib.rs:98-99`).

### (b) Inventory `[verified-by-fetch]`

No `sorry` / `TODO` / `panic!` / `unimplemented!`. `#![forbid(unsafe_code)]` at `src/lib.rs:19`.

### (c) Tests `[verified-by-fetch]`

63 `#[test]`: 60 in `src/lib.rs`, 3 in `tests/checks.rs`. They assert graph sizes, Laplacian structure, conservation identities, Euler spreading, total preservation within `0.01`, selected gaps, static-gap constancy, refusal paths, and Jacobi agreement on 1000 random sheaves (`tests/checks.rs:37-76`). Evolving test asserts `n_steps==50` and does not assert `theorem_holds` (`src/lib.rs:1260-1268`). Tests were not re-run.

### (d) Honesty **B**

README limits match the code. GitHub description and “exact-arithmetic” overclaim. Static-gap tests advertise a theorem the source calls trivial.

### (e) NS question

Not 3D incompressible NS. Not a Leray projector. Not a continuum regularity certificate. Not an NS residual certificate. `MAX_DIM=1024` (`src/lib.rs:23`).

---

## Method notes

- In-flight `conservation-missing/fetch-inventory.json` listed the same four HEADs and the same `pyproject.toml` / `RESULTS.md` 404s. This pass wrote a separate cache and did not write into `conservation-missing/`.
- Flattened copies such as `src__lib.rs` duplicate nested paths; test counts use unique nested files.
- crates.io 404s for the two `-rs` names are registry misses. Published packages use the names without `-rs`.
- GitHub HTTP 403 at 04:49Z is rate limit. Commit SHA lookups still succeeded.

One-lens evidence from this fetch. A later blind re-run is expected.
