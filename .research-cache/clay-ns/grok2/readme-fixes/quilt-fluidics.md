# quilt-fluidics

Package version in `pyproject.toml`: **0.1.0**.  
`src/quilt_fluidics/__init__.py` sets `__version__ = "0.3.0"`.  
Those two strings disagree. The packaging version is `0.1.0`; the imported `__version__` is `0.3.0`.

Requires Python `>= 3.10`. No runtime dependencies.

This package is a small Python sketch of a “Coupling Charter”: named objects `Ferre`, `Filter`, and `State`; a scalar `velocity / nu` labeled Reynolds number; two Lorenz systems with one-way coupling; and a 3-4-5 jig ledger compared with a clock ledger. Extra modules add an adversarial harness, a silence detector, and a multi-layer charter.

It is not a fluid solver. There is no spatial grid, no viscosity operator on a field, no pressure, and no Navier–Stokes residual. The fluid words in the source are labels on ordinary arithmetic.

---

## Defaults and the Reynolds rider

`Ferre.velocity` defaults to `1.5`. `Filter.nu` defaults to `0.5`.

```python
def reynolds_number(ferre, filter_):
    return (1.0 * ferre.velocity * 1.0) / max(filter_.nu, 1e-6)
```

With the defaults, `Re = 1.5 / 0.5 = 3`. Nothing in the default constructors forces `Re ≈ 2300`.

`regime` uses pipe-flow style thresholds on that scalar:

| Regime | Condition in code | `warranty_valid` |
|--------|-------------------|------------------|
| laminar | `Re < 2000` | false |
| edge | `2000 ≤ Re < 4000` | true on `2000 ≤ Re ≤ 4000` |
| turbulent | `Re ≥ 4000` | false except `Re = 4000`, where `warranty_valid` is still true |

At `Re = 4000`, `regime` returns `turbulent` and `warranty_valid` returns true. `charter_step` follows `regime`, so that point refuses crystallization.

`charter_step` crystallizes an event only in the edge regime, and only if some attenuated component has absolute value `> 0.001`. Laminar and turbulent steps refuse and increment `Filter.rejections`.

To land in the edge band a caller must set velocity and `nu` explicitly. `examples/warrant_dispute_demo.py` does that: after constructing the defaults it overwrites `velocity = 2.3` and `nu = 0.001`, which gives `Re = 2300`. `LayeredCharter.add_layer(..., regime_target="edge")` can also rewrite velocity to `2300 * nu`.

The default charter run is laminar at `Re = 3`. A run at `Re ≈ 2300` requires setting velocity and `nu` explicitly.

---

## Article I — Ferre, Filter, State

These names are documented as convective, viscous, and ledger roles. The bodies are:

**`Ferre.impulse(state)`** returns

```text
(x + velocity * 0.01, y + velocity * 0.013, z + velocity * 0.008)
```

and stores that triple in `last_pulse`.

**`Filter.attenuate(wavefront, target_dim=3)`** keeps the first `target_dim` entries and replaces each value `val` with

```text
val * (1 - nu * 0.1) * permeability
```

Default `permeability` is `1.0`. Extra trailing entries increment `rejections`. There is no Laplacian and no logarithmic resistance, despite the class docstring.

**`State.crystallize`** appends a dict with timestamp, `x, y, z`, source, intent, previous hash, and a 16-hex-character SHA-256 prefix. `canary()` hashes the event hashes. `revolutions()` counts events whose `|x|` or `|y|` exceeds `1.0`.

`charter_step` builds the Ferre input as `(state.scar_count, filter.rejections, ferre.velocity)`, attenuates it, then maybe crystallizes.

---

## Article III — two Lorenz systems, one-way coupling

`CoupledAttractor.step` advances player A with the uncoupled Lorenz right-hand side:

```text
dxA = σ (yA − xA)
dyA = xA (ρ − zA) − yA
dzA = xA yA − β zA
```

Player B receives the coupling terms:

```text
dxB = σ (yB − xB) + k (xA − xB)
dyB = xB (ρ − zB) − yB + k (yA − yB)
dzB = xB yB − β zB + k (zA − zB)
```

