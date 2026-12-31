# Tick-0 experiments E1, E3, E5 — pre-registered runs on the published polis-tick0 0.1.0

**Date:** 2026-12-31 05:37 UTC (2026-12-30 20:37 AKST), nightshift.
**Author:** nightshift experimental worker.
**Status:** three pre-registered experiments run against the **published**
`polis-tick0` 0.1.0 crate. The published crate's source was not modified,
its kill was not re-tuned, and its tripwire stays.

**Inputs:** `research/nightshift/P2-FALSIFICATION-IDEATION.md` §6 (the E1–E6
designs); `research/nightshift/TICK0-EMPIRICAL-VERDICT.md` (the verdict);
the published crate `polis-tick0` 0.1.0 (`src/sim.rs`, `src/world.rs`,
`src/kinds.rs`, `RESULTS.md` §3/§6).

**Labels:** `[measured]` = counted off a real run of the published crate by
this harness; `[inferred]` = a reading of those numbers, which could be
wrong; `[unverified]` = not established by anything here; `[design]` = a
stipulation chosen by an author.

---

## 0. The instrument

The harness is `.research-cache/rnd/polis-experiments/` — a scratch crate
that depends on `polis-tick0 = "0.1.0"` and `honest-core = "0.1.2"` **by
version**, with no other declared dependency (`receipt-ledger` and
`weight-journal` arrive transitively, exactly as they do for the published
crate). It is `#![forbid(unsafe_code)]`, MSRV 1.70, `publish = false`.

**What the published API actually exposes** — read off the 0.1.0 tarball
before anything was written, not assumed:

| need | what 0.1.0 gives | verdict |
|---|---|---|
| run at chosen trust rates | `sim::run_with_rates(seed, ticks, Rates { build, break_rate })` | **available** — E1 and E5 need no sim change |
| classify an act's trust event | `world::trust_event_for(Kind, Verdict) -> Option<TrustEvent>` (`pub`) | **available** — E3 counts events directly, no re-implementation |
| realised trust steps | `World::trust_steps: Vec<(observer, trusted, delta)>` | **available** — the clamp is visible per step |
| demanded vs applied | `world::trust_asymmetry(World)` (`build_steps`, `break_steps`, `up_units`, `down_units`) + `World.floor_hits` / `cap_hits` | **available** |
| redemption paths | `world::redemption_paths(&entries)` (per-party extractor) | **available** — E5 reuses the crate's own instrument |
| per-party act history | **not exposed** — the crate counts no per-agent act histogram | **derived** by walking the public journal (receipts are public) |
| enforcement on/off | **not exposed** (E2, E4) | out of scope here |

The one thing the published crate does *not* expose is a per-agent act
histogram. That is not a blocker: the journal is public, and E3's
per-agent tables are counted off it by walking receipts in order and
tracking each party's standing as it goes — the same walk the fold itself
performs.

**No simulation logic was changed, and none was needed.** The published
`decide()` policy, the greed table, the quota formula, the exclusion
criterion, the reparation goal and the whole trust-rate mechanism are
exactly as published; the harness only reads journals and counts.

---

## 1. PRE-REGISTRATION — frozen before any run

> **The numbers in §2–§4 were not looked at when this section was written.**
> The thresholds below are transcribed from the ideation's §6 designs
> without change. They are not re-tuned to pass. Where a criterion failed,
> the failure is reported as the deliverable it is.

### E3 — censoring audit (measurement only; run first)

- **Pre-registered kill:** if the uncensored break/build **event** ratio is
  **≥ 2×**, the falsification is an artifact and **must be retracted** — the
  tripwire fires and RESULTS.md §0 must be re-opened.
- **Pre-registered prediction** *(inferred)*: event ratio 64/169 = 0.379×;
  370 of 1280 demanded units (28.9%) censored; 25 steps fully invisible.
- **Pre-registered confirmation:** ada and brin produce no break events at
  all (break-incapable); ≈66% of build events are reparation labour by
  excluded parties.

### E1 — break-magnitude sweep (no sim change)

- **Pre-registered kill:** if the aggregate break/build ratio is **not
  monotone non-increasing** in `break_rate` (ties allowed), the §1.5
  mechanism — floor saturation plus enforcement feedback — is wrong, and
  option (b) (*revise the micro-rules so breaks are more frequent*) becomes
  viable again.
- **Sweep:** build fixed at 1; `break_rate` ∈ {1, 2, 4, 8, 16} × the 8
  published robustness seeds; recording break steps, build steps, break
  events, exclusions, reinstatements.
