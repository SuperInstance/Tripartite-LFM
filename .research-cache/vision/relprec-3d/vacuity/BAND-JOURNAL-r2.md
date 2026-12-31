# BAND-JOURNAL-r2 — spike follow-through under the two-number law

One-lens evidence, 2026-12-30. Access date 2026-12-30. `vacuity/BAND-JOURNAL.md` already existed, so this note is the r2 follow-through. Counts come from landed spike files. This note did not re-run the spike. Labels: [measured-spike] landed `spike_results.json` or `SPIKE-RESULTS.md`; [measured] other landed files named below; [inferred] arithmetic or interpretation from those files.

## 1. Verdict

**HOLDS-WITH-BOUNDS.** Kill gates PASS on three real corpora. The band ladder is nearly dormant: 8 named-parameter value changes across 420 revisions. A clean HOLD would overclaim. [measured-spike `SPIKE-RESULTS.md:9-14,66-67,140-144`]

FUSE rank-1 kill, verbatim: "On a public CadQuery/build123d revision history, the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges." [measured `critique/FUSE.md:108`] SYNTHESIS restates the same kill as out-of-band records ≥2× and digest-identical replay. [measured `SYNTHESIS-RELPREC.md:47-49`] JSON kill text is "stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)". [measured-spike `results/spike_results.json:17`]

## 2. Kill-gate numbers, with citations

Corpus: three public first-parent histories whose sources mention CadQuery or build123d. `CadQuery/cadquery` and `build123d/build123d` were rejected as primary corpus. [measured-spike `SPIKE-RESULTS.md:47-55`; `corpus/manifest.json:7-40,43`] S2 first-parent revisions: cq_warehouse 65, bd_warehouse 210, gridfinity_build123d 145. Sum 420. [measured-spike `spike_results.json:25,459,893`]

Ladder: {1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}. [measured-spike `SPIKE-RESULTS.md:26-27`; `spike_results.json:3-11`]

S2 M-lossless bytes versus naive snapshots, rung 1/64 → rung 1 [measured-spike]:

| corpus | naive B | lossless B | bytes ratio | source |
|---|---:|---|---|---|
| cq_warehouse | 96,519 | 7,049 → 6,560 | 13.69× → 14.71× | `SPIKE-RESULTS.md:82`; `json:32,51-52,213-214` |
| bd_warehouse | 83,658 | 1,706 → 1,615 | 49.04× → 51.80× | `SPIKE-RESULTS.md:83`; `json:466,485-486,647-648` |
| gridfinity_build123d | 399,679 | 9,015 → 8,658 | 44.33× → 46.16× | `SPIKE-RESULTS.md:84`; `json:900,919-920,1081-1082` |

S1 bytes ratios: cq 13.75× → 14.78×; bd identical to S2; gridfinity 50.60× → 52.52×. [measured-spike `SPIKE-RESULTS.md:86-87`; `json:267,1135,1297`] Across both scopes and every rung, bytes ratios sit in 13.69×–52.52×. [inferred from JSON min/max]

Value-record ratios, constant across rungs [measured-spike]: cq S2 2207/125 = 17.656 (`json:54-55`); bd 1173/22 = 53.318 (`json:488-489`); gridfinity S2 4549/99 = 45.949 (`json:922-923`); gridfinity S1 7158/132 = 54.227 (`json:1137-1138`). SPIKE-RESULTS rounds these to 17.66×, 53.32×, 45.95×, 54.23×. [measured-spike `SPIKE-RESULTS.md:89-90`]

M-exact bytes versus naive [measured-spike]: cq S2 6.87× (`json:45`); bd 28.64× (`json:479`); gridfinity S2 27.50× (`json:913`); gridfinity S1 31.28× (`json:1128`). SPIKE-RESULTS quotes 6.87×–31.28×. [measured-spike `SPIKE-RESULTS.md:108`]

Replay [measured-spike]: M-exact digest mismatches 0 of 65, 0 of 210, 0 of 145 on S2 and on S1 (`json:43,258,477,692,911,1126`; `SPIKE-RESULTS.md:104-105`). S2 checked 420; S1 checked 420. M-lossless interval violations 0 at every rung, both scopes (`SPIKE-RESULTS.md:101`). `decorative_vacuous` is false at every landed rung; minimum `event_records` is 3 on bd_warehouse (`json:491`).

Death condition 1 (<2× drop) does not fire: every landed bytes ratio is ≥13.69× and every value-record ratio is ≥17.656. Death condition 2 (digest divergence) does not fire: 0 mismatches on 420 S2 revisions and 0 on 420 S1 revisions. [inferred from the counts above]

## 3. The bound

