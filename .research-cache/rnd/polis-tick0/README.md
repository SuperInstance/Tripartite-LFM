# polis-tick0 — a small society that keeps its own books

This crate runs a tiny, self-governing society for 60 turns and records
everything that happens. Six members share one pool of water. They take from
it, they repair it, they quarrel over it, they write a rule about it, and
sometimes they throw one of their own out. Every one of those actions is
written down as a **receipt**, and each receipt is chained to the one before
it, so the record can be checked afterwards by anyone.

There is no hidden state. The state of the world — how much water is left,
who is trusted, who is out, what rule is in force — is *recomputed from the
record every time it is asked for*. If you throw away the program and keep
only the record, you can rebuild the society exactly.

## What it is for

The design makes three concrete claims about how such a society behaves. Each
one is stated so that it can be wrong:

1. **Rules come out of quarrels.** A fight over the shared pool leaves a
   written rule behind, and that rule actually changes what people are
   allowed to do afterwards.
2. **Trust is lopsided.** Standing between two members grows slowly and
   collapses quickly. The two rates are not the same size.
3. **Being thrown out is not a dead end.** A member who is put out has a way
   back in, and the way back is a recorded sequence of deeds, not a pardon.

A real run was measured against these three claims. Two held. One did not,
and the failure is reported in full in `RESULTS.md` rather than quietly
re-tuned until it passed. **Claim 2 is a failure**: trust genuinely fell
further than it rose, but the *edges broke far less often* than the claim
required — they broke about a third as often as they were built, not twice
as often. The numbers are in `RESULTS.md`.

## How to run it

```text
cargo test
```

That runs the whole thing: the three claims, the controls that guard against
measuring nothing, the pinned output of a recorded run, and a check that two
runs of the same seed are byte-for-byte identical.

To look at the record yourself:

```text
cargo run --example probe
```

## The rules, in plain language

- **A receipt per action.** Taking, repairing, arguing, proposing, signing,
  excluding and restoring are all recorded, in order, on a hash chain. The
  parameters of an action ride along in its name — `take-3` means three
  units, `adopt-quota-2` means a limit of two.
- **One shared pool.** It starts with 20 units, grows by 6 each turn, and
  cannot hold more than 20. It is scarce on purpose: when there is plenty to
  go around, nobody needs a rule and nothing interesting happens.
- **Trust is earned by repair.** When one member's repair work is accepted,
  every other member's trust in them grows by 1.
- **Trust is lost by breaking the rule.** When someone takes more than the
  rule allows, or ignores a rule that is on the table, every other member's
  trust in them drops by 4.
- **You are put out when everyone has stopped trusting you.** Specifically:
  when every edge pointing at you has fallen to zero, and you have broken the
  rule, you are excluded. The rule for exclusion is checked, not assumed — a
  record that excludes someone without that condition is rejected by name.
- **There is a way back.** Repair work worth 24 units while you are out
  restores your standing.
- **No decimals.** Every decision is made with whole numbers only, which is
  why two runs of the same seed produce identical bytes on any machine.
- **The record can be wrong on purpose, and it will be caught.** A tampered
  record — a rule nobody proposed, an exclusion nobody earned, a self-signed
  rule, an unknown name — is rejected with a specific complaint naming the
  fault. Eighteen such checks ship with the crate: sixteen that break the
record in one specific way and require the fold to name that fault, and
two that confirm every failure mode is actually reachable.

## Reading the code

```text
src/kinds.rs   the closed list of actions and how to read their names
src/rng.rs     the random number generator (whole numbers only)
src/world.rs   how the record is folded back into a world, and how it is audited
src/sim.rs     the turn-by-turn protocol
```

`src/sim.rs` is worth a second look, because of what it *doesn't* have: it
keeps no world of its own. Before every decision it re-reads the record from
the beginning. The only things that change as the run proceeds are the chain
and the random stream.

## A worked example

```rust
use polis_tick0::{run, DEFAULT_SEED, DEFAULT_TICKS};

let r = run(DEFAULT_SEED, DEFAULT_TICKS);
let w = r.world().expect("the record is self-consistent by construction");

// The world-state is just the record, read again.
let again = r.world().expect("reading again works");
assert_eq!(w, again);

// Two runs of the same seed produce identical bytes.
let twin = run(DEFAULT_SEED, DEFAULT_TICKS);
assert_eq!(r.ledger.to_bytes(), twin.ledger.to_bytes());

// Every receipt is chained to the one before it.
let anchor = r.ledger.anchor();
assert!(r.ledger.verify(Some(&anchor)).is_ok());

// And the society did something: a rule was written down after a quarrel.
assert!(w.disputes >= 1);
assert!(w.rule.is_some());
```

## What this crate does not claim

It does not claim anything about real societies, real trust, or real law. It
does not claim the three claims above are the only patterns these rules can
produce — only that this set of rules and this seed produce these results,
and that the record lets you check that for yourself.

The behaviour it shows is *weakly* emergent in a specific sense: the outcome
is fully fixed by the rules, but you cannot read it off the rules. Nobody can
look at the list of constants and tell you what the rule will be, which
members will be thrown out, or when. You have to run it and read the record.
That is a much smaller claim than "nobody designed this", and it is the claim
actually made. `RESULTS.md` §4 spells out the distinction; `RESULTS.md` §5
lists the honest limits.