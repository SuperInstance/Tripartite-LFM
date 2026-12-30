# Task A, stage 1 — arm: ethos
Lens: what this instance can afford and verify, and therefore what must be refused
Target: servo-mind 0.2.1 at ee2fd8d


Two things frame this review. First, the green gates listed in the brief are
all still green after this commit; none of the findings below is something
`cargo clippy`, the test suite, `cargo deny`, or `cargo doc` can catch.
Second, this arm's lens is *what this instance can afford and verify, and
therefore what must be refused*. So each finding asks: is the claim
checkable, at what cost, and what happens when it is wrong. A claim that
nothing in the repository can establish is a finding even where the code is
correct.

The most important result of the review is that **the crate's headline
guarantee was false and the gate that was supposed to be checking it was
checking something else**. `Store::replay` is the crate's trust boundary —
it is how a store is loaded from disk or received from another process — and
it was the one function that panicked on hostile input. The property tests
that the README and `SECURITY.md` both point at as the proof of "no panics
on any input" never once handed `Store::replay` a log the store had not
produced itself. Both holes are now closed, with regression tests.

Verification note: every command quoted below was run in
`.research-cache/playtest-repo` at ee2fd8d. Where a finding says
"measured", the numbers come from a test I wrote and then removed or
converted into a regression test; where a finding says "the API says", it is
the crate's own documented behaviour.

---

### 1. `Store::replay` panicked on a corrupted log that cited a tile past the end of the store
- **Area:** 2
- **Evidence:** `src/store.rs:1498` (pre-fix) read `if !self.tiles[index].is_active()` after `Self::tile_index(*cited)?`, which converts the id but never checks it is below `self.tiles.len()`. Every other arm of `check()` (`Event::Outcome`, `Retract`, `Pin`, `Sweep`, `Adopt`) does check the bound; only `Admit`'s `supersedes` list did not. Reproduced with a temporary test: `cargo test --test zz_ethos_probe -- --nocapture` printed `panicked at src/store.rs:1498:35: index out of bounds: the len is 1 but the index is 9999` and `caught_panic: true`.
- **Why it is a defect:** `Store::replay` is documented (`src/store.rs:912-925`) to return `Error::Replay` when a log "references an identifier before it was created". Instead it aborts the process. A log is a file on disk or bytes from another process; a truncated or hostile one is exactly the input this function exists to survive.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `check_citations` (`src/store.rs:1569-1590`) now bounds-checks the index and returns `Error::Replay { reason: "cited tile does not exist" }`. Regression test: `tests/replay.rs:237`.

### 2. `Store::replay` accepted a crafted log that reached a state the public API refuses to produce
- **Area:** 2, 3
- **Evidence:** The gate rejects a candidate that disproves a tile in another job or scope with `Rejection::ForeignCitation` (`src/store.rs:1082-1086`), but `check()` for `Event::Admit` only verified that the cited tile was active. Measured with a temporary test: the API answered `Rejected(ForeignCitation { cited: TileId(0) })`, and a hand-written log citing the same tile was accepted by `Store::replay`, producing `kitchen tile status = Superseded { by: TileId(1) }`.
- **Why it is a defect:** `SECURITY.md:25-30` names "any way for a crafted event log to produce a store state the API could not have produced itself" as a security-relevant defect class. It was reachable, and it is the class the crate's own property tests were credited with covering.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `check_citations` rejects a citation whose tile "fills a different job or scope", matching the gate exactly. Regression test: `tests/replay.rs:267`.

### 3. "No panics on any input" was not established by anything in the repository
- **Area:** 3
- **Evidence:** `README.md:88-92` claims "No panics on any input... This is checked by property tests that throw random operations and random identifiers at the store", and `src/lib.rs:25-29` states it as a guarantee. The property tests (`tests/properties.rs`) replay only `store.events()` — the store's own log (`tests/properties.rs:227`) — and `unknown_identifiers_are_errors_never_panics` (`tests/properties.rs:400`) exercises the public API with unknown ids but never calls `Store::replay` on anything the store did not produce. Finding 1 shows the guarantee was false.
- **Why it is a defect:** The claim is the crate's strongest selling point and is stated three times, but the mechanism offered as its proof cannot reach the code path that broke it. A reader deciding whether to put this crate in production is told a guarantee holds that nothing was checking.
- **Verdict:** real defect
- **Confidence:** 0.97
- **Fix:** Applied in part. The panic is fixed and now has a regression test; the claim is narrowed in `SECURITY.md:32-39` to say what the property tests do and do not cover.

### 4. `SECURITY.md` claimed the property tests cover crafted logs; they never did
- **Area:** 3, 6
- **Evidence:** `SECURITY.md:32-33` (pre-fix): "The first three are exactly what the property tests check (`tests/properties.rs`); a failing case with its seed is an ideal report." "The first three" are, in the section's own words, "any input that makes a public function panic", "any way a store can produce an event log that it cannot replay", and "any way for a crafted event log to produce a store state the API could not have produced itself". The property tests check none of the three as stated.
- **Why it is a defect:** This is the security policy's own statement of what is and is not tested. It overstates coverage in the direction that matters most — the one place a user would look to decide whether the crate is safe to depend on.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `SECURITY.md:32-39` now says what the property tests cover (the store's own log) and what they did not (a crafted log), and names the new cases in `tests/replay.rs`.

