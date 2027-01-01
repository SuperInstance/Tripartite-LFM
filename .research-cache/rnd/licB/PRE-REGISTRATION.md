# LICENSE HYGIENE BATCH B — pre-registration

Frozen before the first `cargo test`, `cargo clippy`, or `cargo fmt` of this
batch. This file is not edited after that first run. If a later measurement
disagrees with an inventory count written here, the measurement is disclosed
in RESULTS and in the report; this freeze is not rewritten.

Lane: grok6. Worktree: `/home/proart/tmp/wt-grok6-licB`.
Branch: `grok/grok6-licB-refine-20270101`.
Worktree HEAD at freeze: `67eade7b06c2994b278222ccc95fc8837a12c889`.
Main checkout stays on `main`. Nothing is published. Nothing is deleted.
Scratch: `TMPDIR=/home/proart/tmp`.

Scope: behavior-preserving packaging and metadata for three published crates.
No library, test, golden, or fixture-path rewrite is in scope.

## Sources [verified-by-fetch at freeze]

Published tarballs fetched with UA `nightshift-ledger` from
`https://static.crates.io/crates/<name>/<name>-<ver>.crate`. Checksums matched
crates.io. Reserved `Cargo.toml.orig` and `.cargo_vcs_info.json` were moved to
`/home/proart/tmp-archive/licB-reserved/` and are not in the crate trees.

| crate | published | tarball sha256 | lock version | lock sha256 |
|---|---|---|---|---|
| camel-guard | 0.1.0 | `de2802993fbb42aecae078a1f1e1aa90bc98b3501f831b18b983aaa7d16598a2` | 4 | `6aa63ce2d124022ea66fc26bb28efab97333f3a32f763e35132036d2a6eb5f35` |
| udg-verifier | 0.1.1 | `0b3c51d21e419faf5887cab05f504101df413bcabcad58bd27ebc437f526d9b8` | 3 | `1be47f788beb59f1fcc697303a4399fcc35f9ee5e7fd4739eef8fa4b60c1271d` |
| csfl-sync | 0.3.0 | `218392a354d59376f88792bb07a1e3e1180a63e600ed01f5b11d10872d4cbc72` | 4 | `8f5789914cfcc359cbcf17dcdf380ec412a18344f4e8be8148c95996e71b0f63` |

Vendored csfl-sync 0.1.3 under `.research-cache/rnd/night-reverify/crates/` is
stale and is not the source of truth. Local `.research-cache/csfl-sync` 0.1.2
is also stale.

License texts to ship, copied byte-for-byte:

- `LICENSE-MIT` sha256 `127bd8850018774deb983cf891a4fc544c7232d537e86facd1addec921f80200`
- `LICENSE-APACHE` sha256 `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`

Source of those texts: `.research-cache/rnd/budget-meter/` and
`breakthroughs/rnd/bitplane-ternary/`, identical hashes.

## Intended packaging edits

### camel-guard 0.1.0 -> 0.1.1

- Add `LICENSE-MIT` and `LICENSE-APACHE`.
- Add `documentation = "https://docs.rs/camel-guard"`.
- Add `homepage = "https://crates.io/crates/camel-guard"`.
- Keep `rust-version = "1.70"`, license, repository, readme, keywords,
  categories, features, and the registry dev-dependency
  `camel-cam-core = "0.1.2"`. Do not switch the standalone tree to a path dep.
- Do not bump the lock pins: camel-cam-core stays 0.1.2
  (`dd649eb806918291108efd0e4e9e13058dc98677f6bfd23b78cfc8b520406b1d`) and
  camel-exact stays 0.1.2
  (`8c14928575e1d68d0e131466627671d72b44f812b079053008f55403c30c5da3`).
  crates.io now also serves camel-cam-core 0.1.4 and camel-exact 0.2.0; those
  newer versions are out of scope.
- After the version bump, update only the crate's own version in `Cargo.lock`.
- `src/`, `tests/`, and `README.md` stay byte-identical unless a fmt/clippy
  gate fails. Fixture path `CARGO_MANIFEST_DIR/../../fixtures/valid` is not
  rewritten.

