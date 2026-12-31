# Hodge / functional-analysis family audit

Access date: **2026-12-30**. Account: GitHub user `SuperInstance`. Method: named `gh api repos/SuperInstance/<name>` lookups, then two narrow repository searches, then HEAD commit, recursive git tree, `Cargo.toml` / `src/lib.rs` (or the C / Python entry files), tests, `RESULTS.md`, and crates.io API with User-Agent `grok-desk-research/1.0`. No clone, no git, no archive download. `cargo test` was not re-run. Test counts below are `#[test]` / `def test_` / `static void test_` hits in fetched files.

This note is one-lens evidence, not a final conclusion. Labels: **[verified-by-fetch]** for GitHub and crates.io facts from this pass.

Prior inventory pointers re-fetched, not copied: `sources/estate-analysis-certs.md` and `grok2/ESTATE-ASSETS.md` (`sources/ESTATE-ASSETS.md` was absent). Live HEADs for `lau-hodge-theory` (`36bbde15ffa512ea47d6aeb8e94f9d757846a179`), `lau-functional-analysis` (`c3b178c1573c2343504b3ac1d8dbcfcdb580b37b`), and `hodge-exact` (`73bc0f3cbae1a527d526435bfcbd77c83c3f7140`) match those earlier pointers. Capability statements below come from this fetch.

## Lookups and searches `[verified-by-fetch]`

Named lookups, all HTTP 200:

| Repo | Default branch | Last push | Language | Stars |
|---|---|---|---|---|
| `SuperInstance/lau-hodge-theory` | master | 2026-12-27T17:00:24Z | Rust | 0 |
| `SuperInstance/lau-functional-analysis` | master | 2026-12-28T21:09:14Z | Rust | 0 |
| `SuperInstance/hodge-exact` | main | 2026-12-27T16:11:22Z | Rust | 0 |

Search `user:SuperInstance hodge` `per_page=20`: `total_count` **22**, `incomplete_results` false. Page 2 returned the remaining two names.

Search `user:SuperInstance functional-analysis` `per_page=20`: `total_count` **2**.

Named lookup after the functional-analysis search: `gh api repos/SuperInstance/func-analysis` HTTP 200, default branch master, last push 2026-07-12T04:19:52Z, language Rust, stars 0.

**Live repo list (24):** `lau-hodge-theory`, `lau-functional-analysis`, `hodge-exact`, `lau-hodge-decomposition-agents`, `terminal-hodge-harness`, `hodge-theory`, `hodge-consensus`, `hodge-belief`, `hodge-music-rs`, `hodge-belief-c`, `hodge-consensus-rs`, `hodge-belief-rs`, `lau-kalman-hodge`, `si-hodge-consensus-demo`, `band-ensemble-rs`, `openrooms`, `lau-kahler-agents`, `entropy-conservation-rs`, `metal-cli`, `ternary-mud`, `self-improving-band`, `obstruction-consensus`, `lau-mirror-symmetry`, `func-analysis`.

Every recursive tree in this pass reported `truncated: false`. No tree listed a `RESULTS.md` (or any path containing `RESULT`). Tests below are source tests, not a RESULTS file.

None of the 24 trees implements a continuum PDE time-stepper. The closest discrete Laplace solve is `ternary-mud` `solve_dirichlet` on a room graph. The two functional-analysis crates store spaces as `DVector<f64>` / `DMatrix<f64>`.

## Compact capability table