### 5. The tile-exchange protocol silently inflates a tile's evidence, and the docs assert the opposite
- **Area:** 2, 1
- **Evidence:** Measured with a temporary test: a tile with 200 recorded wins has `evidence = Beta { wins: 86.60, losses: 0.0 }`; exporting it and importing the bundle into a second store yields a tile with `evidence = Beta { wins: 200.0, losses: 0.0 }` — 2.3x the evidence of the tile it came from. `TileBundle` carries only `wins`/`losses` (`src/exchange.rs:90-118`), which `src/tile.rs:181-183` documents as "the raw count and never fades"; `Event::Adopt` re-deposits them as current, undecayed evidence. `src/doc/overview.md` nevertheless claimed a bundle "is adopted with its record, so an agent starts from the finder's evidence", and `src/exchange.rs` said "the bundle's record is added to it".
- **Why it is a defect:** The copy is stronger than the original, which is the opposite of what the crate's own theory says about copies ("a copy is not evidence", `src/exchange.rs:23-27`) and of what the docs promise. In a fleet, a tile that has been passed around ranks above the discovery it came from.
- **Verdict:** real defect
- **Confidence:** 0.93
- **Fix:** Partly applied. The docs now state what the bundle actually carries (`src/exchange.rs:20-22`, `src/exchange.rs:104-113`, `src/doc/overview.md` "Fleets"). The mechanism is *not* fixed: carrying the evaporated record needs a new `TileBundle` field, which is a breaking change to a public struct and therefore a decision for the maintainer, not a review fix.

### 6. Neither the event log, the checkpoint, nor the tile bundle carries a format version
- **Area:** 2, 6
- **Evidence:** `Event` (`src/store.rs:200`) is `#[non_exhaustive]` but has no version field; neither does `Checkpoint` (`src/store.rs:345`) nor `TileBundle` (`src/exchange.rs:90`). `Event` is serialised to JSON by the `serde` feature and the docs call the log "the audit trail" (`examples/persistence.rs:7-8`).
- **Why it is a defect:** There is no way to tell a log written by 0.2.x from one written by a future 0.3.x, and no way to migrate one. `#[non_exhaustive]` makes adding a variant a non-breaking *Rust* change while silently changing the *wire* format of every persisted store in the field. The crate's central promise — "a store's state is exactly the result of applying that log in order" — has no version anchor, so it cannot survive a release.
- **Verdict:** real defect
- **Confidence:** 0.90
- **Fix:** Not applied: this needs a design decision (a versioned envelope type plus migration functions) and would change the wire format the brief forbids changing. The smallest honest fix is a new `Log { version: u16, events: Vec<Event<P>> }` envelope and a `Store::replay_log` beside the existing `replay`, leaving `Event` untouched.

### 7. The persisted log has no integrity mechanism, yet the shipped example calls it an audit trail
- **Area:** 2
- **Evidence:** `examples/persistence.rs:55-56` and `:76` write the log with `fs::File::create` (truncate-in-place) plus `serde_json::to_writer_pretty`: no temporary file, no rename, no `fsync`, no checksum, no length or digest. The same file's header (`examples/persistence.rs:7-8`) says "The log is also the audit trail: it says which agent claimed what, when, and on what evidence."
- **Why it is a defect:** A truncating write loses the whole store if the process dies mid-write, and a log with no checksum cannot support the word "trail" — nothing distinguishes a log that was edited from one that was not. The crate is blameless for not doing I/O (`src/doc/overview.md` "What this crate does not do"), but the example it ships is the only guidance a user has, and it models an unauthenticated file as an audit trail.
- **Verdict:** probably real, needs a check
- **Confidence:** 0.80
- **Fix:** In the example, write to a temporary file in the same directory and rename it over the target, and change "audit trail" to "audit log" — or state plainly that the log is unauthenticated.

### 8. `TileBundle` drops `TileKind`, so a folded scope exports as an ordinary claim
- **Area:** 2
- **Evidence:** `TileKind` has `Claim` and `FoldedScope` variants, and `TileBundle` (`src/exchange.rs:90-118`) has no `kind` field. `Store::export` copies job, scope path, payload, origin, node, lineage, wins, losses and pinned, and nothing else. Importing such a bundle therefore creates a plain claim in the scope path, and the `Fold` relation the tile stood for is not carried.
- **Why it is a defect:** `src/doc/overview.md` says folding "is a change of vantage, not of contents", so the contents are the payload — but the tile's *kind* is part of what it is, and losing it means a folded room silently becomes a claim about a room.
- **Verdict:** probably real, needs a check
- **Confidence:** 0.72
- **Fix:** Either carry `TileKind` in the bundle, or have `Store::export` refuse a folded-scope tile rather than export a bundle that cannot round-trip.

### 9. The crate's evidence base is never executed by CI
- **Area:** 3, 4
- **Evidence:** `docs/RESULTS.md:10-14`: "Everything here is reproducible: each simulation is seeded, so it prints the same numbers on every machine." The four simulations live in `examples/sim_*.rs`; `.github/workflows/ci.yml` (pre-fix) had jobs `lint`, `test`, `msrv`, `docs`, `semver`, `supply-chain`, `templates`, `book`, `coverage`. None runs a simulation. `docs/RELEASE.md:35-36` makes re-running them a manual step at release time.
- **Why it is a defect:** The crate's default parameter values (`retention: 0.99`, `explore_rate: 0.05`) are justified entirely by these tables. The tables are reproducible — I ran all four and every number matched `docs/RESULTS.md` exactly — but nothing keeps them honest. A change to the decay model would land with the numbers stale and CI green.
- **Verdict:** real defect
- **Confidence:** 0.92
- **Fix:** Add a CI job that runs the four simulations and diffs their output against a checked-in expectations file. I verified the four runs are byte-identical to the published tables, so the expectations file can be the current output.

