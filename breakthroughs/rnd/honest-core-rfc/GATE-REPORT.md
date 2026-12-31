# GATE REPORT — honest-core 0.1.2 (candidate)

**Crate:** `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/honest-core-rfc/honest-core/`
**Candidate version:** 0.1.2 (additive release on published 0.1.x)
**Published max version found on crates.io:** **0.1.1** (`max_version` and `max_stable_version` both `0.1.1`; `num_versions` 2 — 0.1.0 and 0.1.1; neither yanked). 0.1.2 is free to publish.
**Battery run:** 2026-12-30. REPORT ONLY — no source edited, nothing published.
**Verdict:** **PASS — 9/9 gate items pass. No blocking defects.**

---

## Summary table

| # | Gate item | Result |
|---|---|---|
| 1 | Cargo.toml metadata | **PASS** (1 advisory: `homepage` absent, pre-existing) |
| 2 | `cargo test` on stable | **PASS** — 28 passed |
| 3 | MSRV 1.70 (+ python member) | **PASS** — 28 passed; python member advisory |
| 4 | clippy `--all-targets -- -D warnings` | **PASS** — zero warnings, no drift |
| 5 | `cargo package --list` tarball contents | **PASS** — tests+fixtures in, no build artifacts |
| 6 | README voice gate | **PASS** — zero internal-process sentences |
| 7 | Diff vs published 0.1.1 | **PASS** — strictly additive, no signature change/removal |
| 8 | CHANGELOG 0.1.2 entry | **PASS** — consistent with diff (2 advisories) |
| 9 | consumer-check/ suites | **PASS** — 138 passed, goldens byte-identical |

---

## 1. Cargo.toml — PASS (with advisory)

| Field | Value | Check |
|---|---|---|
| `version` | `0.1.2` | OK — greater than published max 0.1.1 |
| publish flag | **absent** | OK — no `publish` key, so it defaults to `publish = true` (publishable). The `publish = false` that exists is on the *python* member only (`python/Cargo.toml:5`), which is correct — that member ships to PyPI, not crates.io |
| `description` | 276 chars | OK — under the 512-char crates.io limit; byte-identical to published 0.1.1 |
| `license` | `MIT` | OK |
| `repository` | `https://github.com/SuperInstance/honest-core` | OK — exact match to the required URL |
| `documentation` | `https://docs.rs/honest-core` | OK |
| `homepage` | **absent** | **ADVISORY** — see below |
| `keywords` | 5 entries | OK — 5 at the max; lengths 11/7/10/6/5, all under 20 |
| `categories` | `no-std`, `no-std::no-alloc`, `cryptography`, `algorithms` | OK — all valid crates.io slugs; identical to published 0.1.1 |

**Advisory 1-A — `homepage` field absent.** crates.io lists `homepage: null` for published 0.1.1 as well, so this is a **pre-existing gap, not a 0.1.2 regression**. crates.io does not require `homepage` and 0.1.1 published successfully without it. Flagged because the gate item names it as a field to confirm. Non-blocking.

Raw-manifest comparison against the published crate's `Cargo.toml.orig` shows **only the version line differs** — every metadata field is byte-identical to what 0.1.1 shipped:

```
3c3
< version = "0.1.1"
---
> version = "0.1.2"
```

## 2. `cargo test` on stable — PASS

Toolchain: rustc 1.99.1 / cargo 1.99.1 (default stable). **28 passed, 0 failed.**

| Target | Passed |
|---|---|
| unittests `src/lib.rs` | 0 |
| `tests/ledger_contract_v0.rs` | 7 |
| `tests/locus.rs` | 4 |
| `tests/place.rs` | 3 |
| `tests/sha256.rs` | 3 |
| `tests/vocabulary.rs` | 7 |
| Doc-tests | 4 |
| **Total** | **28** |

Evidence: `test result: ok. 7 passed` (ledger_contract_v0) through `test result: ok. 4 passed` (doctests, including `src/lib.rs - ReadmeDoctests (line 87)` — the README example is compiled and run).

## 3. MSRV — PASS

`Cargo.lock` moved aside with `mv` (not deleted), then `cargo +1.70.0 test`, then lock moved back.

- `cargo +1.70.0 test`: **28 passed, 0 failed** — same per-target breakdown as stable. `tests/locus.rs` (4 passed) is exercised at 1.70 too, so the new module is MSRV-clean.
- Lock restored and verified byte-identical to the original (`diff` clean; `ls -la` shows the original 155-byte file).
- **No workspace members** in the crate (no `[workspace]` table; `python/` is a standalone package, not a member).

**Python member** (`python/`, `honest-core-py`): `publish = false` and **not included in the crates.io tarball** (the `include` list has no `python/**` glob), so it is outside this publish. Tested anyway for completeness:

