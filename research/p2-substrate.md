# Pillar 2 — Knowledge Substrate, Conservation Laws, Temporal Dynamics

**Scout report for Tripartite-LFM architecture synthesis.**
Read-only investigation of SuperInstance's GitHub account (`gh` CLI, authenticated as `SuperInstance`) plus local inventory `research/inventory-full.jsonl` (5,539 owned repos).
All claims below cite a real file path + symbol/line. Anything not directly verified is marked **unverified**.

Method: 51 repos shallow-cloned into `/tmp/p2` for local grep; `gh api .../git/trees/HEAD?recursive=1` for file maps; `research/inventory-full.jsonl` filtered by description keyword and pushed-date for triage.

---

## 0. Triage summary — which repos genuinely matter

Of 313 `plato*`-named and 311 `quilt*`-named repos, only a handful bear on memory layout, retrieval, or conservation measurement:

| Rank | Repo | Why it matters for Pillar 2 |
|---|---|---|
| 1 | `plato-tile-library` | **The actual on-disk substrate**: 162 room JSON files, 61,168 tiles. Definitive tile schema. |
| 2 | `plato-ng` | Canonical conservation law implementation + gate pipeline + derivation docs. |
| 3 | `plato-tile-core` | The 384-byte fixed tile codec — the only real "memory-mapped matrix" analog for tiles. |
| 4 | `plato-mythos` | Existing "PLATO-as-neural-architecture" design (rooms->MoE experts, tiles->KV, deadband->ACT). Closest prior art to the whole brief. |
| 5 | `quilt-c` | **QUF binary state format** — fixed-stride, power-of-2-aligned, cross-substrate (C/Python/Verilog). |
| 6 | `quilt-rust` | QuiltWire 16-byte pinned wire frame (byte-exact layout). |
| 7 | `exocortex-embed-mojo` | JL random projection + f64->i8 scalar quantization + SIMD paths. |
| 8 | `rhythm-math-c` + `agent-polyrhythm` | Rhythm math definitions and the existing "rhythm as schedule" precedent. |
| 9 | `neural-conservation` | CR measured *on a neural network* — direct precedent for a differentiable regularizer. |
| 10 | `plato-neural-kernel` | Trace -> training-pair record format. |

Named repos that were **missing or empty**: none. All 13 named repos exist and were cloned successfully. Note `plato-ng` is 120 MB (contains `docs/wheel/` archive) but complete.

---

## 1. PLATO rooms and tiles — exact data model

### 1.1 What a room is on disk

Rooms are **one JSON file per room**. Verified against the full corpus (`plato-tile-library`, 162 files):

```json
{
  "tiles": [ ... ],
  "created": "2026-05-16T04:17:50.258361+00:00",
  "tile_count": 2589,
  "last_trained": null,
  "workspace": null
}
```

Exactly these five top-level keys appear in **all 162** rooms (verified by aggregation, not sampling). Source: `plato-tile-library/conservation.json` etc.

### 1.2 What a tile is — every field

Canonical tile record, from `plato-tile-library/conservation.json` tiles[0]:

```json
{
  "room_id": "research_log",
  "domain": "conservation",
  "question": "conservation/violations",
  "answer": "...",
  "tags": ["conservation", "violation", "monitor"],
  "source": "conservation-monitor",
  "confidence": 0.99,
  "_hash": "b5977cb0d6d6f02b",
  "provenance": {
    "tile_id": "5620abe7c2448e68",
    "agent_id": "conservation-monitor",
    "room": "conservation",
    "timestamp": 1778905070.257154,
    "chain_size": 0
  }
}
```

Field frequency across all 61,168 tiles (verified by counter):

| Field | Count / 61168 | Type | Notes |
|---|---|---|---|
| `domain` | 61168 | str | Always present. 14 canonical domains. |
| `question` | 61168 | str | Primary key component. |
| `answer` | 61168 | str | JSON-encoded payload in practice (nested `"answer": "{...}"`). |
| `provenance` | 61129 | obj | tile_id, agent_id, room, timestamp, chain_size. |
| `tags` | 45261 | list[str] | |
| `confidence` | 54254 | float | 0..1. |
| `source` | 541 | str | **Rare** — only ~0.9% of tiles carry `source`. |
| `energy` | 39517 | — | Telemetry field (see §1.6). |
| `reinforcement_count` | 39517 | — | Telemetry field. |
| `room_id` | 11454 | str | Present on only ~19% of tiles — **room is usually implied by file**. |
| `agent` | 6983 | str | |
| `room` | 6871 | str | Alternate spelling of room_id. |
| `type`/`role`/`model` | 74 | str | Rare. |
| `_hash` | **68** | str | Only ~0.1% — hashing is NOT universally applied. |
| `timestamp`/`signature` | 10 | — | |

**This is the single most decision-relevant finding for a neural memory layout**: the schema is *not* uniform. A canonical Rust `Tile` exists at `plato-tile-core/src/lib.rs:105` with 18 fields, but the on-disk corpus only matches it partially.

Canonical Rust tile (`plato-tile-core/src/lib.rs:105-124`):
```rust
pub struct Tile {
    pub id: String, pub question: String, pub answer: String, pub domain: String,
    pub confidence: f64,
    pub polarity: Polarity,        // Positive | Negative | Neutral
    pub sentiment: f64,            // -1.0..=1.0
    pub tags: Vec<String>,
    pub created_at: u64, pub refreshed_at: u64,
    pub use_count: u64, pub success_rate: f64, pub challenge_count: u64,
    pub ghost_score: f64,
    pub provenance: Provenance,     // { created_by, validation_method, source_room }
    pub dependencies: Vec<String>,
    pub version: u32, pub score: f64,
}
```

### 1.3 IDs and hashing

- **Tile content hash** — verified empirically: `_hash` = `sha256(question + answer)` truncated to **16 hex chars**. I recomputed it:
  `sha256("conservation/violations" + "<answer>")` = `b5977cb0d6d6f02b1e674f490d336f7f444ca57020...` -> first 16 = `b5977cb0d6d6f02b` — exact match.
  Independent confirmation of the 16-hex truncation: `plato-training/src/plato_training/types.py:155` -> `content_hash(data) = hashlib.sha256(data).hexdigest()[:16]`.
- **`provenance.tile_id`** — 16 hex chars, but **not** the content hash (different values for identical question/answer, e.g. `5620abe7c2448e68` vs `09d90c19627cee41` for the same question). Derived independently; derivation algorithm **unverified**.
- **`room_id` vs `room`** — both appear; inconsistent naming across tile generations.

### 1.4 How tiles are addressed and retrieved

Retrieval is **not** a database — it is pattern-matching over the JSON corpus.

- HTTP API (`plato-sdk/src/plato_sdk/client.py`): `GET /rooms`, `GET /room/{name}`, `GET /tiles/recent?limit=`, `GET /search?q=`, `GET /stats`.
- Write API: `POST /submit` with `{room, domain, question, answer, agent, confidence}`; returns `{status, tile_hash, lamport}` (`client.py:65-83`).
- **Identity addressing is `(domain, question)`** — a UPSERT key, not an ID lookup. From `plato-ng/rooms/sqlite-tile-store.py:57-71`, the SQLite room schema:
  ```sql
  CREATE TABLE tiles (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      domain TEXT NOT NULL DEFAULT 'default',
      question TEXT, answer TEXT,
      tags TEXT DEFAULT '[]', source TEXT,
      confidence REAL DEFAULT 0.0,
      created_at REAL NOT NULL, updated_at REAL NOT NULL,
      checksum TEXT, payload TEXT DEFAULT '{}',
      UNIQUE(domain, question));   -- enables UPSERT
  ```
  with 4 secondary indexes (domain, question, created_at, tags) and an **FTS5 virtual table** `tiles_fts(question, answer, payload, content='tiles', content_rowid='id')` for full-text search. Answers are truncated to **1950 chars** on write (`sqlite-tile-store.py:120`).
- Query semantics (`sqlite-tile-store.py:157-218`): exact domain, tag intersection via `tags LIKE '%"tag"%'`, source, `LIKE` on question, sortable by {created_at, updated_at, confidence, id, question, domain}, limit/offset pagination.
- Semantic retrieval: `plato-semantic-sim` (Jaccard + cosine, 30 MB model weights) — inventoried, not opened.
- Alternative store: `plato-room-persist` (Rust) — WAL + snapshots, key->`Record{id, key, value, timestamp, room, operation, metadata}`, `Operation{Set, Delete, Snapshot}`, magic string `"plato-room-persist-1"`, FNV-1a-64 checksums (`src/lib.rs:15-95`). **It is in-memory until `save()` is called**; README explicitly says "ARCHITECTURE.md describes ideas that are not built, such as memory mapping" and `ARCHITECTURE.md` lists `MmapBackend` under **Future**.

### 1.5 Room lifecycle

Two distinct lifecycles are documented; only one is implemented as code.

**(a) Tile lifecycle** — `plato-training/src/plato_training/types.py:30-35, 84-121`:
```python
class TileLifecycle(Enum):
    ACTIVE = "active"; SUPERSEDED = "superseded"; RETRACTED = "retracted"
```
Transitions recorded as `LifecycleEvent{from_state, to_state, reason, timestamp, lamport}`. `supersede(successor)` sets `successor.parent_tile = self.tile_id`. `retract(reason)` marks retracted. Lamport ordering via `LamportClock{time, tick(), merge(remote) = max(self, remote)+1, now()}` (`types.py:159-171`). Server-side filtering: `PlatoClient.get_active_tiles(room)` keeps only `state == "Active"` (legacy tiles without `state` treated as active) — `client.py:118-126`.

