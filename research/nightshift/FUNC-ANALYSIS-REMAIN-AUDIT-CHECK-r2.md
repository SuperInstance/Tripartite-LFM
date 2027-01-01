# FUNC-ANALYSIS-REMAIN-AUDIT-CHECK-r2 — parent re-read of the replaced func-analysis audit

Access date 2026-12-30. `FUNC-ANALYSIS-REMAIN-AUDIT-CHECK.md` already existed, so this r2 file is the write. The landed original is now 104 lines and titled remaining `func-analysis` bodies. That original was left unchanged on this r2 pass. Saved bodies re-read: `sources/converge-20261230/parent-recheck-func-analysis/`. Fetch window on disk: `2026-12-31T05:15:37Z`–`05:16:20Z`. No git. No clone. No cargo test. HTTP 403 is not 404. 14-byte bodies were read before any 404 cite. One-lens evidence, not a Clay verdict.

The earlier CHECK file re-read a 46-line parent-re-fetch original. That earlier original is no longer the file at `FUNC-ANALYSIS-REMAIN-AUDIT.md`. This r2 re-reads the current 104-line original against the same named saved bodies.

Named saved directory still holds 23 files. No `*.status` files. No `probe_navierstokes.rs`. No `HEAD_*` bodies. Only one `main_*` body: `main_operator.rs`.

## Bytes read before source cites

| Saved file | Bytes | Body |
|---|---|---|
| `probe_navier.rs` | 14 | `404: Not Found` |
| `probe_navier_stokes.rs` | 14 | `404: Not Found` |
| `probe_ns.rs` | 14 | `404: Not Found` |
| `probe_pde.rs` | 14 | `404: Not Found` |
| `probe_stokes.rs` | 14 | `404: Not Found` |
| `probe_leray.rs` | 14 | `404: Not Found` |
| `probe_residual.rs` | 14 | `404: Not Found` |
| `main_operator.rs` | 14 | `404: Not Found` |
| `crates-func-analysis.json` | 62 | `{"errors":[{"detail":"crate \`func-analysis\` does not exist"}]}` |
| `crates-func_analysis.json` | 62 | `{"errors":[{"detail":"crate \`func_analysis\` does not exist"}]}` |

The eight `src_*.rs` bodies, `Cargo.toml`, and `README.md` are source bodies, not 14-byte or 1-byte 404 bodies.

## Saved-body hashes, bytes, and lines

Parent-recheck copies match the current original’s table:

| Saved file | Bytes | Lines | sha256 |
|---|---|---|---|
| `src_lib.rs` | 472 | 21 | `0307d93b1be6db393eb33c20f637409c11c5b133a13d9a76dadac19a9f2a576f` |
| `src_banach.rs` | 6634 | 220 | `cc5d758a4f9b8eb6c36e3d5da2ea04f201a171bbbc3468781de8cc698d6f320d` |
| `src_hilbert.rs` | 6484 | 200 | `d3bcac63caf836c11c1583c6796d3eace2615e750d950eea8e2f9733625e02c6` |
| `src_operator.rs` | 6499 | 219 | `6ff67ca9177f47f9be2c0b46cd989cce8e145352915482814e5eb7062ba7dfe5` |
| `src_compact.rs` | 6995 | 191 | `bd16a7eb9930440659ecfde333e4dd80f94ffa3032aa884686147a00c9472363` |
| `src_spectral.rs` | 6682 | 206 | `9e562f7b3b3a9eafeffc453f822bcd6fd67fcb8ecd7088f416f4199e6a179200` |
| `src_fredholm.rs` | 6742 | 201 | `74e60e314a7f86e9f50ff3baf75108913dbbf4bb0371a97f5be4378a4dfa0bbf` |
| `src_sobolev.rs` | 7343 | 233 | `60ae6b5ad9e83b013bdc9c2cf902b643b99958bbe8cea2b5f13571f92cc0077c` |
| `Cargo.toml` | 430 | 11 | table prints `—` |
| `README.md` | 1012 | 26 | table prints `—` |

