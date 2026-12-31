# grok2 certificate-family audit — core / substrate crates

Access: **2026-12-31T04:14Z–04:19Z** (host clock; user calendar date 2026-12-30 AKST).
Method: live `gh api repos/SuperInstance/<name>`, `gh api repos/SuperInstance/<name>/commits/HEAD`, recursive git trees, and `https://raw.githubusercontent.com/SuperInstance/<name>/<HEAD sha>/<path>`. crates.io: `curl -sS -A 'grok2-audit' -o /tmp/crate-<name>.json -w '%{http_code}' https://crates.io/api/v1/crates/<name>`.
Local cache used only as a pointer, then discarded for live facts:
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/audit/src/`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/estate-analysis-certs.md` (listed honest-core **0.1.1 / 0.1.1**; live re-fetch is **0.1.2 / 0.1.2**)
- `/home/proart/repofix2/sync/repos/interval-core` present, local `Cargo.toml` version **0.1.1** (lags GitHub HEAD **0.1.2**)
- `/home/proart/repofix2/sync/repos/honest-core` **absent**

Evidence label for fetched GitHub / crates.io / raw-content facts: **[verified-by-fetch]**.
This file is one-lens evidence, not a program conclusion. No tests were re-run. RESULTS.md numbers below are the crate’s own ledger text.

Stars / tags: not requested. Observed in passing: no GitHub releases on any of the seven; tags only `honest-core` `v0.1.1` and `e-fixed` `v0.1.1`. [verified-by-fetch]

## Compact table

| repo | HEAD sha | branch | last push | Cargo.toml | crates.io max | crates.io HTTP | RESULTS.md | no_std | README vs source |
|---|---|---|---|---|---|---|---|---|---|
| interval-core | `199cbacf9d2ad65f5eaac2abacdfc1ca0255d3c3` | main | 2026-12-30T16:42:18Z | 0.1.2 | 0.1.2 | 200 | yes | yes | README/lib still say v0.1.0; CHANGELOG stops at 0.1.1 and says “Not published” |
| honest-core | `d78a1309e620893d96524dc80cbffdc1e72c939f` | main | 2026-12-31T02:18:44Z | 0.1.2 | 0.1.2 | 200 | no | yes | README omits 0.1.2 locus (`WhereMeasured`/`CertRow`); lib docs say “five things” vs README “seven things” |
| e-process | `1bf16d02d1a81bd4719993ab5d93293f46231bc1` | main | 2026-12-29T18:00:35Z | **0.1.3** | **0.1.4** | 200 | no | **no** (std, `Vec`, f64) | GitHub README pins `"0.1.3"`; crates.io 0.1.4 README pins `"0.1.4"`; GitHub HEAD lacks 0.1.4 `ln_1p` guard fix |
| e-fixed | `270c16d71875898700981eeacb17dd232681beaf` | main | 2026-12-30T07:26:07Z | 0.1.1 | 0.1.1 | 200 | no | yes | README matches crate claim; HEAD adds `rounding-budget/` not in published 0.1.1 include list; CHANGELOG marks 0.1.0 “unreleased” after 0.1.1 |
| exact-units | `7b0a813c1b6f00d7c57aae39ddc60610e1e2b9f1` | main | 2026-12-30T16:42:16Z | 0.1.2 | 0.1.2 | 200 | yes | yes | README, lib docs, `unit.rs`, RESULTS still say 0.1.0; CHANGELOG stops at 0.1.1 |
| continued-fractions | `e23291e9851e6b89de1517ee584eca0f35063e52` | main | 2026-12-30T16:42:20Z | 0.1.1 | 0.1.1 | 200 | yes | yes | README/lib/RESULTS say “no floating point anywhere in the library”; `dyadic.rs` and `Rational::to_f64` use `f64`; RESULTS/CHANGELOG still 0.1.0 |
| deterministic-transcendental | `411a564558bfbd9ccdef8432746d9ad0dcdfbbf6` | main | 2026-12-30T16:42:06Z | 0.1.2 | 0.1.2 | 200 | yes | yes | README v0.1.0; CHANGELOG stops at 0.1.1; RESULTS still says crates.io name HTTP 404; lib claims “provably encloses” while CHANGELOG says ε bounds are not machine-checked |

