# Task A, stage 1 — arm: single
Lens: none — judge on the evidence alone
Target: servo-mind 0.2.1 at ee2fd8d

### 1. `Store::replay` panics on a crafted event log, contradicting "no panics on any input"
- **Area:** 2 (persistence / event log), also 3 (self-claims)
- **Evidence:** `src/store.rs:1496-1500`, inside `Store::check`, arm `Event::Admit`:
  ```
  for cited in supersedes {
      let index = Self::tile_index(*cited)?;
      if !self.tiles[index].is_active() {   // <-- src/store.rs:1498
  ```
  `Self::tile_index` only does `usize::try_from(id.get())`, so any `TileId` that fits in a `usize` is accepted; `self.tiles[index]` is then indexed with no bounds check. Every other arm of `check` that indexes `self.tiles[index]` (`src/store.rs:1508, 1517, 1527, 1537, 1550`) is guarded by an `index >= self.tiles.len()` test first; this one is not. `Store::replay` calls `check` on every event (`src/store.rs:922-930`), so a log such as `[Event::Params{..}, Event::Admit{.., supersedes: vec![TileId::from_raw(9999)], ..}]` aborts the process with an index-out-of-bounds panic instead of returning `Error::Replay`.
  The property test that backs the guarantee (`tests/properties.rs:221`, `random_operations_never_panic_and_replay_exactly`) only fuzzes calls on the *public API* and then replays the log the store itself produced; it never feeds a crafted log to `replay`. `SECURITY.md` nonetheless lists "any input that makes a public function panic" and "any way for a crafted event log to produce a store state the API could not have produced itself" as classes "exactly what the property tests check".
- **Why it is a defect:** `src/lib.rs:36-40` and `README.md` promise "No panics on any input. Every fallible operation returns a `Result`", and `replay` is a fallible operation with an explicit `Error::Replay` for malformed logs. A corrupted or hostile log is the most likely source of out-of-range identifiers, and it turns a recoverable error into a process abort.
- **Verdict:** real defect
- **Confidence:** 0.90
- **Fix:** In `src/store.rs`, replace `if !self.tiles[index].is_active()` with `if index >= self.tiles.len() { return Err("unknown tile"); } if !self.tiles[index].is_active() {` (matching the sibling arms), and extend `tests/properties.rs` with a strategy that builds logs with random `TileId`s.

### 2. 655 build artifacts are committed to the repository
- **Area:** 5 (repository hygiene)
- **Evidence:** `git ls-files | grep -c 'target/'` prints `655` out of `752` tracked files (87%). Example: `templates/knowledge-cli/target/debug/deps/libservo_mind-233b84487b568d97.rmeta`, `templates/router-agent/target/debug/incremental/**.o`, `templates/knowledge-cli/target/debug/.cargo-lock`. `.gitignore` ignores only `/target/` (root-anchored) plus a few specific paths, so the nested template targets are not ignored. `Cargo.toml`'s `exclude` list contains `"/templates"`, so the artifacts are not in the published crate — but they are in the repository and in every clone.
- **Why it is a defect:** The repository ships machine-specific compiler output (object files, `.rmeta`/rlibs, incremental caches, lock files) from one developer's machine. It is noise for review, it is what `.gitignore` was supposed to prevent, and the committed artifacts can be stale relative to the sources they sit next to, so a reader cannot tell which build produced them.
- **Verdict:** real defect
- **Confidence:** 0.97
- **Fix:** `git rm -r --cached templates/*/target`, add `**/target/` to `.gitignore`, and commit the removal.

### 3. `SECURITY.md` states that only 0.1.x is supported, but the crate is 0.2.1
- **Area:** 5 (governance), 6 (changelog/provenance)
- **Evidence:** `SECURITY.md:5-9`:
  ```
  | Version | Supported |
  | 0.1.x | yes |
  ```
  `Cargo.toml:4` says `version = "0.2.1"`, and `CHANGELOG.md` has a `[0.2.0]` and a `[0.2.1]` section. There is no row for 0.2.x, so the currently released line is not covered by the vulnerability policy.