**(b) Room birth/calibration/operation/growth/alert/death** — `tripartite-room/TRIPARTITE-ROOM-ARCHITECTURE.md:1301-1426`. Six phases with explicit timings: Birth (~1 h, agents come online sequentially Ground Truth -> Constraint -> Communication), Calibration (~4 h, gamma > 0.9 models), Operation (5 s steady-state cycle, 30 s fleet heartbeats), Growth (Day 1 gamma ~0.9 -> Year 1 gamma > 0.99, anomaly detection tightening 3sigma -> 2sigma), Alert (T+0ms detect -> T+60s resolve), Death (graceful shutdown serializes temporal models to PLATO tiles; unplanned -> missing heartbeat after 2x heartbeat interval = 60 s -> room marked SUSPECT -> DEAD).

**(c) Design-only mutable-tile protocol** — `plato-ng/docs/research/TRACK-01-MUTABLE-TILES.md`. Key design (research doc, *not implemented*): `TileIdentity{tile_id, created, latest_version, latest_hash, status}` pointing at immutable `TileVersion{tile_id, version, content_hash, parent_hash, lamport_clock, question, answer, confidence, source, domain, tags, timestamp, change_summary, change_reason}`, hash = SHA-256(question+answer+tags), Lamport clocks for causal ordering. Explicitly compares to Git/CRDT/Datomic.

### 1.6 The 384-byte binary tile codec (the real "memory layout")

`plato-tile-core/src/lib.rs:735-779` — this is the closest thing to a fixed-stride, memory-mappable tile record anywhere in the corpus:

```
id(64) question(128) answer(128) domain(32) tags(20)
confidence f32 LE @372, ghost_score f32 LE @376, use_count u32 LE @380
```
Total **384 bytes**. Offsets: id 0-63, question 64-191, answer 192-319, domain 320-351, tags 352-371, confidence 372-375, ghost 376-379, use_count 380-383. Strings are NUL-terminated-padded (decoder finds first 0x00), tags comma-joined. LE byte order throughout. Round-trip test at `tests/parity.rs:236-245`.

**Neural analogue**: a 384 B/token tile embedding is a *natural* fixed-width memory cell. This is the single strongest layout precedent for Tripartite-LFM's tile memory.

---

## 2. The PLATO Conservation Law

### 2.1 Where it is defined

Canonical implementation: `plato-ng/core/conservation_v2.py` (and its predecessor `core/conservation.py`).

```python
CANONICAL_SLOPE: float = -0.159
CANONICAL_INTERCEPT: float = 1.283
CANONICAL_R2: float = 0.9602
DRIFT_THRESHOLD_SIGMA: float = 3.0
STD_ERROR: float = 0.003        # slope standard error
INTERCEPT_ERROR: float = 0.012  # intercept standard error
SIGMA_GH: float = 0.15          # typical sigma(gamma+H) for style coupling
ALT_INTERCEPT: float = 0.870    # "reported but NOT verified"
ALT_SLOPE: float = -0.232
```
(`conservation_v2.py:42-56`. Docstring: "EXPERIMENT: Batch 7 Monte Carlo, 5000+ samples across V in [5, 200]", "FIT: Ordinary least squares", "R2: 0.9602".)

Prediction: `predicted_sum(V) = 1.283 - 0.159*log(V)`, with floor 1.5 for V < 2 (`conservation_v2.py:62-72`).
Self-check asserts V=30 -> ~0.742 and V=100 -> ~0.551 (`conservation_v2.py:216-224`).

### 2.2 What gamma, H, V are operationally

This is the weakest link — **the runtime measurement code is NOT in any of the named repos**.

From `plato-ng/research/analytical-proof.md:9-29` (the derivation doc), the *intended* definitions are:

- **C** = sample correlation matrix of V agents, each with p = **109** features (the MUD feature dimension):
  `C_ij = (X_i . X_j)/(||X_i|| ||X_j||)`, `X in R^(V x p)`
- **H** = normalized spectral entropy of C:
  `H(C) = -(1/log V) sum_i p_i log p_i`, where `p_i = lambda_i(C)/sum_j lambda_j(C)`
- **gamma** = normalized algebraic connectivity:
  `L = I - D^(-1/2) C D^(-1/2)` (D = diag(C.1)), `gamma = lambda_2(L)/lambda_V(L)`
- **V** = fleet size (number of agents)

The live runtime (`plato-ng/scripts/perpetual-daemon-v2.py:56-67`) computes exactly this, via an **external module not in any repo**:
```python
from fleet_health_v2 import coupling_entropy, algebraic_normalized
X = U @ Vm + np.random.randn(V, 109) * 0.2
C = X @ X.T / (norms @ norms.T)
g = algebraic_normalized(C); h = coupling_entropy(C)
pred = 1.364 - 0.159 * math.log(max(V, 3))
```
Note the daemon uses **1.364**, not 1.283. The functions `coupling_entropy` and `algebraic_normalized` are **not present in any of the 51 cloned repos** — their exact implementation is **unverified**.

A **second, conflicting** operational definition of H appears in `plato-ng/research/expt-composite-metric.md:5-13`:
```
H = gamma_tilde * (|active| / n)
gamma_tilde = (lambda_max - lambda_2nd_max) / lambda_max     [lambda from W = weighted adjacency + self-loops]
```
This is a *product* form, not a spectral entropy. The two definitions of H are **not reconciled anywhere**.

### 2.3 How it is measured at runtime

Two mechanisms:

**(a) Gate pipeline** — `plato-ng/core/gate_pipeline.py`. Four stages, halts on first failure: `PRM -> Conservation -> Governance -> Persist`. The conservation gate reads `tile["_meta"]` for `gamma`, `H`, `V` (`gate_pipeline.py:74-77`) and bounds-checks against `predicted_sum(V, coupling_type) +/- 3*sigma` with per-coupling sigma (`gate_pipeline.py:34-39`):
```python
SIGMA_BY_COUPLING = {"style": 0.15, "topology": 0.03, "directed": 0.08, "mixed": 0.10}
CONSERVATION_SIGMA = 3.0
```
Coupling-type offsets (`core/conservation.py:25-28`): style 0.0, topology +0.4, directed +0.2.

**(b) Continuous monitor daemon** — `plato-ng/services/conservation_monitor.py`. Polls all tiles, parses `_meta` **or** a JSON-encoded `answer` containing `{gamma, H, V}`, calls `is_conserved`, and writes violation tiles back into the `research_log` domain. Verified live data in `plato-tile-library/conservation.json`: 5,102 checks, 3 violations, compliance 99.9%, status `DEGRADED`. Sample real violations: `gamma=0.2495, H=0.2973, V=10, deviation=-0.37, expected=0.917`.

### 2.4 Thresholds signaling breakdown / trust drift

Four anomaly types, `plato-ng/core/gate_pipeline.py:23-28`:

| Anomaly | Condition | Line |
|---|---|---|
| `COLLAPSE_MODE` | gamma+H below lower bound (excess compression / agent collapse); sub-case flagged when `gamma < 0.02 or H < 0.02` | 104-112 |
| `SPURIOUS_ENTROPY` | gamma+H above upper bound; sub-case when `H > 1.2` (excess noise) | 114-119 |
| `ENTROPY_CLIFF` | above bound AND `recent_sums` monotonically decreasing across >=3 tiles | 121-126 |
| `FORGED_METADATA` | missing `gamma/H/V`, or V <= 0, or gamma or H outside [0,2] | 80-94 |

Drift-level classifier (`conservation_v2.py:133-150`): **NORMAL** <= 2.0 sigma, **WARNING** 2.0-3.0 sigma, **DRIFT** > 3.0 sigma, where sigma = 0.15 for style. The 2sigma/3sigma split matches the v1 `DEFAULT_THRESHOLD = 0.3` (2 sigma) in `core/conservation.py:18`.

Inverse inference: `V_from_sum(gh_sum)` recovers fleet size from an observed sum — `exp((sum - INTERCEPT)/SLOPE)`, clamped >=2 (`core/conservation.py:84-90`). Directly usable as a *learned-from-sum* estimator of effective ensemble size.

### 2.5 Empirical fit, derivation, and honesty notes

**The intercept is disputed across the corpus.** Two values coexist:

| Value | Where | Stated R2 | Range |
|---|---|---|---|
| **1.283** | `core/conservation.py:16`, `core/conservation_v2.py:43`, `core/gate_pipeline.py:9`, `core/gl9_integration.py:135`, `docs/reference/THEORY.md:8`, `docs/roadmap/conservation-shared.md:19` | **0.9602** | V = 5..200 (also stated 3..200) |
| **1.364** | `research/analytical-proof.md:3,431,433`, `docs/CONSERVATION-LAW-v2.md:4`, `docs/ROADMAPS.md:23`, `scripts/perpetual-daemon-v2.py:67`, `services/mud_telnet.py:53` | **0.9956** | V in [3,100] |