### 10. `docs/RESULTS.md` draws its headline conclusion from a difference below its own stated noise threshold
- **Area:** 3
- **Evidence:** `docs/RESULTS.md` "How to read the experiments": "differences of a few percentage points between neighbouring rows are within what another seed would move, and only differences of ten points or more, or ones that repeat across experiments, should be read as findings." The summary row read "1% evaporation is the right default | Not supported. 3% did better here". 3% is retention 0.97 at 82% overall against 0.99 at 78% — a **four-point** gap, from a **single seed** (`examples/sim_evaporation.rs:44`, `World::new(&start, 7)`).
- **Why it is a defect:** The page refutes its own conclusion by its own methodology. "Not supported" and "3% did better" are different claims, and only the first survives the ten-point rule. As written, the document's headline finding is a coin-flip presented as a result.
- **Verdict:** real defect
- **Confidence:** 0.88
- **Fix:** Applied. `docs/RESULTS.md:104` and `:252` now say the default is "not *established*" and that the four-point gap is "inside this page's own noise band". The deeper fix is to run every simulation over several seeds and report a spread.

### 11. The `no_std` claim was true but gated by nothing
- **Area:** 3, 4
- **Evidence:** The crate advertises `no_std` as a keyword and a crates.io category (`Cargo.toml`), and `README.md:98-100` says "The crate needs `alloc` and nothing else." Nothing in CI ever built it for a target without a standard library; `tests/no_std.rs` is an integration test, which links the std test harness, and its own comment (`tests/no_std.rs:15`) concedes "a std test harness can unwrap". I checked the claim by hand: `cargo build --target thumbv6m-none-eabi --no-default-features` succeeds.
- **Why it is a defect:** The claim is true and cheap to keep true, which is exactly why leaving it ungated is a defect: nothing would have caught a future `std::` import. A consumer deciding whether the crate fits a firmware build is told "no_std" on the strength of a host-target build.
- **Verdict:** real defect
- **Confidence:** 0.95
- **Fix:** Applied. A `no-std` CI job (`.github/workflows/ci.yml:55`) builds for `thumbv6m-none-eabi`.

### 12. The determinism guarantee holds for a reason the repository never states, and no gate checks it
- **Area:** 3
- **Evidence:** `README.md:92-95`: "A store is a pure function of its event log. There is no wall clock and no random hashing, so `Store::replay` rebuilds a store bit for bit... the same log produces the same store on every platform" (`src/lib.rs:27-30`). I checked what could break it: `grep -rn 'powi|powf|.exp()|.ln()|sqrt()' src/` finds only `sqrt` in `src/stats.rs` (IEEE-754 correctly rounded) and `Confidence::z()`, a `const fn` returning a fixed constant. The decay uses `stats::pow`, exponentiation by squaring over `f64` multiplication, which is deterministic. Ordering uses `total_cmp`. The test matrix (`ci.yml`) runs the same tests on Linux, macOS and Windows but never compares output across them.
- **Why it is a defect:** The guarantee is sound but rests on an unstated invariant — no libm transcendental on any path that affects state — and nothing enforces that invariant. The cross-platform CI matrix proves each platform is self-consistent, never that they agree.
- **Verdict:** not a defect (the claim is true; the invariant is unenforced)
- **Confidence:** 0.85
- **Fix:** State the invariant in `docs/DESIGN.md` and add a CI step that compares a fingerprint produced on one platform against a checked-in constant.

### 13. No conservation law is claimed, implemented, or contradicted
- **Area:** 3
- **Evidence:** `docs/RESULTS.md:255-261` lists "a conservation law across ecosystem boundaries" among the audit's ten claims and says it "remains open" and untested. A repository-wide grep for `conserv` finds only prose about "the conservative alternative" in ranking (`src/tile.rs:301`, `docs/adr/0013`, `docs/RESULTS.md:234`). The crate's decay maths is a plain geometric evaporation of a `Beta` record (`src/stats.rs`, `Beta::decayed`); no quantity is conserved across the store.
- **Why it is a defect:** None. Recorded explicitly because the brief asks about the conservation maths: the crate does not assert one, and `docs/RESULTS.md` is honest that the audited claim is untested. This is the model the other claims should follow.
- **Verdict:** not a defect
- **Confidence:** 0.95
- **Fix:** None.

### 14. The release workflow published the manifest's version under any tag pushed
- **Area:** 4
- **Evidence:** `.github/workflows/release.yml` (pre-fix) triggered on `tags: ["v*"]` and ran `cargo publish` with no comparison between `GITHUB_REF_NAME` and the version in `Cargo.toml`; the manifest version was read only to ask crates.io whether it was already published. Pushing `v9.9.9` on a tree whose `Cargo.toml` says `0.2.1` would have published `0.2.1`, or skipped it as already published, with no error either way.
- **Why it is a defect:** The tag is the only thing a consumer can see, and the crate's own `docs/RELEASE.md` says "Releases are tagged commits that the `release` workflow publishes to crates.io". Nothing tied the two together, so provenance was a convention nobody could check.
- **Verdict:** real defect
- **Confidence:** 0.95
- **Fix:** Applied. `.github/workflows/release.yml:28` refuses a tag that does not match the manifest, and fails the job with a clear error.

