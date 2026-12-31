# LEAN-ESTATE-REMAIN-CHECK — parent re-read of saved remain bodies

Access time UTC: `2026-12-31T05:09:53Z`. Parent re-read of `LEAN-ESTATE-REMAIN.md` against saved bodies under `raw/lean-estate-remain-20261231/`, `raw/lean-fork-sweep-20261231/repo-index.tsv`, local Lean copies, and the live elan process. `LEAN-ESTATE-REMAIN.md` was left unchanged (sha256 `1a383eda8590cf0748cb1d77444bfabdb63402d9390fc4951044f3d56d58cd5c`, 14454 bytes, 182 lines). No git, clone, lake build, README edit, or kill of pid 2076974. Blind lens: claim-binder design files were not read.

Labels used here: `[verified-by-fetch]` = saved HTTP body or saved prior-note file re-read this check. `[measured]` = local file, listing, size, or process observed this check. `[inferred]` = arithmetic on those observations.

Original fetch window on the saved clock: `2026-12-31T05:03:09Z`–`2026-12-31T05:04:02Z`.

## What matched

### Fetch log and HTTP

- `raw/lean-estate-remain-20261231/fetch-log.tsv` has **12** data rows, no header. All 12 HTTP values are `200`. First row `2026-12-31T05:03:10Z`; last row `2026-12-31T05:04:01Z`. Both sit inside the window named on `LEAN-ESTATE-REMAIN.md` line 8 and in `fetch-window.txt`. [verified-by-fetch]
- `fetch-window.txt`: `fetch_start_utc=2026-12-31T05:03:09Z`, `fetch_end_utc=2026-12-31T05:04:02Z`, `fetches=12`. [verified-by-fetch]
- Saved `*.status` files: 12 files, each `200`. Saved `*.err` files: 12 files, each 0 bytes. No saved status is 403 or 404. [verified-by-fetch]
- Body byte sizes match the fetch-log and the note table on lines 58–69: 29, 662, 4555, 620538, 2018, 2470, 2470, 2018, 2470, 2018, 2470, 2470. Raw GitHub `content-length` headers match those body sizes where the header is present. The Buckmaster tree response has no `content-length`; the saved body is 620538 bytes, matching the log. [verified-by-fetch]
- URLs on the 12 log rows match the note table. Only row 4 is `api.github.com`. [verified-by-fetch]
- Buckmaster tree headers: `x-ratelimit-limit: 60`, `x-ratelimit-remaining: 31`, `x-ratelimit-used: 29`. Matches note line 11. [verified-by-fetch]

### OpenAI pins

- `openai-lean-toolchain.body` is 29 bytes: `leanprover/lean4:v4.34.0-rc2` plus one trailing newline. The pin text is exactly that string. Matches note line 79. [verified-by-fetch]
- `openai-lakefile-toml.body`: `name = "NavierStokesAndEuler"`; `defaultTargets = ["NavierStokes", "Euler", "ComparatorChallenges"]`; mathlib `scope = "leanprover-community"` / `git = "https://github.com/leanprover-community/mathlib4.git"` / `rev = "v4.34.0-rc2"`; Comparator `scope = "leanprover"` / `git = "https://github.com/leanprover/comparator.git"` / `rev = "v4.34.0-rc2"`; Euler `leanOptions = { autoImplicit = false, warningAsError = true }`. Matches note lines 80–85. [verified-by-fetch]
- `openai-formalization-yaml.body`: project `sorry_count: 0` (line 49); four `main_results` each `sorry_count: 0`; `review.status: "self-assessed"` (lines 103–104); alignment maps Theorem 1.1 to `NavierStokes.Comparator.navier_stokes_breakdown_R3` and Corollary 10.6 to `NavierStokes.Comparator.navier_stokes_breakdown_periodic`, each `status: "proved"`. Matches note line 86. [verified-by-fetch]
- Current raw pin bodies match `ns-rerun/NavierStokesAndEuler/{lean-toolchain,lakefile.toml,formalization.yaml}` and `raw/rerun-pins-cert-20261230/` saved bodies byte for byte. [measured] clone files; [verified-by-fetch] saved pin bodies
- `raw/rerun-pins-cert-20261230/openai-lakefile-lean.status` is `404`; body `404: Not Found`. Pins-cert window `2026-12-31T04:46:08Z`–`04:46:56Z`. Matches note line 87. [verified-by-fetch]

### Buckmaster tree

