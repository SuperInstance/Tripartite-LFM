# ESTATE-AUDIT-FOLD-r2 — later notes omitted by ESTATE-AUDIT.md and ESTATE-AUDIT-FOLD.md

Access date: 2026-12-30. Lane: grok2. Fold write window: 2026-12-31T06:07Z–06:10Z. Method: re-read `ESTATE-AUDIT.md`, `ESTATE-AUDIT-FOLD.md`, and the later named grok2 notes on disk. No live fetch. No clone. No git. No `cargo test`. No README edits. `ESTATE-AUDIT.md` was left unchanged. `ESTATE-AUDIT-FOLD.md` was left unchanged. Blind lens: claim-binder `DESIGN.md` and other claim-binder design files were not read. Labels: `[measured]` for files re-read this write; `[inferred]` where a note’s own verdict is carried forward; `[unverified]` where a later note left a body unread. One-lens evidence, not a Clay verdict.

`ESTATE-AUDIT-FOLD-r2.md` was absent at write time, so this is the r2 path.

## ESTATE-AUDIT.md and ESTATE-AUDIT-FOLD.md as re-read `[measured]`

`ESTATE-AUDIT.md` is **256** lines. Line 20, line 58, and line 95 still print `e-process` GitHub Cargo **0.1.3** beside crates.io **0.1.4**. Line 173 still says no audited crate in the landed notes certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. Line 252 still records “Search returned 20 of 204”.

`ESTATE-AUDIT-FOLD.md` is **138** lines. Its last fold window was 2026-12-31T05:08Z–05:10Z. That file already records live `e-process` GitHub HEAD Cargo **0.1.4** beside the estate-audit GitHub **0.1.3** print, and it already folds the notes that had landed by that window.

`ESTATE-AUDIT-FOLD-CHECK.md` (27 lines) landed after the first fold. Its verdict: the first fold may be committed as a named addendum; the e-process GitHub 0.1.3 print remains beside live GitHub 0.1.4; no read certificate-family note in the checked set certifies a continuum NS residual.

This r2 fold covers named notes that landed after `ESTATE-AUDIT-FOLD.md` and that both `ESTATE-AUDIT.md` and `ESTATE-AUDIT-FOLD.md` still omit. Two later check files that the first fold already named are re-read here because their on-disk text is later than that fold: `LATE-RECHECK-AUDIT-CHECK.md` and `sources/audit-conservation-search-rest-CHECK.md`.

## e-process disagreement, left unsmoothed `[measured]`

`ESTATE-AUDIT.md` line 20 still prints:

> `| `e-process` | GitHub Cargo 0.1.3; crates.io 0.1.4 | e-values, betting, confidence sequences, Ville threshold | `f64`, host `std` | peek-safe residual monitor after a numeric residual exists |`

`ESTATE-AUDIT.md` line 58 still prints:

> `- `e-process` GitHub HEAD Cargo is 0.1.3; crates.io max is 0.1.4 published 2026-12-29T10:07:52Z.`

`ESTATE-AUDIT.md` line 95 still prints:

> `- e-process GitHub Cargo remains 0.1.3; crates.io max remains 0.1.4. GitHub HEAD lacks the published 0.1.4 `ln_1p` guard.`

Later landed findings of GitHub **0.1.4**, left beside those prints:

- `ESTATE-AUDIT-FOLD.md` lines 29 and 48: live GitHub HEAD `Cargo.toml` this fold write is `version = "0.1.4"`; live crates.io max is `0.1.4`.
- `ESTATE-AUDIT-FOLD-CHECK.md` line 12: live re-fetch at 2026-12-31T05:11Z, saved under `sources/estate-fold-recheck-20261231/`: `e-process` GitHub `version = "0.1.4"`, crates.io max 0.1.4.
- Landed `sources/estate-fold-recheck-20261231/e-process-Cargo.toml:3`: `version = "0.1.4"`.
- Landed `sources/audit/src/e-process/Cargo.toml:3`: `version = "0.1.4"`.

Older landed copies still print `version = "0.1.3"`, including `sources/converge-20261230/enclosure-recheck/src/e-process/Cargo.toml` and `sources/repos/e-process/Cargo.toml`. Those older copies sit beside the later 0.1.4 Cargo files. This fold does not rewrite `ESTATE-AUDIT.md`. The estate-audit GitHub 0.1.3 print and the later live GitHub 0.1.4 finding remain unsmoothed.

