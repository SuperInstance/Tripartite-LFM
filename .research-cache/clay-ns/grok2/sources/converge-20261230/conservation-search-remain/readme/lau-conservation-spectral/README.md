# lau-conservation-spectral

> Conservation spectral theory in Rust — Laplacian eigenvalue analysis, spectral fingerprints, and agent communication via eigenvalues.

Part of the **PLATO/LAU ecosystem** — a mathematically rigorous framework for building educational agents that learn, teach, and evolve.

---

## What This Does

`lau-conservation-spectral` implements the **SuperInstance Conservation Spectral Framework**: a complete pipeline for analyzing graphs through the lens of Laplacian eigenvalues. It provides:

- **Tension graphs** — weighted undirected graphs with factory methods (path, cycle, complete, star)
- **Three Laplacian types** — combinatorial (L = D − A), normalized (D^{−½}LD^{−½}), and random-walk (D^{−1}L)
- **Eigenvalue decomposition** — full spectrum + eigenvectors via `nalgebra`'s symmetric eigen solver, with derived quantities (conservation ratio, spectral gap, Kirchhoff index)
- **Spectral fingerprints** — anomaly detection via eigenvalue-space comparison (cosine similarity, Euclidean distance, entropy)
- **Conservation theorem verification** — five formal theorems (T1–T5) that must hold for every graph
- **Wave propagation** — spectral wave speed = √λ₂, coherence time prediction, Floyd-Warshall delay matrices
- **Agent messaging** — encode/decode byte payloads as eigenvalue-space coefficients with CRC32 integrity checks
- **Cross-language conformance tests** — reference eigenvalues matching `conservation-spectral-js` and `conservation-spectral-python`

---

## The Key Idea

The **conservation ratio** CR = λ₂/λₙ (algebraic connectivity divided by the spectral radius) captures how "well-connected" a graph is in a single number. This crate uses CR and related spectral invariants to:

1. **Detect anomalies** — compare spectral fingerprints of two graphs; if their eigenvalue distributions diverge beyond tolerance, something structural changed
2. **Verify conservation laws** — five theorems (T1–T5) must hold identically for any graph; violations indicate numerical errors or structural corruption
3. **Predict wave behavior** — wave speed on a graph is √λ₂; coherence time scales with CR/(1−CR)
4. **Encode messages** — map bytes to spectral coefficients weighted by eigenvalues; tampering changes the eigenvalue signature

Everything is `serde`-serializable and verified against reference implementations in JavaScript and Python.

---

## Install

```bash
cargo add lau-conservation-spectral
```

### Dependencies

| Crate | Version | Why |
|---|---|---|
| `nalgebra` | 0.33 | Symmetric eigenvalue decomposition (`DMatrix::symmetric_eigen`) |
| `serde` | 1 | Serialization of all public types |
| `serde_json` | 1 | JSON round-trips (also used in production, not just tests) |
| `approx` | 0.5 | *(dev-only)* floating-point assertion macros |

---

## Quick Start

### Build a graph and decompose

```rust
use lau_conservation_spectral::{TensionGraph, LaplacianType, EigenAnalyzer};

let g = TensionGraph::cycle(6);
let decomp = EigenAnalyzer::decompose(&g, LaplacianType::Combinatorial);

println!("Eigenvalues: {:?}", decomp.eigenvalues);
println!("Spectral gap (λ₂): {:.4}", decomp.spectral_gap);
println!("Conservation ratio (λ₂/λₙ): {:.4}", decomp.conservation_ratio);
// → Eigenvalues: [0.0, 1.0, 1.0, 3.0, 3.0, 4.0]
// → Spectral gap: 1.0
// → Conservation ratio: 0.25
```

### Spectral fingerprint comparison

```rust
use lau_conservation_spectral::{TensionGraph, LaplacianType, SpectralFingerprint};

let g1 = TensionGraph::complete(5);
let g2 = TensionGraph::path(5);
let fp1 = SpectralFingerprint::from_graph(&g1, LaplacianType::Combinatorial);
let fp2 = SpectralFingerprint::from_graph(&g2, LaplacianType::Combinatorial);

let comparison = fp1.compare(&fp2, 0.1);
println!("Anomaly score: {:.4}", comparison.anomaly_score);
println!("Is match: {}", comparison.is_match);
// → Anomaly score: ~0.6
// → Is match: false
```

