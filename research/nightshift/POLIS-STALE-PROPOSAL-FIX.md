# The stale-proposal co-signature hole — verified, fixed, published as `polis-tick0` 0.1.2

**Date:** 2026-12-31 (nightshift). **Author:** nightshift verification/fix worker.
**Status:** the defect named in `research/nightshift/LAW-SEDIMENTATION-REDESIGN.md` §1.2 as `[unverified]` is now **verified**, **fixed**, **re-gated**, **published**, and **pushed**. **The P2 kill was not re-tuned; the simulation logic was not touched.**
**Inputs:** `research/nightshift/LAW-SEDIMENTATION-REDESIGN.md` §1.2, §6; `.research-cache/rnd/polis-tick0/src/world.rs`; `.research-cache/rnd/polis-tick0/tests/negative_controls.rs`; `.research-cache/rnd/polis-tick0/tests/predictions.rs`; the published crates.io tarball `polis-tick0-0.1.2.crate`; the GitHub repo `SuperInstance/polis-tick0`.

**Labels.** `[measured]` = read off a real run, a real gate, or a real publication; `[inferred]` = my reading of a measured thing; `[design]` = a stipulation chosen here. Everything in this document is `[measured]` unless marked otherwise.

---

## 0. The finding in one line

**The fold's co-signature audit bound only the FIRST adoption.** `ProposeQuota` set a proposal token that nothing ever cleared, so a *later* adoption by a different agent, made against that same stale proposal, folded cleanly — with no co-signature of its own. The hole was real, it was reachable by a hand-written journal, and it is now closed by consuming the proposal token on the adoption it authorizes.

---

## 1. The hole, VERIFIED (not `[unverified]` any more)

### 1.1 What the source said

In `.research-cache/rnd/polis-tick0/src/world.rs`, the fold carries one proposal token:

```rust
let mut proposal: Option<(u64, usize)> = None;
```

`Kind::ProposeQuota(q)` sets it (`world.rs:556-559`, 0.1.1). `Kind::AdoptQuota(q)` checks it (`world.rs:560-570`, 0.1.1):

```rust
Kind::AdoptQuota(q) => {
    let adopter = actor_agent.expect("audited above");
    match proposal {
        Some((pq, proposer)) if pq == q && proposer != adopter => {}
        _ => return Err(FoldError::AdoptWithoutProposal { index }),
    }
    if accepted {
        w.rule = Some(q);
        w.adopted = Some((tick, q));
    }
}
```

**Nothing ever set `proposal = None`.** `[measured]` The audit therefore asked "is there a live proposal with this quota from a *different* agent?" — and the answer stayed `Yes` for the entire remaining journal. The co-signature was bound to the first adoption and to no other.

### 1.2 The tamper test, and what it did to the published 0.1.1

`c2_a_stale_proposal_cannot_be_re_adopted` (`tests/negative_controls.rs`) builds the smallest journal that exercises it:

| receipt | tick | actor | kind |
|---|---|---|---|
| 0 | 2 | `ada` | `propose-quota-2` |
| 1 | 3 | `brin` | `adopt-quota-2` — a **valid** co-signature |
| 2 | 50 | `cira` | `adopt-quota-2` — the **stale re-adoption**, no fresh proposal |

Run against the **unfixed** 0.1.1 code, the test failed — because the fold *accepted* the journal:

```
thread 'c2_a_stale_proposal_cannot_be_re_adopted' panicked at tests/negative_controls.rs:226:30:
a stale proposal must not authorize a second adoption: World { tick: 50, commons: 20, ...
  rule: Some(2), adopted: Some((50, 2)), ... }
```

`[measured]` **The defect demonstration.** The fold returned a world-state in which the tick-50 adoption by `cira` had *re-adopted* the rule (`adopted: Some((50, 2))`) on the strength of a co-signature given at tick 3 for a different act. The three receipts are the whole journal: no dispute, no fresh proposal, no second signature — and the fold said yes.

This is exactly what LAW-SEDIMENTATION-REDESIGN §1.2 flagged as `[inverified]` (`[inferred]` from the source; the ideator did not run it). **It runs, and it is a hole.**

### 1.3 Why it matters, and what it does NOT mean

