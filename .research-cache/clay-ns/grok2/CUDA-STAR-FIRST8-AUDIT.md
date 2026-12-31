# CUDA-STAR-FIRST8-AUDIT — first eight SuperInstance listing names that start with `cuda-`

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T07:11:38Z`–`07:12:35Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 07:11:38 GMT` on `repos/cuda-a2a.headers`. Last GitHub `Date` header: `Thu, 31 Dec 2026 07:12:34 GMT` on `raw/cuda-attention/src__lib.rs.headers`. Cache: `sources/converge-20261230/cuda-star-first8/`. Method: `gh api --include` for `repos/SuperInstance/<name>`, default-branch commit, recursive `git/trees/<sha>?recursive=1`, and `contents/<path>?ref=<sha>` with `Accept: application/vnd.github.raw`. crates.io `/api/v1/crates/<name>` with User-Agent `grok-desk-research/1.0`. Sleep about 1.2s between `api.github.com` calls. No clone. No git. No `cargo test`. No GPU compile. No kernel launch. Claim-binder design files were not read. `ESTATE-AUDIT.md` was left unchanged (157 lines, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`). Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

`CUDA-STAR-FIRST8-AUDIT.md` was absent at write time. Cache directory `cuda-star-first8/` was absent at fetch start, so this pass fetched live bodies. Saved listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` was read and not re-fetched.

## Verdict `[verified-by-fetch]`

No opened body certifies a continuum Navier–Stokes residual.

The eight live trees are Rust fleet crates: A2A messaging, an actor mailbox, hill-climbing adaptation, token-bucket rate limits, artifact provenance, a text-to-bytecode assembler, an ATP double auction, and saliency attention. Each name starts with `cuda-`. Each live tree has **0** `.cu` / `.cuh` blobs. A Rust mailbox, a token bucket, or a bytecode assembler is a discrete host computation. A continuum Navier–Stokes residual certificate would have to state a continuum fluid residual. None of the 22 opened raw bodies does that.

Case-insensitive scan of those 22 opened raw bodies (8 README + 14 implementing) for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`: **0** line hits for every token. Saved: `meta/token-scan.json`.

## Listing recount `[measured]`

Saved listing is a list of **5600** dicts. Unique `name` values: **5598**. Duplicate names: `lau-agent-shell` ×2, `repo-docs` ×2. Filter: `name` starts with `cuda-`.

| Filter | Count |
|---|---:|
| listing rows | 5600 |
| unique listing names | 5598 |
| `name` starts with `cuda-` (case-sensitive) | 143 |
| `name` starts with `cuda-` (case-insensitive) | 143 |
| parent recount | 143 |

Recount first 8 alphabetically: `cuda-a2a`, `cuda-actor`, `cuda-adaptation`, `cuda-adaptive-rate`, `cuda-artifact`, `cuda-assembler`, `cuda-atp-market`, `cuda-attention`.

Parent first 8: the same eight names. Count agrees. First-8 list agrees. No recount disagreement. Last `cuda-` name: `cuda-world-model`. Saved: `listing/recount.json`, `listing/eight-names.json`.

Listing `cuda-` names are unique (143 unique of 143). The two listing duplicates sit outside this prefix.

| Name | listing `pushed_at` | listing language | listing `default_branch` | listing fork | listing description |
|---|---|---|---|---|---|
| `cuda-a2a` | 2026-04-13T17:19:24Z | Rust | `main` | true | Agent-to-Agent protocol — deliberative messaging with confidence propagation, trust scoring, fleet routing (Rust) |
| `cuda-actor` | 2026-04-13T17:19:38Z | Rust | `main` | true | Actor model — mailbox, spawn, supervision trees, message passing (Rust) |
| `cuda-adaptation` | 2026-04-13T17:20:02Z | Rust | `main` | true | Runtime self-adaptation — adaptive parameters, strategy switching, behavioral plasticity, hill-climbing (Rust) |
| `cuda-adaptive-rate` | 2026-04-13T17:19:33Z | Rust | `main` | true | Adaptive rate limiting for agent workloads — token-aware, model-specific backpressure |
| `cuda-artifact` | 2026-04-13T17:19:47Z | Rust | `main` | true | Post-human artifact layer — deliberation output becomes adaptive executable programs |
| `cuda-assembler` | 2026-12-27T16:00:25Z | Rust | `main` | true | Text-to-bytecode assembler for agent instruction sets — labels, data, confidence, biological ops (Rust) |
| `cuda-atp-market` | 2026-04-13T17:20:07Z | Rust | `main` | true | ATP energy market with circadian rhythms, apoptosis, and fleet pool for FLUX agent fleets |
| `cuda-attention` | 2026-04-13T17:20:11Z | Rust | `main` | true | Resource-limited attention — saliency scoring, habituation, change detection, focus modes (Rust) |

