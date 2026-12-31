# POLIS-TICK1 — P1-S EXPERIMENT VERDICT (2026-12-31)

**Result: P1-S HOLDS on the frozen kill.** Root independently re-ran the crate and
confirmed every number grok2 recorded in RESULTS.md before publication.

## The frozen kill (RESULTS.md §0, never re-tuned)
P1-S is falsified only if the standard seed fails any of S1–S3 **and** at least 2 of
the 8 robustness seeds fail. S1 ≥2 disputes with ≥1 under law; S2 ≥2 co-signed
adoptions each answering a distinct later dispute; S3 ≥2 distinct quotas with each
adopted layer load-bearing under the ablation fold.

## Standard run [measured]
Seed 0x7010_0000_0000_0001, 120 ticks, declining envelope, multiplier 3, Binding::Min.
- disputes 43, under law 42, co-signed adoptions 43, distinct quotas 4, load-bearing 43.
- quota sequence 4,4 then eight 3s, fifteen 2s, eighteen 1s; final binding quota 1.
- S1/S2/S3/S4 all true. **Robustness failures 0/8.**

## Controls [measured]
- C0: published tick-0 unmodified = 1 dispute, 1 rule (Some(2)).
- C1: constant-6 mult-2 = 1 dispute, 1 layer (non-stationary medium still needed for a 2nd layer).
- C2 designer-authorship: stationary base-2 → 1 layer / distinct 1 vs treatment 43 / distinct 4.
  **Does not match → weak-emergence downgrade NOT triggered.** The declining envelope is
  load-bearing, but it remains a designer stipulation, not an emergent fact.
- C2-schedule: Medium::Scheduled distinct-quota count matches treatment (4=4) but depth
  27≠43. A weak-emergence NOTE (cadence reachable from schedule alone), not a kill.
- C3: Min ≡ Latest on this never-rising sequence (finding, not a kill).
- C4: tick-0 single-adoption ablation re-fold FAILS (receipt 29 Refuse Budget) → instrument valid.
- C5: multiplier sweep {2,3,4} → layers 20/43/75, non-decreasing (rate-constant claim supported on this seed).

## Honest limits
43 layers ≠ 43 distinct laws — mostly re-ratification; sedimentation depth is 4.
5 of 6 agents ended excluded. One standard seed + 8 robustness seeds is not a medium sweep.
The hold is a JOINT claim: recurrence of conflict is seeded (declining envelope); conversion
of conflict into a co-signed layer is constitutional. Not re-typed as purely constitutional.

## Gate (root-verified)
26/26 tests stable + 1.70; Cargo.lock byte-identical ec9dc7560d19798d456f8d81986a761215b17bbf52b22bc7fc76e25d4c982f4d;
clippy 1.99.1 + 1.101 clean; fmt clean. Composes honest-core 0.1.2 + receipt-ledger 0.1.0;
polis-tick0 0.1.2 test-only.

## Publish defect found + fixed
A path-only dev-dependency (polis-tick0 = { path = "../polis-tick0" }) is STRIPPED by
cargo package — the published tarball had an empty [dev-dependencies], so C0/C4 controls
would not compile in CI on the published snapshot. Fixed with the registry-version+path
pattern (version = "0.1.2", path = "../polis-tick0"): publish resolves 0.1.2 from crates.io,
local dev uses the path. Cargo.lock unchanged. General lesson for any crate with a local
path dev-dep used by tests.

Published crates.io 0.1.0; repo SuperInstance/polis-tick1 from tarball + CI + topics.
Contrast with tick-0: P2 rate-asymmetry was FALSIFIED there; P1-S sedimentation HOLDS here.
