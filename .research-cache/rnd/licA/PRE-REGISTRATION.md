# PRE-REGISTRATION — LICENSE HYGIENE BATCH A

Date frozen: 2027-01-01 (session clock 2026-12-31 AKST). Lane: licA.
Worktree: `/home/proart/tmp/wt-grok5-licA`. Branch: `grok/grok5-licA-refine-20270101`.
Base: `67eade7b06c2994b278222ccc95fc8837a12c889`. Main checkout stays on `main`.

This document is frozen **before the first cargo test**. Kills below are not
re-tuned after any measurement. No new scientific kills are added. Existing
crate suites, goldens, and campaign counters are the drift detectors.

Evidence labels used after freeze: `[measured]`, `[verified-by-fetch]`,
`[inferred]`, `[design]`. Two-number law: every rate prints its denominator.

## 1. Scope (frozen)

Five published crates ship `license = "MIT OR Apache-2.0"` and zero crate
license texts (hygiene sweep F1). Behavior-preserving packaging patches:

| crate | published | candidate |
|---|---|---|
| bvh-canon | 0.1.0 | 0.1.1 |
| clipspan | 0.1.1 | 0.1.2 |
| cyclotomic-exact | 0.1.1 | 0.1.2 |
| motion-replay-cert | 0.1.0 | 0.1.1 |
| pose-band-cert | 0.1.0 | 0.1.1 |

Sources: vendored published tarballs
`.research-cache/rnd/night-reverify/crates/<name>-<ver>/`, confirmed
byte-identical to worktree copies excluding `Cargo.toml.orig` and
`.cargo_vcs_info.json` (bvh-canon 33/33, clipspan 45/45, cyclotomic-exact
15/15, motion-replay-cert 21/21, pose-band-cert 33/33) `[measured]`.
Tarballs also downloaded from `static.crates.io` with User-Agent
`nightshift-ledger`. Working trees exclude `Cargo.toml.orig` and
`.cargo_vcs_info.json`.

Per crate, allowed edits only:

1. Add `LICENSE-MIT` and `LICENSE-APACHE`, copied from
   `breakthroughs/rnd/bitplane-ternary/` (sha256 MIT
   `127bd8850018774deb983cf891a4fc544c7232d537e86facd1addec921f80200`,
   Apache `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`).
   Copyright line: `Copyright (c) 2026 Casey DiGennaro / SuperInstance`.
2. Keep the `license` field as `MIT OR Apache-2.0`.
3. Add a README License section only if missing. Present already:
   bvh-canon `## Licence`, clipspan `## Licence`, motion-replay-cert
   `## Licence`, pose-band-cert `## Licence`. Missing: cyclotomic-exact.
   The new section carries no rust fence, so doctest counts stay put.
4. Fix stale present-tense "not published" / `publish = false` prose in
   shipped RESULTS (and shipped CHANGELOG/NOTES that make the same claim)
   to publication truth. Historical fetch-date measurements stay, with a
   subsequent-publication sentence. Named F2 lines: cyclotomic-exact
   `RESULTS.md:6` and `:33`. Also in this batch: bvh-canon
   `RESULTS-L1.md:211` (historical crates.io 404); clipspan
   `CHANGELOG.md:3`, `NOTES.md:110`, `RESULTS-L5.md:219` and `:300`;
   motion-replay-cert `RESULTS-L3.md:3`, `:192`, `:197`.
5. Bump the crate version in `Cargo.toml` and the matching `Cargo.lock`
   package version so `--locked` still resolves.
6. If published source has fmt or clippy 1.101 drift, repair
   behavior-preservingly and disclose in RESULTS (determinism-cert 0.1.4
   precedent). Pinned tests and goldens discriminate any behavior change.

Forbidden: behavior change; new tests or doctests; new dependencies;
third-party crates; `unsafe`; changing the license field; committing
`Cargo.toml.orig` or `.cargo_vcs_info.json`; committing `target/`;
publishing; pushing main; force-push; delete.

clipspan's published `tools/__pycache__/ground_truth.cpython-314.pyc` stays.
bvh-canon's published tarball has no `fixtures/` even though README cites
`fixtures/LICENSES.md`; that gap is pre-existing and out of scope.

## 2. House law (frozen)

- Zero third-party deps; compose OUR crates by published registry version.
- `#![forbid(unsafe_code)]` stays.
- MSRV inherits composed organs; all five declare `rust-version = "1.70"`.
- Goldens from real runs; this patch does not regenerate goldens.
- README outsider-voiced; crates that already `include_str` README keep
  that. No new doctest is added.
- LICENSE-MIT + LICENSE-APACHE ship.
- Do not publish. Root gates and publishes.

## 3. Kills (frozen; none new)

This lane adds **no new scientific kill**. Existing suites are the drift
detectors. After the packaging patch, a crate is killed (NOT-READY, do not
claim READY) if any of the following holds:

| id | kill | denominator |
|---|---|---|
| K1 | any existing test fails on stable or MSRV | failed / tests run |
| K2 | stable or MSRV passed-count differs from the measured published baseline | after / baseline |
| K3 | a pinned golden digest or byte comparison fails | failed goldens / golden tests |
| K4 | `cargo +1.101.0 clippy --all-targets -- -D warnings` fails after any disclosed fmt/clippy repair | warnings / targets |
| K5 | `cargo fmt --check` fails after any disclosed repair | files dirty / files checked |
| K6 | `license` field is not `MIT OR Apache-2.0` | crates with field changed / 5 |
| K7 | `LICENSE-MIT` or `LICENSE-APACHE` missing, or hashes differ from the frozen texts | missing or mismatched / 10 files |
| K8 | a `src/` change that is not a disclosed fmt/clippy repair | behavior-risk files / src files |
| K9 | a new test or doctest is added | added tests / baseline tests |
| K10 | `Cargo.toml.orig` or `.cargo_vcs_info.json` is in the committed tree | reserved files present / 2 per crate |
| K11 | a third-party dependency appears | third-party deps / crate |
| K12 | a blast-radius sample consumer fails, or its test count differs from that consumer's published baseline | failed / tests run |