Composed-dep MSRV [verified-by-fetch]: camel-cam-core 0.1.2 declares 1.70;
camel-exact 0.1.2 declares 1.70. camel-guard already declares 1.70. The MSRV
leg is `cargo +1.70.0 test`.

### udg-verifier 0.1.1 -> 0.1.2

- Add `LICENSE-MIT` and `LICENSE-APACHE`.
- Add `documentation = "https://docs.rs/udg-verifier"`.
- Add `homepage = "https://crates.io/crates/udg-verifier"`.
- Keep `rust-version = "1.70"` and `cyclotomic-exact = "0.1.0"`. Do not bump
  the lock pin to cyclotomic-exact 0.1.1.
- Fix RESULTS.md prose at the published lines 6 and 30 that say
  `publish = false`. The 2026-12-30 build record is kept as history. The
  shipped file must not claim that the crate, now published as 0.1.0 and
  0.1.1, is unpublished. A short 0.1.2 packaging addendum is allowed.
  Measured gate numbers, golden hashes, and findings stay as published
  unless this batch re-measures them; re-measured numbers go in the addendum.
- Do not change `src/report.rs` or the CLI MAV subject. Both still print
  `udg-verifier@0.1.0`. The golden report pins those bytes.
- Golden report sha256 frozen:
  `ca87ee2e9ee88f15231eb414ac59c67020069bf25df6693d0e4cba71d85b39c7`.
- After the version bump, update only the crate's own version in `Cargo.lock`.

Composed-dep MSRV [verified-by-fetch]: cyclotomic-exact 0.1.0 declares 1.70.
The MSRV leg is `cargo +1.70.0 test --locked`. The published lock is version 3,
which cargo 1.70 can read.

### csfl-sync 0.3.0 -> 0.3.1

- Add `LICENSE-MIT` and `LICENSE-APACHE`.
- homepage and documentation are already set; leave them.
- Restore a `rust-version` declaration. Versions 0.1.0 through 0.1.3 declared
  1.73. Versions 0.2.0 and 0.3.0 dropped the field (`rust_version` null on
  crates.io for 0.3.0). Do **not** restore 1.73 unless 1.73 actually builds
  and passes the suite.
- Zero composed dependencies, so composed-dep MSRV does not raise the floor.
- Source inspection before any compile [measured from published 0.3.0 src]:
  - `usize::div_ceil` (stable 1.73)
  - inline `const { ... }` and `[const { ... }; N]` in `src/hal.rs`,
    `src/fountain.rs`, and `src/store.rs` (stable 1.79)
  - `Option::is_none_or` in `src/fountain.rs` and `src/schedule.rs`
    (stable 1.82)
  - `usize::is_multiple_of` in `src/store.rs` `counter_is_valid`
    (stable 1.87), always compiled
- Honest declaration is the lowest toolchain that compiles and passes the
  restored-MSRV test leg. The restored `rust-version` must pass its own MSRV
  leg.
- HLC KAT fixture sha256 frozen:
  `58c012fba87fafc5675c38c7685475d7dea29c88bdbed6566cadf05b88cc60de`
  (schema `csfl-hlc-kat/v1`, 45 vectors). Golden frames in `tests/limits.rs`
  stay frozen. `#[ignore]` generators stay ignored.
- A CHANGELOG 0.3.1 packaging note is allowed if behavior stays unchanged.
- After the version bump, update only the crate's own version in `Cargo.lock`.

## csfl-sync MSRV measurement plan

Installed at freeze: rustc 1.73.0, 1.79.0, 1.85.0, 1.86.0, 1.88.0, 1.89.0,
stable 1.99.1, clippy 1.101.0. Toolchain 1.82.0 is not installed. Toolchain
1.87.0 is listed by rustup but incomplete: `rustc +1.87.0` fails with
`missing manifest in toolchain '1.87.0-x86_64-unknown-linux-gnu'`; the
toolchain `bin` directory contains only `cargo`.

After this freeze, and before declaring `rust-version`:

