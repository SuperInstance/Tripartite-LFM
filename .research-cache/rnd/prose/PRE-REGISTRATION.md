# PRE-REGISTRATION — PROSE HYGIENE BATCH (F2)

Date frozen: 2027-01-01 (session clock 2026-12-31 AKST). Lane: prose.
Worktree: `/home/proart/tmp/wt-grok5-prose`. Branch: `grok/grok5-prose-refine-20270101`.
Base: `7d0a7fe80a7ed3be2a8380860e05878a506de99b`. Main checkout stays on `main`.

This document is frozen **before the first cargo test**. Kills below are not
re-tuned after any measurement. No new scientific kills are added. Existing
crate suites, goldens, and campaign counters are the drift detectors.

Evidence labels used after freeze: `[measured]`, `[verified-by-fetch]`,
`[inferred]`, `[design]`. Two-number law: every rate prints its denominator.

## 1. Scope (frozen)

Four published crates ship present-tense "not published" / `publish = false`
prose in shipped RESULTS while the crate is live on crates.io (hygiene sweep
F2). Behavior-preserving prose patches:

| crate | published | candidate | declared MSRV |
|---|---|---|---|
| continued-fractions | 0.1.1 | 0.1.2 | 1.70 |
| exact-units | 0.1.2 | 0.1.3 | 1.79 |
| lean-trust-scan | 0.1.6 | 0.1.7 | 1.70 |
| verdict-log | 0.1.4 | 0.1.5 | 1.85 |

Sources: vendored published tarballs
`.research-cache/rnd/night-reverify/crates/<name>-<ver>/`, confirmed
byte-identical to worktree copies and to freshly extracted
`static.crates.io` tarballs, excluding `Cargo.toml.orig` and
`.cargo_vcs_info.json` (continued-fractions 18/18, exact-units 16/16,
lean-trust-scan 52/52, verdict-log 54/54) `[measured]`. Tarballs downloaded
with User-Agent `nightshift-ledger`. Working trees exclude `Cargo.toml.orig`
and `.cargo_vcs_info.json`.

crates.io maxima at freeze `[verified-by-fetch]`:

| crate | max | yanked | license | rust-version | created |
|---|---|---|---|---|---|
| continued-fractions | 0.1.1 | false | MIT OR Apache-2.0 | 1.70 | 2026-12-30T14:59:16Z |
| exact-units | 0.1.2 | false | MIT OR Apache-2.0 | 1.79 | 2026-12-30T15:00:09Z |
| lean-trust-scan | 0.1.6 | false | MIT OR Apache-2.0 | 1.70 | 2026-12-30T15:23:00Z |
| verdict-log | 0.1.4 | false | MIT OR Apache-2.0 | 1.85 | 2026-12-30T14:55:11Z |

All four already ship `LICENSE-MIT` and `LICENSE-APACHE`. README License
sections already exist on exact-units, lean-trust-scan, and verdict-log.
continued-fractions README has no License section.

### Named F2 lines (must be corrected)

| crate | file:line | published present-tense claim |
|---|---|---|
| continued-fractions | RESULTS.md:56 | `HTTP 404 (name free at build time); not published` |
| continued-fractions | RESULTS.md:146 | `it is not published` |
| exact-units | RESULTS.md:107 | `Not published, not committed (per task gates).` |
| lean-trust-scan | RESULTS.md:229 | `The crate has not been published.` |
| lean-trust-scan | RESULTS.md:278 | `crate unpublished` |
| verdict-log | RESULTS.md:232 | `` `publish = false` for the prototype `` |

### Extra present-tense unpublished claims in shipped markdown (must be corrected)

| crate | file:line | published claim |
|---|---|---|
| lean-trust-scan | FIX-NOTES.md:3 | `Publication remains HELD (nothing published).` |
| lean-trust-scan | FIX-NOTES.md:75 | `Schema changes (unpublished crate -> ...)` |
| verdict-log | CHANGELOG.md:5 | `this crate is a Stage-3 release candidate and has not been published.` |
| verdict-log | FIX-NOTES.md:6 | `Publication remains HELD by the orchestrator.` |

