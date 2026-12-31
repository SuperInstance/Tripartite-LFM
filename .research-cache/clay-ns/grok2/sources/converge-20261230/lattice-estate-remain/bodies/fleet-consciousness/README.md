# ⚒️ Fleet Consciousness

**Integrated Information Theory (IIT) applied to fleet dynamics.**

> *"The whole is more than the sum of its parts."*

This Rust crate provides mathematical tools to measure whether a fleet of coupled agents exhibits **genuine integrated information** — whether the collective behavior transcends simple additivity of individual agents.

## Why This Matters

In multi-agent systems (agent fleets, robot swarms, neural collectives), a fundamental question arises:

> **Is the fleet just a collection of independent agents, or does it form a genuinely integrated system?**

Fleet Consciousness quantifies this using three complementary measures:

| Measure | What It Captures |
|---------|-----------------|
| **Φ (Phi)** | Integrated information — how much the whole exceeds the sum of its parts |
| **Causal Density** | How much perturbations to each agent propagate through the fleet |
| **Attention Matrix** | Predictive relationships — who watches whom |

## Core Concepts

### Phi (Φ) — Integrated Information

Φ measures the **irreducibility** of a system. The idea:

1. Partition the fleet into two halves
2. Compute **MI(together)**: mutual information between the halves when they're coupled
3. Compute **MI(independent)**: mutual information assuming the halves evolved independently
4. **Φ = MI(together) − MI(independent)**

If Φ > 0, the whole is more than the sum of its parts — the fleet exhibits **integrated information**.

**Simplification**: This implementation uses a binned mutual information estimator with 4 bins per dimension, making it practical for real fleet data.

### Causal Density

Perturbation testing reveals causal structure:
- Perturb agent A → measure how all agents respond
- Build a **CausalMatrix** column-by-column
- **Causal density** = column sum → how much each agent influences the fleet

High causal density for an agent means it's a **causal hub**.

### Attention Matrix

Using **simplified Granger causality**:
- A[i][j] = Pearson correlation between j's lagged states and i's current states
- Indicates predictive relationships: how much does j's past tell us about i's present?
- **Attention entropy** measures whether attention is focused or distributed

## API Overview

```rust
use fleet_consciousness::*;

// Your fleet data: states[agent_id][time_step]
let states = vec![
    vec![0.1, 0.5, 0.9, 0.3, 0.7],  // Agent 0
    vec![0.2, 0.6, 1.0, 0.4, 0.8],  // Agent 1
];

// Full consciousness analysis
let report = ConsciousnessReport::analyze(&states);
println!("Phi: {}", report.phi);
println!("Integrated: {}", report.is_integrated);
println!("Causal density: {:?}", report.causal_density);
println!("Attention entropy: {}", report.attention.attention_entropy());
```

### Individual Components

```rust
// Causal matrix from perturbation test
let cm = CausalMatrix::from_perturbation_test(
    &baseline_states,
    &perturbed_states,
    agent_id  // which agent was perturbed
);
let density = cm.total_causal_density();
let symmetric = cm.is_symmetric(1e-6);

// Phi measure for a specific partition
let phi = PhiMeasure::compute(&states, (vec![0], vec![1, 2]));
assert!(phi.is_integrated());  // Phi > 0

// Attention matrix from predictive relationships
let attn = AttentionMatrix::from_predictive(&states, 1 /* lag */);
let leader = attn.most_attended(0);  // Who does agent 0 watch most?
let entropy = attn.attention_entropy();  // 0 = focused, 1 = distributed
```

## Use Cases

- **Fleet coordination analysis**: Which agents are the causal hubs?
- **Emergence detection**: Does a fleet show integration after learning?
- **Redundancy measurement**: Are agents redundant (symmetric coupling) or specialized?
- **Attention dynamics**: How does the fleet's focus evolve over time?

## Technical Design

- **Zero external dependencies** — pure Rust standard library
- **Simplified mutual information** — 4-bin discretization for tractability
- **Pearson-based Granger** — lag-1 predictive correlation
- **MIP search** — exhaustive bipartition search (2^(n-1) partitions)

### Limitations

- Phi estimation uses simplified binning; not suitable for rigorous academic IIT
- MIP search is exponential in agent count (≤ 20 agents recommended)
- Granger causality is linear; nonlinear relationships may be missed

## License

MIT

## Proving ground

Measured on the ProArt proving ground, 2026-12-29:

- cargo test on ProArt (CARGO_BUILD_JOBS=2): 39 passed, 0 failed.
- cargo clippy --all-targets: rc=0, 6 warning lines.
- no example/bench in repo; test counts above are the measured record.
