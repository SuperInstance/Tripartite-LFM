# polis-tick0 — RESULTS

**Status:** the tick-0 simulation ran. The three pre-registered predictions were
measured, and the verdicts are:

| | prediction | verdict |
|---|---|---|
| **P1** | law sediments from conflict over the commons | **HOLDS** |
| **P2** | trust edges show rate asymmetry | **FAILS** (killed by the pre-registered criterion P2c) |
| **P3** | exclusion finds the redemption path | **HOLDS** |

**P2 failed and was not re-tuned.** The measured break/build ratio is
**0.349×** where the pre-registered bar was **2×**. The full numbers are in
§3.2; the summary table is §3A; the gate results are §7. What the run
taught us, including the two bugs found in the *measuring instrument*, is
in `DISCOVERY.md`.

This file separates what was *measured* on a real run, what was *proved* by
construction, what was *designed* (a stipulation, chosen by the author), what
was *inferred* (a reading of the numbers that could be wrong), and what
remains *unverified*.

---

## 0. PRE-REGISTRATION — written before the measurement run

> **The numbers in §3 were not looked at before this section was written.**
> The thresholds below were fixed from the seed specification and the design
> intent, before the standard run's outcome was inspected. They are not
> re-tuned to pass. Where a prediction failed, the failure is reported as the
> deliverable it is.

### The three pre-registered kills

**P1 — Law sediments from conflict over the commons.**
A dispute over a shared resource produces a persistent receipted rule
constraining later ticks.

*KILL if any of:*
- P1a — no `dispute` receipt appears in the journal of the standard run;
- P1b — no `propose-quota-N` / `adopt-quota-N` receipt pair appears;
- P1c — the adopted rule does not *constrain* later ticks, i.e. after the
  adoption tick there are **zero** take receipts refused with `REFUSE-BUDGET`;
- P1d — the rule is not *persistent*, i.e. the world-state folded from the
  final journal has `rule == None`.

*HOLD if all four:* a dispute exists; it is followed by a co-signed adoption
by two *different* agents; at least one later take is refused `REFUSE-BUDGET`;
and the final folded world still carries the rule.

**P2 — Trust edges show rate asymmetry.**
Trust builds slowly, breaks fast; measure build-rate vs break-rate, assert
asymmetry.

*KILL if any of:*
- P2a — fewer than 50 build steps or fewer than 50 break steps are observed
  (too few to measure a rate);
- P2b — the mean **downward** trust step is not strictly larger than the mean
  **upward** trust step (asymmetry absent);
- P2c — the *rate* asymmetry is absent: breaks do not occur at least twice as
  often per unit of witnessed activity as builds.

*HOLD if all three:* the measured mean downward step exceeds the measured mean
upward step by a factor of at least 2, and breaks occur at least twice as
often as builds.

**P3 — Exclusion finds the redemption path.**
An excluded agent has a constructible sequence of receipted acts restoring
standing.

*KILL if any of:*
- P3a — no `exclude-<agent>` receipt appears in the standard run;
- P3b — no `reinstated-<agent>` receipt appears;
- P3c — the redemption is not *receipted*, i.e. the excluded agent's repair
  labour is not on the record as `tend-N` receipts;
- P3d — the redemption is not *constructible*, i.e. the sequence of repair
  acts cannot be extracted from the journal and replayed to show the standing
  restored.

*HOLD if all four:* an exclusion receipt exists; a reinstatement receipt
exists; the intervening repair is a sequence of `tend-N` receipts by the
excluded agent; and the sequence is extracted from the journal and verified
to restore standing.

### Standing controls (these do not kill a prediction; they guard against
### measuring nothing)

- **C1 — negative control.** With the build and break trust rates set *equal*,
  the measured asymmetry must collapse toward parity. If the asymmetry
  persists under equal rates, the asymmetry is an artifact of the
  measurement, not of the run.
- **C2 — negative control.** A tampered journal must be *rejected* by the
  fold, naming the fault. A fold that accepts a contradictory journal is
  worse than no fold.
