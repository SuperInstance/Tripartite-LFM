# VACUITY-G2-L3-WIDTH-r2-CHECK

Access: 2026-12-31T05:09Z. Parent re-read of `VACUITY-G2-L3-WIDTH-r2.md` against annex, follow-through, RESULTS-L3 copies, claim-binder logs, crate source, goldens, and engine-drift width files. Original left unchanged. No crate re-run. No width-0 or width-1 number invented for the 39,522 accepts.

## Matched `[measured]`

- `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 53-65 and 72-74 match the note. Partition 39522 + 49392 + 11072 + 14 = 100000.
- `VACUITY-ANNEX.md:30` records 39,522 quantize ACCEPT, width-vs-band count GAP, and 0/39,522 in-band refused. Lines 66-69 match the note’s RESULTS cites and the GAP sentence. Line 18 says containment with 0 violations is not 0% vacuous.
- `src/quantize.rs:37-40` documents width 0 or 1 as `hi - lo`. `src/program.rs:84-88` defines epsilon as one Q unit. `tests/quantize_property.rs:200-201` rejects width `< 0` or `> 1`. The print at `:218-221` emits samples, in_band, refused, oracle_out_of_range, and violations, with no width-0 / width-1 counter. The 9-row table starts at `:241` and ends at `:250`. The smaller format test asserts `width() <= 1` at `:305`.
- README lines 43-45 match the `quantize(0.1)` example and `width() <= 1`.
- ACCEPT golden: `"band":null`, `"claim":"bit-identical"`, `"verdict":"ACCEPT"`, `"observation_half_width":1`. Refuse golden verdict `REFUSE-INCONSISTENT`.
- Short path `claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. The three existing log copies share md5 `a3832702e01deaf3e4e26dfb8326b390` and print the campaign line at line 28.
- Eight extra paths named in r2 section 2.1 as RESULTS copies, plus the primary `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`, share md5 `d29617f344ce88423e0b0bcc0fd3b3fb` and the same line 50. The renamed copy `parent-recheck-extra/src/motion-replay-cert__RESULTS-L3.md` is one of those eight. `audit-cert-motion.md:157` prints the same campaign line.
- Engine-drift `measurements.json:246-250` holds bevy width0 886, width1 18954, reference width0 3, width1 19837. `SPIKE-RESULTS.md:117-120` prints the same widths of 19,840. Those counts stay on G2b.
- `bevy-stream-run1.json` and `bevy-stream-run2.json` contain the substring `39522` and contain neither `in_band` nor `width0`.
- A parent search of the crate tree, research-cache logs, and scratch claim-binder copies found no landed width-0 / width-1 tally on the L3 39,522 accepts. G2 stays restated GAP. The note prints no vacuous-width fraction.

## Disagreements, unsmoothed

- `VACUITY-FOLLOWTHROUGH-r2.md:7` says every published band-certificate count ships with its exclusion fraction, per rung. r2 line 7 quotes that cite as “exclusion or refused-valid companion.” The companion wording is the note’s paraphrase. The landed line says exclusion fraction.
- Vacuous clauses are `VACUITY-ANNEX.md:8-12`. Line 13 is blank. r2 cites `:8-13`.
- r2 line 51 says all ten RESULTS-L3 copies share the md5. The paths named in r2 sections 2 and 2.1 account for nine: the primary crate copy plus the eight extras in section 2.1. A tenth byte-identical copy is `/home/proart/repofix2/motion-replay-cert-repo/RESULTS-L3.md`. r2 line 23 says that tree holds two agreement goldens only, and does not name `RESULTS-L3.md`. An eleventh byte-identical copy is `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md`, which r2 does not name. Neither extra copy prints a width tally. The GAP verdict is unchanged.

## Verdict

G2 remains restated GAP. The missing artifact is still a width-0 and width-1 tally on the L3 39,522 accepts. `VACUITY-G2-L3-WIDTH-r2.md` may be committed as one-lens evidence, with the three disagreements above left on this check. `VACUITY-G2-L3-WIDTH.md` was not edited.
