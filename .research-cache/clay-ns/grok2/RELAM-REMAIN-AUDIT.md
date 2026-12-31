# RELAM-REMAIN-AUDIT — parent re-fetch of leftover relam results and the KS stepper

Access date: 2026-12-30. Lane: grok2. Parent window: `2026-12-31T05:54:43Z`–`05:55:45Z`. Cache: `sources/converge-20261230/parent-recheck-relam-remain/`. Method: GitHub HTML trees, `raw.githubusercontent.com` GET for text bodies, and HTTP HEAD for PNG files. No clones. No experiment run. Every sharp row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

The relam-remain worker SUMMARY covered 51 HTTP 200 requests. This parent pass re-fetched the leftover text results, the KS stepper, `forecast.py`, a sample of experiment importers, the three HTML trees, and the 11 PNG HEAD records. All 20 parent raw text bodies byte-matched the worker cache. The three parent HTML trees returned HTTP 200; their bytes were not identical to the worker HTML cache. `ESTATE-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

Parent status rows: **34**. HTTP 200: **34**. HTTP 403: **0**. HTTP 404: **0**.

No parent-fetched leftover body is a 3D Navier–Stokes solver. The live PDE stepper is 1-D periodic Kuramoto–Sivashinsky in `sims/ks.py`.

Case-insensitive scan of the parent leftover `.jsonl`, `.txt`, and `.log` bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`, `residual`, and `Kuramoto`: **0**.

Case-insensitive scan of the parent raw text bodies:

- `residual` once: `experiments/exp08b_laminar_control.py:7`, ordinal transfer-entropy language on a laminar KS control.
- `Kuramoto` once: `sims/ks.py:1`.
- `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`: **0**.

## Sharp cites `[verified-by-fetch]`

| Body | What the parent fetch shows |
|---|---|
| `sims/ks.py` | `:1` `1D Kuramoto-Sivashinsky`. `:3` `u_t = -u u_x - u_xx - u_xxxx`, periodic. `:20` default `nu = 1.0`. `:40-44` viscosity quench, called the cleanest 1D analog of relaminarization. `:50` `self.lin = self.k**2 - self.nu * self.k**4`. |
| `sims/__init__.py` | `:1` names KS as a spacetime PDE toy and CML as a cheap lattice. |
| `relam/forecast.py` | `:7` streams controlled KS trajectories. `:11` drives a live KS run. `:43` `from sims.ks import KS`. `:70` and `:190` construct `KS(L=L, N=256, h=0.1, seed=seed)`. |
| `experiments/exp03_relaminarize.py` | `:7-8` says KS has no subcritical bistability and the run measures quench-decay, not puff decay. `:36` imports `KS`. `:145-148` repeats that KS is supercritical. |
| `experiments/exp01_regimes.py` | `:24` `from sims.ks import KS`. |
| `experiments/exp04_hysteresis.py` | `:22` `from sims.ks import KS`. |
| `experiments/exp08b_laminar_control.py` | `:23` `from sims.ks import KS`. |
| `experiments/exp09b_rate_sweep.py` | `:25` imports `exp09_memory_channel as m`. No `from sims.ks import KS` line. |
| `results/exp06_decay_events.jsonl` | 36 JSON rows. All 36 have `censored: true` and `t_dead: null`. |
| `results/relam_governor_orin_cache.jsonl` | 160 cache rows. |
| `results/exp10_pilot.txt` | `:1-4` `ComplexWarning` from `/root/relam/sims/ks.py:94` and `:95`. `:25-27` `nu=40/55/70` success `1.00 (20/20)`. `:28` writes `/root/relam/results/exp10_pilot.json`. |
| `results/exp10_pilot2.txt` | `:21-23` `nu=45/55/65` success `0.00 (0/20)`. `:24` writes the same `exp10_pilot.json` path. |
| `results/exp10_pilot6.txt` | `:21-23` `nu=74/78/82` success `0.00 (0/20)`. `:24` writes the same `exp10_pilot.json` path. |
| `results/night-tick.log` | `:1` first night tick `2026-12-22T18:44:52+08:00`. `:2042` last night tick `2026-12-25T00:17:32+08:00`. 29 `=== night tick` headers. 28 `tick complete` lines. Last line `:2120` is `OK figures`. |

PNG HEAD records, parent fetch: all 11 returned HTTP 200, `Content-Type: image/png`, and the same `Content-Length` values recorded by the worker. PNG bodies were not downloaded.

Parent HTML trees returned HTTP 200 for `results`, `sims`, and `experiments`. The parent `sims` tree contains `ks.py`, `cml.py`, and `__init__.py`.

## Gaps

- The parent pass did not re-fetch every experiment importer named in the worker SUMMARY. It re-fetched `forecast.py`, `exp01`, `exp03`, `exp04`, `exp08b`, `exp09b`, `exp11`, and `figures.py`.
- Parent JSON results under `results/*.json` were not re-fetched in this leftover pass.
- PNG pixel content was not inspected.
- Experiments were not executed.
- Repo docs were outside this leftover-results pass.
- HTML trees were re-fetched HTTP 200 and were not byte-identical to the worker HTML cache.

## Seams

1. `sims/ks.py` can step the 1-D Kuramoto–Sivashinsky equation today. `forecast.py` imports that stepper.
2. The leftover result texts record KS quench logs, censored decay rows, night-tick reruns, and an LLM cache. None of those leftover texts names Navier–Stokes.