- **C3 — determinism.** Two runs of the same seed must be byte-identical.
- **C4 — weak-emergence check.** The macro-patterns must be traceable to the
  stipulated seed/medium/primitives, and must *not* be readable off the
  stipulations without running them.

### The standard run

- Seed: `DEFAULT_SEED` = `0x7010_0000_0000_0001`
- Ticks: `DEFAULT_TICKS` = 60
- Trust rates: `DEFAULT_RATES` (build +1, break −4)
- The run is fixed before the run; no parameter is changed after seeing
  results.

---

## 1. WHAT WAS BUILT

The crate is a deterministic tick-0 simulation of a six-agent polis sharing
one commons.

- `src/kinds.rs` — the closed action vocabulary. Every act's parameters ride
  in its kind label as a base-10 suffix (`take-3`, `tend-2`, `adopt-quota-2`),
  so the fold recovers an act's parameters from the journal alone.
- `src/rng.rs` — SplitMix64. Integer-only; no float anywhere in a decision
  path.
- `src/world.rs` — **the world-state is a pure fold over the journal**
  (`World::fold`). It also *audits* every receipt against the stipulated
  micro-rules and names the fault (`FoldError`).
- `src/sim.rs` — the tick protocol. The simulator holds **no** world-state:
  it re-folds the journal before every decision, so the only mutable things
  are the ledger and the random stream.
- `src/lib.rs` — crate documentation, including the weak-emergence framing.
- `README.md` — the outsider-facing description of the crate. It is
  compiled as a doctest (`include_str!` into `lib.rs`), so the prose and
  the code cannot drift apart.
- `DISCOVERY.md` — what was folded into the design, what was deferred, and
  what the run taught us.

Every act, conflict, rule and standing change is one receipt on a hash chain.
The world-state is the fold of that chain.

### The test suite (57 tests, all passing)

| file | what it holds down | count |
|---|---|---|
| `src/*.rs` (unit) | the vocabulary, the RNG, the fold's fault naming, the tick protocol | 17 |
| `tests/predictions.rs` | P1, P2, P3 and the C1 / C4 controls, with the pre-registered thresholds | 5 |
| `tests/negative_controls.rs` | C2: 16 tamper rejections (firing all 15 `FoldError` variants) + 2 coverage checks | 18 |
| `tests/determinism.rs` | C3: byte-identical runs across seeds, lengths, rates and time zones | 6 |
| `tests/golden.rs` | the pinned output of a real run (chain root, journal digest, folded world, action histogram) | 6 |
| `tests/robustness.rs` | the reseeded behaviour reported in §6 | 3 |
| doctests | the crate documentation and the README | 2 |

---

## 2. THE THREE STATUSES (the taxonomy the seed requires)

**Seeded** (handed in at tick 0, by stipulation): the six agents and their
greed ranges; the shared commons and its initial stock; the medium's
regeneration rate and the commons' capacity; the fixed seed.

**Constitutional** (the frame, neither handed in nor grown): the receipt
chain and the closed action vocabulary; the trust build/break rates; the
exclusion criterion (all incoming edges dropped); the reparation goal; the
quota ceiling; the rule-adoption procedure (proposal + co-signature by two
different agents).

**Emergent** (grown by running the micro-rules): *the quota itself* and the
tick it was adopted on; *which* agents got excluded and when; *which* agents
found a redemption path; the trust matrix's shape; the commons' trajectory.

The commons is **seeded, not grown** — the seed's own §5 linter finding,
honoured.

---

## 3. MEASUREMENTS (the standard run)

> The measurement code lives in `tests/predictions.rs` and the run is
> reproducible from `cargo test`. Every number below is printed by the test
> suite (`cargo test --test predictions -- --nocapture`), not typed by
> hand. The standard run is the one named in §0: seed
> `0x7010_0000_0000_0001`, 60 ticks, trust rates build +1 / break −4.

