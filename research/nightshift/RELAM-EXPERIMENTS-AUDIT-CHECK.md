# RELAM-EXPERIMENTS-AUDIT-CHECK — parent re-read of saved relam experiment bodies

Access UTC: 2026-12-31T06:16:59Z. Parent re-read of `RELAM-EXPERIMENTS-AUDIT.md` (185 lines, sha256 `3902ae3f68ff5e44aa2e64bfd163a15549ae50e229a3e7367d65984171ebc6c0`) against saved bodies in `sources/converge-20261230/parent-recheck-relam/`. Worker cache `sources/converge-20261230/relam-experiments/` was opened for HEAD status and byte-identity only. Original note left unchanged. `ESTATE-AUDIT.md` left unchanged. No git. No clone. No experiment run. No new HTTP fetch. Claim-binder design files were not read. HTTP 403 is not HTTP 404. Status 000 is neither. One-lens evidence, not a Clay verdict.

`RELAM-EXPERIMENTS-AUDIT-CHECK.md` was absent before this write.

## Fetch markers and status ledger `[measured]`

| Marker | Saved text |
|---|---|
| `fetch-start.txt` | `start 2026-12-31T05:18:15Z` |
| `fetch-end.txt` | `end 2026-12-31T05:19:00Z` |
| `live-r2/NOTE.txt` | `live-check 2026-12-31T05:21:01Z six key bodies HTTP 200 and byte-matched parent copies` |

The note window `2026-12-31T05:18:15Z–05:19:00Z` matches those markers. The live byte-match time `05:21:01Z` matches `live-r2/NOTE.txt`.

`parent-recheck-relam/` holds 33 files: 22 `.py` bodies, two HTML trees, two fetch markers, and seven `live-r2/` files. That directory has no `status.tsv` and no `*.status` files. Parent HTTP 200 is therefore not recountable from a status ledger in the cited cache. Worker `relam-experiments/raw/<name>.HEAD.status` for the same 22 paths all read `200`. Worker cache is a sibling record, not a parent status census.

HTTP 403 in the parent cache: no status ledger. HTTP 404 in the parent cache: no status ledger. Status 000 in the parent cache: no status ledger.

## File table `[measured]`

Line counts use `splitlines()`. Bytes are file sizes. All 22 parent bodies match the note table.

| Path | Note lines / bytes | Parent recount | Match |
|---|---|---|---|
| `experiments/exp01_regimes.py` | 75 / 2580 | 75 / 2580 | yes |
| `experiments/exp02_arrow.py` | 60 / 2354 | 60 / 2354 | yes |
| `experiments/exp03_relaminarize.py` | 170 / 6634 | 170 / 6634 | yes |
| `experiments/exp04_hysteresis.py` | 75 / 2432 | 75 / 2432 | yes |
| `experiments/exp05_capacity.py` | 76 / 2729 | 76 / 2729 | yes |
| `experiments/exp06_decay_events.py` | 118 / 4579 | 118 / 4579 | yes |
| `experiments/exp07_qspectrum.py` | 71 / 2435 | 71 / 2435 | yes |
| `experiments/exp08_shell_te.py` | 93 / 3328 | 93 / 3328 | yes |
| `experiments/exp08b_laminar_control.py` | 91 / 3228 | 91 / 3228 | yes |
| `experiments/exp09_memory_channel.py` | 148 / 5395 | 148 / 5395 | yes |
| `experiments/exp09b_rate_sweep.py` | 66 / 2388 | 66 / 2388 | yes |
| `experiments/exp10_pilot.py` | 75 / 2609 | 75 / 2609 | yes |
| `experiments/exp10_regime_probe.py` | 65 / 2374 | 65 / 2374 | yes |
| `experiments/exp10a_payoff_rct.py` | 168 / 6384 | 168 / 6384 | yes |
| `experiments/exp11_train_hysteresis.py` | 214 / 8814 | 214 / 8814 | yes |
| `experiments/exp11b_train_hysteresis.py` | 216 / 9036 | 216 / 9036 | yes |
| `experiments/exp12_estimator_swap.py` | 416 / 17806 | 416 / 17806 | yes |
| `experiments/figures.py` | 179 / 6085 | 179 / 6085 | yes |
| `sims/__init__.py` | 1 / 72 | 1 / 72 | yes |
| `sims/cml.py` | 29 / 837 | 29 / 837 | yes |
| `sims/ks.py` | 125 / 5309 | 125 / 5309 | yes |
| `relam/__init__.py` | 22 / 832 | 22 / 832 | yes |

The 22 parent bodies are byte-identical to worker `relam-experiments/raw/` canonical copies.

