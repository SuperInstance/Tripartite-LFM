# VACUITY-REWRITE-CHECK — parent re-read of rewritten grok4 vacuity files

Access date 2026-12-30. Parent re-read of the disk files that grew after the shorter committed checks, against landed RESULTS, JSON, annex, and manifest files. Originals `VACUITY-BAND-REMAIN.md`, `VACUITY-GAP-RECHECK.md`, `BAND-JOURNAL-STATUS.md`, `VACUITY-G2-L3-WIDTH-r2.md`, and the 63-line `VACUITY-G2-L3-WIDTH-r2-CHECK.md` were left unchanged. Worktree files under `/home/proart/grok-desk/wt/grok4/.research-cache/vision/relprec-3d/vacuity/` were read only for committed line counts. No crate was re-run. No README was edited. No git. No delete. Claim-binder `DESIGN.md` was not opened. This check prints no width-0 / width-1 number for the L3 39,522 accepts. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished.

Two-number law: every band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither.

## Files compared

| file | disk lines | disk md5 | worktree lines | notes |
|---|---:|---|---:|---|
| `VACUITY-BAND-REMAIN-CHECK.md` | 144 | `3ca9c4f24e09ee6461c00981f1d47c9a` | 76 | rewritten disk check |
| `VACUITY-GAP-RECHECK-CHECK.md` | 165 | `037693ac7f171c188d3de731753aa438` | 70 | rewritten disk check |
| `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md` | 73 | `a8d97965a62724bfddc767310e455d51` | absent | new; not on the grok4 worktree |
| `VACUITY-BAND-REMAIN.md` | 256 | `8851abe37882cf1aed07d521bbcd14cb` | 256 | original; disk equals worktree |
| `VACUITY-GAP-RECHECK.md` | 289 | `fbeaa68452151ddd9e248c2c2ea79721` | 289 | original; disk equals worktree |
| `BAND-JOURNAL-STATUS.md` | 161 | `3c80d093c631d2a5169d823606b913f1` | 161 | original; disk equals worktree |
| `VACUITY-G2-L3-WIDTH-r2.md` | 158 | `94697a275072d8cf7a095293c7c7e4fe` | 158 | original; disk equals worktree |
| `VACUITY-G2-L3-WIDTH-r2-CHECK.md` | 63 | `010bf9319d331c52cef9e36ef0b8c4f0` | 63 | disk equals worktree; 63-line text |

[measured]

## Spot-checks against landed files

