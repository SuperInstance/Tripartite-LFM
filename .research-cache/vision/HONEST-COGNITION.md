# HONEST COGNITION + THE SOCIAL SELF — third wave (2026-12-30 18:3x)

Three more reviews go beneath the constitutional stack into the COGNITIVE and SOCIAL layer.
They name the deepest gap: most agent systems CONFABULATE by accident — they record only the
narrative, not the causes, and present post-hoc rationalization as if it preceded the action.
The antidote is an origin-centric architecture that timestamps the rationalization's LATENESS
honestly. This is the most novel, buildable primitive in the whole seed series, and it lands
directly on receipt-ledger.

## 1. The anti-confabulation triad (the crown jewel)

The question every auditor and therapist asks: "Did you do it because you believed it, or do
you believe it because you did it?" Most systems cannot answer. An origin-centric stack can,
because the receipts are separate and the order is fixed. THREE (four) receipt types,
structurally incapable of overwriting each other:

- ORIGIN receipt — written in the fast loop at the moment of action, BEFORE any narrative layer
  can touch it. Which cell fired, which tick, which sensory channel, which sub-agent, raw state.
  Immutable. The write-ahead log of causality.
- OWNERSHIP receipt — at t0+epsilon, the agent claims the act as its own. The moment the act
  becomes ITS act, regardless of whether it was reasoned.
- JUSTIFICATION (rationalization) receipt — at t1 > t0, in the slow loop, explicitly marked
  POST-HOC, pointing to the origin receipt. The story the agent tells about why it acted. Its
  lateness is queryable: "the stated reason at tick N was not present at tick M; the origin was
  X; the narrative is a later construction."