### Historical statements (keep; may add a subsequent-publication sentence)

- continued-fractions README.md:112-113: crates.io name was free (HTTP 404)
  when the crate was built. `[measured: crates.io API, 2026-12-30]`
- continued-fractions RESULTS.md:7: build-session constraint `no publish`.
- exact-units RESULTS.md:9: build-session constraint `no publish`.
- exact-units RESULTS.md:47: demand-table row `HTTP 404 (name free)` under
  heading `Demand statement evidence (crates.io API, fetched 2026-12-30...)`.
- lean-trust-scan CHANGELOG.md:107: dated 0.1.0 note `Publication remains held pending G4 user go.`
- verdict-log CHANGELOG.md:58: dated 0.1.0 note `Publication remains held pending G4 user go.`
- verdict-log RESULTS.md:234-235: prototype session did not test MSRV 1.85.
  This lane will gate 1.85; that historical session statement stays.
- verdict-log FIX-NOTES.md:83: `coverage-unit remains unpublished and unmodified.`
  That sentence is about a different crate and stays.

### Allowed edits only

1. Correct the named F2 lines and the extra present-tense unpublished claims
   to publication truth. Keep historical measurement statements, qualified as
   history. A subsequent-publication sentence may be added next to a kept
   historical 404 line.
2. Add a README License section to continued-fractions only. The new section
   carries no rust fence, so doctest counts stay put.
3. Add a CHANGELOG entry for the patch version recording the prose correction
   and stating that there is no code change. Do not rewrite dated 0.1.0
   changelog history. Do not repair the pre-existing malformed exact-units
   CHANGELOG header (`# Changelog## [0.1.1]`).
4. Bump the crate version in `Cargo.toml` and the matching `Cargo.lock`
   package version so `--locked` still resolves. Do not rewrite lockfile
   format.
5. If published source has fmt or clippy 1.101 drift, repair
   behavior-preservingly and disclose. Pinned tests and goldens discriminate
   any behavior change.

Forbidden: behavior change; new tests or doctests; new dependencies;
third-party crates; `unsafe`; changing the license field; committing
`Cargo.toml.orig` or `.cargo_vcs_info.json`; committing `target/`;
publishing; pushing main; force-push; delete; planting
`flash-scratch/Challenge.lean` to change lean-trust-scan golden skip
behavior; rewriting verdict-log RESULTS to newly claim MSRV 1.85 was
verified in the original prototype session.

## 2. House law (frozen)

- Zero third-party deps; compose OUR crates by published registry version.
  lean-trust-scan keeps dev-dependency `lexer-conformance-corpus = "0.1.0"`.
- `#![forbid(unsafe_code)]` stays on all four `lib.rs` files.
- MSRV inherits composed organs: continued-fractions 1.70, exact-units 1.79,
  lean-trust-scan 1.70, verdict-log 1.85.
- Goldens from real runs; this patch does not regenerate goldens.
- README outsider-voiced. None of the four crates `include_str` README.
  No new doctest is added.
- LICENSE-MIT + LICENSE-APACHE already ship and stay.
- Do not publish. Root gates and publishes.

## 3. Cross-model consult (frozen)

Consulted before freeze: `deepinfra/anthropic/claude-haiku-4-5` and
`deepinfra/google/gemini-3.5-flash`. Grok owns the deliverable.

Rejected: Claude advice not to bump versions (consumers pin `=0.1.6`);
Claude replacement sentences that still said the crate was not published;
Claude advice to leave present-tense CHANGELOG/FIX-NOTES claims untouched.
Rejected: Gemini advice to newly claim verdict-log MSRV 1.85 verified in
RESULTS, and Gemini advice to leave the present-tense CHANGELOG unpublished
claim untouched.