### 15. The release workflow asked for `id-token: write` but not `contents: read`, so its own checkout step could not authenticate
- **Area:** 4
- **Evidence:** `.github/workflows/release.yml:20-21` (pre-fix) declared only `permissions: { id-token: write }`. In GitHub Actions, naming any scope sets every unnamed scope to `none`, so the job's `GITHUB_TOKEN` carried no `contents` scope — while the step `- uses: actions/checkout@v7` clones with that token.
- **Why it is a defect:** The workflow had never run successfully (`docs/RELEASE.md` still lists the environment and the trusted publisher as setup that has not been done), so the defect was latent. Its first real run would have failed at the checkout, before reaching the publish step it exists for.
- **Verdict:** real defect
- **Confidence:** 0.80
- **Fix:** Applied. `.github/workflows/release.yml:21-24` asks for both `contents: read` and `id-token: write`.

### 16. Every third-party action was pinned to a mutable tag or branch, in the one job that can publish to crates.io
- **Area:** 4
- **Evidence:** `release.yml` (pre-fix) used `actions/checkout@v7`, `dtolnay/rust-toolchain@stable` and `rust-lang/crates-io-auth-action@v1`; `ci.yml` used `dtolnay/rust-toolchain@stable`, `obi1kenobi/cargo-semver-checks-action@v2`, `EmbarkStudios/cargo-deny-action@v2` and `taiki-e/install-action@mdbook`/`@cargo-llvm-cov`. A tag and a branch are both mutable references.
- **Why it is a defect:** The release job holds an OIDC token that crates.io will accept as proof of identity, and trusted publishing means *any* job in that workflow can mint it. A compromised or moved action reference in that job is a path to publishing an arbitrary crate version under this crate's name — the supply-chain attack the repository's own `deny.toml` and `cargo deny` gate exist to prevent, applied to the one place it was not applied. The repository enforces a licence and advisory policy on its Rust dependencies and none on the code that publishes it.
- **Verdict:** real defect
- **Confidence:** 0.90
- **Fix:** Applied for five of the six: `actions/checkout@3d3c42e…` (v7), `cargo-semver-checks-action@ca1782ea…` (v2), `cargo-deny-action@bb119f76…` (v2), `crates-io-auth-action@3268eb41…` (v1.0.6), `install-action@36323dbf…` (mdbook) and `@060e1ca5…` (cargo-llvm-cov). `dtolnay/rust-toolchain` is left floating and the reason is stated in a comment in `ci.yml:23-27`: the action reads the toolchain from the ref it is given, so a hash pin would also need an explicit channel, and `.github/dependabot.yml` already manages it by hand. Pinning it is a maintainer decision about toolchain freshness, not a review fix.

### 17. The artifact that actually ships was gated only by hand
- **Area:** 4
- **Evidence:** `cargo publish --dry-run` appeared only in `docs/RELEASE.md:12` and `:47`, as a manual step of the release checklist. No CI job ran it. The packaged crate is what crates.io receives, and it is assembled by `Cargo.toml`'s `exclude` list, which no test touches.
- **Why it is a defect:** Every CI gate tests the *source tree*. The publish step assembles a different tree from the same `Cargo.toml`, and a mistake in `exclude` (excluding a source file, or failing to exclude something) would be invisible until after the upload. `Cargo.toml`'s `exclude` is load-bearing and untested.
- **Verdict:** real defect
- **Confidence:** 0.88
- **Fix:** Applied. A `package` job (`.github/workflows/ci.yml:95`) runs `cargo publish --dry-run`. Verified locally: "Packaged 84 files, 513.3KiB (140.9KiB compressed)".

### 18. `main` has no branch protection, so every CI gate can be skipped
- **Area:** 4, 5
- **Evidence:** `gh api repos/SuperInstance/servo-mind-rs/branches/main/protection` returned `{"message":"Branch not protected","status":"404"}`. The `semver` job is additionally gated on `github.event_name == 'pull_request'` (`ci.yml:57`), so it does not run on a push to `main` at all.
- **Why it is a defect:** With `main` unprotected, the semver gate, the `cargo deny` gate, the package check and every test can be bypassed by pushing straight to `main`, and the release workflow publishes `main`. The whole CI surface is advisory. This is a repository setting, not a file, so it cannot be fixed in a commit.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Turn on branch protection for `main` with required status checks, and require the release environment to have reviewers. Also drop the `pull_request`-only condition from the semver job so it runs on pushes to `main` too.

### 19. The coverage job can never fail
- **Area:** 4
- **Evidence:** `ci.yml:110-111` (pre-fix) runs `cargo llvm-cov --all-features --summary-only`. There is no `--fail-under` and no comparison against a threshold; the job's exit status is the coverage tool's, which is zero whenever the tests pass.
- **Why it is a defect:** It is a green gate that catches nothing — the exact class of thing this review was asked to look for. It reads as a coverage guarantee and is not one.
- **Verdict:** real defect
- **Confidence:** 0.85
- **Fix:** Either add `--fail-under <n>` with a number the project is willing to defend, or delete the job so it does not read as a check.