Live GitHub `pushed_at`, language, default branch, fork flag, archived flag, and description match the saved listing rows for all eight. `[verified-by-fetch]`

## Live / dead HTTP `[verified-by-fetch]`

`gh api repos/SuperInstance/<name>`. All eight returned HTTP 200. Dead HTTP 404: **0**. HTTP 403: **0**. Status 000: **0**. HTTP 409: **0**. Hosts stayed open. Retry sidecars: **0**. All `.err` files are empty.

| Name | GitHub | default branch | HEAD SHA | language | `pushed_at` | fork parent | tree HTTP | blobs | `.rs` | `.cu`/`.cuh` | crates.io |
|---|---|---|---|---|---|---|---:|---:|---:|---:|---|
| `cuda-a2a` | 200 | `main` | `f84ad2154d95dd7ae3fe93c093f6441725c12135` | Rust | 2026-04-13T17:19:24Z | `Lucineer/cuda-a2a` | 200 | 4 | 1 | 0 | 404 |
| `cuda-actor` | 200 | `main` | `0796388664fb48394c5e3f71c53a92d6ec259012` | Rust | 2026-04-13T17:19:38Z | `Lucineer/cuda-actor` | 200 | 4 | 1 | 0 | 404 |
| `cuda-adaptation` | 200 | `main` | `ddf360ab9dbd67bc712c22f2e05b32ea2a5fb32a` | Rust | 2026-04-13T17:20:02Z | `Lucineer/cuda-adaptation` | 200 | 4 | 1 | 0 | 404 |
| `cuda-adaptive-rate` | 200 | `main` | `2287dad29acf699f7be45596abb1542254a73dd1` | Rust | 2026-04-13T17:19:33Z | `Lucineer/cuda-adaptive-rate` | 200 | 4 | 1 | 0 | 404 |
| `cuda-artifact` | 200 | `main` | `0b7df9bf86a688950d4bd4cffacd95dc61b7b4bf` | Rust | 2026-04-13T17:19:47Z | `Lucineer/cuda-artifact` | 200 | 4 | 1 | 0 | 404 |
| `cuda-assembler` | 200 | `main` | `654c0e5521672c9b2bcfed5590bea8e66e88052e` | Rust | 2026-12-27T16:00:25Z | `Lucineer/cuda-assembler` | 200 | 9 | 3 | 0 | **200** `cuda-assembler` 0.2.1 |
| `cuda-atp-market` | 200 | `main` | `713c98a3a2d289085dee71fb73e89182ea09ab28` | Rust | 2026-04-13T17:20:07Z | `Lucineer/cuda-atp-market` | 200 | 10 | 5 | 0 | 404 |
| `cuda-attention` | 200 | `main` | `3dbd2972b1d06c6628677c47c213eaa0b9c7c736` | Rust | 2026-04-13T17:20:11Z | `Lucineer/cuda-attention` | 200 | 4 | 1 | 0 | 404 |

