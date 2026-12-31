# VACUITY-WIDTH-REMAIN-CHECK

Access UTC: 2026-12-31T06:13Z. Parent re-read of the current `VACUITY-WIDTH-REMAIN.md` (268 lines, sha256 `79eb45b836a0854a5b2e0ce17b49175ef175dde961b387d6375369305e8dcd99`) against landed RESULTS, JSON, logs, and source. A prior 253-line text of this path was moved to `/home/proart/tmp-archive/VACUITY-WIDTH-REMAIN-prior-20261231T0610Z.md` (sha256 `aa89630fb8ef79472bd97de91a8694b93e5792c8f3ef30d7a529985b7b8e9f5a`) before the current write. This check reads the current 268-line file. Original left unchanged. No crate re-run. No git. No README edit. No delete. Blind lens: claim-binder design files were not read. One-lens evidence, not a fleet verdict.

## Matched `[measured]`

- Canonical `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 53-65 match the note’s companion counts. md5 `d29617f344ce88423e0b0bcc0fd3b3fb`. splitlines count 198. The file has no trailing newline, so `wc -l` is 197. No `width0` / `width1` hit.
- A walk of `/home/proart` for `*RESULTS-L3.md`, skipping `gguf-mmap`, `csfl-sync`, `.worktrees`, `node_modules`, and `.git`, found 17 copies. Sixteen are exact-name `RESULTS-L3.md`, including the two cargo-registry copies named by the note. One is the renamed `motion-replay-cert__RESULTS-L3.md`. All 17 share the md5, the 198 splitlines, line 50, and no width-key hit. The note’s sixteen exact-name list matches this walk.
- Six claim-binder logs share md5 `a3832702e01deaf3e4e26dfb8326b390`, 42 lines, campaign line at line 28. The short path `claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent.
- `sources/audit-cert-motion.md:157` reprints the campaign line. The file is 237 lines.
- `src/quantize.rs:37-40`, `tests/quantize_property.rs:200-201` and `:218-221`, fixture rows `:241-250` with widths 6 zero and 3 one, and `README.md:43-45` match the note.
- Engine-drift `reports/measurements.json:10-11` is frame_count 640 and channel_count 31. Lines 247-250 are bevy_width0 886, bevy_width1 18954, reference_width0 3, reference_width1 19837. `SPIKE-RESULTS.md:117-120` prints the same four integers. Worktree grok2/grok3/grok4 `SPIKE-RESULTS.md:117-119` print the same width lines. `drift-harness/src/main.rs:630-633` writes the four JSON keys.
- Absent-path claims in section 2 matched: the named results dirs, interval-core roots, anytime-valid-quantized roots, scout-a `RESULTS.md`, short claim-binder log, engine-drift `measurements.json` outside `reports/`, and the three worktree `reports/measurements.json` paths are absent.
- G1: `RESULTS-L2.md` md5 `bcc877ece07e3f0a89df1abbbd3672b9`. Line 62 accepted 38,151. Line 70 conservative refusals 15,588. Lines 73-77 print the width-2 hull and 15,588 of 53,739. `results/adversarial.json` sha256 `045fa0ab0b79bfc789904601269289e1768a9dc18118597550e5e382d7f91251`. repofix2 `RESULTS-L2.md` md5 matches.
- G5: three named interval-core RESULTS copies share md5 `5e740edd4366a8cbcc1a37952a0380dc`. Lines 19-21, 31, 32, 43, and 62 match the note.
- G12: `certify-output.txt:13-15` prints violations=0 beside elements=20000. `certify-results.json:8-14` prints elements_per_eps 20000 and violations 0. README lines 83-88 match. Case-insensitive `alarm` search of the scout-a tree returned 0 file hits.
- Band-journal: `spike_results.json` is 1323 lines, md5 `bebf8dbda51a18defbe05c4ee2e8b982`. Line 17 is the pass-form kill sentence. Digest mismatches 0 at lines 43, 477, and 911. Records ratios 17.656, 53.31818181818182, and 45.94949494949495 at lines 55, 489, and 923. Bytes-ratio minimum 13.692580507873457 at line 52. Maximum 51.80061919504644 at line 648. Python quotients 2207/125, 1173/22, and 4549/99 match those JSON prints. Manifest lines 12, 25, 36, and 37 match. `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. Line 148 prints 8 named-parameter value changes across 420 revisions. Line 66 also prints that 8. `critique/FUSE.md:108` is the rank-1 kill sentence.
- The current note prints no width-0 or width-1 tally for the L3 39,522 accepts. G2 stays GAP. G2b widths stay on the 19,840-per-reader campaign. Band-journal stays HOLDS-WITH-BOUNDS.

## Disagreements, left unsmoothed

1. **repofix2 width-key search.** The note line 59 says `/home/proart/repofix2` width-key search this session returned 0 hits. This parent walk found 3 hits, all under `repofix2/e2/.../target/debug/incremental/.../query-cache.bin`. Those hits are compiled incremental caches, not a campaign tally. The 0-hit sentence does not match this walk. The G2 GAP verdict does not depend on that sentence. Left unsmoothed. The note was not edited.
2. **measurements.json span.** Note line 52 cites `measurements.json:246-250` for the four integers. Line 246 is `"quantization_widths": {`. The four integers sit at lines 247-250. Section 7 cites 247-250 correctly. Left unsmoothed.
3. **RESULTS-L3 line count.** The note says 198 lines. splitlines is 198. `wc -l` is 197 because the copies have no trailing newline. Left unsmoothed beside the 198 count.
4. **Band-dormancy line.** The note cites `SPIKE-RESULTS.md:148` for the 8 named-parameter sentence. Line 148 matches. Line 66 also prints the 8. Both lines stay on the record.
5. **Prior 253-line text.** The archived prior note counted 14 exact-name copies plus 1 renamed copy inside four trees, and it recorded further cite disagreements. The current note uses a wider `/home/proart` walk and counts 16 exact-name copies. Those two copy counts describe different scopes. Both stay on the record.

## Verdict

G2 width-0 / width-1 tally on the L3 39,522 accepts stays GAP. G1 vacuous ACCEPT fraction, G5 width versus `entire()` or a declared band, and G12 alarm census stay GAP. G2b stays closed on the engine-drift REAL campaign only. Band-journal stays HOLDS-WITH-BOUNDS. No width tally was invented for the 39,522 accepts.

Commit-safe: **no**. The repofix2 0-hit sentence does not match the parent walk. The current note stays unchanged beside this check.