### 20. The templates' dependency graphs are outside the dependency policy
- **Area:** 4, 5
- **Evidence:** `Cargo.toml` has no `[workspace]` section, so `templates/router-agent` and `templates/knowledge-cli` are separate crates. `cargo deny` (the `supply-chain` job) runs at the repository root and sees only the root crate's graph. `templates/knowledge-cli/Cargo.toml` adds `serde_json` with the `float_roundtrip` feature, and the `templates` CI job runs only `cargo fmt`, `cargo clippy` and `cargo test`.
- **Why it is a defect:** The repository states a dependency policy and enforces it on the library, but the two shipped template crates — which users are told to copy — resolve their own dependencies with no advisory check and no licence check.
- **Verdict:** real defect
- **Confidence:** 0.80
- **Fix:** Add a `[workspace]` with the templates as members, or run `cargo deny` inside each template directory in the `templates` job.

### 21. `Cargo.lock` is gitignored, so no build is pinned
- **Area:** 4, 5
- **Evidence:** `.gitignore` lists `Cargo.lock` with no path, so it is ignored at every level, including the two template crates, which are binaries. The root crate's dependencies float within their semver ranges: `serde = "1.0"`, `proptest = "1.12"`, `criterion = "0.8"`, `serde_json = "1.0"`.
- **Why it is a defect:** Every CI run and every release resolves those versions afresh. A newly published `serde` patch is what CI tested and what ships; a compromised or simply broken dev-dependency is picked up without a review. For a library, ignoring the lockfile is conventional; for the two template binaries and for the release job it is not.
- **Verdict:** real defect
- **Confidence:** 0.75
- **Fix:** Commit `Cargo.lock` for the two template crates and for the release path, or at minimum pin the dev-dependencies to exact versions in the release job.

### 22. 215 MB of build artifacts, including compiled ELF binaries, were committed to the repository
- **Area:** 5
- **Evidence:** `git ls-files | grep -c '/target/'` returned **655** of **752** tracked files; `du` over them gave **215M**. `file` reports ELF executables among them (`templates/knowledge-cli/target/debug/deps/knowledge_cli-daf6affd54697007`, `libserde_derive-940174e2484ba118.so`, and the `build-script-build` binaries). The commit that added them is `193efcb "chore: release v0.2.1"`. The cause is `.gitignore`: it listed `/target/`, which is anchored to the repository root and does not match `templates/*/target/`.
- **Why it is a defect:** Anyone who clones the repository to read the source, or to file an issue with a reproduction, downloads 215 MB of somebody else's build output — including binaries that a scanner will flag and that a reviewer may mistake for source. The release that was supposed to publish the crate is the release that committed the mess. (`Cargo.toml`'s `exclude` did keep the artifacts out of the published crate, so crates.io was not affected.)
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `.gitignore` now matches any directory named `target`, and the 655 files are untracked in commit `d2d905a`. The blobs remain in git history; `git filter-repo --path templates --invert-paths` would remove them, at the cost of rewriting both tags.

### 23. There is no `CODEOWNERS`
- **Area:** 5
- **Evidence:** `find . -iname CODEOWNERS` returns nothing; `.github/` contains only `ISSUE_TEMPLATE/`, `PULL_REQUEST_TEMPLATE.md`, `dependabot.yml` and `workflows/`.
- **Why it is a defect:** With `main` unprotected (finding 18) and no required reviewers on the `publish` environment, no file in the repository has a named owner. `release.yml:18-19` says "add the reviewers or protection rules you want there" — but the environment does not exist yet, so there is nothing to review against.
- **Verdict:** real defect
- **Confidence:** 0.85
- **Fix:** Add `.github/CODEOWNERS` naming the maintainer for `/`, `/.github/workflows/`, `/src/` and `/docs/`, and create the `publish` environment with required reviewers.

### 24. Release tags are lightweight, unsigned, and `v0.2.1` does not point at the release commit
- **Area:** 5, 6
- **Evidence:** `git cat-file -t v0.2.0` and `git cat-file -t v0.2.1` both return `commit`, not `tag`: both are lightweight tags, with no annotation and no signature. `v0.2.1` resolves to `799affa "Fix the release workflow's crates.io lookup"`; the commit that is actually the release, `193efcb "chore: release v0.2.1"`, is not tagged at all. `v0.2.0` resolves to `8c4e023 "Allow Unicode-3.0 in the dependency policy"`, not to `af7defd "Import servo-mind v0.2.0 as packaged"`.
- **Why it is a defect:** A lightweight tag is a mutable pointer with no provenance: anyone with push access can move it, and nothing records what was published. The tag a consumer sees (`v0.2.1`) points at a workflow-fix commit rather than the release commit, so "the tag is the release" is an inference, not a fact — and the workflow now enforces only the weaker tag-to-manifest-version correspondence.
- **Verdict:** real defect
- **Confidence:** 0.88
- **Fix:** Create annotated, signed tags (`git tag -s v0.2.1 -m "v0.2.1"`) and record in `docs/RELEASE.md` that the tag is made on the release commit itself.