Same slope -0.159 in both. The 1.283 set is what the *code* enforces; the 1.364 set is what the *live daemon* and the *analytic derivation* use. `docs/roadmap/conservation-shared.md:190-199` explicitly calls out the `0.870 - 0.232/log(V)` variant in `fleet-math` as "a drift source" and defines a version-bump protocol (Major = formula change, e.g. `1.283 -> 1.301`; Patch = precision, `-0.159 -> -0.1593`).

**Derivation status.** `research/analytical-proof.md` is an *attempt*, not a proof. It derives the *shape* (log-linear) via Marchenko-Pastur / Wishart theory (closed form for the first logarithmic moment `mu_1^log(c) = (1+c)/2*log(1+c) - (1-c)/2*log(1-c) - c`), and states three open problems: (1) the -0.159 coefficient is not derived (Problem 2), (2) the intercept `C_0 = 0.364` is asserted not derived, (3) **universality across coupling types fails** — at V=30 the observed gamma+H is 0.823 (style), 1.151 (ER), 0.936 (small-world), 0.995 (scale-free), 1.996 (complete), a ~1.2x spread implying a coupling-class parameter. The doc also honestly notes the MP asymptotic predicts H ~ 1.0011 while empirical H ~ 0.82 at V=30, attributed to the correlation-vs-covariance normalization (`D != I`).

**Honesty / negative-result notes — these are the highest-value material in the corpus:**

1. `plato-ng/research/formal-audit.md` — a formal audit of the sibling Spectral Gap Theorem. Severity-tagged findings:
   - **CRITICAL**: Perron-Frobenius assumption unstated — exclusion constraints make W have negative entries; counterexample `W = [[1,-a],[-a,1]]` has gap 2a *increasing* with conflict strength while the computation is stuck.
   - **MAJOR**: reverse direction conflates *static* matrix properties with *dynamical* convergence; `Theta = eps*||W(0)||_F` is pathological (Theta=0 on cold start; Theta proportional to sqrt(K) so larger fleets are *harder* to complete — opposite of parallel computing; threshold moves when participants leave).
   - **CRITICAL for discrete computation**: spectral gap "fails completely" for SAT/Boolean/symbolic — completion is a discrete event, not continuous convergence.
   - Fixes are in `research/spectral-gap-fixed.md`: split into Theorem 1a (W >= 0, Perron-Frobenius) / 1b (signed W, use signed Laplacian algebraic connectivity `mu_2` + Lyapunov exponent `Lambda < 0`), replace Theta with normalized gap `gamma_tilde = (lambda_1-lambda_2)/lambda_1`, add discrete Hamming criterion.

2. `plato-ng/research/expt-composite-metric.md` — H is **conditionally validated only**. Measured: all-online H=0.889 (expected >0.8 PASS), half-online diagonal H=0.000 (expected 0.25-0.5 FAIL), half-online coupled H=0.333 PASS, 3-of-4 stale H=0.244 PASS. **The spectral gap collapses to zero when lambda_1 = lambda_2** — disconnected equal-size clusters, diagonal matrices, perfect symmetry. Recommended mitigations: degree-normalized `gamma = (lambda_1-lambda_2)/(lambda_1-lambda_n)`; active-ratio fallback `H = |active|/n` when `gamma < eps`; use Fiedler value (algebraic connectivity) instead of top-two gap.

3. `neural-plato/experiments/FALSIFICATION-REPORT.md` — 20 claims, **17 PASS / 3 FAIL**. Genuinely falsified: **C9** "nearby embeddings project to nearby tiles" — golden-ratio hashing creates coarse bins so a near perturbation and a random embedding both land at tile distance 0.00. Honest revision: "The projection preserves *direction*, not exact tile adjacency after quantization." C11 was a *test* bug (phi is irrational; the test threshold was wrong). C17 borderline (spread 0.022 vs threshold 0.02, within 1.5 sigma). Net: 19/20 correct, and the report explicitly states "The honest thing to do is publish this falsification report alongside the papers."

4. `core/conservation_v2.py:18-22` — the alternative constant set is documented as "reported but NOT verified in current codebase... Not found in any file... Included here for documentation only; not used for canonical validation."

### 2.6 A GL(9) correction term (relevant to router regularizers)

`plato-ng/core/gl9_integration.py` adds a fleet-size-dependent correction because the original law was derived from 3D SO(3)-projected intent vectors, and SO(3) is shown to destroy correlation structure that GL(9) preserves:

```python
GL9_CORRECTION_FACTOR: float = 0.355
GL9_CORRECTION_MIN: float = 0.05
GL9_CORRECTION_MAX: float = 0.55
C(V) = 0.355 * (1 - exp(-V/20)) * topology_factor
```
(`gl9_integration.py:65-72, 96, 115-121`.) The 9D bounds widen sigma by `1 + correction*0.3`. Claimed magnitude: "approximately 3-8% of the correlation signal" (`gl9_integration.py:12-16`).

### 2.7 A *different* conservation ratio (CR) — used in the tile/graph family

Do not conflate these. `forge-conservation/src/lib.rs` defines a **tile-pipeline** CR:
```rust
pub fn conservation_ratio(input: &[u8], output: &[u8]) -> f64 {
    // CR = min(H(output) / H(input), 1.0); perfect = 1.0, total loss = 0.0
}
pub fn shannon_entropy(data: &[u8]) -> f64
pub fn kl_divergence(input, output) -> f64   // eps = 1e-10
pub fn mutual_information(input, output) -> f64  // H(X)+H(Y)-H(X,Y)
pub fn bottleneck_score(input, intermediate, output) -> f64 // sqrt(ratio_in*ratio_out)
```
(`forge-conservation/src/lib.rs:110-225`.) `ConservationTracker` reports per-stage CR, `overall_cr` = **product** of stage CRs, `worst_stage`, and `information_loss = 1 - cr`. This is the most directly portable "did this transform lose information" check for a neural block.

### 2.8 CR measured *on a neural network* — the key precedent

`neural-conservation/experiment.py` is the only repo that computes conservation over network parameters. Exact formulas:

```python
# CR = 1 - Var(Laplacian(f)) / Var(f)   where Laplacian(f) = L @ f
def conservation_ratio(self, L, attribute):
    f = np.array(attribute, dtype=float)
    if np.var(f) < 1e-12: return 1.0
    lap_f = L @ f
    return float(np.clip(1.0 - np.var(lap_f)/np.var(f), -5.0, 1.0))
```
(`experiment.py:134-152`.) Graph construction (`experiment.py:118-134`): **gradient correlation** graph between parameter groups; `W = |corr|` with zero diagonal, row-normalized to a transition matrix `T`; `L = D - W` (combinatorial Laplacian). Also `spectral_conservation(L, f)` = fraction of attribute energy in the lower-half Laplacian eigenmodes (`experiment.py:154-172`).

Measured results (`neural-conservation/README.md:37-48`): CR-accuracy correlation **-0.41** (anti-correlated: CR rises as loss drops); CR predicts generalization gap only weakly (**r = -0.25**); sharp CR jumps up to **0.82** at convergence; CR dropped **0.29** at overfitting onset; neuron-level CR went **-1.37 -> +0.15** monotonically; deep-narrow (4x16) had higher early CR (-0.39) than shallow-wide (1x128) (-0.76).

**This is the strongest direct precedent for the Tripartite-LFM brief's "differentiable weighted-consensus router governed by a conservation-law regularizer."** A differentiable CR over the router's own coupling matrix is exactly the mechanism these experiments validate.


---

## 3. quilt-mhs — memory-mapped matrix state layout

**Important correction to the brief.** `quilt-mhs` does **not** contain a memory-mapped matrix state layout. It is an *adapter* between quilt's cellular runtime and Anthropic's (unpublished) Model Hardware Standard. Its own audit says so plainly (`quilt-mhs/docs/audit-substrate.md:8-12`): the substrate today is "A single-sheet reference runtime... a `BTreeMap<String, SheetCell>` with a monotonic `clock: f64`" and `SheetRuntime` surface is `define / get / set / tick`. Section 2 of the same audit lists "Telemetry history — Does not exist" and "Persistent federation links — Does not exist".

Actual structures (`crates/quilt-mhs/src/device/mod.rs:30-141`, `crates/quilt-mhs/src/mhs/types.rs`):

```rust
pub enum SheetCellKind { Value, Formula, Sensor, Io }   // only Io is writable
pub struct SheetCell { ... }
pub struct SheetRuntime { cells: BTreeMap<String, SheetCell>, clock: f64 }
pub struct QuiltDeviceProfile {
    device_id, model, sheet: SheetRuntime,
    grants: BTreeSet<String>, aborted: Option<String>, tags
}
pub struct Channel { name, unit, writable, range: Option<(f64,f64)>, destructive }
pub struct SafetyEnvelope { channel_limits: BTreeMap<String,(f64,f64)>,
                            max_write_rate_hz: BTreeMap<String,f64>,
                            destructive_requires_grant: bool, abort_supported: bool }
pub struct DeviceManifest { device_id, model, firmware, tags,
                            readable: Vec<Channel>, writable: Vec<Channel>,
                            safety: SafetyEnvelope, transport }
pub struct Sample { device, channel, value, t: f64 }
pub enum MhsValue { ... }
```
No memory mapping, no fixed strides, no alignment directives, no matrix.

**The real memory-mapped / fixed-stride matrix layouts live elsewhere in the quilt family:**