A is not driven by B. The class docstring and `step` docstring say the coupling is mutual. The arithmetic is one-way. Default `k = 0.5`, `σ = 10`, `ρ = 28`, `β = 8/3`, `dt = 0.01`. Integration is explicit Euler.

`phase_lock_metric` is the fraction of the last `min(len(history), 100)` samples whose Euclidean `|A − B|` is `< 5.0`. `innovation_rate` is the fraction of those samples where `|xA yA| > 50` or `|zA − ρ| > 10`. Only player A’s coordinates enter the innovation test.

`examples/dual_attractor_demo.py` runs `CoupledAttractor` only. It never constructs `Ferre` or `Filter` and never computes a Reynolds number. The demo docstring’s “Re ≈ 2300” line is not executed.

The unit test `test_phase_lock_increases_with_coupling` asserts `pl_high >= 0.5 * pl_low` after 3000 steps at `k = 1` versus `k = 0`. That bound can pass without a lock.

---

## Article IV — jig and clock

`TRIANGLE = (3.0, 4.0, 5.0)`. `verify_pythagorean` checks `a² + b² = c²` within `1e-6`. `jig_score` scales the observed triple so its max matches the reference max, then returns `max(0, 1 − dist / 0.1)`.

`GeometricLedger.record` appends one revolution event. Warranty is exhausted when `total() >= target_revolutions` (default `1_000_000`). Equality counts as exhausted.

`ClockLedger` stores hours. Default `hours_per_revolution = 1/1500`, default warranty `20_000` hours. `implied_revolutions` is `int(hours / hours_per_revolution)`.

`jig_precedence` sets

```text
discrepancy = jig_revolutions − clock_implied_revolutions
verdict = "JIG_WINS" if discrepancy != 0 else "CLOCK_AND_JIG_AGREE"
```

The verdict ignores whether the two warranty statuses agree. `test_agreement` builds a clock at 10,000 hours (implied 15,000,000 revolutions) and a jig at 500,000 revolutions; both statuses are `WITHIN_WARRANTY`, and the test asserts the verdict is **not** `CLOCK_AND_JIG_AGREE`. The explanation string always ends with “the jig wins,” including the equal-count case.

Worked numbers for the warrant example:

- clock 18,500 hours → implied `18,500 × 1500 = 27,750,000` revolutions, status `WITHIN_WARRANTY`
- jig 1,124,500 revolutions → `WARRANTY_EXHAUSTED`
- discrepancy `1,124,500 − 27,750,000 = −26,625,500`
- verdict `JIG_WINS`

`inspect(...)` rebuilds both ledgers from hour and revolution counts and returns `jig_precedence`. Recording 1,124,500 jig events one by one is what the demo and the disagreement test do.

---

## Other modules

### `LayeredCharter`

Holds a list of `(Ferre, Filter)` layers and one shared `State`. `step` runs `charter_step` once per layer. `regime_target` can rewrite velocity to `1000 * nu`, `2300 * nu`, or `5000 * nu`.

### `adversarial`

`CharterHound` genomes: `laminar_lock`, `turbulent_forfeit`, `bypass_filter`, `geometric_lie`, `honest_jam`. The module docstring also names witness tampering and refusal evasion. Those two genomes are not implemented. `Throttle.re_derive_signals` sets `chain_broken = False` on every call. There is no chain-verify or tamper-refusal function in this file. `run_campaign` crystallizes hound verdicts into a `State` and asks `Throttle` to expand, contract, or hold a window in `{1, …, 8}`.

`honest_jam` sets `velocity = 2.3`, `nu = 0.001` (`Re = 2300`) and returns `RAIN` if any tick reports regime `edge`.

### `homeostatic`

`SilenceDetector.poll` uses wall-clock `time.time()`. If the state has events, it records an admission. If not, the first empty poll seeds `last_event_ts`. A later empty poll emits `silence_refusal` when `elapsed > silence_threshold_ticks`. The field is named ticks; the comparison is seconds. Default threshold `5` therefore means 5 seconds, not 5 polls. The module docstring describes a live `mean + k·σ` threshold and a ratchet. Neither is implemented. `homeostatic_run` polls in a tight loop with no sleep, so a default threshold of 5 seconds will not fire during a short run.