### 3.0 The run at a glance — [measured]

| quantity | value |
|---|---|
| receipts in the journal | 1618 |
| chain root | `140b349bf44c13f871301e917ebeb846f19aefef0c5fdbb1089f5a728378a176` |
| journal image length / sha256 | 194316 bytes / `013ed0aa765d42e2a653d0d01f134c524b21a6393cfe1c4343813817c443acad` |
| commons at the end | 15 units |
| rule at the end | `Some(2)` — quota 2, adopted at tick 2 |
| disputes | 1 (tick 1) |
| units drawn (accepted) | 202 units across 125 accepted draw receipts |
| draw receipts refused | 66 of 191 take receipts — 38 `REFUSE-BUDGET` (under the rule), 26 `REFUSE-RUNG` (excluded parties attempting to draw), 2 `REFUSE-INFEASIBLE` (want of stock) |
| refusals under the adopted rule | 38 `REFUSE-BUDGET` |
| refusals for want of stock | 2 `REFUSE-INFEASIBLE` |
| floor hits (trust at 0) | 160 |
| cap hits (trust at 64) | 0 |
| trust received per agent | `[135, 130, 10, 0, 20, 0]` |
| exclusions / reinstatements | 16 / 14 |
| trust build / break steps | 845 / 295 |

### 3.1 P1 — Law sediments from conflict over the commons: **HOLDS**

- **P1a** — [measured] exactly **1** `dispute` receipt, at journal position
  18 (tick 1). A draw was refused `REFUSE-INFEASIBLE` because the commons
  could not cover it, and the polis recorded the conflict.
- **P1b** — [measured] **1** proposal and **1** adoption. The dispute is at
  journal 18; dorn proposed quota 2 at journal 21; ada adopted it at
  journal 22 (tick 2). The proposer and the adopter are **different**
  parties, so the rule is co-signed, not self-signed.
- **P1c** — [measured] after the adoption, **38** take receipts were refused
  `REFUSE-BUDGET`. The rule constrains later ticks; it is not decorative.
- **P1d** — [measured] the world-state folded from the *final* journal
  carries `rule == Some(2)`. The rule persists to the end of the run.

**Verdict: HOLDS.** All four sub-criteria pass, none was waived.

*Why the quota is 2 and not something else — [design]/[inferred]:* the
proposer reads the quota off the fold as `regen_per_tick * 2 / N` =
`6 * 2 / 6` = 2, clamped to `[1, 4]`. The number is *computed from the
medium's declaration*, not hard-coded — but the clamp and the formula are
constitutional, so the quota's *value* is traceable to the stipulations. It
is the *schedule* (§3.4) that is not readable off them.

### 3.2 P2 — Trust edges show rate asymmetry: **FAILS**

- **P2a** — [measured] PASSES. 845 build steps and 295 break steps: both
  well above the 50-event floor, so a rate is measurable.
- **P2b** — [measured] PASSES. Mean upward step = 845 / 845 = **1.0**
  unit. Mean downward step = 910 / 295 ≈ **3.08** units. The mean
  downward step exceeds the mean upward step by more than 2×, so the
  *magnitude* asymmetry the constitution stipulates is real and is in the
  right direction.
- **P2c** — [measured] **FAILS**. The pre-registered criterion was that
  breaks occur **at least twice as often** as builds (295 × 2 ≥ 845). The
  measurement: breaks occur 295 times against 845 builds, a ratio of
  **0.349×** — roughly *one break for every three builds*, where the
  criterion demanded at least two breaks per build.

**Verdict: FAILS**, killed by the pre-registered criterion **P2c**.

This is reported as the failure it is. It was not re-tuned, and the test
that carries it is a deliberate **tripwire**: `tests/predictions.rs`
asserts `!m.c`, so the suite *fails loudly* if a later change to the
design ever makes P2c hold. If that happens, §0 must be re-opened and the
prediction re-run — the criterion cannot be quietly satisfied by a later
edit.

