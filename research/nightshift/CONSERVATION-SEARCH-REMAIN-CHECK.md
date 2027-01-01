# CONSERVATION-SEARCH-REMAIN-CHECK

Parent check UTC: **2026-12-31T05:21:00Z**. Original: `CONSERVATION-SEARCH-REMAIN.md` (mtime 2026-12-31T05:17:54Z, 23623 bytes, 288 lines). Original left unchanged. Fetch dir: `sources/converge-20261230/conservation-search-remain/`. Blind lens: claim-binder design files were not read. No git, no clone, no README edits. Tests were not re-run. This is not a source census of the 125 remaining names.

Labels below are parent measurements against landed files.

## Matches

Live search pages `raw/search-page-1.json` through `search-page-11.json` each have `.status` 200. Pages 1–10 hold 20 items. Page 11 holds 5. Every page reports `total_count` 205 and `incomplete_results` false. The eleven pages hold 205 names and 205 unique names. [measured]

`census.json` records live unique 205, covered 80, remaining 125, covered missing from live empty, saved 204 list absent, saved pages 1–4 unique 80. Covered and remaining are disjoint and their union equals the live 205. [measured]

`readme-index.json` has 125 rows. Landed true: 121. Landed false: 4. `saw_403`: 0. The four unlanded names are `spectral-graphing-calculator`, `delta-clt`, `plato-observation`, and `recovered-copy-20260824-si-exocortex-rs`. Each index row records README.md HTTP 404 on HEAD, main, and master. [measured]

`readme/` has 125 directories. 121 contain a non-empty `README.md`. The same four names have no landed `README.md`. [measured]

`fetch-log.jsonl` starts `2026-12-31T05:09:39Z` and ends `2026-12-31T05:15:15Z` with `remaining` 125 and `readme_landed` 121. HTTP 403 rows: 0. README HTTP 200 rows: 121. README HTTP 404 rows: 12. [measured]

Case-insensitive grep of the 121 landed README bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: 0 hits. Lines containing `residual`: 18. `grep-hits.json` holds 18 hits. [measured]

Spot-checked residual and graph-heat cites match the landed README lines: `conservation-spectral-opencl:40`, `lau-agent-thermodynamics:178`, `lau-noether-agents:164`, `plato-spectral:81`, `quilt-silicon:208`, `spectral-deadband:115`, `superinstance-ternary-wavelet:7`, `si-conservation-diffusion:7`, `conservation-sheaf-flow-c:130`, `lau-conservation-spectral:379`. [measured]

Byte counts and first lines match for `conservation-law-demo` 147, `shoal` 19429, and `landauer` 21710. The remaining-name table has 125 data rows. [measured]

Follow-up probe statuses for the four names: github.com HTML 200, and `README`, `readme.md`, and `README.rst` HTTP 404. [measured]

## Disagreements, unsmoothed

1. **Follow-up window end.** The note says the README-404 follow-up window is `2026-12-31T05:15:39Z–05:16:41Z`. `readme-404-probe/` newest mtime is `2026-12-31T05:16:41Z`. `self-fetch/` continues through `2026-12-31T05:18:09Z`. The note mtime is `2026-12-31T05:17:54Z`. Files for `recovered-copy-20260824-si-exocortex-rs` master/main README probes and `tree.json` landed after the note was written. Those later README probe bodies are 14-byte `404: Not Found`.

2. **Nested README on the recovered copy.** The note marks `recovered-copy-20260824-si-exocortex-rs` README.md absent and unread. Root `README.md` on HEAD, main, and master is HTTP 404. The later `self-fetch/recovered-copy-20260824-si-exocortex-rs/tree.json` lists `si-exocortex-rs-0.1.0/README.md` at 941 bytes. Parent fetch at `2026-12-31T05:20:36Z` of `https://raw.githubusercontent.com/SuperInstance/recovered-copy-20260824-si-exocortex-rs/HEAD/si-exocortex-rs-0.1.0/README.md` returned HTTP 200 and 941 bytes. Saved under `nested-readme/`. The body is a crate stub whose usage example calls `hello()`. Case-insensitive counts for `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`, and `residual`: 0. The root README 404 stands. The nested README was unread when the note was written.

3. **Trees landed after the note.** `self-fetch/*/tree.json` exists for all four README-404 names. `spectral-graphing-calculator` lists `.gitignore`, `LICENSE`, `index.html`. `plato-observation` lists `.gitignore`, `LICENSE`, `index.html`. `delta-clt` lists `.gitignore`, `LICENSE`, `dashboard.html`, `delta_clt.py`, `experiment-results.json`, `live_experiment.py`, `nine_channel_scorer.py`. Those source bodies were not fetched in this check. The note says implementing source for the 125 remaining names was not fetched. That sentence is still true of source bodies. It does not mention the later tree listings.

4. **Live denominator.** The note correctly refuses to treat 204 as the live denominator. Saved pages 1–4 still total 80 names. Live `total_count` this pass is 205. This check does not identify which live name is absent from the earlier 204 count.

## Commit-safe

**Yes**, as one-lens README evidence for the 125 names outside the earlier 80-name covered set, with this CHECK beside the original.

The 205 / 125 / 121 / 4 counts, the zero 403 count, and the zero Navier/Stokes/Leray/incompressible/continuum README grep match. The original is not a source read of the 125 names. The nested README and the four tree listings stay on this check. No Clay verdict.

One-lens evidence. A later blind re-run is expected.
