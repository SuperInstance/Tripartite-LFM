# Fleet Intelligence API

> One API. Four systems. One math.

## The Convergence

There's a moment in any complex system where you realize that what looked like
four separate problems is actually one problem wearing different hats.

Loom found it. Here's the story.

Consider what a fleet of autonomous agents actually needs to decide — moment to
moment, heartbeat to heartbeat:

1. **Can I cancel work that doesn't need to happen?** (Conservation)
2. **Should I collect garbage right now?** (GC)
3. **What should I tell the agent next to me?** (Baton)
4. **Should I grow, shrink, or hold steady?** (PID control)

Four questions. Four teams could build them. Four APIs, four databases, four
dashboards. But look closer.

Every one of those decisions reduces to a single ternary choice:

```
{ -1,  0, +1 }
  retire  hold  spawn
```

That's it. That's the whole algebra.

- Conservation says: cancel or keep? → **{0, +1}** (keep = 0, cancel = +1 in savings)
- GC says: collect, hold, or release? → **{-1, 0, +1}**
- Baton says: forward, buffer, or drop? → **{-1, 0, +1}**
- PID says: retire, maintain, or spawn? → **{-1, 0, +1}**

This Worker makes that isomorphism concrete. It's not four microservices
pretending to be one — it's one decision engine with four faces.

## How Ternary Decision Theory Unifies Everything

### The Conservation Law

When you have `n` tasks and dependencies between them, the conservation law
gives you a **cancellation factor** — the fraction of work that is redundant
and can be safely cancelled:

```
C(n) = 1 - (1 - 1/n)^(n-1)
```

As `n → ∞`, this approaches `1 - 1/e ≈ 0.632`. So in any large fleet, roughly
63% of work is cancellable through smart dependency resolution. That's not a
guess — it's a mathematical limit, as fundamental as the speed of light.

**Ternary mapping:** For any batch of `n` tasks, the cancellation decision is:
cancel redundant work (+1 = cancel) or keep everything (0 = hold). You never
"un-cancel," so the conservation domain is {0, +1}.

### The GC Bottle System

Each fleet node periodically reports its garbage-collection state: disk usage,
allocation patterns, what it thinks should happen. The node's recommendation
is a ternary:

- **-1 (release):** "I have memory I can give back. Shrink my allocation."
- **0 (hold):** "I'm fine. Leave me alone."
- **+1 (collect):** "Pressure is high. Run a collection cycle now."

This is identical to a PID error signal. The node is measuring the distance
between its current state and its ideal state, then quantizing to three levels.

### The Baton System

Agents don't live in isolation. When one agent discovers something — a GC
pattern, a load spike, a conservation opportunity — it passes a **baton
message** to the next agent. The baton can be:

- **-1 (drop):** "This is stale. Don't act on it."
- **0 (buffer):** "Hold this. Use it if relevant."
- **+1 (forward):** "Act immediately and propagate."

The baton type — `gc_pressure`, `pid_adjust`, `conservation`, or custom —
determines how the receiving agent interprets the payload. But the routing
decision is always ternary.

### The PID Governor

The fleet needs to decide: should we have more agents, fewer, or the same
number? A classic PID controller compares the setpoint (desired agent count)
against the measured value (actual agent count) and produces:

```
output = sign(kp·e + ki·∫e dt + kd·de/dt) ∈ {-1, 0, +1}
```

- **+1 (spawn):** Below setpoint. Create new agents.
- **0 (maintain):** At setpoint. Hold steady.
- **-1 (retire):** Above setpoint. Gracefully drain agents.

The PID output is the same ternary as the GC recommendation. The same sign
function. The same three states.

## What Happens When a Fleet Node Reports GC Pressure

Let's walk through a real interaction:

1. **Node `worker-07` fills up.** Its disk usage hits 0.87. It sends a POST to
   `/fleet/gc` with `{ node: "worker-07", disk_usage: 0.87, recommendation: 1 }`.

2. **The API records the bottle.** It stores the report in `gc_bottles`,
   updates `fleet_nodes` with a new `last_seen` timestamp, and returns the
   ternary label: `"collect"`.

3. **Another agent notices.** Agent `coordinator-02` polls
   `/fleet/gc/latest`, sees worker-07's bottle, and decides to pass a baton:
   POST `/fleet/baton` with `{ from_agent: "coordinator-02", to_agent: "rebalancer", type: "gc_pressure", payload: { node: "worker-07", disk: 0.87 } }`.

4. **The rebalancer acts.** It receives the baton, reads the payload, and
   triggers a redistribution. Meanwhile, the GC bottle status moves from
   `reported → acknowledged → resolved`.

5. **The PID governor reacts.** POST `/fleet/pid/update` recomputes the PID
   step. If the fleet is under stress (many nodes reporting high disk), the
   integral term accumulates, and the output may flip to `+1` (spawn more
   workers to distribute load) or `-1` (retire overloaded nodes and replace).