- `cargo check` (stable): **OK** — builds against staged honest-core 0.1.2.
- `pytest tests/`: **6 passed, 1 skipped** (the skip is `test_mesh.py`, which `importorskip`s sibling wheels `honest_silence`/`e_fixed`/`actor_clocks` that are not installed).
- **Advisory 3-A — python member cannot build at MSRV 1.70:** `cargo +1.70.0 check` fails twice over — `python/Cargo.lock` is lockfile `version = 4` (cargo 1.70 understands only v3), and `pyo3-macros 0.30.1` declares `edition = "2024"` (cargo 1.70 supports 2015/2018/2021 only). This is a pyo3-upstream/MSRV-policy matter for the PyPI wheel, not for the crates.io 0.1.2 tarball, and `python/pyproject.toml` declares no MSRV. Non-blocking for this publish.
- **Advisory 3-B — `python/Cargo.lock` pins a stale `honest-core 0.1.0`.** It is a *path* dependency (`honest-core = { path = ".." }`), so cargo silently rewrites that line to `0.1.2` on the first build — the lockfile is out of date in-tree. This was observed, and the lockfile was restored to its committed state afterwards (see "Lane integrity"). Non-blocking; worth a separate housekeeping commit.

## 4. clippy — PASS (no drift)

| Toolchain | Command | Result |
|---|---|---|
| **1.101.0 (fleet baseline)** | `cargo +1.101.0 clippy --all-targets -- -D warnings` | **clean, exit 0** — `Checking honest-core v0.1.2 … Finished dev profile` |
| 1.101.0, all features | `cargo +1.101.0 clippy --all-targets --all-features -- -D warnings` | **clean, exit 0** |
| 1.99.1 (default stable) | `cargo clippy --all-targets -- -D warnings` | **clean, exit 0** |

**Zero warnings. No drift warnings.** The fleet baseline clippy 1.101 was available as `1.101.0-x86_64-unknown-linux-gnu` (`clippy 0.1.101 (4fe83d837d 2026-12-22)`) and passes identically to the default stable 1.99.1 — the crate is warning-free across both.

## 5. `cargo package --list --allow-dirty` — PASS

`cargo package --allow-dirty` also **succeeded end-to-end**: `Packaged 25 files, 391.9KiB (254.3KiB compressed)`, then `Verifying honest-core v0.1.2 … Compiling … Finished`. The built `.crate` tarball was inspected directly to confirm the list matches reality.

