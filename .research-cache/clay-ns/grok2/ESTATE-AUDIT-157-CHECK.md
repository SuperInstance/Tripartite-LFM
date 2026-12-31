# ESTATE-AUDIT-157-CHECK — parent re-read of the 157-line estate synthesis

Parent-check UTC: 2026-12-31T06:54Z. Live cache file: `ESTATE-AUDIT.md`, 157 lines, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`, mtime `2026-12-31T06:52:36Z`. Earlier texts stay archived: 256-line `ESTATE-AUDIT-pre-converge.md` sha256 `011c427a7c9c4f6849c40f98c7084dbd2e64904db10a1d51e126d66ef1d18e73`; 149-line `ESTATE-AUDIT-149.md` sha256 `df22c8b2a7a38e3809f3d3f5fb62621e898d02fca0dbe205b168aee00f13b67d`; 153-line archive `/home/proart/tmp-archive/estate-audit-rewrites-20261231/ESTATE-AUDIT-153.md` sha256 `e21ebdc055c621d2842081ac1f5920736907686c7f5a44ef5a29d29478e12a0d`. `ESTATE-AUDIT-CHECK.md` reviewed the 149-line file. `ESTATE-AUDIT-153-CHECK.md` reviewed the 153-line file. This check reviews the 157-line replacement. The synthesis was not edited. No git. No cargo test. Claim-binder design files were not read. One-lens evidence, not a Clay verdict.

`ESTATE-AUDIT-157-CHECK.md` was absent before this write.

## Matched `[measured]`

- Turn-97 summary clocks, six HEADs, and six version lines still match the synthesis table. Those rows were re-read for the 153-line check and the 157-line table is the same six rows.
- Line 97 and line 118 now record the lattice-remain `quilt_id.py` cite split. Landed `sources/converge-20261230/lattice-estate-remain/bodies/quilt-id/quilt_id.py:8` is blank. Line 9 is `The address is a 5-tuple of integers in the sum-zero lattice L (not Z^5),`. Line 13 is `So we work in L = {n ∈ Z^5 : n_0+...+n_4 = 0}.`
- Line 151 now says both later CHECK files say commit-safe no. Those CHECK files exist.
- Closing verdict still says no audited estate crate certifies a continuum Navier–Stokes residual, and live `e-process` is 0.1.4 and live `phi-lattice` is 0.6.4.

## Cite miss that remains

Line 122 still cites `cfd-rs` `src/navier_stokes.rs:5` and `:124` for staggered-grid comments, arrays at `:156-160`, and `lau-fluid-dynamics` arrays at `:147-151`.

Landed `sources/audit/src/cfd-rs/src/navier_stokes.rs:5` is blank. Line 122 is the staggered-grid comment. Line 124 is the projection-method comment. Line 154 is `let n = nx * ny;`. Lines 156-158 are the three `DVector::zeros(n)` allocations.

Landed `sources/audit/src/lau-fluid-dynamics/src/navier_stokes.rs:147` is `let n = nx * ny;`. Lines 149-151 are the three `DVector::zeros(n)` allocations. Line 115 is the staggered-grid comment.

The discrete 2D stepper reading still holds. The line cites do not.

## Clock splits left unsmoothed

- `CONTINUUM-RUNTIME-FAMILY-AUDIT-CHECK.md` recorded live `ESTATE-AUDIT.md` at its write as 153 lines, sha256 `cbc26476a212c49d5e45fadcd6218721296127c230f4dcef73e09e840ad300eb`, mtime `2026-12-31T06:51:58Z`. This check's live file is 157 lines, sha256 `835ba08a…`, mtime `2026-12-31T06:52:36Z`. The `cbc26476` bytes were not re-opened here.
- The 153-line check's sibling-CHECK absence finding applied to the 153-line text. The 157-line text replaced that absence sentence.

## Verdict

Turn-97 rows and the quilt_id cite correction match the landed bodies. The `cfd-rs` and `lau-fluid-dynamics` line cites on line 122 do not. Commit-safe: **no**. The 157-line file was not rewritten. Not a Clay verdict.