### 3.1 QUF (Quilt Universal Format) — `quilt-c/include/quilt/quf.h`

The only byte-exact, fixed-stride, cross-substrate state format found. Adapted from quilt-verilog's GGUF-of-silicon format.

Header (16 bytes): magic `'Q','U','F',0x00`, version 1, endian 1 (little-endian only), u32 `kv_count`. Then GGUF-style KV metadata (`name_len`, `name`, `value_type`, `value`), u32 `section_count`, then per-section `name_len, name, kind, offset(u64), size(u64)`. **Each section payload is aligned to a power of 2; default alignment 32** (`QUILT_QUF_ALIGN 32`).

Record strides (`quilt-c/include/quilt/quf.h:87-112`):
```c
#define QUILT_QUF_DIAL_ROW_BYTES 32   /* MUST equal sizeof(quilt_quf_dial_row_t) */
typedef struct { uint16_t i16; uint16_t q1515; uint8_t tag; uint8_t rsvd[3]; uint8_t pad[24]; }
  quilt_quf_dial_row_t;      /* 32 B: lower16=int, next16=Q15.15 float, 4-bit type tag, 12B pad */

#define QUILT_QUF_EDGE_K_DEFAULT 8
typedef struct { uint16_t src; uint16_t dst; uint16_t base_w; uint16_t flags;
                 uint32_t walk_count; uint16_t ladder[8]; }
  quilt_quf_edge_row_t;      /* 12 + 8*2 = 28 B */

typedef struct { uint32_t period; } quilt_quf_tick_row_t;   /* 4 B per cell */
```
Float encoding: Q15.15 fixed point over [-1,1], 1.0 stored as 32767/32768 (`quilt-c/src/quf.c:39-50`). Int32 stored as two u16 (low in `i16`, high in `q1515`). Sections: `dials`, `edges`, `ticks`, optional `proof`. Zero-copy on deserialize (payload pointers point INTO the input buffer). Reader validates rules R1 (magic), R2 (endian=1), R3 (truncation), R5 (4 GiB ceiling), R6 (no payload overlap with front matter), R7 (size formulas), R9 (alignment), R11 (zero padding). State hash = FNV-1a-64 of the whole file (`quilt-c/src/quf.c:20-35`).

**Hardware mapping**: the same QUF file loads in the C engine, the Python engine, and the Verilog fabric (quilt-verilog `rtl/q_uf_loader.v`, proven on iCE40 FPGA) — `quilt-c/include/quilt/quf.h:1-33`. That is the polyformal claim: identical state semantics across substrate.

### 3.2 QuiltWire v0 — `quilt-rust/crates/quilt-wire/src/lib.rs:15-45`

A pinned **16-byte** frame, byte-exact:
```
byte  0    : magic 0x51 ('Q')
byte  1    : version 0x01
byte  2    : kind    0x00 TICK | 0x01 DELTA | 0x02 ALARM | 0x03 LINKMETA | 0x04 ACK
byte  3    : cell_id (u8)
bytes 4-5  : seq     (u16 LE, wraps)
bytes 6-9  : tick    (u32 LE — sender-local; no cross-clock claims)
bytes 10-13: value   (f32 LE, raw IEEE-754 bits)
bytes 14-15: CRC16-CCITT-FALSE over bytes 0..=13
              (poly 0x1021, init 0xFFFF, no reflection, xorout 0x0000)
```
All multi-byte ints little-endian (ESP32/xtensa + host fleet). Optional TLV tail after byte 16: `type u8 | len u8 | value`, type 0x01 = reason u8 + considered-mask u8 (present only when sender had >= 2 live links). Unknown TLVs skipped. "Deliberately absent": microsecond timestamps (no cross-clock claims), sender-quality reports, routing headers (egocentric addressing), encryption (v0).

### 3.3 quilt-edge-arch — no_std hardware substrate

`src/psram.rs`: `PSRAM_RING_SIZE = 64*1024` (64 KB), `#[repr(C, align(4))] struct PsramRing { buf: UnsafeCell<[u8; 65536]>, head: AtomicUsize, tail: AtomicUsize }` — SPSC ring buffer, Release/Acquire ordering, `unsafe impl Sync`. `src/dma.rs`: `DMA_ALIGN = 4`, `DmaSlice{cell: CellId, ptr: *const u8, len: usize}` for zero-copy DMA. `src/graph.rs`: `MAX_CELLS = 1024`, `CellGraph{ cells: heapless::Vec<Cell, 1024> }`. `src/cell.rs`: `CellId(pub u32)`, `CellState{Alive, Sleeping, Dead}`, `Cell{id, state, tick: u64}`.

### 3.4 Neural analogue

QUF's 32-byte dial row is a **fixed-stride cell record**: 16-bit int, 16-bit Q15.15, 4-bit type tag, 24 B reserved overlay. Map this directly onto Tripartite-LFM: a per-token cell = 32 B, with the Q15.15 slot as a mixed-precision analog channel and the tag as a {Pathos, Logos, Ethos, Synthesizer} selector. The 4-B alignment of `PsramRing` and the 32-B section alignment of QUF are directly usable as the Jetson Thor memory layout.


---

## 4. exocortex-embed-mojo — JL projection and f64->i8 quantization

Repo exists (Mojo, 50 KB, pushed 2026-10-01). Sources: `src/exocortex_embed/{random_proj,quantize,vector,matrix,index}.mojo`.


### 4.1 Johnson-Lindenstrauss random projection

**Dimensions** (`random_proj.mojo:39-74`):
- `RandomProjection{input_dim, output_dim, projection_matrix: List[List[Float64]], _seed}`
- Matrix is `output_dim x input_dim`, row-major, `Float64`.
- Entry distribution: CLT approximation of N(0, 1/output_dim) — **sum of 12 uniforms minus 6**, then scaled.
- **Sparsity: none.** Dense Gaussian. The header cites Achlioptas (2001) sparse matrices as an alternative but chooses Gaussian "because Gaussian gives tighter JL bounds" (`random_proj.mojo:12-14`).
- **Seed handling** — a self-contained LCG, no external RNG (`random_proj.mojo:22-33`):

```mojo
struct LCG:
    var state: UInt64
    def __init__(out self, seed: Int):
        self.state = UInt64(seed) & 0xFFFFFFFFFFFFFFFF
    def next(mut self) -> Float64:
        self.state = self.state * 6364136223846793005 + 1442695040888963407
        var raw = Float64(self.state >> 33) / Float64(1 << 31)
        return raw - 0.5
```
(PCG-style 64-bit LCG constants; multiplier 6364136223846793005, increment 1442695040888963407.)

**JL target dimension** (`README.md`, JL Lemma section): `k >= 4*log(n) / (eps^2/2 - eps^3/3)`. Table: n=1000, eps=0.1 -> k=7184 (compression 0.09x, *worse*); n=1000, eps=0.3 -> k=598; n=10000, eps=0.3 -> k=871; n=100000, eps=0.5 -> k=570. The repo honestly concludes "JL lemma is most useful for *large n with moderate eps*."

**Projection path** (`random_proj.mojo:78-97`): wraps vector as 1 x input_dim, materializes the **transpose** of the projection matrix as input_dim x output_dim on every call, then `matmul(v_matrix, PT)`. This is O(input_dim x output_dim) memory churn per projection — a significant inefficiency for an edge target.

### 4.2 f64 -> i8 scalar quantization

Exact formulas (`quantize.mojo:6-14, 70-94`):
```
quantize(x_j)   = round(255 * (x_j - min_j) / (max_j - min_j)) - 128      -> [-128, 127]
dequantize(q_j) = min_j + (q_j + 128) * (max_j - min_j) / 255
reconstruction error per dimension ~= (max_j - min_j) / 255
```
- **Scale/zero-point**: per-dimension `mins[j]`, `maxs[j]` arrays (`List[Float64]`); zero-point is **fixed at -128** (not learned/asymmetric-shifted); scale = `(max_j - min_j)/255`.
- **Fit**: `fit(vectors)` computes per-dimension min/max over all vectors (init 1e308 / -1e308). **No codebook training** — explicit design choice (`quantize.mojo:21-26`): simpler, acceptable for dims 128-768, and "quantized_distance is a first-order approximation — good enough for pre-filtering before exact re-ranking."
- **Memory reduction**: 8x (f64 8 B -> i8 1 B; f32->i8 would be 4x) (`quantize.mojo:3-5`).
- **Error bound**: uniform quantization noise ~= span/255 per dimension.
- **Implementation deviation**: the code uses `Int(normalized) - 128` (truncation toward zero), not `round()` as documented — a systematic -0.5 LSB bias vs. the stated formula. Minor but real.
- `quantized_distance(q1, q2)` returns **unscaled** squared L2 in quantized space, documented "for ranking only" (`quantize.mojo:99-110`).

### 4.3 SIMD paths

`vector.mojo:26-95`: `dot`, `euclidean_distance`, `add`, `scale` all process **4 lanes** of f64 (256-bit AVX) with a scalar tail loop. **Honest caveat, quoted**: "NOTE: In Mojo 24.x, direct SIMD load from List requires unsafe pointer cast. Using scalar unroll as portable fallback." — i.e. the SIMD is *manual 4x unroll*, not true `SIMD[DType.float64, 4]` vector types (`vector.mojo:34-40`). The docstring says "Marked with comments where syntax is aspirational / may need adjustment" (`vector.mojo:7-8`).

