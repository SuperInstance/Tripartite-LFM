# RELAM-EXPERIMENTS-AUDIT — parent re-fetch of unread relam experiments

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T05:18:15Z–05:19:00Z. Live byte-match of six key bodies at 2026-12-31T05:21:01Z. Method: GitHub HTML and `raw.githubusercontent.com` HEAD bodies with User-Agent `grok-desk-research/1.0`. No clones. No experiment run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`TREE-REMAIN-AUDIT.md` left `relam` `experiments/` unread. This file records the parent re-fetch of all 18 experiment files plus the three `sims/` files and `relam/__init__.py`. `ESTATE-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

Live `experiments/` holds **18 files**, all Python, all HTTP 200 on the parent fetch. The only PDE in this tree is 1D periodic Kuramoto–Sivashinsky. `sims/cml.py` is a logistic coupled-map lattice. `exp11` / `exp11b` train a tiny digit-sorting transformer. A case-insensitive scan of the 22 fetched `.py` bodies found no `Navier`, `Stokes`, `Leray`, `incompressible`, `certificate`, `3D`, `Burgers`, `Grid3D`, or `D3Q`. None of the fetched files is a 3D Navier–Stokes solver or a residual certificate.

## HTML trees `[verified-by-fetch]`

| URL | HTTP | Title / oid |
|---|---|---|
| `https://github.com/SuperInstance/relam` | 200 | `GitHub - SuperInstance/relam · GitHub`; default `main`; `currentOid` `2a095f267206484dd901022885dac11759812c3b` |
| `https://github.com/SuperInstance/relam/tree/main/experiments` | 200 | `relam/experiments at main · SuperInstance/relam · GitHub`; **18 files, 0 subdirs**; same oid |

Root HTML lists `bin docs experiments paper relam results sims` plus `.gitignore LICENSE README.md RELAM-APPLICATIONS.md RELAM-PROGRAMME.md ROADMAP.md`. No root `Cargo.toml`, `pyproject.toml`, `setup.py`, or `src/` appears on that tree.

## File table `[verified-by-fetch]`

Line counts and bytes are from the parent HEAD bodies.

| Path | Lines | Bytes | What the file computes | 3D NS solver | Residual certificate |
|---|---|---|---|---|---|
| `experiments/exp01_regimes.py` | 75 | 2580 | KS ladder `L=4π…32π`; Shannon / Rényi-2 / Tsallis-2 / Tsallis-3 on probe increments | No | No |
| `experiments/exp02_arrow.py` | 60 | 2354 | KS ladder; ordinal dTE and spatial TE flux plus surrogate z | No | No |
| `experiments/exp03_relaminarize.py` | 170 | 6634 | KS `L=16π` viscosity quench; energy decay and sliding-window dTE; growth rates | No | No |
| `experiments/exp04_hysteresis.py` | 75 | 2432 | KS `L=16π` `ν` ramp up/down with 50t holds; `E(ν)` gap | No | No |
| `experiments/exp05_capacity.py` | 76 | 2729 | KS ladder; left/right probe symbols; Arimoto–Blahut capacity | No | No |
| `experiments/exp06_decay_events.py` | 118 | 4579 | Near-onset KS `L∈[3π,5.5π]`, 6 seeds, hunt `E<1e-4` decay to `t=20000` | No | No |
| `experiments/exp07_qspectrum.py` | 71 | 2435 | KS ladder; Rényi/Tsallis `H(q)` and slope at `q=1` | No | No |
| `experiments/exp08_shell_te.py` | 93 | 3328 | KS quench; Fourier-shell energies low/mid/high; ordinal dTE | No | No |
| `experiments/exp08b_laminar_control.py` | 91 | 3228 | Same shell dTE on a post-quench laminar field | No | No |
| `experiments/exp09_memory_channel.py` | 148 | 5395 | KS `L=16π`; random `ν` commands; conditional Blahut–Arimoto capacity of rungs A/B/C | No | No |
| `experiments/exp09b_rate_sweep.py` | 66 | 2388 | Same channel at dwell `DT∈{25,100,400}` via `import exp09_memory_channel as m` | No | No |
| `experiments/exp10_pilot.py` | 75 | 2609 | Branch matched KS epochs into quench arms; success `E<1e-4` after 400t | No | No |
| `experiments/exp10_regime_probe.py` | 65 | 2374 | KS `L=16π`, `ν=4`, 1e-2 noise, `t=60000`; count energy-threshold crossings | No | No |
| `experiments/exp10a_payoff_rct.py` | 168 | 6384 | Stratified KS quench RCT at `ν=78`; curvature bit vs success `E<1e-3` | No | No |
| `experiments/exp11_train_hysteresis.py` | 214 | 8814 | Tiny transformer sort-10-digits; LR up/down/reset hysteresis on held-out loss | No | No |
| `experiments/exp11b_train_hysteresis.py` | 216 | 9036 | Same training protocol with a denser LR ladder capped at `1.92e-2` | No | No |
| `experiments/exp12_estimator_swap.py` | 416 | 17806 | Recompute exp05 capacity with bias-corrected estimators; recompute exp04 gap with 16-seed time-averaged `E` | No | No |
| `experiments/figures.py` | 179 | 6085 | Matplotlib figures from committed `results/*.json`; no PDE step | No | No |
| `sims/__init__.py` | 1 | 72 | Package docstring: KS PDE and CML lattice | No | No |
| `sims/cml.py` | 29 | 837 | Coupled logistic map lattice, `f(u)=4u(1-u)` | No | No |
| `sims/ks.py` | 125 | 5309 | 1D KS ETDRK4, periodic, dealiased, numpy | No | No |
| `relam/__init__.py` | 22 | 832 | Estimator exports; `__version__ = "0.1.0"` | No | No |

