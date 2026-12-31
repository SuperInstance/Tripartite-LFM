# VACUITY-G5-INTERVAL — interval-core vacuous fraction; refused-valid

One-lens G5 close attempt, access date 2026-12-30. Lane: grok4 / vacuity. Inputs: `VACUITY-ANNEX.md`, `VACUITY-FOLLOWTHROUGH-r2.md`, `VACUITY-WIDTH-PROBE.md`, and the interval-core trees named below. No crate was re-run. No crate source was edited. `VACUITY-G5-INTERVAL.md` was absent at write time, so this is the named deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] not exposed.

## 1. Law, vacuous rule, and close rule

Two-number law (`VACUITY-FOLLOWTHROUGH-r2.md:7`; `VACUITY-ANNEX.md:7-18` context): every published band-certificate count ships with its exclusion or refused-valid companion when the file exposes it. Both numbers or neither. [measured]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-13`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations leaves the vacuous fraction uncounted (`VACUITY-ANNEX.md:18`). [measured]

Annex operative definition for this crate (`VACUITY-ANNEX.md:85`): vacuous if an issued enclosure equals `entire()` or is wider than a declared band. RESULTS declare no acceptance band. [measured]

interval-core is scored here as an untyped `i128` enclosure library: endpoints are plain `i128`, operations return `Result<Interval, IntervalError>`, and `entire()` is `[i128::MIN, i128::MAX]`. `README.md:3-7`; `src/lib.rs:70-80,100-107`. [measured]

**Closed.** A landed file exposes issued enclosure width versus `entire()` or a declared band, with path and line.
**Restated GAP.** Related containment counts landed. The named width field is still unpublished. The missing artifact is named. No vacuous fraction is invented.

## 2. Trees read

| path | role this session |
|---|---|
| `/home/proart/breakthroughs/rnd/interval-core` | symlink to `/home/proart/repofix2/breakthroughs/rnd/interval-core` |
| `/home/proart/repofix2/breakthroughs/rnd/interval-core/` | 0.1.2 source tree; `Cargo.toml:4` is `version = "0.1.2"` |
| `/home/proart/repofix2/sync/repos/interval-core/` | generated crate tree; `Cargo.toml:16` is `version = "0.1.1"` |
| `/home/proart/projects/tripartite-lfm/.research-cache/breakthroughs/rnd/interval-core/` | annex-cited RESULTS copy; `Cargo.toml:3` is `version = "0.1.1"` |
| `/home/proart/projects/tripartite-lfm/.research-cache/staging/ci-clones/interval-core/` | ci-clone; `Cargo.toml:5` is `version = "0.1.2"` |

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/interval-core` is absent. [measured]

`RESULTS.md`, `README.md`, `src/lib.rs`, `src/arith.rs`, `src/funcs.rs`, `src/sets.rs`, `tests/conformance.rs`, `tests/property.rs`, `tests/common/mod.rs`, and `CHANGELOG.md` are byte-identical across the breakthroughs tree and the sync/repos tree. The research-cache and ci-clone `RESULTS.md` copies are byte-identical to those trees. Clay-ns audit / enclosure-recheck / sweep-A2 `RESULTS.md` copies are also byte-identical. [measured]

No `*.json` campaign file, no vacuity table, and no width census file exists in the breakthroughs or sync/repos trees. [measured]

`VACUITY-FOLLOWTHROUGH-r2.md:73` recorded no `interval-core` directory under `breakthroughs/rnd/`. That sentence matches the tripartite-lfm tree. This pass read the landed trees under `/home/proart/breakthroughs` and `/home/proart/repofix2`. [measured]

## 3. Verdict

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G5 | restated GAP | — | issued enclosure width versus `entire()` or a declared band; refused-valid count |

Closed this pass: none. Restated GAP: G5.

## 4. Annex figures re-read

Annex interval-core row (`VACUITY-ANNEX.md:33,84-89`) and the user re-read list:

| annex figure | landed cell | source | agreement |
|---|---|---|---|
| 2,634 conformance ops | `2634-op conformance suite`; table `ops=2634` | `/home/proart/repofix2/breakthroughs/rnd/interval-core/RESULTS.md:19,43` | confirmed |
| 0 violations | `0 violations`; table `violations=0` | `RESULTS.md:20,43` | confirmed |
| 370 expected typed errors | `370 typed-error expectations matched`; table `errors_matched=370` | `RESULTS.md:20-21,43` | confirmed |
| widths versus a declared band are not tabulated | no width histogram; no declared acceptance band; vacuous fraction unpublished | `RESULTS.md:19-21,32,43`; `VACUITY-ANNEX.md:33,85,89` | confirmed |

The same three counts reprint on the annex-cited copy `/home/proart/projects/tripartite-lfm/.research-cache/breakthroughs/rnd/interval-core/RESULTS.md:19-21,43`. [measured]

Wording note: `VACUITY-ANNEX.md:33` writes `GAP — containment only`. `VACUITY-ANNEX.md:85` writes `RESULTS declare no acceptance band`. `VACUITY-ANNEX.md:89` writes `Vacuous fraction: GAP`. The annex does not use the word `tabulated`. The landed files still expose no width-versus-band table, so the substance of that annex claim holds. [measured]

Property-suite companion, also printed by the annex: 5,000 rounds / 99,277 ops, 0 violations. `RESULTS.md:22,45`. [measured]

