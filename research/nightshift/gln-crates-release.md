# gln-crates Stage-3 release — published to crates.io

Date: 2026-12-30. Five crates extracted from the Lean "claim surface" program were
reviewed (expertise-first, four independent reviewers), fixed, independently
re-verified (G1), numerically re-checked (G2), documentation-locked, packaged and
published after explicit user go.

## Published

| crate | version | crates.io status |
|---|---|---|
| `claim-surface` | **0.1.1** | live (HTTP 200); 0.1.0 superseded (CS-14 raw-string lexer bug) |
| `lean-trust-scan` | **0.1.1** | live (HTTP 200); 0.1.0 superseded |
| `verdict-log` | 0.1.0 | live (HTTP 200) |
| `lean-export-index` | **0.1.1** | live (HTTP 200); 0.1.0 superseded |
| `lean-export-shard` | 0.1.0 | live (HTTP 200); depends on `lean-export-index` |

All five are `MIT OR Apache-2.0`, zero external runtime dependencies (lean-export-shard
depends on lean-export-index), edition 2021 except verdict-log (edition 2024, rust-version 1.85).

## Measured baselines (from the generated RESULTS documents)

- **claim-surface** — Challenge.lean: 5,230 declarations; 2,309 Prop; clauses 156 / top-and 127 / total-and 232;
  atoms 278/298; duplicates 654; closure strict 3,200/1,674, loose 3,217/1,686, core 581/400;
  review units 1,674/2,309; resolution exact 2,593 / suffix 200 / last_seg 1 / bare 10,717 / at_ref 11 /
  ambiguous 3 / external 12,536; edges 13,522 records / 19,302 occurrences / 0 self-edges;
  sorry 516 / non-trailing 3 / new_file 643 / vacuity 0. 106 tests.
- **lean-trust-scan** — 1,005 hazards: 429 sorry + 87 sorry_in_instance (84 in_instance + 3 non-trailing)
  + 1 macro + 1 elab + 1 env_mutation (use_count 643) + 486 set_option; maxSynthPendingDepth 311;
  io_process 0; closure 518. 46 tests. Shipped Cargo.lock v3, rust-version 1.70.
- **verdict-log** — con-ron 1,598,150 / 2,314,919 = 69.037% (tenths 690, "69.0%"); aggregate
  3,196,300 / 4,629,838 = 69.0%. 56 tests. Schema `verdict-log/run/v1`, plus `lint` subcommand.
- **lean-export-index** — 1 MiB prefix 2,275 decls / 65.115 B per decl / 1.911%; 8 MiB prefix 12,877 /
  92.548 / 1.587%; projection 2^30 decls 1,576,126 = 68.086% (1,164,727,523 lines; 67,751,596,522 bytes);
  con-ron cap 1,088,853,722 -> 1,598,150 = 69.037%; 77.554 B/decl; 33 tests. Shipped Cargo.lock v3,
  rust-version 1.73.
- **lean-export-shard** — max 2000: 2 shards / 2,275 decls / 1.757802 duplication / 1,724 duplicates /
  0 unplaceable; max 900: 9 shards / 2,250 / 3.532889 / 25; exact-byte test 6,891,350 -> 2 shards,
  6,891,349 -> 3 shards; 20 tests. Shipped Cargo.lock v3, rust-version 1.73.

## What the release gate caught (and fixed before publishing)

An independent final readiness audit returned **conditional-go** and found:

1. **Lockfile vs MSRV mismatch.** Three crates declared `rust-version = "1.99"` initially; genuine
   floors were measured at 1.70 / 1.73 (the 1.99 was honest only about the build toolchain). After
   lowering the declarations, the shipped `Cargo.lock` was still lockfile **v4**, which cargo
   1.70/1.73 cannot read. Fixed by regenerating v3 lockfiles with the floor toolchains
   (`cargo +1.70.0 generate-lockfile` / `+1.73.0`) and re-verifying `--locked` at the floor.
2. **Packaging defect in lean-export-shard.** Four of eighteen acceptance tests read the external
   `../../m4-scratch` fixture that is not shipped, so `cargo test` inside the extracted `.crate`
   failed 4/18. Fixed by adding the same skip-when-absent guard the index crate already used.
3. **Doc inconsistencies.** index README/RESULTS said "1.185B lines" where the figure is expr slots;
   trust-scan FIX-NOTES left a BOM residual that had been fixed; shard README cited toolchain 1.99.1
   without the declared 1.73 floor and quoted stale test counts.
4. **lean-trust-scan NF-5 / NF-6 partially fixed** (Low residuals recorded), NF-1 (Medium) verified fixed.
   Four new Low findings recorded in the reverify report.
5. **claim-surface CS-14 (found after publication by an independent lexer-conformance check).**
   Zero-hash raw strings (e.g. `r"abc"`) were mis-lexed: `raw_string_hashes()` returned the `#`
   count without advancing `self.pos`, so `scan_raw_string` (which expects `pos` at the opening
   quote) matched the opening quote as the terminator and swallowed the following code. The
   existing tests only covered `r#"..."#` / `r##"..."##`. Fixed in 0.1.1 with `self.pos = j`
   in `raw_string_hashes`; 8 new tests; Challenge.lean baselines unchanged; all three lexers now
   agree on the independent adversarial snippet (digest 0x73b7e98322bb6065).

Also found earlier: the packager works even though `.research-cache/` is gitignored (cargo
falls back to a directory walk); all five crates.io names were free (HTTP 404).

## Pointers (working area, gitignored)

- `.research-cache/gln-crates/stage3/review/` — review and re-verification reports
  (`rev-*.md`), `TRIAGE.md`, `G1-G2-INDEPENDENT-CHECKS.md`, `PACKAGING-PREFLIGHT.md`,
  `readiness-audit.md`, `rev-nonexec-static-reverify2.md`, packaging logs under `logs/`.
- `.research-cache/gln-crates/docs/STAGE3-NOTES.md` — final baselines, old->new tables, limitations.
- `.research-cache/gln-crates/stage3/<crate>/` — source, README/RESULTS/FIX-NOTES/CHANGELOG.

## Caveats

- No claim of semantic fidelity or proof-truth is made by any of these crates; they are
  extractors/scanners/ledgers and say so in their own docs.
- FNV-1a hashes are non-cryptographic; COBS/receipt framing is not authentication.
- verdict-log's declared 1.85 floor was never compiled locally (only 1.88+ tested); documented.
