# CONSERVATION-BEYOND58-BODIES — named source census of landed conservation-search-beyond58 bodies

Access date: 2026-12-30 host local. Lane: grok2. Read window UTC: **2026-12-31T05:38:46Z–05:40:18Z**. Fetch dir: `sources/converge-20261230/conservation-search-beyond58/`. Query in `names.json`: `user:SuperInstance conservation`. Method: landed files only. No git. No clone. No `cargo test`. No README edits. No HTTP fetch this pass. Fetch and elan/lean processes were left untouched. `CONSERVATION-SEARCH-BEYOND58.md` and `ESTATE-AUDIT.md` were left unchanged. Claim-binder design files were not read. One-lens evidence, not a Clay verdict. Labels: `[measured]`, `[inferred]`, `[unverified]`.

The committed README census `CONSERVATION-SEARCH-BEYOND58.md` records that source bodies under `raw/` were not read in that pass. This note is the source-body census of the same 117 `new_names`.

## Cache identity `[measured]`

`fetch-log.jsonl` at read time: **1029** lines, **146442** bytes, sha256 `8735262d80d7e87f5c66aed2bfe4fc11f79b8bc485b48897a77267efaeb93f5d`, last row `{"t": "2026-12-31T05:28:50Z", "kind": "crates-extra", "crate": "conservation-sheaf-flow", "status": 200}`. `fetch-end.txt` reads **2026-12-31T05:29:42Z**. `names.json` `new_names` count: **117**. `raw/` holds **117** directories, one per new name, and no extra name. Dir file count: **1504**. `raw/` file count: **1084**.

Every named body required for a cite in this note was already landed. No new HTTP fetch was started.

| Marker | UTC |
|---|---|
| `fetch-end.txt` | 2026-12-31T05:29:42Z |
| `fetch-log.jsonl` last row | 2026-12-31T05:28:50Z |
| `SUMMARY.md` mtime | 2026-12-31T05:30:18Z |
| this read | 2026-12-31T05:38:46Z–05:40:18Z |

## Landed raw status files `[measured]`

Recount of every `raw/**/*.status` file. Each status file contains a bare integer. HTTP 403 is counted on its own row. Status 0 is counted on its own row.

| Status | Count |
|---|---:|
| HTTP 200 | **322** |
| HTTP 404 | **323** |
| HTTP 403 | **0** |
| Status 0 | **0** |
| Other | **0** |
| Total `raw/**/*.status` | **645** |

322 + 323 + 0 + 0 + 0 = 645.

Every HTTP 200 status has a matching non-empty or empty body file. Every HTTP 404 status has no body file. No landed body lacks a `.status` sidecar. One HTTP 200 body is empty: `raw/caas-api/tests____init__.py` (0 bytes).

### Raw status by probed filename `[measured]`

The first-pass probes wrote five status files for every new name: `README.md`, `Cargo.toml`, `pyproject.toml`, `src/lib.rs`, `src/main.rs`. That is 117 × 5 = **585**. The remaining **60** status files are follow-up and extra implementing paths, all HTTP 200.

| Probe | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| `README.md` | 113 | 4 | 0 | 0 |
| `Cargo.toml` | 69 | 48 | 0 | 0 |
| `pyproject.toml` | 5 | 112 | 0 | 0 |
| `src/lib.rs` | 65 | 52 | 0 | 0 |
| `src/main.rs` | 10 | 107 | 0 | 0 |
| follow-up / extra implementing paths | 60 | 0 | 0 | 0 |
| **raw total** | **322** | **323** | **0** | **0** |

113 + 69 + 5 + 65 + 10 + 60 = 322. 4 + 48 + 112 + 52 + 107 = 323.

`token-wavelet` nested crate files are in the follow-up 60: `token-wavelet/Cargo.toml`, `token-wavelet/src/lib.rs`, `token-wavelet/src/conservation.rs`, each HTTP 200.

### Log agreement `[measured]`

