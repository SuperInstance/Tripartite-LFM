# LATTICE-ESTATE-REMAIN-AUDIT-CHECK — parent re-read of the lattice / phi remain audit

Parent-check UTC: **2026-12-31T06:45Z**. Original: `LATTICE-ESTATE-REMAIN-AUDIT.md` (361 lines, sha256 `ebdd8c0993d9db173ed4c740e5b50383d690d026fd6f04203f4564ab80bfa1c0`, 23,908 bytes). Original left unchanged. `ESTATE-AUDIT.md` left unchanged (256 lines, sha256 `011c427a7c9c4f6849c40f98c7084dbd2e64904db10a1d51e126d66ef1d18e73`). Cache: `sources/converge-20261230/lattice-estate-remain/`. Claim-binder design files were not read. No git. No clone. No cargo test. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 000 is neither. HTTP 409 is neither. One-lens evidence, not a Clay verdict.

`LATTICE-ESTATE-REMAIN-AUDIT-CHECK.md` was absent before this write.

## Matched `[measured]`

- Status files under the cache: **137**. First-line codes: 102 × `200`, 33 × `404`, 2 × `409`. HTTP 403: 0. Status 000: 0.
- Directory split matches the note: `search/` 14 × 200; `repo-list/` 57 × 200; `repos/` 9 × 200 and 1 × 409; `trees/` 4 × 200 and 1 × 409; `crates/` 1 × 200 and 4 × 404; `dead/` 17 × 404; `bodies/` 17 × 200 and 12 × 404.
- The 33 HTTP 404 rows are 17 dead repo lookups, 12 `privox` raw-path misses, and 4 crates.io misses. The two HTTP 409 rows are `privox` HEAD and `privox` tree. `privox` repo lookup is HTTP 200. HEAD body is `Git Repository is empty.` / status 409.
- Live unread names and HEAD shas match the note: `quilt-id` `3a13c1f4c69c2aad9b07cf329cce17cc4040131b`; `plato-room-phi` `3bc3b65fbeb665838c343879c33a5b56d8814767`; `fleet-consciousness` `4f86299eb2ad4baf9eacc138197d181a2651fd49`; `failure-detector` `dfb9e7ed7b2e2f209ffc803126af0c87faa8e7d2`. Default branch, language, and `pushed_at` match the live metadata table.
- Recursive trees: `quilt-id` 3 blobs, `plato-room-phi` 7, `fleet-consciousness` 6, `failure-detector` 8, all `truncated: false`. `privox` tree body is the empty-repository 409.
- Search totals match: lattice 60; lattice in:name 21; covering 1 (`root-lattices`); covering in:name 0; covering-radius 1; phi 7 with names `quilt-id`, `phi-address`, `phi-lattice`, `privox`, `plato-room-phi`, `fleet-consciousness`, `failure-detector`; phi in:name 3; weight-lattice 1; weight 29.
- `repo-list/all-names.json` length **5600**. `name-hits.json` length **34**, including `context-lattice` and the ten `phi`-letter false positives named by the note.
- Body files that are not sidecars: **29**. Case-insensitive scan: Navier 0, Stokes 0, Leray 0, incompressible 0, continuum 0, residual **8** line hits, all in `bodies/quilt-id/quilt_id.py` at lines 69, 71, 72, 75, 76, 77, 78, and 79. Those lines name the integer sum-zero remainder.
- `quilt-id/README.md:3` is the φ-address sentence. Line 9 is the sum-zero lattice sentence. Line 37 ends with `no collision`.
- `quilt_id.py:151` prints uniqueness `1 - 2^-64`.
- `plato-room-phi/README.md:12` prints `This is NOT literal IIT Phi.` `pyproject.toml:8` still describes Integrated Information (Phi). `__init__.py:138` is the PRII blend. Lines 121-122 return 0.0 when `n < 2`. Lines 14-16 repeat the not-literal-IIT note. README line 107 is `MIT`.
- `fleet-consciousness/src/lib.rs:145-148` defines Φ as MI together minus MI independent. Lines 177-194 are the shuffle-and-subtract block. Line 491 is `phi > 0.0`. Line 528 is `1 << (agents - 1)`. `#[test]` count 39. README line 3, line 111, and line 123 match the note.
- `failure-detector/src/lib.rs:3-6` matches the README detector sentence. Line 217 is `min_std_dev: 0.1`. Lines 279-284 are the logistic CDF and `-p.log10()`. `#[test]` count 14.
- `fetch-start.txt` is `2026-12-31T06:20:24Z`. The newest cache file at or before `2026-12-31T06:26:22Z` is `fetch-log-bodies.json`. `fetch-end.txt` is `2026-12-31T06:34:16Z`.
- No fetched remain body certifies a continuum NS residual. The note’s verdict matches that reading.

## Disagreements, left unsmoothed

- The note cites `quilt_id.py:8-13` for the sum-zero lattice statement. Line 8 is blank. The sum-zero statement starts at line 9 and continues through line 13. The statement itself matches. The range start does not.
- The note’s fetch window ends `2026-12-31T06:26:22Z`. `fetch-end.txt` is `2026-12-31T06:34:16Z`. The later marker is the only cache file newer than 06:26:22Z. Both clocks stay on the record.
- Earlier memory recorded 5567 public repos on 2026-12-30. This listing is 5600. The note already places those two counts beside each other.
- `user:SuperInstance lattice in:name` `total_count` 21 does not include `context-lattice`, which is on the owner listing. The note records that search miss.
- Search JSON files have status sidecars and no Date headers. The note records that the 14 search HTTP 200 rows were inferred from `gh api` exit code 0.

## Verdict

The 22-name remain census, the 5 live / 17 dead split, the 137-status recount, the residual lines, and the sharp cites that were re-opened match the saved cache, except the `quilt_id.py:8-13` range start and the fetch-window versus `fetch-end.txt` clocks. Commit-safe: **no**, because that source cite starts on a blank line. The original note was not edited. Tests were not re-run. `ESTATE-AUDIT.md` left unchanged. Not a Clay verdict.