- **Why it is a defect:** A security policy that names a different minor version than the one published tells reporters that the version they are using is unsupported, and leaves the maintainer's obligations undefined for the shipped code.
- **Verdict:** real defect
- **Confidence:** 0.95
- **Fix:** Replace the table with `| 0.2.x | yes |` (and `| 0.1.x | no |` if 0.1 is end-of-life).

### 4. The `[0.1.0]` changelog link is dead: no `v0.1.0` tag exists in the repository
- **Area:** 6 (changelog and provenance)
- **Evidence:** `git tag -l` prints only `v0.2.0` and `v0.2.1`. `CHANGELOG.md` ends with `[0.1.0]: https://github.com/SuperInstance/servo-mind-rs/releases/tag/v0.1.0` and `[0.2.0]: .../compare/v0.1.0...v0.2.0`, both of which reference a tag the repository never had. The git history is six commits (`git log --oneline`), the first being `af7defd Import servo-mind v0.2.0 as packaged` — there is no 0.1.0 development history in this repository at all.
- **Why it is a defect:** The changelog claims a 0.1.0 release that this repository has no tag, no history, and no provenance for, and one of its two link definitions points at a tag that does not exist, so the comparison link for 0.2.0 is dead.
- **Verdict:** real defect
- **Confidence:** 0.90
- **Fix:** Either tag the 0.1.0 release point in this repository, or rewrite the `[0.1.0]` section as "unreleased history (not published from this repository)" and drop/repoint the two link definitions.

### 5. Both released changelog sections are dated one day after the commits that produced them
- **Area:** 6 (changelog and provenance)
- **Evidence:** `CHANGELOG.md:12` — `## [0.2.1] - 2026-12-29`; `CHANGELOG.md:36` — `## [0.2.0] - 2026-12-29`. `git log --pretty='%h %ad %s' --date=short` shows every commit, including `193efcb chore: release v0.2.1` and `af7defd Import servo-mind v0.2.0 as packaged`, dated `2026-12-28`. Both tags were created on 2026-12-28 (`git log --date=short`), so the recorded release dates postdate the releases they describe.
- **Why it is a defect:** Release dates are provenance. Dating two releases in the future makes the changelog unverifiable against the history and undermines the "claims nothing supports" standard the changelog sets for itself.
- **Verdict:** real defect
- **Confidence:** 0.85
- **Fix:** Set both dates to `2026-12-28`.

### 6. `src/lib.rs` still describes the crate as "a 0.1 release"
- **Area:** 1 (public API and documentation)
- **Evidence:** `src/lib.rs:45-46`:
  ```
  //! This is a `0.1` release. The API may change between minor versions; see
  //! the changelog for what did.
  ```
  `Cargo.toml:4` is `version = "0.2.1"`. Because `src/lib.rs:3-4` includes `README.md` and `src/doc/overview.md` into the crate docs, this sentence ships in the rendered docs.rs front page.
- **Why it is a defect:** The crate's own landing page states a version that contradicts the manifest, which is exactly the kind of drift the doctest/clippy gates cannot catch because prose is not compiled.
- **Verdict:** real defect
- **Confidence:** 0.95
- **Fix:** Change `0.1` to `0.2` in `src/lib.rs:45`.

### 7. The publish job has no enforced protection and no version check
- **Area:** 4 (CI and release)
- **Evidence:** `.github/workflows/release.yml`:
  - `on: push: tags: ["v*"]` **and** `workflow_dispatch:`.
  - The job sets `environment: publish` with the comment "Create an environment called 'publish' in the repository settings and add the reviewers or protection rules you want there" — but `docs/RELEASE.md:22-30` lists creating that environment and configuring the trusted publisher as work still **to be done**, so today the job runs with no reviewer gate.
  - `permissions: id-token: write` mints a short-lived crates.io publish token; the workflow then runs `cargo publish` with `CARGO_REGISTRY_TOKEN` from it.
  - Nothing checks that the pushed tag matches `Cargo.toml`'s version: `cargo publish` publishes whatever version the manifest says, and `workflow_dispatch` runs on any ref the dispatcher picks.
  - All actions are mutable tags, not SHAs: `actions/checkout@v7`, `dtolnay/rust-toolchain@stable`, `rust-lang/crates-io-auth-action@v1`.