The hole is a hole in the **anti-vacuity discipline**, not in the simulation. The published tick-0 protocol proposes and adopts at most once (`sim.rs::negotiate` returns early once `w.rule.is_some()`), so no run the simulator can produce is affected — `[measured]` every golden is byte-identical before and after the fix. The defect lives in the **fold's audit surface**: the fold is the artifact that is supposed to reject a hand-written or tampered journal, and on this shape it did not reject it. §6 of the ideation is explicit that this is precisely where sedimentation would need the audit to bite — an amendment act must consume the proposal token — so the hole sits directly in the path of the redesign.

**What the fix does not do.** It does not add the freshness window, the quorum, the cooling-off, or the entrenchment clause of ideation §6 A1–A5. Those are `polis-tick1` design stipulations. This was a one-line repair to a live defect in the published crate.

---

## 2. The fix

One statement, in the `Kind::AdoptQuota` arm of the fold (`.research-cache/rnd/polis-tick0/src/world.rs:568-581`):

```rust
if accepted {
    // The proposal is CONSUMED by the adoption it
    // authorizes: one proposal, one adoption. Without
    // this the token stays live for the rest of the
    // journal, and the co-signature audit binds only
    // the FIRST adoption — a later adoption by
    // another agent, against the stale proposal,
    // would fold cleanly bound to no co-signature of
    // its own. (Caught by the tamper test
    // `c2_a_stale_proposal_cannot_be_re_adopted`.)
    proposal = None;
    w.rule = Some(q);
    w.adopted = Some((tick, q));
}
```

**One proposal, one adoption.** The token is spent by the adoption it authorizes, so a second adoption needs a second proposal. `[measured]` The `FoldError::AdoptWithoutProposal` doc comment was widened to name the third way to hit it ("adopted against a proposal an earlier adoption already consumed"), so the error variant describes every route it now guards.

**Why inside `if accepted`?** `[design]` A refused adoption changes no world-state, so it spends nothing; the proposal remains available for a proper co-signed adoption. In practice the distinction is moot: the fold's verdict audit requires an `adopt-quota-*` receipt to carry `ACCEPT` (any other verdict is a `VerdictMismatch`), so a receipt that reaches this arm always has `accepted == true`. The `if` is a belt-and-braces, not a semantic choice.

### 2.1 The positive control — amendment-by-overwrite still works

A fix that simply forbade a second adoption would have closed the hole and broken the fold's (undocumented) amendment-by-overwrite semantics. The control proves it did not:

`c2_a_fresh_co_signed_pair_amends_after_a_first_adoption` (`tests/negative_controls.rs`) proposes and adopts quota 2 at ticks 2–3, then proposes and adopts **quota 3** at ticks 40–41 with its own fresh pair. It folds, and:

- `w.rule == Some(3)` — the later adoption overwrites the rule;
- `w.adopted == Some((41, 3))` — the later adoption is the recorded one.

`[measured]` **Amendment-by-overwrite is now properly co-signed per adoption.** Each adoption is bound to a proposal made for it; what is closed is the *stale* binding, not the *second* adoption. This is the §6 A2 requirement ("a consumed proposal token") discharged at the smallest possible scope.

---

## 3. The gates (real counts)

Run in `.research-cache/rnd/polis-tick0/`. **Every gate below was executed; none was skipped.**

| gate | result |
|---|---|
| `cargo test` (stable, rustc 1.99.1) | **59 passed, 0 failed** |
| `cargo +1.101.0 clippy --all-targets -- -D warnings` | **clean**, no warnings |
| `cargo clippy --all-targets -- -D warnings` (stable) | **clean**, no warnings |
| `cargo fmt --check` (stable) | **clean** |
| `cargo fmt --check` (+1.101.0) | **clean** |
| `cargo +1.70.0 test` (MSRV), `Cargo.lock` set aside | **59 passed, 0 failed** |

**Test count: 57 → 59.** `[measured]` The breakdown: 17 unit (`src/lib.rs`) + 6 `determinism` + 6 `golden` + **20** `negative_controls` (was 18) + 5 `predictions` + 3 `robustness` + 2 doctests = 59.

**Cargo.lock restored byte-identical.** `[measured]` `Cargo.lock` was moved to `Cargo.lock.aside` before the 1.70.0 run, and the regenerated lock was moved aside afterwards. Restored lock:

```
fd7fdc736f14a8499b58d0cc509d9381589fe6c687d3c766498a29fac60b739f  Cargo.lock
```

identical to the pre-run sha256. (The lock cargo 1.70.0 generated was itself byte-identical, so nothing was lost either way.)

### 3.1 No golden moved

