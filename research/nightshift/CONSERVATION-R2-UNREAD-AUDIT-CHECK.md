# CONSERVATION-R2-UNREAD-AUDIT-CHECK — parent re-read of saved unread r2 conservation bodies

Access UTC: 2026-12-31T05:48:33Z. Parent re-read of `CONSERVATION-R2-UNREAD-AUDIT.md` against saved bodies in `sources/converge-20261230/parent-recheck-r2-unread/`. Fetch window on disk: `fetch-start.txt` `2026-12-31T05:44:04Z`, `fetch-end.txt` `2026-12-31T05:44:27Z`. Original audit left unchanged. `ESTATE-AUDIT.md` left unchanged. `CONSERVATION-REST-R2-AUDIT.md` left unchanged. No git. No clone. No cargo test. CUDA / PTX were not compiled or launched. No new HTTP fetch. Blind lens: claim-binder design files were not read. HTTP 403 is recorded separately from HTTP 404. One-lens evidence, not a Clay verdict.

`CONSERVATION-R2-UNREAD-AUDIT-CHECK.md` was absent before this write.

When a cited path was present in the parent-recheck dir, that saved body was the primary read. Worker cache `conservation-r2-unread/raw/` and earlier r2 cache `bodies-conservation-rest-r2/raw/` were used only for the byte-identity counts named in the audit.

## Parent-recheck inventory `[verified-by-fetch]`

| Item | Count |
|---|---:|
| Files in `parent-recheck-r2-unread/` | 67 |
| Saved bodies | 64 |
| `status.tsv` rows | 64 |
| `status.tsv` HTTP 200 | 64 |
| `status.tsv` HTTP 403 | 0 |
| `status.tsv` HTTP 404 | 0 |
| `status.tsv` byte sizes matching saved bodies | 64 |
| Parent bodies byte-identical to `conservation-r2-unread/raw/` | 64 |
| Parent bodies byte-identical to `bodies-conservation-rest-r2/raw/` | 64 |
| Parent bodies differing from either earlier cache | 0 |

The 67 files are the 64 bodies plus `status.tsv`, `fetch-start.txt`, and `fetch-end.txt`. The 64 `status.tsv` names match the 64 saved bodies. All 64 status rows are HTTP 200. The audit claim that all 64 parent fetches returned HTTP 200, with HTTP 403 **0** and HTTP 404 **0**, matches `status.tsv`.

## Spot cites reconfirmed `[verified-by-fetch]`

- `entropy-conservation-rs/src/hodge_decomposition.rs:10-11` calls the harmonic part “the residual”. Residual `F − G` starts at `:109`. Curl and harmonic split continues through `:143`. `is_conserved` `:157-161` compares finite vector sums within `1e-10`. Test comment `:294` says the components aren’t orthogonal in this algo.
- `conservation-papers/paper1-theory/main.tex:71` is the abstract sentence that names tension-graph Laplacian `L = D - W`. Line 72 is blank. Line 70 is `\begin{abstract}`.
- `conservation-law-rs/src/conserved.rs:1-6` names energy, momentum, and angular momentum. Line 50 is the doc comment `Check energy conservation along a trajectory.` `check_energy` starts at `:51` and records max drift on an `AgentState` trajectory through `:73`. `energy_spread` is `:215-237`.
- `conservation-cli/src/conservation.rs:88-97` names `delta(n)` the “theoretical fleet cancellation residual” and returns `(1/√n)(1 − 3/(2n))`.
- `conservation-spectral-cuda/src/eigen.cu:4` names `dsyevd`. `:42` comments `R: n×n row-major residual matrix`. `:291` comments `R = M (residual matrix for deflation)`.

## Other audit table cites `[verified-by-fetch]`

- `paper1-theory/main.tex:161-166` is the tension-graph Laplacian definition block. Dirichlet energy `aᵀ L a` is `:171-176`. A later `L = D - W` equation sits at `:107-110`.
- `si-conservation-python/src/conservation.rs:20-28` sets `total = γ + η` and `check` true by construction.
- `lau-conservation-engine/src/conservation_law.rs:4` writes `γ + H = C − α·ln(V)`. `expected_total` `:34-44` returns `gamma + h + c - alpha * ln_v`. `verify` is `:48-51`.
- `conservation-spectral-python/.../laplacian.py:51-52` is `L = D - W`.
- `conservation-law/src/violations.rs:21-23` treats an empty component list as a violation.

## Token scan of the 64 parent bodies `[verified-by-fetch]`

Case-insensitive scan of the 64 saved parent bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **0**.

The audit claim of a zero-hit scan for those five tokens matches this scan.

`residual` is present as discrete wording: Hodge leftover in `hodge_decomposition.rs`, fleet `δ(n)` in `conservation-cli` and `conservation-explorer/index.html`, CUDA / Chapel deflation matrices, and a normalized-residual comment in `native-conservation-core/include/conservation_core.h:59`. Those hits sit outside the five-token scan the audit reported as 0.

## Disagreements, unsmoothed

- None on the requested HTTP 200 count, the reconfirmed spot cites, or the zero-hit scan for `Navier` / `Stokes` / `Leray` / `incompressible` / `continuum`.
- Worker SUMMARY cited `paper1-theory/main.tex:72` for the tension-graph Laplacian sentence. Parent line 71 holds that sentence. Parent line 72 is blank. The audit’s correction matches the saved parent body.
- Worker SUMMARY cited `conserved.rs:50-73` for `check_energy`. Parent line 50 is the doc comment. `check_energy` starts at `:51`. The audit’s correction matches the saved parent body.
- Audit residual list names Hodge harmonic leftover, fleet `δ(n)`, and a CUDA deflation matrix. Those three cites match the parent bodies. Other saved bodies also contain the token `residual`, as listed above. The audit did not claim that those three cites exhaust every `residual` hit.

## Limits

- This check re-read the saved parent-recheck bodies. It did not re-fetch GitHub.
- Tests and GPU kernels were not executed.
- The parent 20 from `CONSERVATION-REST-R2-AUDIT.md` were not re-read from this unread set.
- `CONSERVATION-R2-UNREAD-AUDIT.md` was left unchanged.
- `ESTATE-AUDIT.md` was left unchanged.

## Verdict

The 64 saved parent bodies match the audit’s HTTP 200 count, the reconfirmed Hodge / paper1 / `conserved.rs` / `conservation-cli` / `eigen.cu` cites, and the zero-hit scan for `Navier` / `Stokes` / `Leray` / `incompressible` / `continuum`. File count in the parent-recheck directory: **67**. Commit-safe: **yes**, as one-lens evidence beside the unchanged audit.
