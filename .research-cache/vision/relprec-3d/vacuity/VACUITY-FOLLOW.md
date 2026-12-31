# VACUITY-FOLLOW — GAP close-or-restate

One-lens follow-through, 2026-12-30. Reads `VACUITY-ANNEX.md` and `DOC-SWEEP.md`, then re-reads the cited local RESULTS / SPIKE / README / JSON files. No crate was re-run. No README was edited. Labels: [measured] local or fetched file text; [unverified] not exposed.

This note does not compute a fleet band-vacuity percentage. The annex fleet rule still applies: a percentage uses only issued ACCEPTs whose files expose a band-vacuity census. No later file in this pass added such a census.

`DOC-SWEEP.md` has no GAP-labeled rows. Its flagged README claims are public two-number defects. They are restated only where a later published README changed the quoted cell.

## Status rule

- **Closed.** A later file now exposes the missing count, with path and line.
- **Still open.** The files still do not expose the count needed to compute the fraction.
- **Restated.** A later file reprints a related count, and the vacuity GAP still stands.

## Census of annex GAP rows

| id | annex GAP | status | later file exposes the missing count? |
|---|---|---|---|
| G1 | pose-band-cert vacuous ACCEPT; `adversarial.json` has no per-ACCEPT hull vs epsilon | still open | no |
| G2 | motion-replay-cert quantize width-vs-band count | still open | no |
| G3 | motion-replay-cert agreement ACCEPT census | still open | no |
| G4 | fidelity-cert width vs format step; refused-valid | still open | no |
| G5 | interval-core vacuous fraction; refused-valid | still open | no |
| G6 | weight-journal clean-journal ACCEPT census and refused-valid | still open | no |
| G7 | deadband-link RESULTS vacuity table; refused-valid | still open | no |
| G8 | cert-telemetry consumer trial of a decorative cert | still open | no |
| G9 | inverse-pull `RESULTS.md` landed; enclosure-vs-band | still open; filename restated | `RESULTS-P02.md` reprints decided/refused/overflow; enclosure-vs-band still absent |
| G10 | udg-verifier ACCEPT census of valid graphs; refused-valid printed count | still open | no |
| G11 | anytime-valid numeric FAR | still open | no |
| G12 | anytime-valid-quantized alarm vacuity | still open | no |

Closed GAP count: **0**. Still-open GAP count: **12**.

## Known-gap checks

### inverse-pull `RESULTS.md`

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/inverse-pull/RESULTS.md` is still absent [measured: `ls` returned no such file].

A later asked-vs-measured file is present:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/inverse-pull/RESULTS-P02.md:78-80` prints 139,361 decided, 139,361 exact, 0 mismatch, 780 typed boundary refusals, 263,752 typed overflow stops [measured].
- `README.md:37-39` reprints the same regime totals [measured].
- `REGIME-TABLE.md:804` now holds `Totals: exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752` [measured]. The annex cited this totals line as `:802`; the current file places it at `:804`.

Those counts were already the annex regime totals. They are decided / refused / overflow counts for a tile query. `RESULTS-P02.md` declares a typed refusal band near the window boundary (`RESULTS-P02.md:23`) and does not tabulate enclosure width against that band. Enclosure-vs-band remains undefined. **G9 still open.**

### deadband-link RESULTS

Local tree `/home/proart/repofix2/sync/repos/deadband-link/` contains `README.md`, `CHANGELOG.md`, `CONTRACT.md`, `OB04-REPRO.md`, `Cargo.toml`, `experiments/`, `src/`, and `tests/`. `RESULTS.md` is absent [measured].

Local `Cargo.toml:3` is still `version = "0.1.0"` [measured]. Local `README.md:100-112` still prints the host sim: 4,506 samples generated; 3,009 suppressed (67%); 1,497 delivered; 6/6 alarms; 0/26 windows exhausted [measured]. That table is a suppression / delivery census. It does not count vacuous gates (suppress every sample, or send every sample with no exclusion) and it does not print a refused-valid fraction.

GitHub `SuperInstance/deadband-link` via `gh api`:

- repo is public; default branch `main`; `pushed_at` 2026-12-30T15:13:29Z [measured].
- `gh api repos/SuperInstance/deadband-link/contents/RESULTS.md` returned HTTP 404 [measured].
- recursive tree listing has no `RESULTS` path [measured].
- GitHub `Cargo.toml` version is `0.1.3` [measured].
- GitHub `README.md:100-112` matches the local sim table, including `3,009 (67%)` [measured].