No later named note in this r2 set re-fetched `e-process`. The version claim is settled from the landed fold, fold-check, and Cargo files above. No live fetch was made.

## Later named notes `[measured]`

Each row is a named note that `ESTATE-AUDIT.md` and `ESTATE-AUDIT-FOLD.md` still omit, or a later check text those files did not hold. Verdict is the note’s own NS-residual sentence. CHECK / commit-safe is the sibling check present at this write. If a CHECK says commit-safe no, that no is recorded on the note row and again in the commit-safe-no section.

Notes folded this write: **59**.

### Fold-adjacent checks that landed after the first fold

| Path | Lines | Note’s own NS-residual verdict | Check / commit-safe |
|---|---:|---|---|
| `LATE-RECHECK-AUDIT-CHECK.md` | 29 | None of these trees is a 3D Navier–Stokes solver or an NS residual certificate. | This is the check. Current text records the permeability and CSR-copy cites. The first fold-check said an earlier text of this file lacked those sentences. |
| `ESTATE-AUDIT-FOLD-CHECK.md` | 27 | No read certificate-family note in the checked set certifies a continuum NS residual. | This is the check of the first fold. |
| `sources/audit-conservation-search-rest-CHECK.md` | 169 | Pass-1 grep of landed README and source bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: 0 hits. | Commit-safe: **yes**, as pass-1 evidence of the 58 names. Current file header: a prior CHECK at this path (mtime 2026-12-31T05:09:24Z) was archived before this 05:15Z write. |

### Lattice, func-analysis / Hodge remain, relam, DSP, spectral

| Path | Lines | Note’s own NS-residual verdict | Check / commit-safe |
|---|---:|---|---|
| `LATTICE40-RECHECK-AUDIT.md` | 55 | None of these trees certifies a continuum operator or a Navier–Stokes residual. Closest fluid objects remain `cfd-rs` and `lau-fluid-dynamics`: 1D Burgers plus 2D projection. | `LATTICE40-RECHECK-AUDIT-CHECK.md` (30): cites mostly hold; none of these re-fetched trees certifies a continuum operator or a Navier–Stokes residual. Off-by-one cites stay unsmoothed. No commit-safe no. |
| `FUNC-ANALYSIS-REMAIN-AUDIT.md` | 104 | No fetched body is a continuum operator certificate, a Leray projection, or an NS residual certificate. `func-analysis` is a finite-dimensional `nalgebra` stand-in. | `FUNC-ANALYSIS-REMAIN-AUDIT-CHECK.md` (59): **commit-safe: no**. That check re-read a 46-line original that is no longer the file at this path. |
| `FUNC-ANALYSIS-REMAIN-AUDIT-r2.md` | 104 | Same verdict text as `FUNC-ANALYSIS-REMAIN-AUDIT.md`. The two files are byte-identical on this read. | `FUNC-ANALYSIS-REMAIN-AUDIT-CHECK-r2.md` (89): **commit-safe: no**. |
| `RELAM-EXPERIMENTS-AUDIT.md` | 185 | The only PDE in this tree is 1D periodic Kuramoto–Sivashinsky. None of the fetched files is a 3D Navier–Stokes solver or a residual certificate. | absent; landed-but-not-parent-checked |
| `DSP-BODIES-AUDIT.md` | 66 | None certifies a continuum operator or an NS residual. | `DSP-BODIES-AUDIT-CHECK.md` (34): commit-safe yes. |
| `DSP-BODIES-AUDIT-r2.md` | 83 | No saved DSP body read this pass certifies a continuum operator. No saved DSP body read this pass is a Navier–Stokes residual certificate. | `DSP-BODIES-AUDIT-r2-CHECK.md` (83): commit-safe yes. SUMMARY mismatches in items 4 and 5 stand beside that yes. |
| `SPECTRAL-EXTRA-BODIES-AUDIT.md` | 158 | No landed spectral-extra body certifies a continuum operator. No landed spectral-extra body certifies a Navier–Stokes residual. | `SPECTRAL-EXTRA-BODIES-AUDIT-CHECK.md` (204): commit-safe yes. The original audit’s README.md:16 cite remains unsmoothed. |
| `SPECTRAL-EXTRA-RECHECK-AUDIT.md` | 80 | No parent-fetched body in this set certifies a Navier–Stokes residual. | absent; landed-but-not-parent-checked |
| `sources/audit-lattice-remaining-r3.md` | 105 | None of the 40 fetched remaining names certifies a continuum operator or an NS residual. | `sources/audit-lattice-remaining-r3-CHECK.md` (98): **commit-safe: no**. `sources/audit-lattice-remaining-r3-CHECK-VERIFY.md` (42): **commit-safe: no**. |
| `sources/audit-lattice-remaining-r4.md` | 165 | No remaining lattice search hit fetched in this pass certifies a continuum operator or a Navier–Stokes residual. | `sources/audit-lattice-remaining-r4-CHECK.md` (91): commit-safe **yes**. Cite disagreements stay unsmoothed. |