**What this means, plainly — [inferred]:** the constitution's trust model
makes a break *heavier* than a build (4 units lost against 1 gained), and
that magnitude asymmetry shows up exactly as predicted. But breaks are
*rare*, because a break requires a violation (a `Budget` or `Rung`
refusal) and violations are rare: only 38 of the 191 draw receipts were
refused under the rule. So the edges that do break break hard, and they break rarely.
The pre-registered P2c was a claim about *frequency*, and the frequency
claim is the part that is false for these rules. This is the single
substantive difference between the run and the constitution's expectation,
and it is the most interesting number in this document.

### 3.3 P3 — Exclusion finds the redemption path: **HOLDS**

- **P3a** — [measured] **16** exclusion receipts, naming cira, fay, dorn
  and eli (in that order, repeatedly).
- **P3b** — [measured] **14** reinstatement receipts.
- **P3c** — [measured] the repair is receipted. Every path below consists
  of `tend-N` receipts by the excluded party, accepted, banking at least
  the reparation goal of **24 units**.
- **P3d** — [measured] the redemption is *constructible*: each path is
  extracted from the journal and then **replayed** — the journal is folded
  up to that party's reinstatement receipt, and the fold shows the party
  no longer excluded.

All **14** reinstatement receipts close a path that banked the goal:

| party | excluded | repair receipts | units banked | reinstated |
|---|---|---|---|---|
| cira | t5 | 8 | 28 | t14 |
| fay | t6 | 6 | 28 | t13 |
| dorn | t7 | 7 | 25 | t15 |
| fay | t14 | 8 | 25 | t22 |
| dorn | t17 | 8 | 24 | t26 |
| fay | t26 | 7 | 24 | t35 |
| cira | t27 | 7 | 24 | t37 |
| dorn | t30 | 7 | 28 | t38 |
| eli | t32 | 9 | 28 | t42 |
| fay | t36 | 8 | 26 | t46 |
| cira | t38 | 8 | 26 | t48 |
| dorn | t39 | 7 | 25 | t48 |
| eli | t48 | 8 | 26 | t56 |
| cira | t49 | 7 | 24 | t59 |

**Verdict: HOLDS.** All four sub-criteria pass.

### 3.4 The three patterns are not readable off the stipulations — **PASSES**

- [measured] Reseeding changes the journal byte-for-byte, so every
  pattern above is a *function* of the stipulated seed: the run is
  traceable to the stipulations.
- [measured] The stipulations do **not contain** the patterns: the genesis
  declaration is `polis-tick0/v1|stock=20|regen=6|cap=20` and mentions no
  quota, no exclusion and no redemption schedule. The quota of 2, the
  schedule of 16 exclusions over 60 ticks, and the 14 redemption paths are
  all *outputs* of running the rules.

This is the C4 check, and it is the operational content of the
weak-emergence claim (§4).

### 3.5 The controls

- **C1 (negative control) — PASSES.** [measured] With the build and break
  rates set equal (4 / 4), the same seed yields 585 build steps and 430
  break steps, mean up = 2340 / 585 = **4.0** and mean down = 1720 / 430 =
  **4.0**. The asymmetry collapses to parity. The asymmetry measured in
  §3.2 is therefore caused by the *run* (the unequal rates and the
  violation rate that drives them), not by the measurement instrument.
- **C2 (negative control) — PASSES.** [measured] 18 tests: **16** of them
  each break exactly one thing in the standard journal and assert the fold
  names that fault, and 2 more assert that the fold is a pure function of
  the journal and that every `FoldError` variant is reachable. Between
  them the 16 fire **all 15** variants — so none of the fifteen failure
  modes is vacuous.
- **C3 (determinism) — PASSES.** [measured] Two runs of the same seed are
  byte-identical, across 8 seeds × 5 run lengths, across 3 rate settings,
  and independently of `TZ`. The fold is a pure function of the journal
  under repetition.
- **C4 (weak-emergence check) — PASSES.** [measured] See §3.4.

