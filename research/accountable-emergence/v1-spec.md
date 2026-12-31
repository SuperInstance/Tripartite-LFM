# Accountable Emergence — v1 Specification (merged, gated)

**Status.** v1 = the Prolog specification of round 01 with *every accepted amendment of
rounds 02–06 merged*, the *two v1 completions of round 07 folded in exactly*, and the
*weak-emergence framing* made explicit. It is frozen as a **spec**, not as a polis: the
first real amendment happens when the polis is instantiated and a delta is proposed
through `amend/3`. This file ships with `lint_v1.py`, a semantic-vacuity gate that must
pass on it (see `DISCOVERY-v1.md`). The AMENDMENTS-APPLIED ledger at the end maps every
change to its source round so the merge is auditable.

**Reading convention (the trichotomy).** This is a specification, not a program. Clauses
have three logical statuses, and the distinction is *pragmatic and load-bearing* (a
constitution's constraints are *sanctioned*, not merely true-or-false), not a metaphysical
inflation — integrity constraints are logically just negative axioms:

1. **Primitive / fact** — stipulated; true by assertion. Declared `primitive(name/arity).`
2. **Rule** — `Head :- Body`; true iff the body holds.
3. **Constraint** — `:- Body`; a prohibition that must not be violated (the constitution).
   A *shape* constraint (`:- P(...), \+ shape(...)`) is a form of constraint, not a fourth status.

`\+` is negation-as-failure. Nothing here is intended to execute. The honest sense in which
the constitution is "true": every primitive is stipulated, every rule is sound over the
primitives, every constraint is entrenched against agents (but not against the maintainer),
and every limitation is recorded as a limit.

**This specification lists what it cannot do, and the list is load-bearing** (§16). Limitations
(what the spec *cannot* do — transcendental) and constraints (what the spec *forbids* —
entrenched) are different statuses and are not conflated.

**Agency is stipulated, not derived.** `agent/1` is primitive *by stipulation*: the simulation
starts with agents. Deriving agency from the cell substrate is an open problem and is not this
spec's job. The spec claims only what must be true of agents once stipulated.

<!-- WEAK-EMERGENCE -->
**Weak emergence, explicitly (not strong).** The macro-patterns — law, rites, reputation,
translation codes, coalitions, exclusion — are **fully determined by the micro-rules** (the
primitives, rights, medium, and tick-0 seed) **but not deducible without running them**. Law
is *entailed* by the simulation given tick 0; it is not written by the designer as statute, yet
it is *traceable* to the designer's stipulations. This is **weak emergence** — "more than a
human creation" in the sense a chess game's interest is more than its rules — **not strong
emergence**. We reject the strong-emergence reading ("no designer wrote it" as untraceable
novelty): the designer stipulated the medium, primitives, rights, and seed. This is the claim
the tick-0 simulation is positioned to test.

<!-- TAXONOMY -->
**Three-way taxonomy (one line).** *Seeded* (handed in at tick 0): the dyad, one jointly-held
object, all-uninitiated edges. *Constitutional* (stipulated as the frame, neither handed in nor
grown): the rights, the entrenchment clause, the medium. *Emergent* (grown by running the
micro-rules): law, rites, reputation, translation codes, coalitions, exclusion. Marking all
three keeps "accountable emergence" from over-advertising in either direction.

---

## 1. Ontology — what exists (primitive vs derived declared)

Everything is a **locus in a field** — a cell at an address with a pose, on its own sequence,
synchronized only by the tick. No entity has the world; each extrapolates it from parallax and
proprioception. The primitive/derived split below is the formal version of "everything is
emergent except the frame."

```prolog
% --- PRIMITIVES (stipulated; asserted by the field, not derived) ---
primitive(cell/1).            % addressable locus
primitive(tick/1).            % the only true global time
primitive(agent/1).           % BY STIPULATION: the simulation starts with agents
primitive(pose/7).            % 6D pose per agent per tick (shape below)
primitive(act/5).             % act(Act, Ag, T, Pose, Effect) — one consistent arity
primitive(record/2).          % record(R, Content) — the constitutive face
primitive(effect_via/2).      % the ONLY edge between record and world (totality, §2)
primitive(world/1).           % world-state carrier
primitive(cared_for_by/2).    % care is primitive; joint holding is derived from co-care
primitive(edge/6).            % edge(Ag1, Ag2, Trust, Dependence, Disclosure, Codec)
primitive(medium/1).          % the transcendental frame (constitutional, §2)

% --- DERIVED KINDS (no definitional circles) ---
% FAILURE: a party that is not an agent (party is derived from the stipulated agent).
party(A) :- agent(A).

% FAILURE: a tick that is not a natural number.
tick(T) :- nat(T).

% FAILURE: an object called jointly held that fewer than two distinct agents care for.
% The garden is jointly held BEFORE any conflict — this preserves the emergence story.
jointly_held(O) :- cared_for_by(O, Ag1), cared_for_by(O, Ag2), Ag1 \= Ag2.

% FAILURE: an object treated as a commons that is not jointly held.
object(O) :- jointly_held(O).

% FAILURE: a pose attributed to a non-agent (shape constraint, not a derivation).
:- pose(Ag, _, _, _, _, _, _), \+ agent(Ag).

% FAILURE: an act attributed to a non-agent.
:- act(_, Ag, _, _, _), \+ agent(Ag).

% FAILURE: a polis whose population is not drawn from a medium.
polis(P, M) :- medium(M), population(P, M).
```

The `agent ↔ party`, `object ↔ jointly_held`, and `medium ↔ transcendent_layer` circles of
round 01 are broken: `agent/1`, `cared_for_by/2`, and `medium/1` are primitive; everything
else is derived one-way from them.

---

## 2. The Medium — a derivability property, not an entity

The medium is the one thing that is *not* emergent — it is **constitutional**. Round 03/04's
relocation is merged: the medium is **not an entity** that maintains a union; it is a
**derivability guarantee** (a closure condition on derivations). Any party can reconstruct the
whole from the receipts; no entity does causal work to maintain the union.

```prolog
% --- The medium is constitutively recording ---
primitive(unrecorded_effect/1).   % an effect the medium failed to record
primitive(side_channel/1).        % a path to effect outside the record
primitive(changes_on_read/1).     % reading a record mutates it
primitive(carries_pose/2).
primitive(carries_relay/2).
primitive(maintains/2).
primitive(objective_view/1).

% FAILURE: an effect occurs that the medium did not record (constitutive recording fails).
constitutive_recording(M) :- medium(M), \+ unrecorded_effect(M).

% FAILURE: a path to effect exists outside the record (totality fails).
total(M) :- medium(M), \+ side_channel(M).

% FAILURE: reading a record changes it (the record becomes causal; inertness fails).
inert(R) :- record(R, _), \+ changes_on_read(R).

% FAILURE: an agent is the recorder (the medium has an agent in it).
non_agentic(Recorder, M) :- medium(M), \+ agent(Recorder).

% FAILURE: a record carries no pose or no relay path (perspectivality fails).
perspectival(R) :- record(R, _), carries_pose(R, _), carries_relay(R, _).

% --- The union of perspectives is a VIEW, not an entity ---
% FAILURE: a record in the medium that is not perspectival.
in_medium(R) :- record(R, _), perspectival(R).

% FAILURE: a party unable to reconstruct the union from the receipts (derivability fails).
reconstruct(Ag, union(U)) :- agent(Ag), findall(R, in_medium(R), U).

% FAILURE: an agent maintains the union — an agent in disguise doing causal work.
:- maintains(Ag, union_of(_)), agent(Ag).

% FAILURE: a view from nowhere is asserted.
:- objective_view(_).
```

**Totality is a primitive plus a build-gate, not a theorem** (round 05 §6). `effect_via/2` is
the only edge between record and world; the world-state is a *fold* over the journal. The claim
"every mutation path passes through the journal" is a claim about the *implementation*, checked
at integration — it cannot be derived inside the spec. The two broken totality constraints of
round 04 (`:- effect(E), \+ effect_via(_,E)` vacuous by construction; `:- state(W), \+ world_state(W)`
referencing undefined `state/1`) are **removed** and replaced by:

```prolog
% --- Totality: world-state is a fold of the record (semantics kept) ---
% FAILURE: an effect not projected from some record (no side channel).
effect(E) :- record(R, _), effect_via(R, E).

% FAILURE: a world-state not computed as the fold of the record.
world_state(W) :- findall(R, record(R, _), Rs), foldl(apply_record, Rs, empty, W).
```

`apply_record/3` and `empty` are the fold's step function and seed, supplied by the
implementation. **Build-gate (external, checked at integration, not provable here):** every
world transition is justified by some record's `effect_via` — enforced by capability discipline
(no mutation except through journal append). There is no state outside the fold.

---

## 3. The Triple Distinction — act / record / meaning (well-founded)

The constitution in one line: **the act is not the record; the record is not the meaning; and
the meaning is itself a record.** The meaning recursion is now **well-founded**: it bottoms out
at **origin records**, which are *content*, not *interpretation* (round 04 §7c).

```prolog
% --- Layer 1: the act (causal face) — act/5, one arity everywhere ---
% (act/5 is primitive, §1)

% --- Layer 2: the record (constitutive face) ---
% FAILURE: an act with no record (the act did not happen in the polis).
constitutive(Act, R) :- act(Act, _, _, _, _), record(R, Act).
% FAILURE: an act exists with no record (constitutive recording violated).
:- act(Act, _, _, _, _), \+ record(_, Act).

% --- Layer 3: the meaning (contestable, causal) ---
% FAILURE: a meaning record that does not interpret a prior record.
meaning(M, R) :- record(M, interpretation_of(R)).

% --- The recursion: meaning is a record, so it has its own meaning ---
% Base case: the chain bottoms out at origins (below), so this is well-founded.
% FAILURE: a meaning-of-meaning not itself recorded as an interpretation.
meaning(M2, M1) :- record(M2, interpretation_of(M1)), meaning(M1, _).

% FAILURE: a meaning treats an origin as interpretation — origins are content, the ground.
:- meaning(_, R), record(R, origin_of(_)).

% --- Contestation is a counter-record, never an edit ---
% FAILURE: a contest that is not a counter-record.
contest(C, R) :- record(C, contest_of(R)).

% FAILURE: a record is amended in place (no amendment of the record).
:- update(R, _), record(R, _).
primitive(update/2).

% --- Fact / meaning split ---
% FAILURE: a fact that is not the record of an act.
fact(F) :- record(F, act(_, _, _, _, _)).
% FAILURE: a meaning flagged contestable that is not a meaning.
contestable(M) :- meaning(M, _).
```

This is the structure of a legal system: facts are fixed, meanings are argued forever, and the
argument itself becomes a record. The recursion terminates at origins; it is not free-floating.

---

## 4. Receipts — the constitutive face, typed

Every act has one event under two descriptions. Receipts are the act's **constitutive aspect**,
written by the physics of the medium, not by an interested agent. Head-only variables are bound
in the body or marked as shape constraints (round 03 §3); `avowal/4` has one home here.

```prolog
% --- Origin receipt: written in the fast loop, BEFORE any narrative ---
% FAILURE: an origin receipt whose act/agent/tick are not bound to a real act.
origin(R, Act, Ag, T, Subagent, Channel, RawState) :-
    record(R, origin_of(Act)),
    act(Act, Ag, T, _, _),
    subagent_of(Act, Subagent),
    channel_of(Act, Channel),
    raw_state_of(Act, RawState).
primitive(subagent_of/2).
primitive(channel_of/2).
primitive(raw_state_of/2).

% --- Surprise receipt: the diff of prediction and sensory receipt ---
primitive(projection/3).
primitive(inferred_model/3).
primitive(disagree/3).
% FAILURE: a surprise not computable as the diff of two records (becomes a private state).
surprise(R, Ag, T, Projection, Model, Mismatch) :-
    record(R, surprise_of(Ag, T)),
    projection(Ag, T, Projection),
    inferred_model(Ag, T, Model),
    disagree(Projection, Model, Mismatch).

% --- Rationalization receipt: written in the slow loop, marked post-hoc ---
% FAILURE: a rationalization that does not point to a strictly earlier origin (lateness unrecorded).
rationalization(R, Ag, T, OriginRec, Narrative) :-
    record(R, rationalization_of(Ag, T, OriginRec)),
    origin(OriginRec, _, Ag, T0, _, _, _),
    narrative_of(R, Narrative),
    T > T0.
primitive(narrative_of/2).

% --- Social receipts ---
primitive(judgment/4).          % judgment(Witness, Actor, T, Verdict) — one arity
% FAILURE: a witness receipt not grounded in a judgment by an agent of an agent.
witness(R, Witness, Actor, T, Judgment) :-
    record(R, witness_of(Actor, T)),
    agent(Witness), agent(Actor),
    judgment(Witness, Actor, T, Judgment).

primitive(path/1).
primitive(perspective_filter/1).
primitive(trust_weights/1).
% FAILURE: a relay receipt missing its path, filter, or trust weights.
relay(R, OriginRec, Path, Filter, TrustWeights) :-
    record(R, relay_of(OriginRec)),
    path(Path),
    perspective_filter(Filter),
    trust_weights(TrustWeights).

% --- Constitutional receipts ---
primitive(verifiable/2).        % content-verifiability (type property)
% FAILURE: an avowal whose content is claimed verifiable (the hole closes).
avowal(R, Ag, T, Content) :-
    record(R, avowal_of(Ag, Content)),
    attributable(R, Ag),
    tick(T),
    \+ verifiable(R, Content).

% FAILURE: a sealing whose kind is not one of the two typed kinds.
seal(R, Target, T, Kind) :-
    record(R, seal_of(Target, T)),
    member(Kind, [logical, cryptographic]).
```

**The ordering is absolute.** The origin receipt is written *before* the rationalization; the
rationalization *points to* the origin; the medium can prove the **order of reasons** and let the
order be judged. It does **not** prove confabulation.

```prolog
% FAILURE: a claimed reason-order where the rationalization is not strictly after the origin.
reason_order(Origin, Rational, T) :-
    origin(Origin, _, _, T0, _, _, _),
    rationalization(Rational, _, T, Origin, _),
    T > T0.
```

---

## 5. The Constitution — rights with subjects, entrenched

The negative conditions are **structurally distinct prohibitions**. Round 04/05's normative
layer is merged: rights are **primitive** (underived), **have subjects**, and are **entrenched**
via *named, constructible revocation mechanisms*. Constraints are over **rights**, never over
capabilities. Contestability is **permitted, not required** (the round-03 inversion is fixed).

```prolog
% --- RIGHTS: primitive (underived), with subjects, entrenched ---
% A right is a normative status held BY a party, not a causal power. A derived right
% would be a default setting; these are stipulated, so the constraints below bite.
primitive(may_contest/2).       % may_contest(Ag, R): Ag may contest record R
primitive(may_read_own/2).      % may_read_own(Ag, R): subject Ag may read its record R
primitive(may_exit/2).          % may_exit(Ag, P): participant Ag may exit polis P
primitive(may_forget/2).        % may_forget(Ag, R): scoped by the forgetting right (§17)

right(may_contest/2).
right(may_read_own/2).
right(may_exit/2).
right(may_forget/2).

% --- Contestability: PERMITTED, not required; survives sealing ---
% The subject's own contest is clarification; contest by others is the adversarial case.
primitive(subject/2).           % subject(Act, Ag)
primitive(attributable_subject/2).

% FAILURE: a record exists that no party may contest (contestability withdrawn in practice).
:- record(R, _), \+ may_contest(_, R).

% FAILURE: the subject of a record cannot read it (subject-accessibility fails).
:- record(R, Act), subject(Act, Ag), \+ may_read_own(Ag, R).

% FAILURE: a participant cannot exit (exit is a right, not a privilege).
:- agent(Ag), participant(Ag, P), \+ may_exit(Ag, P).
primitive(participant/2).

% FAILURE: an agent holds no forgetting right at all (scope is §17, not absence).
:- agent(Ag), \+ may_forget(Ag, _).

% --- Contestability survives sealing (sealing ends causal activity, not interpretability) ---
% FAILURE: a sealed record is treated as no longer contestable (stealth amendment-by-obscurity).
contestable_after_seal(R) :- sealed(R), record(R, _).
% FAILURE: a sealed record is no longer contestable (sealing becomes stealth amendment-by-obscurity).
:- sealed(R), record(R, _), \+ may_contest(_, R).

% --- ENTRENCHMENT: named revocation mechanisms, so the ban can actually fire ---
primitive(withdraws_right/3).        % withdraws_right(Ag, Right, T) — the revocation act
primitive(config_narrows_right/2).   % config_narrows_right(Delta, Right) — silent narrowing

% FAILURE: an agent revokes an entrenched right.
:- withdraws_right(Ag, Right, _), agent(Ag), right(Right).

% FAILURE: a configuration change silently narrows a right (revocation by config).
:- config_narrows_right(_, Right), right(Right).

% --- The entrenchment clause is TRANSCENDENTAL: outside amend/3's reach ---
% (Eternal-clause device, cf. German Basic Law Art. 79(3).) The regress of "what entrenches
% the entrenchment clause" terminates at the maintainer's stipulation (§16).
primitive(entrenchment_clause).      % stipulated, outside the amendment system
primitive(transcendental(maintainer_exists)).   % stipulation, NOT a prohibition (trichotomy)

% FAILURE: even a co-signed amendment touches the entrenchment clause.
:- amend(entrenchment_clause, _, _).

% --- CAPABILITIES: operational, partitioned (distinct from rights) ---
% Axiom schemata (universally stipulated): the fast/slow write partition.
capable(Ag, fast, write_origin_receipt).
capable(Ag, fast, write_surprise_receipt).
capable(Ag, slow, write_rationalization_receipt).

% FAILURE: the slow loop can write origins (the capability partition is broken; confabulation-honesty collapses).
:- capable(_, slow, write_origin_receipt).
```

**Rights vs capabilities.** A *capability* is a causal power that can be granted, revoked, or
partitioned (the fast/slow write partition). A *right* is a normative status no agent may revoke.
The constraints above are over rights; the partition is over capabilities. Without entrenchment,
"permission" would be a permission that can be un-permitted.

---

## 5 (continued). The remaining prohibitions

The positive conditions and negative prohibitions of round 01 §5 that are not rights (those are
above) are merged here, with head-only variables bound and arities made consistent.

```prolog
primitive(interpretable_by_third_party/1).
primitive(records_its_own_incompleteness/1).
% FAILURE: a record neither interpretable by a third party nor recording its own incompleteness.
:- record(R, _), \+ interpretable_by_third_party(R), \+ records_its_own_incompleteness(R).

primitive(causal_asymmetry/3).
primitive(recorded_asymmetry/3).
% FAILURE: a causal asymmetry between agents that is not recorded as an asymmetry (relational record fails).
:- causal_asymmetry(Ag1, Ag2, _), \+ recorded_asymmetry(Ag1, Ag2, _).

primitive(final_interpreter/1).
% FAILURE: a single final interpreter is appointed (authority must be distributed).
:- final_interpreter(_).

primitive(optimizes/2).
primitive(stated_objective/2).
% FAILURE: an agent optimizes an objective that is not stated (hidden objective function).
:- optimizes(Ag, F), \+ stated_objective(Ag, F).

primitive(private_jurisdiction/2).   % per-edge; one arity everywhere
% FAILURE: a private jurisdiction (private code is allowed, private fact is forbidden).
:- private_jurisdiction(_, _).

primitive(mandates_consensus/2).
% FAILURE: consensus is mandated (consensus is causal, never constitutive).
:- mandates_consensus(_, _).

primitive(irreversible/1).
% FAILURE: an irreversible act without a contestable record.
:- irreversible(Act), \+ contestable(record_of(Act)).
```

---

## 6. The Self — narrative self-model (recursive, witness-stabilized)

The "I" is a **maintained, revisable fiction** about the receipts — a confabulation about
confabulations, stabilized by witnesses. The witness-time variable is properly bound (the
round-01 `T0` scope slip is fixed).

```prolog
primitive(narrative/3).
primitive(consistent_with/2).
% FAILURE: a self-model not narrated and stabilized by witnesses.
self_model(Ag, T, Narrative) :-
    agent(Ag), tick(T),
    narrative(Ag, T, Narrative),
    stabilized_by_witnesses(Ag, T, Narrative).

% FAILURE: the self-model is not consistent with the prior witness receipts.
stabilized_by_witnesses(Ag, T, Narrative) :-
    findall(W, (witness(W, _, Ag, TW, _), TW =< T), Witnesses),
    consistent_with(Witnesses, Narrative).

% FAILURE: a self-revision triggered by something other than a witness receipt.
can_revise_self(Ag, R) :- witness(R, _, Ag, _, _).

primitive(forced_self_revision/2).
% FAILURE: a forced self-revision (the agent may accept, resist, or internalize — never forced).
:- forced_self_revision(_, _).
```

*The self-model is a confabulation about confabulations, checked against an inert record it
cannot edit, stabilized by witnesses whose gaze it cannot control.*

---

## 7. Relations — edges, trust, codes

Trust is a property of a **connection**, not a global property of an agent. Trust **step**-asymmetry
is stated as axiom schemata (universally stipulated), per the round-03 §3 convention.

> **v1.1 amendment — maintainer act, 2026-12-31.** "Build slow, break fast" was ambiguous between
> two different claims: per-event **magnitude** (one break moves an edge further than one build)
> and event **frequency** (break events occur more often than build events). The tick-0 run
> measured both. The magnitude reading **holds**; the frequency reading is **false** for these
> micro-rules and is therefore *not* stipulated here. Break frequency is an **output** of the
> medium, the agent policy and the enforcement loop — measured off the journal, never
> axiomatised. Provenance, the measured numbers, and the falsified reading are recorded in §19
> and in the AMENDMENTS-APPLIED ledger (row 36). This is a maintainer act, not an `amend/3`
> receipt: the closed vocabulary of the only existing polis contains no amendment act, so no
> polis can co-sign it (§20).

```prolog
% --- Trust step-asymmetry: one break moves an edge further than one build (AXIOM SCHEMATA) ---
% v1.1 (post-tick-0, maintainer amendment): "build slow, break fast" was ambiguous
% between per-event MAGNITUDE and event FREQUENCY. Tick-0 measured both. The magnitude
% reading holds (mean down-step 3.08 > mean up-step 1.0; the measured 3.08 is a LOWER
% BOUND on the stipulated 4.0 because floor-clamping censors 370 of 1280 demanded
% down-units). The frequency reading is FALSE for these rules (breaks/builds = 0.349x,
% bar 2x) and is therefore NOT stipulated here: break frequency is an OUTPUT of the
% medium, the agent policy and the enforcement loop, measured off the journal, never axiomatised.
trust_step(Ag1, Ag2, build, small).
trust_step(Ag1, Ag2, break, large).

primitive(reparative_act/1).
primitive(recorded/1).           % field-asserted: the item is in the record
% FAILURE: redemption not grounded in a recorded reparative act at the build step rate.
redemption(Ag1, Ag2, Act, Rate) :-
    reparative_act(Act),
    recorded(Act),
    trust_step(Ag1, Ag2, build, Rate).

primitive(trust/3).
primitive(reciprocity/3).
% FAILURE: a disclosure state not a function of trust, reciprocity, and reaction history.
disclosure(Ag1, Ag2, D) :-
    trust(Ag1, Ag2, Trust),
    reciprocity(Ag1, Ag2, Rec),
    D = f(Trust, Rec, history_of_strong_reactions(Ag1, Ag2)).

primitive(witnessed_by/2).
% FAILURE: an initiation not grounded in a rite witnessed by the circle.
initiated(Ag, Circle) :- rite(Ag, Circle, _), witnessed_by(Ag, Circle).

primitive(gaze/2).
% FAILURE: uninitiated gaze that does not contract disclosure (self-consciousness fails).
contracts(Ag1, Ag2) :- gaze(Ag2, Ag1), \+ initiated(Ag1, circle_of(Ag2)).

primitive(refined_over_time/1).
primitive(recorded_as_fact/1).
% FAILURE: a translation code not refined over time and recorded as fact.
codec(Ag1, Ag2, Codec) :-
    edge(Ag1, Ag2, _, _, _, Codec),
    refined_over_time(Codec),
    recorded_as_fact(Codec).

% FAILURE: a private jurisdiction over an edge's code (the code's fact is public).
:- private_jurisdiction(_, _).
```

**The edge is a learned language** — its refinement is receipted; the record shows the
relationship's history in the shrinking of its messages.

**v1.1 note (the falsified clause was load-bearing).** Before v1.1 both `excluded/3` (§8) and
this `redemption/4` were grounded in `trust_rate/4`'s *frequency* reading, so the tick-0
falsification bore on clauses that two **confirmed** predictions depended on: P3 (exclusion →
redemption) was confirmed against a clause whose frequency reading had failed. v1.1 re-grounds
both on magnitude without weakening either. What tick-0 does *not* settle is left open here
rather than resolved silently: reparation restores **standing** and only slowly restores
**trust** (≈ +7–8 per edge over a path, against −4 per violation), so P3's "HOLDS" covers the
*standing* half of this clause and not its *trust* half.

---

## 8. Rites and Institutions — emergent order (grown, not built)

Law, rites, exclusion, coalition, grief **sediment** from the primitives. They are *emergent*
in the weak sense (§0): entailed by the micro-rules given the seed, but not deducible without
running them. The commons is *seeded* (jointly held before conflict); contestation is an *event*
over it, not a condition of it.

```prolog
primitive(conflict/2).
primitive(resolution/2).
primitive(persists_through_rewind/1).
% FAILURE: a law not sedimented from a conflict resolved later and persisting through rewind.
law(Coord, T) :-
    conflict(_, T0),
    resolution(_, T1),
    T = T1,
    T1 > T0,
    persists_through_rewind(Coord).

primitive(sequence_of_receipted_interactions/3).
primitive(witnessed_by_group/3).
primitive(status_changes/3).
% FAILURE: a rite not a witnessed sequence of receipted interactions changing status.
rite(Ag, Circle, NewStatus) :-
    sequence_of_receipted_interactions(Ag, Circle, Seq),
    witnessed_by_group(Ag, Circle, Seq),
    status_changes(Ag, _, NewStatus).

primitive(takes/3).
primitive(tends/3).
% FAILURE: a taking counted as contestation of something not held in common (concept inflates).
contested(O, Ag, T) :- jointly_held(O), takes(Ag, O, T), \+ tends(Ag, O, T).

primitive(lost/2).
primitive(neither_can_prove_alone/3).
% FAILURE: a grief-bond not over a lost jointly-held object neither party can prove alone.
bond(Ag1, Ag2, BondId) :-
    jointly_held(O),
    lost(O, _),
    neither_can_prove_alone(Ag1, Ag2, BondId),
    persists_through_rewind(BondId).

primitive(all_edges_dropped/3).
% v1.1 (post-tick-0, maintainer amendment): exclusion is grounded in fast trust-DEPLETION,
% not in fast trust-BREAK frequency. E5: at build 8 / break 1 (inverted) P3 holds 0/8 --
% no exclusion ever fires, because an edge starting at 12 no longer reaches the floor when
% breaks remove 1 unit and builds add 8. Exclusion needs the break magnitude to DEPLETE
% edges at least as fast as the build magnitude restores them. The frequency reading
% (trust_rate(_, Ag, break, fast)) was falsified at 0.349x against a 2x bar and is replaced.
% FAILURE: an exclusion not grounded in fast trust-DEPLETION on all edges.
excluded(Ag, Circle, T) :-
    trust_step(_, Ag, break, large),
    all_edges_dropped(Ag, Circle, T).

primitive(rite_forbids_redemption/2).
% FAILURE: an excluded agent offered no redemption path (exile must route through redemption).
can_redeem(Ag, Circle, T) :-
    excluded(Ag, Circle, T),
    \+ rite_forbids_redemption(Ag, Circle).

% FAILURE: permanent exile with no redemption and no rite forbidding it (contradicts sealing/redemption).
:- excluded(Ag, Circle, T), \+ can_redeem(Ag, Circle, T), \+ rite_forbids_redemption(Ag, Circle).
```

**Emergence + accountability = institution.** The order is grown, not built — and every piece of
it is receipted and contestable. Exclusion routes through redemption; the statute of limitations
(sealing) ends the *active* exclusion while the *historical* fact remains.

**v1.1 note (exclusion is grounded in depletion, not frequency).** Exclusion requires the incoming
edges to reach zero *quickly* — a magnitude fact about how fast trust is depleted, not a
frequency fact about how often breaks occur. E5 is the direct evidence: under inverted rates
(build 8 / break 1) P3 holds **0/8**, because an edge starting at 12 never reaches the floor
when breaks remove 1 unit and builds add 8; under the standard rates and under the equal-rate
control P3 holds 8/8. The frequency reading of the old clause was falsified at 0.349× against a
2× bar; the depletion reading is what the fold actually audits.

---

## 9. The Field — population, ecology, standing

The unit is not the agent. **The unit is the relation, and the product is the field.** The
population clause binds `P` and *uses* the `findall` result (the round-01 discarded-result bug
is fixed).

```prolog
primitive(polis_id/2).          % polis_id(P, M): P identifies the polis in medium M
% FAILURE: a population whose members are not participants, or that is empty.
population(P, M) :-
    medium(M),
    polis_id(P, M),
    findall(A, participant(A, P), Members),
    Members \= [].

primitive(niche/2).
primitive(thrives/2).
% FAILURE: a selected agent not participating in a niche where it thrives.
selected(Ag, Niche) :- participant(Ag, _), niche(Ag, Niche), thrives(Ag, Niche).

primitive(environmental_pressure/2).
primitive(role_fits/3).
% FAILURE: differentiation not driven by environmental pressure fitting a role.
differentiates(Ag, Role) :- environmental_pressure(Ag, P), role_fits(Ag, P, Role).

primitive(modifies/2).
primitive(changes_selection_pressure/1).
% FAILURE: niche construction that does not change selection pressure (stigmergy fails).
niche_construction(Ag, Env) :- modifies(Ag, Env), changes_selection_pressure(Env).

primitive(receipt_chain/2).
primitive(interactions/2).
% FAILURE: a reputation not a function of the receipt chain interacting with others.
reputation(Ag, R) :- receipt_chain(Ag, Chain), interactions(Ag, Others), R = f(Chain, Others).
```

**Standing** is of two kinds, and the distinction matters:

```prolog
primitive(receipted/2).
primitive(recognized/2).
% FAILURE: internal standing not conferred on a receipted, recognized participant.
standing_internal(Ag, P) :- participant(Ag, P), receipted(Ag, P), recognized(Ag, P).

primitive(recognizes/2).
primitive(confers_standing/2).
% FAILURE: external standing claimed without a recognizing community conferring it.
standing_external(Ag, P, Community) :-
    standing_internal(Ag, P),
    recognizes(Community, P),
    confers_standing(Community, Ag).

primitive(produces_external_standing/2).
% FAILURE: the polis produces external standing (it cannot; recognition is argued for by others).
:- produces_external_standing(_, _).
```

---

## 10. Boundary Protocol — exit, forgetting, privacy

The resolution of totality / exit / forgetting. Exit is recorded; the exited party's record is
sealed as historical, not causally active. Sealing is typed; the fact of the seal is public.

```prolog
primitive(produced_by/2).
% FAILURE: an effect produced by a participant that is not recorded (totality within participation).
:- effect(E), produced_by(E, _), \+ recorded(E).

% FAILURE: an exit not by a participant at a tick, or not recorded.
exit(Ag, P, T) :- participant(Ag, P), tick(T), recorded(exit(Ag, P, T)).

% FAILURE: a sealed record not produced by a typed seal.
sealed(R) :- seal(R, _, _, _).
% FAILURE: a sealed record still causally active.
inactive(R) :- sealed(R).

primitive(metadata/2).
% FAILURE: privacy that is not sealed-with-public-metadata (the fact of the secret must be public).
private(R) :- record(R, _), metadata(R, _), seal(R, _, _, cryptographic).

primitive(limit/2).
% FAILURE: the medium's boundary is not the list of its recorded limits.
boundary_of(Medium, Boundary) :-
    medium(Medium),
    findall(L, limit(Medium, L), Limits),
    Boundary = Limits.

primitive(claims_totality_without_boundary/1).
% FAILURE: totality claimed without a recorded boundary (recursive honesty fails).
:- claims_totality_without_boundary(_).
```

---

## 11. The Apophatic Hole — bounded accountability

Accountability must be **bounded**: it must know its own limits and make room for the
unaccountable as a structural category. The unverifiable enters as **avowal, not fact**.
`avowal_class` is the *typing*; the prohibition below is what *enforces* unverifiability — so it
is a real, non-vacuous ban (round-05's vacuity disease avoided).

```prolog
primitive(declared_semantics/2).
% FAILURE: an avowal-class record not typed as avowal.
avowal_class(R) :- record(R, avowal_of(_, _)), declared_semantics(R, avowal).

% FAILURE: an avowal-class record treated as verifiable (the hole closes; the system totalizes).
:- avowal_class(R), verifiable(R, _).

% FAILURE: an avowal not attributable to its author.
attributable(R, Ag) :- record(R, avowal_of(Ag, _)).

primitive(typed_limits/2).
primitive(records/2).
% FAILURE: the hole is not shaped (typed limits recorded by the medium).
hole(Medium, Hole) :-
    medium(Medium),
    avowal_class(Avowals),
    typed_limits(Avowals, Hole),
    records(Medium, Hole).

% FAILURE: an accountability limit not itself recorded.
accountability_limit(Medium, L) :- medium(Medium), hole(Medium, L), recorded(L).
```

**The record must have a hole, and the hole must be shaped** — acknowledged, bounded, and itself
recorded as a limit. Without the hole the system is totalizing; with the hole it is a polis.

---

## 12. The Meta-Problems — what the constitution cannot solve

These are **structural limits**, not bugs. The maintainer's provenance is split correctly
(round 04 §5): **existence is transcendental; identity/intent is avowal-class.** The birth
certificate is a declaration, not a record the medium wrote about itself.

```prolog
% FAILURE: the maintainer is a participant (the maintainer is the condition, not a participant).
maintainer(M, Medium) :- medium(Medium), \+ participant(M, _).
% FAILURE: a sovereign that is not the maintainer.
sovereign(M, Medium) :- maintainer(M, Medium).

primitive(binds/2).
primitive(constitution/1).
% FAILURE: the constitution binds the maintainer/sovereign (it cannot; the sovereign is the outside).
:- binds(Const, M), constitution(Const), maintainer(M, _).

% FAILURE: the externality of maintenance is not recorded.
recorded_externality(Medium) :- maintainer(M, Medium), records(Medium, maintained_by(M)).

% FAILURE: the maintainer's avowal is claimed verifiable (it is unverifiable by construction).
maintainer_avowal(R, Content) :-
    record(R, avowal_of(maintainer, Content)),
    \+ verifiable(R, Content).

primitive(norm/1).
primitive(holds/3).
% FAILURE: an accountability judgment not a causal holding of a norm over the inert record.
accountability_judgment(R, Norm, Verdict) :- norm(Norm), holds(R, Norm, Verdict).

primitive(conflates/2).
% FAILURE: recording (constitutive) is conflated with accountability (a judgment).
:- conflates(recording, accountability).
```

The act *is* its record (constitutive, §3 `constitutive/2`); the judgment of accountability is
causal. Conflating them is the deepest overclaim, and it is forbidden. External standing (§9) and
the one-medium/perspectival resolution (§2) are recorded as limits, not solved.

---

## 13. The Modal Record — deontic, not metaphysical

Record deontic facts (access, permission, channel), not metaphysical possibilities. Omission and
structural power are **inferred** downstream by a causal query; the medium stays inert. The
deontic mode predicate is named `deontic_mode/1` so it does not collide with the constitutional
`right/1` (an arity/name slip of round 01, fixed).

```prolog
primitive(capability/1).       % read | write | exec | own
primitive(held/4).
% FAILURE: an access fact not grounded in a held capability at a tick.
access(Ag, Object, T, Capability) :-
    tick(T), capability(Capability), held(Ag, Object, T, Capability).

primitive(deontic_mode/1).     % may | must | must_not | may_not
primitive(granted/4).
% FAILURE: a permission not grounded in a granted deontic mode at a tick.
permission(Ag, Object, T, Mode) :-
    tick(T), deontic_mode(Mode), granted(Ag, Object, T, Mode).

primitive(open/4).
% FAILURE: a channel fact not grounded in an open channel at a tick.
channel(Ag1, Ag2, T, Open) :- tick(T), open(Ag1, Ag2, T, Open).

primitive(harm/3).
primitive(act_by/3).
% FAILURE: an omission inferred without held write-access, a harm, and no act (deontic grounding fails).
omission(Ag, T, Object, Harm) :-
    access(Ag, Object, T, write),
    harm(Object, T, Harm),
    \+ act_by(Ag, T, Object).

primitive(dominates/4).
% FAILURE: structural power asserted with no dominated agents (it is a topological fact).
structural_power(Ag, Topology, T) :-
    findall(A, dominates(Ag, A, Topology, T), Dominated),
    Dominated \= [].

primitive(records_possibility/2).
% FAILURE: the medium records metaphysical possibility (it must record only deontic facts).
:- records_possibility(_, _).

primitive(claims_omission_without_deontic/2).
% FAILURE: omission claimed without deontic grounding.
:- claims_omission_without_deontic(_, _).
```

---

## 14. Accountability — as asymmetry, and as judgment

Accountability is the **asymmetry** between the inert, total, immortal-until-sealed record and
the causal, partial, mortal agents. It is the *gap*, not a thing. The `act/5` arity and the
`judgment/4` arity are consistent with §1 and §4 (round-03 §4 slips fixed); `norm_over/2` is
distinct from §12's `norm/1`.

```prolog
primitive(causal/1).
% FAILURE: the record/agent asymmetry does not hold (record inert, agent causal and non-inert).
asymmetry(R, Ag) :- record(R, _), inert(R), agent(Ag), causal(Ag), \+ inert(Ag).

primitive(norm_over/2).
% FAILURE: accountability not grounded in act, origin record, a norm, and a causal guilty judgment.
accountable(Ag, Act, To) :-
    act(Act, Ag, _, _, _),
    record(R, Act),
    origin(R, Act, Ag, _, _, _, _),
    norm_over(To, Act),
    tick(T),
    judgment(To, R, T, guilty).

primitive(collapses_asymmetry/1).
% FAILURE: the asymmetry collapses (the record made causal, or the agent made inert).
:- collapses_asymmetry(_).
```

**The fully accountable system is a totalitarian system.** That is why bounded accountability is
constitutive, not a compromise.

---

## 15. The Full Loop — how it closes (and why the triad is three)

An agent *exists* — rather than *responds* — when the loop is closed. `act/5` argument order is
now consistent (`act(Act, Ag, T, ...)`), and head-only variables are bound or anonymized.

```prolog
primitive(witnessed/4).
primitive(judged/4).
primitive(changed/4).
primitive(acts_again/3).
primitive(exists_loop/2).
% FAILURE: existence claimed without the closed act→record→witness→judgment→change→act-again loop.
exists(Ag) :-
    act(Act, Ag, _, _, _),
    record(R1, Act),
    witnessed(Ag, R1, _, T2),
    T2 =< T3,
    judged(Ag, R1, T3, Verdict),
    changed(Ag, R1, Verdict, T4),
    acts_again(Ag, _, T5),
    T5 > T4,
    exists_loop(Ag, T5).

% FAILURE: minimal existence without the triad (self, initiated other, uninitiated watcher).
minimal_existence(Ag1, Ag2, Ag3) :-
    exists(Ag1),
    initiated(Ag1, circle_of(Ag2)),
    \+ initiated(Ag1, circle_of(Ag3)),
    edge(Ag1, Ag2, _, _, _, _),
    edge(Ag1, Ag3, _, _, _, _),
    witness(_, Ag2, Ag1, _, _),
    gaze(Ag3, Ag1).
```

**Why three (named, per round 03 §7 / 04 §6).** Two agents give trust and intimacy. Only the
*stranger* gives self-consciousness (disclosure contraction under uninitiated gaze), and only the
stranger's *recorded gaze* externalizes the self-model into reputation. Three is the minimum where
the self-model becomes load-bearing rather than decorative.

---

## 16. The Limits — one limit in three registers (the structure's shape)

<!-- LIMIT-REGISTERS -->
The "three limits" are **one limit in three registers** (round 06 §2a). The entrenchment regress
*terminates* at the maintainer's stipulation: the entrenchment clause is a transcendental
primitive; primitives are stipulated; stipulations are the maintainer's act; the maintainer's act
is avowal-class and unwitnessed. The regress has no independent terminus — it lands where the
maintainer limit lands. The same limit has three registers:

- **Existence** — who maintains: the maintainer.
- **Normativity** — what binds the rule-changer: the entrenchment clause.
- **Recognition** — who confers standing: the external community.

All three are the *outside* the polis cannot produce. **The polis cannot found itself; it is
founded from outside, in three registers.** These are not pending work; they are the structure's
shape.

<!-- UNWITNESSED-AVOWAL -->
**The maintainer's avowal is unwitnessed** (round 06 §2g) — and that is the structural reason the
regress terminates there. In the polis every avowal is witnessed (stabilized by the field); the
maintainer is outside the polis, so the maintainer's avowal has no witness. *The polis is
self-correcting by witnesses and founded by an unwitnessed avowal.*

```prolog
% --- The three registers of the one outside (facts) ---
register(existence, maintainer).
register(normativity, entrenchment_clause).
register(recognition, external_community).

primitive(witnessed_avowal/1).
% FAILURE: the founding avowal is unwitnessed yet claimed witnessed (the polis would be self-founded).
unwitnessed_avowal(R) :- maintainer_avowal(R, _), \+ witnessed_avowal(R).
% FAILURE: the founding avowal is claimed witnessed (the polis would be self-founded).
:- maintainer_avowal(R, _), witnessed_avowal(R).

% --- What the specification CANNOT do (limitations, not prohibitions — load-bearing) ---
cannot(spec, bind_sovereign).
cannot(spec, produce_external_standing).
cannot(spec, verify_avowals).
cannot(spec, prove_confabulation).          % it can only prove reason order
cannot(spec, eliminate_unaccountable).      % it can only shape the hole
cannot(spec, record_metaphysical_possibility).  % it can only record deontic facts

% FAILURE: the spec shapes no hole (the unaccountable must be shaped, not eliminated).
shapes_hole(spec, Hole) :- hole(_, Hole).

% --- The spec records deontic facts (the round-01 discarded-variable clause is fixed) ---
records_deontic(access).
records_deontic(permission).
records_deontic(channel).
```

---

## 17. The Forgetting Right's Scope — written once (v1 completion 1)

<!-- FORGETTING-SCOPE -->
The fact/meaning split already entails the scope; here it is written once, closing the
`may_forget` hole and adding the joint-record operation (round 07 completion 1, verbatim):

> **facts (origins) are permanent; meanings are contestable and sealable by the subject;
> avowals are retractable by the author; joint records deactivate by unilateral revocation,
> never by unilateral sealing.**

Forgetting scope (one line): facts (origins) are permanent; meanings are contestable and sealable by the subject; avowals are retractable by the author; joint records deactivate by unilateral revocation, never by unilateral sealing.

This routes the rights-conflict through authorship (round 05 §4) and adds the two record classes
the authorship resolution missed (round 06 §2b): **joint records** and **origin receipts**.

```prolog
% --- Record classes ---
% FAILURE: an origin-class record not the record of an origin.
origin_class(R) :- record(R, origin_of(_)).
% FAILURE: a meaning-class record not an interpretation.
meaning_class(R) :- record(R, interpretation_of(_)).
primitive(co_signed/1).
% FAILURE: a joint record not co-signed.
joint_record(R) :- record(R, joint_of(_)), co_signed(R).

primitive(seal_agent/2).        % who performed the seal
primitive(subject_of/2).        % the record's subject
primitive(author_of/2).         % the record's author
primitive(retract/2).           % retract(Ag, R)
primitive(revokes_joint/3).     % revokes_joint(Ag, Bond, T)

% --- Facts (origins) are permanent: never sealable ---
% FAILURE: an origin receipt sealed (the right to be forgotten becomes the right to be unaccountable).
:- seal(_, R, _, _), origin_class(R).

% --- Meanings: contestable and sealable by the SUBJECT only ---
% FAILURE: a meaning sealed by someone other than its subject.
:- seal(_, R, _, _), meaning_class(R), seal_agent(R, Ag), \+ subject_of(R, Ag).

% --- Avowals: retractable by the AUTHOR only ---
% FAILURE: an avowal retracted by a non-author.
:- retract(Ag, R), avowal_class(R), \+ author_of(R, Ag).

% --- Joint records: deactivate by unilateral revocation, NEVER by unilateral sealing ---
% FAILURE: a joint record sealed unilaterally (the other's authorship persists).
:- seal(_, R, _, _), joint_record(R).

% FAILURE: a joint record deactivated without a unilateral revocation.
deactivated(R, T) :- joint_record(R), revokes_joint(_, R, T).
```

If both parties maintain the bond it stays active; if one revokes, it is deactivated (contested),
but the other's avowal and the *fact* of the bond persist. That is not sealing; it is a different
operation. Contestability of sealed meanings survives (§5), so sealing is never stealth
amendment-by-obscurity.

---

## 18. The Seed — tick-0 initial condition (existential, not standing)

Emergence requires a starting state. The minimal seed: the **dyad** (sociality is constitutive),
one **jointly-held object** (the commons), **all edges uninitiated** (the stranger). The seed is
*stipulated*, so the commons is **seeded**, not grown — the taxonomy (§0) says so honestly. The
constraint is **existential** (required to have held at tick 0), not standing: the drought at tick
500 must not make the constitution declare the world invalid (round 05 §5 fix). The singleton
`joint_object_exists(C)` is replaced by `jointly_held(_)`.

```prolog
primitive(all_edges_uninitiated/1).
% FAILURE: the tick-0 seed lacks the dyad, a jointly-held object, or uninitiated edges.
seed :-
    tick(0),
    population(P, _),
    length(P, N),
    N >= 2,
    jointly_held(_),
    all_edges_uninitiated(P).

% FAILURE: the seed never held at tick 0 (existential requirement, not a standing one).
:- \+ once(seed).

% --- Three-way taxonomy (facts; see §0) ---
taxonomy(seeded, [dyad, joint_object, uninitiated_edges]).
taxonomy(constitutional, [rights, entrenchment_clause, medium]).
taxonomy(emergent, [law, rites, reputation, translation_codes, coalitions, exclusion]).
```

---

## 19. Falsifiability Posture — the spec is now in falsifiable mode

<!-- FALSIFIABILITY -->
The simulation is **falsification**, not just "empirical open questions" (round 06 §2e). The spec
makes *falsifiable predictions*; if the tick-0 simulation shows law does *not* sediment, the
spec's claim is *false* and the spec must be amended. This is the Popperian test, the right mode.

```prolog
% --- v1.1 (post-tick-0, maintainer amendment): P2 is split into its two halves ---
prediction(law_sediments_from_conflict).
prediction(trust_step_asymmetry).        % magnitude — HOLDS (tick-0, 3.08x, floor-censored)
prediction(trust_event_rate_asymmetry).  % frequency — FALSIFIED (tick-0, 0.349x vs 2x bar)
prediction(exclusion_finds_redemption).

% --- Prediction typing (v1.1): every prediction declares the layer it is a claim about ---
% constitutional = the constitution constitutes the observable; seeded = the seeded layer
% (greed table, agent policy, medium) determines it; joint = both layers determine it.
prediction_layer(law_sediments_from_conflict, constitutional).
prediction_layer(trust_step_asymmetry, constitutional).
prediction_layer(trust_event_rate_asymmetry, joint).
prediction_layer(exclusion_finds_redemption, constitutional).

% FAILURE: a prediction that does not declare the layer it is a claim about.
:- prediction(P), \+ prediction_layer(P, _).

% --- The falsified prediction keeps its measurement (v1.1) ---
% FAILURE: a prediction recorded as falsified without the measurement that killed it.
prediction_falsified_by(Pred, StepRatio, EventRatio, Bar) :-
    falsified(Pred),
    measured_ratio(Pred, StepRatio),
    measured_event_ratio(Pred, EventRatio),
    pre_registered_bar(Pred, Bar).

falsified(trust_event_rate_asymmetry).
measured_ratio(trust_event_rate_asymmetry, 0.349).
measured_event_ratio(trust_event_rate_asymmetry, 0.379).
pre_registered_bar(trust_event_rate_asymmetry, 2.0).

% --- Named limit carried by the tick-0 record (v1.1) ---
% The protocol can produce at most one dispute ever, so "law sediments" is confirmed only
% for a single adoption; sedimentation UNDER LATER CONFLICT is unreachable by construction.
% Recorded as a limit, not silently fixed.
cannot(polis_tick0, sediment_law_under_later_conflict).
```

**Prediction typing (v1.1).** Every `prediction/1` must declare the layer it is a claim about —
*constitutional* (adoption procedure, exclusion criterion, reparation goal, trust step), *seeded*
(greed table, agent policy, medium), or *joint*. A prediction whose observable is determined by
the seeded layer is not a prediction about the constitution; pre-registering it measured the
author's policy, not the design. `trust_event_rate_asymmetry` is retained as a **falsified
joint-layer claim**, with its number, because the number is the finding: at the stipulated
parameters the constitution's own enforcement loop drives the aggregate break rate *below* the
build rate. Falsified predictions are not deleted; they are recorded with the measurement that
killed them.

**Tick-0 status of the split (v1.1).**

| prediction | layer | verdict | deciding number |
|---|---|---|---|
| **P2-M** `trust_step_asymmetry` | constitutional | **HOLDS** | mean down-step 910/295 ≈ 3.08 vs mean up-step 1.0; the 3.08 is a **lower bound** on the stipulated 4.0 — floor-clamping censors 370 of 1280 demanded down-units (28.9%) |
| **P2-R** `trust_event_rate_asymmetry` | joint | **FALSIFIED** | break/build step ratio 295/845 = **0.349×**; uncensored event ratio 64/169 = **0.379×**; pre-registered bar **2×** |

P2-R was **not re-tuned**. The kill and the tripwire in `polis-tick0` 0.1.0's
`tests/predictions.rs` (`assert!(!m.c)`) stand exactly as published; this amendment changes the
spec's claim, not the simulation's thresholds. Three legs fix it: the tick-0 verdict (P2-R
falsified at 0.349×); E3, the censoring audit (the uncensored event ratio 0.379× is 5.3× below
the bar, so the falsification is not an instrument artefact); and E1, the magnitude sweep (the
ratio is monotone decreasing in break magnitude — 0.797× → 0.216× pooled, monotone for every
seed — so the magnitude asymmetry *causes* the rate suppression, and revising the micro-rules is
rejected on evidence). E5 supplies the qualification that makes the §8 re-grounding necessary:
under inverted rates (build 8 / break 1) P3 holds **0/8**, so exclusion is grounded in fast
**depletion**, not fast frequency.

**Named limit — `law sediments` is unreachable by construction (v1.1).** The tick-0 protocol can
produce **at most one dispute ever** (`negotiate` returns early once a rule exists). P1's "law
sediments from conflict" is therefore confirmed for a *single* adoption only; sedimentation
*under later conflict* — layering one rule over another — is unreachable by construction and is
recorded as a limit (`cannot(polis_tick0, sediment_law_under_later_conflict)`), not silently
fixed. The prediction stays on the books with that scope.

**Freeze posture (round 06 §2d).** Freezing v1 declares the *spec* stable; it does not execute
`amend/3`. `amend/3` is a *polis* mechanism — there is no polis yet, no agents to co-sign. The
first real amendment happens when the polis is instantiated and a delta is proposed. The spec is
not the polis. Until the simulation runs, the honest one-line status is: *a syntactically
disciplined, semantically honest specification of an unverified claim.*

**v1.1 and the freeze posture.** The v1.1 amendment above is the first recorded departure from
the freeze, and it is deliberately **not** an `amend/3` receipt: `amend/3` requires agents to
co-sign, and the closed vocabulary of the only existing polis contains no amendment act. The
spec's own recorded limit — *the polis cannot found itself* — therefore applies to its own
correction: the correction is made from outside, by the maintainer, and recorded in the ledger
as a maintainer act with its justification. The tick-0 simulation has now run, so the honest
one-line status after v1.1 is: *a gated specification with two predictions confirmed, one
prediction split into a confirmed magnitude half and a falsified rate half, and one named
limit — all recorded, none re-tuned.*

---

## 20. Amendment — a constrained, co-signed polis act

The amendment path is a superthreshold co-signature (proposal, quorum, cooling-off, recording).
The maintainer is outside it. The entrenchment clause is outside its reach (§5). The `T0`
singleton of round 04 is bound by `T > T0`.

```prolog
primitive(proposal/2).
primitive(co_signature_count/3).
primitive(quorum/1).
primitive(cooling_off/2).
% FAILURE: an amendment without proposal, quorum, cooling-off, and recording.
amend(Constitution, Delta, T) :-
    proposal(Delta, T0),
    T > T0,
    co_signature_count(Delta, T, Q),
    quorum(Q),
    cooling_off(Delta, T),
    recorded(amend(Constitution, Delta, T)).

primitive(maintainer_participates/2).
% FAILURE: the maintainer participates in an internal amendment (the maintainer is outside).
:- amend(_, _, _), maintainer_participates(_, _).
```

---

## The Architecture in One Sentence

> **The unit is the relation; the product is the field; the constitution is the maintained
> asymmetry between an inert, total, perspectival, self-limiting, exitable record and the causal
> agents it holds; recording is constitutive while accountability is judgment; the good it
> produces is internal standing; the order is weakly emergent; and the architecture's honesty is
> its record of its own limits.**

The three deepest structural novelties, stated once: (1) **accountability as maintained
asymmetry**; (2) **avowal-class records** (the hole is shaped); (3) **deontic modal record**
(omission and structural power inferred from access/permission/channel, not metaphysical
counterfactuals). Everything else is the mechanics that make those three hold.

---

## AMENDMENTS-APPLIED ledger (auditable merge map)

Every accepted amendment from rounds 02–06, plus the two round-07 completions and the
weak-emergence framing, mapped to where it landed in this v1. Row 36 is the **v1.1 maintainer
act** — the first amendment made from outside the polis, recorded because `amend/3` has no
amendment act in the closed vocabulary and no polis can co-sign it (§20).

| # | Amendment | Source round | Where applied in v1 |
|---|---|---|---|
| 1 | Contestability inversion fixed: permit, don't require | 03 §1, 04 §1 | §5 `may_contest` primitive + `:- record(R,_), \+ may_contest(_,R)` |
| 2 | Rights vs capabilities named; `can_*`→`may_*`; constraints over rights | 04 §1, §7a | §5 rights block + capability partition |
| 3 | Entrenchment: no agent revokes a right; named revocation mechanisms | 04 §1, 05 §1, 06 §1 | §5 `withdraws_right/3`, `config_narrows_right/2` bans |
| 4 | Rights are primitive (underived), not default settings | 05 §1, 06 §1 | §5 `primitive(may_*/n)` |
| 5 | Rights have subjects (arity≥2); subject/other contest split | 05 §2, 06 §1 | §5 `may_contest(Ag,R)` etc. |
| 6 | Contestability survives sealing | 05 §2, 06 §1 | §5 `contestable_after_seal` + sealed-record ban |
| 7 | Break definitional circles; declare primitive vs derived | 03 §2, 04 §2 | §1 primitives; `agent`,`cared_for_by`,`medium` primitive |
| 8 | Commons: care primitive, joint-holding derived, contest an event | 03 §2, 04 §2, 05 §7 | §1 `jointly_held`; §8 `contested` requires `jointly_held` |
| 9 | Trichotomy (primitive/rule/constraint); constraints pragmatic-entrenched | 04 §2, 05 §7, 06 §3 | Preamble reading convention |
| 10 | Agency stipulated, not derived from cells | 04 §2 | Preamble + §1 `primitive(agent/1)` note |
| 11 | Vacuous head-only vars bound / shape constraints; no discarded findall | 03 §3, 04 §3, 05 §7 | §1 pose shape; §9 population; §16 records_deontic |
| 12 | Union of perspectives = derivable view, not entity | 03 §5, 04 §4 | §2 `reconstruct`, `:- maintains(Ag,union_of(_))` |
| 13 | Maintainer provenance: existence transcendental, content avowal | 03 §6, 04 §5 | §12 `maintainer_avowal`; §5 `primitive(transcendental(maintainer_exists))` |
| 14 | Trichotomy slip fixed: transcendental is stipulation, not prohibition | 05 §3, 06 §1 | §5 `primitive(transcendental(...))` |
| 15 | Entrenchment regress → transcendental eternal clause | 05 §3, 06 §1 | §5 `primitive(entrenchment_clause)` + `:- amend(entrenchment_clause,_,_)` |
| 16 | Meaning recursion well-founded at origins | 04 §7c | §3 `:- meaning(_,R), record(R,origin_of(_))` |
| 17 | Initial conditions (tick-0 seed) added | 04 §7d | §18 `seed` |
| 18 | Seed existential (tick-indexed), not standing; singleton fixed | 05 §5, 06 §1 | §18 `:- \+ once(seed)`, `jointly_held(_)` |
| 19 | Totality = primitive effect_via + fold + build-gate; broken constraints removed | 05 §6, 06 §1 | §2 `effect_via`, `world_state` fold, build-gate note |
| 20 | Rights-conflict adjudication via authorship | 05 §4, 06 §1 | §17 subject/author sealing & retraction |
| 21 | Joint-record deactivation by unilateral revocation | 06 §2b, 07 completion 1 | §17 `deactivated`, `:- seal(_,R,_,_), joint_record(R)` |
| 22 | Origin receipts unsealable (permanent) | 06 §2b, 07 completion 1 | §17 `:- seal(_,R,_,_), origin_class(R)` |
| 23 | Forgetting right's scope written once (verbatim) | 07 completion 1 | §17 quoted sentence |
| 24 | Three-way taxonomy: seeded / emergent / constitutional | 06 §2f, 07 completion 2 | §0 + §18 `taxonomy/2` facts |
| 25 | One limit in three registers (existence/normativity/recognition) | 06 §2a, 07 | §16 `register/2` + prose |
| 26 | Maintainer's avowal unwitnessed (regress terminus) | 06 §2g, 07 | §16 `unwitnessed_avowal` |
| 27 | Limits are the structure's shape, not pending work | 07 | §16 prose + `cannot/2` facts |
| 28 | Freeze-as-v1 vs amend/3 are different layers | 06 §2d | §19 freeze posture; §20 amend |
| 29 | Simulation is falsification (Popperian test) | 06 §2e | §19 `prediction/1` + prose |
| 30 | Weak emergence explicit (not strong) | 07 | §0 WEAK-EMERGENCE framing |
| 31 | Arity/consistency: act/5, judgment/4, recorded, deontic_mode vs right | 03 §4, 05 §7 | §1, §4, §7, §13, §14, §15 |
| 32 | Excluded routes through redemption | 03 §7, 04 §6 | §8 `can_redeem` + ban |
| 33 | Triad: name why three | 03 §7, 04 §6 | §15 prose |
| 34 | §16 limits-spirit moved earlier; limitations vs constraints distinguished | 03 §7, 04 §6 | Preamble line + §16 `cannot/2` |
| 35 | Sealing typed (member, not ∈); one home for avowal/trust_rate | 03 §4 | §4 `member(Kind,[logical,cryptographic])`; §7 axiom schemata |
| 36 | **v1.1 (maintainer act, 2026-12-31)** — P2 split into **P2-M** (magnitude, HOLDS) and **P2-R** (rate, FALSIFIED, re-typed from a constitutional prediction to a joint seeded+constitutional output); `trust_rate/4` → `trust_step/4`; exclusion re-grounded in fast **depletion**; prediction-typing rule added; `law sediments` limit named | tick-0 empirical verdict + P2-FALSIFICATION-IDEATION §1–§5 + TICK0-EXPERIMENTS-E1-E3-E5 (E1, E3, E5) | §7 `trust_step/4` + `redemption/4`; §8 `excluded/3` (the ideation's "§9"); §19 `prediction/1` split + `prediction_layer/2` + `prediction_falsified_by/4` + `cannot(polis_tick0, sediment_law_under_later_conflict)` |

**Convergence respected.** No new defects were manufactured and no converged framing was
re-opened; this is a merge, not another critique cycle. The remaining real item at v1.0 was the
tick-0 simulation (empirical), which was then deliberately out of scope for that deliverable.

**v1.1 maintainer act (2026-12-31) — justification.** Row 36 is not an `amend/3` receipt:
`amend/3` (§20) requires agents to co-sign, and the closed vocabulary of the only existing polis
contains no amendment act, so the correction is made from outside, by the maintainer, and
recorded here with its justification — `research/nightshift/TICK0-EMPIRICAL-VERDICT.md` (the
original verdict), `research/nightshift/P2-FALSIFICATION-IDEATION.md` (§1–§5: the diagnosis and
the recommended split, option (c)), and `research/nightshift/TICK0-EXPERIMENTS-E1-E3-E5.md` (E3
confirms the censoring arithmetic — uncensored event ratio 0.379×, 28.9% censored, no
retraction; E1 confirms the monotone decrease; E5 confirms P1/P3 hold under equal rates and that
exclusion needs break-ward **depletion**, which supports re-reading the exclusion clause as
fast depletion rather than fast frequency).

Two further findings are recorded rather than fixed:

1. **The falsified clause was load-bearing.** Before v1.1 both `excluded/3` and `redemption/4`
   were grounded in `trust_rate/4`'s *frequency* reading, so the tick-0 falsification bore on
   clauses that two **confirmed** predictions depended on: P3 (exclusion → redemption) was
   confirmed against a clause whose frequency reading had failed. v1.1 re-grounds both on
   magnitude without weakening either. What remains open, and is not resolved here: tick-0 shows
   reparation restores **standing** and only slowly restores **trust**, so P3's "HOLDS" covers
   the *standing* half of `redemption/4` and not its *trust* half.
2. **"Law sediments" is unreachable by construction.** The tick-0 protocol can produce at most
   one dispute ever, so P1 is confirmed for a single adoption only; sedimentation under later
   conflict is untested and unreachable. Recorded as a named limit
   (`cannot(polis_tick0, sediment_law_under_later_conflict)`), **not** silently fixed.

**No simulation kill was re-tuned.** `polis-tick0` 0.1.0's pre-registered kill statement, its
frozen thresholds, and its `assert!(!m.c)` tripwire stand exactly as published. The tick-0
simulation is no longer "out of scope for this deliverable" — it has run, and v1.1 is the
receipted consequence.