r3 versus r4 on the same fluid bodies, left unsmoothed: r3 line 15 says fetched `src/navier_stokes.rs` stores **collocated** `u`, `v`, and `pressure`. r4 line 160 says `cfd-rs` comments say “staggered grid”; the fetched arrays are collocated length-`nx * ny` vectors. The r3 check records that saved comments say staggered and that neither saved `navier_stokes.rs` contains `collocated`.

### Conservation rest, remain, beyond-58

| Path | Lines | Note’s own NS-residual verdict | Check / commit-safe |
|---|---:|---|---|
| `CONSERVATION-REST-RECHECK-AUDIT.md` | 53 | None certifies a continuum conservation law or an NS residual. | `CONSERVATION-REST-RECHECK-AUDIT-CHECK.md` (74): **Commit-safe: no.** |
| `CONSERVATION-SEARCH-REMAIN.md` | 288 | No landed README in this remaining set certifies a continuum conservation law or a Navier–Stokes residual. README-only. Live `total_count` 205; remaining 125. | `CONSERVATION-SEARCH-REMAIN-CHECK.md` (43): commit-safe **yes**, as README evidence. Nested README and four tree listings stay on the check. |
| `CONSERVATION-BODIES-LATE.md` | 87 | None of the 26 names read here certifies a Navier–Stokes residual, a Leray projection, an incompressible-flow solve, or a continuum conservation law. | `CONSERVATION-BODIES-LATE-CHECK.md` (100): **Commit-safe: no.** `CONSERVATION-BODIES-LATE-CHECK-VERIFY.md` (117): **Commit-safe: no.** |
| `CONSERVATION-REST-R2-AUDIT.md` | 83 | No re-fetched r2 body read this pass certifies a continuum conservation law. No re-fetched r2 body read this pass certifies an NS residual. | `CONSERVATION-REST-R2-AUDIT-CHECK.md` (83): commit-safe yes. |
| `CONSERVATION-SEARCH-BEYOND58.md` | 253 | No landed README in the 117-name set certifies a continuum conservation law or a Navier–Stokes residual. README evidence. | `CONSERVATION-SEARCH-BEYOND58-CHECK.md` (33): commit-safe **yes**, as README evidence. Covered-set cut 80/125 versus 88/117 stays unsmoothed. |
| `CONSERVATION-SEARCH-REMAIN-AUDIT.md` | 201 | No fetched body in this remaining 125-name set certifies a continuum conservation law or a Navier–Stokes residual. | `CONSERVATION-SEARCH-REMAIN-AUDIT-CHECK.md` (109): commit-safe **Yes**. Extra2 end-marker and `governor.ts` log gaps stay on the check. |
| `CONSERVATION-BEYOND58-SOURCE-AUDIT.md` | 36 | None certifies a continuum conservation law or a Navier–Stokes residual. | `CONSERVATION-BEYOND58-SOURCE-AUDIT-CHECK.md` (52): commit-safe yes. Cite disagreements stay unsmoothed. |
| `CONSERVATION-BEYOND58-BODIES.md` | 466 | Zero landed beyond58 source bodies certify a continuum operator or a Navier–Stokes residual. Old cache: 115 of 117 names have a source body; two names README-only. | `CONSERVATION-BEYOND58-BODIES-CHECK.md` (35): commit-safe yes. |
| `CONSERVATION-REST-FILL-AUDIT.md` | 52 | None of the 32 parent-fetched bodies certifies a continuum conservation law or a Navier–Stokes residual. | `CONSERVATION-REST-FILL-AUDIT-CHECK.md` (25): commit-safe yes. |
| `CONSERVATION-REST-SOURCE-RECOUNT.md` | 469 | No landed `conservation-search-rest` body read or grepped this pass certifies a continuum Navier–Stokes residual. Status census 864 = 718 + 146. | `CONSERVATION-REST-SOURCE-RECOUNT-CHECK.md` (162): **commit-safe: no.** `main.tex:72` cite points at a blank line. |
| `CONSERVATION-R2-UNREAD-AUDIT.md` | 42 | None of the 64 parent-fetched unread bodies certifies a continuum operator or a Navier–Stokes residual. | `CONSERVATION-R2-UNREAD-AUDIT-CHECK.md` (67): commit-safe **yes**. |
| `sources/audit-conservation-search-rest-r2.md` | 207 | None of the 58 newly fetched conservation search hits certifies a continuum conservation law or a Navier–Stokes residual. Search pages record `total_count` 204; remaining unfetched 124. | `sources/audit-conservation-search-rest-r2-CHECK.md` (114): commit-safe **yes**. 204-versus-205 stays unsmoothed. `sources/audit-conservation-search-rest-r2-CHECK-VERIFY.md` (22): **commit-safe: no** for treating the check’s status-file census as matched. |
| `CONSERVATION-BEYOND58-BODIES-RECHECK-AUDIT.md` | 74 | No parent-fetched sharp body certifies a continuum Navier–Stokes residual. | absent; landed-but-not-parent-checked |
| `CONSERVATION-BEYOND58-BODIES-R2.md` | 274 | No landed body in `beyond58-bodies/` certifies a continuum Navier–Stokes residual. | `CONSERVATION-BEYOND58-BODIES-R2-CHECK.md` (184): **Commit-safe: yes.** Census disagreements recorded on that check stay unsmoothed; see the dedicated section below. |