All seven GitHub repos exist, public, default branch `main`. [verified-by-fetch]

## Fetch failures / non-200 bodies (quoted exactly)

Missing `RESULTS.md` (raw GitHub at HEAD sha):

- honest-core `RESULTS.md`: `404: Not Found`
- e-process `RESULTS.md`: `404: Not Found`
- e-fixed `RESULTS.md`: `404: Not Found`

Other non-200 raw fetches:

- deterministic-transcendental `Cargo.toml.orig`: `404: Not Found`
- e-process GitHub HEAD `CHANGELOG.md`: `404: Not Found`
- e-process GitHub HEAD `tests/guard_verdict_families.rs`: `404: Not Found`
- e-process GitHub HEAD `tests/guard_properties.rs`: `404: Not Found`

crates.io API for all seven names: HTTP **200**. [verified-by-fetch]
`gh api repos/SuperInstance/<name>` for all seven: success. [verified-by-fetch]
Recursive trees: `truncated: false` for all seven. [verified-by-fetch]

---

## 1. interval-core

- GitHub: https://github.com/SuperInstance/interval-core [verified-by-fetch]
- HEAD: `199cbacf9d2ad65f5eaac2abacdfc1ca0255d3c3` (commit 2026-12-30T16:42:19Z, `CI: add GitHub Actions workflow (test + clippy + fmt)`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-30T16:42:18Z`. License field: Apache-2.0 (Cargo: MIT OR Apache-2.0). [verified-by-fetch]
- Cargo.toml version: **0.1.2** (`Cargo.toml:5`). [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.2**, newest 0.1.2, updated `2026-12-30T14:59:46.959636Z`, checksum `a79aca16aecd590678f5f89743b423c415e499921a7f69973480413842a32375`. Versions 0.1.0 / 0.1.1 / 0.1.2, none yanked. [verified-by-fetch]
- RESULTS.md: **exists** (tree + raw HTTP 200). Header: `# RESULTS.md — interval-core (RND Round-2, task ic-02)`. Crate ledger text records 2634-op conformance / 0 containment violations. Not re-run here. [verified-by-fetch]
- no_std: **yes**. `src/lib.rs:61` `#![no_std]`; `src/lib.rs:62` `#![forbid(unsafe_code)]`. Zero `[dependencies]`. [verified-by-fetch]

**Implemented enclosure claim.** Checked `i128` interval arithmetic with outward rounding: `div`/`sqrt` endpoints are floor of the true lower bound and ceil of the true upper bound, so the returned interval is a superset of the true image; endpoints are integers, so values finer than 1.0 quantize. `src/lib.rs:3-8`, `src/lib.rs:19-25`, `src/arith.rs:156-164`, `src/funcs.rs:160-163`. [verified-by-fetch]

**README vs source.**
- README `README.md:10` still says “Round-2 R&D crate (v0.1.0)” while Cargo.toml is 0.1.2.
- CHANGELOG lists only `[0.1.1]` and `[0.1.0]`; `CHANGELOG.md:31` still says “Not published” while crates.io has 0.1.2.
- Enclosure wording itself agrees: README `README.md:3-8` and `README.md:25-30` match `src/lib.rs:3-8` and `src/lib.rs:19-25` (integer endpoints, outward rounding, not exactness).

Local pointer `/home/proart/repofix2/sync/repos/interval-core/Cargo.toml` version 0.1.1 lags live HEAD 0.1.2. Not used as live evidence.

---

## 2. honest-core

- GitHub: https://github.com/SuperInstance/honest-core [verified-by-fetch]
- HEAD: `d78a1309e620893d96524dc80cbffdc1e72c939f` (commit 2026-12-30T23:47:32Z, `honest-core 0.1.2: additive measurement locus (WhereMeasured, CertRow/HCERT1); snapshot from published tarball`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-31T02:18:44Z`. License: MIT. Tag `v0.1.1` present; no GitHub release. [verified-by-fetch]
- Cargo.toml version: **0.1.2** (`Cargo.toml:16`; cargo-normalized). `Cargo.toml.orig` also `version = "0.1.2"`. [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.2**, updated `2026-12-30T23:47:00.157033Z`, checksum `1fadb8ae8566dec99ffaa2a59133844d53e8469182cc49fe32cc7471af01001f`. Versions 0.1.0 / 0.1.1 / 0.1.2, none yanked. [verified-by-fetch]
- RESULTS.md: **absent**. Raw body: `404: Not Found`. Tree has no `RESULTS.md`. [verified-by-fetch]
- no_std: **yes**. `src/lib.rs:38` `#![no_std]`; optional `std` feature. Zero dependencies. [verified-by-fetch]

**Implemented certificate claim.** `Cert` is a typed bound (`kind`, `unit`, exact rational `Value`) with no `Add`; combining requires a named `Rule`. The crate also ships a closed `Refusal` vocabulary and a domain-separated SHA-256 `Chain` whose `Verifier` names the first bad record. 0.1.2 adds additive locus sidecar `WhereMeasured` and digest-bound `CertRow` without changing `Cert`. `src/cert.rs:1-8`, `src/cert.rs:90-103`, `src/verdict.rs:10-34`, `src/locus.rs:1-16`, `src/lib.rs:9-15`. [verified-by-fetch]

**README vs source.**
- README `README.md:3-4` says blocks “agree on seven things”; `src/lib.rs:5` says “agree on five things” while the crate-doc table lists seven studs (`src/lib.rs:7-15`).
- README table (`README.md:5-14`) and crate-doc table omit `WhereMeasured` / `CertRow` / `locus`, which HEAD exports (`src/lib.rs:47`, `src/lib.rs:59`) and CHANGELOG 0.1.2 describes (`CHANGELOG.md:3-14`).
- `SPEC.md:1` is still titled “honest-core 0.1 specification” and has no locus / `WhereMeasured` / `CertRow` text.
- Pointer file `estate-analysis-certs.md` recorded honest-core 0.1.1 / 0.1.1 and HEAD `7b291dfc…`; live HEAD and crates.io are 0.1.2.

---

## 3. e-process

- GitHub: https://github.com/SuperInstance/e-process [verified-by-fetch]
- HEAD: `1bf16d02d1a81bd4719993ab5d93293f46231bc1` (commit 2026-12-28T19:12:37Z, `e-process 0.1.3: bet cap for outside e-values …`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-29T18:00:35Z`. License: MIT. No tags, no releases. [verified-by-fetch]
- Cargo.toml version on GitHub HEAD: **0.1.3** (`Cargo.toml:3`). [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.4**, updated `2026-12-29T10:07:52.603899Z`, checksum `81ac2c217f2f8beaf0ad7311b68b92918f1237d4594f252749cc95b73ca30050`. Version endpoint `crates/e-process/0.1.4` HTTP 200, yanked false. Published tarball `.cargo_vcs_info.json` sha1 `8c1cb541fa0bd8c018712b0b57d5e6138c103c87` (not GitHub HEAD). [verified-by-fetch]
- RESULTS.md: **absent**. Raw body: `404: Not Found`. [verified-by-fetch]
- no_std: **no**. `src/lib.rs:41-42` has `#![forbid(unsafe_code)]` and `#![warn(missing_docs)]` only. `src/cs.rs:85-86` stores `Vec<f64>`. README `README.md:649` says the crate needs `std` (`Vec` and `std::error::Error`). [verified-by-fetch]

**Implemented certificate claim.** Betting e-process / e-value monitor: under the stated null, a test supermartingale started at 1 reaches `1/alpha` with probability at most `alpha` (Ville), so peeking after every `[0,1]` observation is allowed; `ConfidenceSequence` inverts those tests into a time-uniform interval. `src/lib.rs:6-10`, `src/betting.rs:8-13`, `src/betting.rs:124-132`, `src/evalue.rs:265-271`, `src/cs.rs:69-71`. GitHub HEAD `EValue::guarded` still uses `(1.0 - eps).ln()` (`src/evalue.rs:152-157`). [verified-by-fetch]

**README vs source.**
- GitHub HEAD README `README.md:38` pins `e-process = "0.1.3"` and CONTRACT `CONTRACT.md:3` says `v0.1.3`, matching GitHub Cargo.toml 0.1.3 and disagreeing with crates.io max 0.1.4.
- crates.io 0.1.4 README pins `e-process = "0.1.4"` and adds three 0.1.4 evidence rows; GitHub HEAD README lacks those rows.
- crates.io 0.1.4 CHANGELOG records an `ln_1p` guard fix and new tests `tests/guard_verdict_families.rs` / `tests/guard_properties.rs`. Those two test files and `CHANGELOG.md` are absent on GitHub HEAD (`404: Not Found`). GitHub HEAD `src/evalue.rs` differs from the 0.1.4 tarball; `src/lib.rs`, `src/betting.rs`, `src/cs.rs`, `src/monitor.rs`, `src/error.rs` matched.
- Ville wording in GitHub README `README.md:27-28` agrees with `src/lib.rs:6-10`.

---

## 4. e-fixed

- GitHub: https://github.com/SuperInstance/e-fixed [verified-by-fetch]
- HEAD: `270c16d71875898700981eeacb17dd232681beaf` (commit 2026-12-30T07:26:05Z, `rounding-budget: measured N_critical(precision) + rounding-safe step budget certificate (#1)`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-30T07:26:07Z`. License: MIT. Tag `v0.1.1`. [verified-by-fetch]
- Cargo.toml version: **0.1.1** (`Cargo.toml:3`). Depends on `honest-core = "0.1.1"` (`Cargo.toml:21`) while honest-core crates.io max is now 0.1.2. [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.1**, updated `2026-12-29T20:08:51.954407Z`, checksum `455139ef411d90fdd4c943eb3801b86d2f2fc8d1fc586c4755625e6cc93953b9`. Versions 0.1.0 / 0.1.1, none yanked. [verified-by-fetch]
- RESULTS.md: **absent**. Raw body: `404: Not Found`. HEAD tree does contain `rounding-budget/results/certificate.json` and related measurement files. [verified-by-fetch]
- no_std: **yes**. `src/lib.rs:48` `#![no_std]`; optional `std` feature. [verified-by-fetch]

**Implemented certificate claim.** Integer Q16 `log2(wealth)` betting e-process: win/loss table entries are rounded down so integer log-wealth never exceeds true log-wealth; the integer process is dominated by the true supermartingale and Ville’s inequality still holds; thresholds round up. Evidence leaves as `honest_core::Cert` (`e-fixed/log2-wealth`, `q16-log2`); a miss is `REFUSE-EVIDENCE`. `src/lib.rs:5-21`, `src/lib.rs:236-238`, `src/lib.rs:280-292`, `SPEC.md:17-22`. [verified-by-fetch]

**README vs source.**
- README `README.md:6-18` matches `src/lib.rs:5-21` on domination, round-down increments, round-up thresholds, and `no_std`.
- HEAD commit is rounding-budget work after the 0.1.1 publish; crate `Cargo.toml` `include` list does not ship `rounding-budget/`. README does not mention `rounding-budget/`.
- CHANGELOG `CHANGELOG.md:11` still labels `## 0.1.0 (unreleased)` after the 0.1.1 section.

---

## 5. exact-units

- GitHub: https://github.com/SuperInstance/exact-units [verified-by-fetch]
- HEAD: `7b0a813c1b6f00d7c57aae39ddc60610e1e2b9f1` (commit 2026-12-30T16:42:16Z, `CI: add GitHub Actions workflow (test + clippy + fmt)`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-30T16:42:16Z`. License field: Apache-2.0 (Cargo: MIT OR Apache-2.0). [verified-by-fetch]
- Cargo.toml version: **0.1.2** (`Cargo.toml:5`). [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.2**, updated `2026-12-30T15:00:09.823861Z`, checksum `ef17e46eb3081e4df38a2e36418bb2acd2932dd31cfff5b7b4452ae7dcfcd71c`. Versions 0.1.0 / 0.1.1 / 0.1.2, none yanked. [verified-by-fetch]
- RESULTS.md: **exists**. Header: `# RESULTS.md — exact-units 0.1.0 …`. Crate ledger text: 147 catalog entries, 146 `ExactByDefinition`, 1 `ConventionalApprox` (`psi`). Not re-counted here. [verified-by-fetch]
- no_std: **yes**. `src/lib.rs:53` `#![no_std]`. Zero dependencies. MSRV 1.79. [verified-by-fetch]

**Implemented enclosure / exactness claim.** Conversion factors are reduced i128 rationals; `convert_exact` multiplies by the catalog factor with checked arithmetic. Exactness is claimed only for `ExactByDefinition` entries; `psi` is `ConventionalApprox` at 6894.757 Pa; the f64 path is marked approximate. `src/lib.rs:3-7`, `src/lib.rs:22-28`, `src/unit.rs:176-179`, `src/unit.rs:369`. [verified-by-fetch]

**README vs source.**
- Exactness split agrees: README `README.md:20-27` matches `src/lib.rs:22-28` and `src/unit.rs:26-27`.
- Version labels lag Cargo 0.1.2: README `README.md:9` “v0.1.0”, `README.md:41` “catalog (0.1.0: 147 entries)”; lib docs `src/lib.rs:9` “v0.1.0”; `src/unit.rs:12` “Catalog scope (0.1.0)”; `src/unit.rs:369` psi note “NOT stored at 0.1.0”; RESULTS header 0.1.0.
- CHANGELOG lists `[0.1.1]` and `0.1.0` only; `CHANGELOG.md:1` concatenates `# Changelog## [0.1.1]`.

---

## 6. continued-fractions

- GitHub: https://github.com/SuperInstance/continued-fractions [verified-by-fetch]
- HEAD: `e23291e9851e6b89de1517ee584eca0f35063e52` (commit 2026-12-30T16:42:21Z, `CI: add GitHub Actions workflow (test + clippy + fmt)`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-30T16:42:20Z`. License field: Apache-2.0 (Cargo: MIT OR Apache-2.0). [verified-by-fetch]
- Cargo.toml version: **0.1.1** (`Cargo.toml:6`). [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.1**, updated `2026-12-30T14:59:16.63246Z`, checksum `5b5a70a982fb84a40e2e3b404ba2d91fdc83bf945e419140af3398459a498eb9`. Versions 0.1.0 / 0.1.1, none yanked. [verified-by-fetch]
- RESULTS.md: **exists**. Header: `# RESULTS.md — continued-fractions 0.1.0`. Crate ledger text records 129,600-case small-box cross-check, 0 bound violations for the convergent selection. Not re-run here. [verified-by-fetch]
- no_std: **yes**. `src/lib.rs:54` `#![no_std]`. Zero dependencies. [verified-by-fetch]

**Implemented certificate claim.** Exact i128/i128 continued fractions. `best_approximation` is the first-kind `|x-p/q|` optimum with exact error; `best_convergent` is the second-kind last convergent with documented bound `|x-p/q| < 1/(q max_den)`. The crate states that bound is not a property of the first-kind optimum. `src/lib.rs:48-52`, `src/approx.rs:21-32`, `src/approx.rs:41-48`, `src/approx.rs:255-259`. [verified-by-fetch]

**README vs source.**
- Best-approximation split agrees: README `README.md:19-28` matches `src/approx.rs:1-32` and `src/lib.rs:48-52`.
- README `README.md:8-9`, lib docs `src/lib.rs:8-9`, and RESULTS `RESULTS.md:9` say there is no floating point anywhere in the library. Source uses `f64` in `src/dyadic.rs:27-30` (`f64_to_rational`) and `src/rational.rs:222-223` (`to_f64`). `src/rational.rs:10` only claims no floating point “in this module”.
- CHANGELOG stops at `[0.1.0]`; RESULTS header is 0.1.0; Cargo.toml / crates.io are 0.1.1.
- README `README.md:113` still says the crates.io name “was free (HTTP 404) when this crate was built”; live crates.io is HTTP 200 / 0.1.1.

---

## 7. deterministic-transcendental

- GitHub: https://github.com/SuperInstance/deterministic-transcendental [verified-by-fetch]
- HEAD: `411a564558bfbd9ccdef8432746d9ad0dcdfbbf6` (commit 2026-12-30T16:42:07Z, `CI: add GitHub Actions workflow (test + clippy + fmt)`) [verified-by-fetch]
- Default branch: `main`. Last push: `2026-12-30T16:42:06Z`. License field: Apache-2.0 (Cargo: MIT OR Apache-2.0). [verified-by-fetch]
- Cargo.toml version: **0.1.2** (`Cargo.toml:18`; cargo-normalized). Raw `Cargo.toml.orig`: `404: Not Found`. [verified-by-fetch]
- crates.io: HTTP **200**, `max_version` **0.1.2**, updated `2026-12-30T14:58:37.699268Z`, checksum `a2388b64843db1a56992330349195d73835822c1e8235d750d38a39f910b97c2`. Versions 0.1.0 / 0.1.1 / 0.1.2, none yanked. [verified-by-fetch]
- RESULTS.md: **exists**. Header: `# RESULTS.md — deterministic-transcendental (RND Round-2, BRIEF-3)`. Crate ledger text: 12,000 oracle enclosure checks, 0 violations; cross-arch runtime bit-identity unverified. `RESULTS.md:22` still says crates.io name returns HTTP 404. Not re-run here. [verified-by-fetch]
- no_std: **yes**. `src/lib.rs:41` `#![no_std]`. Zero dependencies. [verified-by-fetch]

**Implemented enclosure claim.** Q64.64 pinned-rounding `sin`/`cos`/`exp`/`ln`/`pow` are approximations, not exact transcendentals. Each documented-domain function has an interval hull `[center-eps, center+eps]` converted to f64 outward; the module states `lo <= true <= hi` given the documented contracts. Exactness is claimed only for the Pythagorean-triple rotation module. `src/lib.rs:3-4`, `src/lib.rs:18-22`, `src/interval.rs:1-15`, `src/interval.rs:123-132`. [verified-by-fetch]

**README vs source.**
- “NOT exact” / enclosure wording agrees: README `README.md:3-7` and `README.md:21-26` match `src/lib.rs:3-4` and `src/lib.rs:18-22`.
- README `README.md:5-6` and lib docs `src/lib.rs:5-6` claim bit-identical results on any architecture with IEEE-754 f64 and two’s-complement i128, including aarch64. Same README `README.md:88-89` and lib docs `src/lib.rs:15-16` say cross-arch runtime is unverified (x86_64 lattice only).
- `src/interval.rs:1` / `src/interval.rs:13-14` call the hull “provably enclose” / “provable”. CHANGELOG `CHANGELOG.md:51-53` says interval ε bounds are “conservative and oracle-validated, not machine-checked proofs” and that the analytic `exp` bound undercounts Horner rounding.
- `sin_interval` domain is `|a| <= 2π` (`src/interval.rs:123-126`); pinned `sin_pinned` domain is `|x| < 2^55` (`src/lib.rs:123-125`). README table lists `sin_interval` without that narrower interval domain.
- README `README.md:9` still says v0.1.0; CHANGELOG stops at `[0.1.1]`; Cargo/crates.io are 0.1.2. RESULTS `RESULTS.md:22` crates.io 404 is stale against live HTTP 200.

---

## Cross-cutting notes

1. Six of seven crates are `#![no_std]`. `e-process` is std + f64. [verified-by-fetch]
2. Version skew to keep: **e-process GitHub Cargo.toml 0.1.3 vs crates.io 0.1.4**; GitHub HEAD is missing the published 0.1.4 guard `ln_1p` change and two 0.1.4 test files. [verified-by-fetch]
3. honest-core live version is **0.1.2**, ahead of the estate-analysis pointer’s 0.1.1. [verified-by-fetch]
4. RESULTS.md present: interval-core, exact-units, continued-fractions, deterministic-transcendental. Absent: honest-core, e-process, e-fixed. [verified-by-fetch]
5. Several READMEs / RESULTS / CHANGELOGs still carry the first-release 0.1.0 label after later patch publishes. [verified-by-fetch]
6. Local interval-core tree is a stale 0.1.1 pointer. honest-core is not in `/home/proart/repofix2/sync/repos/`.