Adopted from the consult: keep historical README/RESULTS 404 measurements;
no rust fence in the new License section; do not rewrite lockfile format;
correct present-tense unpublished claims in shipped markdown of these
crates, including the extra lines beyond the named F2 citations.

## 4. Kills (frozen; none new)

This lane adds **no new scientific kill**. Existing suites are the drift
detectors. After the prose patch, a crate is killed (NOT-READY, do not
claim READY) if any of the following holds:

| id | kill | denominator |
|---|---|---|
| K1 | any existing test fails on stable or MSRV | failed / tests run |
| K2 | stable or MSRV passed-count differs from the measured published baseline | after / baseline |
| K3 | a pinned golden digest or byte comparison fails | failed goldens / golden tests |
| K4 | `cargo +1.101.0 clippy --all-targets -- -D warnings` fails after any disclosed fmt/clippy repair | warnings / targets |
| K5 | `cargo fmt --check` fails after any disclosed repair | files dirty / files checked |
| K6 | `license` field is not `MIT OR Apache-2.0` | crates with field changed / 4 |
| K7 | `LICENSE-MIT` or `LICENSE-APACHE` missing | missing / 8 files |
| K8 | a `src/` or `tests/` change that is not a disclosed fmt/clippy repair | behavior-risk files / src+tests files |
| K9 | a new test or doctest is added | added tests / baseline tests |
| K10 | `Cargo.toml.orig` or `.cargo_vcs_info.json` is in the committed tree | reserved files present / 2 per crate |
| K11 | a third-party dependency appears | third-party deps / crate |
| K12 | a blast-radius sample consumer fails, or its test count differs from that consumer's published baseline | failed / tests run |
| K13 | a named F2 line or a frozen extra present-tense unpublished claim still asserts the crate is unpublished | remaining stale claims / frozen claim count |
| K14 | a frozen historical 404 or build-session measurement is erased | erased historical lines / frozen historical lines |

Existing crate-internal kills stay as published. They are not re-tuned.

## 5. Baseline measurement (after this freeze, before any patch)

Published RESULTS self-reports are **not** the baseline. After this file
is hashed, unmodified published sources are measured **in the worktree
crate directories**, so lean-trust-scan's relative golden path
`../../flash-scratch/Challenge.lean` resolves the same way it will after
the patch:

```
cargo test --locked
cargo +<declared MSRV> test --locked
```

MSRV toolchains: continued-fractions `+1.70.0`, exact-units `+1.79.0`,
lean-trust-scan `+1.70.0`, verdict-log `+1.85.0`.

lean-trust-scan golden test skips when `Challenge.lean` is absent. From the
worktree crate path, `../../flash-scratch` resolves to
`/home/proart/tmp/wt-grok5-prose/.research-cache/flash-scratch`, which is
absent at freeze `[measured]`. The estate copy at
`/home/proart/projects/tripartite-lfm/.research-cache/gln-crates/flash-scratch/Challenge.lean`
is not planted. Baseline and re-gate both measure the published tree as
shipped. A skip that still counts as passed is recorded with its skip
message; the passed-count remains the K2 denominator.

The measured passed counts become the K2 denominators. Self-reports
recorded here only as expected ranges, not as kills:

| crate | RESULTS / README self-report | source `#[test]` count |
|---|---|---|
| continued-fractions | 39 (6 cross-check + 8 golden + 6 property + 1 caveat + 18 doctests) | 21 integration |
| exact-units | 23 (10 catalog + 4 property + 9 doctests) | 14 |
| lean-trust-scan | RESULTS evolved 14 -> 39 -> 46; 0.1.2 added 5 outside_triage; 0.1.6 added 3 corpus_tests | 54 |
| verdict-log | RESULTS 56 at 0.1.0-era; README 60 | 60 (7 lib unit + 53 integration) |

fmt/clippy on unmodified sources may be recorded after freeze as
pre-existing drift. That measurement is disclosure, not a kill.