`matrix.mojo:16-39`: `matmul` is naive O(n^3) with a **pre-transposed copy of B** for cache-friendly column access.
`index.mojo`: brute-force O(n*d) cosine search — explicitly "honest about complexity"; switches to HNSW/IVF past ~10K vectors.

**Parity contract**: `python/parity_check.py` diffs a `--- PARITY ---` block of `name <u64-bit-decimal | int>` lines between the Mojo binary and `python/oracle.py`; "Empty diff = bit-for-bit identical Float64 results."

### 4.4 Neural analogue

The chain Raw f64 (768 dims) -> JL projection -> i8 quantization -> brute-force cosine index is a **direct template for a compressed KV cache**: project the K/V space to a lower dimension with a seeded, reproducible projection (so the projection matrix can be baked into the model as a constant), then store i8 with per-dimension scale + fixed -128 zero-point, then re-rank. Caveats: the transpose-per-call is unacceptable at scale (precompute), the CLT-12 Gaussian is only approximately N(0,1), and the truncate-vs-round bias should be fixed.

---

## 5. rhythm-math-c — polyrhythms, LCM, syncopation, entropy

Repo exists (C99, 16 KB, pushed 2026-07-12). Headers `include/{polyrhythm,syncopation,meter,groove,tempo}.h`, impls in `src/`.

### 5.1 Exact definitions and formulas

**Polyrhythm** (`include/polyrhythm.h`, `src/polyrhythm.c`):
- `Polyrhythm { int rates[POLYRHYTHM_MAX_RATES /*16*/]; int count; }`
- `polyrhythm_lcm2(a,b)`: Euclidean GCD then `(|a|/gcd)*|b|`. Zero if either is 0.
- `polyrhythm_cycle_length(p) = LCM of all rates` (`polyrhythm_lcm_array`, folded pairwise).
- **Pattern**: voice v has step `cycle / rates[v]`; `flat[v*cycle + i] = (i % step == 0) ? 1 : 0`. Flat array of `count * cycle_length` ints.
- **Density** = `total_hits / cycle_length` where `total_hits = sum(rates[v])` (`src/polyrhythm.c:42-48`).
- **Complexity** = `cycle_length / sum(rates)` (`src/polyrhythm.c:50-57`).
- `polyrhythm_combined_cycle`: union of all voices over one cycle.

**Syncopation** (`include/syncopation.h`, `src/syncopation.c`):
- Header calls it "**Longuet-Higgins/Lee syncopation measure**".
- `syncopation_score(pattern, length, meter_numerator)`: metric weight `w` by beat position — `beat==0 -> 4.0`, `beat==num/2 -> 3.0`, `beat%2==0 -> 2.0`, else `1.0`. For each hit whose *next* slot is silent, add `wn - w` **only if wn > w** (`src/syncopation.c:6-40`).
- `offbeat_density`: fraction of hits at positions that are neither `0` nor `num/2`.

**Rhythmic entropy** (`src/syncopation.c:59-99`) — **Shannon entropy of the inter-onset interval distribution**, base 2:
```
collect hit positions (<=1024), compute intervals including wrap-around
     (last->first: length - hit_pos[n-1] + hit_pos[0])
count occurrences of each interval value
H = -sum_i (count_i / n_intervals) * log2(count_i / n_intervals)
```
Returns 0.0 if `n_hits < 2`. Note this is a *different* H from the conservation law's spectral entropy — a naming collision worth flagging in the design doc.

**Meter** (`include/meter.h`): `Meter{numerator, denominator}`; `meter_is_simple/compound/odd`, `meter_beat_count`, `meter_subdivision`, `meter_downbeats(measures)`, `meter_subdivisions(level)`, `time_signature_changes(meters, repeats)`.

**Groove** (`include/groove.h`): `GroovePattern{ int velocities[64]; double offsets[64]; int length; }`; `groove_average_velocity`, `swing_apply(grid, amount)`, `groove_velocity(pattern, accent_pattern)`, `microtiming_humanize(offsets, amount, seed)` — deterministic PRNG seeded for reproducibility.

**Tempo** (`include/tempo.h`): `Tempo{double bpm}`; `tempo_bpm_to_ms`, `tempo_ms_to_bpm`, `tempo_hz`, `tempo_period`, and three curve types LINEAR/EXPONENTIAL/LOGARITHMIC.

### 5.2 Existing use of rhythm as a schedule — **yes, it already exists**

The brief treats "polyrhythmic layer schedules" as new, but there is a working precedent.

**`agent-polyrhythm`** (Rust, 16 KB, pushed 2026-06-11) — "Polyrhythmic scheduling for heterogeneous agent fleets. Different agents, different rhythms, one groove." Exact API (`src/lib.rs`):
- `Beat(pub f64)` — position in a rhythmic timeline; `Add`/`Sub`.
- `RhythmicCycle{ name, period: f64, phase, velocity_pattern: Vec<f64> }`; `triggers_at(Beat)`, `next_trigger_after(Beat)`, `triggers_up_to(max_beat)`, `velocity_at(Beat)`, `count_triggers(duration)`.
- `Polyrhythm{ name, cycles }`; `full_cycle_period()` = **LCM of rounded periods**; `all_triggers(max_beat)` -> `Vec<(voice_index, Beat)>`.
- `groove_point(cycles) -> Beat` — "the earliest beat where all cycles align"; for integer periods this **is** the LCM (`src/lib.rs:170-178`).
- `find_alignments(cycles, max_beat)` — beats where >=2 cycles trigger (BTreeMap keyed on `(beat*1e6).round()` to make f64 keys exact).
- `detect_alignments` -> `CycleAlignment{beat, aligned_cycles, is_full_sync}`.
- `PolyrhythmicScheduler{ polyrhythm, assignments }` -> `generate_schedule(max_beat)`, `tasks_at(beat, max_beat)`, `schedule_one_full_cycle()`; `ScheduledTask{id, cycle_name, beat, priority}`.
- `SyncopationDetector{ reference_period }`: `detect(beats)` -> `SyncopationEvent{beat, on_grid, offset_from_grid, syncopation_strength}` where strength = `1.0 - (offset/ref - 0.5).abs()*2.0`; `syncopation_ratio(beats)` = fraction off-grid; `is_highly_syncopated` = ratio > 0.5.
- README example: 3:2 polyrhythm -> `full_cycle_period() = 6.0`; three voices 2,3,5 -> LCM = 30 beats.

**`plato-music-sync`** (Rust, 9.7 MB) — "Music cognition patterns for synchronizing Plato rooms — polyrhythmic scheduling, groove tracking, counterpoint". Inventoried; not opened in depth.

**`groove-analyzer`** (Python) — proves "groove IS the deadband epsilon": extracts microtiming from MIDI, fits a deadband epsilon that contains the groove pocket. Genre tolerance examples: **EDM ~ 3 ms, Jazz ~ 40 ms**. `FunnelPhase` = {NARROWING, ANOMALY}. This is a *timing tolerance* model directly applicable to Tripartite-LFM's per-layer schedules.

### 5.3 Neural analogue

Map directly: **layer k executes on voice k of a `Polyrhythm`**. `groove_point` = the beat where all layers align = the end of a full forward pass (a "measure"). `SyncopationDetector` gives a computable measure of how far a layer's actual firing deviates from the grid — use it as a **schedule-drift loss** term (penalize off-grid firing) rather than a hard gate. `rhythmic_entropy` (Shannon entropy of inter-onset intervals) is a natural *temporal diversity* regularizer for a layer that fires too regularly (collapse) or too irregularly (noise) — and it is the same functional form as the H in `forge-conservation`.

---

## 6. plato-neural-kernel and neural-plato — traces to training pairs

### 6.1 plato-neural-kernel — the exact record format

Source: `plato-neural-kernel/src/plato_neural_kernel/kernel.py` (267 lines).

**Input record** — `TraceEvent` dataclass (`kernel.py:12-19`):
```python
@dataclass
class TraceEvent:
    type: str          # "command" | "response" | "state_change" | "error"
    content: str
    timestamp: float
    metadata: dict[str, Any] = field(default_factory=dict)
```

**Output record** — `TrainingPair` dataclass (`kernel.py:22-29`):
```python
@dataclass
class TrainingPair:
    prompt: str
    completion: str
    source: str
    quality: float
```

**Extraction algorithm** (`extract_pairs`, `kernel.py:39-112`): scan events; `state_change` events accumulate into a context buffer; on a `command`, look ahead skipping `state_change` events until a `response`; prompt = `context + "\n\n" + command` (or the command alone if no context), completion = the response content. `error` events become `(prompt=error.content, completion="")` — **negative examples**. A `response` with no preceding command is framed individually.

**Quality score** (`score_pair`, `kernel.py:166-185`) — weighted 4-component:
```
0.3 * length_balance + 0.3 * specificity + 0.2 * actionability + 0.2 * freshness
```
- `_length_balance_score`: `min(len_p, len_c)/max(len_p, len_c, 1)` — ideal ~ 1:1.
- `_specificity_score`: `(unique_word_ratio + min(word_count/50, 1)) / 2`.
- `_actionability_score`: `min(matches/3, 1)` over a 24-word verb whitelist (`kernel.py:244-249`).
- `_freshness_score`: source-string based — `command+response` -> 1.0, `state_change` -> 0.8, `error` -> 0.5, else 0.7 (`kernel.py:257-265`).