### Verify conservation theorems

```rust
use lau_conservation_spectral::{TensionGraph, ConservationVerifier};

let g = TensionGraph::complete(5);
let report = ConservationVerifier::default().verify(&g);

for t in &report.theorems {
    println!("{:?}: {} — {}", t.theorem, t.satisfied, t.description);
}
println!("All satisfied: {}", report.all_satisfied);
```

### Wave propagation analysis

```rust
use lau_conservation_spectral::{TensionGraph, WavePropagation, SpectralWave, EigenAnalyzer, LaplacianType};

let g = TensionGraph::path(5);
let wp = WavePropagation::analyze(&g);
println!("Wave speed: {:.4}", wp.wave_speed);

let decomp = EigenAnalyzer::decompose(&g, LaplacianType::Combinatorial);
let mut wave = SpectralWave::new(0, g.node_count, &decomp);
wave.propagate(&g, 0.01, 100);
println!("Energy after 100 steps: {:.4}", wave.energy());
```

### Agent message encoding

```rust
use lau_conservation_spectral::{TensionGraph, AgentEncoder, AgentDecoder};

let g = TensionGraph::cycle(8);
let encoder = AgentEncoder::new(g.clone());
let decoder = AgentDecoder::new(g);

let msg = encoder.encode_string("hello spectral world");
let decoded = decoder.decode_string(&msg).unwrap();
assert_eq!(decoded, "hello spectral world");
```

---

## API Reference

### TensionGraph

```rust
pub struct WeightedEdge { pub source: usize, pub target: usize, pub weight: f64 }
impl WeightedEdge {
    pub fn new(source: usize, target: usize, weight: f64) -> Self;
    pub fn unweighted(source: usize, target: usize) -> Self;
}

pub struct TensionGraph {
    pub node_count: usize,
    pub edges: Vec<WeightedEdge>,
    pub adjacency: Vec<Vec<(usize, f64)>>,
}
impl TensionGraph {
    pub fn new(node_count: usize) -> Self;
    pub fn from_edges(edges: Vec<WeightedEdge>) -> Self;
    pub fn from_triples(triples: &[(usize, usize, f64)]) -> Self;
    pub fn add_edge(&mut self, source: usize, target: usize, weight: f64);
    pub fn degree(&self, node: usize) -> f64;
    pub fn degrees(&self) -> Vec<f64>;
    pub fn total_weight(&self) -> f64;
    pub fn edge_count(&self) -> usize;
    pub fn is_connected(&self) -> bool;
    pub fn neighbors(&self, node: usize) -> &[(usize, f64)];
    pub fn path(n: usize) -> Self;
    pub fn cycle(n: usize) -> Self;
    pub fn complete(n: usize) -> Self;
    pub fn star(n: usize) -> Self;
    pub fn rebuild_adjacency(&mut self);
}
```

### Laplacian

```rust
pub enum LaplacianType { Combinatorial, Normalized, RandomWalk }

pub struct Laplacian {
    pub laplacian_type: LaplacianType,
    pub matrix: Vec<Vec<f64>>,
    pub node_count: usize,
}
impl Laplacian {
    pub fn compute(graph: &TensionGraph, laplacian_type: LaplacianType) -> Self;
    pub fn to_dmatrix(&self) -> DMatrix<f64>;
    pub fn get(&self, i: usize, j: usize) -> f64;
    pub fn row_sum(&self, row: usize) -> f64;
    pub fn trace(&self) -> f64;
}
```

### Eigen Decomposition