### 25. The `0.1.0` changelog section describes a release that never happened
- **Area:** 6
- **Evidence:** `https://crates.io/api/v1/crates/servo-mind` reports `"num_versions": 2`, `"versions": [4435049, 4434739]` — 0.2.1 and 0.2.0 — and `"created_at": "2026-12-29T00:31:34Z"`, which is 0.2.0's own publish time. There is no 0.1.0 on crates.io, not even yanked. `https://api.github.com/repos/SuperInstance/servo-mind-rs/tags` returns exactly `v0.2.0` and `v0.2.1`; `/releases` contains only v0.2.1. Yet `CHANGELOG.md` carried a full `## [0.1.0]` section describing 11 features.
- **Why it is a defect:** A changelog is a record of what shipped. This one records a version that did not ship, with a full feature list, which a reader takes as "these are in the current crate". It also made the crate's own security policy name a supported version that no user could have installed.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. The section is now headed `## 0.1.0 — never published` (`CHANGELOG.md:108`) and says so.

### 26. Two changelog links pointed at a `v0.1.0` that does not exist
- **Area:** 6
- **Evidence:** `CHANGELOG.md:108-109` (pre-fix): `[0.2.0]: https://github.com/SuperInstance/servo-mind-rs/compare/v0.1.0...v0.2.0` and `[0.1.0]: https://github.com/SuperInstance/servo-mind-rs/releases/tag/v0.1.0`. The base tag `v0.1.0` does not exist in the repository (finding 25), so the compare URL has no base and the release URL 404s.
- **Why it is a defect:** Dead links in a changelog are the first thing a reader checks to decide whether the project maintains its own history. Two of them pointed at a tag that never existed.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `[0.2.0]` now points at the `v0.2.0` release and the `[0.1.0]` link definition is gone, because the section no longer claims a release.