Live re-fetch at 05:21:01Z of `sims/ks.py`, `experiments/exp03_relaminarize.py`, `experiments/exp10_pilot.py`, `experiments/exp11_train_hysteresis.py`, `experiments/exp10_regime_probe.py`, and `relam/__init__.py` returned HTTP 200 and byte-matched the parent copies.

## Package and KS `[verified-by-fetch]`

`relam/__init__.py:15` is `__version__ = "0.1.0"`. The docstring names transfer entropy, Rényi/Tsallis intermittency, discrete channel capacity, and a hysteresis gap.

`sims/ks.py` integrates the 1D Kuramoto–Sivashinsky equation:

```1:11:sources/converge-20261230/parent-recheck-relam/sims__ks.py
"""1D Kuramoto-Sivashinsky: the canonical laminar->chaos toy.

    u_t = -u u_x - u_xx - u_xxxx,   x in [0, L], periodic

Zero state is linearly stable for L < 2*pi; a ladder of regimes follows:
  L = 4*pi   coherent pulsating structures (ordered)
  L = 8*pi   intermittent turbulent bursts in laminar gaps (THE boundary)
  L = 16*pi  sustained spatiotemporal chaos
  L = 32*pi  developed chaos

Time-stepped with dealiased ETDRK4 (Kassam & Trefethen 2005). Pure numpy.
"""
```

Linear operator and quadratic nonlinearity:

```49:50:sources/converge-20261230/parent-recheck-relam/sims__ks.py
    def _cache_coeffs(self) -> None:
        self.lin = self.k**2 - self.nu * self.k**4
```

```63:65:sources/converge-20261230/parent-recheck-relam/sims__ks.py
    def _nonlin(self, v: np.ndarray) -> np.ndarray:
        u = np.fft.ifft(v).real
        return -0.5j * self.k * np.fft.fft(u * u)
```

The second simulator is a map lattice:

```1:4:sources/converge-20261230/parent-recheck-relam/sims__cml.py
"""Coupled map lattice: the cheap second toy.

    u_{i,t+1} = (1-eps) f(u_{i,t}) + eps/2 [f(u_{i-1,t}) + f(u_{i+1,t})]
    f(u) = 4 u (1 - u)   (fully chaotic logistic)
```

`sims/__init__.py:1` is `"""Toy-model simulators: KS (spacetime PDE) and CML (cheap lattice)."""`.

