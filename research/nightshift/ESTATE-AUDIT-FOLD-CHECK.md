# ESTATE-AUDIT-FOLD-CHECK

Access: 2026-12-31T05:11Z. Parent re-read of `ESTATE-AUDIT-FOLD.md` against `ESTATE-AUDIT.md`, the named CHECK files, and a live re-fetch of four crate versions. Original fold left unchanged. `ESTATE-AUDIT.md` left unchanged. Not a Clay verdict.

## Matched `[measured]`

- `ESTATE-AUDIT.md` is 256 lines. Line 256 ends `Tests were not re-run.` and contains the Hodge verdict that no fetched Hodge crate certifies a continuum operator or a Navier–Stokes residual.
- Line 20, line 58, and line 95 still print `e-process` GitHub Cargo 0.1.3 beside crates.io 0.1.4.
- Line 16 and line 59 print `honest-core` 0.1.2. Line 142 prints `deadband-link` 0.1.3 vs 0.1.4. Line 109 and line 111 print `lean-export-index` 0.1.5 vs 0.1.6.
- Line 173 says no audited crate in the landed notes certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement.
- Line 252 contains `Search returned 20 of 204`.
- Live re-fetch at 2026-12-31T05:11Z, saved under `sources/estate-fold-recheck-20261231/`: GitHub HEAD and crates.io both HTTP 200. `e-process` GitHub `version = "0.1.4"`, crates.io max 0.1.4. `honest-core` both 0.1.2. `deadband-link` GitHub 0.1.3, crates.io 0.1.4. `lean-export-index` GitHub 0.1.5, crates.io 0.1.6. The fold’s version table matches this re-fetch. The e-process GitHub 0.1.3 print in `ESTATE-AUDIT.md` stays unsmoothed beside live GitHub 0.1.4.
- Named CHECK files exist for hodge-crates-r2, Hodge bodies, numerical bodies, tree remain, lattice-40, conservation-search-rest audit, lattice remaining, lattice remaining r2, remain families, conservation open, late recheck, conservation search-rest body audit, and hodge-crates.
- These later notes exist and have no `*-CHECK.md` beside them: MOTION-EXTRA, LEAN-EXTRA, CERTIFIED-EXTRA, SPECTRAL-EXTRA, HODGE-EXTRA, FLUIDS-EXTRA, CUDA-METAL-EXTRA, HODGE-REMAIN, CONTINUUM-LANG, LATTICE-REMAIN, RUNTIME-CUDA-REMAIN, and `sources/audit-conservation-spectral-r3.md`.
- Spot-checked verdict sentences match the named notes: hodge-crates-r2 line 170; HODGE-BODIES line 9; NUMERICAL-BODIES line 9; TREE-REMAIN line 9.
- Conservation coverage sentence holds: 20 first-page plus 58 rest is not a 204 census.
- `charter.py:74` multiplies by `self.permeability` as well as `(1 - self.nu * 0.1)`. `laplacian.cu:24-42` is the CSR host copy. Those two late-recheck cite nuances are real.

## Disagreements, unsmoothed

- Fold line 81 says `LATE-RECHECK-AUDIT-CHECK.md` records that most cites hold and that two cites stay unsmoothed: permeability, and CSR copies at `laplacian.cu:24-42`. The late-recheck check file written before this fold check did not contain those sentences. The cite nuances are real against the saved bodies. The fold’s description of that check file did not match the check text on disk at this read. The late-recheck check was then updated to record the two cites. The fold file was left unchanged.
- Extra-note verdict sentences in the fold’s unchecked table were not re-quoted line by line in this parent pass. Those rows stay landed-but-not-parent-checked, as the fold says.
- Pass-2 conservation-rest bodies were still not re-read for an NS residual in this check.

## Verdict

`ESTATE-AUDIT-FOLD.md` may be committed as a named addendum. It does not rewrite `ESTATE-AUDIT.md`. The e-process GitHub 0.1.3 print remains beside live GitHub 0.1.4. No read certificate-family note in the checked set certifies a continuum NS residual.