### 27. The 0.2.1 entry gives a false reason for its own fix
- **Area:** 6
- **Evidence:** `CHANGELOG.md:14-15` (pre-fix): "The quick start in `README.md` asked for `servo-mind = "0.1"`, which does not resolve now that `0.2.0` is on crates.io." The crate was *created* on crates.io at 0.2.0 (`created_at` equals 0.2.0's publish time), and 0.1.0 was never there. So `"0.1"` never resolved and the arrival of 0.2.0 did not change that; cargo's requirement `"0.1"` means `>=0.1.0, <0.2.0`, which would have matched a 0.1.0 had one existed.
- **Why it is a defect:** The changelog gives a cause that did not happen, which makes the reader reconstruct a release history that never existed — the same error as finding 25, one level down.
- **Verdict:** real defect
- **Confidence:** 0.95
- **Fix:** Applied. `CHANGELOG.md:38-39` now says `"0.1"` "never resolved: `0.1.0` was never published."

### 28. `SECURITY.md` named a supported version that no user could install
- **Area:** 6, 5
- **Evidence:** `SECURITY.md:5-7` listed `| 0.1.x | yes |` under "Supported versions", while the crate was at 0.2.1 and 0.1.0 had never been published.
- **Why it is a defect:** The supported-versions table is the promise that fixes land for the version you are running. It named a version that does not exist and did not name the one that does, so a user on 0.2.1 was reading a table that said nothing about them.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `SECURITY.md:7` now reads `| 0.2.x | yes |`.

### 29. The whole git history is six commits on one day, and the changelog describes work with no history behind it
- **Area:** 6, 5
- **Evidence:** `git log --format='%h %ad %s' --date=iso` returns six commits, all dated 2026-12-28 between 15:07 and 15:50 -0900, beginning with `af7defd "Import servo-mind v0.2.0 as packaged"`. The `## [0.1.0]` and `## [0.2.0]` sections of `CHANGELOG.md` — the whole 0.2.0 feature list — correspond to no commit in this repository. The 0.1.0 section also carries no date, unlike every other section.
- **Why it is a defect:** The repository's own history is the strongest evidence a changelog can have, and here it was severed: the project was imported as a package. A reviewer can therefore verify *that* 0.2.1 shipped, but nothing in the repository can show *how* 0.1.0 or 0.2.0 were built, by whom, or from what. A changelog entry with no history behind it is an assertion, and this lens says an assertion nothing can establish should be refused.
- **Verdict:** real defect
- **Confidence:** 0.90
- **Fix:** Not fixable in a commit. Either import the upstream history or state in `CHANGELOG.md` that the history before 0.2.0 was not imported.

### 30. The "0.1 release" status line in the crate's own documentation
- **Area:** 1
- **Evidence:** `src/lib.rs:38` read `//! This is a \`0.1\` release.` while `Cargo.toml:4` says `version = "0.2.1"`. `src/lib.rs` is included in the crate's rustdoc, so this line is the first thing on the docs.rs page.
- **Why it is a defect:** The crate's own front page says it is a version it stopped being at 0.2.0, on a crate published as 0.2.1. It is the cheapest possible signal that the documentation is not read against the code.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `src/lib.rs:38` now says "This is a pre-1.0 release", which cannot go stale on the next version bump.

### 31. The crate's long-form overview lists three kinds of blind spot; there are four
- **Area:** 1
- **Evidence:** `src/doc/overview.md:176-178` (pre-fix) said `blind_spots` lists knowledge "in three kinds: a tile whose interval is wide (a boundary), a scope with no active tiles (coverage), and a job with two or more active tiles the evidence has not separated (consistency)". `ProbeTarget` (`src/probe.rs:62-81`) has four variants, the fourth being `Uncontested` — added in 0.2.0 and recorded in `CHANGELOG.md:75-77`. `Store::blind_spots`'s own doc comment (`src/probe.rs:222-227`) also listed only three.
- **Why it is a defect:** `src/doc/overview.md` is included into the crate's rustdoc (`src/lib.rs:4`) and is the crate's longest explanation. A user choosing a blind spot to probe reads a list that omits one of the four kinds the API returns.
- **Verdict:** real defect
- **Confidence:** 1.00
- **Fix:** Applied. `src/doc/overview.md:176` now says "in four kinds" and names the uncontested job; `src/probe.rs:227` names it in the method's ordering.

### 32. Dependabot security updates are switched off on the repository
- **Area:** 5
- **Evidence:** `https://api.github.com/repos/SuperInstance/servo-mind-rs` returns `"security_and_analysis": {"secret_scanning": {"status": "enabled"}, "secret_scanning_push_protection": {"status": "enabled"}, "dependabot_security_updates": {"status": "disabled"}`. The repository's `.github/dependabot.yml` updates cargo and GitHub Actions dependencies weekly, but only for version updates.
- **Why it is a defect:** The repository runs `cargo deny` to catch advisories, but a human has to notice the advisory and open the update. This is a repository setting, not a file, so it is not fixable in a commit.
- **Verdict:** probably real, needs a check
- **Confidence:** 0.70
- **Fix:** Enable "Dependabot security updates" in the repository settings.

### 33. The published example writes the log non-atomically and calls it an audit trail
- **Area:** 2, 1
- **Evidence:** See finding 7; the same defect, reached from the README's "Learn it" section, which sends users to `examples/persistence.rs` as the way to "save, load, and compact a store".
- **Why it is a defect:** The example is the documentation. A user who follows it gets a non-atomic write for their only copy of the store.
- **Verdict:** probably real, needs a check
- **Confidence:** 0.75
- **Fix:** Not applied: this is a change to an example's behaviour rather than a defect in the library, and the brief asks for a focused commit. The example should write to a temporary file and rename it, and should stop calling the log an audit trail.

### 34. The event log grows without bound and compaction is manual and undiscoverable
- **Area:** 2
- **Evidence:** `Store::log` is a `Vec<Event<P>>` that only grows; `Store::compact()` (`src/store.rs:1348`) rewrites it, and nothing calls it automatically. `src/doc/overview.md` does say "The log grows with the store", and `examples/persistence.rs` demonstrates compaction after 3,000 requests.
- **Why it is a defect:** The behaviour is documented, so this is not an undisclosed defect. It is listed because it is a real cost a caller must budget for, and because `Store::compact` is the only mitigation and nothing in the API surfaces when it is needed.
- **Verdict:** not a defect (documented behaviour)
- **Confidence:** 0.80
- **Fix:** Optional. A `Store::log_len()` accessor and a note in `README.md` about when to compact would make the cost visible.

---

The commit for this review is `d2d905a`, "fix: harden Store::replay and align
the docs, CI, and release with the code". It applies the fixes marked
"Applied" above and nothing else: no `Event` variant was added, no field of
a public struct was added or removed, `Store::replay`'s signature is
unchanged, and the only behavioural change in the library is that
`Store::replay` now returns `Error::Replay` where it previously panicked
or accepted an impossible state. Findings marked "Not applied" are either
repository settings that no commit can change, or changes that need a design
decision the brief puts out of scope (a versioned log format, a new
`TileBundle` field).

## Refusals

Things I suspected but could not verify, and what would verify them.

1. **Whether `servo-mind` 0.1.0 ever existed as source anywhere.** The
   repository's history starts at `af7defd "Import servo-mind v0.2.0 as
   packaged"`, so the 0.1.0 changelog section has no commit behind it
   (finding 29). I verified it never reached crates.io and has no GitHub tag
   or release; I could not verify whether it was developed and withheld, was
   a different package, or was never written. *Would verify it:* the upstream
   repository's history before the import, or the maintainer's local clone.
2. **Whether the `publish` GitHub environment and the crates.io trusted
   publisher exist.** `docs/RELEASE.md:20-27` lists both as setup still to
   do, and the release workflow has evidently never run (0.2.0 and 0.2.1
   were published by hand, per `docs/RELEASE.md:8-10`). I could not read
   the environment list or the crates.io trusted-publisher list from here.
   *Would verify it:* `gh api repos/SuperInstance/servo-mind-rs/environments`
   with admin rights, and the crate's settings page on crates.io.
3. **Whether the committed build artifacts leak anything.** I established
   that 655 files totalling 215 MB of Cargo output are in the history
   (finding 22) and that they contain ELF binaries. I did not grep the
   blobs for credentials, absolute paths from the build machine, or source
   strings. GitHub reports secret scanning and push protection as enabled,
   which covers the hosted side. *Would verify it:* `git log --all -p |
   grep` over the object store for token-shaped strings, or
   `gitleaks detect` over the full history.
4. **How much of the simulations' result is seed noise.** I ran each of the
   four simulations once and every number matched `docs/RESULTS.md` exactly,
   which confirms reproducibility but says nothing about the spread. The
   seeds are hard-coded (`examples/sim_evaporation.rs:44` and the
   equivalents), so measuring the spread needs the examples to take a seed
   argument. I did not do that, so finding 10 rests on the document's own
   stated ten-point rule rather than on a measured variance.
   *Would verify it:* parameterise the seed in `examples/common/mod.rs` and
   run each simulation over, say, 50 seeds, reporting mean and spread.
5. **Whether the template crates' dependency graphs contain anything
   objectionable.** I established that they are outside `cargo deny`'s reach
   (finding 20) but did not resolve their graphs. *Would verify it:* run
   `cargo deny check` inside each `templates/*` directory.
6. **Whether the crate builds for a bare-metal target with the `serde`
   feature on.** The `no-std` CI job I added tests
   `--no-default-features` only. `serde` is `default-features = false`
   with `alloc`, so it should, but I did not test it. *Would verify it:*
   `cargo build --target thumbv6m-none-eabi --features serde`.
7. **Whether `dtolnay/rust-toolchain` can be SHA-pinned.** I left it
   floating (finding 16) because the action reads the toolchain from the ref
   it is given. Pinning it would need an explicit `toolchain:` input, which
   I could not test here. *Would verify it:* a trial run of the workflow on a
   branch.
8. **Whether the CI workflow YAML I rewrote is valid as written.** I
   verified the two files parse as YAML and that every pinned SHA resolves
   to a real commit in the named repository, but I could not execute the
   workflows. *Would verify it:* a push to a branch and a look at the run.
9. **Whether the `no_std` test file's name overclaims.** `tests/no_std.rs`
   is titled "the whole API works without std" but exercises a subset
   (admit, outcome, advance, probe, servo, sweep, best, replay) and does not
   touch fold, unfold, export, import, choose or convergence. I judged this
   below the threshold of a finding because the crate is `#![no_std]`
   unconditionally, so the untested items are no-std by construction — but I
   did not rewrite the test name.
10. **Every prose claim in `book/` and `docs/DESIGN.md`.** I verified that
    all eight book chapters are wired into the doctest suite
    (`src/lib.rs:89-124`) and that the design notes are too
    (`src/lib.rs:84`), so the code blocks are exercised. I did not check
    each narrative claim in the book against the implementation. *Would
    verify it:* a line-by-line read of `book/src/chapter_*.md` and
    `docs/DESIGN.md` against the modules they describe.
11. **The internals of `src/servo.rs`, `src/fleet.rs`, `src/probe.rs`
    and `src/sweep.rs`.** I read them only where a finding or a citation
    needed it. The servo, convergence and sweep each carry their own
    self-claims; a full audit of them would take a second pass. *Would
    verify it:* the same treatment I gave `src/store.rs`, `src/exchange.rs`
    and `src/tile.rs`.

## Coverage

Areas covered, and what I did not reach.

1. **Public API and documentation** — covered. `src/lib.rs`,
   `src/doc/overview.md`, `README.md`, `Cargo.toml`, `src/doc/overview.md`'s
   four `ProbeTarget` variants, the blind-spot ordering, the exchange
   protocol's prose, and the `book/` wiring. Not reached: a line-by-line
   check of every narrative claim in `book/` and `docs/DESIGN.md` (refusal
   10), and `src/servo.rs`/`src/fleet.rs`/`src/probe.rs`/`src/sweep.rs`
   internals (refusal 11).
2. **Persistence and the event log** — covered for the parts that decide
   trust: `Store::replay`'s validation (`src/store.rs` `check()`,
   `check_citations`), `Event::Checkpoint`/`Store::compact`/`restore`, the
   absence of a format version, `TileBundle` and `Store::import`/`export`,
   and the example that writes the log to disk. Not reached: the
   `Checkpoint::check` invariants in detail — in particular, it does not
   validate that a checkpoint's tiles refer to scopes and agents that exist,
   so a crafted checkpoint may still be able to produce a store the API
   could not; I did not confirm this because `Tile`'s fields are private
   and forging one needs the `serde` path.
