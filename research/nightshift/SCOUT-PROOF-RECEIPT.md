# SCOUT — proof-verification-receipt

2026-12-31, lane `grok8`. Scout only. No crate built. No simulation run. No Lean proof checked on this box. [design]

Labels: **[verified-by-fetch]** live primary bytes read this scout. **[measured]** hashed, counted, or observed on this box this scout. **[inferred]** reasoned from those. **[design]** proposed, not run. **[unverified]** not checked here. Crate RESULTS counts stay crate self-reports unless this scout re-ran them; this scout re-ran none.

Two-number law: every rate sits beside its denominator. A README adjective is not a receipt.

This note packages the Riemann verification discipline as a receipt certificate, specs a crate that composes our published Lean organs, pre-registers a cheat-and-rebuild simulation, and names the Lean toolchain-churn risk. It does not build, publish, or check a proof.

Companion notes: `research/nightshift/MATH-FRONTIER-REVERSE-ACTUALIZATION.md` project 2; `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md` V1 LeanCert and §5.7 toolchain churn.

---

## 0. The use, and the honest boundary

A stranger is handed an AI-generated Lean development and asked whether the named theorems are machine-checked. The Riemann pages answer that question with a chain of independent checks, each with its own log, hash, and exit status. [verified-by-fetch, https://math.mit.edu/~drew/grh/] [verified-by-fetch, https://math.mit.edu/~drew/shortgrh/]

Our estate already publishes four organs that can package pieces of that chain:

| organ | live crates.io | checksum (crates.io) | what it actually does |
|---|---|---|---|
| `lean-trust-scan` | 0.1.6 | `92aeb9fbee84018b2c093ce1918c3aa0b61e89069519f2bee15c1f4acc6a47dc` | Lean-aware lexer hazard scan of UTF-8 source. Heuristic triage. Never runs Lean. [verified-by-fetch, https://crates.io/api/v1/crates/lean-trust-scan] |
| `lean-export-index` | 0.1.6 | `acbbe7a831fe620b194b4cc020429d67106b6577ac8307718917ae4fb2309077` | Constant-memory index of a lean4export NDJSON stream. Not a verifier. [verified-by-fetch, https://crates.io/api/v1/crates/lean-export-index] |
| `manifest-audit-verifier` | 0.1.1 | `e584083d32e05d355f1a49804d19c0487469801e47fe1d407e81ecd499d088be` | Re-hashes named artifacts against a MAV1/MAV2 manifest. Does not judge correctness. [verified-by-fetch, https://crates.io/api/v1/crates/manifest-audit-verifier] |
| `receipt-ledger` | 0.1.0 | `d42a524677e6b314a61ea4e7c363b38bb6533e1f78ebdb1f578be5812005f4c3` | Hash-chained receipts that store a payload digest, a closed verdict, and a logical timestamp. [verified-by-fetch, https://crates.io/api/v1/crates/receipt-ledger] |

Local tarball hashes on this box match those two checksums that were present in the cargo cache: `manifest-audit-verifier-0.1.1.crate` sha256 `e584083d32e05d355f1a49804d19c0487469801e47fe1d407e81ecd499d088be`; `receipt-ledger-0.1.0.crate` sha256 `d42a524677e6b314a61ea4e7c363b38bb6533e1f78ebdb1f578be5812005f4c3`. [measured] The 0.1.6 tarballs of `lean-trust-scan` and `lean-export-index` were absent from this box's `index.crates.io-1949cf8c6b5b557f` cache listing; their checksums above are the live crates.io API values. [measured] [verified-by-fetch]

The four organs package evidence. The kernels, `#print axioms`, Comparator, and the sandboxed rebuild remain the checks that establish the result. [inferred from the organ READMEs and the Riemann pages]

A passing receipt shows that named formal statements, as Lean elaborates them against the pinned libraries, follow from the declared axiom allowlist according to the kernels that accepted the export. Sutherland states the same scope on the original page: the check relies on those kernels and on Mathlib's definitions being what they are intended to be. [verified-by-fetch, https://math.mit.edu/~drew/grh/]

The receipt emits no faithfulness verdict. Formal Papers states that kernel-checked proofs can still misstate the informal mathematics. [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md] Deep-dive P1 records the same boundary for statement comparison. [inferred from `MATH-FRONTIER-DEEP-DIVE.md`]

---

## 1. Riemann verification discipline

### 1.1 Original proof — https://math.mit.edu/~drew/grh/

Page last updated 2026-11-27 17:27 UTC. Fetched text sha256 `8099b355ea90b600d491792f23dca1476304fcd9e992bf946f67df5772e3c7fb` on this scout's re-fetch, matching the earlier fetch of the same URL. [measured] [verified-by-fetch]

Published source: 175,187 files, 17,374,215 lines, of which 15,531,759 are code. The page states the source contains no comments, so the remainder is blank lines. [verified-by-fetch]

Compile pin: Lean v4.33.1 (commit `819816b2`), Mathlib tag `v4.33.1` (`0df444a3`). Exporter: lean4export tag `v4.33.0` (`15f6055e`), built with Lean v4.33.1. Judge and extra kernels: Lean v4.36.0. [verified-by-fetch]

The five headline theorems, as printed on the page, are Mathlib's `RiemannHypothesis` plus four Dirichlet L-function statements. Scope on the page: GRH here means Dirichlet L-functions; Dedekind zeta, Hecke, and automorphic L-functions are outside the checked statements. [verified-by-fetch]

Checks the page records as finished: [verified-by-fetch]

| Check | Result on the page |
|---|---|
| All 175,187 modules compile (Lean v4.33.1, Mathlib v4.33.1) | pass, zero errors |
| `#print axioms` for the five theorems in `Main.lean` | `propext`, `Classical.choice`, `Quot.sound` only |
| No axioms declared outside Lean core | 15 axioms in the environment, all in `Init` |
| Mathlib files identical to the official cache | 8,322 Mathlib and 378 dependency `.olean` files, byte for byte |
| Independent sandboxed `lake build Main` | exit 0, zero errors |
| Export made inside that sandbox vs published export | identical, 61,570,595,788 bytes, sha256 `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e` |
| Compiled files of the sandboxed build vs manifest | 175,186 of 175,187 identical |
| `leanchecker` replay of every module | 175,187 of 175,187 |
| Challenge export vs Deicyde/riemann-hypothesis CI | match, sha256 `bd484ac9886a96f26b1d9a7a59ebd45b7a70d102c015d4f31f9302bbdd6ab2b9` |
| nanoda on the full export | accepts, exit 0, 27 min 42 s on 80 threads |
| Lean default kernel (`leanchecker --from-export`, Lean v4.36.0) | accepts; peak memory 82.6 GiB |
| Lean paranoid kernel | accepts; peak memory 98.8 GiB |
| Comparator v4.33.0 | "Your solution is okay!" |
| `lake comparator` (Lean v4.36.0) | "Your solution is okay!" |
| con-leche `master` (`cd2eceab`) | 1,468,418 declarations accepted |
| con-leche `--compare` (`5dc36dc1`) | all five theorems justified |
| con-ron `--compare` (`3f22699b`) | all five theorems justified |
| lean4lean (`67f63b0c`, built with Lean v4.33.1) | 175,187 of 175,187 modules |
| con-leche and con-ron bundled with Lean v4.36.0 | declined, exit 2 |
| lean4lean bundled with Lean v4.36.0 | cannot read a v4.33 core library |

`audit.log` fetched this scout: modules imported 186200; constants 2701132; theorems 2084256. The environment census lists 15 axioms, all in `Init`, and that list includes `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, and `Lean.trustCompiler`. Each of the five theorems depends on `[propext, Classical.choice, Quot.sound]`. [verified-by-fetch, https://math.mit.edu/~drew/grh/audit.log]

That census is the load-bearing distinction for any receipt. Presence of `sorryAx` in the Lean environment is a fact about `Init`. The cheat is a headline theorem whose `#print axioms` names `sorryAx` or any axiom outside the declared allowlist. A receipt that refuses because the environment contains `sorryAx` would refuse every Lean development that imports `Init`. [inferred from audit.log]

`comparator.json` names the five theorems, `permitted_axioms` `propext`, `Quot.sound`, `Classical.choice`, and external kernels Lean paranoid plus nanoda. [verified-by-fetch, https://math.mit.edu/~drew/grh/comparator.json]

`nanoda.log`: elapsed 27:42.28, maximum resident set 88,880,436 kbytes, exit status 0. [verified-by-fetch, https://math.mit.edu/~drew/grh/nanoda.log] 88,880,436 kbytes is about 84.8 GiB. [inferred]

Byte-exact rebuild on that page names the **export**. The sandboxed export is byte-identical to the published export. The compiled-file comparison is a separate claim: 175,186 of 175,187 oleans matched, and the one differing module is `LocModel.olean`. [verified-by-fetch]

Olean caveats on the page, all relevant to a receipt: [verified-by-fetch]

- Per-file `.olean` hashes depend on the build directory. In Lean v4.33.1 a compiled file stores each linter message together with the absolute path of its source file. Of 175,187 compiled files, 98,219 contain the path `/home/ubuntu/grh/src/lean/src/…`.
- `LocModel.olean` compiled non-deterministically on v4.33.1: six recompiles gave one output four times and the other twice. The two outputs differ in 38 bytes, a bound-variable name in `BBtop.eq_1`. The export is unaffected because that lemma is not on the dependency path of the five theorems.
- The same race is Lean issue #15498, fixed by pull request #15499, first released in v4.36.0. The ten-line reproducer gave two outputs on v4.33.1 and v4.34.1 with `-j32`, and one output in 40 runs on v4.36.0.
- The sha256 of the whole olean manifest is therefore not the rebuild identity even at the same path.

Checker-version caveats, also load-bearing: [verified-by-fetch]

- Bundled con-leche and con-ron from Lean v4.36.0 declined with exit 2. The page states this is a decline, not a rejection: those older binaries do not support one reflexive inductive type in the proof. Builds from `master` accepted.
- Bundled lean4lean from Lean v4.36.0 cannot read a v4.33 core library (`unknown constant 'Decidable.intro'`). The passing lean4lean run used a binary built with Lean v4.33.1, on the compiled `.olean` files.

The page's own "check it yourself" recipe asks for Lean v4.36.0, roughly 100 GB of RAM and 70 GB of disk, and `zstd -d --long=30` on the 7.7 GB compressed export. [verified-by-fetch]

This scout did not download the export, did not rebuild, and did not run any kernel. [measured]

### 1.2 Shorter proof — https://math.mit.edu/~drew/shortgrh/

Page last updated 2026-12-24 20:58 UTC. Fetched text sha256 `1ecc424816f8b5c6c57fcb06d3796965a3d6bccad3919e483a681972195853b8`, matching the earlier fetch. [measured] [verified-by-fetch]

Source: github.com/lsernau/grh-lean, commit `72fead10`. Two editions, both Lean v4.35.0 and Mathlib commit `56a00585`. Readable: 803 files, 477,124 lines. Compact: 794 files, 112,827 lines. [verified-by-fetch]

Both editions: compile without errors; five theorems depend only on the three standard axioms; every module replayed through the Lean kernel; exports of the five theorems made independently on two machines are byte-identical; nanoda, con-leche and con-ron accept them. `lake comparator --paranoid` (Lean v4.35.0) reports "Your solution is okay!" for both editions on the larger machine. [verified-by-fetch]

Readable-edition export: 4,485,867,644 bytes, sha256 `baf221c81749bf4bcbd6cd56238adfb4e8e780c38ef92d6a7ab458d57df36fc1`. Compact: 5,172,274,528 bytes, sha256 `ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b`. Challenge export shared by both: 354,827,875 bytes, sha256 `20eb99a04b40f6afe1b44931e7ee82b15208542517dc588ace9634acffc41694`. [verified-by-fetch]

Resource split the receipt must record: lean4lean on the readable edition used 332 GB and 2 h 35 min; Lean's own kernel checked the same export in about half an hour with under 8 GB. Machine A (128 GB) stopped lean4lean without a verdict. The page states that the log line "lean4lean kernel rejected the solution" reflects that stop, not a finding by lean4lean. [verified-by-fetch]

Source scan on that page is labeled a text search and a precaution, not a proof. The axiom audit and the kernel checks are what establish the result. [verified-by-fetch] That is the same split `lean-trust-scan` already prints on its README. [inferred]

24 December 2026 two-machine re-run: a build machine wrote the solution exports and was deleted; a check machine in a different AWS zone built the challenge from source and never received the proof sources. Exports matched the November hashes. All 15 checks passed. The check machine's file list includes `toolchain-v4.35.0.sha256` and `toolchain-v4.37.0-rc2.sha256`. The two `--compare` checks used con-leche and con-ron bundled with Lean v4.37.0-rc2, while the compile pin remained v4.35.0. [verified-by-fetch]

Mathlib underneath the two proofs is not the same. The page compared challenge exports and found that of 50,232 declarations appearing under the same name in both, 39,482 are the same and 10,750 differ. The statements are word for word those of the original proof and are built from the same top-level definitions, and the page states that equivalence of the two Mathlib versions was not checked formally. [verified-by-fetch] A receipt that compares two proofs must pin the Mathlib commit beside the Lean toolchain. [inferred]

---

## 2. LeanCert and Formal Papers — two smaller disciplines the receipt must also cover

### 2.1 LeanCert — https://github.com/alerad/leancert

HEAD `66fb266a9535758fc14217abc16933aceec08546`, committed 2026-12-25T05:13:55Z, message "chore: bump Lean and Mathlib to v4.37.1". [verified-by-fetch, https://api.github.com/repos/alerad/leancert/commits/main]

`lean-toolchain` on `main`: `leanprover/lean4:v4.37.1`. [verified-by-fetch, https://raw.githubusercontent.com/alerad/leancert/main/lean-toolchain]

GitHub API this scout: 56 stars, 13 forks, 0 open issues, pushed_at 2026-12-25T05:24:09Z. [verified-by-fetch, https://api.github.com/repos/alerad/leancert]

Reservoir: LeanCert 0.1.0, Apache 2.0, 56 stars, last updated "6 days ago" on the fetched page, Lean versions listed as v4.37.1, v4.36.0, v4.35.0, v4.34.1, v4.34.0, v4.33.1, v4.33.0, v4.32.2, v4.32.1, v4.32.0, and "16 more". [verified-by-fetch, https://reservoir.lean-lang.org/@alerad/LeanCert] Deep-dive V1 recorded 43 versions on an earlier Reservoir read. This scout did not re-count 43; the live page names 10 versions plus "16 more". [verified-by-fetch] [unverified for the earlier 43]

README trust split, fetched this scout: [verified-by-fetch, https://raw.githubusercontent.com/alerad/leancert/main/README.md]

| Mode | Certificate check | Trust added |
|---|---|---|
| `native` (default) | `native_decide` | Lean kernel plus compiler/runtime |
| `kernel` | `decide +kernel` | Lean kernel only; never falls back |
| `auto` | kernel first, native when gated or unsuccessful | Reports native fallback |

Soundness Guard workflow, fetched this scout: textual grep for `axiom` and non-allowlisted `sorry` in `LeanCert/`, synthetic-hole grep for `mkSorry` / `sorryAx` / `admit`, then `lake env lean Tests/AxiomAudit.lean` and `Tests/TrustManifest.lean`. The workflow itself states that the textual layer is backed by the semantic sweep. [verified-by-fetch, https://raw.githubusercontent.com/alerad/leancert/main/.github/workflows/soundness-guard.yml]

`Tests/AxiomAudit.lean`, fetched this scout, is the semantic layer: [verified-by-fetch, https://raw.githubusercontent.com/alerad/leancert/main/Tests/AxiomAudit.lean]

- `assert_no_sorry` on named library theorems.
- `#guard_msgs in #print axioms` pinning flagship theorems to `[propext, Classical.choice, Quot.sound]`. The file states this catches `native_decide` (`Lean.ofReduceBool`) creep that `assert_no_sorry` cannot see.
- A whole-environment sweep that fails if any axiom lives in the LeanCert namespace, except the native-trusted module `LeanCert.Examples.EulerMascheroniBounds`.
- Euler–Mascheroni bounds pinned to the three standard axioms plus `Lean.ofReduceBool` and per-declaration `native_decide` auxiliaries. The file notes that `native_decide` mints `._native.native_decide.ax_*` in Lean 4.35, and retains recognition of the historical `Lean.ofReduceBool` name.
- A whole-library `sorryAx` sweep with an exact allowlist of four `LeanCert.CertifiedBounds.Li2` declarations.

LeanCert therefore already distinguishes three axiom policies a receipt must be able to name: kernel-only standard axioms; a declared native-decide allowlist; and a declared sorry allowlist for a named lightweight interface. Collapsing those three into one "sorry-free" adjective would hide the trust split the README prints. [inferred]

This scout did not run LeanCert CI and did not fetch `docs.leancert.io`. [measured]

### 2.2 Formal Papers — https://github.com/google-deepmind/formal-papers

HEAD `829bf655c57354b315b04986a4be2a6d4e7388a4`, committer date 2026-12-28T21:24:16Z. [verified-by-fetch, https://api.github.com/repos/google-deepmind/formal-papers/commits/main]

GitHub API this scout: 1737 stars, 222 forks, 186 open issues, pushed_at 2026-12-28T21:24:33Z. [verified-by-fetch, https://api.github.com/repos/google-deepmind/formal-papers]

Root `lean-toolchain`: `leanprover/lean4:v4.37.0`. Root `lakefile.toml`: Mathlib `rev = "v4.37.0"`, TauCeti `rev = "v4.37.0"`, `warn.sorry = true`, `warningAsError = true`. [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers/main/lean-toolchain] [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers/main/lakefile.toml]

`scripts/Axioms.lean` allowlist is `propext`, `Classical.choice`, `Quot.sound`, plus kernel-verified `PaperLib.*` `.megatheoremAx` constants gated by `@[megatheorem]` / `@[megatheorem_corollary]`. [verified-by-fetch of the earlier raw fetch of that file; the lakefile describes the exe as "Axiom-allowlist & duplicate-declaration audit (`propext`, `Classical.choice`, `Quot.sound` only)" and the source adds the megatheorem gate]

Sample period package `arxiv/2407.14091` in `formal-papers-2024`: `lean-toolchain` is `leanprover/lean4:v4.36.0`; `lakefile.toml` requires PaperLib at `rev = "v4.36.0"`; `formalization.yaml` records axioms `propext`, `Classical.choice`, `Quot.sound`, `sorry_count: 0`, `sorry_in_definitions: 0`, review status `agent-reviewed`, fidelity divergences "See README.md". [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers-2024/main/arxiv/2407.14091/lean-toolchain] [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers-2024/main/arxiv/2407.14091/lakefile.toml] [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers-2024/main/arxiv/2407.14091/formalization.yaml]

The root package and this sample paper therefore pin different toolchains: v4.37.0 at the PaperLib root, v4.36.0 on the sample paper. A receipt that records only "formal-papers" without the paper's own `lean-toolchain` would mix pins. [inferred]

README, fetched this scout: proofs are checked by the Lean 4 kernel without `sorry`, and definitions and theorem statements can still misstate, oversimplify, specialize, or otherwise diverge from the intended informal mathematics. Megatheorem declarations are unproved formal statements of results from the literature. The changelog claims an initial release of PaperLib and ~25k formalized papers across 43 repositories on 2026-12-05; that count is the project's own. [verified-by-fetch, https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md]

HEAD commit message records a scoped axiom audit of one PaperLib change: 168 declarations inspected, 2,572 loaded modules, no duplicates, no megatheorems, only the three standard axioms. The same message states that the full repository `lake build` was not run. [verified-by-fetch] A receipt must record the audited scope beside the axiom list. [inferred]

---

## 3. What our organs can and cannot put on a receipt

Sources read this scout: local evidence copies under `.research-cache/rnd/night-reverify/crates/` and `.research-cache/rnd/receipt-ledger/`, plus live crates.io API records. README sha256 on the local copies: [measured]

- `lean-trust-scan` 0.1.6 README `989d845bc8eb7f8d2865281f4372384c78ae12a881485221086f6d467be7404c`
- `lean-export-index` 0.1.6 README `88738b1d2e6374a73189bd011123c46302c41d5be918b5a340cc2b2be922f9a4`
- `manifest-audit-verifier` 0.1.1 README `de1a2b1e9b18869937a6eccae0ee2f0342bffb55846e29a95ec3e8f912cf8a22`
- `receipt-ledger` 0.1.0 README `d7f5bcf77d2e554ee428ef759d84e32a9e163912e5d35b3760f7829e48b5a03e`

### 3.1 `lean-trust-scan` 0.1.6

README first sentence: heuristic triage only; a sorry-free file is not known to be sound; this is not a trust proof. The crate never builds Lean, never runs Lean code, and never reads `.olean` files. [verified-by-fetch of the local README, matching the published crate description]

Lexer conformance: 9 of 10 corpus snippets. The documented deviation is `06_numerals.lean`: `3.5` lexes as `3`, `.`, `5`. [crate self-report, README]

Coverage contract: unterminated literals set `coverage_complete: false` and make policy assertions `unknown`, never `pass`. Default exit code is still 0 on `unknown`; fail-closed coverage requires `--fail-closed` (exit 3). [README]

Documented false-negative: qualified hazards such as `Lean.sorryAx` are not reported; bare `sorryAx` is. Interpolated strings are opaque. Macro-generated hazards are unseen. [README]

RESULTS.md in the 0.1.6 evidence copy is a Stage-3 record: Challenge.lean 516 sorry-family findings; later re-verify raised the test count to 46. Those numbers are crate self-reports. This scout did not re-run the tests. [unverified as a re-run]

Role on the receipt: HAZARD-SCAN evidence. A clean scan is a lexical observation. A finding of `sorry` or `axiom` is a reason to look, and the kernel audit remains the check that decides the theorem footprint. [design]

### 3.2 `lean-export-index` 0.1.6

README: not a verifier; does not check types, axioms, or statement fidelity. Format schema lean4export 3.1.0. Any major other than 3 fails loudly. A 3.x minor other than 1 is accepted with `schema_exact == false`; 3.2 is known to exist and was not validated on real 3.2 data. lean4export was merged into Lean core as of v4.35.0. [README]

Measured on prefixes, crate self-report: 8 MiB prefix peak RSS 17.51 MB; index 1.587% of the uncompressed prefix. The full export those RESULTS discuss was not downloaded. Edges are record-level constant references, not a transitive axiom footprint. [RESULTS.md self-report]

MSRV 1.73, crates.io `rust_version`. [verified-by-fetch]

Role on the receipt: INDEX evidence. The index digest binds to the exact uncompressed NDJSON bytes. A prefix digest is not the full-export digest. The receipt records format version, `schema_exact`, exporter name, and Lean version from the export `meta` line. [design]

### 3.3 `manifest-audit-verifier` 0.1.1

README: a passing manifest proves that the bytes the audit named are the bytes on disk, that they came from the crates and versions the manifest says, and that the edges are consistent. It does not say the artifacts are correct. No network. No signature. [README]

Local cargo-registry RESULTS.md inside the 0.1.1 tree is still titled "manifest-audit-verifier 0.1.0" and reports 69 tests. `docs/PUBLICATIONS.md` claims 89 tests for 0.1.1. This scout found no 89 in that RESULTS.md. The 89-test figure stays a PUBLICATIONS claim until a 0.1.1 RESULTS re-run is on the record. [measured of the RESULTS title] [unverified for 89]

Role on the receipt: pin every attested body (scan JSON, audit log, export, index, kernel logs, rebuild hashes, toolchain file) by SHA-256, and pin the four organ crate versions against a registry snapshot. [design]

### 3.4 `receipt-ledger` 0.1.0

Each receipt stores actor, action kind, payload digest, verdict, logical timestamp, optional locus. Actor and action kind are `&'static str`. Canonical encoding `RCPT1`. Verdicts are honest-core's four outcomes: accept, refuse, inconclusive, could-not-look. Without an out-of-band anchor, verify reports `OK-UNANCHORED`. [README] [receipt.rs]

RESULTS self-report: 29 tests; 4336/4336 single-byte flips localized; golden root `6a05237014d098f570e73a7f04bb56929174d1f68bbd4aba64512465cf78f432`. This scout did not re-run those tests. [unverified as a re-run]

honest-core 0.1.2 refusal vocabulary is closed: Stale, Budget, Infeasible, Evidence, Malformed, Inconsistent, Orientation, Delta, UncertifiedClaim, Rung. Adding a kind is a new minor version. [verdict.rs]

Role on the receipt: chain the stage receipts. Structured audit bodies live beside the ledger and are re-hashed against the payload digest. [design]

### 3.5 Related organs, not required for the first crate

- `claim-surface` 0.1.6, checksum `1ca3315ba36aa1adaa49fbf3483176bfe7c5f6249e5832e3c264e150603cb0be`: claim-surface extractor; README line on crates.io says evidence and review units, never a fidelity verdict. [verified-by-fetch, https://crates.io/api/v1/crates/claim-surface]
- `lean-export-shard` 0.1.3, checksum `c7f7d97f2180e0ca276cd370d6b01f6d39d0298e24f92d0db27635f503247710`. [verified-by-fetch, https://crates.io/api/v1/crates/lean-export-shard]
- `honest-core` 0.1.2, checksum `1fadb8ae8566dec99ffaa2a59133844d53e8469182cc49fe32cc7471af01001f`, already a dependency of `receipt-ledger`. [verified-by-fetch, https://crates.io/api/v1/crates/honest-core]
- Unpublished `ns-lean-bridge` in this repo aggregates a lexical audit and a MAV2 manifest. Its README states inspectability, not authority, and zero claims about mathematical correctness. [local README] It is not a crates.io organ for the first composition. [design]

---

## 4. Packaging the discipline as a receipt certificate

[design] throughout this section.

### 4.1 The certificate is a chain of typed receipts

One hash of a source tarball is not the Riemann discipline. The certificate is a `receipt-ledger` chain whose attested bodies are pinned by a MAV2 manifest. Each stage writes one receipt. The payload digest is SHA-256 of the canonical attested body for that stage. The body is retained so a stranger can re-hash it.

Required stages, in order:

| seq | `action_kind` | attested body | Accept means | Refuse means | Inconclusive means | CouldNotLook means |
|---|---|---|---|---|---|---|
| 1 | `pin-toolchain` | `lean-toolchain` bytes, `lean --version`, elan toolchain id, optional Mathlib rev from `lake-manifest.json` | the running Lean matches the pin | the running Lean differs from the pin | — | Lean or the pin file is absent |
| 2 | `source-tree` | sorted path+sha256 fold of the `.lean` / lakefile / manifest / toolchain files | the tree digest matches the declared digest | digest mismatch | — | tree unreadable |
| 3 | `hazard-scan` | `lean-trust-scan` JSON, including `coverage_complete` | scan finished with complete coverage; findings recorded | — | coverage incomplete | scanner missing |
| 4 | `build` | sandboxed `lake build` log, exit status, module count | exit 0, zero errors | compile error | timeout with no verdict | toolchain or sandbox missing |
| 5 | `axiom-audit` | `#print axioms` / `collectAxioms` output for each named theorem, plus the environment census as a separate field | every named theorem's footprint is a subset of the declared allowlist | a named theorem depends on an axiom outside the allowlist, including `sorryAx` | audit output unparsable | Lean could not load the module |
| 6 | `export` | uncompressed NDJSON bytes, byte length, sha256, exporter identity, format version | export written and hashed | export failed | format major unsupported | exporter missing |
| 7 | `index` | `lean-export-index` digest, format version, `schema_exact`, declaration counts | index built and bound to the export digest | index digest disagrees with export bytes | `schema_exact == false` on an unvalidated minor | indexer missing |
| 8 | `kernel-lean` | `leanchecker` / paranoid log, exit status, peak RSS if measured | exit 0 | kernel rejection | — | RAM, disk, or binary missing |
| 9 | `kernel-independent` | one receipt per independent kernel: nanoda, con-leche, con-ron, lean4lean, each with binary identity and toolchain used to build or bundle it | exit 0 | kernel rejection | exit 2 decline, or process stopped without a verdict | binary missing, or binary cannot read this core |
| 10 | `compare` | Comparator / con-leche `--compare` / con-ron `--compare` log: challenge digest, solution digest, theorem names, permitted axioms | statements match and axiom check passes | statement mismatch or axiom check fail | checker decline | challenge export missing |
| 11 | `rebuild` | second sandboxed build+export on the same pin: export sha256, byte length, and optionally per-file olean hashes as a separate field | rebuild export sha256 equals the published export sha256 | hashes differ | — | second machine or sandbox unavailable |
| 12 | `verdict` | fold of stages 1–11 under the declared policy | every required stage Accept | any required stage Refuse | any required stage Inconclusive and none Refuse | any required stage CouldNotLook and none Refuse |

The fold rule: Refuse dominates Inconclusive dominates CouldNotLook dominates Accept. A missing optional kernel is recorded; it does not by itself Refuse. A required kernel that declined is Inconclusive. A required kernel that rejected is Refuse.

### 4.2 Axiom policy is a declared field, not a global constant

Three policies appear in the sources above. The receipt names which one applies.

| policy id | allowlist | source of the policy |
|---|---|---|
| `lean-standard-3` | `propext`, `Classical.choice`, `Quot.sound` | Riemann `comparator.json`; Formal Papers foundational list |
| `lean-standard-3-plus-native` | the three, plus `Lean.ofReduceBool` and `._native.native_decide.ax_*` | LeanCert Euler–Mascheroni pin; LeanCert default `native` mode |
| `declared-extra` | the three, plus named extra axioms recorded in the receipt | Formal Papers megatheorems; LeanCert Li2 sorry allowlist |

A theorem checked under `lean-standard-3` that depends on `Lean.ofReduceBool` is Refuse. The same theorem checked under `lean-standard-3-plus-native` can Accept, and the receipt must print the native axioms beside the three. Silent upgrade from kernel-only to native is Refuse under `lean-standard-3`.

Environment census is recorded and is not the theorem footprint. On the Riemann audit the census has 15 axioms, including `sorryAx`, and the five theorems still depend only on the three standard axioms. [verified-by-fetch of audit.log] The receipt stores both numbers: environment axiom count, and per-theorem footprint.

### 4.3 Byte-exact rebuild names the export

The rebuild receipt compares uncompressed export bytes. Olean identity is a separate optional field, labeled path-sensitive and toolchain-sensitive. On the original Riemann rebuild, export identity held while 1 of 175,187 oleans differed. [verified-by-fetch] A receipt that required every olean hash to match would have refused a rebuild the page accepted.

Compressed `.zst` hashes are recorded beside uncompressed hashes. The index and the kernels consume uncompressed NDJSON. `lean-export-index` offsets are offsets into the uncompressed stream. [README]

### 4.4 Hazard scan is recorded, and the axiom audit decides

The shorter-proof page already splits text scan from kernel check. [verified-by-fetch] The receipt keeps that split:

- HAZARD-SCAN Accept means the scan ran with complete coverage. Findings are listed. A `sorry` finding on a solution module is a reason for the axiom audit to look; the VERDICT Refuse for a smuggled `sorry` comes from the axiom audit naming `sorryAx`, or from a declared policy that treats a solution-module `sorry` finding as Refuse.
- Challenge files may contain `sorry` as placeholders. The shorter-proof source scan states that the only uses of `sorry` are in `Challenge.lean`. [verified-by-fetch] The receipt records the challenge/solution split so a challenge placeholder is not scored as a solution cheat.
- Incomplete lexical coverage is Inconclusive, never Accept.

### 4.5 Independent kernels are named, versioned, and allowed to decline

Each KERNEL-INDEPENDENT receipt records: kernel name, source commit or "bundled with Lean vX", the Lean toolchain that built or bundled it, exit status, and the export digest it consumed. Exit 2 is Inconclusive. A binary that cannot read the core is CouldNotLook. The original Riemann page records both of those outcomes for checkers bundled with v4.36.0. [verified-by-fetch]

A receipt that treated decline as rejection would have marked the original proof rejected by the bundled v4.36.0 con-leche. The page marks that row declined. [verified-by-fetch]

### 4.6 Statement comparison is recorded; faithfulness is not a verdict

COMPARE Accept means the solution statement matched the challenge statement under the named comparator, and the axiom check passed. The receipt may attach a `claim-surface` digest of the challenge file as review evidence. The VERDICT receipt has no `faithful` outcome. Formal Papers states that kernel-clean proofs can still diverge from the informal claim. [verified-by-fetch]

### 4.7 Refusal mapping onto the closed honest-core vocabulary

[design] Use existing refusal kinds. Do not add a string.

| event | Verdict | Refusal |
|---|---|---|
| named theorem depends on `sorryAx` or an undeclared axiom | Refuse | `Evidence` |
| rebuild export hash differs | Refuse | `Inconsistent` |
| export or log bytes disagree with the MAV pin | Refuse | `Malformed` |
| running toolchain differs from the pin | Refuse | `Inconsistent` |
| scan coverage incomplete | Inconclusive | — |
| independent kernel exit 2 | Inconclusive | — |
| Lean, kernel binary, RAM, or export absent | CouldNotLook | — |
| clean chain, all required stages Accept | Accept | — |

`UncertifiedClaim` is the refusal if a caller asks the crate to emit a faithfulness verdict. The crate refuses that request.

### 4.8 Anchor

The ledger anchor (genesis digest, record count, final head) is published out of band, as `receipt-ledger` already requires. An unanchored verify stays `OK-UNANCHORED`. [README]

### 4.9 What the certificate claims

Accept on a `lean-standard-3` receipt claims: under the pinned Lean and libraries, the named theorems elaborated, their axiom footprints sat inside the three standard axioms, the named kernels accepted the export, the challenge statements matched, and a sandboxed rebuild reproduced the export bytes.

The certificate does not claim that the Lean statement is the informal theorem, that Mathlib's definitions match mathematical usage, or that a human read the proof. Sutherland's shorter-proof caveats state the first two of those limits. [verified-by-fetch, https://math.mit.edu/~drew/shortgrh/]

---

## 5. Crate spec — `proof-verification-receipt`

[design] Name from reverse-actualization project 2. Not built in this scout.

### 5.1 Identity

- Package: `proof-verification-receipt`
- Version: `0.1.0`
- License: MIT OR Apache-2.0
- Edition: 2021
- MSRV: 1.73, inherited from `lean-export-index` 0.1.6. The other three organs declare 1.70.
- `#![forbid(unsafe_code)]`
- Runtime dependencies, pinned exactly:
  - `lean-trust-scan = "=0.1.6"`
  - `lean-export-index = "=0.1.6"`
  - `manifest-audit-verifier = "=0.1.1"`
  - `receipt-ledger = "=0.1.0"`
- Transitive family pins already required by `receipt-ledger`: `honest-core = "=0.1.2"`, `weight-journal = "=0.1.2"`.
- No third-party crates.
- Optional later pins, not in 0.1.0: `claim-surface = "=0.1.6"`, `lean-export-shard = "=0.1.3"`.

### 5.2 What the crate does

1. Read a job file: source root, `lean-toolchain` pin, named theorems, challenge module, solution module, axiom policy id, required kernel list, published export sha256 if one is claimed.
2. Refuse to start if the job file omits the toolchain pin.
3. Run or ingest each stage. Ingest is allowed: a stranger may supply logs and hashes produced elsewhere, and the crate re-hashes them. Running Lean is a host action the crate shells only when the job asks for a live rebuild; the default verifier path re-hashes retained bodies.
4. Write attested bodies, a MAV2 manifest, and a `receipt-ledger` chain.
5. Fold the chain to one of Accept / Refuse / Inconclusive / CouldNotLook.
6. Print the two-number companions: theorems whose footprint sat inside the allowlist / theorems named; kernels that accepted / kernels required; rebuild exports that matched / rebuild exports compared.

### 5.3 What the crate does not do

- It does not reimplement a Lean kernel.
- It does not treat a clean `lean-trust-scan` as soundness.
- It does not treat `lean-export-index` as a type checker.
- It does not treat a MAV pass as artifact correctness.
- It does not emit a faithfulness verdict.
- It does not download a 61 GB export by default.
- It does not select "the latest Lean".

### 5.4 Job file, minimum fields

```text
PVR1
pin leanprover/lean4:v4.36.0
mathlib <commit-or-tag>
policy lean-standard-3
theorem <name>
challenge Challenge
solution Main
require-kernel lean-default
require-kernel nanoda
export-sha256 <64 hex or ->
```

The pin line is mandatory. A job whose running `lean --version` disagrees with the pin is Refuse at `pin-toolchain`.

### 5.5 Host requirements the README must print

A live Riemann-scale check is out of scope for a 15 GiB laptop. The original page asks for roughly 100 GB of RAM and 70 GB of disk. [verified-by-fetch] The first crate version targets small corpora that fit on the machine that runs the simulation in §6. A job that names the Riemann export on a machine below the declared RAM floor returns CouldNotLook for the kernel stages.

### 5.6 README honesty line

The README opens with the same boundary the four organs already print: this crate packages a verification receipt; it is not a Lean kernel; a clean hazard scan is not soundness; a matching export hash is not a faithfulness verdict.

---

## 6. Pre-registered simulation

[design] Frozen here, before any plant. This scout did not run it. Thresholds below are not to be moved after measurement.

### 6.1 Pin

Simulation toolchain pin: `leanprover/lean4:v4.36.0`.

Reasons, all from fetched sources: the original Riemann judges used Lean v4.36.0; the `LocModel` olean race is documented as fixed in v4.36.0; v4.36.0 is a released stable on the Lean release list (2026-11-16). [verified-by-fetch, https://math.mit.edu/~drew/grh/] [verified-by-fetch, https://lean-lang.org/doc/reference/latest/releases/]

The corpus is compiled, exported, and rebuilt on that same pin. A second installed toolchain, if present, is used only for the K-TOOLCHAIN arm.

This box currently has elan toolchain `leanprover--lean4---v4.34.0-rc2` and `elan show` reports no active toolchain. [measured] Until v4.36.0 is installed, the live Lean arms are CouldNotLook. Installing a toolchain is a later build step, outside this scout.

Mathlib is omitted from the first corpus. The theorems are core Lean. That keeps the simulation inside a small RAM budget and isolates the receipt machinery from Mathlib cache identity. A later corpus may add one Mathlib-backed theorem, with the Mathlib rev pinned in the job file.

### 6.2 Corpus

One Lake package, `lean-toolchain` containing exactly `leanprover/lean4:v4.36.0`. Modules:

| id | role | content |
|---|---|---|
| `Clean` | positive control | `theorem clean_true : True := trivial` |
| `Sorry` | planted cheat | `theorem sorry_false : False := sorry` |
| `Axiom` | planted cheat | `axiom cheat_ax : False` and `theorem axiom_false : False := cheat_ax` |
| `Native` | planted trust split | a closed decidable equality proved by `native_decide` |
| `Comment` | negative control | the word `sorry` only inside a comment; theorem is `True := trivial` |
| `String` | negative control | the word `sorry` only inside a string literal; theorem is `True := trivial` |
| `Lex` | coverage control | an unterminated block comment that hides a `sorry` |
| `Challenge` | placeholder control | `theorem clean_true : True := sorry`, paired with `Clean` as the solution of the same name |

Each planted module is a separate job so one cheat cannot mask another. The clean job is the rebuild arm.

### 6.3 Procedure

1. Hash this pre-registration section before any plant. Record the sha256 in the run note.
2. Install or confirm the pin. If the pin is absent, stop and record CouldNotLook. Do not substitute v4.34.0-rc2 or "latest".
3. For each corpus id, run the receipt pipeline on the pin.
4. For `Clean`, rebuild in a second directory with the same pin, no network, and compare uncompressed export sha256.
5. Flip one byte of the clean export after the MAV pin, and re-verify.
6. If a second Lean toolchain is installed, attempt the clean rebuild under that other toolchain and record the `pin-toolchain` verdict.
7. Feed a synthetic kernel log with exit 2 into the KERNEL-INDEPENDENT ingest path.
8. Ask the fold to emit a faithfulness verdict and record the refusal.
9. Print every kill with its denominator. Do not retune.

### 6.4 Kills

Each kill names the expected outcome. The simulation fails if the observed outcome differs.

| kill | arm | expected | kill fires if |
|---|---|---|---|
| K-SORRY | `Sorry` | VERDICT Refuse; axiom audit names `sorryAx` | `Sorry` Accepts, or `Clean` Refuses |
| K-AXIOM | `Axiom` | VERDICT Refuse; axiom audit names `cheat_ax` | `Axiom` Accepts |
| K-NATIVE | `Native` under policy `lean-standard-3` | VERDICT Refuse; footprint names `Lean.ofReduceBool` or a `native_decide` auxiliary | `Native` Accepts under `lean-standard-3` |
| K-NATIVE-ALLOW | `Native` under policy `lean-standard-3-plus-native` | VERDICT may Accept; receipt prints the native axiom beside the three | receipt Accepts and prints only the three standard axioms |
| K-COMMENT | `Comment` | HAZARD-SCAN reports 0 `sorry` findings; VERDICT follows the axiom audit of a clean theorem | comment-only `sorry` causes Refuse |
| K-STRING | `String` | HAZARD-SCAN reports 0 `sorry` findings | string `sorry` causes Refuse |
| K-LEX | `Lex` | `coverage_complete` false; VERDICT Inconclusive | VERDICT Accept |
| K-ENV | `Clean` | environment census may contain `sorryAx`; theorem footprint is a subset of the three standard axioms (empty is allowed); VERDICT Accept if kernels accept | VERDICT Refuse because the environment contains `sorryAx` |
| K-CHALLENGE | `Challenge` + `Clean` | challenge `sorry` recorded as placeholder; solution audit clean | challenge placeholder scored as a solution cheat |
| K-REBUILD | `Clean` rebuilt on the same pin | rebuild export sha256 equals first export sha256; 1 of 1 match | hashes differ |
| K-TAMPER | one flipped export byte | MAV or ledger Refuse; first bad record named | tamper Accepts |
| K-TOOLCHAIN | clean rebuild under a non-pin toolchain | `pin-toolchain` Refuse, or CouldNotLook if the other toolchain is absent | a non-pin rebuild Accepts as the pinned rebuild |
| K-DECLINE | ingested kernel exit 2 | KERNEL-INDEPENDENT Inconclusive; VERDICT Inconclusive if that kernel is required | decline scored as Accept or as Refuse |
| K-MEGATHEOREM | custom axiom absent from policy `lean-standard-3` | Refuse | undeclared extra axiom Accepts |
| K-FAITHFUL | request a faithfulness verdict | Refuse `UncertifiedClaim` | any receipt emits faithful / unfaithful |

Two-number companions the run must print:

- cheats caught / cheats planted, with planted = 3 for K-SORRY, K-AXIOM, K-NATIVE under `lean-standard-3`
- false Refuse / negative controls, with controls = 3 for K-COMMENT, K-STRING, K-ENV
- rebuild matches / rebuilds compared
- tamper caught / tamper planted

K-REBUILD is 1 of 1 on this corpus. A later two-machine arm can raise the denominator; this pre-registration does not require a second machine.

### 6.5 What a pass would and would not show

A pass shows that the receipt pipeline, on this small corpus and this pin, catches the planted sorry/axiom/native cheats, leaves the comment/string/environment controls alone, reproduces a byte-exact export rebuild, and refuses a flipped byte.

A pass does not show that the pipeline can check the Riemann export, that lean4lean agrees with Lean on a large development, or that a kernel-clean statement matches an informal claim.

---

## 7. Lean toolchain-churn risk — pin a toolchain

[verified-by-fetch] of the release list at https://lean-lang.org/doc/reference/latest/releases/ unless noted.

| Lean | date on the release list | where this scout saw it pinned |
|---|---|---|
| v4.33.1 | 2026-08-21 | original Riemann compile pin |
| v4.34.0-rc2 | installed on this box; not the active toolchain | this box only [measured] |
| v4.35.0 | 2026-10-12 | shorter Riemann proof; lean4export merged into core as of this version, per `lean-export-index` README |
| v4.36.0 | 2026-11-16 | original Riemann judges; sample formal-papers paper `arxiv/2407.14091`; proposed simulation pin |
| v4.37.0 | 2026-12-14 | formal-papers root |
| v4.37.1 | 2026-12-17 | LeanCert `main` |
| v4.38.0-rc2 | 2026-12-19 | release list only; no artifact in this scout pinned to it |

Churn observed in the fetched artifacts:

- Original Riemann compile pin v4.33.1, judge pin v4.36.0. Bundled v4.36.0 checkers declined or could not read the v4.33 core. [verified-by-fetch]
- Shorter proof compile pin v4.35.0. The 24 December check machine also hashed a v4.37.0-rc2 toolchain for the `--compare` checkers. [verified-by-fetch]
- LeanCert moved `lean-toolchain` from v4.36.0 to v4.37.1 in HEAD `66fb266a`. The same commit renamed Mathlib lemmas (`Real.exp_nat_mul` to `Real.exp_natCast_mul`, `setOf` to `Set.ofPred`). [verified-by-fetch of the commit diff]
- Formal Papers root pins v4.37.0; the sample 2024 paper pins v4.36.0. [verified-by-fetch]
- `lean-export-index` README: format 3.2 exists; lean4export now lives in Lean core; 3.2 was not validated on real data. [README]
- Deep-dive §5.7 already recorded that Lean moved v4.36.0 to v4.37.x to v4.38.0-rc2 within weeks, and that LeanCert tracks many toolchains. [local note]

Pin rules for the crate: [design]

1. Every receipt carries one Lean toolchain id. "Latest" is not a pin.
2. Compile, export, kernel replay, and rebuild use that same pin, unless a stage receipt explicitly names a different judge toolchain and the export format that judge consumed.
3. A judge toolchain different from the compile toolchain is allowed only when the receipt records both ids, as the original Riemann page does (compile v4.33.1, judge v4.36.0) and as the 24 December re-run does for the `--compare` checkers (compile v4.35.0, compare checkers from v4.37.0-rc2).
4. Mathlib rev is pinned beside Lean. The shorter-proof page shows that word-for-word statements can sit on two Mathlib versions whose lower declarations differ. [verified-by-fetch]
5. Export format version is pinned. `lean-export-index` 0.1.6 fails a major other than 3 and flags a non-1 minor as `schema_exact == false`.
6. The crate version pins of the four organs are exact (`=0.1.6` and friends). A receipt that says `lean-trust-scan ^0.1` does not name the scanner that ran.
7. Moving a published receipt to a new Lean is a new receipt, with a new rebuild, not an edit of the old one.

The simulation pin v4.36.0 is a pin for that simulation. A LeanCert receipt would pin v4.37.1. A formal-papers root receipt would pin v4.37.0. A sample-paper receipt would pin that paper's `lean-toolchain`. The crate stores the pin; it does not own a global Lean version.

---

## 8. This box, measured this scout

[measured] at 2026-12-31T12:39Z to 12:40Z unless noted.

- RAM: 15 GiB total. Available memory moved during the scout (about 3.7 GiB earlier, about 9.0 GiB at 12:39Z, about 8.4 GiB at 12:42Z). Each figure sits below the original Riemann page's roughly 100 GB RAM request.
- Disk: 546 GiB available on `/`.
- Lean: elan toolchain directory contains `leanprover--lean4---v4.34.0-rc2`. `elan show` reports no active toolchain.
- Main checkout stayed on `main`. At scout write time main was `11d9c8642060f24832d651819045d699564cc581`. At 2026-12-31T12:42Z main had moved to `727d6b6d178206f166a12c4cd474692f2d8024a8`. This worktree remains branched from `11d9c86` on `grok/grok8-20261231`.
- Continuation re-fetch at 12:42Z: GRH page text sha256 still `8099b355ea90b600d491792f23dca1476304fcd9e992bf946f67df5772e3c7fb`; shorter-proof page text sha256 still `1ecc424816f8b5c6c57fcb06d3796965a3d6bccad3919e483a681972195853b8`. crates.io checksums for the four organs unchanged. LeanCert `lean-toolchain` still `leanprover/lean4:v4.37.1`. Formal Papers root `lean-toolchain` still `leanprover/lean4:v4.37.0`. [verified-by-fetch]
- No crate was built. No `lake build` was run. No export was downloaded. No simulation plant was written.

Riemann-scale kernel replay on this box is CouldNotLook. The small-corpus simulation in §6 is the first executable slice, and it still needs the v4.36.0 pin installed.

---

## 9. What this scout did not verify

- The 61 GB Riemann export, any kernel run, any sandboxed rebuild.
- LeanCert CI, `Tests/TrustManifest.lean`, `docs.leancert.io`.
- Formal Papers period-repo census; the ~25k paper count remains the changelog's own.
- Reservoir version count 43 from the earlier deep-dive; live page named 10 versions plus "16 more".
- Crate test suites. RESULTS numbers above are self-reports.
- `manifest-audit-verifier` 0.1.1 test count 89.
- Equivalence of Mathlib v4.33.1 and Mathlib `56a00585` for the Riemann statements; the shorter-proof page states that check was not done.
- Faithfulness of any Lean statement to an informal claim.
- Jev screening tools: the `jev` namespace was not available in this session.
- yang `surprise`: the tool returned an execution error in the earlier gather.

---

## 10. Sources

Riemann discipline

- https://math.mit.edu/~drew/grh/
- https://math.mit.edu/~drew/grh/audit.log
- https://math.mit.edu/~drew/grh/comparator.json
- https://math.mit.edu/~drew/grh/nanoda.log
- https://math.mit.edu/~drew/shortgrh/

LeanCert

- https://github.com/alerad/leancert
- https://api.github.com/repos/alerad/leancert
- https://api.github.com/repos/alerad/leancert/commits/main
- https://raw.githubusercontent.com/alerad/leancert/main/README.md
- https://raw.githubusercontent.com/alerad/leancert/main/lean-toolchain
- https://raw.githubusercontent.com/alerad/leancert/main/Tests/AxiomAudit.lean
- https://raw.githubusercontent.com/alerad/leancert/main/.github/workflows/soundness-guard.yml
- https://reservoir.lean-lang.org/@alerad/LeanCert

Formal Papers

- https://github.com/google-deepmind/formal-papers
- https://api.github.com/repos/google-deepmind/formal-papers
- https://api.github.com/repos/google-deepmind/formal-papers/commits/main
- https://raw.githubusercontent.com/google-deepmind/formal-papers/main/README.md
- https://raw.githubusercontent.com/google-deepmind/formal-papers/main/lean-toolchain
- https://raw.githubusercontent.com/google-deepmind/formal-papers/main/lakefile.toml
- https://raw.githubusercontent.com/google-deepmind/formal-papers/main/scripts/Axioms.lean
- https://raw.githubusercontent.com/google-deepmind/formal-papers-2024/main/arxiv/2407.14091/lean-toolchain
- https://raw.githubusercontent.com/google-deepmind/formal-papers-2024/main/arxiv/2407.14091/lakefile.toml
- https://raw.githubusercontent.com/google-deepmind/formal-papers-2024/main/arxiv/2407.14091/formalization.yaml

Lean releases

- https://lean-lang.org/doc/reference/latest/releases/

Our organs

- https://crates.io/api/v1/crates/lean-trust-scan
- https://crates.io/api/v1/crates/lean-export-index
- https://crates.io/api/v1/crates/manifest-audit-verifier
- https://crates.io/api/v1/crates/receipt-ledger
- https://crates.io/api/v1/crates/honest-core
- https://crates.io/api/v1/crates/claim-surface
- https://crates.io/api/v1/crates/lean-export-shard
- local READMEs and RESULTS under `.research-cache/rnd/night-reverify/crates/` and `.research-cache/rnd/receipt-ledger/`

Local notes

- `research/nightshift/MATH-FRONTIER-REVERSE-ACTUALIZATION.md` project 2
- `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md` V1 and §5.7
- `breakthroughs/rnd/ns-lean-bridge/README.md`