- **Why it is a defect:** A single compromised or hijacked action (or a dispatch from an unreviewed branch) becomes a crates.io publish of arbitrary code under a name users install. The repository's own release procedure acknowledges the protection is optional and not yet in place.
- **Verdict:** real defect
- **Confidence:** 0.80
- **Fix:** Make the `publish` environment a required, reviewer-gated environment in repository settings and remove `workflow_dispatch`; add a step asserting `git tag` equals `cargo metadata`'s version; pin every `uses:` to a full commit SHA.

### 8. A rejected import still mutates the store and logs events
- **Area:** 2 (persistence / event log)
- **Evidence:** `src/exchange.rs`, `Store::import`: the scope path is resolved with `self.scope_from_path(&bundle.scope)?` and the foreign agent is registered with `self.foreign_agent(Home { .. })` **before** the gate is consulted; only afterwards does `self.admit_with_lineage(candidate, Some(bundle.lineage))?` run. `scope_from_path` calls `Store::scope`, which applies `Event::Scope`, and `foreign_agent` applies `Event::Agent` (`src/store.rs:982-1005`, `src/store.rs:1032-1044`). When the gate then rejects the bundle, the function returns `ImportOutcome::Rejected(reason)` — but the created scopes and the registered agent stay in the store and in the log.
  This contradicts the store's stated rule for a rejection: `src/store.rs:1181-1183`, "A rejected candidate is reported in the `Ok` arm ... Nothing is logged for a rejection."
  It is also unbounded: every incoming bundle with a new `origin`/`node` pair registers another agent, and every new scope path creates scopes, so a peer that keeps sending bundles grows the agent and scope tables (and the event log) without limit, whether or not any bundle is ever accepted.
- **Why it is a defect:** A rejection is documented as a side-effect-free outcome, and an import is the one public entry point that takes untrusted, caller-supplied data. Registering attacker-chosen names in a store that claims to be a belief base is both a correctness bug and an unbounded-growth vector.
- **Verdict:** real defect
- **Confidence:** 0.85
- **Fix:** Resolve the bundle's scope path and origin without creating anything; only create the scopes and register the foreign agent in the branch where the gate returns `Admission::Admitted`.

### 9. The documentation disagrees with itself about when a bundle's record is adopted
- **Area:** 1 (public API and documentation)
- **Evidence:** `src/exchange.rs` module documentation says both:
  - "**Vacancy, seed, or rediscovery:** the tile is admitted, and the bundle's record is added to it."
  - "A bundle's record is only adopted when it fills a vacancy; it is never added to a tile this store already has."
  The code adopts the record on **every** admitted path: `match verdict { Admission::Admitted { id, path } => { self.adopt(id, bundle.wins, bundle.losses); ... } }`. `src/doc/overview.md` ("Fleets") repeats the narrower claim: "A bundle that fills a vacancy is adopted with its record", and `Store::import`'s own doc says it "adds its record to whichever tile the gate settles on".
  So a bundle admitted through the `Seed` or `Rediscovered` route also carries its foreign wins and losses into the local tile's evidence, which the module text forbids.
- **Why it is a defect:** The record of an imported bundle is exactly the kind of evidence the crate's philosophy is careful about ("a copy is not evidence"), and the three doc sites describe three different behaviours. A reader cannot tell what the code does.
- **Verdict:** real defect
- **Confidence:** 0.80
- **Fix:** Decide whether `Seed`/`Rediscovered` imports carry the foreign record, then make the module doc, `Store::import`'s doc, and `src/doc/overview.md` all say the same thing.

### 10. Nothing bounds the store's retained state: tombstones are never pruned and compaction keeps them
- **Area:** 2 (persistence / the event log)
- **Evidence:** `Store::sweep` marks tiles `Status::Dead` but never removes them; `self.tiles` is only ever pushed to (`insert_tile`, `src/store.rs`) and there is no removal path anywhere in `src/store.rs`. `Store::compact` copies **all** tiles, including tombstones, into the checkpoint (`tiles: self.tiles.clone()`), so compaction bounds the event log but not the state. `self.slots` keeps the id of every tile ever admitted for each `(scope, job)` key, and `self.agents` / `self.scopes` only grow. The crate's own scenario test `tests/scenarios.rs:262` admits 100,000 tiles; `examples/persistence.rs` runs 3,000 requests and reports the resulting file size, which grows with the retained tiles.
- **Why it is a defect:** The crate is pitched at long-running agents ("A long-lived store accumulates events, and most of them describe tiles that no longer matter", `book/src/chapter_5.md`), yet the only remedy offered is compaction of the *log*. The *state* — every tile ever admitted, swept, superseded or retracted, plus every agent and scope ever seen — is retained forever, with no API to prune it, so memory and checkpoint size grow without bound for the lifetime of the process.
- **Verdict:** real defect
- **Confidence:** 0.75
- **Fix:** Add a `Store::prune()` that drops `Dead` tiles older than a horizon (and their `slots` entries), and mention it next to `compact()` in the persistence docs.