**Dedup**: `dedup_pairs(pairs, threshold=0.9)` — Jaccard similarity on the **prompt** word set (`kernel.py:155-164`, `_jaccard_similarity` at 203-212).

**Export format** (`export_jsonl`, `kernel.py:187-197`) — one JSON object per line:
```json
{"prompt": "...", "completion": "...", "source": "...", "quality": 0.83}
```
(`json.dumps(record, ensure_ascii=False) + "\n"` — exactly the schema `plato-mythos` expects as `{"messages": [{"role":"user",...},{"role":"assistant",...}], "domain": ..., "confidence": ...}` — a **format mismatch to reconcile**.)

### 6.2 neural-plato — "Seed-2.0-mini's algorithms decomposed into raw computation"

The README (`neural-plato/README.md`) does **not** use that phrase; it says: "Fortran + Rust hybrid implementing the core computational primitives behind sparse memory models, constraint theory, and experimental forgetting curves." The GitHub *repo description* says "Fortran + Rust neural PLATO backend — Seed-2.0-mini's algorithms decomposed into raw computational primitives."

Concretely: the **algorithms Seed-2.0-mini (a DeepInfra-hosted LLM, `deepinfra/ByteDance/Seed-2.0-mini`) used in experiments were re-expressed as deterministic numerical kernels** in Fortran 2008 + Rust FFI — no LLM at runtime. Verified decomposition:

| Fortran module | Symbol | Purpose |
|---|---|---|
| `sparse_memory.f90` | `MemoryLayer{values(n_rows,n_cols,hidden_dim), row_keys(n_ranks,hidden_dim), row_embed(n_ranks,n_rows), col_keys, col_embed, tucker_core(n_ranks,n_ranks), linear_w(hidden_dim,4), n_rows, n_cols, hidden_dim, n_ranks, top_k}` | UltraMem-style sparse memory, Tucker-decomposed query-key retrieval (TDQKR) |
| | `tucker_scores(layer, query_vec, scores)` | q_rank = row_keys.q; c_rank = tucker_core.q_rank; row_proj(r) = row_embed(:,r).q_rank; col_proj(c) = col_embed(:,c).c_rank; scores = **outer product** row_proj x col_proj |
| | `top_k_indices`, `implicit_expand`, `compute_all_scores`, `find_top_k_2d` | top-k selection; 4x virtual expansion without memory cost |
| `amnesia_curve.f90` | `predict_accuracy(coverage)` | Forgetting curve: 8 empirical (coverage, accuracy) points; `AMNESIA_CLIFF = 0.10`; piecewise-linear interp; fallback linear fit `FIT_SLOPE=0.912, FIT_INTERCEPT=0.012`; `style_factor(style_id)` with 5 styles (0=direct 1.00, 1=conversational 0.95, 2=Socratic 0.88, 3=narrative 0.92, 4=technical ...) |
| `intent_snap.f90` | Eisenstein lattice snap | 2D positions -> nearest Eisenstein integer, dodecet 12-fold symmetry, vectorized |
| `negative_space.f90` | shadow reconstruction | Inference from explicit absence |
| `tucker_decompose.f90` | TDQKR | (listed in README; file exists) |

The **"Seed-2.0-mini" attribution is documented in the code**: `amnesia_curve.f90:1-4` — "Experimental forgetting curves from baton protocol experiments... Based on empirical data from **Seed-2.0-mini experiments (May 2026)**." The experiments live in `neural-plato/experiments/`: `seed_questions.py` ("Phase 2 Experiments: Questions Seed-2.0-mini Found"), `SEED-PHASE2-REPORT.md` ("Seed-2.0-mini generated 10 candidate questions at temp=1.0. Harsh reviewer (also Seed-mini) selected top 5"), `GROUND-TRUTH-AUDIT.md`, `LEARNED-PROJECTION-RESULTS.md`.

So the concrete meaning is: **Seed-2.0-mini was the experiment designer and hypothesis generator; the resulting algorithms were then frozen into pure numerical primitives** (Fortran + Rust) so they run without any model in the loop.