`PUBLICATIONS.md:73` reprints 2,634 conformance ops, 0 containment violations, and 5,000 property rounds for published 0.1.2. That row also omits a width census. [measured]

## 5. Landed companions that can ship today

Conformance table cell: `ops=2634, violations=0, skipped_ref_overflow=21, errors_matched=370, exp_band_fallbacks=0`. `RESULTS.md:43`. Release run: identical numbers. `RESULTS.md:44`. [measured]

Two-number pair that can ship today: 0 violations on 2,634 ops beside 370 expected typed-error matches. Vacuous width versus `entire()` or a declared band remains GAP. Refused-valid remains GAP. [measured]

`errors_matched=370` counts expected typed failures (`Overflow`, `Underflow`, `DivByZero`, `Inconsistent`) that the harness required. `RESULTS.md:20-21,43`; `README.md:39-42`. Those 370 matches are expected errors. They are not a refused-valid census of oracle-valid or in-band cases. [measured]

`exp_band_fallbacks=0` is the count of exp reference checks that fell into the rational-series middle band of width ~2.4e-8. `RESULTS.md:43,62`; `tests/common/mod.rs:294-296`. That field is a reference-check fallback. It is not a declared acceptance band for issued enclosures. [measured]

`entire()` = `[MIN, MAX]`. `RESULTS.md:32`. README: `Interval::entire()` = `[i128::MIN, i128::MAX]`. `README.md:44-45`. `src/lib.rs:100-107` constructs that interval. `src/lib.rs:115-118` implements `is_entire`. [measured]

D1 records a design cost of up to ~1 unit width per irrational endpoint. `RESULTS.md:31`. Algebraic results are “verified *tight*” with no width tally. `RESULTS.md:21`. Geometric tail width ~2.4e-8 is the exp reference band. `RESULTS.md:62`. [measured]

## 6. Width and `entire()` fields that landed, and why they do not close G5

- `Interval::width` returns `high - low`, saturating at `i128::MAX` when the span exceeds the subtractable range. `src/lib.rs:127-138`. README lists `width` on the public API. `README.md:55`. A search for `.width(` on the breakthroughs, sync/repos, and research-cache trees returned no hits. The API is unused by the landed tests. [measured]
- Conformance exp-singleton check: `if got.high - got.low > 1` records a violation. `tests/conformance.rs:355-357`. That is a pass/fail width-sanity slice on exp singletons. RESULTS prints no width histogram from it. [measured]
- Conformance print line: `ops`, `violations`, `skipped_ref_overflow`, `errors_matched`, `exp_band_fallbacks`. `tests/conformance.rs:494-500`. No width field. No `entire()` count. [measured]
- Property print line: `seed`, `rounds`, `ops`, `containment_checked`, `skipped_reference`, `violations`. `tests/property.rs:419-425`. No width field. [measured]
- Empty/entire structural laws call `Interval::entire()` and check `hull` identity plus `is_entire` on that constructed whole. `tests/conformance.rs:477-491`. That is a predicate check on `entire()` itself. It does not count issued operation results equal to `entire()`. [measured]
- `exp entire` expects `Overflow`. `tests/conformance.rs:423-427`. That is a typed-error expectation, already inside the 370 matches. It is not an issued enclosure. [measured]
- D3: `div` by an interval containing zero returns `DivByZero`, and the design forbids a silent `entire()`. `RESULTS.md:33`; `README.md:48-49`; `src/lib.rs:39-43`. That rule is a typed-error policy. RESULTS prints no count of issued enclosures equal to `entire()`. [measured]
- No landed RESULTS, README, CHANGELOG, or test print declares an acceptance band for issued enclosures. [measured]

## 7. Version notes that leave G5 open

- Annex and `PUBLICATIONS.md:73` list published 0.1.2. Breakthroughs `Cargo.toml:4` and ci-clone `Cargo.toml:5` are 0.1.2. [measured]
- Sync/repos generated `Cargo.toml:16` and research-cache `Cargo.toml:3` are 0.1.1. `VACUITY-WIDTH-PROBE.md:110` already recorded the sync 0.1.1 header. [measured]
- README still says `v0.1.0`. `README.md:10`. CHANGELOG tops at `[0.1.1]`. `CHANGELOG.md:6`. [measured]
- RESULTS text is identical across those version headers. The containment cells stay 2,634 / 0 / 370. No later RESULTS copy adds a width table. [measured]

## 8. Missing artifact

G5 remains GAP because no landed file exposes:

- a count of issued enclosures whose width was compared with `entire()` = `[i128::MIN, i128::MAX]`, or
- a count of issued enclosure widths versus a declared acceptance band, and
- a refused-valid count of oracle-valid or in-band cases that the crate refused.

The width API at `src/lib.rs:127-138` and the exp width-sanity check at `tests/conformance.rs:355-357` compute per-result widths and then discard the census. A later landed print or JSON of issued widths versus `entire()` or a declared band, beside the 2,634-op / 0-violation / 370-error companions, would close G5. This pass did not re-run the crate and does not invent that census.

## 9. Honest limits

No crate was re-run. Counts are from files read this session. crates.io was not re-fetched. Byte identity of RESULTS copies was checked with `cmp`. The 370 typed-error matches stay in the expected-error unit. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