### 11. The worked example for the ranking order contradicts the ranking function
- **Area:** 1 (public API and documentation), touches 3 (the maths)
- **Evidence:** `src/store.rs:537-540`, in `Store::candidates`:
  "A short record can outrank a long one: four wins from four uses beat 180 wins from 200."
  The store ranks by `Tile::strength`, which is `Beta::mean` = `(1 + wins) / (2 + wins + losses)` (`src/stats.rs`, `Beta::mean`; `src/tile.rs`, `Tile::strength`). For two records that have faded by the same factor that is `5/6 = 0.833` for 4 wins from 4 uses and `181/202 = 0.896` for 180 wins and 20 losses — the longer record ranks **higher**, because the `(1,1)` prior pulls the short record toward 0.5. The claim only holds once the 180/200 record has faded to fewer than about 10 units of evidence (roughly 300 ticks of non-use), which the sentence does not say. `docs/RESULTS.md:224` makes the same claim ("Ranked by success rate, a model with four wins from four uses goes ahead of the best model's 180 wins and 20 losses") and `docs/adr/0013-rank-by-rate-not-by-lower-bound.md` builds an argument on it.
- **Why it is a defect:** The crate does not rank by the raw success rate but by a shrunk mean; a documented example that is false for equal fade factors misdescribes the one behaviour the store is built around. I did not execute it (builds are out of scope); the arithmetic follows directly from the two cited functions.
- **Verdict:** probably real, needs a check
- **Confidence:** 0.60
- **Fix:** Reword the sentence to name the fading precondition ("a record that has not been refreshed for long enough"), or use an example that is unconditionally true of `Beta::mean`.

### 12. No CODEOWNERS, and Dependabot never looks at the template crates
- **Area:** 5 (governance and hygiene), 4 (CI and release)
- **Evidence:** `ls .github/` lists only `ISSUE_TEMPLATE`, `PULL_REQUEST_TEMPLATE.md`, `dependabot.yml`, `workflows` — there is no `CODEOWNERS` file anywhere in the checkout (`git ls-files | grep -i codeowners` returns nothing). `.github/dependabot.yml` declares the cargo ecosystem for `directory: "/"` only; `templates/knowledge-cli/Cargo.toml` declares `serde_json = { version = "1.0", features = ["float_roundtrip"] }` and `templates/router-agent/Cargo.toml` declares its own manifest, so neither template's dependencies are ever proposed for update or scanned for advisories, even though CI builds and tests both templates on every push.
- **Why it is a defect:** The two template crates are the code users are told to copy into their projects (`templates/*/README.md`), so their dependency hygiene matters more than average, and it is the one part of the repository that the dependency bot cannot see.
- **Verdict:** real defect
- **Confidence:** 0.80
- **Fix:** Add a `.github/CODEOWNERS` and cargo entries for `"/templates/knowledge-cli"` and `"/templates/router-agent"` in `.github/dependabot.yml`.

## Refusals

