# FUNC-ANALYSIS-REMAIN-AUDIT-CHECK — parent re-read of saved func-analysis bodies

Access date 2026-12-30. Parent re-read of landed `FUNC-ANALYSIS-REMAIN-AUDIT.md` against saved bodies in `sources/converge-20261230/parent-recheck-func-analysis/`. Fetch window on disk: `fetch-start.txt` `2026-12-31T05:15:37Z`, `fetch-end.txt` `2026-12-31T05:16:20Z`. Original left unchanged. No git. No clone. No cargo test. HTTP 403 is not 404. 14-byte bodies were read before any 404 cite. One-lens evidence, not a Clay verdict.

Saved directory holds 23 files. No `*.status` files. No crates timestamp file.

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

The eight `src_*.rs` bodies, `Cargo.toml`, and `README.md` are multi-hundred-byte or larger source bodies, not 14-byte or 1-byte 404 bodies.

## Cites that matched the saved bodies

- `Cargo.toml:2` `name = "func-analysis"`. `:3` `version = "0.1.0"`. `:10` `nalgebra` `version = "0.33"`. `:11` `serde` `version = "1"`.
- `html.html` embedded `refInfo.name` `master`, `currentOid` `24b7ff9e8b6a391665f2e0c82fe3d52a73049dba`, `defaultBranch` `master`. Root `totalCount` 9: `.github/workflows`, `memory`, `src`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `Cargo.toml`, `LICENSE`, `README.md`.
- `src_banach.rs:30-33` p-norm on a finite `DVector<f64>`. `:100-113` `verify_completeness` returns `true` when `sequence.len() < 2`, otherwise checks consecutive tail diffs against `0.1`. `:97-99` comments that completeness shows the limit is in the space. The only `limit` token in that file is the comment on `:98`. The body never names a limit vector.
- `src_hilbert.rs:6-9` finite-dimensional Hilbert space with the standard inner product. `:18-20` `inner_product` is `a.dot(b)`. `:38-52` Gram-Schmidt. `:55-62` orthogonal projection on `DVector<f64>`.
- `src_operator.rs:7-10` `BoundedLinearOperator` holds `matrix: DMatrix<f64>`. `:34-36` apply is `&self.matrix * v`. `:38-42` operator norm is `svd.singular_values[0]`. `:50-52` adjoint is transpose. `:62` comments that boundedness is always true in finite dimension. `:62-65` `is_bounded` tests `operator_norm().is_finite()`. `:87-96` nullity and rank count SVD values against `1e-10`.
- `src_compact.rs:7-9` comments that every finite-dimensional operator is compact and that infinite dimensions are future work. `:45-59` rank-k approximation is SVD truncation. `:69-72` eigenvalues call `symmetric_eigen`. `:102-104` `is_compact` returns `true`.
- `src_fredholm.rs:20-27` index is `nullity - (m - rank)`. `:30-33` `is_fredholm` returns `true`. `:45-56` alternative tests whether `I - A` has SVD nullity 0. `:60-68` `solve_fredholm_equation` SVD-solves `(I - A)x = y` at `1e-10`.
- `src_spectral.rs:19-25` `decompose` asserts self-adjointness then calls `symmetric_eigen`.
- `src_sobolev.rs:91-95` `is_in_h1` tests that the discrete derivative L2 square is finite. `:100-104` `verify_embedding` checks `h1 >= l2 - 1e-10`. `:6` comments discrete `H^k` on `[0,1]` with `n` grid points.
- README `:16` lists contraction mappings under **banach**. Grep of `src_*.rs` finds no `contraction` token.
- Content grep of the saved directory for `Navier`, `Stokes`, `Leray`, `navier`, `stokes`, and `leray` finds no matches. Probe filenames contain those tokens; the 14-byte probe bodies do not.
- Seven named probe bodies and `main_operator.rs` are the 14-byte `404: Not Found` body.

## Disagreements, unsmoothed

- `src/lib.rs` audit cite `:7-21` is labeled re-exports. Saved `src_lib.rs:7-13` is `pub mod banach` through `pub mod sobolev`. `:14` is blank. Re-exports `pub use ...::*` are `:15-21`.
- `src/banach.rs` audit cite `:6-8` is labeled `NormedSpace` backed by `DVector<f64>`. Saved `:6` is the doc comment naming `DVector<f64>`. `:7` is the derive. `:8` is `pub struct NormedSpace {`. The stored field is `:12` `elements: Vec<DVector<f64>>`.
- `src/sobolev.rs` audit cite `:6-8` is labeled discrete `H^k` on `[0,1]` with `n` grid points. Saved `:6` is that comment. `:7` is the equidistant-grid comment. `:8` is the derive. `pub struct SobolevSpace` is `:9`.
- crates.io `func-analysis` and `func_analysis` are cited as HTTP 404. The saved directory has the two 62-byte `does not exist` JSON bodies and no status files. HTTP status is not on disk in this saved-bodies folder. HTTP 403 is not 404.
- Audit header cites crates.io at `2026-12-31T05:16:53Z`. Saved `fetch-end.txt` is `2026-12-31T05:16:20Z`. No crates timestamp file is in the saved directory. `05:16:53Z` is after the saved fetch-end.
- Audit gaps name HTML-listed `memory/`, `.github/workflows`, `AGENT.md`, and `Cargo.lock`. Saved `html.html` root listing also includes `.gitignore` and `LICENSE`, which that gaps sentence does not name.
- Compact cite `:45-59` stops on the `CompactOperator::new(...)` line. Saved `approximate_rank_k` closes at `:60`.
- Fredholm cite `:20-27` stops on `nullity - cokernel_dim`. Saved `index` closes at `:28`.
- Fredholm cite `:45-56` stops on the inner `}` of the nullity branch. Saved `fredholm_alternative` closes at `:57`.
- Fredholm cite `:60-68` stops on the inner `}` of the `match`. Saved `solve_fredholm_equation` closes at `:69`.
- Hilbert Gram-Schmidt cite `:38-52` stops on `orthogonal`. Saved function closes at `:53`.
- Hilbert projection cite `:55-62` stops on `proj`. Saved function closes at `:63`.
- Compact eigenvalues cite `:69-72` stops on `eigenvalues`. Saved function closes at `:73`.

## Verdict

The saved module bodies are finite-dimensional `nalgebra` stand-ins: `DVector<f64>` / `DMatrix<f64>`, SVD, `symmetric_eigen`, and a 1D `[0,1]` Sobolev grid. Compact and Fredholm predicates return `true`. README `:16` still claims contraction mappings that the fetched `src/*.rs` bodies do not contain. None of the saved bodies contains `Navier`, `Stokes`, or `Leray`. None certifies a continuum operator or an NS residual.

The line-cite disagreements above stay unsmoothed beside the unchanged original. Tests were not re-run. Commit-safe: no.