Published crates.io max version is now **0.1.4** [measured: crates.io API]. The 0.1.4 tarball contains `README.md`, `CHANGELOG.md`, `CONTRACT.md`, `OB04-REPRO.md`, `experiments/sim.py`, sources, and tests. It contains no `RESULTS.md` [measured]. The 0.1.4 README sim row now reads `3,009 of 4,506 samples (67%)` (tarball `README.md:106`) [measured]. That supplies the missing denominator named in `DOC-SWEEP.md`. It is still not a vacuity table.

**G7 still open.**

### fidelity-cert RESULTS vacuity table

Local `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md` is the only local `RESULTS.md` found for this crate [measured]. Header still says `fidelity-cert 0.1.0` (`RESULTS.md:1`). Local `Cargo.toml:16` is `version = "0.1.0"`. crates.io max is 0.1.1 [measured].

The published 0.1.1 tarball `RESULTS.md` matches the local file on the cited cells:

- 100,000 blocks, 3,200,000 elements, 0 enclosure violations (`RESULTS.md:29`) [measured].
- bound/true median 1.000002115; max 1.750000000 (`RESULTS.md:55,58`) [measured].
- block max_bound/scale max 1.004464525; `blocks whose certified error exceeded the format step | 0 of 100,000` (`RESULTS.md:67-68`) [measured].

No vacuity table is present. Per-element width `high-low` is unpublished. The 0/100,000 line remains a step-exceedance count, and the measured max block ratio is already 1.004464525. Refused-valid is uncounted. **G4 still open.**

### interval-core RESULTS vacuity table

Two local copies were read:

- `/home/proart/repofix2/sync/repos/interval-core/RESULTS.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/breakthroughs/rnd/interval-core/RESULTS.md`

Both still report containment only: 2,634 conformance ops, 0 violations, 370 typed-error expectations matched (`RESULTS.md:19-21,43`); property suite 5,000 rounds / 99,277 ops, 0 violations (`RESULTS.md:45`); `entire()` = `[MIN, MAX]` (`RESULTS.md:32`) [measured].

Published crates.io max is 0.1.2 [measured]. The 0.1.2 tarball `RESULTS.md` carries the same containment cells (`:19-21,43,45`) and the same `entire()` definition (`:32`). No issued-enclosure width census, no count of enclosures equal to `entire()`, and no declared acceptance band appear. The 370 matched errors remain expected failures. Local sync `Cargo.toml:16` is `version = "0.1.1"`. **G5 still open.**

