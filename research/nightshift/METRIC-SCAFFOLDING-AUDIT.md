# METRIC-SCAFFOLDING-AUDIT — phenomenon rate versus enforcement-loop rate

Access date: 2026-12-30 local / 2026-12-31 UTC. Lane: grok2. One-lens evidence, not a Clay verdict.

This note generalizes one tick-0 measurement. It does not re-run a crate, start a contents walk, or rewrite `ESTATE-AUDIT.md`. Numbers below were re-read from landed files for this write. `[measured]` means that re-read. Crate RESULTS counts remain crate self-reports.

## The tick-0 lesson

The published tick-0 rate used trust steps: 845 build steps and 295 break steps, ratio 0.349× against a 2× bar. `docs/PUBLICATIONS.md:194` prints that pair. The later censoring audit on the same run splits the build side. `research/nightshift/TICK0-EXPERIMENTS-E1-E3-E5.md:108-120` records 169 build events, 64 break events, and 111 reparation builds. Line 155 states the share: 111 of 169 build events, 65.7%, are reparation labour by excluded parties. `[measured]`

Those 111 events are the enforcement loop doing its repair work. Counting them as ordinary trust-building makes the published rate partly a measurement of exclusion and redemption. The falsification itself survived: the uncensored event ratio is 64/169 = 0.379×, still far below the 2× bar (`TICK0-EXPERIMENTS-E1-E3-E5.md:124-126`). The lesson used here is narrower. A rate whose numerator or denominator includes the checker’s own refusal, skip, repair, or self-replay loop is not yet a rate about the phenomenon.

## Rule used

A published certificate metric measures the **phenomenon** when the numerator and the denominator are events of the claimed object, and the refused, skipped, or otherwise excluded trials are printed beside that rate.

A published metric measures the **scaffolding** when the denominator is the harness’s own generated trials, the subset the checker chose to decide, or a clean self-replay, and the published sentence treats that fraction as the certificate’s reliability.

The corrected metric for each case below is the phenomenon fraction, with the scaffolding companions on the same line. Both numbers, or neither.

## Five estate cases

### 1. `interval-core` — 0 violations over 99,277 ops

Published README, landed turn-97 copy `sources/audit/src/_live-reconfirm-this-turn-97/interval-core/README.md:93-95`: property tests, 5000 rounds / 99,277 ops, 0 violations. The conformance sentence at lines 90-91 is 2634 ops, 0 containment violations, 370 typed-error expectations matched.

The RESULTS ledger splits the property denominator. `sources/audit/src/interval-core/RESULTS.md:45` records ops=99,277, containment_checked=14,277, skipped_reference=5,352, violations=0. Line 43 records the conformance row: ops=2634, violations=0, skipped_ref_overflow=21, errors_matched=370. `[measured]`

The phenomenon is containment: 0 violations on the 14,277 ops where containment was checked. The published 0/99,277 uses the harness op count. 5,352 property ops skipped the reference, and 21 conformance ops were skipped for reference overflow. The 370 matched typed errors are the suite confirming its own error paths. Enclosure width versus a declared band is not in either published rate. The enclosure remain audit already recorded that width table as absent.

Corrected metric: containment violations / containment_checked = 0/14,277, beside skipped_reference/ops = 5,352/99,277 and skipped_ref_overflow/conformance ops = 21/2634. Typed-error matches stay a separate scaffolding count, 370/2634.

### 2. `determinism-harness` — localization rate with the decode loop inside the denominator

Landed README `sources/converge-20261230/estate-unread-family-r2/cert-leftover/raw/determinism-harness/README.md:5-9` claims 0 drifts over 3 × 20,000 logs, 30,000 of 30,000 payload mutations localized, and 0 mis-localized and 0 undetected faults across 6,000 whole-log mutations. The threshold sentence says the mutation localization rate must be at least 99.9%.

RESULTS on the same tree, lines 26-30, records 60,000 logs, 3 replays, 0 drifts. Line 43 records the whole-log total: localized 2,779/6,000 = 0.463167, rejected at decode 3,192, refused by the machine 29, mis-localized 0, undetected 0. `[measured]` The three classes add to 6,000: 2,779 + 3,192 + 29 = 6,000.

The phenomenon of an undetected fault is 0/6,000. The localization fraction 2,779/6,000 puts the decode refusal and the machine refusal in the denominator, so the rate falls to 46.3% even though every mutation that reached replay was localized: 2,779/2,779. The clean-replay count, 0 drifts over 60,000 logs × 3, is the harness agreeing with itself on uncorrupted logs. It is a scaffolding self-check.

Corrected metric: undetected/whole-log mutations = 0/6,000, and localized/mutations that reached replay = 2,779/2,779, beside decode-rejected/mutations = 3,192/6,000 and machine-refused/mutations = 29/6,000. Clean-replay drifts stay labeled as self-agreement, 0/(60,000×3).

### 3. `inverse-pull` — mismatch 0 over the decided subset

`breakthroughs/rnd/inverse-pull/REGIME-TABLE.md:804` prints `Totals: exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752`. `[measured]` Grok2 re-read this line in `ESTATE-AUDIT-FINAL-CHECK.md`.