`fetch-log.jsonl` `kind=raw` rows: 610, status 200: **287**, status 404: **323**, status 403: **0**, status 0: **0**. Later `raw-followup` 14 and `raw-extra` 21 are all status 200. 287 + 14 + 21 = 322 landed raw HTTP 200 statuses. The 16 `readme-alt` rows are HTTP 404 and are not stored as extra `README.md.status` files.

Whole-log status 403: **0**. Whole-log status 0: **5**, all `kind=html`.

### HTML and crates.io status files, recorded separately `[measured]`

These are outside `raw/`. They are listed so status 0 and HTTP 403 stay distinct from the raw recount.

| Tree | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| `html/**/*.status` | 117 | 0 | 0 | 5 |
| `crates/**/*.status` | 40 | 84 | 0 | 0 |
| every `*.status` in this fetch dir | — | — | **0** | **5** |

The five HTML status-0 files are first-pass `html/<name>/repo.status` for `cognitive-ecology`, `lau-agent-lifecycle`, `noether-guard`, `si-validator`, and `spectral-graph-core`. Each has `repo.retry.status` **200**. Status 0 here is a transport failure.

## Source-body coverage of the 117 names `[measured]`

A **source body** is a landed `raw/<name>/` file other than `README.md`, `record.json`, and `*.status`. Manifests (`Cargo.toml`, `pyproject.toml`, nested `token-wavelet/Cargo.toml`) count as source bodies. `README.md` is a README body.

| Item | Count |
|---|---:|
| New names | **117** |
| Names with at least one landed source body | **115** |
| README-only names | **2** |
| Names with no landed README and no source body | **0** |
| Landed README bodies | 113 |
| Landed source bodies | **209** |
| of which manifests | 75 |
| of which `index.html` | 5 |
| of which other implementing files | 129 |
| Empty HTTP 200 source bodies | 1 (`caas-api/tests____init__.py`) |

115 + 2 = 117. 75 + 5 + 129 = 209.

Kind split of the 117:

| Kind | Count | Names |
|---|---:|---|
| Implementing source | **110** | all names except the two README-only names and the five HTML-only names |
| HTML-only source | **5** | `si-conservation-gauge-live`, `spectral-explorer`, `spectral-graphing-calculator`, `plato-observation`, `ecosystem-dashboard` |
| README-only | **2** | `conservation-law-demo`, `hermit-crab` |

The four README HTTP 404 names still have a landed source body:

| Name | README.md | Landed source body |
|---|---:|---|
| `spectral-graphing-calculator` | 404 | `index.html` |
| `delta-clt` | 404 | `live_experiment.py` |
| `plato-observation` | 404 | `index.html` |
| `recovered-copy-20260824-si-exocortex-rs` | 404 | `si-exocortex-rs-0.1.0/src/lib.rs` |

README-only details `[measured]`:

- `conservation-law-demo`: landed `README.md` 147 bytes. `record.json` tree lists one blob, `README.md`. Guessed `Cargo.toml`, `pyproject.toml`, `src/lib.rs`, `src/main.rs` are HTTP 404. README text: three conservation-law fences that return HTTP 429.
- `hermit-crab`: landed `README.md` 2114 bytes. `record.json` tree lists 12 markdown/license blobs and no implementing source. Guessed manifests and `src/lib.rs` / `src/main.rs` are HTTP 404. README tracks a memory/context conservation ratio across hardware-shell migrations.

## NS / continuum grep of landed raw bodies `[measured]`