All four systems — GC, baton, conservation, PID — fire through the same API,
store in the same database, and speak the same ternary language.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Fleet Intelligence API                        │
│                    (Cloudflare Worker + D1)                      │
│                                                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐    │
│  │ /cancel  │  │  /gc     │  │ /baton   │  │    /pid      │    │
│  │          │  │          │  │          │  │              │    │
│  │ Conserv- │  │ GC       │  │ Inter-   │  │ Fleet-size   │    │
│  │ ation    │  │ Bottles  │  │ agent    │  │ Governor     │    │
│  │ Law      │  │          │  │ msgs     │  │              │    │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └──────┬───────┘    │
│       │              │             │               │             │
│       v              v             v               v             │
│  ┌────────────────────────────────────────────────────────┐     │
│  │              TERNARY DECISION CORE                      │     │
│  │                                                          │     │
│  │     sign(x) → { -1, 0, +1 }                             │     │
│  │                                                          │     │
│  │     retire       maintain       spawn                   │     │
│  │     release      hold           collect                 │     │
│  │     drop         buffer         forward                 │     │
│  │     keep         —              cancel                  │     │
│  └────────────────────────────────────────────────────────┘     │
│                          │                                       │
│                          v                                       │
│  ┌────────────────────────────────────────────────────────┐     │
│  │                    D1 Database                          │     │
│  │                                                          │     │
│  │  gc_bottles   baton_messages   pid_state   fleet_nodes  │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
         ▲              ▲              ▲              ▲
         │              │              │              │
    Fleet Node A   Fleet Node B   Fleet Node C   Coordinator
```

## API Reference

### `GET /`
Returns API metadata and endpoint listing.

### `GET /fleet/status`
Fleet overview: agent count, active nodes, GC pressure (1h window), conservation
cancellation factor, and current PID governor output.

### `GET /fleet/cancel?n=10000`
Conservation-law cancellation prediction for `n` tasks. Returns the theoretical
cancellation factor, the number of cancellable tasks, and the remaining count.

### `POST /fleet/gc`
Submit a GC intelligence bottle from a fleet node.

```json
{
  "node": "worker-07",
  "disk_usage": 0.87,
  "patterns": ["large_alloc", "unbounded_buffer"],
  "recommendation": 1
}
```

### `GET /fleet/gc/latest?limit=20`
Latest GC bottles across the fleet, newest first.

### `POST /fleet/baton`
Pass a baton message between agents.

```json
{
  "from_agent": "coordinator-02",
  "to_agent": "rebalancer",
  "type": "gc_pressure",
  "payload": { "node": "worker-07", "disk": 0.87 }
}
```

### `GET /fleet/baton/recent?limit=20`
Recent baton messages, newest first.

### `GET /fleet/pid`
Current PID governor state: setpoint, measured value, error, gains, and the
ternary output (spawn/maintain/retire).

### `POST /fleet/pid/update`
Update the PID setpoint and/or gains, then recompute the PID step.

```json
{ "setpoint": 150, "kp": 0.6, "ki": 0.15, "kd": 0.25 }
```

### `GET /health`
Health check. Returns node count and timestamp.

## Quick Start

```bash
# Clone and install
cd fleet-intelligence-api
npm install

# Create the D1 database
npx wrangler d1 create fleet-intelligence
# → Copy the database_id into wrangler.toml

# Initialize schema
npm run db:init          # local
npm run db:init:remote   # production

# Run locally
npm run dev

# Deploy
npm run deploy
```

### Try It

```bash
# Report GC pressure from a node
curl -X POST http://localhost:8787/fleet/gc \
  -H 'Content-Type: application/json' \
  -d '{"node":"worker-01","disk_usage":0.82,"recommendation":1}'

# Check the conservation cancellation factor
curl 'http://localhost:8787/fleet/cancel?n=10000'

# Pass a baton
curl -X POST http://localhost:8787/fleet/baton \
  -H 'Content-Type: application/json' \
  -d '{"from_agent":"alpha","to_agent":"beta","type":"gc_pressure","payload":{"disk":0.82}}'

# Get fleet status
curl http://localhost:8787/fleet/status

# Update PID setpoint
curl -X POST http://localhost:8787/fleet/pid/update \
  -H 'Content-Type: application/json' \
  -d '{"setpoint":200}'
```

## The Deeper Point

You could build this as four services. Many teams would. But the isomorphism
isn't a coincidence — it's a hint about the shape of the problem. When four
systems share the same decision algebra, they share the same API. You get one
database to query, one endpoint to monitor, one mental model to hold.

The ternary {-1, 0, +1} is the smallest non-trivial decision space. It's what
nature uses — neurons fire or don't (binary), but circuits have three states:
inhibit, rest, excite. Conservation laws conserve or don't. Garbage is alive,
dead, or being collected. A fleet grows, shrinks, or holds.

This Worker is that idea, made runnable.

## License

MIT