All eight recursive trees returned `truncated: false`. Each tree JSON `sha` equals the HEAD commit SHA. crates.io 404 bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`.

GitHub license field: MIT on all eight. GitHub `fork` is `true` on all eight. Parent metadata is from the live repo JSON.

crates.io `cuda-assembler` HTTP 200: `max_version` `0.2.1`, `newest_version` `0.2.1`, repository `https://github.com/SuperInstance/cuda-assembler`, license MIT, `exact_match: false`. Version 0.2.1 published `2026-12-27T16:18:55.218942Z`. Versions 0.1.0 and 0.1.1 name repository `https://github.com/Lucineer/cuda-assembler` and license `MIT OR Apache-2.0`. Saved: `crates/cuda-assembler.body`.

## HTTP counts `[measured]`

Recount of every `*.status` sidecar under this cache. First line of each status file is the code. Every fetch also has `.headers`, `.body`, `.err`, and `.url`. Sidecar completeness: 54 body files, 54 status files, 0 missing companions. Saved: `meta/http-counts.json`.

| Surface | Files | 200 | 404 | 403 | 0 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `repos/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `commits/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 22 | 22 | 0 | 0 | 0 | 0 |
| `crates/*.status` | 8 | 1 | 7 | 0 | 0 | 0 |
| **Total** | **54** | **47** | **7** | **0** | **0** | **0** |

Opened raw bodies: **22** (8 README + 14 implementing). Cap 8 implementing bodies was not reached. Every implementing candidate on every tree was opened. GitHub `api.github.com` calls: **46** (8 repo + 8 commit + 8 tree + 22 contents). crates.io calls: **8**. Fetch-log rows: 54. Retry true: 0.

## Token scan `[measured]`

Case-insensitive scan of the 22 opened raw bodies:

| Token | Line hits | Files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 0 | 0 |
| `residual` | 0 | 0 |

## What each fetched body actually computes `[verified-by-fetch]`

Sources were read as text. Crates were not built. Tests were not run. Numerical claims stay `[unverified]`.

### `cuda-a2a`

HEAD `f84ad2154d95dd7ae3fe93c093f6441725c12135`. Fork of `Lucineer/cuda-a2a`. Opened: `README.md`, `src/lib.rs`. Tree implementing candidates: 1. Cap not applied.

README.md:1-2 is two lines: A2A protocol, deliberative messaging, confidence, trust, fleet routing.

`src/lib.rs:5-16` names intent, confidence, trust, priority, and JSON payload. `:25-37` `A2AMessage` holds those fields plus TTL. `:41-62` `Intent` enumerates Observe through Release. `:66-76` `cooperativity` maps intents onto `[0,1]`. `:90-124` `TrustScore` starts at 0.5, grows by 0.02 on cooperation, drops by 0.1 on defection, and decays by `decay_rate` each tick. `:148-158` `Inbox::receive` drops the lowest-priority message at `max_size`, decrements TTL, and sorts by priority. `:220-230` `FleetRouter::route` delivers to the recipient inbox and records trust from `cooperativity() > 0.5`. `:259-262` `fuse_confidence` returns `1.0 / (1.0 / a + 1.0 / b)` when both inputs are positive. `:265-280` `negotiate` accepts when fused confidence and mean trust are both at least 0.3.

This is host-side agent messaging. It is not a fluid residual.

### `cuda-actor`

HEAD `0796388664fb48394c5e3f71c53a92d6ec259012`. Fork of `Lucineer/cuda-actor`. Opened: `README.md`, `src/lib.rs`. Tree implementing candidates: 1.

README.md:1-3 titles the actor model. README.md:11-14 lists `Envelope`, `Mailbox`, `ActorRef`, `ActorSystem`. README.md:20 clones `https://github.com/Lucineer/cuda-actor.git`. README.md:52 claims 10 unit tests. README.md:81 says MIT.

`src/lib.rs:27-33` `Envelope` carries from, to, msg_type, payload bytes, timestamp. `:42-63` `Mailbox` is a `VecDeque` with capacity; overflow increments `dropped` and returns false. `:67-72` supervision strategies are OneForOne, OneForAll, Resume, Stop. `:113-122` `spawn` inserts `{parent}/{name}` with mailbox capacity 1000. `:126-132` `send` delivers only when the actor is Running. `:158-171` `handle_failure` restarts one child, restarts all siblings, resumes, or stops.

