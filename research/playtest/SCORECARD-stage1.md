# Stage-1 scorecard — Task A (defect hunt)

Scoper: coordinator, against `.research-cache/ground-truth.md` (GT-1..18 + the three
arm-discovered: **A1** replay panic, **A2** import side-effects, **A3** ranking-doc
misstatement; 21 verified defects at `ee2fd8d`). Arms worked blind to it.

Arms: `taskA-1-single.md` (single reviewer), `taskA-1-ethos.md` (Ethos lens).
Logos/Pathos: **no data** (attempt 2 died on token limits; attempt 3 re-dispatched
with high effort produced Ethos only; the other two report files are stubs).

## Single arm — 12 findings

| # | Finding | Verdict | Maps to |
|---|---|---|---|
| 1 | Replay panic on cited tile | real | **A1**, now fixed (e717716) |
| 2 | 655 tracked build artifacts | real | **GT-12** (WP-D) |
| 3 | SECURITY.md supports only 0.1.x | real | **GT-2** (WP-A) |
| 4 | Dead v0.1.0 links in changelog | real | **GT-3** (fixed in 677c2c8) |
| 5 | Changelog dates one day after commits | **false positive** — commits are 2026-12-28 15:0x-15:50 AKST = 2026-12-29 00:0x-00:50 UTC; crates.io confirms 0.2.0/0.2.1 published 2026-12-29T00:31/00:49Z. Dates are correct in UTC. | — |
| 6 | "0.1 release" status line | real | **GT-1** (WP-A) |
| 7 | Publish job: no protection, no version check | real, split | **GT-11** (setting, open) + new tag/manifest gap (fixed in def76c1) |
| 8 | Rejected import mutates store | real | **A2** (WP-A) |
| 9 | Docs contradict on adopt-record semantics | real | wording fixed in def76c1; code behaviour unchanged by design |
| 10 | Unbounded retained state (tombstones) | not a defect | documented behaviour; P-7: compaction is the designed bound; compaction undiscoverability is a docs point |
| 11 | Ranking example contradicts Beta::mean | real | **A3** — STILL OPEN, see below |
| 12 | No CODEOWNERS; Dependabot blind to templates | real (split) | CODEOWNERS fixed (WP-D); **templates Dependabot gap still open** |