Rust side: `src/sparse_memory.rs` mirrors the Fortran. `SparseMemoryConfig{n_rows=64, n_cols=64, hidden_dim=128, n_ranks=16, top_k=8}` (defaults), `lcg_rand` with the same 6364136223846793005 multiplier (but increment **1**, vs. the exocortex LCG's 1442695040888963407 — a small inconsistency across the fleet), `seed = 42` fixed, init scale `sqrt(2/(n_ranks + hidden_dim))`.

**Honesty note**: `neural-plato/experiments/FALSIFICATION-REPORT.md` — 17/20 claims pass, C9 genuinely falsified (locality of quantized projection), C11 a test bug, C17 borderline. `GROUND-TRUTH-AUDIT.md` and `GROUND-TRUTH-FINAL.md` are the audit trail.

### 6.3 Neural analogue

`TraceEvent` -> `TrainingPair` is a **direct** template for Tripartite-LFM's distillation set: replace `type` with the block type (Pathos/Logos/Ethos/Synthesizer), `quality` with a conservation-adjusted score, and `metadata` with the `_meta{gamma, H, V}` triple so the training pair itself carries its conservation state. The 4-component quality weighting (0.3/0.3/0.2/0.2) is a ready-made scalar reward.

---

## 7. Cross-cutting: the repo that already proposes this architecture

**`plato-mythos`** (Python, pushed 2026-06-13, 533 KB) is the single most decision-relevant repo found, and is **not** in the assignment's named list. It is a "Recurrent-Depth Transformer (RDT) fine-tuned on PLATO tile data" with the explicit isomorphism (`README.md`, `PLATO-ARCHITECTURE.md:108-115`):

```
PLATO Room       -> MoE Expert Group    (routing, not random gates)
PLATO Tile       -> MLA Compressed KV   (knowledge = latent representation)
PLATO Curriculum -> RDT Loop Depth      (more rounds = deeper reasoning)
PLATO Deadband   -> ACT Halting         (stop when confident)
PLATO Shell      -> Depth-wise LoRA     (same base, different adapter per loop)
```

RDT update rule (`README.md`): `h_{t+1} = A.h_t + B.e + Transformer(h_t, e)`, with **the spectral radius constraint `rho(A) < 1`** standing in for the conservation law — the "load-bearing" mapping is documented in `RESEARCH.md:62-96`, which frames the conservation law there as **gamma + eta = C** (free potential + actualized work = total capacity), *not* `gamma + H = 1.283 - 0.159 log V`.

Three stated variants (`README.md`): edge-tiny 1B/dim512/**8 experts**/4 loops/4k ctx (Jetson Orin 2 GB); fleet-standard 3B/3072/64/16/4k (A100); research-heavy 10B/4096/128/24/8k (4090/H100).

**Data reality check** (`GAP-ANALYSIS.md`): target **8,800+ tiles across 913 rooms**; actual **1,009 tiles across ~25 canonical rooms (37 raw domains)** — an 88.5% tile gap and 96% room gap. The current dataset format is `{"messages": [{"role":"user",...},{"role":"assistant",...}], "domain": ..., "confidence": ...}`.

**The tile-library corpus I verified is ~61x larger than what mythos has.** `plato-tile-library` holds 162 rooms / 61,168 tiles on disk. Mythos's "8,800+ tiles across 913 rooms" target is therefore already met on the tile axis by a repo it did not scan — the gap is room coverage, not tile volume. **This is the highest-leverage actionable finding**: the training corpus for Tripartite-LFM already exists in `plato-tile-library` and needs only conversion to the `TrainingPair`/messages format.

---

## 8. Repo -> file -> symbol -> what it does -> candidate neural analogue

| Repo | File | Symbol | What it does | Candidate neural analogue |
|---|---|---|---|---|
| plato-tile-library | `*.json` (162 files) | room object `{tiles, created, tile_count, last_trained, workspace}` | Actual on-disk substrate: 162 rooms, 61,168 tiles | **Training corpus**; room = expert domain |
| plato-tile-library | `conservation.json` tiles[0] | tile record | Canonical tile fields incl. `_hash`, `provenance` | **Token/knowledge record** |
| plato-tile-core | `src/lib.rs:105` | `struct Tile` (18 fields) | Unified canonical tile type | **Knowledge slot schema** |
| plato-tile-core | `src/lib.rs:735-779` | `to_binary384` / `from_binary384` | 384-B fixed-stride tile codec (id 64 / q 128 / a 128 / domain 32 / tags 20 / f32 conf @372 / f32 ghost @376 / u32 use @380) | **384-B per-token memory cell** |
| plato-tile-core | `src/lib.rs:611-735` | `to_json` / `from_json` | Shared wire payload | **Tile<->token serialization** |
| plato-tile-spec | `src/plato_tile_spec/spec.py:44-55` | `class TileSpec` | Field-spec registry, validation, backward-compat check | **Schema versioning / migration** |
| plato-training | `plato_training/types.py:30,84-121` | `TileLifecycle{ACTIVE,SUPERSEDED,RETRACTED}`, `TrainingTile.transition/supersede/retract` | Tile lifecycle + audit trail | **Expert/version lifecycle** |
| plato-training | `plato_training/types.py:159-171` | `LamportClock{tick, merge, now}` | Causal ordering without wall clocks | **Vector/sequence ordering for distributed inference** |
| plato-room-persist | `src/lib.rs:21-95` | `Record`, `Operation`, `WalEntry`, `Image`, magic `plato-room-persist-1` | WAL + snapshot KV store, FNV-1a-64 checksum | **Event-sourced state** (mmap is *future*, per ARCHITECTURE.md) |
| plato-ng | `core/conservation_v2.py:42-56` | `CANONICAL_SLOPE=-0.159`, `CANONICAL_INTERCEPT=1.283`, `CANONICAL_R2=0.9602`, `SIGMA_GH=0.15` | Canonical law constants + provenance | **Router regularizer target** |
| plato-ng | `core/conservation_v2.py:62-72,133-150` | `predicted_sum`, `drift_flag` (NORMAL<=2s, WARNING<=3s, DRIFT>3s) | Prediction + drift levels | **Routing confidence bands** |
| plato-ng | `core/conservation.py:25-28,84-90` | `COUPLING_OFFSETS{topology:+0.4,directed:+0.2}`, `V_from_sum` | Per-coupling offsets; infer V from observed sum | **Expert-type-specific law offsets** |
| plato-ng | `core/gate_pipeline.py:23-39,45-160` | `AnomalyType{SPURIOUS_ENTROPY,COLLAPSE_MODE,ENTROPY_CLIFF,FORGED_METADATA}`, `SIGMA_BY_COUPLING`, `GatePipeline` | 4-stage PRM->Conservation->Governance->Persist gate | **Differentiable routing gates** |
| plato-ng | `core/gl9_integration.py:65-72,115-121` | `GL9_CORRECTION_FACTOR=0.355`, `C(V)=0.355(1-exp(-V/20))*topology_factor` | Fleet-size-dependent correction to gamma+H | **Router prior / capacity correction** |
| plato-ng | `core/conservation_compiler.py:60-90` | `class ConservationLaw{name, expression, expected, tolerance}` | Compiles a constraint spec into a law-checking gate | **Regularizer specification DSL** |
| plato-ng | `research/analytical-proof.md:9-29,431-460` | H = normalized spectral entropy of C; gamma = lambda_2(L)/lambda_V(L); p=109 | The only *derivation* of the law's shape (MP law) | **Spectral router regularizer** |
| plato-ng | `research/formal-audit.md:26-91` | Spectral Gap Theorem audit (CRITICAL/MAJOR) | Documents why spectral-gap completion criteria fail | **Guardrail on router design** |
| plato-ng | `research/spectral-gap-fixed.md:39-92` | Theorem 1a / 1b, `gamma_tilde=(l1-l2)/l1`, signed Laplacian `mu_2`, Lyapunov `Lambda` | Corrected theorems | **Robust router objective** |
| plato-ng | `research/expt-composite-metric.md:5-13,47-65` | `H=gamma_tilde*(|active|/n)`; degeneracy analysis | Second H definition + documented blind spot | **Active-expert-ratio term** |
| plato-ng | `services/conservation_monitor.py` | `ConservationMonitor.check_tiles` | Continuous runtime check; parsed JSON answer with {gamma,H,V} | **Online conservation telemetry** |
| plato-ng | `scripts/perpetual-daemon-v2.py:56-67` | `algebraic_normalized`, `coupling_entropy` (external `fleet_health_v2`) | Live runtime measurement — **impl not in any repo** | **Reference measurement harness (to be reimplemented)** |
| plato-ng | `docs/research/TRACK-01-MUTABLE-TILES.md:73-135` | `TileIdentity` / `TileVersion` (parent_hash chain, Lamport) | Mutable-tile-by-version-chain design (not implemented) | **Expert weight/versioning** |
| tripartite-room | `TRIPARTITE-ROOM-ARCHITECTURE.md:1301-1426` | Room lifecycle: birth->calibration->operation->growth->alert->death | Six-phase room lifecycle w/ timings and confidence growth | **Layer warmup / confidence schedule** |
| tripartite-room | `TRIPARTITE-ROOM-ARCHITECTURE.md:74-112` | Ground Truth / Constraint / Communication agents; orthogonality, growth rates, failure isolation | 3 orthogonal agents per room | **Pathos / Logos / Ethos expert specialization** |
| plato-ng | `services/tripartite/app_agent.py:22-40` | `APP_PROFILE`, `AGENT_NAME="h"`, `ROOM="tripartite-h"` | Self-filter writer; each agent writes constraints about itself | **Learned expert priors** |
| plato-tile-library | `tripartite-gamma.json`, `-h.json`, `-tau.json` | self-filter tiles w/ `{type, rule, value, confidence}` | On-disk agent personas as typed constraints | **Expert identity vectors** |
| Equipment-Consensus-Engine | `README.md` | Pathos/Logos/Ethos weighting | Deliberation across 3 dimensions | **3+1 MoE expert naming** (source of the brief's names) |
| forge-conservation | `src/lib.rs:110-225` | `shannon_entropy`, `conservation_ratio=min(H_out/H_in,1)`, `kl_divergence`, `mutual_information`, `bottleneck_score` | Tile-transform information preservation | **Per-layer information-preservation loss** |
| lau-conservation-spectral | `src/conservation.rs`, README API section | `LaplacianType{Combinatorial,Normalized,RandomWalk}`, `CR=lambda_2/lambda_n`, T1-T5, `wave_speed=sqrt(lambda_2)`, `coherence_time=CR/(1-CR)` | Full spectral conservation framework | **Router spectral analysis** |
| neural-conservation | `experiment.py:134-172` | `CR = 1 - Var(L.f)/Var(f)`, gradient-correlation graph, `spectral_conservation` | **CR measured on a neural net** | **Direct precedent for a differentiable CR regularizer** |
| conservation-spectral-ptx | `src/conservation_kernels.ptx` | `kernel_laplacian`, `kernel_power_iteration`, `kernel_conservation` (C(v)=alpha*D^-1*A*v + (1-alpha)*v) | Hand-written PTX; warp butterfly all-reduce (5 steps, O(log2 32)) | **On-device spectral router kernels on Thor** |
| neural-plato | `experiments/FALSIFICATION-REPORT.md` | C9 falsified; C11 test bug; C17 borderline | Honest negative results | **Required honesty section in the design doc** |
| quilt-c | `include/quilt/quf.h:46-112`, `src/quf.c` | QUF header (16 B), section table, `DIAL_ROW=32`, `EDGE_ROW=28`, `TICK=4`, `ALIGN=32`, Q15.15 | Byte-exact fixed-stride state format, C/Python/Verilog-identical | **Memory-mapped cell matrix layout** |
| quilt-c | `include/quilt/cell.h:70-81` | `struct quilt_cell_s{id, value, reads, n_reads, eval, user, version, journal}` | Minimal cell = struct + fn pointer + dependents | **Expert cell** |
| quilt-rust | `crates/quilt-wire/src/lib.rs:15-45` | 16-B frame: magic/version/kind/cell_id/seq u16/tick u32/value f32/CRC16-CCITT-FALSE | Pinned wire layout, LE, egocentric addressing | **Inter-layer token wire format** |
| quilt-edge-arch | `src/psram.rs`, `src/dma.rs`, `src/graph.rs` | `PSRAM_RING_SIZE=64K`, `align(4)`, `DMA_ALIGN=4`, `MAX_CELLS=1024` | no_std PSRAM ring + zero-copy DMA | **Jetson Thor unified-memory ring buffer** |
| quilt-mhs | `crates/quilt-mhs/src/device/mod.rs`, `mhs/types.rs` | `SheetRuntime{BTreeMap<String,SheetCell>, clock:f64}`, `DeviceManifest`, `SafetyEnvelope`, `Sample{t:f64}` | MHS device adapter (real spec unpublished) | **Hardware I/O envelope, NOT the state layout** |
| exocortex-embed-mojo | `src/exocortex_embed/random_proj.mojo:39-97` | `RandomProjection{input_dim,output_dim,matrix}`, LCG, CLT-12 Gaussian, scale 1/sqrt(k) | JL projection, dense, seeded 42 | **Compressed KV projection** |
| exocortex-embed-mojo | `src/exocortex_embed/quantize.mojo:32-110` | `ScalarQuantizer{mins,maxs}`, q=round(255(x-min)/span)-128, err=span/255 | f64->i8 per-dim scalar quant | **i8 KV cache with per-dim scale, zpt -128** |
| exocortex-embed-mojo | `src/exocortex_embed/vector.mojo:26-95` | `dot`, `norm`, `cosine_similarity`, 4-lane unroll | SIMD (manual 4x unroll, not true SIMD types) | **ARM NEON path** |
| exocortex-embed-mojo | `python/parity_check.py` | PARITY block diff vs `python/oracle.py` | Bit-for-bit f64 parity contract | **Quantization/kernel parity harness** |
| rhythm-math-c | `src/polyrhythm.c:5-71` | `polyrhythm_lcm2`, `cycle_length=LCM`, `density=sum(r)/cycle`, `complexity=cycle/sum(r)` | Polyrhythm math, C99 | **LCM layer schedule** |
| rhythm-math-c | `src/syncopation.c:6-99` | Longuet-Higgins/Lee `syncopation_score`, `offbeat_density`, `rhythmic_entropy` (Shannon of IOI) | Syncopation + temporal entropy | **Schedule-drift + temporal-diversity losses** |
| agent-polyrhythm | `src/lib.rs:32-330` | `Beat`, `RhythmicCycle`, `Polyrhythm`, `groove_point`, `detect_alignments`, `PolyrhythmicScheduler` | **Rhythm already used as a scheduler** | **Polyrhythmic layer schedule (precedent exists)** |
| groove-analyzer | `README.md` | deadband epsilon fit; EDM ~3 ms, Jazz ~40 ms | Groove pocket = deadband | **Per-layer timing tolerance** |
| plato-neural-kernel | `src/plato_neural_kernel/kernel.py:12-197` | `TraceEvent`, `TrainingPair`, `extract_pairs`, `score_pair`, `export_jsonl` | Traces->training pairs | **Distillation record format** |
| neural-plato | `fortran/sparse_memory.f90:6-236` | `MemoryLayer`, `tucker_scores` (outer product), `top_k_indices`, `implicit_expand` | UltraMem sparse memory w/ Tucker retrieval | **Sparse associative memory** |
| neural-plato | `fortran/amnesia_curve.f90:9-73` | `AMNESIA_CLIFF=0.10`, `FIT_SLOPE=0.912`, `style_factor` | Forgetting curve from coverage | **Depth/retention schedule** |
| neural-plato | `src/sparse_memory.rs:5-60` | `SparseMemoryConfig{64,64,128,16,8}`, LCG seed 42 | Rust mirror of Fortran memory | **Memory layer config** |
| pythagorean48 | `src/way.rs:6-89`, `src/pack.rs` | 60 exact directions in 6 bits; `FIRST[15]` Pythagorean triples; `pack([Way;8])->[u8;6]`; `quarter_all` w/ mask 0x4104_1041_0410 | Exact integer direction coding, no FP | **Discrete 6-bit trust/direction head** |
| pythagorean48 | `src/trail.rs`, `src/spot.rs` | `Trail` (40 B), `Spot` (801,125 grid parts/unit) | Exact direction sum / place arithmetic | **Trust-vector accumulation** |
| plato-mythos | `README.md`, `PLATO-ARCHITECTURE.md:108-115` | Room->MoE, Tile->MLA KV, Curriculum->RDT depth, Deadband->ACT, Shell->LoRA; `rho(A)<1` | **Existing design of this exact architecture** | **The prior art Tripartite-LFM must differentiate from** |

---

## 9. Contradictions with the project brief (decision-relevant)

1. **The conservation-law intercept is not one number.** 1.283 (code-enforced, R2=0.9602, V=5..200) vs **1.364** (live daemon + analytic derivation, R2=0.9956, V=3..100). Same slope. The *code* enforces the *worse* fit. A design that hard-codes 1.283 will drift against the actual runtime daemon, which predicts 1.364.
2. **The brief's "PLATO conservation law" is not the law plato-mythos uses.** Mythos's `RESEARCH.md` documents `gamma + eta = C` (free potential + actualized work = capacity) mapped to the spectral-radius constraint `rho(A)<1`. That is a *different* law from `gamma + H = 1.283 - 0.159 log V`. The brief conflates them.
3. **The brief's "Pathos / Logos / Ethos" are not the PLATO tripartite agents.** On disk the three PLATO agents are **gamma (Human), H (Application), tau (Hardware)** (`plato-ng/services/tripartite/`, rooms `tripartite-gamma/h/tau`). Pathos/Logos/Ethos appear only in three small repos (`Equipment-Consensus-Engine`, `synesis-agents`, `tripartite-agent`) and never in the operational PLATO codebase. Also **there is no "Synthesizer" agent** — the closest is the mythos "CODA (synthesis)" transformer stage.
4. **"quilt-mhs = memory-mapped matrix state layout" is wrong.** quilt-mhs is a device-adapter with a `BTreeMap` substrate and no mmap. The fixed-stride layouts are QUF (quilt-c) and QuiltWire (quilt-rust).
5. **gamma and H have two incompatible operational definitions**, spectral entropy vs `gamma_tilde*(|active|/n)`, and the *actual* runtime functions (`algebraic_normalized`, `coupling_entropy` in `fleet_health_v2`) are **not in any repo** — the runtime measurement path is undocumented and unverifiable from the corpus.
6. **H is not a proven quantity.** It is "conditionally validated" with a documented degeneracy (gamma->0 when lambda_1=lambda_2). A design treating H as a hard constraint will fail on split/disconnected fleets.
7. **The corpus is much larger than mythos believes.** 61,168 tiles / 162 rooms on disk vs mythos's 1,009 tiles and its 8,800-tile target. The training-data bottleneck is room coverage, not tile volume.
8. **The tile schema is not uniform.** `source` on 0.9% of tiles, `_hash` on 0.1%, `room_id` on 19%. A fixed-width memory cell must tolerate missing/extra fields — the 384-B codec is the only uniform-width artifact.
9. **"Polyrhythmic layer schedules" are not novel.** `agent-polyrhythm` already ships `PolyrhythmicScheduler`, `groove_point` (= LCM), and a syncopation detector; `plato-music-sync` does room synchronization.
10. **The 6-bit trust head is `pythagorean48` at 60 directions, not 48.** The repo's own README contrasts the older 48-direction version (max err 6.34 deg, typical 2.64 deg) against the current 60 (3.76 deg / 1.83 deg). If the brief means "48", it refers to the superseded `pythagorean48-codes` crate.
11. **The MoE router already exists in trace form.** `plato-tile-library/moe-router-experiments.json` contains real routing traces: "Activated: tension, synthesis, edge, calibration, forge" with a "Path: tension -> synthesis -> edge -> calibration -> forge -> forge -> calibration". Note "synthesis" *is* present as a 4th node — but it is a room, not a Synthesizer expert.
12. **The conservation-law *shape* is derived but the *constants* are not.** `analytical-proof.md` openly lists the -0.159 coefficient and the intercept as unproven, and shows the law **fails universality across coupling types** (1.2x spread at V=30). Do not present the law as analytically established.

---

## 10. Unknowns / risks

- **Unverified**: exact implementation of `coupling_entropy` / `algebraic_normalized` (`fleet_health_v2`); derivation of `provenance.tile_id`; whether the 1.283-vs-1.364 split is a deliberate version difference or an un-reconciled drift (the code comments call the *other* constant set "unverified", but never mention 1.364).
- **Unverified**: whether any repo implements the `plato-room-persist` `MmapBackend` (ARCHITECTURE.md marks it Future) — grep found none.
- **Unverified**: `plato-music-sync` internals (9.7 MB, not opened beyond inventory) — it is the likely home of room-level polyrhythmic sync and should be read before designing the schedule.
- **Unverified**: the actual Jetson Thor memory budget interaction. `plato-jetson` is a fork of Lucineer/plato-jetson running **Jetson Orin Nano 8 GB** with Evennia 4.5.0 (telnet:4000, web:4001) — *not* AGX Thor. `quilt-jetson` is the newer runtime but its Thor-specific numbers were not inspected. **No repo in scope documents AGX Thor unified-memory sizing.**
- **Risk**: the conservation law is a 2-parameter fit on a single experimental corpus (Batch 7, 5000+ samples, one generator fleet). Its `V in [5,200]` range and R2=0.9602 mean it explains ~4% of variance; as a *regularizer* it is more defensible than as a *constraint*.
- **Risk**: `forge-conservation`'s CR is a *byte-entropy* ratio (H_out/H_in) and is trivially 1.0 for constant-byte input — see the test `test_cr_compressed_data`. It is not a semantic conservation measure.
- **Risk**: `neural-conservation`'s CR is measured on tiny 2-layer MLPs with a hand-built gradient-correlation graph; the reported r = -0.25 for generalization gap is weak.
- **Gap**: no repo implements a *differentiable* version of the conservation law. `plato-mythos` maps it to `rho(A)<1` (a hard constraint, not a differentiable reward). Building the differentiable router regularizer is genuinely new work.

---

## 11. Suggested next step

Read the three highest-leverage remaining files before writing the architecture doc, in this order:

1. `plato-music-sync` (9.7 MB Rust) — the only place a room-level polyrhythmic *scheduler* could already exist; directly determines whether the layer-schedule design is new or incremental.
2. `plato-ng/research/analytical-proof.md:120-560` (the unread middle) — contains the finite-V corrections and the coupling-type universality analysis that determines whether one global law or per-coupling laws are needed.
3. `quilt-c/src/quf.c:150-496` — the QUF serializer's exact offset/alignment algorithm, needed to specify the memory-mapped layout numerically rather than by analogy.

Then resolve the two constants explicitly before any code is written: pick **1.283** (code-enforced) or **1.364** (daemon + derivation), and pick **one** operational definition of H (spectral entropy vs `gamma_tilde*(|active|/n)`) — the second needs the missing `fleet_health_v2` implementation reimplemented and made differentiable. Everything downstream (sigma bands, anomaly types, GL(9) correction, the differentiable router loss) is expressible in terms of those two choices.

---

*Verification performed: 51 repos cloned and read locally; file trees via `gh api`; tile corpus schema and content-hash algorithm verified by recomputation over 162 room files / 61,168 tiles; QUF, QuiltWire, 384-B codec, JL, quantization, rhythm, lifecycle, and CR formulas read from source. No GitHub state was modified.*