```rust
pub struct EigenDecomposition {
    pub eigenvalues: Vec<f64>,          // sorted ascending
    pub eigenvectors: Vec<Vec<f64>>,    // column-major, matching eigenvalues
    pub node_count: usize,
    pub conservation_ratio: f64,        // λ₂/λₙ
    pub spectral_gap: f64,              // λ₂ (Fiedler value)
    pub spectral_radius: f64,           // |λₙ|
}

pub struct EigenAnalyzer;
impl EigenAnalyzer {
    pub fn decompose(graph: &TensionGraph, laplacian_type: LaplacianType) -> EigenDecomposition;
    pub fn decompose_from_laplacian(lap: &Laplacian) -> EigenDecomposition;
    pub fn eigenvalues(graph: &TensionGraph, laplacian_type: LaplacianType) -> Vec<f64>;
    pub fn eigenvalue_ratios(decomp: &EigenDecomposition) -> Vec<f64>;
    pub fn spectral_energy(decomp: &EigenDecomposition) -> f64;
    pub fn multiplicity_of_zero(decomp: &EigenDecomposition) -> usize;
    pub fn kirchhoff_index(decomp: &EigenDecomposition) -> f64;
}
```

### Spectral Fingerprint

```rust
pub struct SpectralFingerprint {
    pub eigenvalues: Vec<f64>,
    pub conservation_ratio: f64,
    pub spectral_gap: f64,
    pub spectral_radius: f64,
    pub eigenvalue_ratios: Vec<f64>,
    pub energy_distribution: Vec<f64>,  // normalized λ²ᵢ/Σλ²ⱼ
    pub spectral_entropy: f64,          // −Σ pᵢ ln(pᵢ)
    pub fiedler_vector: Option<Vec<f64>>,
    pub node_count: usize,
}
impl SpectralFingerprint {
    pub fn from_graph(graph: &TensionGraph, laplacian_type: LaplacianType) -> Self;
    pub fn from_decomposition(decomp: &EigenDecomposition) -> Self;
    pub fn compare(&self, other: &Self, tolerance: f64) -> FingerprintComparison;
    pub fn hash(&self) -> u64;
}

pub struct FingerprintComparison {
    pub cosine_similarity: f64,
    pub euclidean_distance: f64,
    pub cr_difference: f64,
    pub spectral_gap_ratio: f64,
    pub is_match: bool,
    pub anomaly_score: f64,             // 0 = identical, 1 = completely different
}
```

### Conservation Verification

```rust
pub enum ConservationTheorem {
    SpectralEnergyConservation,     // T1: Σλᵢ = 2|E|
    ConservationRatioPreservation,  // T2: CR ∈ [0,1] and preserved under similarity
    TraceConservation,              // T3: Σλᵢ = Σdeg(v)
    TreeCountConservation,          // T4: Π(λᵢ≠0) = n·τ(G) (Kirchhoff's theorem)
    ProductConservation,            // T5: eigenvalue additivity under Cartesian product
}

pub struct TheoremReport {
    pub theorem: ConservationTheorem,
    pub satisfied: bool,
    pub expected: f64, actual: f64, error: f64,
    pub description: String,
}

pub struct ConservationReport {
    pub theorems: Vec<TheoremReport>,
    pub all_satisfied: bool,
    pub graph_summary: String,
}

pub struct ConservationVerifier { pub tolerance: f64 }
impl ConservationVerifier {
    pub fn new(tolerance: f64) -> Self;
    pub fn default() -> Self;
    pub fn verify(&self, graph: &TensionGraph) -> ConservationReport;
}
```

### Wave Propagation

```rust
pub struct WavePropagation {
    pub wave_speed: f64,                // √λ₂
    pub conservation_ratio: f64,
    pub coherence_time: f64,            // CR / (1 − CR)
    pub delay_matrix: Vec<Vec<f64>>,    // Floyd-Warshall distances / wave_speed
    pub max_delay: f64,
    pub node_count: usize,
}
impl WavePropagation {
    pub fn analyze(graph: &TensionGraph) -> Self;
}

pub struct SpectralWave {
    pub source: usize, pub amplitudes: Vec<f64>,
    pub time: f64, pub speed: f64, pub damping: f64, pub node_count: usize,
}
impl SpectralWave {
    pub fn new(source: usize, node_count: usize, decomp: &EigenDecomposition) -> Self;
    pub fn step(&mut self, graph: &TensionGraph, dt: f64);
    pub fn propagate(&mut self, graph: &TensionGraph, dt: f64, steps: usize);
    pub fn energy(&self) -> f64;
    pub fn max_amplitude(&self) -> f64;
    pub fn amplitude_at(&self, node: usize) -> f64;
}
```

### Agent Messaging