- Saved tree HTTP 200, `"truncated": false`, sha `ad53419de079eb8f95f60313473374624a348546`, 2305 entries, 2285 blobs, 20 trees, 2271 `.lean` blobs. Matches note line 93. [verified-by-fetch]
- Pins-cert saved tree body is byte-identical to this window’s tree body; same sha, entry count, and blob count. [verified-by-fetch]
- Case-insensitive path needles: `numerical` 0, `hash` 0, `sha256` 0, `flint` 0, `certificate` 11, `arb` 4, `residual` 15. Matches note lines 99–105. The four `arb` hits are `LocalComponentAngularBasis.lean`, `OuterFarBound.lean`, `OuterNearBound.lean`, `KernelDyadicPieceFarBound.lean`. The 15 `residual` hits are under `lean/Breakdown/`. [verified-by-fetch]
- The 11 `certificate` paths match note line 107 exactly. [verified-by-fetch]
- Non-Lean blobs: 14 paths, matching note line 109, including `lean/README.md` size 9236 and `paper/finite-time-blow-up-navier-stokes.pdf` size 1615293, plus six `comparator*.json`. This remain raw dir has no Buckmaster README body. [verified-by-fetch]

### Eight fork READMEs

- Saved README sizes: 0xErgod 2018, 7324136828 2018, DrIEC 2018, AdaWorldAPI 2470, Ashioya-ui/duchesstricks 2470, xaviercallens 2470, AimeeKeel 2470, zz34566554-cpu 2470. Matches note lines 121–128. [verified-by-fetch]
- The three 2018-byte bodies are byte-identical to each other and to `raw/lean-remaining-20261230/readmes/PetrefiedThunder_NavierStokesAndEuler-README.md`. The five 2470-byte bodies are byte-identical to each other, to the ns-rerun clone `README.md`, and to `raw/lean-remaining-20261230/readmes/poyih_NavierStokesAndEuler-README.md`. The 2018-byte body is not equal to the 2470-byte body. [verified-by-fetch] saved README bodies; [measured] clone README
- All eight bodies contain `lake exe cache get`, `lake build`, and `Comparator`. Each is OpenAI README text, including the heading `Independent proof checking`. Matches note line 130. [verified-by-fetch]
- Fork-sweep index rows for the eight samples: `stars=0`, `readme_http=None`, `tree_http=None`, `repo_http=200`, `fork=True`. `pushed_at` values match note lines 121–128. Saved repo JSON names `Ashioya-ui/duchesstricks`, `DrIEC/NavierStokes`, and `xaviercallens/xNavierStokesAndEuler` as forks of `openai/NavierStokesAndEuler`. [verified-by-fetch]

### Local Lean copies

- `grok2/sources/lean/` holds five `.lean` files and `NavierStokes-dir.txt`. [measured]
- Line counts (`wc`-style newline counts): `ComparatorDefinitions.lean` 245, `ComparatorR3Theorem.lean` 46, `ComparatorSolution.lean` 32, `PaperResults.lean` 4, `PeriodicPaperTheorem.lean` 164, `NavierStokes-dir.txt` 708. Matches note lines 40–45. [measured]
- Each of the five `.lean` copies byte-matches `ns-rerun/NavierStokesAndEuler/NavierStokes/<same name>`. [measured]
- Clone `NavierStokes/` top-level names: 708, of which 707 `.lean` plus directory `R3`. Listing set equals that top-level set. Recursive `NavierStokes/**/*.lean`: 816. Clone-wide `.lean` count: 2659. Matches note lines 45–47 and 167. [measured]

### Fork-sweep index tally

Re-tally of `raw/lean-fork-sweep-20261231/repo-index.tsv` this check: [verified-by-fetch]

- 238 rows with `fork=True`, `parent=openai/NavierStokesAndEuler`, `repo_http=200`.
- **200** of those live forks have `readme_http=None` and `tree_http=None`.
- One additional live row, parent `openai/NavierStokesAndEuler` (`fork=False`), also has `readme_http=None`. Counting every live `readme_http=None` row without the fork filter yields 201. The note’s **200 live forks** is the fork-filtered count.
- Of those 200, six full names appear in `LEAN-LANE-SWEEP.md`: DanielleFong, SJTU-AI4Math, comphy-lab, math-fournity, meta-introspector, skhakim. That note’s refresh table records a README first claim for each.
- The other **194** live forks with README/tree `None` are not named in the eight notes listed on note line 13. [inferred] 200 − 6
- The eight sampled repos are among those 194. 194 − 8 = **186**. Matches note lines 132 and 163. [inferred]

### Local ns-rerun snapshot versus later size

Note lines 138–153 record a snapshot at `2026-12-31T05:04:42Z`. This check re-measured later. Growth after that snapshot is recorded beside the snapshot and is not treated as a disagreement with the snapshot.

