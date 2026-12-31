# audit-conservation-search-rest-CHECK

Parent check UTC: **2026-12-31T05:15:00Z**. Original: `audit-conservation-search-rest.md` (mtime 2026-12-31T05:04:59Z, 24074 bytes, 170 lines, sha256 `5f04f477622ed98a62224510395b3184d71b7ceece10c7f832f27c292378605f`). Original left unchanged. Fetch dir: `converge-20261230/bodies-conservation-rest/`. Blind lens: claim-binder design files were not read. No git, no clone, no README edits. This is not a census of all 204 conservation search hits. Tests were not re-run.

A prior CHECK at this path (mtime 2026-12-31T05:09:24Z) was moved to `/home/proart/tmp-archive/audit-conservation-search-rest-CHECK-20261231T050924Z.md` before this file was written. That earlier CHECK is not this check.

Labels below are parent measurements against landed files.

---

## Pass-1 matches

Fetch window matches the note.

- `fetch-start.txt`: `2026-12-31T04:49:15Z`
- first `fetch-log.jsonl` event: `2026-12-31T04:49:29Z`
- last log line and `fetch-end.txt`: `2026-12-31T05:01:53Z`
- `fetch-plan.json`: 58 names, User-Agent `grok-desk-research/1.0`, note that 403 is not 404
- `conservation-search-rest/names.json`: 60 `paged_names`; skipped `lau-conservation-laws` and `conservation-spectral-core`
- `ESTATE-AUDIT.md` records the earlier search as 20 of 204

Inventory matches the note.

| Item | Parent count |
|---|---:|
| `raw/*/record.json` | 58 |
| `fetch-index.json` records | 58 |
| README.md HTTP 200 | 58 |
| github.com HTML HTTP 200 | 55 |
| github.com HTML status 0 | 3 |
| github.com HTML HTTP 404 | 0 |
| github.com HTML HTTP 403 | 0 |
| Pass-1 names with at least one source-path HTTP 200 | 27 |
| Pass-1 names whose guessed source paths were all HTTP 404 | 31 |
| crates.io probes in pass-1 log | 63 |
| crates.io HTTP 200 events | 20 |
| crates.io unique saved JSON | 19 |
| crates.io HTTP 404 name/crate pairs | 43 |
| HTTP 403 in pass-1 log | 0 |
| Raw HTTP 404 | 700, each 14 bytes |

Status 0 is IncompleteRead, not 404 and not 403:

- `lau-conservation-engine` HTML `IncompleteRead: IncompleteRead(326608 bytes read)` at 2026-12-31T04:52:37Z. README and `src/lib.rs` HTTP 200.
- `screenpipe-conservation` HTML `IncompleteRead: IncompleteRead(461776 bytes read)` at 2026-12-31T04:53:50Z. README and `Cargo.toml` HTTP 200.
- `lau-conservation-matrix` HTML `IncompleteRead: IncompleteRead(293832 bytes read)` at 2026-12-31T05:01:06Z. README and `src/lib.rs` HTTP 200.

The IncompleteRead strings are in `record.json`, `html.err`, and `fetch-index.json`. The pass-1 log records status 0 and bytes 0, and does not repeat the IncompleteRead string. That split matches the note’s use of the error text for the byte counts.

No `.status` file under `raw/` or `crates/` contains 403. Raw 404 bodies were not saved as 14-byte body files. crates.io 404 log bytes are 65–80.

The 31 pass-1 README-only names and the table’s `src probes 404` counts match `record.json`.

crates.io HTTP 200 versions in saved JSON, none yanked, match the note: `conservation-law` 0.2.0, `conservation-core` 0.1.4, `conservation-verify` 0.2.1, `conservation-matrix` 0.1.0, `entropy-conservation-rs` 0.1.0, `entropy-conservation` 0.1.1, `lau-conservation-engine` 0.1.0, `lau-conservation-guard` 0.1.0, `spectral-conservation` 0.2.1, `conservation-protocol` 0.2.0, `cmidi-conservation` 0.3.0, `forge-conservation` 0.1.0, `conservation-compiler` 0.1.0, `fleet-conservation` 0.2.0, `conservation-lint` 0.1.0, `conservation-composer` 0.1.0, `conservation-enforcer-rs` 0.1.0, `conservation-rhythm-rs` 0.1.0, `lau-conservation-matrix` 0.1.0. `conservation-rhythm-rs` JSON has `"repository": null`.