Existing crate-internal kills (pose-band-cert A1–A5, motion-replay-cert
REFUSE-INCONSISTENT, clipspan containment, cyclotomic overflow typing,
bvh-canon independent-reader diffs) stay as published. They are not
re-tuned.

## 4. Baseline measurement (after this freeze, before any patch)

Published RESULTS self-reports are **not** the baseline. After this file
is hashed, unmodified published sources are copied to
`/home/proart/tmp/licA-baseline/<crate>/` and measured:

```
cargo test --locked
cargo +1.70.0 test --locked
```

The measured passed counts become the K2 denominators. Self-reports
recorded here only as expected ranges, not as kills:

| crate | RESULTS self-report | source `#[test]` count (integration + lib unit) |
|---|---|---|
| bvh-canon | 33 passed | 32 integration; lib has a `no_run` example |
| clipspan | RESULTS-L5 (0.1.0-era): 55 tests + 1 doctest | 68 integration (includes 13 stamp tests added in 0.1.1) |
| cyclotomic-exact | 29 (21 lib + 1 golden + 7 property) | 21 lib + 8 integration |
| motion-replay-cert | 36 integration + 4 doctests | 36 integration |
| pose-band-cert | 35 including 2 doc | 33 integration |

fmt/clippy on unmodified sources may be recorded after freeze as
pre-existing drift. That measurement is disclosure, not a kill.

## 5. MSRV lock procedure (frozen)

All five published `Cargo.lock` files are lockfile version 3, which cargo
1.70 can read `[measured]`. Procedure:

1. Run `cargo +1.70.0 test --locked`.
2. If cargo 1.70 cannot read the lock: record sha256 of `Cargo.lock`,
   move it aside to `Cargo.lock.aside`, run `cargo +1.70.0 test`, restore
   `Cargo.lock` byte-identical, and verify the sha256 matches.
3. If `--locked` succeeds, the lock is not moved.

Parent workspace lock is not used; each crate is gated in its own tree.

## 6. Gates after patch (frozen)

Each crate, in its worktree directory:

```
cargo test --locked
cargo +1.70.0 test --locked
cargo +1.101.0 clippy --all-targets -- -D warnings
cargo fmt --check
```

Counts must match the measured published baseline (K2).

## 7. Blast radius (frozen)

Scratch copies only, under `/home/proart/tmp/licA-blast/`. Never edit
estate trees. `[patch.crates-io]` points at the patched crate. Exact pins
in a scratch consumer are bumped so the patch can resolve.

crates.io reverse dependencies `[verified-by-fetch]`:

| crate | reverse deps |
|---|---|
| bvh-canon | 2/2: pose-band-cert 0.1.0, clipspan 0.1.1 |
| clipspan | 0/0 |
| cyclotomic-exact | 1/1: udg-verifier 0.1.1 (`cyclotomic-exact` version `0.1.0`) |
| motion-replay-cert | 2/2: pose-band-cert 0.1.0, clipspan 0.1.1 |
| pose-band-cert | 1/1: clipspan 0.1.1 |

In-tree exact pins: `breakthroughs/rnd/engine-drift/Cargo.toml` pins
`bvh-canon = "=0.1.0"` and `motion-replay-cert = "=0.1.0"`. Those pins do
not pick a patch version unless the scratch pin is bumped.

One sample consumer per crate where consumers exist:

| patched crate | sample consumer |
|---|---|
| bvh-canon 0.1.1 | pose-band-cert 0.1.0 (scratch) |
| clipspan 0.1.2 | none on crates.io (0/0); disclose |
| cyclotomic-exact 0.1.2 | udg-verifier 0.1.1 (scratch) |
| motion-replay-cert 0.1.1 | pose-band-cert 0.1.0 (scratch) |
| pose-band-cert 0.1.1 | clipspan 0.1.1 (scratch) |

clipspan is the pose-band-cert chain consumer. motion-replay-cert
consumers include pose-band-cert and clipspan; the pose-band-cert sample
covers the named motion-replay-cert consumer. A second motion-replay-cert
sample (clipspan or drift-harness) may be run if the first is green; it
is not required to invent a consumer for clipspan.

Consumer gates: `cargo test --locked` on stable. Consumer MSRV is
recorded when the consumer declares 1.70.

## 8. Commit and push (frozen)

- One commit per crate on `grok/grok5-licA-refine-20270101`.
- Force-add gitignored `.research-cache` paths. Do not stage `target/`.
- Author: nightshift `<nightshift@localhost>`. Do not update git config.
- Push the grok branch only. Never main. Never force. Never delete.
- Append `.research-cache/grok-reports/PUSHES.md`.
- Do not publish.
- Report: `/home/proart/tmp/grok5-licA-report.md`.

## 9. What stayed [design]

- No crate API, digest, golden, or campaign threshold changes.
- No dependency version bumps except the crate's own version.
- No new scientific measurement.
- Publication itself stays with root.