| Repo | HEAD | Version | crates.io | Class | Tests | RESULTS |
|---|---|---|---|---|---|---|
| lau-hodge-theory | `36bbde15ffa5` | 0.2.2 | 0.2.2 | finite-dim constant forms on T^n | 75 in `tests/` | absent |
| lau-functional-analysis | `c3b178c1573c` | 0.1.0 | 0.1.0 | finite-dim FA stand-in | 82 in-src | absent |
| hodge-exact | `73bc0f3cbae1` | 0.1.0 | 0.1.0 | exact rational split on a 2-complex | 3 in-src | absent |
| lau-hodge-decomposition-agents | `ceca5792ef3f` | 0.1.0 | 404 | f64 simplicial Hodge split | 121 in-src | absent |
| terminal-hodge-harness | `a8a3f60dcdc1` | 0.1.0 | 404 | wrapper over hodge-belief-rs | 33 in-src | absent |
| hodge-theory | `166b46991ebd` | 0.1.0 (`hodge_theory`) | crates.io `hodge_theory` 0.1.0, repository `casey-digennaro/hodge_theory` | Hodge-diamond tables | 2 in-src | absent |
| hodge-consensus | `f4ce44350d53` | 0.2.1 | 0.2.1 | f64 graph HodgeRank | 36 | absent |
| hodge-belief | `fdbcce41f78c` | 0.1.0 | 0.1.0 | f64 graph Laplacian split | 36 in-src | absent |
| hodge-music-rs | `e0b8b7902571` | 0.1.0 | 404 | f64 disagreement-graph split | 30 in-src | absent |
| hodge-belief-c | `75b4c500e71e` | no Cargo | 404 | C11 f64 simplicial split | 29 C tests | absent |
| hodge-consensus-rs | `6f0ee989489a` | Cargo name `hodge-consensus` 0.1.0 | crate name hits `hodge-consensus` 0.2.1 of the other repo; `hodge-consensus-rs` 404 | empty `src/lib.rs` | 0 | absent |
| hodge-belief-rs | `18fe221525e6` | 0.2.1 | 0.2.1 | f64 belief-network Hodge split | 37 | absent |
| lau-kalman-hodge | `b1212729b8e2` | 0.1.0 | 0.1.0 | f64 observation-bundle split + Kalman | 61 in-src | absent |
| si-hodge-consensus-demo | `145438c4ab47` | 0.1.0 | 404 | f64 disagreement-graph demo | 36 in-src | absent |
| band-ensemble-rs | `4d885d3890e7` | 0.1.0 | 404 | tempo mean/std/median labelled Hodge | 38 in-src | absent |
| openrooms | `610b60019ea8` | 0.1.0 | 404 | room session; Hodge is 2-D intention stats | 129 fetched | absent |
| lau-kahler-agents | `37c819289a50` | 0.1.0 | 0.1.0 | Kähler / Hodge-diamond tables | 74 in-src | absent |
| entropy-conservation-rs | `9cc85dee3940` | 0.1.0 | 0.1.0 | f64 matrix Helmholtz-style split | 13 in-src | absent |
| metal-cli | `aa15f5b46621` | 0.1.0 | 404 | CLI; Hodge subcommand calls hodge-belief-rs | 20 in `tests/` | absent |
| ternary-mud | `9f7ae94dfd4d` | 0.2.1 | 0.2.1 | dungeon graph; discrete Dirichlet + vertex split | 39 | absent |
| self-improving-band | `edbf555f28eb` | no Cargo / no `src/` | 404 | docs + Python demos | 0 | absent |
| obstruction-consensus | `6edf15c53c6c` | 0.1.1 | 0.1.1 | f64 graph gradient/cycle split, n≤128 | 8 in `tests/` | absent |
| lau-mirror-symmetry | `b47286794582` | 0.1.1 | 0.1.1 | CY / Hodge-diamond / GW tables | 74 | absent |
| func-analysis | `24b7ff9e8b6a` | 0.1.0 | 404 | finite-dim FA stand-in | 71 in-src | absent |

---

## 1. lau-hodge-theory

- HEAD `36bbde15ffa512ea47d6aeb8e94f9d757846a179` (2026-12-27T17:00:24Z). **[verified-by-fetch]**
- Cargo `lau-hodge-theory` **0.2.2**. crates.io **0.2.2**, updated 2026-12-27T17:06:42Z, 34 downloads, repository `https://github.com/SuperInstance/lau-hodge-theory`. **[verified-by-fetch]**
- Deps: `nalgebra 0.33`, `serde`. Dev: `approx 0.5`. `Cargo.toml:17-21`.
- Class: **finite-dimensional stand-in**. Constant coefficient forms on the flat n-torus. `d`, `delta`, and the Laplacian are the zero maps.