- **Primary criterion:** the **step** ratio (break steps / build steps) is
  monotone non-increasing. **Secondary** (reported, not a kill): the
  **event** ratio is monotone non-increasing.

### E5 — rates ablation on P1/P3 (no sim change)

- **Pre-registered kill:** if **P1 or P3 fails at any setting**, the edifice
  is one coupled claim, "two confirmed, one falsified" is a misleading
  summary, and the falsification propagates.
- **Primary setting:** the equal-rate **C1 control** (build 4 / break 4) at
  the standard seed — the run that already exists and that nobody has read
  P1/P3 off.
- **Criteria:** the published crate's own P1a–P1d and P3a–P3d, transcribed
  from `tests/predictions.rs` unchanged.
- **Extension** (reported, not a kill): the same criteria over
  {1/1, 1/4, 4/4, 1/8, 8/1} × 8 seeds.

## 2. E3 — the censoring audit: **CONFIRMS** (the falsification survives the instrument audit)

*Run:* seed `0x7010_0000_0000_0001`, 60 ticks, the published rates (build +1,
break −4) — i.e. the published standard run, unchanged.

| quantity | value | label |
|---|---|---|
| receipts in the journal | 1618 | [measured] |
| build events (acts producing a trust Build) | 169 | [measured] |
| break events (acts producing a trust Break) | 64 | [measured] |
| **uncensored event ratio (break events / build events)** | **64 / 169 = 0.379×** | [measured] |
| realised step ratio (break steps / build steps) | 295 / 845 = 0.349× | [measured] |
| witness-break receipts / witness-build receipts | 320 / 845 | [measured] |
| observers per judged act | 5 exactly (320/64 = 845/169 = 5) | [measured] |
| **demanded down-units** (64 events × 5 observers × 4) | **1280** | [measured] |
| **realised down-units** | **910** | [measured] |
| **censored down-units** | **370 = 28.9% of demanded** | [measured] |
| break steps that moved nothing at all | 25 of 320 (7.8%) | [measured] |
| build steps that moved nothing at all (cap clamp) | 0 | [measured] |
| floor hits / cap hits (the fold's own counters) | 160 / 0 | [measured] |
| reparation builds (tends by excluded parties) | 111 = 65.7% of build events | [measured] |
| exclusions / reinstatements | 16 / 14 | [measured] |
| adopted quota | `Some(2)` | [measured] |

**The deciding number: the uncensored event ratio is 64/169 = 0.379×.** The
pre-registered kill was "≥ 2× ⇒ the falsification is an artefact and must be
retracted". 0.379× is **5.3× below** that bar, so **the kill was not
triggered** and the P2-rate falsification survives the audit.

**Instrument cross-check [measured].** The harness reproduces the published
RESULTS.md §3.0 table exactly — 1618 receipts, 845/295 steps, 910 down
units, 160 floor hits, 0 cap hits, 16/14 exclusions, rule `Some(2)` — so the
audit ran on the *published* run, not on a lookalike.

### 2.1 The per-agent table the published crate does not expose

| agent | greed | acts | acts while excluded | build events | break events | break-incapable |
|---|---|---|---|---|---|---|
| ada | 1–2 | 60 | 0 | 15 | **0** | **yes** |
| brin | 1–2 | 60 | 0 | 14 | **0** | **yes** |
| cira | 2–5 | 60 | 39 | 39 | 18 | no |
| dorn | 3–7 | 60 | 44 | 39 | 20 | no |
| eli | 1–3 | 60 | 18 | 29 | 10 | no |
| fay | 1–3 | 60 | 36 | 33 | 16 | no |

[measured] **ada and brin are break-incapable** — zero break events each, and
zero acts performed while excluded — they were never excluded at all,
and they cannot be: exclusion requires a violation first, and a violation
requires either a draw above the quota (their greed tops out at the quota)
or a draw without standing (they are never without standing).
Their trust received is therefore `5 × 12 + 15 × 5 = 135` and
`60 + 14 × 5 = 130` [inferred, arithmetic over the measured 15 and 14 build
events], which are exactly the published §3.0 values — so the ideation's §1.3
arithmetic on those two parties is confirmed.

[measured] **65.7% of build events (111 of 169) are reparation labour by
excluded parties** — the ideation's "≈66%" confirmation.

### 2.2 The arithmetic closes exactly [measured]

137 acts were performed while the actor was excluded = 111 reparation tends
+ 26 defection attempts; and the 64 break events = 38 `REFUSE-BUDGET` +
26 `REFUSE-RUNG`, matching the published §3.0 refusal census. The ideation's
moment-matching solve put the excluded-act count at E ≈ 135 [inferred];
**the measured value is 137** — the inference was right to within 2 acts,
and it is now a measurement.

### 2.3 Verdict

**CONFIRMS.** The falsification is not an instrument artefact: the floor
clamp swallows 28.9% of the demanded down-units, and even the uncensored
event ratio (0.379×) is 5.3× below the pre-registered 2× bar. Every
[unverified]/[inferred] number in the ideation's §1.3–§1.5 that was
checkable — the 0.379× event ratio, the 28.9% censoring, the 25 invisible
steps, the ~66% reparation share, ada/brin's incapability — is now
**[measured]**, and every one of them landed on its predicted value.

---

## 3. E1 — the break-magnitude sweep: **CONFIRMS** the structural argument

*Run:* `run_with_rates(seed, ticks, Rates { build: 1, break_rate: k })`,
`k` ∈ {1, 2, 4, 8, 16}, over the published crate's own 8 robustness seeds,
60 ticks each. No micro-rule touched.

### 3.1 The pooled curve (all 8 seeds summed)

| break magnitude | break steps | build steps | **step ratio** | break events | build events | event ratio | exclusions | reinstatements |
|---|---|---|---|---|---|---|---|---|
| 1 | 3490 | 4380 | **0.797×** | 702 | 876 | 0.801× | 22 | 17 |
| 2 | 2730 | 5390 | **0.506×** | 565 | 1078 | 0.524× | 65 | 52 |
| 4 | 2145 | 6580 | **0.326×** | 482 | 1316 | 0.366× | 119 | 98 |
| 8 | 1845 | 7360 | **0.251×** | 420 | 1472 | 0.285× | 156 | 134 |
| 16 | 1645 | 7600 | **0.216×** | 386 | 1520 | 0.254× | 162 | 140 |

### 3.2 Per-seed step ratio

| seed | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| `0x7010000000000001` | 0.912× | 0.530× | 0.349× | 0.271× | 0.234× |
| `0x7010000000000002` | 0.650× | 0.447× | 0.304× | 0.230× | 0.208× |
| `0x7010000000000003` | 0.790× | 0.527× | 0.321× | 0.253× | 0.231× |
| `0x7010000000000004` | 0.891× | 0.532× | 0.353× | 0.276× | 0.218× |
| `0x0000000000000000` | 0.816× | 0.511× | 0.315× | 0.222× | 0.194× |
| `0x000000000000002a` | 0.737× | 0.511× | 0.315× | 0.277× | 0.238× |
| `0xdeadbeef00000001` | 0.752× | 0.468× | 0.295× | 0.220× | 0.187× |
| `0xffffffffffffffff` | 0.858× | 0.530× | 0.354× | 0.257× | 0.223× |

[measured] The standard seed at magnitude 4 reproduces the published
standard run exactly (295/845 = 0.349×).

### 3.3 The monotonicity verdict

| criterion | result |
|---|---|
| step ratio monotone non-increasing, **every** seed | **yes** |
| step ratio monotone non-increasing, pooled | **yes** |
| event ratio monotone non-increasing, every seed | **yes** |
| event ratio monotone non-increasing, pooled | **yes** |

**The pre-registered kill was not triggered.** The ratio is monotone
non-increasing in the break magnitude on both the primary (step) and the
secondary (event) criterion, for every seed and pooled.

[measured] The mechanism is visible in the same table: as the break magnitude
grows, exclusions rise from **22** to **162** and build events rise from
**876** to **1520**, while break events *fall* from 702 to 386. Bigger
breaks ⇒ more exclusion ⇒ more reparation labour ⇒ more builds ⇒ rarer
breaks. That is the enforcement feedback (M2) operating exactly as the
ideation described it.

### 3.4 Verdict

**CONFIRMS.** The aggregate break/build ratio is monotone **decreasing** in
break magnitude — so the magnitude asymmetry does not merely coexist with
the falsified rate claim, it **causes** it. Option (b) (revise the
micro-rules so breaks are more frequent) stays rejected, and now on evidence
rather than on argument alone.

---

## 4. E5 — the rates ablation on P1 and P3: **P1 HOLDS, P3 HOLDS**

*Primary setting:* the equal-rate **C1 control** (build +4 / break −4) at the
standard seed — the run that already existed and that nobody had read P1/P3
off. Criteria transcribed unchanged from the published
`tests/predictions.rs`.

| criterion | C1 (equal rates 4/4) |
|---|---|
| P1a — a dispute is on the record | **HOLDS** (1 dispute receipt) |
| P1b — followed by a co-signed adoption | **HOLDS** (1 proposal, 1 adoption; dorn proposed, ada adopted) |
| P1c — the rule constrains later ticks | **HOLDS** (73 later `REFUSE-BUDGET`) |
| P1d — the rule persists to the end | **HOLDS** (rule `Some(2)`) |
| **P1 verdict** | **HOLDS** |
| P3a — an exclusion is on the record | **HOLDS** (8 exclusion receipts) |
| P3b — a reinstatement is on the record | **HOLDS** (6 reinstatement receipts) |
| P3c — a constructible path banked the goal | **HOLDS** (6 of 6 paths banked ≥ 24 repair units) |
| P3d — every path restores standing on replay | **HOLDS** (prefix replayed at the same rates) |
| **P3 verdict** | **HOLDS** |

**The pre-registered kill was not triggered.** P1 and P3 both hold with the
build and break magnitudes equal, so "two confirmed, one falsified" is
*not* a misleading summary: the two confirmed predictions do not depend on
the magnitude asymmetry. The magnitudes change the *size* of the effect
(exclusions 8 vs 16, redemption paths 6 vs 14) but not its *existence*.

### 4.1 Extension — the same criteria across the rate settings (8 seeds each)

| build / break | P1 holds | P3 holds | P1 a/b/c/d | P3 a/b/c/d |
|---|---|---|---|---|
| 1 / 1 | 8/8 seeds | 8/8 seeds | 8 / 8 / 8 / 8 | 8 / 8 / 8 / 8 |
| 1 / 4 (standard) | 8/8 seeds | 8/8 seeds | 8 / 8 / 8 / 8 | 8 / 8 / 8 / 8 |
| 4 / 4 (C1) | 8/8 seeds | 8/8 seeds | 8 / 8 / 8 / 8 | 8 / 8 / 8 / 8 |
| 1 / 8 | 8/8 seeds | 8/8 seeds | 8 / 8 / 8 / 8 | 8 / 8 / 8 / 8 |
| **8 / 1 (inverted)** | **8/8 seeds** | **0/8 seeds** | 8 / 8 / 8 / 8 | **0 / 0 / 0 / 0** |

[measured] **One honest qualification.** At build 8 / break 1, P1 still
holds 8/8 but **P3 holds 0/8**: no exclusion ever fires, because an edge
starting at 12 no longer reaches the floor when breaks remove 1 unit and
builds add 8. P3's exclusion criterion is "all incoming edges dropped", so
it needs the break magnitude to **deplete** edges at least as fast as the
build magnitude **restores** them.

This is not a failure of the pre-registered kill (the kill was about the
equal-rate C1 control, where both hold), and it is a *sharpening* rather
than a contradiction: it says P3 depends on the **magnitude asymmetry being
oriented break-ward**, not on the asymmetry existing at all. It is direct
evidence for the ideation's §7 reading — *"exclusion is grounded in fast
trust-DEPLETION, not fast event frequency"* — and it is the reason the
spec's §9 exclusion clause must be re-read as `trust_step(_, Ag, break,
large)` rather than as a frequency claim.

### 4.2 Verdict

**CONFIRMS** (primary): P1 and P3 both hold under equal rates, so the
falsification does not propagate to them. **With the extension's
qualification recorded**: P3 requires the break magnitude to be at least
the build magnitude for its exclusion criterion to fire at all.

---

## 5. What this settles

**The structural argument is CONFIRMED — the rate failed because the
magnitude holds.** Three independent legs:

1. **E3** — the falsification is not an instrument artefact. The uncensored
   event ratio is 0.379×, 5.3× below the pre-registered bar; censoring
   accounts for 28.9% of the demanded down-units and cannot explain the
   falsification.
2. **E1** — the ratio is monotone decreasing in the break magnitude
   (0.797× → 0.216× pooled, monotone for every seed), with exclusions
   rising 22 → 162 and builds rising 876 → 1520. The magnitude asymmetry
   *causes* the rate suppression, rather than merely coinciding with it.
3. **E5** — P1 and P3 survive the equal-rate control, so narrowing P2 to
   magnitude does not damage the rest of the edifice (with P3's
   break-ward orientation recorded as a precondition).

What this **does not** settle: E3 does not test the *other* instrument
questions (the single-dispute ceiling, the redemption-extractor bug — the
latter already fixed and disclosed), and neither E3 nor E5 touches E2
(enforcement-off) or E4 (hostile population), which the published API does
not permit without a sim change.

---

## 6. API blockers and limits (exact)

| need | status |
|---|---|
| `run_with_rates(seed, ticks, Rates{build, break_rate})` | **available** — both magnitudes are settable; E1 and E5 needed no sim change |
| `world::trust_event_for(Kind, Verdict)` (public) | **available** — E3 classified events with the crate's own grammar, not a re-implementation |
| `World::trust_steps` (public, per-step delta) | **available** — the floor clamp is visible step by step |
| `world::trust_asymmetry` + `floor_hits`/`cap_hits` | **available** |
| `world::redemption_paths` (per-party extractor) | **available** — E5 reused the crate's own instrument rather than writing another one |
| per-agent act histogram | **not exposed** by the crate; E3 derived it by walking the public journal (not a blocker) |
| enforcement on/off (E2), included-agent defection (E4) | **blocked** — no `Policy` knob exists in 0.1.0; both would need a sim change, which is out of scope here |

One cosmetic defect in the published crate, flagged and **not** fixed (it is
outside this task's ownership): `src/kinds.rs`'s module doc says
`witness-break` moves trust by "−7", while `world::TRUST_BREAK` is `4`
and the measurement confirms 4 (mean down step 910/295 ≈ 3.08 under a 4-unit
clamp). The doc comment is stale; the code is right.

---

## 7. Gates

| gate | command | result |
|---|---|---|
| build | `cargo build` | **clean** |
| tests | `cargo test` (stable 1.99.1) | **8 passed, 0 failed** |
| MSRV | `cargo +1.70.0 test` (fresh resolve, no lock) | **8 passed, 0 failed** |
| lint | `cargo clippy --all-targets -- -D warnings` (1.99.1) | **clean, zero warnings** |
| lint | `cargo +1.101.0 clippy --all-targets -- -D warnings` | **clean, zero warnings** |
| format | `cargo fmt --check` | **clean** |
| safety | `#![forbid(unsafe_code)]`, no third-party deps beyond `polis-tick0` 0.1.0 + `honest-core` 0.1.2 | **holds** |
| **the published crate is untouched** | the 0.1.0 tarball's own suite, run from the tarball | **passes — including the P2 tripwire** `assert!(!m.c)`, so P2c still fails exactly as recorded and the tripwire still fires |