**Band dormancy.** Across all 420 revisions and both scopes there are 8 named-parameter value changes: cq_warehouse 0, bd_warehouse 0, gridfinity 7 under S1 / 1 under S2. [measured-spike `SPIKE-RESULTS.md:66-67,148-151`] The S2 add/del/set split is 89/36/**0**, 19/3/**0**, 70/28/**1**. [measured-spike `SPIKE-RESULTS.md:51-55`] `spike_results.json` stores `range_records` and `event_records` and does not store a set-count field. [measured-spike JSON]

JSON-visible ladder motion [measured-spike]:

- cq S2 `range_records` = 0 and `event_records` = 36 at every rung (`json:57-58,219-220`).
- bd S2 `range_records` = 0 and `event_records` = 3 at every rung (`json:491-492`).
- gridfinity S2 `range_records` = 1 and `event_records` = 28 at every rung (`json:926,1088`).
- gridfinity S1 `event_records` 38 → 33 and `range_records` 1 → 6 from rung 1/64 to rung 1 (`json:1140-1141,1302-1303`).

Band gating absorbed at most 5 events corpus-wide (gridfinity S1, 38 − 33). [measured-spike `SPIKE-RESULTS.md:154-156`; inferred from JSON] Zero-change S2 revisions: 47/65, 198/210, 130/145. [measured-spike `json:27,461,895`] Sum 375/420. [inferred] The measured win is journal-versus-snapshot sparsity: unchanged revisions and unchanged dimensions are never re-stored. [measured-spike `SPIKE-RESULTS.md:152-156`]

Vacuity reading: no rung is formally decorative (`event_records` > 0). On cq_warehouse and bd_warehouse the declared ladder is unexercised. Report those rungs as unproven band compression. [measured-spike `SPIKE-RESULTS.md:170-174`] VACUITY-ANNEX treats an ACCEPT that excludes nothing at its declared band as vacuous. [measured `VACUITY-ANNEX.md:8-13`] An unexercised band ladder is the journal analogue: the rung issues a compression claim while the band absorbed no in-band value drift.

Wire-annex event cuts on named CAD parameters [measured-spike]: cq S2 125/36 = 3.47× (`json:66-69`); bd 22/3 = 7.33× (`json:500-503`); gridfinity S2 99/28 = 3.54× (`json:934-937`); gridfinity S1 3.47× → 4.00× (`json:1152,1314`; `SPIKE-RESULTS.md:126`). Mocap anchors 8.03× / 15.02× remain motion-only. [measured-spike `SPIKE-RESULTS.md:128-130`] FUSE §2.1 still holds for unmeasured units: do not bank 6–20× rebuild or 8.03×/15.02× mocap cuts as a CAD result. [measured `FUSE.md:52`]

## 4. Two-number law

SYNTHESIS §2: every published band-certificate count must ship the exclusion fraction beside it, per rung. Both numbers or neither. [measured `SYNTHESIS-RELPREC.md:24-31`] DOC-SWEEP flags a public claim that states an accept, coverage, exclusion, or ratio number and leaves out its denominator, its band/rung, or its coverage bound. [measured `DOC-SWEEP.md:12-15`] Clipspan anchors of that law: band-0 exclusion 34/34 under the +10° probe, and 125/182 vacuous cells on the wide rungs. [measured `SYNTHESIS-RELPREC.md:26-28`; `VACUITY-ANNEX.md:29,62-63`]

Applied here: a band-journal compression ratio ships with the value-change denominator. [inferred from SYNTHESIS §2 and the user follow-through rule]

Lawful restatement of the kill-gate ratios [measured-spike counts; pairing inferred]:

- cq S2 bytes 13.69×–14.71× beside 0 named-parameter value changes, 47/65 zero-change revisions, `range_records` 0/7 rungs.
- bd S2 bytes 49.04×–51.80× beside 0 named-parameter value changes, 198/210 zero-change revisions, `range_records` 0/7 rungs.
- gridfinity S2 bytes 44.33×–46.16× beside 1 named-parameter value change, 130/145 zero-change revisions, `range_records` 1 at every rung.
- Corpus-wide: bytes 13.69×–52.52× and value-records 17.66×–54.23× beside **8 named-parameter value changes / 420 revisions**.

A sentence that quotes 13.7×–52.5× without 8/420 is the same defect class DOC-SWEEP marks `missing-denominator`. [inferred `DOC-SWEEP.md:21`] SYNTHESIS §4 already pairs the pass with the 8-in-420 bound. [measured `SYNTHESIS-RELPREC.md:49-57`] SYNTHESIS §5 still prints CAD journaling as `refusal until measured` for the certified-design flagship row. [measured `SYNTHESIS-RELPREC.md:90-91`] Named-parameter storage ratios now exist. Geometry-level CAD journaling and rebuild time remain unmeasured.

SPIKE-RESULTS states 68–80% of numeric diff lines are unnamed inline literals. [measured-spike `SPIKE-RESULTS.md:160-163`] That coverage count is absent from `spike_results.json`. Treat the 68–80% figure as a markdown-only spike claim until a landed JSON field exists. [inferred]

## 5. What a next measurement would need

1. A corpus whose named parameters iterate in place around declared functionals: agent-CAD edit loops or weight-edit-trail journals. Public part-collection histories grow and migrate. [measured-spike `SPIKE-RESULTS.md:167-169,197-199`]
2. A value-change denominator large enough that `range_records` and `event_records` move across the declared ladder, reported per rung beside every compression ratio.
3. An exercised-band census: in-band absorbed changes / named-parameter value changes, per corpus and per rung. Unexercised rungs stamped unproven.
4. Expression-level dimension keys, so inline call-argument literals enter the journal. The 68–80% coverage claim needs a JSON count.
5. User-declared functional bands. The spike auto-sets half-width = rung × |anchor|. [measured-spike `SPIKE-RESULTS.md:28-31`]
6. Geometry-level replay: solid rebuild digest, not only named-assignment SHA-256. Wall-clock rebuild to convert QWEN's 6–20× from [design] (`FUSE.md:52`; `SPIKE-RESULTS.md:158-159`).
7. Tamper campaign at the weight-journal 18,413 precedent. [measured-spike `SPIKE-RESULTS.md:218-220`; `VACUITY-ANNEX.md:93`]
8. Library histories `CadQuery/cadquery` and `build123d/build123d`, held out of this spike. [measured `manifest.json:43`]

Kill tests stay frozen. A next run reports both numbers: compression versus naive, and named-parameter value changes over revisions, per rung.

## 6. Eight findings

1. **Kill gates PASS on three real corpora.** S2 M-lossless bytes fell 13.69×–14.71×, 49.04×–51.80×, and 44.33×–46.16×; value-record ratios 17.656, 53.318, and 45.949; M-exact digest mismatches 0/420 S2 and 0/420 S1; interval violations 0. [measured-spike `SPIKE-RESULTS.md:80-90,101-105`; `json:52,55,214,486,489,648,920,923,1082`]
2. **The bound is band dormancy: 8 named-parameter value changes across 420 revisions** (cq 0, bd 0, gridfinity S1 7 / S2 1). [measured-spike `SPIKE-RESULTS.md:66-67,148-151`]
3. **The measured win is journal-versus-snapshot sparsity.** S2 zero-change revisions are 47/65, 198/210, and 130/145 (375/420). cq and bd store `range_records` = 0 at every rung. [measured-spike `json:27,57-58,461,491-492,895`; inferred sum]
4. **Two-number law:** quote 13.69×–52.52× bytes and 17.66×–54.23× value-records only beside 8/420 value changes, the per-corpus zero-change fractions, and the per-rung `range_records`. [measured `SYNTHESIS-RELPREC.md:24-31`; `DOC-SWEEP.md:12-15`]
5. **cq and bd ladders are unexercised.** `decorative_vacuous` is false because structural events remain (`event_records` 36 and 3). Unexercised rungs stay unproven band compression. [measured-spike `json:58,492`; `SPIKE-RESULTS.md:170-174`]
6. **Wire-annex event cuts on named CAD parameters land at 3.47×–7.33×**, below the 8.03×/15.02× mocap anchors, and on cq/bd the remaining events are structural. [measured-spike `SPIKE-RESULTS.md:121-136`; `json:69,503,937`]
7. **M-exact replay is digest-identical on 420/420 S2 revisions** at 6.87×–31.28× bytes versus naive. Digest-identical replay is the M-exact check; M-lossless replay is interval containment. [measured-spike `SPIKE-RESULTS.md:107-111`; `json:43,45,477,479,911,913`]
8. **A next measurement needs an exercised-band corpus**, per-rung absorption fractions beside every ratio, expression-level keys, user-declared bands, geometry replay, rebuild time, and a tamper campaign. [measured-spike `SPIKE-RESULTS.md:167-169,213-222`; `manifest.json:43`]

## 7. Limits

No spike re-run. The 8-change count and the 68–80% inline-literal share are printed in `SPIKE-RESULTS.md` and are not JSON fields. This note is one-lens evidence, not a final lane decision. A later blind re-run is expected.

Sources: `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`, `README.md`, `results/spike_results.json`, `corpus/manifest.json`; `critique/FUSE.md`; `SYNTHESIS-RELPREC.md`; `vacuity/VACUITY-ANNEX.md`; `vacuity/DOC-SWEEP.md`.