This is an in-process actor map. It is not a fluid residual.

### `cuda-adaptation`

HEAD `ddf360ab9dbd67bc712c22f2e05b32ea2a5fb32a`. Fork of `Lucineer/cuda-adaptation`. Opened: `README.md`, `src/lib.rs`. Tree implementing candidates: 1.

README.md:1-2 is two lines: runtime self-adaptation, strategy switching, hill-climbing.

`src/lib.rs:8-14` lists adaptive learning rate, strategy switching, hill-climbing, plasticity, and feedback. `:21-30` `AdaptiveParam` stores value, bounds, learning rate, history, best value, best score. `:38-57` `update` keeps the value when score improves and otherwise nudges toward `best_value`. `:60-63` `perturb` adds scaled noise from `rand_f64`. `:121-145` `StrategyPool::report` may explore or switch when best fitness exceeds current by `switch_threshold`. `:203-223` `AdaptationController::feedback` ticks plasticity, updates params, and may switch strategy. `:266-270` `rand_f64` hashes `SystemTime` nanos.

This is scalar parameter search. It is not a fluid residual.

### `cuda-adaptive-rate`

HEAD `2287dad29acf699f7be45596abb1542254a73dd1`. Fork of `Lucineer/cuda-adaptive-rate`. Opened: `README.md`, `src/lib.rs`. Tree implementing candidates: 1.

README.md:1-3 titles token-aware adaptive rate limiting. README.md:11-13 lists `ModelLimit`, `RateDecision`, `AdaptiveRateLimiter`. README.md:19 clones `https://github.com/Lucineer/cuda-adaptive-rate.git`. README.md:40 lists `TokenBucket`. README.md:49 claims 5 unit tests. README.md:84 says MIT.

`src/lib.rs:1-4` tracks per-model token consumption and backpressure. `:12-17` `ModelLimit` stores tokens_per_minute, requests_per_minute, max_concurrent, error_retry_after_ms. `:28-37` private `TokenBucket` holds tokens, refill instant, concurrent count, recent errors. `:52-58` `refill` adds elapsed tokens and decays the error counter by 0.98. `:82-111` `check` refuses on concurrent cap, token deficit, or error rate above 0.3 after more than 10 recent releases. `:122-128` `release` subtracts tokens and records success or error. The five tests at `:158-199` cover allow, concurrent cap, release, token drain, and error-rate backoff.

This is a host token bucket. It is not a fluid residual.

### `cuda-artifact`

HEAD `0b7df9bf86a688950d4bd4cffacd95dc61b7b4bf`. Fork of `Lucineer/cuda-artifact`. Opened: `README.md`, `src/lib.rs`. Tree implementing candidates: 1.

README.md:1-2 is two lines: deliberation output becomes adaptive executable programs.

`src/lib.rs:1-2` says an artifact carries provenance, confidence, and self-modification. `:18-35` `Artifact` stores code text, confidence, provenance, agents, rounds, adaptation policy, and constraint lists. `:83-85` `is_deployable` requires confidence at least the threshold and an empty violated-constraint list. `:114-118` `rollback` restores code, confidence, and provenance length from a checkpoint. `:142-149` `ArtifactRegistry::deploy` deploys only when `is_deployable(0.7)`.

This is a provenance record around a code string. It is not a fluid residual.

### `cuda-assembler`

HEAD `654c0e5521672c9b2bcfed5590bea8e66e88052e`. Fork of `Lucineer/cuda-assembler`. Opened: `README.md`, `src/lib.rs`, `examples/contract_example.rs`, `tests/repairs.rs`. Tree implementing candidates: 3. All three opened.

README.md:1-3 titles a text-to-bytecode assembler. README.md:9 pins `cuda-assembler = "0.2"`. README.md:16-20 assembles `MOVI R0, 42` / `CINC R0` / `HALT` to `[0x58, 0, 42, 0, 0x16, 0, 0x01]`. README.md:23-24 says strings, fractional numbers, and BROADCAST payloads are not supported. README.md:28 points at CHANGELOG.md and crates.io. README.md:32 says MIT.