### pose-band-cert `adversarial.json` per-ACCEPT hull vs epsilon

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/pose-band-cert/results/adversarial.json:1` still stores only aggregate counts: cases 100000, samples_checked 1398340, violators 46261, in_band 53739, accepted 38151, refused 61849, accepted_violators 0, conservative_refusals 15588, margin_cases 17006, margin_not_accepted 0 [measured]. There is no per-ACCEPT hull, no per-ACCEPT epsilon, and no vacuous-ACCEPT tally.

The same aggregate object is in `tests/golden/campaign.json:1` [measured].

Nearby files do not close the campaign GAP:

- `RESULTS-L2.md:70-80` still reports 15,588 conservative refusals and hull width 0, 1, or 2; A3 accepted 17,006/17,006 [measured].
- `results/corpus_cert.json:1` records 2 corpus ACCEPT rows, both at band `1/1`, with `offender: null`. Those ACCEPT rows carry no hull and no epsilon comparison [measured].
- `tests/golden/report_accept.json:1` is one golden ACCEPT with `worst.low = 0`, `worst.high = 0`. It is not a campaign census [measured].
- GitHub `SuperInstance/pose-band-cert` has `RESULTS-L2.md` and `tests/adversarial.rs`. `contents/results/adversarial.json` returned HTTP 404 [measured]. GitHub `RESULTS-L2.md:70-80` matches the local hull and refusal text [measured].

**G1 still open.** Vacuous ACCEPT fraction remains uncounted. Refused-valid remains 15,588/53,739.

## Remaining annex GAP rows

### G2 — motion-replay-cert quantize width-vs-band

`breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50` still prints `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0` [measured]. Lines 56-59 still say each of the 39,522 accepts had width `<= 1` and band equal to the format epsilon [measured]. No count of accepted enclosures with width equal to the 1-unit band is printed. **Still open.**

### G3 — motion-replay-cert agreement ACCEPT census

`RESULTS-L3.md:96` records that the consistent pair is accepted as `bit-identical` [measured]. `tests/golden/agreement_accept.json:1` is one ACCEPT golden with `"verdict":"ACCEPT"` and `"claim":"bit-identical"` [measured]. No agreement ACCEPT census over a declared campaign is printed. **Still open.**

### G6 — weight-journal ACCEPT census and refused-valid

`/home/proart/repofix2/sync/repos/weight-journal/RESULTS.md:23-26` still reports tamper catches: 18,413/18,413 exhaustive, missed 0; 64/64 and 17/17 exact-index probes; 1,000/1,000 randomized [measured]. No clean-journal ACCEPT census and no refused-valid count are printed. Header still says 0.1.0 (`RESULTS.md:1`). **Still open.** Tamper missed 0 stays in the mutation unit.

### G8 — cert-telemetry consumer vacuity

`breakthroughs/rnd/cert-telemetry/SPIKE-RESULTS.md:23-40` still lists 16 transport scenarios [measured]. Counting the verdict column: 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE. `results/matrix.md:6-21` is the same transport matrix [measured]. No consumer trial records whether a decorative certificate was accepted. **Still open.**

### G10 — udg-verifier valid-graph ACCEPT census and refused-valid

`breakthroughs/rnd/udg-verifier/RESULTS.md:15,61` still reports 100,000/100,000 mutations rejected and 0 false accepts [measured]. `RESULTS.md:14,62` records the G418 golden and the synthetic Moser / wheel / rhombus suite as exact [measured]. `RESULTS.md:22` still prints 13 tests passed, 0 failed [measured]. No printed refused-valid count, and no ACCEPT census of valid graphs beyond those named fixtures. Header still says v0.1.0 (`RESULTS.md:1`). **Still open.**

### G11 — anytime-valid numeric FAR

Published crates.io max is 0.1.1 [measured]. The 0.1.1 tarball `README.md:12` and GitHub `SuperInstance/anytime-valid` `README.md:12` both say: `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests` [measured]. Local copies `/home/proart/lane-g-work/anytime-valid/README.md:12` and `/home/proart/scout-b/anytime-valid/README.md:12` carry the same sentence [measured]. No numeric FAR, rejection count, or denominator beside 400 trials is printed. **Still open.**

e-process remains a separate crate. Local `/home/proart/enqueue-guard-20261228/e-process/README.md:381-384` still prints FAR 0.0303 (303/10000), 0.0365, 0.0260, and 0.0276 at α=0.05 [measured]. Those e-process cells do not close the anytime-valid GAP.

### G12 — anytime-valid-quantized alarm vacuity

crates.io has no crate named `anytime-valid-quantized` [measured: API error `does not exist`]. GitHub `SuperInstance/anytime-valid-quantized` `README.md:88` says nothing in the repository should be read as a claim that a 4-bit e-value testing pipeline has been built [measured]. The harness report `nvfp4-transport-harness.md:126-142` tabulates `E[transported]` on sampled and boundary nulls [measured]. That table is a transport-validity check. It does not count alarms, missed alarms, or vacuous alarm certificates. **Still open.**

## DOC-SWEEP restatement

`DOC-SWEEP.md` audited published READMEs and edited none. This follow-through did not re-audit all 55 crates.

One published cell named in that sweep has changed:

- deadband-link crates.io 0.1.4 `README.md:106` now writes `3,009 of 4,506 samples (67%)` [measured]. The annex and the local / GitHub 0.1.3 README still show `3,009 (67%)` (`README.md:106` locally). The 0.1.4 prose also restates packets as `359 packets against the naive 520 (−31%)` (tarball `README.md:116-117`) [measured].

That README change does not create a deadband-link RESULTS vacuity table.

## What this pass did not find

- No later file exposes pose-band per-ACCEPT hull versus epsilon.
- No later fidelity-cert or interval-core RESULTS file adds a vacuity table.
- No deadband-link RESULTS file exists locally, on GitHub HEAD, or in the 0.1.3 / 0.1.4 crates.
- inverse-pull `RESULTS.md` has still not landed. `RESULTS-P02.md` reprints the regime totals and leaves enclosure-vs-band undefined.

## Honest limits

Counts are from landed files and from `gh api` / crates.io fetches on 2026-12-30. GitHub `SuperInstance/deadband-link` tree listing includes a committed `target/` directory; that tree was used only to confirm the absence of `RESULTS.md`. This follow-through is one-lens evidence, not a final fleet verdict.