Implemented API from `src/lib.rs`:

- Crate docs: “Constant differential forms on the flat n-torus: Hodge star, zero `d`/`delta`/Laplacian, Hodge decomposition, Betti numbers `C(n, k)`.” `src/lib.rs:3-4`
- `MAX_DIM = 12` `src/lib.rs:20`; `binomial` `src/lib.rs:23`; `k_subsets` `src/lib.rs:41`
- `DifferentialForm` `src/lib.rs:72` with `new`/`zero`/`add`/`scale`/`inner_product`
- `ExteriorDerivative::new` builds a zero matrix `src/lib.rs:230-238`; `apply` comment “`d form` (always zero)” `src/lib.rs:241-242`
- `CoDerivative` zero map `src/lib.rs:271`; `LaplaceDeRham` “zero map, so its kernel (the harmonic forms) is the whole space” `src/lib.rs:313-314`; `betti_number` `src/lib.rs:373`
- `HodgeDecomposition` “For constant forms the first two are zero.” `src/lib.rs:382-383`; `hodge_decompose` `src/lib.rs:409`
- `HodgeIsomorphism` `src/lib.rs:428`; `HodgeSpectralSequence` “every differential is zero” `src/lib.rs:485-486`
- `kernel_basis` SVD nullspace `src/lib.rs:544`
- Re-exports `HodgeStar` and `KnowledgeSpace` `src/lib.rs:16-17`. `HodgeStar` lives in `src/hodge_star.rs:11`. `KnowledgeForm::decompose` docs: for constant forms exact/coexact parts are always zero `src/knowledge.rs:25-30`

Cargo description: “d = 0 and every form is harmonic; not a general Hodge theory solver” `Cargo.toml:8`.

Tests: `tests/hodge_tests.rs` 62, `tests/reference.rs` 7, `tests/textbook_invariants.rs` 6. First test `test_binomial_basic` `tests/hodge_tests.rs:11`. RESULTS: absent from tree.

---

## 2. lau-functional-analysis

- HEAD `c3b178c1573c2343504b3ac1d8dbcfcdb580b37b` (2026-12-28T21:09:10Z). **[verified-by-fetch]**
- Cargo **0.1.0**. crates.io **0.1.0**, updated 2026-12-28T21:20:11Z, 2 downloads. **[verified-by-fetch]**
- Deps: `nalgebra 0.33` with `serde-serialize`, `serde`. `Cargo.toml:15-16`.
- Class: **finite-dimensional stand-in**. No `tests/` directory. RESULTS absent.

`src/lib.rs` is a re-export surface:

```7:23:src/lib.rs
pub mod banach;
pub mod hilbert;
pub mod operator;
pub mod compact;
pub mod spectral;
pub mod fredholm;
pub mod sobolev;
pub mod agent_space;

pub use banach::*;
pub use hilbert::*;
pub use operator::*;
pub use compact::*;
pub use spectral::*;
pub use fredholm::*;
pub use sobolev::*;
pub use agent_space::*;
```

Implementing types (opened because `lib.rs` only re-exports):

- `NormedSpace` “backed by `DVector<f64>`” `src/banach.rs:6-8`; `BanachSpace` `src/banach.rs:75`
- `HilbertSpace` `src/hilbert.rs:8`
- `BoundedLinearOperator` “represented as a matrix” with `pub matrix: DMatrix<f64>` `src/operator.rs:6-10`
- `CompactOperator` `src/compact.rs:11`; `SpectralDecomposition` `src/spectral.rs:9`; `spectral_decomposition(matrix: &DMatrix<f64>)` `src/spectral.rs:114`
- `FredholmAnalysis` `src/fredholm.rs:9`
- `SobolevSpace` “Discrete approximation of a Sobolev space H^k on [0,1] with n grid points.” `src/sobolev.rs:6-9`; `weak_derivative` is a finite-difference loop `src/sobolev.rs:34-45`
- `Agent`, `AgentMetadata`, `AgentFunctionSpace` `src/agent_space.rs:10,21,92`