1. Attempt `rustup toolchain install 1.82.0` and
   `rustup toolchain install 1.87.0` (reinstall). Record success or failure.
2. On the published 0.3.0 tree, probe compile/test on 1.73, 1.79, 1.82 if
   installed, 1.85, 1.86, 1.87 if rustc works, and 1.88.
3. Declare the lowest measured passing floor. If 1.86 fails and 1.88 passes
   and 1.87 remains unusable, declare 1.88 and disclose that 1.87 was
   unmeasured.
4. The candidate 0.3.1 MSRV leg uses the declared version and must pass.

Default gate of record is `cargo test --locked` with default features.
An extra `--all-features` run is a measurement, not a substitute for the
default gate.

## Lock v4 move-aside procedure

camel-guard and csfl-sync published locks are version 4. cargo 1.70.0 cannot
read lockfile version 4. If the MSRV cargo cannot read the lock:

1. Record the lock sha256.
2. Move `Cargo.lock` aside to
   `/home/proart/tmp/licB-lock-aside/<crate>-Cargo.lock`.
3. Run the MSRV leg without `--locked`.
4. Record `cargo tree` / resolved package versions.
5. Restore the lock and confirm the sha256 is byte-identical to the recorded
   hash.

camel-guard unlocked MSRV risk: the manifest says `camel-cam-core = "0.1.2"`,
and crates.io max is 0.1.4. If the unlocked resolve moves off 0.1.2 / 0.1.2,
record that graph, then also measure a scratch pin `camel-cam-core = "=0.1.2"`
so the published graph is measured, then restore. Do not change the shipped
lock pins.

csfl-sync lock has zero dependencies, so move-aside cannot change the graph.

udg-verifier lock is version 3; cargo 1.70 is expected to read it with
`--locked`. If it cannot, the same move-aside procedure applies.

## camel-guard fixture path

Published tests look for fixtures at
`CARGO_MANIFEST_DIR/../../fixtures/valid`. From a standalone extracted
tarball that path does not exist. `every_valid_fixture_converts_without_losing_a_trigger`
and `every_measurement_holds_its_threshold` assert `fixtures_total > 0`.
The main-checkout camel workspace has 100 `.pair` files at
`.research-cache/camel/fixtures/valid`.

Frozen measurement:

1. Copy the published 0.1.0 tree to `/home/proart/tmp/licB-baseline/camel-guard`
   and run the standalone suite. Record the fixture outcome. A standalone
   failure of the `fixtures_total > 0` assertion is the published-tree
   baseline, not a candidate regression.
2. Scratch-copy the camel workspace from the main checkout to
   `/home/proart/tmp/licB-camel-scratch/`. Never edit the estate tree.
3. Gate published camel-guard, and later the 0.1.1 candidate, from that
   scratch workspace so fixtures resolve. grok7 previously re-gated
   camel-guard 13/13 from the camel workspace path.
4. Do not rewrite the fixture path.

Inventory from `#[test]` grep, not yet executed: camel-guard 13 integration
tests (2 evidence + 5 interleavings + 2 stress + 4 trigger_table). Measured
pass counts come from real runs.

## udg-verifier inventory

Published RESULTS baseline: 13 tests (3 lib + 2 golden + 8 property).
`#[test]` grep matches that split. The golden test skips if the archive is
absent; the published tarball includes the archive, so the golden is expected
to run. Archive files stay as published.

## csfl-sync inventory

`#[test]` grep across modules is an inventory only. Two `#[ignore]` tests are
known: `fountain` `sweep_params` and `hlc_kat` `regenerate_fixture`. Measured
pass/fail/ignore counts come from real runs. Doctests in `persist.rs`,
`recipe.rs`, and `diag.rs` run under `cargo test`.

## Gates, each crate

On the candidate, after packaging edits:

- `cargo test --locked` on stable (rustc 1.99.1 at freeze)
- `cargo +MSRV test` with `--locked` when the MSRV cargo can read the lock
- `cargo +1.101.0 clippy --all-targets -- -D warnings`
- `cargo fmt --check`