## Cites that matched the saved bodies

- `Cargo.toml:2-3` `name = "func-analysis"`, `version = "0.1.0"`. `:10` `nalgebra` 0.33. `:11` `serde`.
- README `:11` `func-analysis = "0.1"`. `:16` lists contraction mappings under **banach**.
- `src_lib.rs:3-5` crate docs name Banach, Hilbert, bounded linear operators, compact operators, spectral theory, Fredholm theory, and Sobolev spaces.
- `src_banach.rs:31-33` p-norm of a finite vector. `:100-113` `verify_completeness`. Honesty cites `:97-99`, `:101-102` return `true` when `sequence.len() < 2`, `:106-113` consecutive tail diffs against `0.1`. The only `limit` token is the comment on `:98`.
- `src_hilbert.rs:6-9` and `:18-20` finite-dimensional Hilbert space and standard inner product. `:39-52` Gram-Schmidt. `:55-62` `project` divides by `<b,b>` and sums. That body does not name a divergence-free subspace.
- `src_operator.rs:7-10` `matrix: DMatrix<f64>`. `:34-36` matrix-vector multiply. `:39-42` `svd.singular_values[0]`. `:51-52` adjoint is transpose. `:62-65` `is_bounded` tests `operator_norm().is_finite()` after the finite-dim comment. `:87-96` rank/nullity count SVD values against `1e-10`. `:87-89` nullity is the `< 1e-10` count.
- `src_compact.rs:7-9` finite-dimensional compact comment; `:9` is the only `infinite dimensions` hit. `:11-12` wraps `BoundedLinearOperator`. `:46-59` SVD truncation. `:69-72` `eigenvalues` calls `symmetric_eigen` and does not call `is_self_adjoint`. `:102-104` `is_compact` returns `true`.
- `src_spectral.rs:19-25` `decompose` asserts self-adjointness then `symmetric_eigen`. `:21-24` is that assert. `:43-49` reconstructs `A = Σ λ_i e_i e_i^T`.
- `src_fredholm.rs:20-27` index is `nullity - (m - rank)`. `:30-33` `is_fredholm` returns `true`. `:45-56` alternative tests `I - A` nullity 0. `:60-68` SVD-solves `(I - A)x = y` at `1e-10`. `:116-122` non-square index test uses a tall `3×2` matrix.
- `src_sobolev.rs:36-46` weak derivative is iterated finite difference. `:91-95` `is_in_h1` tests finiteness of the discrete derivative L2 square. `:100-104` `verify_embedding` is `h1 >= l2 - 1e-10`. `:6` comments discrete `H^k` on `[0,1]` with `n` grid points.
- Inventory cites match: `operator.rs:42`, `compact.rs:27-30` and `:71`, `spectral.rs:21-24` / `:34` / `:61`, `fredholm.rs:47` / `:140` / `:153`, `banach.rs:26` / `:32` / `:83`, `sobolev.rs:21` / `:37`.
- Grep of the eight saved `.rs` bodies and `Cargo.toml` for `Navier`, `Stokes`, `Leray`, `incompressible`, `divergence`, `Helmholtz`, `residual`, `certificate`, `PDE`, `continuum`, `vorticity`, `sorry`, `TODO`, `FIXME`, `unimplemented`, and `todo!` returned no hits. The only `contraction` hit in those files plus README is `README.md:16`.
- `html.html` `refInfo.name` `master`, OID `24b7ff9e8b6a391665f2e0c82fe3d52a73049dba`, `defaultBranch` `master`.
- Seven named probe bodies present in the saved directory, plus `main_operator.rs`, are the 14-byte `404: Not Found` body.

## Disagreements, unsmoothed