`src/lib.rs:1-44` documents two-pass assembly, register names `R0`..`R15`, and the operand-byte table. `:51-146` `Op` assigns bytes from `Nop = 0x00` through `Yield = 0x7A`, including confidence, A2A, instinct, gene, membrane, and ATP opcodes. `:392-430` `Assembler::assemble` clears labels, places labels in pass 1, and emits bytes in pass 2. `:655-657` a doctest include pulls `../README.md`.

`examples/contract_example.rs:1-6` assembles a four-line loop and asserts length 11. The comment names `CONTRACT.md`.

`tests/repairs.rs:12-17` asserts a jump to the next instruction has offset 0. `:20-37` rejects bad input. `:47-50` asserts BROADCAST does not shift later labels. `:59-101` compares 500 random programs against a hand layout.

This is a bytecode assembler. ATP / apoptosis / circadian opcodes here are instruction names. They are not a fluid residual.

### `cuda-atp-market`

HEAD `713c98a3a2d289085dee71fb73e89182ea09ab28`. Fork of `Lucineer/cuda-atp-market`. Opened: `README.md`, `src/lib.rs`, `src/apoptosis.rs`, `src/circadian.rs`, `src/pool.rs`, `tests/test_all.rs`. Tree implementing candidates: 5. All five opened.

README.md:1-3 titles an ATP energy market for FLUX fleets. README.md:10 suggests `cargo run --example basic_market`. README.md:18-23 writes the energy-budget tick and consume rules. README.md:26-31 writes trust-weighted buy/sell effective prices and midpoint clearing. README.md:50-54 writes generation `base_rate × (0.5 + 0.5 × cos(2π × phase))`. README.md:78-86 writes trust-floor, energy, and starvation apoptosis rules, then a neighborhood veto when quorum `> 0.6`. README.md:103 writes `trust_boost = ln(1 + total_contributed)`. README.md:113 says MIT.

`src/lib.rs:19-52` `EnergyBudget` clamps ATP into `[0, max_atp]`, ticks by `generation_rate`, and consumes only when ATP covers the amount. `:122-129` `effective_buy_price` is `max_price * (2.0 - trust)` and `effective_sell_price` is `min_price * (0.5 + 0.5 * trust)`. `:215-229` buy opcode comment `0x98`. `:234-245` sell opcode comment `0x99`. `:257-290` `clear` matches while best buy effective `>=` best sell effective and sets `p_clear` to the midpoint of those effective prices.

`src/circadian.rs:15-20` maps phase onto Resting / Awake / Active / Tiring. `:114-117` `modulate_generation` returns `base_rate * (0.5 + 0.5 * cos(2π phase))`. `:139-142` `advance_phase` wraps `(phase + ticks/period)` with `rem_euclid(1.0)`. `:199-212` `fleet_sync` returns the Rayleigh centroid length of the phases.

`src/apoptosis.rs:138-159` `check_agent` executes on trust below floor, or on low energy AND starvation at the limit; otherwise PrepareShutdown or Continue. `:214-232` `neighborhood_veto` vetoes only an Execute decision, and only when mean neighbor trust `> 0.6`. `:242-243` `graceful_shutdown_sequence` starts a drain of `fleet_pool.reserve * 0.1`.

`src/pool.rs:3` names opcodes `0xC3` / `0xC4` / `0xC5`. `:112-125` `contribute` adds to reserve and sets `trust_boost = ln(1 + total_contributed)`.

`tests/test_all.rs:1-3` claims 10 tests covering market clearing, circadian math, apoptosis, and pool ops. `:8-116` are those ten tests.

This is a scalar ATP ledger plus a double auction. Cosine generation is a metabolic schedule. It is not a continuum fluid residual.

### `cuda-attention`

HEAD `3dbd2972b1d06c6628677c47c213eaa0b9c7c736`. Fork of `Lucineer/cuda-attention`. Opened: `README.md`, `src/lib.rs`. Tree implementing candidates: 1.

