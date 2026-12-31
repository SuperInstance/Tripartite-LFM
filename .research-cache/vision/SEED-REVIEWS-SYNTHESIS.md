# SEED-REVIEWS SYNTHESIS — application crates from three external reviews (2026-12-30 17:5x)

Three user-supplied reviews (banked as seeds) converge on one thesis: the white space is the
INTERSECTION of four properties no competitor holds together — (1) hash-chained receipts,
(2) hard-constraint-aware computation (ternary), (3) cross-substrate byte-exact determinism,
(4) persistent CRDT memory. Each review names application domains (clinical, supply-chain,
industrial IoT, reproducible science, personal agent fleets, agent-code provenance). The
reviews reference the broader SuperInstance estate (quilt, Murmur, audit-trail, pincher,
flux-core) — those are OTHER lanes. THIS line builds the verification/math primitives they all
need. Below: the buildable crate lanes grounded in OUR published crates, ranked.

## The four primitive crates (the verifiable-agent-infrastructure core)

1. **receipt-ledger** (audit primitive — everything receipts into it). A hash-chained,
   HUMAN-READABLE, provable receipt ledger for agent actions/decisions/state. The gap the
   reviews name: LangSmith/Helicone LOG but cannot PROVE; our ledger makes the state itself
   verifiable, names the first bad record, replayable. Consumes honest-core (Cert/Verdict/
   Refusal), verdict-log (run/v1 schema), weight-journal (hash-chain) BY VERSION. Novel because
   provable + human-readable + replayable in one. Name FREE (404). BUILD FIRST.

2. **constraint-gate** (admission primitive — constraint-governed action). Hard constraints at
   generation/action time: a proposed action that violates a rule is STRUCTURALLY refused, not
   flagged-later. Typed verdict (admit/refuse/uncertain) + receipt. Consumes constraint-theory-core
   (CSP/AC-3), honest-core refusal vocabulary, ternary-engine-q32. The "constraint-governed
   clinical/supply-chain agent" primitive. Name FREE. BUILD SECOND.

3. **memory-lattice** (persistence primitive — CRDT agent memory). Offline-first agent memory
   cells that auto-resolve conflicts across devices, receipted merges. Consumes bare-lattice
   (CRDT join cells), weight-lattice, tensor-region-merge, csfl-sync. The "fleet memory across
   laptop/phone/home-server without a cloud account" primitive. Name FREE. BUILD THIRD.

4. **polyglot-conformance** (determinism primitive — cross-substrate byte-exact). Same cell logic
   identical across Rust/C/WASM/TS, byte-exact state hashes, conformance corpus. Consumes
   determinism-harness, ternary-engine-q32 (M33 semantics), lexer-conformance-corpus pattern,
   P0.3 cross-hw identity. The "cell substrate determinism" primitive. Name TBD. BUILD FOURTH.

## Application crates that compose the primitives (later rounds)

5. **repro-notebook** — receipted research notebook: each step receipted, re-run compares receipt
   root, divergence localized. Consumes receipt-ledger + verdict-log + MAV2 + claim-binder. The
   "verifiable lab notebook" (review 2 #4). Name FREE.
6. **provenance-commit** — git-for-agent-authored-code: every commit carries a receipt chain of
   agent state + constraints + context, replayable decision trace. Consumes receipt-ledger +
   claim-binder. The "forensic reproducibility for agent-built software" (review 1 #4). Name FREE.
7. **ternary-edge** — substrate-native ternary edge analytics: interpretable anomaly scores,
   receipted alerts, runs on constrained hardware. Consumes ternary-engine-q32 + bitplane +
   deadband-link + camel-guard + receipt-ledger. The "industrial IoT / wildlife / disaster"
   toolkit (reviews 1#3, 3#3). Name FREE. Ties to the GPU deep-insight (integer determinism).

## Why these are genuinely novel (the reviews' core argument, validated)

Each requires ALL FOUR properties at once. A cloud vendor can't guarantee local-first; an
open-source local tool lacks the constraint substrate; a constraint system (HardFlow) operates
at model-output not agent-orchestration; an observability tool logs but can't prove. We have
the receipt primitive (weight-journal/MAV2), the constraint primitive (constraint-theory-core/
ternary), the determinism primitive (determinism-harness/P0.3 integer-MMA island), and the CRDT
primitive (bare-lattice) — all published, all version-pinned. The application crates are the
MISSING productization layer the reviews correctly identify.

## Build discipline (unchanged house law)

Each crate: zero third-party deps at leaves (consume OUR crates by version), forbid(unsafe_code),
MSRV 1.70, goldens pinned, fixed seeds, README outsider-voiced, two-number law on any claim,
pre-registered kill, publish=false until root gate. ONE focused stage per builder child
(output-limit lesson). Root diff-review + Flash gate + publish + repo-from-tarball + thoughtful
commit commentary. The trio (receipt-ledger, constraint-gate, memory-lattice) is the coherent
first wave; they compose into every application domain the reviews name.

## Honest scope note

The reviews' full visions (Quilt Studio, personal agent OS, edge Docker images) are PRODUCT-
scale and belong to the broader estate lanes (quilt, plato-portal). THIS line ships the
verifiable PRIMITIVES those products need — narrow, high-value, composable crates. That is the
"build tools, assemble applications" philosophy the reviews themselves endorse. We fill the
gap at the primitive layer first; the product layer composes them later.
