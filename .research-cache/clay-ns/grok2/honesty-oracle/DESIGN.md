# DESIGN — estate honesty oracle

Lane: grok2. Date: 2026-12-31. Idea 4 of
`research/nightshift/ESTATE-SCOUT-SYNERGY-IDEATION.md`.
Labels: `[verified-by-fetch]` live GitHub/crates.io read this session;
`[measured]` read off a frozen fixture or a prototype run;
`[design]` a stipulation of this note; `[inferred]` reasoned, not run.

## 1. Why this organ

The estate already has a one-off metric-scaffolding audit of five crates
(`research/nightshift/GROK-METRIC-SCAFFOLDING-AND-FRONTIER.md` §1) and a
D1–D5 lint (`constraint-vacuity-lint` 0.1.0). A one-off audit is a snapshot.
quilt-atlas regenerates the map every 6h. gitpp-oracle is the continuous
pattern: append-only ledger, known-limitation contract, fail closed, ledger
must grow. The honesty oracle composes those three: walk the map, lint the
published claims, emit a receipt per crate.

Novel claim `[design]`: the estate gets a live honesty conformance surface.
A crate whose headline rate uses the checker-loop denominator is flagged
automatically. The mpc-certified D2 class is the same surface: a published
right derived from its own subject.

## 2. Organs composed

| organ | role | live identity this session |
|---|---|---|
| quilt-atlas | map | GitHub SuperInstance/quilt-atlas; atlas.json 5598 repos, generated 2026-12-31T06:16:32.107Z, cap not hit `[verified-by-fetch]` |
| constraint-vacuity-lint | D1–D5 | crates.io 0.1.0, GitHub pushed 2026-12-31T06:22:49Z `[verified-by-fetch]`. Absent from the 06:16Z atlas snapshot `[measured]` |
| gitpp-oracle | pattern | append-only JSONL, fail closed, assert ledger grew `[verified-by-fetch]` |
| honest-core | verdict vocabulary | crates.io 0.1.2; lint maps Clean→Accept, Vacuous→Refuse, Undecidable→Inconclusive `[verified-by-fetch]` |
| receipt-ledger | receipt shape | crates.io 0.1.0 `[verified-by-fetch]`; prototype receipts are JSON files, not a published crate |

The lint reads CVL1 constraint sets, not README prose. `[verified-by-fetch]`
The oracle therefore owns an adapter: published claims → CVL1. The adapter
is itself auditable. A crate name never appears in a flag rule.

## 3. Walk

1. Load atlas.json. Record `generated_at_utc`, `total_repos`,
   `pagination_cap_hit`. A cap hit is not a full inventory.
2. For each crate in the bounded slice, look up `classification[name]`.
   Present → atlas membership + family evidence. Absent → UNMEASURED on
   the map, never reported as a pass of the walk.
3. Bounded slice this prototype scores: interval-core, determinism-harness,
   inverse-pull, udg-verifier, weight-journal, e-process, plus the
   synthetic vacuous-headline fixture.
4. Full-estate walk (all 5,598) is the continuous organ's later job. This
   prototype proves the receipt, the fail-closed path, and the kill.

Atlas membership of the kill slice `[measured]` from the frozen atlas.json:

| crate | in atlas |
|---|---|
| interval-core | yes |
| determinism-harness | yes |
| inverse-pull | **no** (GitHub repo HTTP 404; local tree `publish = false`) |
| udg-verifier | yes |
| weight-journal | yes |
| e-process | yes |

inverse-pull is scored from the local published-in-tree README +
REGIME-TABLE, and the receipt records atlas ABSENT and GitHub 404. The
walk does not invent a map row.

## 4. Claim surface

Per crate the oracle reads:

- README.md (required). Unreadable → Unknown → run FAIL.
- RESULTS.md (optional companion ledger).
- REGIME-TABLE.md (optional companion ledger).

Each source is sha256-pinned on the receipt. Counts remain crate
self-reports. The oracle does not re-run tests.

## 5. D1–D5 adapter (CVL1)