Tests: 82 in-src `#[test]` (banach 10, hilbert 9, operator 12, compact 8, spectral 10, fredholm 11, sobolev 11, agent_space 11).

---

## 3. hodge-exact

- HEAD `73bc0f3cbae1a527d526435bfcbd77c83c3f7140` (2026-12-27T16:11:17Z). **[verified-by-fetch]**
- Cargo **0.1.0**, empty `[dependencies]`. crates.io **0.1.0**, updated 2026-12-27T23:19:01Z, 2 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in** on a simplicial 2-complex, exact `i128` rationals. Discrete Helmholtz split of an edge cochain.

Implemented API from `src/lib.rs`:

- Docs: “Exact Hodge decomposition on a simplicial complex, over the rationals.” `src/lib.rs:1`; “No tolerances anywhere.” `src/lib.rs:6`
- `Rational { num: i128, den: i128 }` `src/lib.rs:27-29`
- `Complex { n_vertices, edges, triangles }` `src/lib.rs:208-212`
- `Hodge { exact, coexact, harmonic }` `src/lib.rs:213-217`; `verify` “No epsilon.” `src/lib.rs:219-233`
- `Complex::betti` returns `(b0, b1)` `src/lib.rs:285`
- `Complex::hodge` projects onto exact columns then coexact columns `src/lib.rs:317-328`

Tests: 3 in-src (`betti_numbers` `src/lib.rs:338`, `hodge_exact_on_filled_square` `src/lib.rs:356`, `harmonic_is_cycle_flow` `src/lib.rs:369`). No `tests/` dir. RESULTS absent. Tree also has `CONTRACT.md`, `docs/PROVING-GROUND.md`.

---

## 4. lau-hodge-decomposition-agents

- HEAD `ceca5792ef3f5c1e91ef63f24dbe8f43401f6678` (2026-07-12T04:36:28Z). Cargo **0.1.0**. crates.io **404**. **[verified-by-fetch]**
- Deps: nalgebra, serde, serde_json. `Cargo.toml:8-11`.
- Class: **finite-dimensional stand-in**. f64 forms on a simplicial complex.

`src/lib.rs` modules: `forms`, `complex`, `hodge_star`, `laplacian`, `decomposition`, `betti`, `serre`, `spectral`, `agent` `src/lib.rs:12-20`.

`decompose` projects with Hodge Laplacian / harmonic basis, `tol = 1e-8` `src/decomposition.rs:48-51`. `hodge_laplacian_matrix` returns `DMatrix<f64>` `src/laplacian.rs:13`.

Tests: 121 in-src. No `tests/` dir. RESULTS absent.

---

## 5. terminal-hodge-harness

- HEAD `a8a3f60dcdc17709c0d9d93f512c5c3668c7d669` (2026-07-12T04:44:50Z). Cargo **0.1.0**. crates.io **404**. **[verified-by-fetch]**
- Git dep: `hodge-belief = { git = "https://github.com/SuperInstance/hodge-belief-rs" }` `Cargo.toml:8`.
- Class: **finite-dimensional stand-in** wrapper.

`src/lib.rs` API: `ErrorHodge` `src/lib.rs:35`; `Dominance` `src/lib.rs:43`; `ErrorHodge::decompose` builds a path complex and calls `HbErrorHodge::decompose` `src/lib.rs:82-87`.

Tests: 33 in-src. RESULTS absent.

---

## 6. hodge-theory