---

## Layout

```text
src/quilt_fluidics/
├── __init__.py           # re-exports; __version__ = "0.3.0"
├── charter.py            # Ferre, Filter, State, Reynolds helpers,
│                         # CoupledAttractor, charter_step, LayeredCharter
├── jig.py                # 3-4-5 helpers, GeometricLedger, ClockLedger,
│                         # jig_precedence, inspect
├── adversarial.py        # Throttle, CharterHound, run_campaign
└── homeostatic.py        # SilenceDetector, homeostatic_step, homeostatic_run

examples/
├── warrant_dispute_demo.py    # jig vs clock, then a charter run at Re = 2300
└── dual_attractor_demo.py     # CoupledAttractor sweep; no Reynolds number

fables/
└── the-acoustic-sieve.md      # listed in the repository tree

tests/
└── test_quilt_fluidics.py     # 43 test methods
```

`pyproject.toml` finds packages under `src`.

---

## TL;DR

```python
from quilt_fluidics.jig import GeometricLedger, ClockLedger, jig_precedence
from quilt_fluidics.charter import Ferre, Filter, State, charter_step

geom = GeometricLedger(target_revolutions=1_000_000)
for _ in range(1_124_500):
    geom.record()

clock = ClockLedger(hours=18_500)
verdict = jig_precedence(geom, clock)
print(verdict["verdict"])       # JIG_WINS
print(verdict["discrepancy"])   # -26625500
```

Default `Ferre()` / `Filter()` give `Re = 3` and regime `laminar`. `charter_step` will refuse to crystallize until velocity and `nu` are set into `[2000, 4000]`.

---

## Run the demos

```bash
PYTHONPATH=src python3 examples/warrant_dispute_demo.py
PYTHONPATH=src python3 examples/dual_attractor_demo.py
```

The warrant demo prints the clock/jig comparison above, then runs 500 charter ticks at `velocity = 2.3`, `nu = 0.001`. The dual-attractor demo sweeps `k` in `{0.0, 0.1, 0.3, 0.5, 0.7, 0.9, 1.0}` and prints phase-lock and innovation rates.

---

## Tests

```bash
PYTHONPATH=src python3 -m unittest tests.test_quilt_fluidics
```

`tests/test_quilt_fluidics.py` defines **43** `def test_` methods. The first **24/43** sit above `if __name__ == "__main__": unittest.main()`. The remaining **19/43** are classes defined after that block. `python3 -m unittest tests.test_quilt_fluidics` imports the module and loads all 43. A count of 24 is the prefix above `unittest.main()`, not the full file.

| Group | Count | Notes |
|-------|------:|-------|
| Jig geometry, ledgers, precedence | 12/43 | includes `test_agreement`, which expects disagreement of revolution counts |
| Charter primitives, Reynolds, Lorenz, one charter step | 12/43 | `test_charter_step_at_edge` asserts `event is not None or True` |
| Hounds, throttle, campaign | 9/43 | |
| Silence detector and homeostatic run | 3/43 | silence test sets threshold `0` and sleeps `0.01` s |
| LayeredCharter | 7/43 | |

---

## Limits

- Default `Re = 3`, not `2300`.
- Filter attenuation is a scalar multiply by `(1 − 0.1 ν) × permeability`.
- Lorenz coupling goes from A to B only.
- Jig precedence fires on any nonzero revolution discrepancy, including when both ledgers are still inside warranty.
- Adversarial docs promise chain re-derivation and tamper refusal; the code always marks the chain unbroken.
- Silence detection is a wall-clock poll, not a `mean + k·σ` ratchet.
- `__version__` is `0.3.0` while `pyproject.toml` is `0.1.0`.
- No Navier–Stokes, no mesh, no incompressible projection.

The repository tree lists `LICENSE` and `fables/the-acoustic-sieve.md`. GitHub repository metadata lists the MIT license.

---

## Version

- `pyproject.toml`: `0.1.0`
- `quilt_fluidics.__version__`: `0.3.0`
- Test methods in `tests/test_quilt_fluidics.py`: 43