The adapter emits one CVL1 set per crate.

- If a published certificate sentence names a failure class (`violations`,
  `mismatch`, `false accept`, `undetected`, `drift`, `tamper`) **and** a
  denominator, the adapter emits a prohibition with that failure mode and
  a witness. The lint can fire the rule, so D1 does not fire.
- If a published certificate sentence names a success adjective
  (`certified`, `exactness`, `0 violations`, `100%`) **and** names no
  denominator, the adapter emits a prohibition with `failure_mode: null`
  and `witness: null`. The lint reports D1.
- If the README says a flag is checkable **and** the published surface
  names no independent `verify`, the adapter emits a derived right whose
  grounding is the same subject. The lint reports D2.
- D3/D4/D5 stay available: an undefined predicate, a required exercise of
  a right, a prohibition the declared field kinds already forbid. The
  bounded slice does not currently compile those from README prose; the
  lint harness still runs the crate's own D1–D5 fixtures as the oracle's
  self-test.

Lint verdict Undecidable is never Clean. Parse failure of CVL1 is FAIL.

## 6. Two-number companion check

A published certificate metric measures the phenomenon when numerator and
denominator are events of the claimed object, and refused/skipped/excluded
trials are printed beside it. Both numbers, or neither.
`[measured]` from the metric-scaffolding note.

Rules, none of which name a crate:

| id | fires when |
|---|---|
| T1 | companion ledger prints `ops` and `containment_checked` with checked < ops, and the README headline uses the ops count as the violation denominator without printing containment_checked |
| T2 | README cites whole-log mutation reliability, companion ledger prints decode-rejected or machine-refused > 0, and the README claim block omits those companions |
| T3 | README prints 0 mismatches over a decided count, companion ledger prints refused+overflow > 0, and the README does not print exact/all-trials |
| T4 | README mutation paragraph prints N/N rejected and 0 false accepts, and that paragraph names no valid-case denominator |
| T5 | README attaches exact-index (or exact record index) to a catch count N/N, and the companion ledger puts exact-index on a different count or on `—` |

A crate is Flagged if any T-rule fires **or** the lint reports Vacuous.
A crate is Clean only when the lint is Clean **and** no T-rule fires
**and** the README was read. Unknown fails closed.

## 7. Receipt and ledger

One JSON receipt per crate:

```
crate, atlas, sources[{path,sha256}], lint{verdict,findings},
two_number[{rule,detail}], verdict Clean|Flagged|Unknown,
evidence_label, two_number_pair
```

Ledger: append-only JSONL, one row per run, gitpp-oracle shape:
`at`, atlas identity, per-crate verdicts, newDivergences, notMeasured,
acceptedLimitations. `oracle.py assert N` fails unless the ledger grew
past N rows. A failing run is recorded the same way.

Known limitations file lists characterised gaps (inverse-pull off-map;
atlas snapshot lag for crates pushed after generated_at). A known gap
does not silence a new T-rule fire.

## 8. Fail closed

- atlas.json missing or unparseable → FAIL
- README missing → Unknown, FAIL
- lint output unparseable → FAIL
- lint Undecidable → not Clean
- ledger did not grow → FAIL
- HTTP 403 is not 404; a fetch error is Unknown, never Clean

## 9. Limits of this prototype

- Bounded slice, not 5,598 receipts.
- Adapter is lexical. A crate that prints both numbers in RESULTS and
  omits them from the README is flagged; a crate that prints both numbers
  on the README claim block passes even if RESULTS is absent.
- inverse-pull is unpublished; its receipt is a local-tree claim surface.
- No crate test was re-run.
- D2 on live mpc-certified 0.1.1 is designed, not a kill cell: the live
  README now names `verify`. `[verified-by-fetch]`

## 10. Two-number law on this organ itself

The kill run reports:

- scaffolding crates flagged / scaffolding crates scored
- beside clean crates passed / clean crates scored
- beside unknown / scored

Both numbers, or neither. A single "oracle green" adjective is not a
receipt.
