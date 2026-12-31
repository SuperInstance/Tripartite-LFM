# si-fleet-health

> **Killer App Integration: si-conservation-gauge-live × si-bench × si-validator × si-scanner** — Fleet health dashboard with conservation gauges, drift detection, benchmarking, and compliance checking in one binary.

## What This Is

A complete fleet health monitoring system that combines 5 proven PoCs:
1. **Conservation gauges** — track γ + η = C per agent
2. **Drift detection** — Euclidean distance between behavioral fingerprints
3. **Benchmarking** — regression detection against baselines
4. **Compliance** — validation rules with severity levels
5. **Health scoring** — weighted composite → HEALTHY/DEGRADED/WARNING/CRITICAL

## Why It's a Killer App

Every team running distributed agents needs this. Conservation law = budget invariant is universal:
- CPU + memory = compute budget
- Spend + save = financial budget  
- Train + infer = GPU budget
- Any binary allocation

**Package as Docker, point at Kubernetes fleet, get health scores.**

## Usage

```rust
use si_fleet_health::*;

// Create snapshot
let snapshot = FleetSnapshot {
    agents: vec![
        AgentState { id: "a1".into(), gamma: 0.3, eta: 0.2, active: true, last_heartbeat: 100.0 },
        AgentState { id: "a2".into(), gamma: 0.3, eta: 0.2, active: true, last_heartbeat: 100.0 },
    ],
    total_budget: 1.0,
};

// Validate
let validator = ComplianceValidator::default_rules();
let report = validator.validate(&snapshot);

// Full health report
let report = FleetHealthReport { ... };
println!("Status: {}", report.status());  // HEALTHY
println!("JSON: {}", report.to_json());   // For dashboard
```

## Tests: 16

## License

MIT