**`tests/` and fixtures ARE in the tarball** (the fleet's hard lesson — no nested-exclude staging bug here):

```
tests/common/mod.rs
tests/ledger_contract_v0.rs
tests/locus.rs          <- the new 0.1.2 test file IS present
tests/place.rs
tests/sha256.rs
tests/vectors/genesis.bin   <- fixture
tests/vectors/records.bin   <- fixture
tests/vocabulary.rs
```

**`target/` and python build artifacts are NOT in the tarball:** `grep -c '^target/'` returns **0**, `grep -c '^python/'` returns **0**. Re-run *after* building the python wheel and the `cargo package` artifacts to prove it — the exclusion is structural (the `include` allow-list), not incidental.

Full tarball (25 files): `.cargo_vcs_info.json`, `CHANGELOG.md`, `Cargo.lock`, `Cargo.toml`, `Cargo.toml.orig`, `LICENSE`, `README.md`, `SPEC.md`, 8x `src/*.rs` (incl. new `src/locus.rs`), 8x `tests/*`. The `examples/**` glob in `include` matches nothing — harmless, cargo does not error.

## 6. README voice gate — PASS

README.md read in full (75 lines). Scanned for internal-process vocabulary: `lane`, `lens`, `agent`, `spike`, `prompt`, `fleet`, `rfc`, `branch`, `internal`, `review`, `process`, `handoff`, `worktree`, `session`, `skill`, `workflow`.

**Zero matches.** No sentence references internal process. The README is also **byte-identical to published 0.1.1** (`cmp` clean), so it carries no new voice risk from 0.1.2.

> No violations to quote — no line of README.md names a lane, lens, agent, spike, prompt, or fleet.

Note (non-blocking, pre-existing): the "The family" table (README.md:63-67) links siblings as relative paths (`../e-fixed`, `../honest-silence`, `../actor-clocks`). These resolve correctly in the GitHub repo but are broken links on crates.io/docs.rs. Unchanged from published 0.1.1 — pre-existing, out of scope for an additive release.

## 7. Diff vs published 0.1.1 — PASS (strictly additive)

Published max confirmed as **0.1.1** via `https://crates.io/api/v1/crates/honest-core` (`max_version: 0.1.1`, `max_stable_version: 0.1.1`, `default_version: 0.1.1`). Fetched `https://static.crates.io/crates/honest-core/honest-core-0.1.1.crate` (257,463 bytes, checksum `f3d325b6…be20c0ad`, matching the registry checksum) and extracted to `/tmp/hc-gate`.

**`src/` diff — the complete change:**

```
--- honest-core-0.1.1/src/lib.rs
+++ staged/src/lib.rs
@@ -44,6 +44,7 @@
 pub mod cert;
 pub mod chain;
+pub mod locus;
 pub mod place;
@@ -55,6 +56,7 @@
+pub use locus::{CertRow, WhereMeasured};
```

plus `Only in staged/src: locus.rs` (new file).

**All seven pre-existing source files are byte-identical** (md5):

```
IDENTICAL  src/cert.rs      IDENTICAL  src/provenance.rs   IDENTICAL  src/verdict.rs
IDENTICAL  src/chain.rs     IDENTICAL  src/sha256.rs       IDENTICAL  src/time.rs
IDENTICAL  src/place.rs
```

**Public-API inventory (74 published -> 77 staged):**

```
removed in staged: (none)          <- comm -23 empty
added in staged:   pub mod locus
                   pub struct CertRow
                   pub struct WhereMeasured
```

**No public API removed. No signature changed. No type renamed or re-shaped. No wire code changed.** The two new types are additive sidecars (`WhereMeasured` = `Copy` sidecar; `CertRow` = certificate + optional locus, implements the existing `Row` trait). `Cert` itself is untouched — `src/cert.rs` is byte-identical.

Non-`src/` deltas: `tests/locus.rs` (new), `CHANGELOG.md` (0.1.2 entry), `Cargo.toml` (version only), `Cargo.lock` (version only). `README.md`, `SPEC.md`, `LICENSE` are byte-identical to published 0.1.1.

## 8. CHANGELOG 0.1.2 entry — PASS (2 advisories)

A `## 0.1.2` entry is present (CHANGELOG.md:3-17) and is **consistent with the diff**: it names exactly the two additions found in `src/` (`WhereMeasured`, `CertRow`), states `Cert` is untouched, and states the Python wire shapes are unchanged with no Python edits — corroborated by the commit diff (`git diff --name-status HEAD~1 HEAD` = `M CHANGELOG.md`, `M Cargo.lock`, `M Cargo.toml`, `M src/lib.rs`, `A src/locus.rs`, `A tests/locus.rs` — **no `python/` file touched**).

**Advisory 8-A — entry headed "unreleased".** Line 3 reads `## 0.1.2 (unreleased — RFC demo branch rfc/0.2.0-additive-demo)`. Compare the 0.1.1 entry, which is dated (`## 0.1.1 (2026-12-29)`). A publish that ships this verbatim will show "unreleased" on the crates.io changelog. Recommended before publish: replace with a dated heading, e.g. `## 0.1.2 (2026-12-30)`.

**Advisory 8-B — internal references in a file that ships.** The same heading names the internal branch `rfc/0.2.0-additive-demo`, and the entry body cites sibling-lane internal documents (`pose-band-cert RESULTS-L2.md` §6.4, `clipspan RESULTS-L5.md` §8.2, `pose-band-cert RESULTS-L2.md` §9.4). `CHANGELOG.md` **is inside the tarball** (confirmed in item 5), so these strings reach crates.io readers. The gate's voice check (item 6) was scoped to README.md, which is clean — this is reported as an advisory on the CHANGELOG, not a README violation. Suggested fix: date the heading and reduce the cross-references to public doc names (or drop the branch name).

## 9. consumer-check/ — PASS

**How it pins honest-core:** all four consumer crates pin it **by version from the registry**, not by path — `honest-core = "0.1.1"` in `cert-telemetry/Cargo.toml:19`, `clipspan/Cargo.toml:28`, `motion-replay-cert/Cargo.toml:25`, `pose-band-cert/Cargo.toml:29`, each with registry source + checksum `f3d325b6…` in its `Cargo.lock`. (`pose-band-cert/Cargo.lock.patched-0.1.2` is a stale scratch artifact from an earlier manual patch experiment; it is untracked in git and its lock diff shows the honest-core entry pinned to `0.1.2` with no source/checksum — a path pin. Not part of the shipped tree.)

Because a registry pin would test the *published* crate rather than the candidate, the suites were run **twice**:

**(a) As-is (registry 0.1.1):** all four pass — pose-band-cert **35**, motion-replay-cert **40**, clipspan **56**, cert-telemetry **7** — total **138 passed, 0 failed**.

**(b) Against the staged 0.1.2** — copies made in `/tmp` with `[patch.crates-io] honest-core = { path = "<staged tree>" }`, each lockfile moved aside and regenerated. Every suite confirmed `Compiling honest-core v0.1.2 (<staged tree>)` and resolved `honest-core version = "0.1.2"` in its lock:

| Suite | vs staged 0.1.2 | Result |
|---|---|---|
| pose-band-cert | 33 + 2 doctests | **PASS** — 0 failed |
| motion-replay-cert | 36 + 4 doctests | **PASS** — 0 failed |
| clipspan | 55 + 1 doctest | **PASS** — 0 failed |
| cert-telemetry | 7 | **PASS** — 0 failed |

Identical test counts to the registry run — no test was skipped, dropped, or weakened by the version bump.

**Goldens byte-identical.** md5 of all 9 golden JSON files captured before the runs and re-captured after, in both the lane and the patched copies — **all checksums unchanged**, and the patched-copy set matches the lane set exactly:

```
0203267bbdb8ba302a15c1b4f23ab953  clipspan/tests/goldens/synth_band_eighth.json
1c7da55647e8065c19c3c19dd7c1233c  pose-band-cert/tests/golden/report_refuse_delta.json
3ebe80dccd3c1752dadab98e892cbe05  pose-band-cert/tests/golden/campaign.json
7c5a9d0bb814ce5c2a220a7f19fc84f7  clipspan/tests/goldens/synth_exact_zero.json
a21177febf89a3f8b66b3ffa163dad0d  clipspan/tests/goldens/synth_interval_zero.json
b058f0b8edd35363eb2da795b227cef1  pose-band-cert/tests/golden/report_could_not_look.json
b1a100f4f8e45f4eebb9bfbe3fb28a8b  motion-replay-cert/tests/golden/agreement_refuse_inconsistent.json
bde903ae56fb1a963c36ea3b6052b9fc  motion-replay-cert/tests/golden/agreement_accept.json
de1a5dec2d4f54a50a5d419da5d5043b  pose-band-cert/tests/golden/report_accept.json
```

The golden tests themselves assert byte equality (`the_golden_files_are_the_bytes_we_pinned`, `the_reports_still_render_to_their_goldens`) and passed.

---

## Blocking defects

**None.**

Every gate item passes. The change is strictly additive: no public API removed, no signature changed, no wire code changed, no existing source file modified. All existing 0.1.x consumers recompile and pass unchanged against 0.1.2 — verified directly by running the four consumer suites against the staged tree.

## Advisories (non-blocking, ranked)

1. **CHANGELOG heading says "unreleased"** (8-A) — the changelog ships in the tarball and will read "unreleased" on crates.io. Date it to `## 0.1.2 (2026-12-30)` before publishing. *Smallest edit that materially affects the published artifact.*
2. **CHANGELOG names an internal branch and sibling-lane internal docs** (8-B) — `rfc/0.2.0-additive-demo`, `RESULTS-L2.md`, `RESULTS-L5.md` will be visible to crates.io readers. Trim to public names.
3. **`homepage` absent from Cargo.toml** (1-A) — pre-existing (published 0.1.1 also has `homepage: null`); crates.io does not require it.
4. **README sibling links are repo-relative** — `../e-fixed` etc. break on crates.io/docs.rs. Pre-existing, byte-identical to published 0.1.1.
5. **`python/Cargo.lock` pins a stale `honest-core 0.1.0`** (3-B) — path dep; cargo rewrites it in-tree on first build. Separate housekeeping commit.
6. **python member cannot build at MSRV 1.70** (3-A) — pyo3 0.30 needs `edition 2024`; lockfile v4. Affects the PyPI wheel's MSRV story, not this crates.io publish.
7. **New public types are not documented in README.md or SPEC.md** — `WhereMeasured` and `CertRow` appear only in CHANGELOG.md and `src/locus.rs`. The crate's stated discipline ("all defined here", README.md:3-4) suggests a stud-table row and a SPEC entry would be expected for a new public type. Not a gate item; worth a follow-up.

## Lane integrity

No source file was edited and nothing was published. The only tracked-file modification observed during the battery was `python/Cargo.lock` (auto-bumped by `cargo check`/`cargo build` in the python member, advisory 3-B); it was restored with `git checkout -- python/Cargo.lock` and the tree now reports **clean**. `git log -1` still shows `f5c1a4e honest-core 0.1.2 (RFC demo): additive WhereMeasured sidecar + CertRow chain carrier`. The crate's `Cargo.lock` was moved aside and restored byte-identically. All scratch work (published crate extraction, patched consumer copies, built wheel) lives under `/tmp/hc-gate/`.
