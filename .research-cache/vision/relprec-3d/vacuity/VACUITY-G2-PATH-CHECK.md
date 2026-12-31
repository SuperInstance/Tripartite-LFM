# VACUITY-G2-PATH-CHECK — log path beside VACUITY-G2-L3-WIDTH.md

Parent spot-check, access date 2026-12-30. `VACUITY-G2-L3-WIDTH.md` was left unchanged. No crate was re-run.

## Campaign line

Line 28 of each existing log copy is:

```
....samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

The campaign counts on that line match `RESULTS-L3.md:50`. [measured]

Copies read:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`
- `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/logs/motion-replay-cert-0.1.0.log:28`

The first two copies are byte-identical. [measured]

## Path disagreement

`VACUITY-G2-L3-WIDTH.md:54` cites `claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`.

`/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. [measured]

The same note, at lines 32-33, already names the longer paths that do contain line 28. The short path on line 54 does not resolve from the repository root. The counts on the existing line 28 still match. [measured]

## Other spot-checks that matched

- `RESULTS-L3.md:50` and `:56-65` match the note. The two local RESULTS copies are byte-identical. Partition 39,522 + 49,392 + 11,072 + 14 = 100,000. [measured]
- `src/quantize.rs:37-40` documents width 0 or 1. The two local copies are byte-identical. [measured]
- `tests/quantize_property.rs:200-201` rejects width `< 0` or `> 1`. Lines 218-221 print samples, in_band, refused, oracle_out_of_range, and violations, and print no width tally. [measured]
- The 9-row fixture at `quantize_property.rs:241-250` has 6 rows with `hi - lo = 0` and 3 rows with `hi - lo = 1`. [measured]
- `src/program.rs:84-88` declares epsilon as one Q unit. `README.md:43-45` shows `quantize(0.1)` as `(6_553, 6_554, 6_554)` and asserts `width() <= 1`. [measured]
- Agreement goldens: ACCEPT golden has `"band": null`, `"claim": "bit-identical"`, `"verdict": "ACCEPT"`, `"observation_half_width": 1`. Refuse golden verdict is `REFUSE-INCONSISTENT`. [measured]
- Engine-drift widths stay on G2b: `measurements.json:246-250` and `SPIKE-RESULTS.md:117-120` print reference `width0=3`, `width1=19837` and Bevy `width0=886`, `width1=18954`. [measured]

## Status

G2 remains restated GAP. No width-0 / width-1 tally on the L3 39,522 accepts was found in this check. `VACUITY-WIDTH-PROBE.md` and `VACUITY-FOLLOWTHROUGH-r2.md` were left unchanged.