Match the published baseline. Older crates may have fmt/clippy drift. Repair
only if a gate fails, behavior-preservingly, and disclose the repair in
RESULTS. Pinned tests and goldens discriminate any behavior change. If a
repair would move a golden or a pinned assertion, stop and report; do not
retune the pin.

Published baselines are measured on scratch copies under
`/home/proart/tmp/licB-baseline/` before candidate edits, except that
candidate edits may proceed after the freeze and after those baseline copies
exist. Baseline copies are made before the first cargo command.

## Kills

No new kills. Existing suites discriminate. This freeze does not add, drop,
or retune any assertion, seed, golden, or threshold.

Existing discriminators that must not move:

- camel-guard: two-word 6 interleavings / 2 torn; seq 252 / accepted_torn 0;
  cell 2 / 0; invalid cases 15/15; seeded tables 1000; stress 1_000_000
  publishes and `MIN_READS` 100_000; fixture conversion loses 0 triggers when
  fixtures resolve.
- udg-verifier: G418 418 vertices, 87153 pairs, 2072 unit pairs; mutation
  battery 100000/100000 rejected; golden report sha256 above.
- csfl-sync: HLC KAT 45/45; frozen golden frames in `tests/limits.rs`.

A failed existing assertion is recorded as a failure. It is not rewritten.

## House-law gaps frozen as disclosure, not as this batch's rewrite

- csfl-sync uses `#![forbid(unsafe_op_in_unsafe_fn)]`, not
  `#![forbid(unsafe_code)]`. `src/hal.rs` `DmaRing` has unsafe `Sync`/`Send`
  impls and unsafe push/pop. Changing that is not behavior-preserving
  packaging. Disclose.
- camel-guard and udg-verifier already carry `#![forbid(unsafe_code)]`.
- None of the three `lib.rs` files include README via `include_str`.
  camel-guard README has no rust fence. udg README rust fence uses comment
  placeholders. csfl README rust fence is not included. Adding `include_str`
  is out of scope. Disclose.
- udg report renderer and CLI still print `udg-verifier@0.1.0`. Disclose;
  do not change, because goldens pin those bytes.
- fountain, schedule, and ed25519 tests use `f64`. Published behavior.
  Do not change in this packaging pass.
- camel-guard library has zero runtime dependencies. The host test
  dev-dependency on camel-cam-core is published and stays.

## Blast radius

crates.io reverse dependencies at freeze [verified-by-fetch]:

- camel-guard 0/0
- udg-verifier 0/0
- csfl-sync 0/0

camel-cam-core reverse dep is camel-guard 0.1.0 as a **dev** dependency
`^0.1.2`. cyclotomic-exact reverse dep is udg-verifier 0.1.1 `^0.1.0`.

The task names the camel umbrella as the camel-guard consumer. Re-gate a
sample in a scratch copy with `[patch.crates-io]` if a registry consumer is
sampled. Never edit estate trees. The local camel workspace composes
camel-guard as a path member; the scratch re-gate replaces that member with
the 0.1.1 candidate and runs the camel-guard suite where fixtures resolve.
If another workspace member depends on camel-guard, sample that member too.

udg-verifier: 0 direct consumers.

csfl-sync 0.3.1 does not affect consumers pinned to `csfl-sync = "0.1.0"`.
field-mesh-sync pins `"0.1.0"`. No csfl consumer re-gate is required unless a
registry reverse dep appears.

## What stays [design]

- Publishing. Root gates and publishes.
- Bumping camel-cam-core, camel-exact, or cyclotomic-exact pins.
- Rewriting camel-guard fixture discovery.
- Rewriting udg golden version strings.
- Making csfl-sync `forbid(unsafe_code)`.
- Making README files compile as doctests.
- New kills, new tests, or behavior changes.

## Hold

If a gate fails for a reason other than disclosed fmt/clippy drift or the
pre-registered camel-guard standalone fixture miss, record the failure.
Do not retune kills, goldens, or MSRV after seeing the result, except to
declare the measured csfl floor as this freeze already requires.
