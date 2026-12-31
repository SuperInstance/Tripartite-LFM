# SPECTRAL-EXTRA-RECHECK-AUDIT-CHECK — parent re-read of saved spectral-extra bodies

Access UTC: 2026-12-31T06:16:59Z. Parent re-read of `SPECTRAL-EXTRA-RECHECK-AUDIT.md` (80 lines, sha256 `678e09d5ee88ef39cebc12fbd708ac36ff22f0804a8f87a30bdf3cbd10596c64`) against saved caches `sources/converge-20261230/parent-recheck-spectral-extra/` and `sources/converge-20261230/parent-recheck-spectral-extra-live/`. Worker cache `spectral-extra/src/*/Cargo.toml` was opened only for the three Cargo versions the note marks unread and for the three further Cargo names absent from the parent cache. Original note left unchanged. `ESTATE-AUDIT.md` left unchanged. No git. No clone. No cargo test. No new HTTP fetch. Claim-binder design files were not read. HTTP 403 is not HTTP 404. Status 000 is neither. One-lens evidence, not a Clay verdict.

`SPECTRAL-EXTRA-RECHECK-AUDIT-CHECK.md` was absent before this write.

## Status recount `[measured]`

| Ledger | Rows | HTTP 200 | HTTP 404 | HTTP 403 | Status 000 |
|---|---:|---:|---:|---:|---:|
| first-pass `status.tsv` | 76 | 73 | 3 | 0 | 0 |
| live `status.tsv` | 41 | 38 | 3 | 0 | 0 |

First-pass 404 rows: `crate__eigen-system.json`, `crate__lattice-hamiltonian.json`, `pl__lib.rs`. Live 404 rows: `crate_eigen-system.json`, `crate_lattice-hamiltonian.json`, `pl_lib.rs`. Both crates.io 404 bodies are `{"errors":[{"detail":"crate \`…\` does not exist"}]}`. `pl__lib.rs` and live `pl_lib.rs` are the 14-byte body `404: Not Found`.

Fetch markers: first pass `2026-12-31T05:29:04Z`–`05:32:38Z`; live `2026-12-31T05:35:00Z`–`05:35:36Z`. Those match the note windows.

The note does not print a 76-row / 41-row census. The recount above is the parent status ledger for the two cited caches.

## Live / registry `[measured]`

Sixteen first-pass HTML files are present. Each `currentOid` prefix and default branch matches the note table. Prefixes also match worker `spectral-extra/SUMMARY.md`.

Parent Cargo bodies present: `heat-spectral` 0.2.1, `si-spectral-gap` 0.1.0, `eigen-system` 0.1.0, `exact-int-linalg` 0.1.1, `coboundary-core` 0.1.4, `lau-penrose-growth` 0.1.1, `penrose-lattice` 0.1.0, `lattice-hamiltonian` 0.1.0, `weight-lattice` 0.1.1, `bare-lattice` 0.2.3. Those ten versions match the note table and the crates.io max versions.

crates.io max versions for the fourteen published names match the note table. `penrose-lattice` crates.io `repository` is `null`.

Live re-fetch of 35 source and doc bodies: 35 `.rs` / `.md` / `.toml` files under the live cache. Each byte-matches the corresponding first-pass body. `heat-spectral` `HEAD/src/eigen.rs` and `master/src/eigen.rs` byte-match.

Live crates.io JSON for `mpc-certified` and `weight-lattice` is not byte-identical to the first-pass JSON. The differing field is category `crates_cnt` (`16980` vs `16981`, `10708` vs `10709`). Max versions are unchanged. The note claimed byte-match of 35 source and doc bodies, not crate JSON.

## Token scan `[measured]`

Case-insensitive scan of first-pass parent `.rs` / `.md` / `.toml` (44 files) for `navier`, `stokes`, `leray`, and `incompressible`: **0**. The same scan of the 35 live source and doc bodies: **0**.

## Spot cites `[measured]`

Opened cites that match the saved parent bodies:

- `si-spectral-gap` README line 16 is blank. Line 17 is the Cheeger sentence. `src/lib.rs:86-88` is `cheeger_upper_bound` returning `spectral_gap / 2.0`. `spectral_gap` `:52-59` returns `sorted[1].max(0.0)`.
- `lattice-hamiltonian` README `:3`, `:9-10`; `ising.rs:15-24`; `monte_carlo.rs:12-16` stores `temperature: 1.0`; tests `ising.rs:99-100` and `potts.rs:76-77` bind `_e` then assert `e.is_finite()`.
- `bare-lattice` `RESULTS.md:1` and `:3`; Cargo `0.2.3`; CHANGELOG first version heading `## [0.2.3] - 2026-12-30` at line 13; `src/lib.rs:105` is `#![no_std]`.
- `lau-penrose-growth` `src/lib.rs:3-4`; README `:45` `git clone`; `diffraction.rs:105-114`; `penrose.rs:256-258`.
- `coboundary-core` `CONTRACT.md:3` `v0.1.3`; Cargo `0.1.4`; README `:88`; `spectral_gap` `:275-276`.
- `exact-int-linalg` CHANGELOG `:3` `0.1.0`; Cargo `0.1.1`; `src/lib.rs:15` and `:52-55`.
- `weight-lattice` CHANGELOG `:5` `0.1.0`; Cargo `0.1.1`; `RESULTS.md:1` titles `0.1.0`; `RESULTS.md:103-112` still records crates.io 404, GitHub 404, and `Nothing was published.`; `src/lib.rs:69` and `:82`.
- `penrose-lattice` README `:21` is the opening fence; `:22` is the import. Cargo 0.1.0 has no `[lib]` table. `src/main.rs:8-16` is private `struct SubstitutionMatrix`.
- `mpc-certified` README `:5-7`; `src/lib.rs:280`.
- `lll-certified` `src/lib.rs:13-18` and `verify` `:124-158`.
- `info-geometry-cert` README `:51`; `ProjectionCert` `:301-312`; `pythagorean_residual` `:319-321`.
- `heat-spectral` `src/eigen.rs:6` `MAX_NODES = 1000`; `:72-79` disconnected / `NoConvergence`.
- `eigen-system` README `:3`; `src/lib.rs:22-25`; `src/qr.rs:57`.
- `lau-harmonic-analysis` `verify_parseval` `:114-118`.

## Note NS-residual verdict, quoted

> No parent-fetched body in this set certifies a Navier–Stokes residual. Case-insensitive scan of parent-fetched `.rs` / `.md` / `.toml` for `navier`, `stokes`, `leray`, and `incompressible`: **0**.

This re-read of the saved parent `.rs` / `.md` / `.toml` bodies agrees with that NS-residual verdict.

## Disagreements, unsmoothed

- The live/registry table lists GitHub Cargo `0.1.0` for `lll-certified`, `mpc-certified`, and `info-geometry-cert`. `parent-recheck-spectral-extra/` holds `lll__lib.rs`, `mpc__lib.rs`, `mpc__README.md`, `ig__lib.rs`, and `ig__README.md`. It holds no Cargo.toml body for those three names. Worker `spectral-extra/src/{lll-certified,mpc-certified,info-geometry-cert}/Cargo.toml` versions are `0.1.0`.
- The gaps section says this parent pass did not re-fetch Cargo bodies for `spectral-transport`, `phi-address`, and `lau-harmonic-analysis`. Those three Cargo bodies are also absent from the parent cache. Worker Cargo versions for those three names are `0.1.0`, `0.2.0`, and `0.2.3`, matching the crates.io column. The table marks those three GitHub Cargo cells `unread this parent source pass`.
- Parent cache Cargo bodies: 10. Sixteen names minus the three gap-named unread Cargo bodies would be 13. The three extra missing Cargo bodies are `lll-certified`, `mpc-certified`, and `info-geometry-cert`.
- The verdict sentence says the other fourteen crates.io max versions match the fetched GitHub Cargo versions. Six of those sixteen GitHub Cargo bodies are absent from the parent cache.
- The note labels sections `[verified-by-fetch]`. This check uses `[measured]`.

Holds: sixteen HTML 200 pages, oid prefixes, and default branches; crates.io 404 for `eigen-system` and `lattice-hamiltonian`; fourteen crates.io max versions; live 35 source/doc byte-match; `penrose-lattice` `src/lib.rs` HTTP 404 on both passes; opened sharp cites; Cheeger line 17 already recorded in the note; token-scan zeros; NS-residual verdict.

## Verdict

Saved parent bodies match the HTML table, the crates.io 404 pair, the live 35-body byte-match, the opened sharp cites, the token-scan zeros, and the quoted NS-residual verdict. The six missing parent Cargo bodies, including three names the gaps section does not list, stay unsmoothed. The original note was not edited.

commit-safe: no