**No golden was re-pinned.** `[measured]` The 6 golden tests (`the_journal_image_is_pinned`, `the_chain_root_is_pinned`, `the_action_histogram_is_pinned`, …) pass unchanged. That is expected and is itself a result: the fix changes the fold's *audit*, not the *world-state*, so every measured quantity of the standard run is bit-for-bit what it was. The simulation's own output is untouched — `src/sim.rs` was not edited at all.

### 3.2 The P2 tripwire is still armed, and P2 still FAILS as pre-registered

`[measured]` `tests/predictions.rs:226` still reads `assert!(!m.c, ...)` — the tripwire is armed and unchanged. The standard run still reports:

```
P2: build steps = 845, break steps = 295, up units = 845, down units = 910
P2: P2a (enough events) = true, P2b (magnitude asymmetry) = true, P2b factor-2 bar = true, P2c (break frequency) = false
P2 VERDICT: FAILS — killed by the pre-registered criterion P2c (breaks occur 295/845 = 0.34911242603550297x as often as builds, bar was 2x).
```

**0.349x — the same ratio as the pre-registered kill.** Nothing was re-tuned: the P2 constants, the trust rates, and the simulation's dispute/adopt logic are all untouched by this change.

---

## 4. Publication and repository

| item | value |
|---|---|
| crates.io version | **`polis-tick0` 0.1.2**, published 2026-12-31T08:21:36Z, `max_version = 0.1.2`, **not yanked** |
| packaged | `cargo package --allow-dirty` → 19 files, 171.4 KiB (49.5 KiB compressed), verified by cargo's own build |
| repo commit | **`8db9672fb7fd6aa642a54327478f6256968fd48c`** (`8db9672`) on `main` of `SuperInstance/polis-tick0` |
| push | `1abd406..8db9672  main -> main`; `git ls-remote` confirms `refs/heads/main = 8db9672fb7fd6aa642a54327478f6256968fd48c` |
| CI | run `52930678247`, **success**, 28 s — test / clippy / fmt all green |
| repo diff | `Cargo.lock`, `Cargo.toml`, `src/world.rs`, `tests/negative_controls.rs` — 76 insertions, 4 deletions |
| archive | the packaged `Cargo.toml.orig` was moved to `/home/proart/tmp-archive/Cargo.toml.orig` |

The repo was updated **from the published tarball**, not from the working copy: `polis-tick0-0.1.2.crate` was fetched from static.crates.io, unpacked to `/home/proart/repofix2/polis-tick0-0.1.2/`, and the four changed files were copied into `/home/proart/repofix2/polis-tick0-repo/`. `[measured]` The unpacked tarball was confirmed to carry the fix (`proposal = None;` at `src/world.rs:578`) and the new tamper test — so what is on crates.io and what is in the repo are the same artifact. Only the four files that actually changed were staged (`git add` with explicit paths, not `-A`).

`[design]` One note on the archive step: `/home/proart/tmp-archive/Cargo.toml.orig` already held an **unrelated** crate's manifest (`root-lattices` 0.1.2, from another task). Rather than destroy it, it was renamed to `Cargo.toml.orig.root-lattices-0.1.2` and the polis-tick0 manifest took the conventional name. Nothing was lost.

---

## 5. What this does not establish

- **It does not make the tick-0 protocol sediment.** §1.1–§1.4 of the ideation stand: disputes ≤ 1 and adoptions ≤ 1 are written into the simulator's control flow, and the law flips the commons from deficit to surplus so the conflict cannot recur. This fix makes the *audit* honest about a second adoption; it does not create one.
- **It does not implement ideation §6.** A1 (petition trigger), A3 (quorum), A4 (cooling-off), A5 (entrenchment) and the freshness window of A2 are `polis-tick1` design stipulations and remain unimplemented. Only the *consumed token* half of A2 is discharged, and only because it was a live defect.
- **It does not touch P2.** The kill stands at 0.349x with its tripwire armed.
- **It does not verify any claim about sedimentation.** It removes one way a tampered journal could have fooled a future reader of the record.

## 6. Provenance of the claim

The defect was flagged `[unverified]` in `LAW-SEDIMENTATION-REDESIGN.md` §1.2 by an ideator who read the source but did not run it. It is now `[measured]` in both directions: the unfixed fold **accepted** the stale re-adoption (the panic output in §1.2 is the receipt of that), and the fixed fold **rejects** it with `FoldError::AdoptWithoutProposal { index: 2 }`, while the fresh-pair positive control still folds. The tamper test is in the published crate and in the repository, so the claim is checkable by anyone holding the artifact.