- HEAD `166b46991ebd1ea8df157d1fb7ffbc23d017dcc2` (2026-12-28T13:33:35Z). **[verified-by-fetch]**
- Cargo package name **`hodge_theory` 0.1.0**; `repository = "https://github.com/casey-digennaro/hodge_theory"`; `homepage = "https://github.com/SuperInstance/hodge-theory"` `Cargo.toml:2-9`. Empty deps.
- crates.io lookup of `hodge_theory` and `hodge-theory` both returned crate `hodge_theory` **0.1.0**, repository `https://github.com/casey-digennaro/hodge_theory`, 2 downloads, updated 2026-12-28T13:44:32Z. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Integer Hodge-diamond tables.

`src/lib.rs`: `HodgeDiamond` `src/lib.rs:8`; `check_symmetry` `src/lib.rs:31`; `k3_hodge_diamond` `src/lib.rs:47`; `cpn_hodge_diamond` `src/lib.rs:58`.

Tests: 2 in-src (`test_k3` `src/lib.rs:71`, `test_cp2` `src/lib.rs:78`). RESULTS absent.

---

## 7. hodge-consensus

- HEAD `f4ce44350d5355d1efcbd417fdbcd22dad0529fc` (2026-12-27T08:35:18Z). Cargo **0.2.1**. crates.io **0.2.1**, 33 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Weighted-graph HodgeRank in f64.

`src/lib.rs` re-exports `ConsensusPredictor`, `HodgeDecomposition`, `HodgeError`, `EdgeFlow`, `WeightedGraph`, `RankAggregation` `src/lib.rs:29-34`. Docs: “It describes the comparisons; it does not predict whether people will come to agree.” `src/lib.rs:6`

`HodgeDecomposition::decompose` `src/decomposition.rs:30`. Residual accept threshold `ACCEPT: f64 = 1e-7` `src/decomposition.rs:27`.

Tests: 29 in-src + 7 in `tests/repair.rs`. RESULTS absent.

---

## 8. hodge-belief

- HEAD `fdbcce41f78c086aefc9dd3ac8c57209a2c3dff7` (2026-07-12T04:25:44Z). Cargo **0.1.0**, empty deps. crates.io **0.1.0**, updated 2026-06-02T22:35:21Z, 23 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Dense f64 matrices.

`src/lib.rs` is the whole crate. `HodgeDecomposition::decompose` uses `laplacian.symmetric_eigen()` `src/lib.rs:394-406`. Also `BeliefState` `src/lib.rs:583`, `stability_analysis` `src/lib.rs:709`.

Tests: 36 in-src. RESULTS absent.

---

## 9. hodge-music-rs

- HEAD `e0b8b7902571d33f8e839dd6f97554c137646bb5` (2026-07-12T04:25:50Z). Cargo **0.1.0**. crates.io **404**. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Musical disagreement graph.

`src/lib.rs` modules `graph`, `decomposition`, `gradient`, `curl`, `harmonic`, `consensus` `src/lib.rs:8-13`. `hodge_decompose` `src/decomposition.rs:66`.

Tests: 30 in-src. RESULTS absent.

---

## 10. hodge-belief-c

- HEAD `75b4c500e71ef125345d47a756f3d3efe0baddaa` (2026-07-12T04:25:47Z). Language C. No `Cargo.toml`, no `src/lib.rs`. crates.io **404**. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. C11 CSR matrices of `double`.

No Rust `src/lib.rs`. Public C API in `include/hodge_belief.h`: `sc_hodge_laplacian_0/1` lines 64-65; `hodge_decompose_1` `include/hodge_belief.h:106`; `belief_hodge_decompose` line 131. Implementation `hodge_decompose_1` `src/hodge.c:355`.

Tests: `tests/test_hodge_belief.c` with 29 `static void test_*` functions. Makefile present. RESULTS absent.

---

## 11. hodge-consensus-rs

- HEAD `6f0ee989489af60e0e7ecdd47501701acb754218` (2026-07-12T03:00:28Z). **[verified-by-fetch]**
- Cargo `name = "hodge-consensus"` **0.1.0** `Cargo.toml:3-4`. crates.io `hodge-consensus-rs` **404**. Lookup of package name `hodge-consensus` returns **0.2.1** whose repository is `SuperInstance/hodge-consensus`. **[verified-by-fetch]**
- Tree: CI, Cargo.toml, README, `src/lib.rs` only.
- `src/lib.rs` is one line: `// Hodge consensus implementation` `src/lib.rs:1`. No `pub` items. Tests: 0. RESULTS absent.
- Class: **no implemented API**. README describes a disagreement-matrix split `README.md:3`.