Mismatch/decided = 0/139,361. That denominator is the subset the engine decided. The same totals line records 780 refusals and 263,752 overflows. All trials on that line: 139,361 + 780 + 263,752 = 403,893. Exact/all = 139,361/403,893 ≈ 0.345. Overflow/all ≈ 0.653. Refused/all ≈ 0.00193. The decided success rate describes the checker’s decision loop. It does not describe the fraction of trials the checker finished exactly.

Corrected metric: exact / (exact + mismatch + refused + overflow) = 139,361/403,893, beside refused/all = 780/403,893 and overflow/all = 263,752/403,893. Mismatch/decided = 0/139,361 stays, and only beside those exclusion counts.

### 4. `udg-verifier` — 100,000/100,000 rejection, 0 false accepts

`docs/PUBLICATIONS.md:35` publishes 100,000/100,000 mutation rejection with exact difference certificates. Landed RESULTS `sources/converge-20261230/estate-unread-family-r2/cert-leftover/raw/udg-verifier/RESULTS.md:15` records 100,000/100,000 rejected, 0 coincident, 0 undecided, 0 false accepts. Line 61 repeats that row and names the mutation class: seeded single-coefficient mutations, round-robin over Moser, wheel, and rhombus. `[measured]`

The campaign denominator is mutations constructed so that a correct verifier rejects them. 100,000/100,000 measures that rejection loop. “0 false accepts” has no valid-case denominator on that row. The valid-accept evidence is a different count: RESULTS line 14, the G418 golden, 2,072 unit pairs from 87,153 pairs, and the synthetic faithfulness row at line 62, Moser 11/11, wheel 12/12, rhombus 5/5.

Corrected metric: false accepts / valid cases, with the valid set named (golden accepts plus synthetic accepts), printed beside mutation rejections / mutations of the named class = 100,000/100,000. The rejection count is not a reliability rate by itself.

### 5. `weight-journal` — 18,413/18,413, with localization claimed on a different numerator

`docs/PUBLICATIONS.md:69` publishes 18,413/18,413 single-byte tamper catch with exact-index localization. Landed README `sources/converge-20261230/motion-extra/src/weight-journal/README.md:3-6` claims any single-byte tamper is detected at the exact record index, measured as 18,413 of 18,413 on a 64-record fixture and 1,000 of 1,000 randomized mutations on a 1,000-record fixture.

RESULTS `sources/converge-20261230/motion-extra/src/weight-journal/RESULTS.md:23-26` splits those claims. The exhaustive 18,413-byte row catches 18,413 and misses 0, and its exact-index cell is `—` (decode/verify rejection). Exact-index localization is 64/64 on the 32-record probe suite and 17/17 on the 16-record slab. The 1,000-record exhaustive sweep was not run; line 31-32 says the randomized suite samples that encoding instead. `[measured]`

18,413/18,413 is a catch count for one operator, single-byte XOR 0x01, on one 64-record fixture. That is a narrow phenomenon count. The publications line attaches exact-index localization to it. The landed RESULTS puts localization on 64/64 and 17/17. The unrun exhaustive sweep of the 287,045-byte encoding is the excluded class.

Corrected metric: catch/mutations per operator and fixture, 18,413/18,413 and 1,000/1,000, beside exact-index localization 64/64 and 17/17. The unrun 1,000-record exhaustive sweep stays named as excluded. Localization is not reported as 18,413/18,413.

## Contrast: a rate that does measure the phenomenon

`e-process` README `sources/audit/src/e-process/README.md:383-388` publishes type-I rejection under continuous peeking, `H0: mean = 0.5`, `α = 0.05`, 10,000 runs. The aGRAPA Uniform row is 260/10,000. The naive peeked z-test on the same design is 5,311/10,000. Lines 649-650 summarize measured type-I rates 0.026–0.037 at `α = 0.05`. `[measured]`

Here the denominator is runs of a declared null, and the companion naive rate is printed beside it. That pair measures the sequential-test phenomenon. Two limits stay. The counts are a crate self-report, not re-run here. `sources/audit/e-process-r2.md:310` records that the type-I simulation is not crossed with all three bets. The contrast still holds: the published pair names the null, the run count, and the comparator.

## Corrected metric, generalized

For a certificate count, publish:

1. Phenomenon numerator / phenomenon denominator, with the object named (containment checks, faults that reached replay, decided-and-exact trials, valid accepts, catches of a named mutation operator, rejections under a declared null).
2. Scaffolding companions on the same line: skipped, refused, overflowed, decode-rejected, machine-refused, reparation, or self-replayed trials, each over the full trial count.
3. The mutation class, fixture, or null, and the excluded class that was not run.
4. Whether the count is a crate self-report.

The tick-0 form of the same rule: ordinary build events / eligible acts, beside reparation builds / build events = 111/169.

## Limits

- No crate test was re-run. Every certificate count above is a landed self-report or a landed publications line.
- No new HTTP fetch was made for this note.
- `ESTATE-AUDIT.md` was not edited.
- Width versus a declared band for `interval-core` stays unmeasured.
- The inverse-pull RESULTS file was not required for the totals line; the regime-table totals are the count used here.