## What each experiment computes `[verified-by-fetch]`

**exp01** runs KS at four domain sizes and scores Shannon / Rényi / Tsallis on velocity increments (`exp01_regimes.py:1-8`, `:44-50`). It imports `from sims.ks import KS` (`:24`).

**exp02** measures time-reversal dTE and neighbour TE flux on the same KS ladder (`exp02_arrow.py:1-10`, `:33-47`). Import `:29`.

**exp03** develops KS turbulence at `L=16π`, `ν=1`, then raises `ν`. The file states the honesty bound:

```3:8:sources/converge-20261230/parent-recheck-relam/experiments__exp03_relaminarize.py
Protocol (viscosity quench): develop turbulence at L=16π, nu=1, then
raise nu so that nu*k^4 - k^2 > 0 for every active mode (nu > (L/2π)²).
The turbulent field's large scales become linearly stable and drain
through the nonlinear term — the closest 1D supercritical analog of
pipe-flow relaminarization. Honest framing: KS has NO subcritical
bistability, so this measures quench-decay, not puff decay.
```

It then records `E(t)` and sliding-window ordinal dTE (`:39-43`) and linear growth rates from `1e-4` noise (`:111-127`). Import `:36`.

**exp04** ramps `ν` up and down on one KS trajectory and records `E(ν)` (`exp04_hysteresis.py:1-8`, `:25-31`, `:36-44`). The docstring says a strictly supercritical KS overlap should be empty (`:6-8`). Import `:22`.

**exp05** builds a discrete channel from a left-half probe symbol to a right-half probe symbol and maximises capacity with Arimoto–Blahut (`exp05_capacity.py:1-7`, `:51-67`). Import `:24`.

**exp06** hunts unquenched KS decay near onset, `L∈[3π,5.5π]`, six seeds, cap `t=20000` (`exp06_decay_events.py:1-8`, `:25-27`, `:58-90`). Caught tails get sliding-window dTE (`:30-40`). Import `:23`.

**exp07** computes the Rényi/Tsallis q-spectrum of KS probe increments (`exp07_qspectrum.py:1-8`, `:48-58`). Import `:22`.

**exp08** splits the retained KS band into low/mid/high `|k|` shells and measures ordinal dTE through a quench (`exp08_shell_te.py:1-7`, `:43-50`). Import `:23`.

**exp08b** repeats that shell dTE on a laminar post-quench field. The word “residual” here is leftover ordinal structure on a near-zero field:

```3:8:sources/converge-20261230/parent-recheck-relam/experiments__exp08b_laminar_control.py
exp08 shows dTE_high ~ -0.9 persisting to t=765 after a quench. Before
claiming the arrow rides the whole collapse, measure the same statistic on
a LAMINAR control: same L, same nu, but a state that never went turbulent.
If laminar dTE_high is also ~ -0.9, the late-window number is an artifact
floor (ordinal TE on near-zero residual structure), and only the early
windows carry the event signal.
```

Import `:23`.

**exp09** treats KS energy bins as a controlled channel: random `ν` from `{1,2,5,10,20,40,80}`, then conditional capacity of state rungs A/B/C (`exp09_memory_channel.py:11-21`, `:38-43`, `:78-98`). Output path is hardcoded `/root/relam/results/exp09_memory_channel.json` (`:142`). Import `:36`.

**exp09b** sweeps command dwell on that same ladder (`exp09b_rate_sweep.py:1-10`, `:28`). It imports `exp09_memory_channel as m` (`:25`) and `relam.forecast.ba_conditional` (`:26`). It does not itself contain `from sims.ks import KS`. Output path `/root/relam/results/exp09b_rate_sweep.json` (`:60`).

**exp10_pilot** snapshots a KS state, applies a quench for 400t, and scores `E<1e-4` (`exp10_pilot.py:33-40`). The docstring and the code disagree on the arms:

```3:3:sources/converge-20261230/parent-recheck-relam/experiments__exp10_pilot.py
Branches matched turbulent epochs into nu in {40,55,70} arms (400t dwell);
```