### Metal, lattice siblings, fleet-math, leftover estate

| Path | Lines | Note’s own NS-residual verdict | Check / commit-safe |
|---|---:|---|---|
| `ESTATE-UNREAD-REMAIN-AUDIT.md` | 48 | None of the 55 parent-fetched leftover bodies is a 3D Navier–Stokes solver or an NS residual certificate. | `ESTATE-UNREAD-REMAIN-AUDIT-CHECK.md` (76): commit-safe **yes**. |
| `METAL-LATTICE-AUDIT.md` | 266 | None implements 3D incompressible Navier–Stokes on \(\mathbb{R}^3\) or \(\mathbb{T}^3\). NS-consumable: **no**. | `METAL-LATTICE-AUDIT-CHECK.md` (110): **commit-safe: no**. NS-consumable remains no. |
| `METAL-LATTICE-SIBLING-AUDIT.md` | 157 | None of the 61 sibling names certifies a continuum operator or a Navier–Stokes residual. The only NS objects in the 61 are discrete `f64` teaching solvers `lau-fluid-dynamics` and `cfd-rs`. | `METAL-LATTICE-SIBLING-AUDIT-CHECK.md` (151): **commit-safe: no**. |
| `FLEET-MATH-REMAIN-AUDIT.md` | 53 | None of the six parent raw bodies states a Navier–Stokes equation or an NS residual formula. Continuum hits are 2-D U(1) Yang–Mills lattice language. | absent; landed-but-not-parent-checked |
| `RELAM-REMAIN-AUDIT.md` | 56 | No parent-fetched leftover body is a 3D Navier–Stokes solver. The live PDE stepper is 1-D periodic Kuramoto–Sivashinsky in `sims/ks.py`. | absent; landed-but-not-parent-checked |

No later named `HODGE-*.md` file landed after the first fold. The Hodge / functional-analysis remain that the first fold left unread is `FUNC-ANALYSIS-REMAIN-AUDIT.md` and its r2 copy. DSP and spectral later notes are the `DSP-BODIES-*` and `SPECTRAL-EXTRA-*` rows above.

## Metal sibling check commit-safe no, left unsmoothed `[measured]`

