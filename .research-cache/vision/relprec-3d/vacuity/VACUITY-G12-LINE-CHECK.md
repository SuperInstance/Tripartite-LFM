# VACUITY-G12-LINE-CHECK — JSON line citations beside VACUITY-G12-CENSUS.md

Parent spot-check, access date 2026-12-30. `VACUITY-G12-CENSUS.md` was left unchanged. No crate was re-run. The alarm census verdict is unchanged: G12 stays restated GAP.

## Counts that matched

- Local tree present at `/home/proart/projects/tripartite-lfm/.research-cache/scout-a/repos/anytime-valid-quantized`. `RESULTS.md` absent. Case-insensitive search of that tree for alarm, missed-alarm, false-alarm, false alarm, and missed alarm returned no hits. No file printed the token `ACCEPT`. [measured]
- `certify-output.txt` is 117 lines. Lines 13-16, 21-25, 30-40, 45-48, 53-54, 63-65, 79, and 84-85 match the census note. [measured]
- `README.md:1`, `:25`, `:27`, and `:83-88` match. Harness lines 1, 12-14, 83-86, 106-107, 126-142, 156-158, 333-334, 348, and 369-375 match. [measured]
- JSON values match: `elements_per_eps` 20000, violations 0, guard checks 6000, `violations_of_1s` 11371, `violations_of_2s` 0, `max_error_over_scale` 1.9998688909333344, bare-clamp `valid` false and expectation `"5/4"`, replay 200/200, decode 4064 pairs, seed 20261229, transport 50192.261432300205 elements/s. [measured]
- `VACUITY-FOLLOWTHROUGH-r2.md:30` and `:121` name the missing alarm census. `VACUITY-R2-CHECK.md:91-124` records the local-tree disagreement. `VACUITY-FOLLOW.md:134` classifies the harness null table as a transport-validity check. [measured]

## Line-number disagreements

1. Boundary-null `"valid": true` lines. The census note cites `certify-results.json:87,96,105,114,123,132,141`. Those seven lines are closing braces. The `"valid": true` lines for the seven boundary nulls are 86, 95, 104, 113, 122, 131, and 140. The three sampled-null citations `:57`, `:67`, and `:77` match. [measured]

2. Throughput line range. The census note cites `certify-results.json:282-285` for `transport_elements_per_second` 50192.261432300205, `transport_seconds` 3.9846780020016013, and `replay_seconds` 0.6316167479963042. On the landed file, line 281 is `replay_seconds`, line 282 is `serialize_seconds`, line 283 is `transport_elements_per_second`, line 284 is `transport_seconds`, and line 285 is `wire_bytes`. The three printed numbers are in the file. The cited range starts one line late and includes `wire_bytes`. [measured]

## Status

G12 remains restated GAP. The landed NVFP4 transcript is a transport and error certificate. No alarm, missed-alarm, or false-alarm count is printed, so no alarm percentage is written.
