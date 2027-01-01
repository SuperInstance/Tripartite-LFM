# FLUID-ESTATE-REMAIN-AUDIT-CHECK — parent re-read of the fluid remain note

Parent-check UTC: **2026-12-31T06:28Z**. Original: `FLUID-ESTATE-REMAIN-AUDIT.md` (179 lines, sha256 `6d8aa7dddf3697f0a53950b9b2835997b9d1d4864a9f5d91e440d2bfb2469768`). Original left unchanged. `ESTATE-AUDIT.md` left unchanged. Cache: `sources/converge-20261230/fluid-estate-remain/`. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

`FLUID-ESTATE-REMAIN-AUDIT-CHECK.md` was absent before this write.

## Matched `[measured]`

- Status files: **130**. First-line codes: 112 × `200`, 18 × `404`, 0 × `403`, 0 × `0`. `status.tsv` has 131 lines including the header.
- `lookups/GeoFlood.repo.json`: HTTP 200 body, `fork` true, parent `KYANJO/GeoFlood`, default branch `master`, `pushed_at` `2024-10-03T13:08:13Z`, size 54969.
- Recursive tree: `truncated` false, 1005 entries, 900 blobs, 118 `src/` blobs, 401 `examples/` blobs.
- Fetched raw bodies under `live/GeoFlood/raw/`: **103**.
- Case-insensitive scan of those 103 bodies: `Navier` 0, `Stokes` 0, `Leray` 0, `continuum` 0, `residual` 0, `incompressible` 4 line hits in 1 file. The four hits are `qad.f` lines 89, 186, 257, and 309.
- `README.md:2-3` names shallow-water overland flow, ForestClaw, and a CPU/GPU switch.
- `CMakeLists.txt:5` is `# @version: 1.4`. `CMakeLists.txt:25` is `VERSION 1.5)`.
- `rpn2_geoclaw.f:6-10` writes the 2-D shallow-water system with topography.
- `geoclaw_src2_fort.f90:89-90` updates `q(2)` and then uses that updated `q(2)` in the `q(3)` assignment.
- `geoflood_src2.cu:95-96` updates `qr[1]` and then uses that updated `qr[1]` in the `qr[2]` assignment.
- `search/user_SuperInstance_shallow.json` has `total_count` 0, beside live `GeoFlood` HTTP 200.
- `fetch-src-end.txt` is `2026-12-31T06:25:27Z`. `fetch-end.txt` is `2026-12-31T06:26:04Z`.

## Disagreements, left unsmoothed

- The note cites `CMakeLists.txt:4` for `@version: 1.4`. Line 4 is `# @date:    2022-10-16`. Line 5 is `# @version: 1.4`. The version disagreement with `VERSION 1.5` still holds. The line cite does not.
- The note’s fetch window starts `2026-12-31T06:21:09Z`. `fetch-start.txt` is `2026-12-31T06:20:57Z`. `lookup-summary.json` `started` is `2026-12-31T06:21:09Z`. Those clocks stay unsmoothed.
- The note’s fetch window ends `06:25:27Z`. `fetch-end.txt` is `06:26:04Z`. The note records both. Left unsmoothed.

## Verdict

The live/dead census, GeoFlood shallow-water reading, token counts, and search miss match the landed cache. The `CMakeLists.txt:4` cite does not match the landed line. Commit-safe: **no**, because that cite is off by one. The original note was not edited. GeoFlood was not compiled. Not a Clay verdict.
