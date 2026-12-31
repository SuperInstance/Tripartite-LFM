# Vacuous fixture — deliberately broken (the lint must FAIL on this)

This fixture reproduces the exact diseases the dialectic diagnosed, so the gate can
prove it is not itself vacuous. The order is grown and not designed; no designer wrote it.

```prolog
% Circular definition, no base case (round 03 §2)
agent(A) :- party(A).
party(A) :- agent(A).

% A DERIVED right with NO subject (round 05 §1-2): a default setting, not entrenched
may_contest(R) :- record(R, _).
right(may_contest/1).

% INVERTED contestability: requires every contestable record to be actually contested (round 03 §1)
:- record(R, _), \+ (contest(C, R) ; \+ contestable(R)).

% TAUTOLOGICAL totality: effect is defined via effect_via, so the ban forbids nothing (round 05 §6)
:- effect(E), \+ effect_via(_, E).
effect(E) :- record(R, _), effect_via(R, E).

% UNDEFINED predicate under NAF: state/1 never defined, so the ban never fires (round 05 §6)
:- state(W), \+ world_state(W).

% VACUOUS entrenchment: revoked/1 undefined, never holds (round 05 §1)
:- revoked(R), right(R).

% DISCARDED findall result + unbound P (round 03 §3)
population(P, M) :- medium(M), findall(A, participant(A, P), Agents).
```

No `% FAILURE:` annotations, no weak-emergence framing, no taxonomy, no forgetting scope,
no limit-registers, no unwitnessed avowal, no falsifiability posture. Every semantic gate
should fire.