- pose-band `RESULTS-L2.md:62` is `| accepted | 38,151 |`. Line 63 is `| refused \`REFUSE-DELTA\` | 61,849 |`. Line 70 is `| conservative refusals (in-band, refused) | 15,588 |`. Lines 10-11: 100,000 cases, 46,261 violators, 0 accepted. Line 61: in-band 53,739. 38,151 + 15,588 = 53,739. [measured] [inferred]
- `results/adversarial.json:1` stores aggregates only: `accepted` 38151, `in_band` 53739, `conservative_refusals` 15588, `clean` true. Five named copies share SHA-256 prefix `045fa0ab0b79bfc7` and 475 bytes. [measured]
- `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 56-59: 39,522 accepted, width `<= 1`. Partition 39,522 + 49,392 + 11,072 + 14 = 100,000. Refused-valid companion 0/39,522. Seventeen `RESULTS-L3.md` copies under the named roots share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, print that same line 50, and print no width-0 / width-1 tally. [measured] counts; [inferred] partition and 0/39,522
- Annex clipspan census sentence is `VACUITY-ANNEX.md:142`: clipspan **125/182 = 68.7% vacuous**, so **57/182 = 31.3% exclude** the +10° probe. Line 143 is blank. Line 144 is the band-0 sharp subset **0/34 vacuous**, exclusion **34/34**. `VACUITY-STATUS.md:48` still cites that sentence at `VACUITY-ANNEX.md:143`. [measured]
- Clipspan `summary.json` `widths`: 182 entries; `probe_excluded_fraction` 0.0 on 125 cells and 1.0 on 57 cells. Per main rung vacuous beside exclusion: band 0 **0/34** beside **34/34**; 1/64 **24/34** beside **10/34**; 1/8 **30/34** beside **4/34**; 1/2 **34/34** beside **0/34**; 2 **34/34** beside **0/34**; unit-sweep **3/12** beside **9/12**. `RESULTS-L5.md:28` prints zero-band exclusion on 100% of frames in all 34 main cells. Line 119 prints 125 of 182. Seven clipspan `RESULTS-L5.md` copies under tripartite-lfm reprint that sentence at line 119. [measured] vacuous; [inferred] exclusion as denominator minus vacuous
- Band-journal S2 from `spike_results.json`: cq 2207/125 = 17.656 (`json:33,54,55`), digest mismatches 0 of 65 (`json:42-43`); bd 1173/22 = 53.31818181818182 (`json:467,488,489`), 0 of 210 (`json:476-477`); gridfinity 4549/99 = 45.94949494949495 (`json:901,922,923`), 0 of 145 (`json:910-911`). Revisions 65+210+145 = 420. Digest mismatches **0 of 420**. Bytes-ratio minimum 13.692580507873457 at cq rung 1/64 (`json:52`); maximum 51.80061919504644 at bd rung 1 (`json:648`). Zero-change 47+198+130 = 375/420. [measured] [inferred]
- `manifest.json:12` is `"first_parent_revisions": 65,`. Line 14 is the created timestamp. Line 25 is 210. Line 36 is `"commits_total": 297,`. Line 37 is `"first_parent_revisions": 145,`. [measured]
- `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. Line 147 is blank. Bound 1 starts at line 148. Lines 66-67 print 8 named-parameter value changes across 420 revisions. The 8 is SPIKE-RESULTS prose. Recompute agrees with the landed JSON. [measured]
- G2 verify claims: a JSON walk for substring `in_band` hits pose-band campaign files and also non-campaign JSON, including `breakthroughs/rnd/ns-lean-bridge/audit-output/inventory.json` (`logCoordinate_in_band` and also `chartDomain_band`), `.research-cache/clay-ns/grok3/raw/commit-f9e8bc5.json` and the lean-sweep-C copy (`logCoordinate_in_band`), and clay-ns grok2 `ternary-engine-q32.commit.json` (`let in_band`). Extra JSON under consumer-check and scratch repro includes `target/.rustc_info.json` beside `target/debug/.fingerprint/*.json` and the two agreement goldens. No campaign JSON was found in those trees. [measured]
- Engine-drift `reports/measurements.json:247-250`: `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. Line 246 is `"quantization_widths": {`. `SPIKE-RESULTS.md:117-120` prints those four integers on 19,840 quantizations per reader. 19,837+3 = 19,840. 18,954+886 = 19,840. `summary.json` holds 12 verdicts: 9 ACCEPT, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. Those widths stay on G2b. [measured] [inferred]
- Fidelity-cert canonical `RESULTS.md:1,29,67-68`: header still `0.1.0`; 100,000 blocks, 3,200,000 elements, 0 enclosure violations; max block ratio 1.004464525; step-exceeded 0 of 100,000. Fourteen `RESULTS.md` copies under tripartite-lfm and repofix2 share SHA-256 `a7de5c56c2c80c0c50a65f9d50f4a0f901e0e6b6ba5e0b1e824e62265e6d1bdc` and 9,634 bytes. Second landed stdout prints zero-error elements 53847, ratio median 1.000001501, block ratio max 127.061607361, and blocks over the format step 20000. [measured]
- Interval-core `RESULTS.md:19-21,43`: 2,634 ops, 0 violations, 370 typed-error matches. Twenty-six copies share md5 `5e740edd4366a8cbcc1a37952a0380dc` and SHA-256 prefix `04dd68b4bad49552`. [measured]
- Weight-journal `RESULTS.md:23`: 18,413 caught, missed 0. Twenty-four copies share md5 `1f197b0c7b9976a92b1a40d44115346f`. A search of the sync tree excluding `target/` for `ACCEPT` returned no hits. [measured]
- Deadband-link, inverse-pull, and anytime-valid `RESULTS.md` walks of `/home/proart` returned 0 paths. Inverse-pull `REGIME-TABLE.md` is 804 lines; totals at `:804`: exact=139361, mismatch=0, decided=139361, refused=780, overflow=263752. [measured]
- Anytime-valid README line 12 prints `400 trials` and `within bound in tests`, and also prints the parenthetical `rejects at alpha=0.01` on a power-run sentence. No FAR `rejects` numerator beside denominator 400 is printed. [measured]
- G12 tree present. Case-insensitive `alarm` search returned no hits. `certify-output.txt:13-15`: `violations=0` beside `elements=20000`. `certify-results.json:8` is `elements_per_eps` 20000; line 14 is `violations` 0; line 7 is `"value": {`. [measured]
- `docs/PUBLICATIONS.md` current rows: line 30 `phi-lattice`; line 32 udg-verifier 0.1.1; line 36 `motion-replay-cert` 0.1.0; line 38 deadband-link 0.1.4; line 54 `aabb-collision`; line 55 `account-model`; line 64 `camel-codec`; line 66 weight-journal 0.1.2; line 73 `tensor-region-merge` 0.1.1; line 74 `verdict-weight` 0.1.1; line 75 fidelity-cert 0.1.1; line 76 interval-core 0.1.2. [measured]

## Rewritten `VACUITY-BAND-REMAIN-CHECK.md` (144 lines)

Headline re-reads match the landed files named above: pose-band 38,151 at `RESULTS-L2.md:62` beside refused-valid 15,588/53,739 at line 70; L3 campaign line; G2 width tally still unpublished; G1/G4/G5/G7/G11/G12 companions still unpublished; S2 ratios and digest mismatches 0 of 420; `manifest.json:12` and `:37`; annex clipspan sentence at line 142. The check prints no width-0 / width-1 number for the 39,522 L3 accepts. G2b widths stay on engine-drift. [measured]

Two-number pairs that ship on this rewritten check: G1 ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**; G4 **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000**; G5 **0** violations on 2,634 ops beside **370** expected typed-error matches; G7 delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506; G12 transport **0** violations beside **20,000** elements per eps; band-journal S2 ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420**; clipspan **125/182** vacuous beside **57/182** exclude, with per-rung exclusion companions. [measured]

Disagreements the rewritten check records, re-read this session, still match landed files: PUBLICATIONS deadband-link line 36 versus current line 38; fidelity-cert line 73 versus current line 75; interval-core line 74 versus current line 76; fidelity copy count 12 versus 14; interval-core copy count 9 versus 26; annex clipspan span `142-144` with line 143 blank; SPIKE bounds span `147-174` with line 147 blank and bound 1 at line 148. [measured]

Commit-safe beside unchanged `VACUITY-BAND-REMAIN.md`: **yes**, as one-lens evidence, with the disagreements in that rewritten check and the further rows in section Disagreements below left unsmoothed.

## Rewritten `VACUITY-GAP-RECHECK-CHECK.md` (165 lines)

Headline re-reads match: G1 pair; L3 campaign line and twelve named RESULTS-L3 copies; G2b four width integers on 19,840 per reader; G3 9 ACCEPT of 12 beside 3 refusals; G4–G12 landed cells named in the check; clipspan 125/182 beside 57/182; S2 recompute; `manifest.json:12` and `:37`; annex `:142`. The check prints no width-0 / width-1 number for the 39,522 L3 accepts. G2b and G3 stay on engine-drift. [measured]

Two-number pairs that ship: G1 **38,151** of 100,000 beside **15,588/53,739**; G2 **39,522** of 100,000 beside in-band refused **0/39,522**; G2b reference width-1 **19,837/19,840** beside width-0 **3/19,840** and Bevy width-1 **18,954/19,840** beside width-0 **886/19,840**; G3 ACCEPT **9 of 12** beside **3** refusals; G4/G5/G6/G7/G8/G9/G10/G12 pairs named in the check; clipspan **125/182** beside **57/182**; band-journal S2 ratios beside **0 of 420**. G11 still has no numeric FAR pair. [measured]

Disagreements the rewritten check records, re-read this session, still match: PUBLICATIONS shift; FOLLOW-CHECK `:17` blank and verdict at `:18`; interval-core copy count 25 versus 26; engine-drift path `reports/measurements.json`; G2b span `:246-250` versus `:247-250`; G1 `VACUITY-G1-POSE.md:81` versus pair at line 82; JSON-recheck verdict at line 115 with line 116 blank; gridfinity manifest `:36` versus `:37`; twelve RESULTS-L3 copies including pub43 `target/package`; weight-journal 24 copies versus prior 23; annex clauses `:8-13` with line 13 blank; G11 `rejects at alpha=0.01` substring; G12 JSON span `:7-14` with line 7 as `"value": {`. [measured]

Commit-safe beside unchanged `VACUITY-GAP-RECHECK.md`: **yes**, as one-lens evidence, with the disagreements in that rewritten check and the further rows below left unsmoothed.

## New `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md` (73 lines)

The verify note’s two disk-check findings match landed files. Disk check line 38, “JSON files with `in_band` or `oracle_out_of_range` were pose-band campaign files,” is false: the substring also hits the non-campaign JSON named above. Disk check line 34, “Extra JSON under consumer-check and scratch repro is cargo `target/` fingerprint files,” is incomplete: those trees also hold `target/.rustc_info.json`. No motion-replay L3 campaign JSON printed 39522. The 17 RESULTS-L3 copies reprint the campaign line and print no width tally. G2 stays GAP. The verify note prints no width-0 / width-1 number for the 39,522 accepts. [measured]

The verify note’s 26-line committed-text comparison stays as that note’s session record. The current grok4 worktree file is 63 lines and the same md5 as the disk 63-line check. Git was not used, so a 26-line blob was not re-fetched. [measured] current 63-line worktree; [unverified] the earlier 26-line text

Commit-safe beside unchanged `VACUITY-G2-L3-WIDTH-r2.md` and the 63-line r2 check: **yes**, as one-lens evidence, with the disagreements below left unsmoothed. The 63-line `VACUITY-G2-L3-WIDTH-r2-CHECK.md` stays **not** commit-safe while line 38 and line 34 stay as written.

## Gap and band-journal verdicts

No landed file published the missing companion for G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, or G12. Those rows stay GAP. G2b and G3 stay closed on engine-drift only. Engine-drift widths are not copied onto the L3 39,522 accepts. Band-journal recompute agrees with the landed JSON, so the verdict stays **HOLDS-WITH-BOUNDS**. A clean HOLD would overclaim. Closed this parent check: none. [measured]

## Disagreements, left unsmoothed

1. **Worktree versus disk check length.** Worktree `VACUITY-BAND-REMAIN-CHECK.md` is 76 lines. Disk is 144 lines. Worktree `VACUITY-GAP-RECHECK-CHECK.md` is 70 lines. Disk is 165 lines. Worktree has no `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md`. Disk has 73 lines.

2. **G2 ACCEPT companion on the remain-check.** `VACUITY-BAND-REMAIN-CHECK.md:48` prints L3 ACCEPT 39,522 and the campaign line. The refused-valid companion **0/39,522** is not beside that ACCEPT count on that line. `RESULTS-L3.md:50,60-63` still support 0/39,522. `VACUITY-GAP-RECHECK-CHECK.md:12` does ship 39,522 beside 0/39,522.

3. **Per-rung clipspan companions on the gap-recheck check.** `VACUITY-GAP-RECHECK-CHECK.md:107` prints per-rung vacuous counts 0/34, 24/34, 30/34, 34/34, 34/34 and 3 remaining. The exclusion companions 34/34, 10/34, 4/34, 0/34, 0/34, 9/12 are not on that line. Line 111 ships fleet **125/182** beside exclusion **57/182**. The remain-check line 118 does ship the per-rung exclusion companions.

4. **Annex accepted cite, carried.** `VACUITY-ANNEX.md:48` still cites `RESULTS-L2.md:63,70` for accepted 38,151. Accepted is line 62. Line 63 is refused 61,849. The rewritten checks confirm line 62. The annex line cite stays unsmoothed.

5. **Annex two-number span.** `VACUITY-STATUS.md:9` cites `VACUITY-ANNEX.md:7-18`. Line 7 is blank. The vacuous-ACCEPT rule starts at line 8. `VACUITY-GAP-RECHECK.md:9` cites `:8-18`.

6. **SPIKE bounds span on the remain original.** `VACUITY-BAND-REMAIN.md:216` cites `SPIKE-RESULTS.md:147-174`. Line 146 is HOLDS-WITH-BOUNDS. Line 147 is blank. Bound 1 starts at line 148. The rewritten remain-check records this.

7. **G2 verify extra `in_band` hits, incomplete list.** The verify note names inventory.json, two commit-f9e8bc5.json copies, and `ternary-engine-q32.commit.json`. This walk also hit `chartDomain_band` inside inventory.json, `.research-cache/clay-ns/grok2/sources/metal-lattice-20261231/live-r2/heads/ternary-engine-q32.head.json`, and `.research-cache/clay-ns/grok2/sources/converge-20261230/metal-r2/commits/ternary-engine-q32.commit.json`. Extra pose-band golden `campaign.json` copies also contain `in_band`. None of those extra hits is a motion-replay L3 campaign JSON. The false-claim finding on disk check line 38 still holds.

8. **G2 verify extra JSON, goldens.** Disk check line 34 named fingerprint files. The verify note added `target/.rustc_info.json`. Those crate trees also hold `tests/golden/agreement_accept.json` and `tests/golden/agreement_refuse_inconsistent.json`. No campaign JSON.

9. **26-line committed r2 check.** The verify note compares against a 26-line text read from the worktree at the start of that session. The current worktree file is 63 lines. Git was not used. The dropped-sentence claim stays unverified against a current 26-line artifact.

10. **measurements.json span on the 63-line check and the verify note.** Both cite `measurements.json:246-250`. Line 246 is the object key. The four width integers are lines 247-250. The landed path is `reports/measurements.json`.

11. **G2 r3 copy-count cite.** `VACUITY-GAP-RECHECK.md:279` cites `VACUITY-G2-L3-WIDTH-r3.md:51` for the eleven-copy count. Line 51 is the pub43 `RESULTS-L3.md` path. The eleven-copy sentence is line 54. The rewritten gap-recheck check records this.

12. **FOLLOW-CHECK verdict cite on the gap-recheck original.** `VACUITY-GAP-RECHECK.md:221` cites `BAND-JOURNAL-FOLLOW-CHECK.md:17`. Line 17 is blank. The verdict sentence is line 18. The rewritten gap-recheck check records this.

13. **JSON-recheck manifest cites.** `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `manifest.json:14`. Line 12 is 65. Line 26 cites gridfinity `manifest.json:36`. Line 37 is 145. Integers still match.

14. **PUBLICATIONS carried lines on the gap-recheck original.** Carried rows still name deadband-link at line 36, udg-verifier at line 30, `aabb-collision` at line 52, `account-model` at line 53, and weight-journal at line 64. Current rows are line 38, line 32, line 54, line 55, and line 66. Versions still match.

Integer companions named above still match unless a row says otherwise.

## Verdict

Rewritten files commit-safe beside the unchanged originals:

- `VACUITY-BAND-REMAIN-CHECK.md` (144 lines): **yes**
- `VACUITY-GAP-RECHECK-CHECK.md` (165 lines): **yes**
- `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md` (73 lines): **yes**

G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 stay GAP. G2b and G3 stay closed on engine-drift only. Band-journal stays HOLDS-WITH-BOUNDS. The originals named above were not edited. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