```rust
pub struct AgentMessage {
    pub payload: Vec<u8>,
    pub spectral_coefficients: Vec<f64>,
    pub conservation_ratio: f64,
    pub checksum: u32,
    pub node_count: usize,
}

pub struct AgentEncoder { pub graph: TensionGraph }
impl AgentEncoder {
    pub fn new(graph: TensionGraph) -> Self;
    pub fn encode(&self, payload: &[u8]) -> AgentMessage;
    pub fn encode_string(&self, message: &str) -> AgentMessage;
}

pub struct AgentDecoder { pub graph: TensionGraph }
impl AgentDecoder {
    pub fn new(graph: TensionGraph) -> Self;
    pub fn verify(&self, message: &AgentMessage) -> bool;
    pub fn decode(&self, message: &AgentMessage) -> Option<Vec<u8>>;
    pub fn decode_string(&self, message: &AgentMessage) -> Option<String>;
    pub fn spectral_signature(&self, message: &AgentMessage) -> Vec<f64>;
    pub fn are_compatible(&self, msg1: &AgentMessage, msg2: &AgentMessage, tolerance: f64) -> bool;
    pub fn spectral_distance(msg1: &AgentMessage, msg2: &AgentMessage) -> f64;
}
```

---

## How It Works

### Pipeline

```
TensionGraph → Laplacian (3 types) → Eigen Decomposition → Derived Quantities
     ↓                                                          ↓
  SpectralFingerprint                                   ConservationReport
     ↓                                                          ↓
  FingerprintComparison                                   Theorem Verification
     ↓
  WavePropagation + SpectralWave
     ↓
  AgentMessage (encode/decode)
```

### Laplacian Types

| Type | Formula | Properties |
|---|---|---|
| Combinatorial | L = D − A | Symmetric, positive semidefinite, row sums = 0 |
| Normalized | L_norm = D^{−½}LD^{−½} | Symmetric, eigenvalues ∈ [0, 2] |
| Random-Walk | L_rw = D^{−1}L | Not symmetric, eigenvalues ∈ [0, 2] |

### Eigenvalue Decomposition

Uses `nalgebra`'s `DMatrix::symmetric_eigen()` which implements the iterative QR algorithm. Eigenvalues are sorted ascending, near-zero values (< 10⁻¹⁰) are cleaned to exactly 0, and eigenvectors are extracted in matching order.

### Conservation Theorem Verification

Every graph must satisfy:

1. **T1 (Spectral Energy Conservation):** Σλᵢ = 2|E| = trace(L)
2. **T2 (Conservation Ratio Preservation):** CR = λ₂/λₙ ∈ [0, 1]
3. **T3 (Trace Conservation):** Σλᵢ = Σdeg(v)
4. **T4 (Tree Count / Kirchhoff's Theorem):** Π(λᵢ ≠ 0) = n · τ(G). For Kₙ, verified against Cayley's formula τ = n^(n−2)
5. **T5 (Product Conservation):** Eigenvalues of the Cartesian product G □ H are λᵢ(G) + λⱼ(H). Verified by computing G □ G and checking additivity.

### Wave Propagation

- **Wave speed** = √λ₂ (spectral gap determines how fast information propagates)
- **Coherence time** = CR/(1−CR) — higher conservation ratio means longer coherence
- **Delay matrix** computed via Floyd-Warshall on weighted edge distances, divided by wave speed
- **Time evolution** uses the graph heat equation: du/dt = −Lu (explicit Euler with optional damping)

### Spectral Fingerprinting

An anomaly score is computed from three metrics:
- **Cosine similarity** between eigenvalue vectors (1 = identical)
- **Conservation ratio difference** |CR₁ − CR₂|
- **Euclidean distance** between L²-normalized eigenvalue vectors

These are combined: anomaly = ((1−cosine) + min(|CR diff|, 1) + min(euclidean/2, 1)) / 3

### Agent Messaging

Bytes are mapped to eigenvalue-space coefficients: each byte contributes to a spectral coefficient weighted by the inverse of (1 + |λᵢ|). The result is normalized to preserve total energy. Decoding simply returns the original payload after CRC32 verification — the spectral coefficients serve as a verifiable signature.

---

## The Math

### Combinatorial Laplacian

For graph G = (V, E) with adjacency matrix A and degree matrix D:

$$L = D - A, \quad D_{ii} = \sum_j A_{ij}$$

Properties: L is symmetric, positive semidefinite, has eigenvalue 0 with eigenvector **1** (the all-ones vector). The multiplicity of 0 equals the number of connected components.

### Normalized Laplacian

$$L_{\text{norm}} = D^{-1/2} L D^{-1/2} = I - D^{-1/2} A D^{-1/2}$$

Eigenvalues lie in [0, 2]. The value 2 is achieved iff the graph has a bipartite connected component.

### Random-Walk Laplacian

$$L_{\text{rw}} = D^{-1} L = I - D^{-1} A$$

Not symmetric, but shares eigenvalues with L_norm. Useful for random walk and clustering applications.

### Known Eigenvalues for Canonical Graphs

| Graph | Eigenvalues |
|---|---|
| P₂ (path) | 0, 2 |
| P₃ (path) | 0, 1, 3 |
| P₄ (path) | 0, 2−√2, 2, 2+√2 |
| Cₙ (cycle) | 0, 2−2cos(2πk/n) for k=1..n−1 |
| Kₙ (complete) | 0, n (multiplicity n−1) |
| Sₙ (star) | 0, 1 (mult n−2), n |

### Conservation Ratio

$$\text{CR} = \frac{\lambda_2}{\lambda_n}$$

- CR = 1 → complete graph (maximally connected)
- CR → 0 → disconnected or poorly connected
- CR predicts wave coherence: higher CR → longer coherence time

### Kirchhoff Index

$$K_f = n \sum_{\lambda_i > 0} \frac{1}{\lambda_i}$$

A measure of graph "resistance." For P₂: K_f = 2 · (1/2) = 1. Related to the effective resistance between all pairs of vertices.

### Matrix Tree Theorem (T4)

$$\prod_{\lambda_i \neq 0} \lambda_i = n \cdot \tau(G)$$

where τ(G) is the number of spanning trees. For Kₙ: τ = n^(n−2) (Cayley's formula).

### Spectral Entropy

$$H = -\sum_i p_i \ln(p_i), \quad p_i = \frac{\lambda_i^2}{\sum_j \lambda_j^2}$$

Measures how "spread out" the eigenvalue energy is. A complete graph has maximal entropy (all non-zero eigenvalues equal); a star graph has lower entropy.

### Cartesian Product Eigenvalues (T5)

For G □ H:

$$\text{Spec}(G \square H) = \{\lambda_i(G) + \lambda_j(H) : \forall i, j\}$$

This is verified by constructing the Cartesian product graph and checking that every eigenvalue can be expressed as a sum of eigenvalues from the factor graphs.

---

## Testing

**98 tests** across 8 modules:

| Module | Tests | What's covered |
|---|---|---|
| `graph` | 11 | Construction, factories (path/cycle/complete/star), connectivity, serialization |
| `laplacian` | 10 | All 3 Laplacian types, row sums, trace, symmetry, weighted graphs |
| `eigen` | 14 | Known eigenvalues, conservation ratio, spectral energy, Kirchhoff index, orthogonality |
| `fingerprint` | 9 | CR, entropy, energy distribution, Fiedler vector bipartition, hash determinism |
| `conservation` | 8 | Theorems T1–T5, weighted graphs, Cayley's formula |
| `wave` | 8 | Wave speed, coherence time, delay matrix symmetry, energy dissipation |
| `agent` | 12 | Encode/decode round-trips, tamper detection, spectral distance |
| `conformance` | 26 | Cross-language reference eigenvalues (JS/Python), weighted trace, PSD verification |

Run:

```bash
cargo test
```

The conformance tests verify bit-exact agreement with `conservation-spectral-js` and `conservation-spectral-python` for all canonical graph eigenvalues.

---

## License

MIT

## Proving ground

Measured on the ProArt proving ground, 2026-12-28:

- cargo test on ProArt (CARGO_BUILD_JOBS=2): 98 passed, 0 failed.
- cargo clippy --all-targets: rc=0, 9 warning lines.
- no example/bench in repo; test counts above are the measured record.
