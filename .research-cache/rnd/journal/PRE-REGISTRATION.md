# PRE-REGISTRATION — weight-journal 0.2.0

Frozen before the first `cargo test`, clippy, fmt, or consumer re-gate of this lane.
Do not retune after measurement. A miss is a deliverable.

Lane: grok6. Branch: `grok/grok6-journal-refine-20270101`.
Worktree: `/home/proart/tmp/wt-grok6-journal`.
Source of record: published `weight-journal` 0.1.2 tarball
sha256 `82378ca82a79682d0fa581d47cc870f46002a019a553a781a312dc8d5fdef284`.
Vendored `.research-cache/weightloom/crates/weight-journal` differs from that tarball only in `Cargo.toml` (human manifest versus cargo-normalized). Sources, tests, README, RESULTS, and licenses match the tarball.

## Scope frozen

Additive only.

- `Journal<N>`, `tensor_id_from_name`, WLJN version 1, decode of the fixed slab, and the published goldens stay.
- New std `GrowableJournal`. Same record chain and the same WLJN bytes for the same records. `Journal<N>` still returns `AppendError::Full`.
- New std `NameTable`. `insert` of a second distinct name whose `tensor_id_from_name` equals an already bound id returns `NameError::Collision` and leaves the table unchanged. The second name is not stored. Lookup by id never returns one name while hiding another.
- Merge: if the deduplicated record count is `<= 128`, `conflicts_of` runs the published quadratic loops. If the count is `> 128`, an index groups by `tensor_id` and compares cross-actor pairs in the same `(i, j)` order with `i < j` on the canonical record array. Lane-divergence stays the adjacent-pair rule. `sort_conflicts` stays. The large-k path must emit the same conflict vector and the same merged encoding as the quadratic reference.
- Threshold `128` is frozen because published `weight-audit-kit` 0.2.0 sets `JOURNAL_CAPACITY = 64`, so a two-lane merge holds at most 128 records, and every published weight-journal test merges at most 24 records.
- No new `DecodeError`, `AppendError`, or `VerifyError` variants. forget-cert 0.2.1 and weight-audit-kit 0.2.0 match `VerifyError` exhaustively.
- MSRV stays 1.70. Zero third-party dependencies. `#![forbid(unsafe_code)]`.
- Version bump `0.1.2` → `0.2.0`.
- README examples are rewritten so they compile, and the README is included as a crate doctest.
- Side table is not part of the WLJN encoding. WLJN version stays 1.

## Consult that changed this freeze

Claude Haiku 4.5 and Gemini 3.5 Flash reviewed the draft before this freeze.

- Gemini: an indexed merge that changes pair order can change the first overlapping region and the conflict vector. Freeze requires `(i, j)` order identical to the quadratic scan, plus a differential test against a quadratic reference.
- Gemini: growable decode must reject a count whose byte length overflows before allocating. Freeze requires `checked_mul` and a length check against the input before `Vec` growth.
- Gemini and Claude: do not search for a collision inside `cargo test`. Freeze requires an offline birthday search, then a pinned pair. The test fails unless the names differ and the truncated ids are equal.
- Claude: measure consumer merge size before picking the threshold. Freeze uses the published kit capacity 64 and sets the small-k ceiling to 128.
- Collision rule: Gemini recommended refusing the second name; Claude recommended storing both and failing ambiguous lookup. This freeze refuses the second insert. The journal bytes cannot carry the name, so storing both would let two tensors share one on-wire id. The kill accepts refuse or disambiguate; silent merge is the failure.
- Not adopted: a new `alloc` feature (the crate already gates `Vec` on `std`); deferring `NameTable`; keeping the quadratic scan for every `k`.

## Kills

A kill fires only on the rule written here. Thresholds are not moved after the run.