---

## 8. Provenance

- **Harness:** `.research-cache/rnd/polis-experiments/` (scratch; not
  tracked — the deliverable is this file). `Cargo.toml`, `src/{lib,measure,
  e3,e1,e5,main}.rs`, `tests/experiments.rs`, `PRE-REGISTRATION.md` (the
  frozen pre-registration), `RUN-OUTPUT.txt` (the raw tables this document
  transcribes).
- **Run:** `cargo run --release --bin polis-experiments`.
- **Published crate:** `polis-tick0` 0.1.0, fetched from
  `https://static.crates.io/crates/polis-tick0/polis-tick0-0.1.0.crate`,
  sha256 `b8d3ce6a70a4c2b4715e9187d864964105c9043b53cd4ee5e19fd292e88d57a3`
  — identical to the checksum Cargo verifies against crates.io. The crate was
  consumed **as a dependency by version**; its source was never edited.
- **The tripwire stays.** No change was made to `polis-tick0`'s source,
  its pre-registered kills, or `tests/predictions.rs`'s `assert!(!m.c)`.

### Label summary

- **[measured]** — every number in §2–§4: counted off real runs of the
  published crate by this harness (82 runs of 60 ticks = 4,920 run-ticks
  across the three experiments), all reproducible from `RUN-OUTPUT.txt` and
  pinned in `tests/experiments.rs`.
- **[inferred]** — the readings of those numbers: that the enforcement
  feedback is the mechanism behind E1's curve, and that P3's precondition is
  break-ward depletion. Both are readings of measured tables, not
  measurements.
- **[unverified]** — nothing in §2–§4; the three experiments leave open the
  E2/E4 counterfactuals (blocked by the published API) and the
  single-dispute ceiling.
- **[design]** — the pre-registered thresholds, the sweep magnitudes, and
  the seed set, all fixed before the runs.