- **Branch protection, required reviewers, secret scanning and the `publish` environment.** These live in GitHub repository settings, not in the checkout, and were out of scope for a read-only review. Verify with `gh api repos/SuperInstance/servo-mind-rs/branches/main/protection`, `.../environments`, and `.../secret-scanning/alerts`.
- **Whether the crates.io releases actually exist.** `CHANGELOG.md` claims 0.2.0 and 0.2.1 were published by hand (`docs/RELEASE.md`). Verifying needs network access (`curl https://crates.io/api/v1/crates/servo-mind`); the same applies to whether a 0.1.0 ever shipped and to the dead `releases/tag/v0.1.0` link in finding 4.
- **Whether the `Store::replay` panic aborts in practice.** Finding 1 is read off the source: `src/store.rs:1498` indexes `self.tiles[index]` with no bounds check while the five sibling arms do check. I did not execute it because builds are out of scope. Verify with a one-line test calling `Store::replay` with `Event::Admit { supersedes: vec![TileId::from_raw(9999)], .. }`.
- **The arithmetic in finding 11** was done by hand from `Beta::mean`; running the two tiles through `Store::candidates` with equal fade would settle it.
- **What the committed `templates/*/target` artifacts contain.** I counted them and sampled paths; I did not scan the binaries for absolute paths, usernames or other local detail. A `strings` pass over `templates/*/target/debug` would confirm or refute leakage.
- **The real content of the pinned GitHub Actions.** `actions/checkout@v7`, `dtolnay/rust-toolchain@stable`, `rust-lang/crates-io-auth-action@v1`, `EmbarkStudios/cargo-deny-action@v2`, `obi1kenobi/cargo-semver-checks-action@v2` are mutable references; whether the upstream tags point at the code they claim to needs network access.
- **Whether `cargo deny` really runs with `--all-features` in CI.** `deny.toml` asserts "which is what the cargo-deny action runs by default"; the action's default `features` input is what makes that true, and confirming it needs the action's own documentation.
- **The `no_std` claim.** The crate is genuinely `#![no_std]` (`src/lib.rs:1`) so the compiler enforces it, but `tests/no_std.rs` is a `#![no_std]` *test binary* that still links the std test harness; it is not evidence about a real no-std target. Building for e.g. `thumbv6m-none-eabi` would be the real check, and CI never does it.

## Coverage

- **Area 1 — public API and documentation.** Covered: `src/lib.rs`, `src/doc/overview.md`, `README.md`, `src/doc/overview.md` and `book/src/chapter_3.md`, `chapter_5.md`, all module docs (`gate.rs`, `exchange.rs`, `stats.rs`, `servo.rs`, `sweep.rs`, `clock.rs`, `error.rs`, `fleet.rs`, `rng.rs`, `ids.rs`, `tile.rs`), `examples/persistence.rs`, `docs/RESULTS.md`, `docs/adr/0013`. Findings 6, 9, 11. Not reached: chapters 1, 2, 4, 6, 7, 8 line by line, and the remaining 14 example programs.
- **Area 2 — persistence and the event log.** Covered: all of `src/store.rs` (event enum, `apply`, `check`, `restore`, `compact`, `replay`), `src/exchange.rs`, `src/tile.rs`, `src/ids.rs`, `src/clock.rs`. Findings 1, 8, 10. Not reached: `tests/checkpoint.rs` and `tests/replay.rs` in full, and the concurrency story beyond the book's "not internally synchronised" note.
- **Area 3 — self-claims and their proof.** Covered: the "no panics on any input", determinism, `no_std` and consistent-gate claims in `src/lib.rs`, `src/error.rs:19`, `README.md` and `SECURITY.md`, checked against `src/stats.rs` (the decay/interval maths, checked against the worked numbers in `src/doc/overview.md` and `docs/RESULTS.md`), `src/rng.rs`, and `tests/properties.rs`. Findings 1, 11 (and the refusals on the property-test scope). Not reached: `src/probe.rs` in detail, and the conservation claims listed as untested in `docs/RESULTS.md`.
- **Area 4 — CI and release.** Covered: `.github/workflows/ci.yml`, `.github/workflows/release.yml`, `.github/dependabot.yml`, `docs/RELEASE.md`. Findings 7, 12. Not reached: the GitHub-side settings the workflows depend on (see Refusals).
- **Area 5 — repository governance and hygiene.** Covered: `git ls-files`, `git log`, `git tag`, `.gitignore`, `.github/` contents, `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`, `Cargo.toml`, both template manifests. Findings 2, 3, 12. Not reached: the two template crates' own `src/` and tests, and `benches/store.rs`.
- **Area 6 — changelog and provenance.** Covered: `CHANGELOG.md` against `Cargo.toml` and the git history and tags. Findings 4, 5 (plus the version drift in finding 6 and the supported-versions table in finding 3).
