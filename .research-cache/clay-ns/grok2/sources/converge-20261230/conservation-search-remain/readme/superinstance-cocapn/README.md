# SuperInstance Cocapn — Fleet Captain

<p align="center">
  <img src="assets/images/hero-cocapn.jpg" width="680" alt="A figure of warm light at the fleet chart table, amber ship-lights scattered across the midnight dark — every hull accounted for, every route chosen">
</p>

The **bird's-eye coordinator** for the SuperInstance fleet — registering ships, auditing fleet-wide conservation (γ + η = C), routing payloads via least-loaded or specialized ships, and triggering rebalancing when load distribution skews.

## Why It Matters

A fleet of autonomous ships needs a coordinator that maintains global state, makes routing decisions, and enforces system-wide invariants. The Cocapn (Captain of the Fleet) fills this role: it tracks every ship's health, capacity, and conservation state; routes incoming work to the best-suited ship; and periodically rebalances load to prevent hotspots. This is the control-plane pattern from Kubernetes (kube-scheduler + controller-manager), service meshes (Istio Pilot), and distributed databases (CockroachDB's range leaseholders) — applied to the γ + η = C conservation framework.

## How It Works

### Fleet Registry

The Cocapn maintains a `HashMap<ShipId, ShipState>`:

```
ShipState {
    id: ShipId,
    conservation: ConservationState { gamma, eta, c },
    health: Healthy | Degraded | Down | Deregistered,
    active_load: u32,
    capacity: u32,
    last_heartbeat: u64,
    metadata: HashMap<String, String>,
}
```

### Conservation Audit

At any time, the Cocapn can compute fleet-wide conservation:

```
total_γ = Σ ship.conservation.gamma
total_η = Σ ship.conservation.eta
fleet_C = Σ ship.conservation.c

balanced if |total_γ + total_η - fleet_C| < tolerance
```

### Routing Decisions

When a payload arrives, the Cocapn selects a target ship:

1. **Hint-based**: if a capability hint is provided (e.g., `"gpu"`), filter to ships with matching metadata
2. **Least-loaded**: among candidates, pick the ship with the lowest `active_load`
3. **Fallback**: if no healthy ships, return `NoCandidate`

```
RoutingDecision {
    target: Option<ShipId>,
    reason: LeastLoaded | Specialized { capability } | Rebalance | NoCandidate,
    target_utilization: Option<f64>,
}
```

### Fleet Rebalancing

When load is skewed (some ships at 120%+ of average, others at 80%-), the Cocapn generates rebalancing decisions:

```
avg_load = total_load / ship_count
overcommitted = ships with load > 1.2 × avg
undercommitted = ships with load < 0.8 × avg
→ route overcommitted work to undercommitted ships
```

### Bottles (Message Passing)

Ships communicate with the Cocapn via **bottles** — message containers that carry state, requests, and responses through the fleet.

### Complexity

| Operation | Time |
|-----------|------|
| Register/deregister ship | O(1) |
| Aggregate states | O(s) where s = number of ships |
| Fleet audit | O(s) |
| Route (no hint) | O(s) to find min-load |
| Route (with hint) | O(s) to filter + O(s) to find min |
| Rebalance | O(s) to compute averages + O(s) to identify skew |

## Quick Start

```rust
use superinstance_cocapn::{InMemoryCocapn, Cocapn, ShipId, ShipState, ShipHealth, ConservationState};
use std::collections::HashMap;

fn main() {
    let mut captain = InMemoryCocapn::new();

    // Register ships
    captain.register_ship(ShipId("worker-1".into()), ShipState {
        id: ShipId("worker-1".into()),
        conservation: ConservationState { gamma: 0.6, eta: 0.4, c: 1.0 },
        health: ShipHealth::Healthy,
        active_load: 3,
        capacity: 10,
        last_heartbeat: 0,
        metadata: HashMap::new(),
    });
    captain.register_ship(ShipId("worker-2".into()), ShipState {
        id: ShipId("worker-2".into()),
        conservation: ConservationState { gamma: 0.5, eta: 0.5, c: 1.0 },
        health: ShipHealth::Healthy,
        active_load: 7,
        capacity: 10,
        last_heartbeat: 0,
        metadata: HashMap::new(),
    });

    // Route a payload — goes to least-loaded ship
    let decision = captain.route(b"payload", None);
    println!("Routed to: {:?} ({:?})", decision.target, decision.reason);

    // Audit fleet conservation
    let audit = captain.fleet_audit(0.01);
    println!("Fleet γ={:.2}, η={:.2}, C={:.2}, balanced={}", 
        audit.total_gamma, audit.total_eta, audit.fleet_c, audit.balanced);
}
```

## API

### `Cocapn` trait
- `register_ship(id, state)` / `deregister_ship(id)`
- `aggregate_states() -> FleetState`
- `fleet_audit(tolerance) -> FleetConservation`
- `route(payload, hint) -> RoutingDecision`
- `rebalance() -> Vec<RoutingDecision>`
- `handle_bottle(bottle) -> FleetBottle`

### Types
- `ShipId(String)` — unique ship identifier
- `ConservationState { gamma, eta, c }` — per-ship conservation vector
- `ShipHealth` — `Healthy`, `Degraded`, `Down`, `Deregistered`
- `RoutingDecision { target, reason, target_utilization }`

## Architecture Notes

The Cocapn is the brain of the SuperInstance fleet. It enforces the conservation law γ + η = C at the fleet level: individual ships maintain their own conservation, but the Cocapn audits the aggregate and triggers rebalancing when the fleet-wide sum drifts. See [Architecture](https://github.com/SuperInstance/SuperInstance/blob/main/ARCHITECTURE.md).

## References

- Verma, A. et al. (2015). *Kubernetes Scheduler*. github.com/kubernetes/community
- Ousterhout, J. (2018). *A Philosophy of Software Design*, Ch. 5-6 (modules and interfaces). YaleBooks.
- Huntsinger, J. (2019). *Control Planes in Modern Distributed Systems*. InfoQ.

## License

MIT