| Check | Note snapshot | This check |
| --- | --- | --- |
| clone present; pins match current raw | yes | yes [measured] |
| `*.log` under `ns-rerun` | 0 | 0 [measured] |
| `.lake` | absent | absent [measured] |
| `elan` on PATH | `/home/proart/.elan/bin/elan` | same [measured] |
| `elan toolchain list` | `no installed toolchains` | same [measured] |
| `elan show` | `no active toolchain` | same [measured] |
| pid 2076974 | still `elan toolchain install leanprover/lean4:v4.34.0-rc2` | still running; elapsed `03:15:00` at `2026-12-31T05:09:53Z`; start `2026-12-30 16:54:52` local [measured] |
| in-progress tarball | **382432425** bytes at `05:04:42Z`; open fd of pid 2076974 | **392917425** bytes at `2026-12-31T05:09:53Z`; `/proc/2076974/fd/10` still points at `/home/proart/.elan/tmp/dm3fpvqm4g377gcs_file` [measured] |
| leftover tmp | 35383775 | 35383775 [measured] |
| expected asset | 580281129 in `NSRERUN-STAGE1.md` line 33 (`580,281,129`) | same file still records that figure [verified-by-fetch] |
| download fraction | 382432425 / 580281129 = 65.9% | snapshot arithmetic matches; later size is 67.7% [inferred] |
| toolchain dir | only `leanprover--lean4---v4.34.lock` | same [measured] |

`RERUN-ECOSYSTEM.md` line 34 records a 287 MiB partial tarball at 04:21Z and that `elan toolchain list` was not on PATH in that shell. The file is 50 lines. Matches note lines 27 and 155. [verified-by-fetch]

Note line 166 repeats `382432425 of 580281129` without restating `05:04:42Z`. Line 138 and line 181 still bind the local observation to that snapshot clock. The note does not claim the size was current after `05:04:42Z`.

### Prior-note gap table, except the disagreement below

Spot-check of note lines 21–28 against the named prior notes: [verified-by-fetch]

- `LEAN-LANE-SWEEP.md`: `raw/lean-lane-sweep/` has 49 `*.repo.json` files; no `lean-toolchain` / `lakefile.toml` / `formalization.yaml` bodies; gaps say LeanPool tree paths were not listed and sweep-C forks not in the three raw dirs were not re-fetched.
- `LEAN-LANE-SWEEP-r2.md`: disk re-read of `raw/refresh/`; line 165 says the 2659-file `sorry` / `axiom` grep was not run; line 135 Palomar not extracted; line 109 Arena run-page bodies not re-read as separate files.
- `LEAN-REMAINING-FORKS.md` lines 136–139 match the remain gap row.
- `LEAN-FORK-SWEEP.md` line 162 records 203 unchanged fork names exact-looked-up only; lines 158–159 record log bodies not opened and Papex `2d93eaa1` bodies not opened. This check did not re-derive 203 as a tsv count; the remain note’s own tsv count is 200 live forks with README/tree `None`.
- `LEAN-FORK-SWEEP-CHECK.md` lines 19–20 match the remain gap row.
- `RERUN-PINS-CERT.md` fetch table matches the remain summary of that window.
- `RERUN-ECOSYSTEM-LIVE.md` line 5 window `04:17:09Z`–`04:28:50Z` matches.

## Disagreements

1. **SafeVerifyAgent source wording.** `LEAN-ESTATE-REMAIN.md` line 28: `elmismisimoxhunca, francescoantoniodeluca, sunnyspot, mrfentmen, criguex, SafeVerifyAgent claims were README reads, not reruns.`  
   Saved prior note `RERUN-ECOSYSTEM-LIVE.md` line 41: `GasStationManager/SafeVerifyAgent` … `SUMMARY fetched`. Lines 36–40 of that same note do say README fetched for elmismisimoxhunca, francescoantoniodeluca, sunnyspot114514, mrfentmen, and criguex. The remain line groups SafeVerifyAgent with those README reads. The live note records a SUMMARY fetch for SafeVerifyAgent. [verified-by-fetch] of both files.

No other line-cite or count in the required check list failed against the saved files.

## Limits of this check

- Request `User-Agent: grok-desk-research/1.0` (note line 9) is not stored in the saved response headers or bodies. This check cannot confirm that string from the raw dir.
- GitHub `Date` headers lag the fetch-log clock by about 1–4 seconds. The note table follows `fetch-log.tsv`.
- Needle counts on the Buckmaster tree are case-insensitive, which is what recovers the 11 `Certificate` / `certificate` paths listed in the note. Case-sensitive `certificate` hits 2.
- This check did not live-fetch GitHub, rebuild Lean, or open Buckmaster `lean/README.md`.
- Tarball size is still growing. Snapshot 382432425 at `05:04:42Z`; later measurement 392917425 at `2026-12-31T05:09:53Z`.

## Verdict

The original may be committed as one-lens evidence. The fetch table, OpenAI pins, yaml claims, Buckmaster tree counts, eight README comparisons, local Lean copy matches, and the 200 / 6 / 194 fork-index tally match the saved files. The SafeVerifyAgent SUMMARY-versus-README wording on line 28 is a recorded disagreement and does not change those measurements. Tarball growth after `05:04:42Z` is a later measurement beside the snapshot. Not a Clay decision. A later blind re-run is expected.