---

## 12. hodge-belief-rs

- HEAD `18fe221525e62867b3fdfaed6b6b8d7e96d7fb6c` (2026-12-27T08:40:27Z). Cargo **0.2.1**. crates.io **0.2.1**, 27 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Belief-network edge flow in f64.

`src/lib.rs` re-exports `BeliefNetwork`, `HodgeDecomposition`, echo-chamber and stability types `src/lib.rs:63-69`. `decompose(network, flow)` `src/hodge_decomposition.rs:49`.

Tests: 33 in-src + 4 in `tests/repair.rs`. RESULTS absent.

---

## 13. lau-kalman-hodge

- HEAD `b1212729b8e2e438805ce099fda645cefa89b12e` (2026-12-29T05:12:49Z). Cargo **0.1.0**. crates.io **0.1.0**, 2 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Observation sections as nalgebra matrices, plus a Kalman filter.

`src/lib.rs` re-exports `ObservationBundle`, `HodgeDecomposition`, `KalmanFilter`, `SpectralProjector`, `ObservabilityGramian`, `GreensOperator`, `BeliefEstimator` `src/lib.rs:22-28`. Docs identify harmonic with “Kalman steady-state estimate” `src/lib.rs:10`. `hodge_decompose` `src/hodge.rs:167`; Laplacian is `DMatrix<f64>` `src/hodge.rs:108`.

Tests: 61 in-src. RESULTS absent.

---

## 14. si-hodge-consensus-demo

- HEAD `145438c4ab47118b59c71d41d931b1cda23e245e` (2026-07-12T05:10:13Z). Cargo **0.1.0**. crates.io **404**. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Proof-of-concept graph split.

`src/lib.rs` re-exports `HodgeDecomposition` `src/lib.rs:21`. `HodgeDecomposition::decompose` `src/hodge.rs:52`.

Tests: 36 in-src. RESULTS absent.

---

## 15. band-ensemble-rs

- HEAD `4d885d3890e79507f8e4a03cbc609463ef347e6a` (2026-06-08T09:25:55Z). Cargo **0.1.0**. crates.io **404**. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in** of a labelled statistic, not a cochain split.

`src/lib.rs`: `HodgeDecomposition` fields are `gradient` = mean, `curl` = standard deviation, `harmonic` = median `src/lib.rs:90-96`; `decompose` `src/lib.rs:104-126`.

Tests: 38 in-src. RESULTS absent.

---

## 16. openrooms

- HEAD `610b60019ea8924e0727dd5498073dd3a1ff36c3` (2026-08-07T14:21:58Z). Cargo **0.1.0**; pyproject **0.1.0**. crates.io **404**. Language field Python; tree also has Rust `src/`. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in** / application shell. Room topology and sessions.

Rust `src/lib.rs` exports `Room`, `RoomAgent`, `Topology`, `Session` `src/lib.rs:34-37`. `Room::disagreement` comment: “simplified Hodge decomposition concept: the disagreement is the variance of intention directions.” `src/room.rs:147-148`. Python `HodgeDecomposition.classify` uses resultant magnitude, disagreement, and angular spread of 2-D intention vectors `python_bridge/openrooms_bridge.py:271-315`.

Tests: Rust `tests/integration.rs` 49; Python `tests/test_mathematical_invariants.py` 21, `tests/test_worker_integration.py` 12, `python_bridge/test_bridge.py` 47. RESULTS absent.

---

## 17. lau-kahler-agents

- HEAD `37c819289a50a43e4384e26743cf96f1fcc92b06` (2026-07-12T04:37:11Z). Cargo **0.1.0**. crates.io **0.1.0**, updated 2026-06-01T15:56:35Z, 24 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Kähler / Hodge-diamond tables.