The 43 crates.io 404 pairs match the note’s list, including stripped probes `conservation-law-rs`, `conservation-matrix-rs`, `conservation-rhythm`, and `conservation-enforcer` from `conservation-enforcer-rs`. `conservation-law` was probed twice and saved as `conservation-law.json` plus `conservation-law.json.sib2`.

Version seams match landed `Cargo.toml` against crates.io JSON:

- `lau-conservation-engine` Cargo 0.2.0 vs crates.io 0.1.0
- `lau-conservation-guard` Cargo 0.2.0 vs crates.io 0.1.0
- `conservation-composer` Cargo 0.2.0 vs crates.io 0.1.0
- `conservation-enforcer-rs` Cargo 0.2.0 vs crates.io 0.1.0
- `conservation-law-rs` Cargo name `conservation-law` 0.1.0; crates.io `conservation-law` 0.2.0 points at `SuperInstance/conservation-law`

Pass-1 source-path HTTP 200 names, 27: `conservation-law`, `conservation-law-rs`, `conservation-core`, `conservation-verify`, `conservation-spectral-cuda`, `conservation-matrix-rs`, `entropy-conservation-rs`, `lau-conservation-engine`, `lau-conservation-guard`, `spectral-conservation`, `conservation-cli`, `conservation-protocol`, `cmidi-conservation`, `forge-conservation`, `conservation-compiler`, `fleet-conservation`, `conservation-lint`, `conservation-composer`, `conservation-enforcer-rs`, `si-conservation-wasm`, `conservation-spectral-apl`, `conservation-spectral-fortran`, `conservation-spectral-lisp`, `si-conservation-python`, `conservation-rhythm-rs`, `conservation-spectral-pascal`, `lau-conservation-matrix`.

---

## Spot-check of cited pass-1 lines

Matched against landed pass-1 bodies:

- `conservation-core` `src/lib.rs:194-196` `Law::holds` tests `(gamma + h - self.constant()).abs() <= tol`. `:282-293` is `Graph::diffuse`. `:316-323` `spectral_gap` returns `ev[1]`. README line 162 says `spectral_gap` is a Jacobi reading, not a residual certificate.
- `conservation-matrix-rs` `src/lib.rs:115-117` `verify_conservation` is `avoidance_std() < threshold`.
- `spectral-conservation` `src/lib.rs:9-12` says the monitor does not show conservation in general. `:183-196` sets γ = λ₁−λ₂ on positive eigenvalues and I = γ + participation entropy.
- `forge-conservation` `src/lib.rs:133-145` CR = `min(H(output)/H(input), 1)`; `:149-151` compares that ratio to a threshold.
- `conservation-compiler` `src/lib.rs:36-51` and `:46-47` accept a ternary step when `|after_sum − before_sum| ≤ len`.
- `conservation-enforcer-rs` `src/lib.rs:1-12` says the text is never inspected; `:178-199` admits output when the FLUX policy halts within the cycle budget.
- `conservation.apl:21-26` Rayleigh quotient `‖L a‖² / ‖a‖²`.
- `src/conservation.f90:29-68` CR as variance of the projected-attribute gradient; `:71-84` spectral gap as largest consecutive eigenvalue gap.
- `conservation.lisp:194-201` spectral gap as largest consecutive gap.
- `conservation.pas:243-270` per-node outflow/inflow with threshold `1e-10`; `:305-310` Cheeger estimate `√(2 λ₂)`.
- `fleet-conservation` `src/lib.rs:3-10` C is the sum of γ and η and nothing forces C to be 1; `:61-68` `conservation = gamma + eta`.
- `lau-conservation-engine` `src/lib.rs:139` sums account balances inside `verify_global` at `:138-151`.
- `conservation-spectral-cuda` `src/conservation.cu:21-37,75-99` float32 projection, gradient, and Fiedler-sign Cheeger kernels.
- Other table cites checked and matching: `conservation-law` `:3-17`; `conservation-law-rs` `:19-43`; `entropy-conservation-rs` `src/lib.rs:1`; `conservation-cli` `src/main.rs:169-174`; `conservation-protocol` `src/main.rs:12-30`; `cmidi-conservation` `:1-27`; `conservation-lint` `:7-11` and `:28-33`; `conservation-composer` `:7-9` and `:76-100`; `si-conservation-wasm` `:8-18`; `si-conservation-python` `:6-21`; `lau-conservation-matrix` `:1-15`; `conservation-rhythm-rs` `:1-10`; `native-conservation-core` `Makefile:13-28`; `screenpipe-conservation` `Cargo.toml:1-16`.