README.md:1-2 is two lines: resource-limited attention, saliency, habituation, change detection, focus modes.

`src/lib.rs:9-16` lists budget, saliency, allocation, habituation, change detection, and focus modes. `:22-31` `AttentionCandidate` stores saliency, novelty, relevance, urgency, familiarity, age. `:34-39` `composite_score` weights those fields and discounts familiarity by up to 50%. `:44-70` `FocusMode` capacities are 7 / 5 / 3 / 1 with thresholds 0.2 / 0.35 / 0.5 / 0.7. `:100-103` familiarity is `1 - exp(-count * decay_rate)`, capped at 0.95. `:130-147` `ChangeDetector::update` returns a novelty score from deviation versus history std. `:180-221` `AttentionEngine::allocate` scores candidates, keeps those above the mode threshold, truncates to capacity, and splits `total_budget` in proportion to score.

This is agent attention allocation. The crate name contains `attention`. The opened code is not a CUDA attention kernel and not a fluid residual.

## Continuum NS residual certificate `[verified-by-fetch]`

| Name | What opened code computes | Continuum NS residual |
|---|---|---|
| `cuda-a2a` | A2A inbox, trust tick, confidence fuse, fleet route | no |
| `cuda-actor` | mailbox, spawn, supervision restart/stop | no |
| `cuda-adaptation` | bounded parameter hill-climb and strategy switch | no |
| `cuda-adaptive-rate` | per-model token bucket and error-rate backoff | no |
| `cuda-artifact` | code-string artifact, provenance, deploy threshold | no |
| `cuda-assembler` | two-pass text-to-bytecode assembler | no |
| `cuda-atp-market` | ATP budget, trust-weighted double auction, circadian cosine, apoptosis, fleet pool | no |
| `cuda-attention` | saliency score, habituation, focus-mode budget split | no |

A mailbox, a token bucket, a bytecode opcode table, or an ATP auction is a discrete host computation. None of the opened bodies states a continuum incompressible residual, a Leray projection, or a Navier–Stokes certificate.

## Disagreements left unsmoothed