3. **Self-claims and their proof** — covered. "No panics on any input",
   `no_std`, determinism (including the check that the decay maths uses no
   libm transcendental), the evidence base in `docs/RESULTS.md` and the
   four simulations (all four run and matched), the decay maths, and the
   question of a conservation law (there is none claimed). Not reached: the
   theory's own claims in `servo-mind-theory` and `dog-food-audit`, which
   are separate repositories; I took `docs/RESULTS.md`'s account of them as
   given.
4. **CI and release** — covered. Both workflows line by line, the action
   pinning, the token permissions, what is and is not gated, the release
   provenance chain (tag → manifest version → crates.io), and what a
   compromised action or a stolen OIDC token could do in the release job. Not
   reached: executing the workflows, and the crates.io trusted-publisher
   configuration (refusal 2).
5. **Repository governance and hygiene** — covered. Tags (lightweight,
   unsigned, misplaced), branch protection (verified absent), `CODEOWNERS`
   (verified absent), committed artifacts (655 files, 215 MB), `.gitignore`,
   `dependabot.yml`, secret scanning and Dependabot security updates (both
   read from the GitHub API), licensing (`LICENSE`, `Cargo.toml`'s
   `license = "MIT"`, `deny.toml`'s allow-list). Not reached: the
   `publish` environment's reviewer configuration, and the `servo-mind` /
   `servo-mind-theory` / `dog-food-audit` repositories' own governance.
6. **Changelog and provenance** — covered. `CHANGELOG.md` against
   `Cargo.toml`, the git history, the crates.io version list, the GitHub
   tags and releases, the dead comparison links, and the undated section.
   Not reached: whether the 0.2.0 feature list is *accurate* as well as
   unverifiable — I could confirm that those changes exist in the code, but
   not that they were made as described.