Pass-1 grep of landed README and source bodies under `raw/` for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **0 hits**. The same grep of bodies landed after the audit, including pass 2, pass 3, and later pass-4 files present at 2026-12-31T05:14:16Z: **0 hits**.

---

## Disagreements, unsmoothed

1. **`lau-conservation-guard` table wording.** The note says `verify_conservation` checks spent + remaining + wasted against budget within `1e-9` (`src/lib.rs:356-379`). Line 356 is the doc comment `total_in == total_spent + total_remaining + total_wasted`. The body at `:360-379` sets `slack = 1e-9 * self.budget.abs().max(1.0)`, checks `spent + wasted <= budget + slack`, and checks that room, model, and operation totals equal `spent`. It does not call `remaining()` and does not test spent + remaining + wasted. The later note sentence “within `1e-9 * budget`” is closer and still omits `.abs().max(1.0)`.

2. **`conservation.lisp` cite range.** The note cites `:172-184` for graph CR as gradient variance of the projected attribute. Lines 172-184 open `conservation-ratio`, project the attribute, and write the gradient. The mean and variance reduction are `:184-192`. The docstring at `:174` does say “variance of gradient of projected attribute.”

3. **`lau-conservation-engine` `verify_global`.** The note says `verify_global` sums balances (`src/lib.rs:138-151`). Line 139 does sum balances. The same function then builds a novelty tracker and returns `self.law.verify(v, measured_total)` at line 151. The landed Cargo description names `gamma + h + c - alpha*ln(entropy of spending categories)`. Pass 2 later landed `src/conservation_law.rs`, whose header is `γ + H = C − α·ln(V)`.

4. **`conservation-core` diffuse wording.** The note’s `x ← x − dt L x` (`src/lib.rs:282-293`) is the comment at line 278. The loop updates endpoints by `dt * w * (x[u] - x[v])`.

These four items are source-reading disagreements. They do not change the pass-1 inventory counts.

---

## Pass-2 staleness, recorded as post-audit landing

`fetch2-start.txt`: `2026-12-31T05:02:59Z`. `_fetch2.py` mtime 2026-12-31T05:02:55Z. `fetch2-end.txt` and last `fetch-log-pass2.jsonl` line: `2026-12-31T05:07:57Z`. Audit mtime is **2026-12-31T05:04:59Z**, which is **after** pass-2 start and **before** the first pass-2 raw body.

Pass-2 HTML retries, all status 200, none 403, none status 0:

- `lau-conservation-engine` at 05:03:57Z, `html.status.retry` mtime before the audit. Index bytes 0.
- `screenpipe-conservation` at 05:04:54Z, retry mtime before the audit. Index bytes 487444.
- `lau-conservation-matrix` at 05:05:10Z, retry mtime after the audit. Index bytes 376312.

Pass-1 `html.status` files remain `0` for those three names. The retries are later files, not a rewrite of the pass-1 records.

Pass-2 log: 3 HTML retries + 105 raw2 rows. raw2 HTTP 200: 70. raw2 HTTP 404: 35, each 14 bytes. HTTP 403: 0. Status 0: 0. All 70 pass-2 HTTP 200 bodies have mtimes after the audit.

Named examples the audit said did not land, now visible:

| Path | Pass | Status | Bytes | Body mtime UTC | Kind |
|---|---|---:|---:|---|---|
| `conservation-spectral-c/conservation_spectral.h` | 2 | 200 | 21133 | 05:05:36Z | HTTP 200 header-only C spectral library |
| `conservation-spectral-ptx/src/conservation_kernels.ptx` | 2 | 200 | 10572 | 05:05:39Z | HTTP 200 PTX kernels |
| `conservation-spectral-ptx/src/driver.cu` | 2 | 200 | 13486 | 05:05:40Z | HTTP 200 CUDA driver |
| `native-conservation-core/src/conservation_core.c` | 2 | 200 | 9004 | 05:05:19Z | HTTP 200 C implementing file |
| `native-conservation-core/include/conservation_core.h` | 2 | 200 | 4496 | 05:05:21Z | HTTP 200 header |
| `conservation-geometry/laplacian_rubber_sheet.py` | 2 | 200 | 5089 | 05:05:43Z | HTTP 200 Python visualization |
| `conservation-geometry/eigenvalue_shells.py` | 2 | 200 | 6040 | 05:05:44Z | HTTP 200 Python visualization |
| `conservation-geometry/alignment_coefficient.py` | 2 | 200 | 9386 | 05:05:45Z | HTTP 200 Python visualization |
| `conservation-geometry/dirichlet_springs.py` | 2 | 200 | 5229 | 05:05:46Z | HTTP 200 Python visualization |
| `screenpipe-conservation/crates/screenpipe-engine/src/conservation.rs` | 2 | 200 | 39825 | 05:05:51Z | HTTP 200 screenpipe resource checker |
| `entropy-conservation-rs/src/hodge.rs` | 2 | **404** | 14 logged, body not saved | status mtime 05:05:41Z | 404, not an implementing body |

Pass 2 also landed HTTP 200 module bodies the audit said were not fetched, including `conservation-law` `src/law.rs`, `src/flux.rs`, `src/violations.rs` and `conservation-law-rs` `src/lagrangian.rs`, `src/hamiltonian.rs`, `src/noether.rs`, `src/conserved.rs`. Those are post-audit landings.

Of the 31 pass-1 README-only names, pass 2 landed at least one HTTP 200 path for 27. Pass 2 left these four with no new HTTP 200 body: `conservation-thesis`, `code-conservation`, `conservation-languages`, `luau-conservation`. `edge-conservation-worker` pass-2 HTTP 200 paths were `package.json` and `wrangler.toml`; worker source probes were 404.

The audit’s “did not land” sentences are true of pass 1. They are stale against the directory after pass 2. That staleness is recorded here. The original was not edited.

---

## Later landings after pass 2

Pass 3: `fetch3-start.txt` `2026-12-31T05:08:31Z`, `fetch3-end.txt` `2026-12-31T05:09:25Z`. Log: 24 rows, HTTP 200: 7, HTTP 404: 17, HTTP 403: 0. HTTP 200 bodies:

- `edge-conservation-worker/src/worker.ts` 4682 bytes
- `entropy-conservation-rs/src/hodge_decomposition.rs` 10609 bytes. This is the module named by pass-1 `src/lib.rs`. Pass 2 had probed `src/hodge.rs` and recorded 404.
- `conservation-anomaly/conservation_anomaly/core.py` 4116 and `detector.py` 5083
- `luau-conservation/default.project.json` 175 and `wally.toml` 212
- `conservation-spectral-vulkan/src/vulkan_engine.cpp` 21995

After `fetch3-end.txt`, further files landed with `.pass4` HTML trees and HTTP 200 sources, last source mtime 2026-12-31T05:12:49Z, then `SUMMARY.md` at 05:13:31Z. Those later HTTP 200 bodies include `conservation-thesis/CONSERVATION_THESIS_V2.md`, `code-conservation/run.js` and `src/conservation.js`, `luau-conservation/src/Conservation.luau`, `conservation-languages/lean/CONSERVATION_PROOF_SKETCH.lean`, `conservation-cli/src/conservation.rs`, `si-conservation-wasm/src/conservation.rs`, `conservation-rhythm-rs/src/conservation.rs`, and `si-conservation-python/src/conservation.rs`. No pass-4 fetch log was present in the fetch dir at check time. These later files are post-audit landings. They are not a correction of the pass-1 note.

Pass-1 crate JSON mtimes remain inside the pass-1 window. Later crates `.status` siblings appeared after the audit; unique saved JSON versions were not replaced.

At 2026-12-31T05:14:16Z every one of the 58 names had at least one non-README, non-manifest HTTP 200 body in the current tree. That current-tree count is not the pass-1 count of 27.

---

## Commit-safe

**Yes**, as one-lens evidence of the pass-1 fetch of these 58 names, with this CHECK beside the original.

The pass-1 counts, 403/404/status-0 split, crates.io versions, and 27-versus-31 source split match. The original is not a 204 census. The original is not a description of bodies that landed after 2026-12-31T05:04:59Z. The four source-reading disagreements above stay on the record. No landed README or source body checked here contained `Navier`, `Stokes`, `Leray`, `incompressible`, or `continuum`. That grep is file evidence, not a Clay verdict.

One-lens evidence. A later blind re-run is expected.