`METAL-LATTICE-SIBLING-AUDIT.md` line 9: none of the 61 sibling names certifies a continuum operator or a Navier–Stokes residual.

`METAL-LATTICE-SIBLING-AUDIT-CHECK.md` line 110: no opened body certifies a continuum operator or a Navier–Stokes residual.

The same check, line 151, prints:

> `commit-safe: no`

The check’s unsmoothed disagreements include: `splat-room` tree is not markdown-only; later `cfd-rs` `navier_stokes.rs` copy fetched 05:14:12Z has a rewritten header; `hnf-lattice` / `penrose-lattice` / `metal-profile` cite ranges; missing `flux-isa-thor` tree body; remain-cache modules listed as unread; first-window sibling HTTP 403s that the note’s live-r2 table does not mention. Those disagreements stay on the check. This fold does not upgrade the sibling note to commit-safe.

`METAL-LATTICE-AUDIT-CHECK.md` line 110 also prints `commit-safe: no`. That metal-lattice check is a separate no. It is recorded here and is not merged into the sibling no.

## Beyond58 r2 census disagreements, left unsmoothed `[measured]`

`CONSERVATION-BEYOND58-BODIES-R2.md` line 243: no landed body in `beyond58-bodies/` certifies a continuum Navier–Stokes residual.

`CONSERVATION-BEYOND58-BODIES-R2-CHECK.md` line 184: `Commit-safe: yes.`

The same check records census disagreements that this fold does not smooth:

1. Census manifests row is 74 (`Cargo.toml` 69 + `pyproject.toml` 5). Path-aware count, including nested `token-wavelet/token-wavelet__Cargo.toml`, is 75. Other implementing files would then be 154 rather than 155. 74 + 6 + 155 = 235 and 75 + 6 + 154 = 235.
2. Census sentence that the log records real `__init__.py` paths as HTTP 200, then later corrupted `//init/.py` paths as HTTP 404, does not hold for every name. For `cognitive-ecology` `src/ecology/__init__.py`, corrupt HTTP 404 precedes the real HTTP 200. The four current sidecars still read 200. The `05:46:42Z` rewrite remains absent from the log.
3. Census “other implementing files” 155 equals 235 − 74 − 6 under the exact-basename manifest count. Under the path-aware count the remainder is 154.

The r2 census itself also records, and the check re-reads, disagreements against the committed old cache `conservation-search-beyond58/`:

- crates.io extra name: old cache `conservation-sheaf-flow` HTTP 200; this cache `si-exocortex` HTTP 200.
- Raw `*.status`: old 645 = 322 + 323; this cache 681 = 348 + 333.
- Names with ≥1 source body: old 115; this cache 117.
- README-only names: old `conservation-law-demo`, `hermit-crab`; this cache none.
- Landed source bodies: old 209; this cache 235.
- Fetch-log lines / sha256: old 1029 / `8735262d…93f5d`; this cache 1503 / `3428199d…060f`.
- Fetch-end marker: old 2026-12-31T05:29:42Z; this cache log end 05:45:45Z and `fetch-end.txt` 05:48:22Z.
- Parent listing 779 = 363 + 416 does not match the current cache 805 = 388 + 417. The r2 census reconstructs 779 from `fetch-index.json` 655 raw + 124 crate status files. The check found no separate landed grok2 markdown besides the census that states 779 = 363 + 416. The parent listing as a saved file is `[unverified]` on that check.

NS / continuum grep of landed raw bodies: 0 on both caches. Continuum NS residual certified: no on both caches. Those agreements do not erase the census disagreements above.

## Other checks that say commit-safe no `[measured]`

These nos stay on their own checks. They are not smoothed into a single estate commit.