| id | rule | fail |
|---|---|---|
| K1 | Published exhaustive core tamper: 64-record `Journal` encoding, every byte XOR `0x01`. Denominator is the encoding length. Pass only if caught equals that length and missed is 0. Expected published length 18,413. | caught != denominator, or denominator != 18,413 |
| K2 | Published randomized core tamper: 1,000-record encoding, 1,000 trials, SplitMix64 seed `0x0017_0000_0000_0001`. Pass only if caught is 1,000/1,000. | caught != 1,000 |
| K3 | Growable tamper campaign, seeded, denominator printed. Fixture: the same 64-record content as K1, stored in `GrowableJournal`. Exhaustive single-byte XOR `0x01` over that encoding, plus 1,000 randomized trials, SplitMix64 seed `0x4752_4F57_0000_0001`. Pass only if both campaigns catch every trial. | any miss, or a denominator that is not printed |
| K4 | Truncation-collision pair. After this freeze, an offline Pollard-rho search may pin two distinct names. The kill test asserts the names differ and `tensor_id_from_name` agrees. `NameTable::insert` of the first name succeeds; insert of the second returns `Collision`; the table still resolves only the first name; the second name is absent. Pass only if the pair is refused and not merged. | pair does not collide, second insert succeeds, or the second name becomes resolvable |
| K5 | Two-run byte identity. The published 5-record fixture digest stays `8bc9e6b8e64e4e30ecb74a55dc860e66788850524c72796d48c061ea6e04c8ef` on two separate runs. The same records encoded from `GrowableJournal` match the `Journal` bytes on both runs. | any digest or byte mismatch |
| K6 | Published merge goldens and law trials stay at 0 violations: commutativity 200, associativity 200, idempotence 200, determinism 100, and the 9 conflict fixtures. | any violation or golden mismatch |
| K7 | Differential merge. For deduplicated counts 128 and 129, and for one seeded count of 160, the indexed path and a quadratic reference produce identical records, identical conflict vectors, and identical merged encodings. Count 128 must take the small-k path; count 129 must take the indexed path. | any mismatch |
| K8 | `Journal<N>` sources that the task requires unchanged stay byte-identical to the published tarball: `src/journal.rs`, `src/record.rs`, `src/sha256.rs`, `src/encoding.rs`. | any hash change |

If the offline collision search does not finish, K4 is `CouldNotLook` and the crate is NOT-READY. The search is not replaced by a synthetic id.

## Gates

- `cargo test --locked` on stable.
- `cargo +1.70.0 test --locked`. If the lockfile is version 4 and cargo 1.70 cannot read it, move the lock aside, run the MSRV tests, restore the lock byte-identical, and record both sha256 values. Published 0.1.2 lock is version 3; the candidate lock is kept at version 3 if cargo 1.70 can generate it.
- `cargo +1.101.0 clippy --all-targets -- -D warnings`.
- `cargo fmt --check`.
- `cargo build --no-default-features` on stable, to confirm the no_std core still builds.
- fmt or clippy drift is repaired only when behavior-preserving, and the repair is disclosed.

## Blast radius

Re-gate scratch copies of published receipt-ledger 0.2.0, forget-cert 0.2.1, and weight-audit-kit 0.2.0 with `[patch.crates-io]`. Do not edit estate trees.

Published requirements, recorded before the re-gate:

- receipt-ledger 0.2.0: `weight-journal = "0.1.2"`, `default-features = false`
- forget-cert 0.2.1: `weight-journal = "0.1.2"`
- weight-audit-kit 0.2.0: `weight-journal = "=0.1.2"`

Cargo 0.x rules mean `"0.1.2"` does not select `0.2.0`, and `"=0.1.2"` does not either. If the patch cannot resolve, the scratch manifest requirement may be widened to `0.2.0` for the behavioral re-gate only. That widening is disclosed. It is not a claim that caret pins absorb 0.2.0.

Each consumer gate is `cargo test --locked` on stable. A consumer failure caused by this crate is a kill of readiness.

## Negatives that stay

- `tensor_id_from_name` remains a 64-bit truncation. The side table refuses a colliding second name; it does not widen the on-wire id.
- `Journal<N>` remains fixed capacity.
- Worst-case merge remains quadratic when many records share one tensor.
- Tamper evidence remains integrity, not authenticity.
- No signatures, no live-engine attach, no GGUF parse.

## Readiness

READY for root review only if K1–K8 pass, gates pass, consumer re-gates pass, and nothing is published. Otherwise NOT-READY, with the miss printed beside its denominator.