```21:21:sources/converge-20261230/parent-recheck-relam/experiments__exp10_pilot.py
ARMS = (74.0, 78.0, 82.0)
```

Import `:18`. Output `/root/relam/results/exp10_pilot.json` (`:66`).

**exp10_regime_probe** runs KS at `ν=4`, `L=16π` for 60000t after 1e-2 noise and counts `E` crossings of `1e-2` (`exp10_regime_probe.py:1-10`, `:25-28`, `:41-47`). The docstring calls `ν=4` a “bistable band”; exp03:7-8 says KS has no subcritical bistability. Import `:23`. Output `/root/relam/results/exp10_regime_probe.json` (`:59`).

**exp10a** is a stratified quench RCT at `ν=78`, success `E<1e-3`, instrument `sign(ddE)` (`exp10a_payoff_rct.py:1-19`, `:39-48`). Import `:37`. Output `/root/relam/results/exp10a_payoff_rct.json` (`:157`).

**exp11 / exp11b** leave the PDE. They import `torch` (`exp11:40`, `exp11b:42`) and define `TinySorter`, a 2-layer transformer (`exp11:76-91`, `exp11b:78`). `exp11b:45` sets `LADDER = [..., 1.92e-2]`. Neither file imports `sims.ks`.

**exp12** regenerates the exp05 KS series and recomputes capacity with bias-corrected estimators; it also re-runs the exp04 ramp on 16 seeds with a tail-mean energy estimator (`exp12_estimator_swap.py:1-11`, `:207-214`, `:337-364`). Import `:72`.

**figures.py** only reads `results/*.json` and writes PNGs (`figures.py:1-3`, `:20-22`). It does not import `sims.ks`.

Direct `from sims.ks import KS` appears in exp01–exp10a and exp12. It does not appear in exp09b, exp11, exp11b, or figures.py.

## Sharpest fluid / NS findings `[verified-by-fetch]`

1. **The only PDE in this tree is 1D KS.** `sims/ks.py:1-3` writes `u_t = -u u_x - u_xx - u_xxxx` on a periodic interval.
2. **No 3D Navier–Stokes solver and no residual certificate** appear in the 18 `experiments/` files, the three `sims/` files, or `relam/__init__.py`.
3. **The repo’s own quench script denies pipe-flow relaminarization.** `experiments/exp03_relaminarize.py:7-8`: “KS has NO subcritical bistability, so this measures quench-decay, not puff decay.”
4. **`exp08b` “residual structure” is an estimator-floor remark**, `experiments/exp08b_laminar_control.py:7`, about ordinal TE on a decayed KS field.
5. **`sims/cml.py:1-4` is a logistic coupled-map lattice**, a second toy.
6. **`exp11` / `exp11b` are training-hysteresis scripts** on a digit-sorting transformer.
7. **Package identity reconfirmed:** `relam/__init__.py:15` is `__version__ = "0.1.0"`. Live HTML oid remains `2a095f267206484dd901022885dac11759812c3b`.
8. **`exp10_pilot` docstring and code name different quench arms.** Docstring `:3` says `{40,55,70}`. Code `:21` sets `ARMS = (74.0, 78.0, 82.0)`.

## Gaps

- Experiments were not executed.
- `results/` JSON/PNG bodies were not fetched.
- `relam/{asymmetry,capacity,entropy,forecast,transfer,windows}.py` were listed on the live `relam/` HTML tree by the worker and were not re-fetched in this parent pass.
- `bin/`, `docs/`, `paper/`, and `results/` HTML trees were not opened in this parent pass.
- `exp09`, `exp09b`, `exp10_pilot`, `exp10_regime_probe`, and `exp10a_payoff_rct` write to hardcoded `/root/relam/results/…`. That is a path fact from the source, not a run result.
- `exp10_regime_probe.py:5-8` calls `ν=4` a bistable band, while `exp03_relaminarize.py:7-8` says KS has no subcritical bistability. The conflict is in the fetched comments.
- The worker SUMMARY described `exp10_pilot` as applying `ν∈{74,78,82}`. That matches the code arms and omits the docstring `{40,55,70}`.