`src/lib.rs` modules `complex`, `hermitian`, `kahler`, `potential`, `ricci`, `calabi_yau`, `hodge`, `lefschetz`, `identities` `src/lib.rs:9-17`. `HodgeDiamond` `src/hodge.rs:14`; `cp_n` `src/hodge.rs:24`; `cy3` `src/hodge.rs:38`.

Tests: 74 in-src. RESULTS absent.

---

## 18. entropy-conservation-rs

- HEAD `9cc85dee394052c5e4c49abfa5ef0b478edc0461` (2026-12-28T22:04:30Z). Cargo **0.1.0**, empty deps. crates.io **0.1.0**, 2 downloads. **[verified-by-fetch]**
- Search hit because the description mentions Hodge decomposition. Cargo description is entropy accounting `Cargo.toml:6`.
- Class: **finite-dimensional stand-in**. Dense f64 matrix split.

`src/lib.rs` is only `pub mod hodge_decomposition;` `src/lib.rs:1`. `decompose` on an `n × m` matrix `src/hodge_decomposition.rs:73`. Docs call harmonic “conservation-law violation” `src/hodge_decomposition.rs:10-11`.

Tests: 13 in-src. RESULTS absent.

---

## 19. metal-cli

- HEAD `aa15f5b466211c2338dc8fe7bcc5b367599bd266` (2026-12-28T11:21:19Z). Cargo **0.1.0**. crates.io **404**. No `src/lib.rs`; binary `src/main.rs`. **[verified-by-fetch]**
- Git dep `hodge-belief` → `SuperInstance/hodge-belief-rs` `Cargo.toml:16`. Comment: conservation-spectral-topology git dep “404 at runtime, stub for now” `Cargo.toml:22-23`.
- Class: CLI over other crates. Hodge path is a finite-dimensional call into `hodge-belief-rs`.

`Command::HodgeDecompose` `src/main.rs:47-50`. `cmd_hodge` builds `hodge_belief::SimplicialComplex` and `BeliefHodge` `src/main.rs:282-294`.

Tests: 20 in `tests/integration.rs`. RESULTS absent.

---

## 20. ternary-mud

- HEAD `9f7ae94dfd4dbb22387f9d260620dd67a799706f` (2026-12-27T08:33:53Z). Cargo **0.2.1**. crates.io **0.2.1**, 30 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Discrete Laplace / vertex “Hodge” on a dungeon graph. The Dirichlet solve is a dense graph BVP, not a continuum PDE stepper.

`src/lib.rs` re-exports `solve_dirichlet`, `hodge_decompose`, `traversal_decompose` `src/lib.rs:29-33`. `solve_dirichlet` “discrete Laplacian equation” by Gaussian elimination, `MAX_SOLVE_ROOMS = 2048` `src/atmosphere.rs:4-18`. `hodge_decompose` on room flow: harmonic = mean, curl = 0 for vertex forms `src/hodge_navigation.rs:48-55`.

Tests: 36 in-src + 3 in `tests/repair.rs`. RESULTS absent.

---

## 21. self-improving-band

- HEAD `edbf555f28eb857f83148f7ae5599301226d80af` (2026-07-12T05:08:30Z). Language field null. No `Cargo.toml`, no `src/`. crates.io **404**. **[verified-by-fetch]**
- Tree is docs, CI, and `examples/python/demo_{band,conservation,hodge}.py`.
- Class: **no library API**. `demo_hodge.py` is a stdlib Python rating demo `examples/python/demo_hodge.py:1-10`. README mentions Hodge decomposition `README.md:5`.
- Tests: 0. RESULTS absent. No `src/lib.rs`.

---

## 22. obstruction-consensus

- HEAD `6edf15c53c6c7829115d4b95715c9ab1030aeb8c` (2026-12-27T17:35:06Z). Cargo **0.1.1**, zero deps. crates.io **0.1.1**, 4 downloads. **[verified-by-fetch]**
- Class: **finite-dimensional stand-in**. Graph edge-flow split in f64, exact eigensolver limit 128 nodes.