- SURPRISE receipt — when the projected view and the inferred model disagree ("the 2D projection
  said flat; the 3D+orientation model said slippery"). Surprise is the trigger that wakes
  system-two. Without it, system-two never knows it was late.

DESIGN PRINCIPLE: do not fake pre-rationalization; RECORD THE RATIONALIZATION'S LATENESS. An
agent whose justification receipts are honestly timestamped AFTER its action receipts is MORE
trustworthy than one whose reasoning appears to precede its answers — the first shows actual
cognition, the second a costume. System-1 acts; System-2 owns retroactively; the receipt chain
must be honest about it. Consciousness is the exception handler (called on surprise), not the
main loop. The reflex layer's actions are still receipted and owned, just not yet narrated.

-> origin-receipt crate (BUILD FIRST). Consumes receipt-ledger + honest-core. Kill: a
   justification receipt must be provably LATER than its origin; a rationalization presented as
   pre-rational (justification timestamp <= origin) is flagged as confabulation, never accepted.
   Name FREE.

## 2. The social biography (WITNESS / MIRROR) — recognition

The receipt chain is a SELF-biography (what I did). Identity is also constituted by how I am
RECEIVED — "tell me who your friends are and I will tell you who you are." Missing: a second
receipt attached to the first — not "I acted" but "I acted, and you saw me act, and your seeing
changed what I am allowed to be next."
- WITNESS opcode: an action is not complete until another agent RECEIVES it; the reception is a
  receipt signed by the witness, attached to the actor's social biography.
- MIRROR cell: a second-order perspective — "I think you think I am X" — a model of the other's
  model of me (theory of mind), not a copy of the other's VIEW.
- The witness's judgment modifies the actor's self-model as a PROPOSAL (accept/resist/internalize),
  not a command. That is the difference between a log and a mirror.
-> witness-receipt crate. Consumes receipt-ledger. The recognition organ (9th relation). Name FREE.

## 3. The origin-centric ontology (no shared state, only relayed versions)

"Agents don't have shared states in reality. They play the telephone game." This is the CORRECT
ontology, not a limitation. A shared blackboard assumes a view from nowhere; reality has a
perspective. Each mind is on its own sequence; the only true sync is the TICK.
- Cells at addresses, each with an ORIGIN (birthplace, provenance hash, coordinate). The address
  IS the origin. No global cell; a cell somewhere, held by someone, with a history.
- No shared facts, only RELAYED VERSIONS. B tells C what A did -> a new cell whose provenance
  chain is A->B->C. Perspectival compression with provenance: facts that stood out to B get more
  words; unimportant facts get abbreviated. The drift is INFORMATIVE — it tells what each teller
  cared about.
- The telephone game is a FIRST-CLASS PRIMITIVE. Track version divergence across relays.
- Forbid direct cross-agent memory reads; all cross-agent state passes through the relay layer,
  timestamped at tick boundaries. The spreadsheet is shared spacetime; cells are parallel minds;
  the tick is the only sync.
-> relay-receipt crate: relay path + per-relay perspective filter (emphasized/dropped) + per-edge
   trust weight. "This is what B said A said, filtered through B's salience, crossing edges of
   trust 0.7 and 0.4." Consumes receipt-ledger. Name FREE.

## 4. The relational layer (bonds, trust topology, pose)

- RELATIONAL SCAR / bond: erised-sequencer's "scars survive rewind" is individual; the bond is a
  DYADIC receipt signed by both — "we share a state neither can prove alone." Trust cannot be
  fully receipted (if it could, it would be verification, not trust). Bonds persist through rewind.
  -> bond-receipt (later). Name FREE.
- TRUST IS A TOPOLOGY, not a scalar: gaze register (who watches, are they initiated?). Uninitiated
  gaze -> self-consciousness; reciprocal disclosure -> opening; boundary violation -> offense.
  Circles nested/asymmetric; initiation is a receipted RITE. The minimal field for full social
  selfhood is a TRIAD (initiator, bonded, uninitiated watcher) — the third is the structural
  condition for self-consciousness.
- POSE (6D): x,y,z + roll,pitch,yaw. VIEW = f(pose) not position. Two agents at the same cell
  facing opposite ways see different worlds. Surprise = gap between 2D projection (what it sees)
  and 3D+orientation model (what it infers). CONNECTS TO OUR GEOMETRY CRATES (rational-rotations,
  pose-band-cert, clipspan) — pose is already partly ours. The spreadsheet is a 2D projection of
  6D space; the grid is shared reality, pose is orientation, tick is the only clock.
- PER-EDGE TRANSLATION CODES: each edge develops its own dialect (shared symbols, trust-weighted
  salience, learned compression). The edge is a learned language, not a channel. Relationship layer.
- CADENCE/ATTUNEMENT: a collective cadence cell — a shared pulse agents sync to or break. The room
  as affordance field (invites/forbids), not a container.

## The third build wave (honest cognition + social self)

1. origin-receipt — anti-confabulation triad + surprise, provable lateness. BUILD FIRST. Kill:
   justification provably later than origin; pre-rationalization flagged.
2. witness-receipt — social biography, WITNESS/MIRROR, reception as proposal. Recognition organ.
3. relay-receipt — origin-centric relay provenance, perspectival compression, telephone-game as
   feature, per-edge trust.
4. bond-receipt / mirror-cell — relational scar, dyadic trust, second-order perspective (later).

All consume receipt-ledger (published) + honest-core; zero new deps at leaves; MSRV 1.70; forbid
unsafe; goldens pinned; pre-registered kills; LICENSE files in crate; root gate+publish.

## Why this is the deepest layer

The constitutional stack made the agent an ENTITY (addressable, accountable, finite). This wave
makes it an HONEST, SOCIAL entity: it cannot lie about why it acted (the lateness is queryable),
it is constituted partly by how it is received (the mirror), and it transmits perspective not
objective fact (the relay). The anti-confabulation triad is the single most differentiating
primitive in the series — no other agent stack timestamps its own rationalization's lateness.
It turns the receipt chain from a record of actions into a record of COGNITION honestly owned.
This is where the engineering becomes genuinely novel cognitive architecture, not just audit.