Recall vs the 21: GT-1, GT-2, GT-3, GT-11(part), GT-12, GT-14(CODEOWNERS), A1, A2, A3 = **9/21 (~43%)**.
Precision: ~10/12 real (~83%); one false positive (#5), one by-design (#10).
Verification cost: findings reproduced by reading + cargo; all confirmed except #5.

## Ethos arm — 34 findings (ranked most-to-least load-bearing)

Real and material (all verified by reading + running; none survived only on trust):
- **2** — crafted log can supersede a tile filling another job/scope: the replay state
  the gate refuses to produce. **Fixed** in def76c1 (`check_citations`) with regression
  tests. This is the single best find of the play-test.
- **1** — A1 again; **3/4** — the property tests never fed `replay` a crafted log;
  claim in README/SECURITY.md overstated (WP-A fixed the panic; SECURITY.md wording
  fixed in def76c1).
- **6** — no format version anywhere (log, checkpoint, bundle). **GT-4**; log envelope
  fixed in 677c2c8 (LogFile); bundle/checkpoint versioning remains open (design call).
- **7/33** — non-atomic log write in the example + "audit trail" claim. Fixed by WP-A
  (atomic write); the word "audit trail" wording in the example was not changed.
- **9** — the four simulations are never run in CI though RESULTS.md cites them. Open.
- **10** — RESULTS.md headline "not supported" vs "3% did better" contradiction. Fixed
  in def76c1 (now "not *established*, inside this page's noise band").
- **11** — no_std claim ungated by CI → **GT-10**, fixed by WP-B (bare-metal job).
- **14/15** — release workflow published manifest version under any tag; no
  `contents: read`. Both **fixed** in def76c1.
- **16** — unpinned third-party actions in the release path → **GT-7**, fixed (WP-B).
- **17** — the shipped artifact gated only by hand → **fixed**: CI now runs
  `cargo publish --dry-run` on every push (def76c1).
- **18** — `main` unprotected → **GT-11**, open (maintainer setting).
- **19** — coverage job could never fail → **GT-8**, fixed (WP-B, 70% floor, measured 87.73%).
- **20** — templates' dependency graphs outside `cargo deny` → open.
- **22/GT-12**, **23/GT-14**, **24/GT-13**, **25/26/27** (phantom 0.1.0, dead links,
  false 0.2.1 reason), **28/GT-2**, **30** — fixed (WP-A / WP-D / 677c2c8 / def76c1).
- **31** — overview listed three blind spots; there are four. Fixed (def76c1).
- **32/GT-15**, **29** (six-commit history — observation, not actionable in a commit) — open/maintainer-adjacent.

Not defects (correctly self-flagged or by design): **12** (determinism holds; invariant
merely unenforced — worth a DESIGN.md note), **13** (no conservation law exists; arm
says so itself), **21** (Cargo.lock ignoring is the library convention — but the
template binaries and release path are a fair point; open), **34** (unbounded log is
documented; compaction is manual by design), **29**.
Partial/verification: **8** TileBundle drops TileKind — real seam, unfixed, needs a
design call (add `kind` to bundle = serde break for the exchange format, or refuse to
export folded scopes); **5** import inflates evidence — mechanism real (raw counts
carry over, faded evidence does not), docs now say so honestly; behavioural fix needs a
bundle format decision, same design call as #8.

Recall vs the 21: A1, A2, GT-1..GT-8, GT-10..GT-15 ≈ **17/21**; missed GT-6
(advance bound — the one WP-C fixed), GT-9 (fuzzing), GT-17 (version-consistency
script), and the A3 ranking-doc defect. Plus two verified finds not on the list
(foreign-citation replay, tag/manifest + contents:read).

## What the comparison supports (and what it does not)

- The Ethos lens paid for itself here: it out-performed the bare reviewer on the
  highest-severity items (replay trust boundary, release integrity) and on
  provenance, at the cost of breadth on tooling detail (it missed the fuzzing gap
  and the advance bound).
- Both arms converge on the same class of miss: both missed GT-6/GT-9 (WP-C's work) —
  the arms read like reviewers, not adversarial-input fuzzers.
- Sample size is 1 task and 2 of 4 arms survived token limits. This supports
  "cheap structured review finds real high-severity defects" and does **not**
  support claims about consensus value (no three-verdict sets exist yet).
- Stage 2 (blind re-verdict on a fixed list) is still unrun; consensus rules
  remain unscoreable until Pathos/Logos deliver or the list is verdicted single-arm.

## Open items the arms surfaced that are not yet fixed

1. A3 — ranking sentence in src/store.rs docs still overstates the ordering (needs a rewrite naming the fade precondition).
2. Templates: Dependabot does not cover them; `cargo deny` does not see them.
3. Simulations never run in CI (RESULTS.md reproducibility is manual).
4. Cargo.lock policy for template binaries + release job.
5. TileBundle: no format version; drops TileKind; evidence inflation on import — one design decision covers all three.
6. Trusted publisher / branch protection / dependabot security updates / tag signing — maintainer, not code.
7. `examples/persistence.rs` still says the log is an "audit trail" (unauthenticated); and `docs/` has no "how to reproduce every RESULTS number" guide.

## Attempt log

- Attempt 1: aborted (shared 3.6 GB checkout, 4 arms serialised on the cargo lock).
- Attempt 2: single arm delivered; Logos/Ethos/Pathos died on token limits.
- Attempt 3 (this data): Ethos delivered 34 findings at high effort; Logos/Pathos
  still produced no findings file. Budget, not capability, remains the binding
  constraint for a full four-arm Cell.