- `src/lib.rs` cite `:7-21` is labeled re-exports. Saved `src_lib.rs:7-13` is `pub mod`. `:14` is blank. `pub use` re-exports are `:15-21`.
- `src/banach.rs` cite `:6-8` is labeled `NormedSpace` on `DVector<f64>`. Saved `:6` is the doc comment. `:7` is the derive. `:8` is `pub struct NormedSpace {`. The stored field is `:12` `elements: Vec<DVector<f64>>`.
- `src/sobolev.rs` cite `:6-8` is labeled discrete `H^k` on `[0,1]` with `n` grid points. Saved `:6` is that comment. `:8` is the derive. `pub struct SobolevSpace` is `:9`.
- Current original cites live raw window `2026-12-31T05:15:41Z`–`05:18:37Z`. Named saved `fetch-start.txt` is `2026-12-31T05:15:37Z`. Named saved `fetch-end.txt` is `2026-12-31T05:16:20Z`.
- Current original says live `master` bodies were saved under `sources/converge-20261230/func-analysis-remain-audit/`. This parent-check lens is the named `parent-recheck-func-analysis/` folder. The eight `.rs` hashes in that named folder match the original’s table.
- Current original says raw `main` for every `src/*.rs`, `Cargo.toml`, and `README.md` returned HTTP 404. Named saved bodies contain only `main_operator.rs`, 14 bytes, `404: Not Found`. No other `main` body is in the named folder.
- Current original says raw `HEAD` for `operator.rs`, `compact.rs`, and `fredholm.rs` returned HTTP 200 and matched `master`. Named saved folder has no `HEAD` bodies.
- Current original names a `master` probe `src/navierstokes.rs` HTTP 404. Named saved folder has no `probe_navierstokes.rs`.
- Current original says remain-cache HTML `src/master` and `src/HEAD` listings show eight files. Named `html.html` is the repo root. Root `totalCount` 9 lists `src` as a directory. The eight module names are not on that root listing.
- Current original cites local nalgebra 0.33.3 `src/linalg/svd.rs:52`. That file is not in the named saved-bodies folder.
- Current original gaps name `memory/`, `.github/workflows`, `AGENT.md`, `Cargo.lock`, and `LICENSE`. Named `html.html` root listing also includes `.gitignore`, which that gaps sentence does not name.
- Current original says HTTP 403 did not occur. Named saved folder has no status files. The 14-byte bodies were read and are `404: Not Found`. The crates JSON bodies are 62-byte `does not exist` payloads. HTTP status integers are not on disk in the named folder. HTTP 403 is not 404.
- Current original says crates.io was not queried on this pass. Named saved folder still holds `crates-func-analysis.json` and `crates-func_analysis.json` from the parent-recheck window.
- `Cargo.toml:9-11` is cited as the dependency cite. Saved `:9` is `[dependencies]`. The `nalgebra` and `serde` lines are `:10-11`.
- Compact cite `:46-59` stops on `CompactOperator::new(...)`. Saved `approximate_rank_k` closes at `:60`.
- Fredholm cite `:20-27` stops on `nullity - cokernel_dim`. Saved `index` closes at `:28`.
- Fredholm cite `:45-56` stops on the inner `}` of the nullity branch. Saved `fredholm_alternative` closes at `:57`.
- Fredholm cite `:60-68` stops on the inner `}` of the `match`. Saved `solve_fredholm_equation` closes at `:69`.
- Hilbert Gram-Schmidt cite `:39-52` stops on `orthogonal`. Saved function closes at `:53`.
- Hilbert projection cite `:55-62` stops on `proj`. Saved function closes at `:63`.
- Compact eigenvalues cite `:69-72` stops on `eigenvalues`. Saved function closes at `:73`.
- Spectral reconstruct cite `:43-49` stops on `matrix`. Saved function closes at `:50`.

## Verdict

The named saved module bodies match the current original’s finite-dimensional `nalgebra` reading: `DVector<f64>` / `DMatrix<f64>`, SVD, `symmetric_eigen`, always-true compact/Fredholm predicates, and a 1D `[0,1]` Sobolev grid. None of those saved bodies contains `Navier`, `Stokes`, or `Leray`. None certifies a continuum operator, a Leray projection, or an NS residual.

The disagreements above stay unsmoothed beside the unchanged current original. Tests were not re-run. Commit-safe: no.