- All eight names start with `cuda-`. All eight live trees have language Rust and **0** `.cu` / `.cuh` blobs. The prefix and the tree contents disagree.
- All eight live repos are forks of `Lucineer/<same-name>`. Listing `fork` is true. The SuperInstance trees were audited as SuperInstance names.
- `cuda-actor` README.md:20 clones `https://github.com/Lucineer/cuda-actor.git`. The live GitHub name is `SuperInstance/cuda-actor`.
- `cuda-adaptive-rate` README.md:19 clones `https://github.com/Lucineer/cuda-adaptive-rate.git`. The live GitHub name is `SuperInstance/cuda-adaptive-rate`.
- `cuda-adaptive-rate` README.md:11-13 lists `ModelLimit`, `RateDecision`, `AdaptiveRateLimiter`. README.md:40 lists `TokenBucket`. Opened `src/lib.rs:29` makes `TokenBucket` private.
- `cuda-adaptive-rate` `src/lib.rs:14` stores `requests_per_minute`. Opened `check` at `:82-111` never reads that field.
- `cuda-adaptive-rate` `src/lib.rs:110` allows a request without subtracting tokens. `:122-124` `release` subtracts `tokens_used`. The check path and the release path split the debit.
- `cuda-actor` `src/lib.rs:115` hard-codes spawned mailbox capacity 1000. `ActorSystem::new` at `:104-109` uses the caller `mailbox_capacity` only for the root actor.
- `cuda-a2a` `src/lib.rs:13-14` comments Bayesian fusion. `:259-262` `fuse_confidence` is `1.0 / (1.0 / a + 1.0 / b)`.
- `cuda-assembler` README.md:9 pins `"0.2"`. crates.io `max_version` is `0.2.1`. Cargo.toml was not opened.
- `cuda-assembler` README.md:28 says see CHANGELOG.md. The tree lists `CHANGELOG.md`. That file was not opened.
- `cuda-assembler` `examples/contract_example.rs:1` names `CONTRACT.md`. The tree lists `CONTRACT.md`. That file was not opened.
- `cuda-assembler` `src/lib.rs:1-2` places `#![forbid(unsafe_code)]` inside the crate doc comment that starts at line 1. HEAD commit message is `docs: CONTRACT.md + forbid(unsafe_code), example compile-verified, patch bump 0.`
- crates.io `cuda-assembler` 0.1.0 / 0.1.1 repository is `Lucineer/cuda-assembler` and license `MIT OR Apache-2.0`. Versions 0.2.0 / 0.2.1 repository is `SuperInstance/cuda-assembler` and license MIT. Live GitHub license field is MIT.
- crates.io `cuda-assembler` body records `exact_match: false` on a lookup of the exact crate name `cuda-assembler`.
- crates.io `cuda-assembler` 0.2.1 `notable_files` lists `src/lib.rs`, `README.md`, `CHANGELOG.md`. The live GitHub tree also lists `examples/contract_example.rs` and `tests/repairs.rs`.
- `cuda-atp-market` README.md:10 suggests `cargo run --example basic_market`. The live tree has no `examples/` path.
- `cuda-atp-market` README.md:42-47 maps phase 0.00 / 0.25 / 0.50 / 0.75 onto Midnight / Dawn / Noon / Dusk. Opened `src/circadian.rs:16-19` maps Resting to `p < 0.125 || p >= 0.75`, Awake to `[0.125, 0.375)`, Active to `[0.375, 0.625)`, Tiring to `[0.625, 0.75)`.
- `cuda-atp-market` `src/lib.rs:115-117` `EnergyTransaction::effective_price` is `price * (1.0 + trust_weight * 0.1)`. Clearing at `:290` uses the midpoint of buy/sell effective prices, not that method.
- Listing unique names 5598 versus 5600 rows. The duplicates are `lau-agent-shell` and `repo-docs`. They do not change the 143 `cuda-` count.
- Fetch-log UTC timestamps are second resolution. One consecutive GitHub pair shares the same UTC second. Mean consecutive gap is 1.24s. Sleep was configured at 1.2s from the previous call start.

## Gaps

- Crates were not built. Tests were not run. GPU compile and kernel launch were not attempted. The eight trees contain no CUDA source to compile.
- Cargo.toml, LICENSE, CHANGELOG.md, CONTRACT.md, ARCHITECTURE.md, and CI YAML were not opened. Crate version strings in Cargo.toml stay `[unverified]`.
- crates.io HTTP 404 means those seven crate names were absent at fetch time. It does not speak to GitHub tree contents. crates.io HTTP 200 for `cuda-assembler` is a registry record, not a GitHub tree read.
- Remaining listing `cuda-` names after this first 8, from `cuda-axiom` through `cuda-world-model`: 135 names. `[unverified]` for their trees.
- `ESTATE-AUDIT.md` was not edited.

## Unread paths

Unopened blobs on the eight trees, plus the remaining `cuda-` listing names:

1. `cuda-a2a`, `cuda-actor`, `cuda-adaptation`, `cuda-adaptive-rate`, `cuda-artifact`, `cuda-attention`: `Cargo.toml`, `LICENSE`.
2. `cuda-assembler`: `.github/workflows/ci.yml`, `CHANGELOG.md`, `CONTRACT.md`, `Cargo.toml`, `LICENSE`.
3. `cuda-atp-market`: `ARCHITECTURE.md`, `CHANGELOG.md`, `Cargo.toml`, `LICENSE`.
4. Listing `cuda-` names outside this first-8 cap, starting at `cuda-axiom` through `cuda-world-model` (135 names).

## Seams

1. A later `cuda-` pass can start at `cuda-axiom`. This pass closed only the first eight alphabetical `cuda-` names.
2. `cuda-assembler` is the only crates.io hit in this eight. GitHub HEAD, crates.io 0.2.1, and README `"0.2"` still disagree on the version pin. Cargo.toml and CHANGELOG.md remain unopened.