Case-insensitive grep of every landed `raw/` body, including the 113 README bodies, the 5 `index.html` bodies, and the 209 source bodies, for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`:

| Term | Raw-body hits |
|---|---:|
| navier | **0** |
| stokes | **0** |
| leray | **0** |
| incompressible | **0** |
| continuum | **0** |
| **Total hit paths** | **0** |

Hit paths: none. No hit is an NS residual certificate. No hit is a word in a README or HTML body, because the five strings are absent from every landed raw body.

The same five strings appear in fetch-dir notes, which are not repository bodies: `SUMMARY.md` lines 35, 37, 45, 56 and `table-fragment.md` line 1 (`Continuum / NS?` column header). `html/` excerpts and `crates/` JSON in this dir also returned 0 hits for the five strings.

Adjacent residual / Laplacian strings that did appear in landed raw bodies are graph, ternary, wavelet, or eigen residuals. None of those strings is an NS residual. Examples:

- `spectral-graphing-calculator/index.html:158-159,185` — `FLUX Residual Decomposition`, `L_composed − L_A − L_B`, graph Laplacian `L = D − W`.
- `fleet-sim-rs/src/main.rs:73-77,80-87` — partition residual `|(γ + η) − C|` and ternary-cancellation `δ(n)`.
- `superinstance-ternary-wavelet/src/lib.rs:48,61` — leftover wavelet trits named `residual`.
- `spectral-deadband/README.md:115-116` — eigen residual `‖Ax − λx‖`.
- `lau-noether-agents/README.md:164` — README table names `discrete_euler_lagrange_residual()`. The `discrete` module body did not land.

## Spot-reads of named implementing bodies `[measured]`

All seven named bodies were present, HTTP 200, and read in full or through the conservation check.

### `token-wavelet` `token-wavelet/src/conservation.rs`

Landed as `raw/token-wavelet/token-wavelet__src__conservation.rs`, 7309 bytes, status 200. Nested `token-wavelet/src/lib.rs:1-11` exports `conservation`, `wavelet`, and `spectral`; the wavelet and spectral module bodies did not land.

The landed conservation body is a token-spend budget cap:

```43:52:sources/converge-20261230/conservation-search-beyond58/raw/token-wavelet/token-wavelet__src__conservation.rs
/// One-sided conservation law: spending can go up, but must not exceed budget
/// without warning. This implements a "soft cap" with progressive warnings.
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ConservationLaw {
    /// Budgets in priority order (daily, weekly, monthly)
    pub budgets: Vec<Budget>,
    /// Warning threshold as fraction of budget (0.0–1.0)
    pub warning_threshold: f64,
    /// Overage allowed before hard block (0.0–1.0, as fraction of budget)
    pub overage_tolerance: f64,
```

`check` computes remaining tokens, utilization percent, warning, and overage (`:80-108`). Default budgets are 1e6 daily, 5e6 weekly, 2e7 monthly (`:58-62`). This is a one-sided spend tracker.

### `vessel-constellation` `src/conservation.rs`

Landed as `raw/vessel-constellation/src__conservation.rs`, 4173 bytes, status 200. `src/lib.rs:1-5` describes an N-body metaphor of software vessels.

```1:6:sources/converge-20261230/conservation-search-beyond58/raw/vessel-constellation/src__conservation.rs
//! Conservation laws: total energy and angular momentum.
//!
//! L = Σ mᵢ(rᵢ × vᵢ) is conserved.
//! E = KE + PE is conserved.
//! Both should remain constant (within numerical tolerance) during
//! time evolution.
```

`energy_conserved` is a relative `f64` drift test (`:38-41`). `angular_momentum_conserved` applies the same relative test per component (`:44-51`). Finite particle sums, not a continuum operator.

### `noether-guard`

Landed: `src/conservation.rs` 2986 B, `src/monitor.rs` 8299 B, `src/drift.rs` 1770 B, `src/lib.rs` 11357 B, `Cargo.toml`. Status 200 on each.

`src/lib.rs:1-10` describes a runtime monitor for caller-supplied energy, momentum, and angular-momentum samples. The landed checker compares those samples to a reference:

```30:33:sources/converge-20261230/conservation-search-beyond58/raw/noether-guard/src__conservation.rs
    /// Check whether `value` is conserved within tolerance.
    pub fn is_conserved(&self, value: f64) -> bool {
        (value - self.initial_value).abs() <= self.tolerance
    }
```

`ConservationMonitor::tick` takes `values: &[f64]` and flags a law when the worst component drift from the captured or caller reference exceeds tolerance (`src/monitor.rs:116-188`, drift fold `:158-176`). `newtonian` expects 7 caller values (`:36-37,19`). `DriftDetector` records those scalar drifts (`src/drift.rs:22-31`). The crate does not integrate a PDE.

`src/lib.rs` also names `renormalize`, `report`, and `symmetry`. Those three module bodies did not land.

### `constraint-dialect` `lib/Transforms/ConservationCheck.cpp`

Landed as `raw/constraint-dialect/lib__Transforms__ConservationCheck.cpp`, 4999 bytes, status 200.

```1:12:sources/converge-20261230/conservation-search-beyond58/raw/constraint-dialect/lib__Transforms__ConservationCheck.cpp
//===- ConservationCheck.cpp - Verify I_vert + I_horiz Conservation -------===//
//
// This transform pass walks the IR, finds all constraint.tension ops,
// sums their results (I_vert values), computes a corresponding I_horiz
// from voice_lead ops, and inserts constraint.conserve ops to verify
// the conservation law:
//
//   |I_vert + I_horiz - expected_sum| < tolerance
//
// The expected_sum is computed from the total tension observed in the
// module, and tolerance defaults to 0.15 (the coefficient of variation
// from the SuperInstance research corpus).
```

The pass sums tension and voice-lead values (`:50-103`) and inserts `ConserveOp` with hardcoded `expectedSum = 4.2` and `tolerance = 0.15` (`:109-123`). Comment at `:111-114` says the expected sum is the current observed sum, so the first module check passes. Musical-IR bookkeeping.

### `negative-space-core-python` `conservation_law.py`

Landed as `raw/negative-space-core-python/src__negative_space_core__conservation_law.py`, 1829 bytes, status 200.

```1:22:sources/converge-20261230/conservation-search-beyond58/raw/negative-space-core-python/src__negative_space_core__conservation_law.py
"""ConservationLaw — verify avoidance ratio is conserved across scales."""

import math
from dataclasses import dataclass, field


@dataclass
class ConservationLaw:
    """Verify that avoidance ratio is conserved across population scales."""
    threshold: float = 0.01
    results: dict[int, tuple[float, float]] = field(default_factory=dict)

    def test_scale(self, pop_size: int, avoid_ratios: list[float]) -> bool:
        """Test conservation at a given scale. Returns True if std < threshold."""
        if not avoid_ratios:
            self.results[pop_size] = (0.0, 0.0)
            return True
        mean = sum(avoid_ratios) / len(avoid_ratios)
        variance = sum((r - mean) ** 2 for r in avoid_ratios) / len(avoid_ratios)
        std = math.sqrt(variance)
        self.results[pop_size] = (mean, std)
        return std < self.threshold
```

The check is population standard deviation of avoidance ratios against `0.01`.

### `lau-math-chapel` `LauConservation.chpl`

Landed as `raw/lau-math-chapel/LauConservation.chpl`, 6945 bytes, status 200. `record.json` tree also lists `LauLaplacian.chpl`, `LauHeatKernel.chpl`, `LauMatrix.chpl`, `LauAgentFleet.chpl`. Those four bodies did not land. The conservation body imports them (`:3`).

```19:21:sources/converge-20261230/conservation-search-beyond58/raw/lau-math-chapel/LauConservation.chpl
    proc isConserved(): bool {
      return abs(value - expectedValue) < tolerance;
    }
```

Fleet checks: kinetic-energy change (`:29-32`), active-agent count as “mass” (`:35-38`), velocity-energy sums as momentum (`:41-52`). `verifyLaplacianQuadratic` compares `xᵀ L x` on a CSR graph Laplacian to the edge-difference sum (`:152-173`). `verifyContractivity` compares heat-kernel output norms (`:176-183`). `distributedNoetherCharge` sets `expected` equal to the reduced total on that call (`:186-193`). Graph and fleet reductions.

### `symplectic-opt` `src/conservation.rs`

Landed as `raw/symplectic-opt/src__conservation.rs`, 4609 bytes, status 200. `src/lib.rs:8-16` describes Hamiltonian training helpers.

```3:12:sources/converge-20261230/conservation-search-beyond58/raw/symplectic-opt/src__conservation.rs
/// A conservation law: a quantity that should remain constant during dynamics.
pub trait ConservationLaw {
    /// Name of the conserved quantity.
    fn name(&self) -> &str;
    /// Compute the quantity from state (q, p).
    fn compute(&self, q: &[f64], p: &[f64]) -> f64;
    /// Check if conservation is satisfied within tolerance.
    fn is_conserved(&self, initial: f64, current: f64, tolerance: f64) -> bool {
        (initial - current).abs() < tolerance
    }
}
```

`EnergyTracker` default tolerance is `0.01` (`:37`). `is_conserved` requires every recorded energy within that absolute band of the initial value (`:77-81`). `MomentumConservation` compares caller momentum components (`:100-107`). Finite-dimensional Hamiltonian bookkeeping.

## Additional conservation / spectral / Laplacian bodies `[measured]`

These landed bodies look like the same family. Each was opened far enough to see the operator or check.

| Body | What the landed lines compute |
|---|---|
| `spectral-graph-core/src/lib.rs:144-159,359-364` | Dense combinatorial Laplacian `L = D − A` on a finite graph. Conservation ratio `λ₂ / λ_max` of the normalized Laplacian. |
| `conservation-spectral-zig/src/conservation.zig:6-45,48-56` | Conservation ratio = variance of consecutive differences of `attr ⊙ eigenvector`. Spectral gap = largest consecutive eigenvalue gap. |
| `conservation-spectral-topology-c/src/spectral.c:17-18,52-67` | Sparse graph Laplacian `L = D − A` from simplicial-complex edges. |
| `conservation-spectral-ada/conservation_spectral.adb:16-39` | Validates a square Laplacian by near-zero row sums and non-positive off-diagonals. |
| `conservation-spectral-opencl/src/conservation_spectral_cl.c:1-5,36-40` | OpenCL host that names Laplacian and power-iteration kernels. Kernels were not launched. |
| `octomap-conservation-poc/analysis.py:1-8,20-22,33-41` | Voxel adjacency graph, then Laplacian / conservation ratios via a sibling `conservation-spectral-python` import. |
| `spectral-explorer/index.html:462-474` | Browser `buildLaplacian`: `L[i][i] = deg`, `L[i][j] = −A[i][j]`. |
| `spectral-graphing-calculator/index.html:185-186` | Same graph Laplacian and normalized Laplacian on a weight matrix. |
| `plato-observation/index.html:133-144` | Power iteration on a graph Laplacian for a Fiedler-value sketch. |
| `si-conservation-diffusion/src/lib.rs:3-8,54-57,63-80` | Graph neighbor diffusion of `γ`/`η` budgets. `verify_conservation` is `abs(Σ(γ+η)−C) < 1e-8`. The comment names the graph heat equation `ẋ = −L·x`. |
| `symplectic-physics/src/conservation.f90:8-32,34-46` | Relative Hamiltonian drift on a stored `(q,p)` trajectory; determinant compare of caller matrices. |
| `lau-noether-agents/src/noether.rs:1-4,42-51,19-26` | Finite-dimensional Noether charge `Q = Σ p_i δq_i`; invariance check at `eps = 1e-6`. |
| `lau-calm-noether/src/noether.rs:47-66` | Charge equality before and after a multi-agent update, within caller tolerance. |
| `lau-conservation-experiment/src/conservation.rs:1-6` | Claims Landauer + free energy + H¹ ≈ constant. Tracker of those three scalars. |
| `field-dynamics-sim/simulation.py:1-4,16-29` | 20-agent 2D field sim; imports sibling `conservation_spectral`. |
| `caas-api/app/core.py:1,7-15` | FastAPI bridge that imports `build_laplacian` from `conservation_spectral`. |
| `conservation-sheaf-flow-c/src/conservation_sheaf.c:16-28` | Graph adjacency from an edge list. |
| `si-runtime-js/src/spectral.ts:1-14` | Power-iteration ranker on a caller matrix. |
| `fleet-sim-rs/src/main.rs:73-77` | Residual `abs((γ+η)−C)`. |
| `conservation-law-v2/src/lib.rs:1,50-53` | Docs say `proving`; `is_conserved` is max scalar drift `≤ tolerance`. |
| `oxide-energy-balance/src/lib.rs:4-5,16-17` | Docs say `Proves`; `Energy::is_conserved` compares integer trit sums. |

`si-conservation-diffusion` is the closest landed wording to a continuum heat equation. The implemented step is a neighbor-sum on a finite agent graph (`src/lib.rs:71-75`), followed by a budget-sum check (`:54-57`).

## Named source table `[measured]`

README column is landed `README.md.status`. Source bodies are landed non-README files under `raw/<name>/`. Kind is implementing, HTML-only, or README-only.

| Name | README | Landed source bodies | Kind |
|---|---:|---|---|
| `conservation-spectral-zig` | 200 | `src/conservation.zig` | implementing |
| `si-conservation-diffusion` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `conservation-law-demo` | 200 | none | README-only |
| `conservation-spectral-opencl` | 200 | `src/conservation_spectral_cl.c` | implementing |
| `spreadsheet-conservation-wasm` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `lau-conservation-experiment` | 200 | `Cargo.toml`, `src/lib.rs`, `src/conservation.rs` | implementing |
| `edge-conservation-rs` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `conservation-spectral-ada` | 200 | `conservation_spectral.adb` | implementing |
| `octomap-conservation-poc` | 200 | `analysis.py` | implementing |
| `si-conservation-gauge-live` | 200 | `index.html` | HTML-only |
| `conservation-spectral-topology-c` | 200 | `src/spectral.c` | implementing |
| `conservation-sheaf-flow-c` | 200 | `src/conservation_sheaf.c` | implementing |
| `conservation-law-v2` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `graph-neural` | 200 | `Cargo.toml`, `src/lib.rs`, `src/main.rs` | implementing |
| `cospectral-explorer` | 200 | `cospectral_explorer.py` | implementing |
| `linguistic-spectral` | 200 | `linguistic_spectral.py` | implementing |
| `spectral-explorer` | 200 | `index.html` | HTML-only |
| `spacedrive` | 200 | `guardian/src/main.rs` | implementing |
| `plato-conserve` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `hermit-crab` | 200 | none | README-only |
| `exocortex-rs` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `regime-detection` | 200 | `pyproject.toml`, `regime_detector.py` | implementing |
| `spectral-graphing-calculator` | 404 | `index.html` | HTML-only |
| `entropy-code` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `tminus-music` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `delta-clt` | 404 | `live_experiment.py` | implementing |
| `band-ensemble-rs` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `anomaly-atlas` | 200 | `anomaly_atlas.py` | implementing |
| `landauer` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `grand-pattern-bench` | 200 | `Cargo.toml`, `src/main.rs` | implementing |
| `abm-core` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `grand-pattern-experiments` | 200 | `Cargo.toml`, `src/main.rs` | implementing |
| `plato-observation` | 404 | `index.html` | HTML-only |
| `lau-circuit` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `fleet-intelligence-api` | 200 | `src/index.ts` | implementing |
| `shoal` | 200 | `src/index.ts` | implementing |
| `ecosystem-dashboard` | 200 | `index.html` | HTML-only |
| `ergodic-transport-rs` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `agent-spectrum-os` | 200 | `spectrum_os.py` | implementing |
| `lau-spectral-agent` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `ergodic-transport-c` | 200 | `src/markov.c` | implementing |
| `si-bench` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `fleet-midi-harmonizer` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `symplectic-opt` | 200 | `Cargo.toml`, `src/lib.rs`, `src/conservation.rs` | implementing |
| `lau-polyglot-tradition` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `superinstance-cocapn` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `constraint-hamiltonian` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `grand-pattern-bench-v2` | 200 | `Cargo.toml`, `src/lib.rs`, `src/main.rs` | implementing |
| `si-fleet-health` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `ternary-inference-sim` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `information-theory` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `negative-space-core-python` | 200 | `pyproject.toml`, `src/negative_space_core/conservation_law.py` | implementing |
| `flux-policy-tester-rs` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `ternary-conserve` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `caas-api` | 200 | `pyproject.toml`, `app/core.py`, `app/main.py`, `tests/__init__.py` | implementing |
| `flux-flow-state` | 200 | `flux_engine.py` | implementing |
| `field-dynamics-sim` | 200 | `simulation.py` | implementing |
| `symplectic-physics` | 200 | `src/conservation.f90` | implementing |
| `uv-cache-guardian` | 200 | `Cargo.toml`, `src/lib.rs`, `src/main.rs` | implementing |
| `ternary-dispatch` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `lau-agent-lifecycle` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `lau-math-wasm` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `forge-flux` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `token-wavelet` | 200 | `token-wavelet/Cargo.toml`, `token-wavelet/src/lib.rs`, `token-wavelet/src/conservation.rs` | implementing |
| `lau-agent-homeostasis` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `forge-transform` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `spectral-graph-core` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `plato-runtime-kernel` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `lau-bridge-pattern-math` | 200 | `Cargo.toml`, `src/lib.rs`, `src/main.rs` | implementing |
| `noether-guard` | 200 | `Cargo.toml`, `src/lib.rs`, `src/conservation.rs`, `src/monitor.rs`, `src/drift.rs` | implementing |
| `oxide-energy-balance` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `superinstance-agent-trait` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `quilt-full-stack-demo` | 200 | `examples/full-stack.py` | implementing |
| `ternary-noether` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `lau-affordance` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-gradient-flow` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `plato-ng` | 200 | `plato-ng.py` | implementing |
| `lau-agent-thermodynamics` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `noether-bridge` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-runtime-wasm` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-validator` | 200 | `Cargo.toml`, `src/lib.rs`, `src/main.rs` | implementing |
| `lau-categorical-mechanics` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `spreadsheet-engine` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-runtime-zig` | 200 | `src/spectral.zig` | implementing |
| `ternary-hamiltonian` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `flux-policy-tester` | 200 | `pyproject.toml`, `src/flux_policy_tester/__init__.py`, `src/flux_policy_tester/runner.py` | implementing |
| `fleet-sim-rs` | 200 | `Cargo.toml`, `src/main.rs` | implementing |
| `lau-calm-noether` | 200 | `Cargo.toml`, `src/lib.rs`, `src/noether.rs` | implementing |
| `oxide-pipeline` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `fleet-sandbox` | 200 | `Cargo.toml`, `src/main.rs` | implementing |
| `si-fibration-timing` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `lau-math-chapel` | 200 | `LauConservation.chpl` | implementing |
| `spectral-deadband` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-core-c` | 200 | `si_core.c` | implementing |
| `superinstance-protocol` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `sdk` | 200 | `src/dashboard.ts` | implementing |
| `fleet-map` | 200 | `data.js` | implementing |
| `vessel-constellation` | 200 | `Cargo.toml`, `src/lib.rs`, `src/conservation.rs` | implementing |
| `jc1-ct-bridge` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `superinstance-ternary-wavelet` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-variational-agent` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `si-compaction-poc` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `recovered-copy-20260824-si-exocortex-rs` | 404 | `si-exocortex-rs-0.1.0/src/lib.rs` | implementing |
| `lau-noether-agents` | 200 | `Cargo.toml`, `src/lib.rs`, `src/noether.rs` | implementing |
| `self-improving-band` | 200 | `examples/python/demo_conservation.py` | implementing |
| `hermes-plato-shell` | 200 | `plugins/plato/__init__.py` | implementing |
| `superinstance-harness` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `quilt-dba` | 200 | `engine/types.js` | implementing |
| `constraint-dialect` | 200 | `lib/Transforms/ConservationCheck.cpp` | implementing |
| `si-runtime-js` | 200 | `src/spectral.ts` | implementing |
| `cognitive-ecology` | 200 | `pyproject.toml`, `src/ecology/__init__.py`, `src/ecology/why/__init__.py` | implementing |
| `lau-intention` | 200 | `Cargo.toml`, `src/lib.rs`, `src/main.rs` | implementing |
| `quilt-edge-lab` | 200 | `src/worker.js` | implementing |
| `quilt-arch` | 200 | `ref/q32_ref.py` | implementing |
| `escrow-budget` | 200 | `Cargo.toml`, `src/lib.rs` | implementing |
| `quilt-silicon` | 200 | `sim/sm.mjs` | implementing |
| `ropesight` | 200 | `bells/methods.mjs` | implementing |

The table has **117** data rows.

## Verdict `[inferred]`

Zero landed beyond58 source bodies certify a continuum operator or a Navier–Stokes residual.

The measured support is:

1. Raw status recount: 322 HTTP 200, 323 HTTP 404, 0 HTTP 403, 0 status 0, 0 other.
2. 115 of 117 names have at least one landed source body. Two names are README-only.
3. Case-insensitive grep of landed raw bodies for the five NS / continuum strings: 0 hit paths.
4. The named conservation / Noether / spectral / Laplacian bodies check finite budgets, caller `f64` samples, graph Laplacians, fleet reductions, or discrete Hamiltonian bookkeeping.

This is one-lens file evidence. A later blind re-run is expected.

## Gaps

- Two names have no landed source body: `conservation-law-demo`, `hermit-crab`.
- Module-index crates landed `src/lib.rs` plus at most a few implementing files. Unlanded modules named by those indexes were not fetched. Examples: `lau-noether-agents` `discrete` / `hamiltonian`; `noether-guard` `renormalize` / `symmetry` / `report`; `token-wavelet` `wavelet` / `spectral`; `lau-math-chapel` `LauLaplacian.chpl` / `LauHeatKernel.chpl`; `spectral-deadband` `deadband` / `spin`. Whether those unlanded modules contain a continuum operator is `[unverified]`.
- Sibling imports (`conservation-spectral-python` from `octomap-conservation-poc`, `field-dynamics-sim`, `caas-api`) point at a tree outside this 117-name cache. That sibling tree was not opened this pass. `[unverified]`
- OpenCL / HTML / Chapel kernels were not compiled or launched.
- Tests were not re-run.
- The 88 covered names were not re-read this pass.
- `SUMMARY.md` already claimed 0 NS / continuum hits on implementing bodies. This pass re-grepped landed raw bodies and also found 0. The README census left that implementing-body grep unreconfirmed; this note supplies the source-body grep.

## Files

- This census: `CONSERVATION-BEYOND58-BODIES.md`
- Prior README census, unchanged: `CONSERVATION-SEARCH-BEYOND58.md`
- Names: `sources/converge-20261230/conservation-search-beyond58/names.json`
- Raw bodies and statuses: `sources/converge-20261230/conservation-search-beyond58/raw/<name>/`
- Fetch log: `sources/converge-20261230/conservation-search-beyond58/fetch-log.jsonl`
- Fetch summary: `sources/converge-20261230/conservation-search-beyond58/SUMMARY.md`
