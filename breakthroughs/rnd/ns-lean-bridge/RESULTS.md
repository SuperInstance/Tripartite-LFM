# RESULTS — ns-lean-bridge Phase-0 spike: asked vs measured

**Date:** 2026-12-30 · **Scope:** `breakthroughs/rnd/ns-lean-bridge/` only ·
publish=false, no git remotes, nothing pushed, no /tmp artifacts.

## Asked vs measured

| # | asked | measured |
|---|---|---|
| 1 | Rust crate, zero third-party deps, `forbid(unsafe_code)`, MSRV 1.70 attempt | **Done.** `Cargo.toml`: no `[dependencies]`, `publish = false`, `rust-version = "1.70"`; lib has `#![forbid(unsafe_code)]` + `#![warn(missing_docs)]`. MSRV: code avoids post-1.70 features (no let-chains/let-else — two attempts were caught and rewritten during development); gates executed on rustc 1.99.1 only (no 1.70 toolchain here): **attempted, not machine-verified** |
| 2 | lean file walker + inventory schema + uses-graph (decl names; theorem/lemma/def/axiom/instance; sorry w/ line numbers; native_decide, axiom, partial def, unsafe, #exit, set_option escapes; lean-trust-scan taxonomy) + JSON + MAV2 output | **Done.** Walker sorts by relative path; inventory schema `ns-lean-bridge/inventory/v1`; 12 declaration kinds incl. namespace-resolved FQNs; hazard taxonomy aligned by name with lean-trust-scan 0.1.6's `HazardKind::ALL` (21 kinds) + 2 additions (`exit`, `o_bang`); proof-graph-lite 376,371 deduped edges; MAV2 manifest pins inventory+graph+corpus tree |
| 3 | synthetic per-hazard tests, golden fixtures, fixed seeds | **Done.** 12 golden fixtures (`tests/fixtures/hazards/`), 14 hazard tests + 11 unit tests (SHA-256 NIST vectors, MAV2 tree-digest cross-validation vs manifest-audit-verifier's demo fixture `d73f789e…`, JSON determinism, lexer behaviours) + 3 MAV2 shape tests + 3 CLI contract tests |
| 4 | integration test over FETCHED OpenAI files, skip-if-absent | **Done.** `tests/integration_openai.rs` — runs when `fixtures/fetched/<sha>` exists (21.8 s; fixed-seed assertions: counts, digests, headline decls, tree-digest cross-check vs python pipeline), prints SKIP otherwise |
| 5 | RUN the real audit (file count, LOC, axioms, sorries, native_decide, build instructions, headline extraction; zero correctness claims) | **Done — see AUDIT-REPORT.md.** 2,669 files (2,659 lean), 641,332 LOC, 52,536 declarations; sorries **4** (not zero — all `:= by sorry` in ComparatorChallenges statement files; proof trees sorry-free); axioms: **0 declarations** in corpus (repo-asserted list propext/Classical.choice/Quot.sound quoted as `[repo-asserted]`); native_decide **0**; build pins quoted verbatim (lean v4.34.0-rc2, mathlib rev v4.34.0-rc2 → resolved 85e3a25e…); headline: all 4 repo-asserted breakdown/singularity declarations independently extracted + 35 name-pattern matches. Extraction only, zero correctness claims anywhere |
| 6 | AUDIT-REPORT.md (evidence labels, re-runnable commands) + RESULTS.md | **Done.** Both in repo root; evidence labels extend the PROGRAM-QWEN key |
| 7 | gates: cargo test / clippy -D warnings / fmt; fetch tree digest recorded | **Done, all clean.** test: 34 passed / 0 failed; clippy `-D warnings`: clean; `fmt --check`: clean. Fetch tree digest `f4adece8be45c01d6579e4cf5cf38feeb6d067af3d58519a1a90f814db579828` recorded in `fixtures/TREE-DIGEST.txt`, AUDIT-REPORT §1, and `audit-output/manifest.mav` |
| 8 | fetch via gh api (contents + trees recursive; no bulk clone if size unknown; declared byte budget; record every HTTP outcome) | **Done.** Listed tree first (2,673 entries), declared 40 MiB .lean budget (corpus = 32.16 MiB → complete fetch), fetched via metadata + tree API + **single tarball export at the pinned commit** (not a clone); all 4 HTTP calls logged in `fixtures/fetch-log.tsv` (all 200); per-file git blob SHA-1 verification 2669/2669 OK |

## Deviations & discrepancies (honest log)

1. **Lane number:** the briefing says "lane 8"; PROGRAM-QWEN.md and
   NAME-CHECKS.tsv assign `ns-lean-bridge` to **lane 5** (lane 8 is
   `ns-metal`). Followed the program doc.
2. **Sorries "ideally zero":** measured 4, reported exactly (locations in
   AUDIT-REPORT §3). They are intentional challenge placeholders in the
   ComparatorChallenges statement modules, not in proof files. The repo's own
   `formalization.yaml` asserts `sorry_count: 0` `[repo-asserted]` — that
   assertion counts differently than this lexical scan (it plausibly excludes
   the statement files); the discrepancy is reported, not adjudicated.
3. **`O!` occurrences:** 0 in the corpus (grep-verified); the detector exists
   and is fixture-tested, the corpus simply has none.
4. **Heritage crate versions:** local clones were older (lean-trust-scan
   0.1.3/0.1.4, claim-surface 0.1.4, manifest-audit-verifier 0.1.0); the
   exact 0.1.6/0.1.6/0.1.1 tarballs were fetched from crates.io (HTTP 200)
   into gitignored `.heritage-refs/` for API reference. ns-lean-bridge does
   **not** depend on them (zero deps, independent implementation).
5. **Sibling-lane firewall respected:** no sibling-lane analysis outputs read;
   the repo was fetched independently via `gh api` this session.
6. **Fetch method nuance:** "fetch .lean files up to a declared byte budget"
   was satisfied via one tarball export at the pinned commit after the tree
   listing established the size (33.7 MB > any small budget) — documented in
   `fixtures/LICENSES.md`; per-file integrity comes from git blob SHA-1
   verification against the tree API, not per-file `contents` calls.
7. **Bugs the re-verify contract caught during development** (both fixed and
   pinned by tests): (a) verify digested JSON without the trailing newline
   that audit wrote; (b) `--out` inside the audit root made later runs
   inventory the artifacts themselves (now warned; tests use sibling dirs).
   Also fixed pre-gate: whitespace lexing, raw-string terminator logic,
   `#print axioms` detection, `IO.Process.spawn` prefix matching, `.partial`
   member-call false positives.
8. **MAV2 tree digest cross-validated three ways:** python fetch pipeline ==
   Rust `tree-digest` CLI == Rust integration test; and this crate's tree.rs
   reproduces manifest-audit-verifier 0.1.1's demo fixture digest exactly
   (unit test).

## Headline inventory (fetched repo)

| metric | value |
|---|---|
| commit | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| files | 2,669 (2,659 `.lean`) |
| LOC | 641,332 |
| declarations | 52,536 (theorem 38,512 · def 10,827 · instance 1,589 · abbrev 899 · structure 667 · lemma 28 · inductive 14) |
| sorries | 4 (ComparatorChallenges statement files only) |
| axiom declarations | 0 |
| native_decide | 0 |
| print_axioms commands | 4 (repo's own checks on the 4 headline theorems) |
| uses edges | 376,371 |
| inventory digest | `7561b95175b64ab310812bb83c8a45b2ae5652c7ee801daceeb9263a2b5a20a7` |
| tree digest (MAV2) | `f4adece8be45c01d6579e4cf5cf38feeb6d067af3d58519a1a90f814db579828` |
| headline decls | `NavierStokes.Comparator.navier_stokes_breakdown_R3` (C), `…breakdown_periodic` (D), `Euler.euler_breakdown_R3`, `Euler.exists_compact_smooth_euler_singularity` — all extracted; correctness NOT claimed |
| toolchain / mathlib pin | `leanprover/lean4:v4.34.0-rc2` / rev `v4.34.0-rc2` (resolved `85e3a25e006c35636f0e53b0e9296caca2685bc0`) |

## Blockers / remaining risks

- None blocking. Remaining risks are the documented lexical-triage limits
  (AUDIT-REPORT §7): macros/quotes can hide constructs; FQN resolution and
  `sorry_in_instance` are heuristics; bare-name edges are
  namespace-ambiguous by design.
- MSRV 1.70 is declared but not machine-verified (no such toolchain locally).
- The fetched corpus (33.7 MB) is gitignored by design; re-fetch with
  `bash scripts/fetch-corpus.sh` (must yield tree digest `f4adece8…`).