`src/lib.rs` API: `Edge` `src/lib.rs:91`; `Obstruction` `src/lib.rs:104`; `measure` `src/lib.rs:148`; `holonomy_affine` `src/lib.rs:332`; `Certificate` `src/lib.rs:474`; `drive_to_zero` `src/lib.rs:577`. Docs: curl+harmonic reported jointly as the cycle space `src/lib.rs:21-23`. `TooLarge` at 128 `src/lib.rs:59`.

Tests: 8 in `tests/parity.rs` (first: `hodge_readme_example_is_pure_gradient` `tests/parity.rs:17`). No in-src `#[test]`. RESULTS absent.

---

## 23. lau-mirror-symmetry

- HEAD `b472867945822d3a3895e12901b8aef75d342742` (2026-12-27T21:40:08Z). Cargo **0.1.1**. crates.io **0.1.1**, 4 downloads. **[verified-by-fetch]**
- Search hit via Hodge diamonds in the description.
- Class: **finite-dimensional stand-in**. Combinatorial CY / Hodge / GW tables.

`src/lib.rs` re-exports `HodgeDiamond`, `HodgeNumber` `src/lib.rs:29`. `HodgeDiamond::cy3` `src/hodge.rs:35`.

Tests: 64 in-src + 10 in `tests/textbook_invariants.rs`. RESULTS absent.

---

## 24. func-analysis

- HEAD `24b7ff9e8b6a391665f2e0c82fe3d52a73049dba` (2026-07-12T04:19:50Z). Cargo **0.1.0**. crates.io `func-analysis` **404**; `func_analysis` **404**. **[verified-by-fetch]**
- Deps: nalgebra, serde. `Cargo.toml:10-11`.
- Class: **finite-dimensional stand-in**. Same module layout as `lau-functional-analysis` without `agent_space`.

`src/lib.rs` modules `banach` … `sobolev` `src/lib.rs:7-21`. `NormedSpace` backed by `DVector<f64>` `src/banach.rs:6-8`. `SobolevSpace` discrete grid on [0,1] `src/sobolev.rs:6-9`. `spectral_decomposition` on `DMatrix<f64>` `src/spectral.rs:114`.

Tests: 71 in-src. No `tests/` dir. RESULTS absent.

---

## Cross-cutting `[verified-by-fetch]`

1. All 24 names resolved as public SuperInstance repositories.
2. crates.io HTTP 200 with matching SuperInstance repository: `lau-hodge-theory` 0.2.2, `lau-functional-analysis` 0.1.0, `hodge-exact` 0.1.0, `hodge-consensus` 0.2.1, `hodge-belief` 0.1.0, `hodge-belief-rs` 0.2.1, `lau-kalman-hodge` 0.1.0, `lau-kahler-agents` 0.1.0, `entropy-conservation-rs` 0.1.0, `ternary-mud` 0.2.1, `obstruction-consensus` 0.1.1, `lau-mirror-symmetry` 0.1.1.
3. crates.io 404: `lau-hodge-decomposition-agents`, `terminal-hodge-harness`, `hodge-music-rs`, `hodge-belief-c`, `hodge-consensus-rs`, `si-hodge-consensus-demo`, `band-ensemble-rs`, `openrooms`, `metal-cli`, `self-improving-band`, `func-analysis`.
4. `hodge-theory` GitHub Cargo points at `casey-digennaro/hodge_theory`; crates.io `hodge_theory` 0.1.0 uses that same repository field.
5. `hodge-consensus-rs` Cargo package name collides with published `hodge-consensus`; live `src/lib.rs` has no API.
6. No fetched tree contains `RESULTS.md`.
7. No fetched source in this family is a continuum PDE solver. Functional-analysis types are nalgebra finite vectors and matrices. Hodge codes are finite cochain, graph, diamond-table, or labelled-statistic stand-ins.
8. This file is one-lens estate evidence.
