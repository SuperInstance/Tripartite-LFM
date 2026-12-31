# audit-conservation-search-rest-CHECK

Access: 2026-12-31T05:09Z. Parent re-read of `audit-conservation-search-rest.md` against `bodies-conservation-rest/` pass-1 records, `fetch-log.jsonl`, `fetch-index.json`, and landed pass-1 bodies. Original left unchanged. This is not a census of all 204 conservation search hits. Tests were not re-run.

## Matched `[verified-by-fetch]`

- `fetch-start.txt` `2026-12-31T04:49:15Z`. `fetch-end.txt` and the last pass-1 log line `2026-12-31T05:01:53Z`. First log event `2026-12-31T04:49:29Z`.
- 58 `record.json` files. README HTTP 200 on 58. github HTML HTTP 200 on 55 and status 0 on 3. HTML 404: 0. HTML 403: 0.
- Status 0 rows, log timestamps, and `IncompleteRead` byte counts match the note: `lau-conservation-engine` 326608 at 04:52:37Z, `screenpipe-conservation` 461776 at 04:53:50Z, `lau-conservation-matrix` 293832 at 05:01:06Z. The IncompleteRead text is in `record.json` and `fetch-index.json`. The pass-1 log records status 0 and bytes 0, and does not repeat the IncompleteRead string.
- Pass-1 log: 63 crates probes, 43 crates HTTP 404, raw HTTP 404 count 700, each 14 bytes. HTTP 403 count 0. crates.io unique saved JSON HTTP 200: 19, versions match the note.
- Names with at least one non-manifest source path HTTP 200: 27. Names whose guessed source paths were all absent: 31. The 31 names match the note’s README-only set for the pass-1 probe list.
- crates.io versions in the note match saved JSON, including `conservation-law` 0.2.0, `conservation-core` 0.1.4, `spectral-conservation` 0.2.1, `conservation-protocol` 0.2.0, `cmidi-conservation` 0.3.0, `fleet-conservation` 0.2.0.
- Cargo seams match: `lau-conservation-engine` 0.2.0, `lau-conservation-guard` 0.2.0, `conservation-composer` 0.2.0, `conservation-enforcer-rs` 0.2.0, against crates.io 0.1.0. `conservation-law-rs` Cargo name is `conservation-law` 0.1.0.
- Spot-checked cites match landed pass-1 bodies: `conservation-core` `src/lib.rs:194-196`, `:282-293`, `:316-323` (`spectral_gap` returns `ev[1]`); README line 162 says `spectral_gap` is a Jacobi reading, not a residual certificate; `conservation-matrix-rs` `:115-117`; `spectral-conservation` `:9-12` and `:183-196` (`gamma = pos_eigs[0] - pos_eigs[1]`); `forge-conservation` `:133-151`; `conservation-compiler` `:36-51`; `conservation-enforcer-rs` `:1-12` and `:178-199`; `fleet-conservation` `:3-10` and `:61-68`; `lau-conservation-engine` `:138-151`; `lau-conservation-guard` `:356-379`; `conservation.apl:21-26`; `conservation.f90:29-68`; `conservation.lisp:172-184`; `conservation.pas:243-270`; `cmidi-conservation` `:1-27`; `entropy-conservation-rs` `src/lib.rs:1`; `conservation-law` `:3-17`; `conservation-cli` `src/main.rs:169-174`.
- Grep of pass-1 landed README and source bodies under `bodies-conservation-rest/raw/` for Navier, Stokes, Leray, incompressible, and continuum: 0 hits.

## Paraphrase, recorded beside the cite

- `conservation-core` `diffuse` at `src/lib.rs:282-293` updates endpoints by `dt * w * (x[u] - x[v])`. The note’s `x ← x − dt L x` is a reading of that edge update, not a printed matrix line.
- `lau-conservation-guard` slack at `src/lib.rs:361` is `1e-9 * self.budget.abs().max(1.0)`, not a flat `1e-9`. The note’s “within `1e-9`” shortens that line. The cited range `:356-379` is the function.

## Post-audit landing, not a silent correction

`fetch2-start.txt` is `2026-12-31T05:02:59Z`. The audit file mtime is before that pass. Pass 2 was still writing `fetch-log-pass2.jsonl` at `2026-12-31T05:07:57Z`. Pass-2 HTTP 200 bodies now present include:

- `native-conservation-core/src/conservation_core.c` status 200, 9004 bytes. The audit said that C file was not probed and did not land.
- `conservation-spectral-c/conservation_spectral.h` status 200, 21133 bytes. The audit said the header was not probed.
- `conservation-spectral-ptx/src/conservation_kernels.ptx` status 200, 10572 bytes. The audit said `.ptx` probes returned 404.
- `conservation-geometry/dirichlet_springs.py` status 200, 5229 bytes. The audit said no source landed.
- `screenpipe-conservation/crates/screenpipe-engine/src/conservation.rs` status 200, 39825 bytes. The audit said no conservation checker landed.
- `conservation-spectral-asm/power_iteration.asm` status 200, 4914 bytes at 05:07:57Z. The audit said `.s` / `.asm` probes 404.
- `entropy-conservation-rs/src/hodge.rs` status 404. That module body still did not land.

These pass-2 files were not re-read for an NS residual in this check. They do not rewrite the pass-1 audit. The audit remains one-lens evidence of the first fetch. A later note must read the pass-2 bodies before any fold treats those names as README-only.

## Disagreements

- None in the pass-1 inventory counts, crates versions, IncompleteRead timestamps, or the spot-checked source lines.
- The audit’s “did not land” sentences for the pass-2 paths above are true of the first fetch and stale against the later directory. That staleness is recorded here. The original was not edited.

## Verdict

`audit-conservation-search-rest.md` may be committed as one-lens evidence of the pass-1 fetch of 58 names. It is not a 204 census. No pass-1 landed body certifies a continuum conservation law, an NS residual, a 3D Leray projection, or a continuum regularity statement. Pass-2 bodies landed after the audit and still need a separate read. `ESTATE-AUDIT.md` was not edited by this check.