### 3.6 A measurement bug that was found and fixed — [measured]

The first version of the redemption extractor tracked *one* "currently
excluded party" at a time. Because several parties can be excluded at
once in this run, that extractor silently discarded the repair work of
everyone except the most recent exclusion, and reported 2 redemption
paths where the journal actually contains 14.

The bug was in the *measuring instrument*, not in the simulation: the fold's
own `repair_since_exclusion` accounting is per-party and was always
correct. The fix moved the extractor into the crate
(`world::redemption_paths`), where each party is tracked independently and
the accounting mirrors the fold exactly. The criterion was **not** changed
— P3d still asks the same question and is still answered by replaying the
journal — and the verdict was **HOLDS** both before and after the fix. The
number changed from 2 to 14 because the earlier number was wrong.

The corrected extractor is what §3.3 and the §6 sweep report.

---

## 3A. SUMMARY OF THE THREE VERDICTS

| prediction | verdict | the number that decides it |
|---|---|---|
| **P1** — law sediments from conflict | **HOLDS** | 1 dispute → co-signed quota 2 → 38 later draws refused `REFUSE-BUDGET` → rule survives to the end |
| **P2** — trust edges show rate asymmetry | **FAILS** | breaks occur 295/845 = **0.349×** as often as builds; the bar was **2×**. (The *magnitude* asymmetry holds: 3.08 vs 1.0.) |
| **P3** — exclusion finds the redemption path | **HOLDS** | 16 exclusions, 14 reinstatements, 14 constructible paths, every one banking ≥ 24 repair units |

---

## 4. THE WEAK-EMERGENCE FRAMING (explicit)

**This crate claims WEAK emergence, not strong emergence.**

The macro-patterns — law, trust asymmetry, exclusion and redemption — are
**fully determined by the micro-rules** (the stipulated population, the
medium, the seed, the rates) **but are not deducible without running them.**
Nobody can read the quota, the exclusion schedule, or the redemption path off
the stipulations: they have to be run and read off the journal.

What is *not* claimed: that the designer did not choose these primitives. The
designer stipulated the medium, the primitives, the seed and the rates, and
every macro-pattern is **traceable** to that stipulation. This is exactly the
seed's own definition of weak emergence ("more than a human creation" in the
sense a chess game's interest is more than its rules) and exactly its
rejection of the strong-emergence reading ("no designer wrote it" as
untraceable novelty).

The distinction is load-bearing here, and the crate's structure shows it: the
*micro-rules* are a few dozen lines of constants, while the *macro-pattern*
is a schedule over 60 ticks that no reader of those constants can produce
without executing them.

---

## 5. HONEST LIMITS

- **One run.** The predictions are tested on one seed with one parameter
  setting. A single run cannot establish that the pattern is *stable* under
  reseeding; §6 reports the reseeded behaviour as a [measured] robustness
  check, which is weaker than a sweep.
- **The predictions are entailed by the rules.** [proved] The micro-rules
  fully determine the macro-pattern, so a prediction that holds here is a
  fact about *these rules*, not evidence that the pattern would arise under
  different ones. This is what the weak-emergence claim in §4 means, and it
  is also its limit.
- **The quota is small.** The commons is scarce by stipulation, so the
  adopted quota lands at the low end of its range. A richer commons would
  produce a richer law.
- **Exclusion is sticky in practice.** The redemption path exists and is
  exercised, but re-exclusion after reinstatement is common: reparation
  restores the *standing* faster than it restores the *trust edges*, so a
  reinstated agent that resumes violating is excluded again. That is a
  property of the stipulation (reparation rebuilds standing, not trust), not
  a defect in the simulation, but it does mean "redemption" here means
  "a way back exists", not "a way back that sticks".
- **Trust is measured per-edge, summed per-agent.** The constitution's
  exclusion criterion ("all edges dropped") is checked literally, edge by
  edge.

---

## 6. RESEEDED BEHAVIOUR (a robustness check, weaker than a sweep)