Live-r2 byte-match of the six named bodies holds: `sims/ks.py`, `experiments/exp03_relaminarize.py`, `experiments/exp10_pilot.py`, `experiments/exp11_train_hysteresis.py`, `experiments/exp10_regime_probe.py`, `relam/__init__.py`.

## HTML trees `[measured]`

Saved `html.html` title is `GitHub - SuperInstance/relam · GitHub`. `currentOid` is `2a095f267206484dd901022885dac11759812c3b`. Default branch is `main`. Root tree items: directories `bin docs experiments paper relam results sims`; files `.gitignore LICENSE README.md RELAM-APPLICATIONS.md RELAM-PROGRAMME.md ROADMAP.md`. The strings `Cargo.toml`, `pyproject.toml`, `setup.py`, and `src/` are absent from that HTML.

Saved `experiments.tree.html` title is `relam/experiments at main · SuperInstance/relam · GitHub`. Same oid. Payload `codeViewTreeRoute` lists 18 files and 0 directories: the 17 `exp*.py` names plus `figures.py`.

## Token scan `[measured]`

Case-insensitive scan of the 22 parent `.py` bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, `certificate`, `3D`, `Burgers`, `Grid3D`, and `D3Q`: **0**.

`from sims.ks import KS` is present in exp01–exp10a and exp12. It is absent from exp09b, exp11, exp11b, and `figures.py`.

## Spot cites `[measured]`

Opened cites that match the saved parent bodies:

- `relam/__init__.py:15` is `__version__ = "0.1.0"`.
- `sims/ks.py:1-11` is the 1D Kuramoto–Sivashinsky header and ETDRK4 sentence. `:49-50` is `_cache_coeffs` and `self.lin = self.k**2 - self.nu * self.k**4`. `:63-65` is `_nonlin`.
- `sims/cml.py:1-4` is the logistic coupled-map lattice. `sims/__init__.py:1` names KS and CML.
- Experiment docstring / import / output-path cites listed in the note for exp01, exp02, exp04, exp05, exp06, exp07, exp08, exp08b, exp09, exp09b, exp10_pilot, exp10_regime_probe, exp10a, exp11, exp11b, exp12, and `figures.py` match the saved lines opened here.
- `exp10_pilot.py:3` is `nu in {40,55,70}`. `:21` is `ARMS = (74.0, 78.0, 82.0)`.
- `exp10_regime_probe.py:5-8` calls `nu=4` a bistable band. `exp03_relaminarize.py:7-8` says KS has no subcritical bistability.
- `exp08b_laminar_control.py:7` is `floor (ordinal TE on near-zero residual structure)`.
- `exp12_estimator_swap.py:265` is `SEEDS = [7] + list(range(100, 115))  # 16 seeds`.
- `exp03` `main` loops `nu in [80.0, 40.0, 20.0]` at `:132` and growth `L` in `{6π,8π,10π,12π}` at `:138`.

## Note NS-residual verdict, quoted

> None of the fetched files is a 3D Navier–Stokes solver or a residual certificate.

The same verdict section also states: “A case-insensitive scan of the 22 fetched `.py` bodies found no `Navier`, `Stokes`, `Leray`, `incompressible`, `certificate`, `3D`, `Burgers`, `Grid3D`, or `D3Q`.”

This re-read of the saved 22 bodies agrees with that NS-residual verdict. The only PDE in the opened tree is 1D periodic Kuramoto–Sivashinsky in `sims/ks.py`.

## Disagreements, unsmoothed

- The note says exp03 “records `E(t)` and sliding-window ordinal dTE (`:39-43`)”. Saved `experiments__exp03_relaminarize.py:39-43` is the start of `quench_run`: `KS(...)`, turbulence develop, `E0 = src.energy()`, and `src.set_nu(nu)`. `E(t)` recording starts at `:47`. Sliding-window ordinal dTE starts at `:72-86`. The object exists later in the same function. The cited range does not contain it.
- `parent-recheck-relam/` has no `status.tsv` and no `*.status` files. The note’s parent HTTP 200 claim cannot be recounted from a status ledger in that cache. Worker HEAD status files for the 22 paths read `200`.
- The note labels sections `[verified-by-fetch]`. This check uses `[measured]`.

Holds: 22 file line/byte rows; HTML oid and 18-file experiments tree; live-r2 six-body byte match; KS / CML cites; exp10_pilot docstring-versus-arms split already recorded in the note; token-scan zeros; NS-residual verdict.

## Verdict

Saved parent bodies match the file table, the HTML tree claims, the token-scan zeros, and the quoted NS-residual verdict. The exp03 `:39-43` cite range and the missing parent status ledger stay unsmoothed. The original note was not edited.

commit-safe: no
