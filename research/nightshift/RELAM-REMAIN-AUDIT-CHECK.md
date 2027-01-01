# RELAM-REMAIN-AUDIT-CHECK — parent re-read of saved leftover relam bodies

Access UTC: 2026-12-31T06:16:59Z. Parent re-read of `RELAM-REMAIN-AUDIT.md` (56 lines, sha256 `f63469c0f5cb339ce819547bc4127ff2ed612c39f7f1162f32815380d05333e7`) against saved cache `sources/converge-20261230/parent-recheck-relam-remain/`. Worker cache `sources/converge-20261230/relam-remain/` was opened for byte-identity, HTML byte counts, and PNG Content-Length values. Original note left unchanged. `ESTATE-AUDIT.md` left unchanged. No git. No clone. No experiment run. No new HTTP fetch. Claim-binder design files were not read. HTTP 403 is not HTTP 404. Status 000 is neither. One-lens evidence, not a Clay verdict.

`RELAM-REMAIN-AUDIT-CHECK.md` was absent before this write.

## Status recount `[measured]`

Parent markers: `fetch-start.txt` `2026-12-31T05:54:43Z`; `fetch-end.txt` `2026-12-31T05:55:45Z`. Those match the note window. First status row `2026-12-31T05:54:52Z`; last status row `2026-12-31T05:55:45Z`.

| Ledger | Note | Parent recount | Match |
|---|---|---|---|
| parent `status.tsv` rows | 34 | 34 | yes |
| HTTP 200 | 34 | 34 | yes |
| HTTP 403 | 0 | 0 | yes |
| HTTP 404 | 0 | 0 | yes |
| Status 000 | not numbered | 0 | — |

Worker `relam-remain/status.tsv` is 51 rows, all HTTP 200. The note says the worker SUMMARY covered 51 HTTP 200 requests.

The 20 parent raw text bodies byte-match the worker `raw/` copies. Parent HTML trees returned saved HTTP 200 bodies. Those HTML bytes are not identical to the worker HTML cache. Parent `sims` HTML is 167083 bytes; worker `sims` HTML is 167081 bytes. Parent `results` HTML is 294762 bytes, same count as the worker, bytes not identical. Parent `experiments` HTML is 208168 bytes; worker is 208130 bytes.

## PNG HEAD records `[measured]`

All 11 parent `*.png.HEAD` files record `status=200`, `content-type=image/png`, and the same Content-Length values as the worker status rows:

| Name | Content-Length |
|---|---:|
| `results/exp01_entropy.png` | 100265 |
| `results/exp02_arrow.png` | 24047 |
| `results/exp03_relaminarize.png` | 46849 |
| `results/exp04_hysteresis.png` | 31212 |
| `results/fig_arrow_of_time.png` | 58755 |
| `results/fig_capacity.png` | 50244 |
| `results/fig_entropy_space.png` | 31702 |
| `results/fig_entropy_time.png` | 32930 |
| `results/fig_hysteresis.png` | 50488 |
| `results/fig_qspectrum.png` | 40784 |
| `results/fig_shell_te.png` | 85727 |

PNG bodies were not present in the parent cache. Pixel content was not inspected.

## Leftover result bodies `[measured]`

- `results/exp06_decay_events.jsonl`: 36 JSON rows. All 36 have `censored: true` and `t_dead: null`.
- `results/relam_governor_orin_cache.jsonl`: 160 rows. First-row keys: `idx`, `block`, `pos`, `prompt`, `text`, `gamma`, `prompt_tokens`, `finish`, `wall_s`.
- `results/exp10_pilot.txt`: 28 lines. `:1-4` `ComplexWarning` from `/root/relam/sims/ks.py:94` and `:95`. `:25-27` `nu=40/55/70` success `1.00 (20/20)`. `:28` writes `/root/relam/results/exp10_pilot.json`.
- `results/exp10_pilot2.txt`: `:21-23` `nu=45/55/65` success `0.00 (0/20)`. `:24` writes the same JSON path.
- `results/exp10_pilot6.txt`: `:21-23` `nu=74/78/82` success `0.00 (0/20)`. `:24` writes the same JSON path.
- `results/night-tick.log`: 2120 lines. `:1` `=== night tick 2026-12-22T18:44:52+08:00 ===`. `:2042` `=== night tick 2026-12-25T00:17:32+08:00 ===`. 29 `=== night tick` headers. 28 `tick complete` lines. Last line `:2120` is `OK figures`.

## Token scan `[measured]`

Case-insensitive scan of the parent leftover `.jsonl`, `.txt`, and `.log` bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`, `residual`, and `Kuramoto`: **0**.

Case-insensitive scan of the 20 parent raw text bodies:

- `residual` once: `experiments/exp08b_laminar_control.py:7`.
- `Kuramoto` once: `sims/ks.py:1`.
- `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`: **0**.

## Spot cites `[measured]`

Opened cites that match the saved parent bodies:

- `sims/ks.py:1` `1D Kuramoto-Sivashinsky`; `:3` `u_t = -u u_x - u_xx - u_xxxx`, periodic; `:20` default `nu = 1.0`; `:40-44` viscosity quench, “cleanest 1D analog of relaminarization”; `:50` `self.lin = self.k**2 - self.nu * self.k**4`.
- `sims/__init__.py:1` names KS as a spacetime PDE toy and CML as a cheap lattice.
- `relam/forecast.py:7` streams controlled KS trajectories; `:11` drives a live KS run; `:43` `from sims.ks import KS`; `:70` and `:190` construct `KS(L=L, N=256, h=0.1, seed=seed)`.
- `experiments/exp03_relaminarize.py:7-8` KS has no subcritical bistability; `:36` imports `KS`; `:145-148` repeats that KS is supercritical.
- `exp01_regimes.py:24`, `exp04_hysteresis.py:22`, `exp08b_laminar_control.py:23` import `KS`.
- `exp09b_rate_sweep.py:25` imports `exp09_memory_channel as m`. No `from sims.ks import KS` line.
- Parent `sims` HTML contains `ks.py`, `cml.py`, and `__init__.py`.

## Note NS-residual verdict, quoted

> No parent-fetched leftover body is a 3D Navier–Stokes solver. The live PDE stepper is 1-D periodic Kuramoto–Sivashinsky in `sims/ks.py`.

The same verdict section also states parent status rows **34**, HTTP 200 **34**, HTTP 403 **0**, HTTP 404 **0**, leftover-token zeros, one `residual` hit at `exp08b_laminar_control.py:7`, and one `Kuramoto` hit at `sims/ks.py:1`.

This re-read agrees with that NS-residual verdict.

## Disagreements, unsmoothed

- None on the 34-row census, the 20 raw-text byte-matches, the 11 PNG HEAD records, the leftover jsonl/txt/log cites, the opened source cites, the token-scan counts, or the quoted NS-residual verdict.
- The note labels sections `[verified-by-fetch]`. This check uses `[measured]`.
- The note does not number status 000. This recount found status 000 = 0.
- Parent `sims` HTML byte count 167083 differs from worker 167081. The note already records that the three parent HTML trees were not byte-identical to the worker HTML cache.

## Verdict

Parent status recount 34 = 34 HTTP 200 + 0 HTTP 403 + 0 HTTP 404 + 0 status 000 holds. Opened leftover cites match. Token scans match. The quoted NS-residual verdict holds. The original note was not edited.

commit-safe: yes