The predictions in §3 were pre-registered against **one** run. §6 does not
re-open the pre-registration and does not re-tune any threshold; it reports
how the three patterns behave across eight seeds, so the reader can see how
much of the standard run is seed-specific. The measurement lives in
`tests/robustness.rs`.

| seed | disputes | rule adopted | exclusions | reinstatements | paths that banked the goal | break/build steps |
|---|---|---|---|---|---|---|
| `0x7010000000000001` (standard) | 1 | 2 | 16 | 14 | 14 | 295 / 845 |
| `0x7010000000000002` | 1 | 2 | 11 | 9 | 9 | 245 / 805 |
| `0x7010000000000003` | 1 | 2 | 15 | 12 | 12 | 265 / 825 |
| `0x7010000000000004` | 1 | 2 | 17 | 13 | 13 | 295 / 835 |
| `0x0000000000000000` | 1 | 2 | 15 | 11 | 11 | 255 / 810 |
| `0x000000000000002a` | 1 | 2 | 14 | 12 | 12 | 255 / 810 |
| `0xdeadbeef00000001` | 1 | 2 | 15 | 13 | 13 | 245 / 830 |
| `0xffffffffffffffff` | 1 | 2 | 16 | 14 | 14 | 290 / 820 |

[measured] Reading the table:

- **P1's shape is robust.** Every swept seed produces exactly one dispute
  and adopts the same quota of 2. The *quota value* is therefore not a
  fluke of the standard seed — but note that it is a deterministic function
  of the medium's declaration (§3.1), so this is consistency, not
  independent confirmation.
- **P3's shape is robust.** Every swept seed produces exclusions,
  reinstatements and redemption paths that banked the goal. The *count*
  varies (9 to 14 paths), which is what one would expect of a schedule
  that is an output of the run.
- **P2's failure is robust.** Across all eight seeds the break/build ratio
  sits between 0.30 and 0.35 — always well under the pre-registered bar
  of 2×. The failure of P2c is a property of the rules, not of the
  standard seed.
- Every swept seed folds cleanly; no run in the sweep violates the
  constitution's audit.

**What this does not establish — [unverified]:** eight seeds is a spot
check, not a sweep over the seed space, and the seeds here are not drawn
uniformly from it. It says the standard run is not an outlier on these
three measures; it does not say the pattern occurs for *every* seed, and
it is not evidence about any seed not swept.

---

## 7. TOOLCHAIN GATES (all run on the delivered tree)

| gate | command | result |
|---|---|---|
| tests | `cargo test` (stable 1.99.1) | **57 passed, 0 failed** — 17 unit + 5 predictions + 18 negative controls + 6 determinism + 6 golden + 3 robustness + 2 doctests |
| MSRV | `cargo +1.70.0 test`, with `Cargo.lock` moved aside first | **all tests pass on 1.70.0**; `Cargo.lock` restored byte-identical (sha256 `dfe66881474897507a2efa1e147a145a03e8ba0eda2264319f6c660d4741439f` before == after) |
| lint | `cargo clippy --all-targets -- -D warnings` | **clean, zero warnings** |
| lint (newer) | `cargo +1.101.0 clippy --all-targets -- -D warnings` | **clean, zero warnings** |
| format | `cargo fmt --check` | **clean** |

[proved] The crate compiles warning-free on the declared MSRV (1.70), on
the stable toolchain, and on a much newer toolchain (1.101), with no
`unsafe` (`#![forbid(unsafe_code)]`) and with `missing_docs` enabled.

[proved] The `Cargo.lock` check is done by *moving the file aside*, running
the 1.70.0 build (which resolves dependencies fresh), then restoring the
original file and comparing digests — the lock file the crate ships with
is unchanged by the MSRV run.

[design] The crate depends on `honest-core` 0.1.2 and `receipt-ledger`
0.1.0 and nothing else, is edition 2021, and is marked `publish = false`
with a standalone `[workspace]` so it can never be pulled into a parent
workspace.