An unmodified snapshot is also copied to
`/home/proart/tmp/prose-baseline/<crate>/` for later byte comparison.
Baseline cargo runs themselves happen in the worktree crate directories.

## 6. MSRV lock procedure (frozen)

Published lockfile versions `[measured]`:

| crate | Cargo.lock version | MSRV cargo expected to read it |
|---|---|---|
| continued-fractions | 3 | yes (1.70) |
| exact-units | 3 | yes (1.79) |
| lean-trust-scan | 3 | yes (1.70) |
| verdict-log | 4 | yes (1.85 >= 1.78) |

Procedure for each crate:

1. Run `cargo +<MSRV> test --locked`.
2. If cargo cannot read the lock: record sha256 of `Cargo.lock`, move it
   aside to `Cargo.lock.aside`, run `cargo +<MSRV> test`, restore
   `Cargo.lock` byte-identical, and verify the sha256 matches.
3. If `--locked` succeeds, the lock is not moved.

Parent workspace lock is not used; each crate is gated in its own tree.

Publish-lock disclosure (this lane does not publish): continued-fractions
and lean-trust-scan declare MSRV 1.70 < 1.78 and already ship lockfile
version 3. exact-units ships lockfile version 3. verdict-log ships lockfile
version 4 and declares MSRV 1.85, which is not < 1.78. No v3 regeneration
is required by the camel precedent for a later root publish of these four
candidates, unless a later measurement shows otherwise.

## 7. Gates after patch (frozen)

Each crate, in its worktree directory:

```
cargo test --locked
cargo +<declared MSRV> test --locked
cargo +1.101.0 clippy --all-targets -- -D warnings
cargo fmt --check
```

Counts must match the measured published baseline (K2).

## 8. Blast radius (frozen)

Scratch copies only, under `/home/proart/tmp/prose-blast/`. Never edit
estate trees. `[patch.crates-io]` points at the patched crate. Exact pins
in a scratch consumer are bumped so the patch can resolve.

crates.io reverse dependencies `[verified-by-fetch]`:

| crate | reverse deps |
|---|---|
| continued-fractions | 0/0 |
| exact-units | 0/0 |
| lean-trust-scan | 2/2: proof-verification-receipt 0.1.0, megatheorem-receipt 0.1.0; both pin `lean-trust-scan = "=0.1.6"` |
| verdict-log | 0/0 |

One required sample consumer:

| patched crate | sample consumer |
|---|---|
| continued-fractions 0.1.2 | none on crates.io (0/0); disclose |
| exact-units 0.1.3 | none on crates.io (0/0); disclose |
| lean-trust-scan 0.1.7 | proof-verification-receipt 0.1.0 (scratch) |
| verdict-log 0.1.5 | none on crates.io (0/0); disclose |

megatheorem-receipt 0.1.0 may be run as a second lean-trust-scan sample if
the first is green; it is not required.

Consumer gates: measure the published consumer baseline with
`cargo test --locked` on stable, then re-gate the scratch copy against the
patched crate. Consumer MSRV 1.70 is recorded. If the scratch consumer
`--locked` fails because the pin was bumped, update the scratch lock only.

## 9. Commit and push (frozen)

- One commit per crate on `grok/grok5-prose-refine-20270101`.
- Force-add gitignored `.research-cache` paths. Do not stage `target/`.
- Author: nightshift `<nightshift@localhost>`. Do not update git config.
- Push the grok branch only. Never main. Never force. Never delete.
- Append `.research-cache/grok-reports/PUSHES.md`.
- Do not publish.
- Report: `/home/proart/tmp/grok5-prose-report.md`.

## 10. What stayed [design]

- No crate API, digest, golden, or campaign threshold changes.
- No dependency version bumps except the crate's own version.
- No new scientific measurement.
- Publication itself stays with root.
- exact-units CHANGELOG header remains malformed; that defect is pre-existing
  and out of F2 scope.