- `FUNC-ANALYSIS-REMAIN-AUDIT-CHECK.md` line 59: `Commit-safe: no.`
- `FUNC-ANALYSIS-REMAIN-AUDIT-CHECK-r2.md` line 89: `Commit-safe: no.`
- `CONSERVATION-REST-RECHECK-AUDIT-CHECK.md` line 72: `Commit-safe: no.`
- `CONSERVATION-BODIES-LATE-CHECK.md` line 98: `Commit-safe: no.`
- `CONSERVATION-BODIES-LATE-CHECK-VERIFY.md` line 97: `Commit-safe: no.`
- `CONSERVATION-REST-SOURCE-RECOUNT-CHECK.md` line 160: `**no.**`
- `sources/audit-lattice-remaining-r3-CHECK.md` line 96: `**no.**`
- `sources/audit-lattice-remaining-r3-CHECK-VERIFY.md` line 40: `**no.**`
- `sources/audit-conservation-search-rest-r2-CHECK-VERIFY.md` line 22: `**no**` for treating the check’s status-file census as matched. The r2 check itself printed commit-safe yes. Those two prints sit beside each other.
- `METAL-LATTICE-AUDIT-CHECK.md` line 110: `commit-safe: no`
- `METAL-LATTICE-SIBLING-AUDIT-CHECK.md` line 151: `commit-safe: no`

## Conservation search coverage after the later notes `[measured]`

`ESTATE-AUDIT.md` line 252 still records 20 of 204.

`ESTATE-AUDIT-FOLD.md` recorded 20 first-page + 58 rest is not a 204 census.

Later notes now on disk:

- `sources/audit-conservation-search-rest-r2.md` still reports `total_count` 204 and remaining unfetched 124.
- `CONSERVATION-SEARCH-REMAIN.md` records live `total_count` **205**, covered 80, remaining **125**.
- `CONSERVATION-SEARCH-BEYOND58.md` is the 117-name README census of names outside an 88-name covered cut. Its check leaves the 80/125 versus 88/117 cut unsmoothed.
- `CONSERVATION-SEARCH-REMAIN-AUDIT.md` opened the remaining 125 names, including source where a body was available.
- `CONSERVATION-BEYOND58-BODIES.md` grepped the old 117-name source cache.
- `CONSERVATION-BEYOND58-BODIES-R2.md` grepped the later `beyond58-bodies/` cache.

204 versus 205, remaining 124 versus 125, and covered 80 versus 88 stay unsmoothed. Later README and source greps of the opened names still report no continuum NS residual. Unlanded modules named in the beyond-58 gaps stay `[unverified]`.

## Continuum NS residual `[measured]`

No folded later note certifies a continuum NS residual.

The later notes re-read for this fold say the same thing in their own verdicts: graph λ₂ residuals stay graph-scoped; DSP bodies are finite 1-D transforms; `func-analysis` is a finite `nalgebra` stand-in; `relam` is 1-D Kuramoto–Sivashinsky; metal named-14 and the 61 siblings are GPU / MCU / lattice / host math, with the only NS objects remaining the discrete 1D/2D teaching solvers; conservation remain / rest / beyond-58 bodies are ledgers, budgets, graph scores, or finite Noether / symplectic steps. README claims stay README claims. This fold does not upgrade those claims to certificates.

`lau-bridge-pattern-math/src/pde.rs` is HTTP 404 on the r2 beyond-58 cache. Whether an unlanded PDE module contains a continuum operator is `[unverified]` on that census. An unread 404 path is not treated here as a certificate.

## Gaps

- `ESTATE-AUDIT.md` was not edited. It remains 256 lines and still prints `e-process` GitHub Cargo 0.1.3.
- `ESTATE-AUDIT-FOLD.md` was not edited. It remains 138 lines.
- Tests were not re-run. GPU / PTX / CUDA / OpenCL kernels named in the later notes were not compiled or run.
- `RELAM-EXPERIMENTS-AUDIT.md`, `SPECTRAL-EXTRA-RECHECK-AUDIT.md`, `CONSERVATION-BEYOND58-BODIES-RECHECK-AUDIT.md`, `FLEET-MATH-REMAIN-AUDIT.md`, and `RELAM-REMAIN-AUDIT.md` have no sibling CHECK file at this write.
- `FUNC-ANALYSIS-REMAIN-AUDIT.md` and `FUNC-ANALYSIS-REMAIN-AUDIT-r2.md` are byte-identical. The first func-analysis check re-read a 46-line original that is no longer at that path.
- Conservation search coverage remains split across 204 / 205 and 80 / 88 covered cuts.
- This file is a named fold addendum. It does not rewrite `ESTATE-AUDIT.md`.

## Closing verdict

No folded later note certifies a continuum NS residual.
