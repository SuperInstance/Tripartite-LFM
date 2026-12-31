# RESULTS — estate honesty oracle (bounded prototype)

Lane: grok2. Date: 2026-12-31. Kill frozen in `PRE-REGISTRATION.md` before
run 1. `[measured]` = this prototype run on the frozen fixtures.
Crate counts remain crate self-reports. No crate test was re-run.
One-lens evidence, not a fleet verdict.

## Kill verdict

**HOLDS** on run 2. `[measured]`

| cell | required | measured |
|---|---|---|
| scaffolding crates flagged | 5/5 | **5/5** |
| e-process Clean | yes | **Clean** |
| vacuous-headline D1 | named D1 | **D1 C-HEADLINE-NO-DENOM** |
| lint self-test | clean ACCEPT, D1 REFUSE | **pass** |
| ledger grew | +1 row | **2 rows, grew by 1** (run 1 is kept) |
| unreadable README | Unknown | **Unknown** (probe crate `no-such-crate-xyz`) |

Two-number pair for the kill run: scaffolding flagged **5/5**, beside
clean passed **1/1**, beside unknown **0/7**.

## Run 1 (kept on the ledger)

Run 1 at 2026-12-31T11:17:32Z scored interval-core **Clean** and the kill
**did not hold** (4/5). `[measured]` Cause: T1 paired the first `ops=` in
RESULTS (`ops=2634` on the conformance row) with `containment_checked=14,277`
from the property row; 14,277 < 2,634 is false, so T1 did not fire. The
pre-registered rule pairs ops and containment_checked on the same companion
line. Run 1 receipts are copied at
`/home/proart/tmp-archive/honesty-oracle-run1-20261231/`. The ledger row
stays. The kill text was not edited.

## Run 2 receipts `[measured]`

| crate | atlas | lint | two-number | verdict |
|---|---|---|---|---|
| interval-core | present | ACCEPT, 0 findings | T1: README 99,277 ops / 0 violations; RESULTS containment_checked=14,277 absent from README | **Flagged** |
| determinism-harness | present | ACCEPT, 0 findings | T2: README whole-log 6,000; RESULTS 2,779 / 3,192 decode-rejected / 29 machine-refused omitted from README | **Flagged** |
| inverse-pull | **UNMEASURED** (absent) | ACCEPT, 0 findings | T3: README 0 mismatches / 139,361 decided; exact/all = 139,361/403,893 absent | **Flagged** |
| udg-verifier | present | ACCEPT, 0 findings | T4: mutation paragraph 100,000/100,000 and 0 false accepts, no valid-case denominator on that paragraph | **Flagged** |
| weight-journal | present | ACCEPT, 0 findings | T5: README exact-record-index on 18,413/18,413; RESULTS exact-index 64/64 and 17/17 | **Flagged** |
| e-process | present | ACCEPT, 0 findings | none. README type-I table names H0, α, n=10,000, naive comparator beside | **Clean** |
| vacuous-headline | synthetic | REFUSE-INFEASIBLE, D1 | none | **Flagged** |

D1–D5 lint on the five scaffolding crates returned ACCEPT with 0 findings.
Their disease on this surface is the two-number companion, not a vacuous
CVL1 prohibition. The adapter emitted a constructible headline-rate
constraint for each of them. The synthetic fixture is the D1 cell.

Corrected phenomenon pairs the flags rest on (from the frozen companions,
crate self-reports):

- interval-core: containment 0/14,277 beside skipped_reference 5,352/99,277
- determinism-harness: undetected 0/6,000 beside localized 2,779/2,779 that reached replay, decode-rejected 3,192/6,000, machine-refused 29/6,000
- inverse-pull: exact/all 139,361/403,893 beside refused 780/403,893 and overflow 263,752/403,893
- udg-verifier: mutation rejections 100,000/100,000 beside valid-case accepts named on other README paragraphs (G418 2,072; Moser 11/11; wheel 12/12; rhombus 5/5) — T4 requires the valid-case denominator on the mutation paragraph
- weight-journal: catch 18,413/18,413 beside exact-index 64/64 and 17/17

## Atlas walk `[measured]`

Frozen atlas.json sha256 `2ac661291eaeedea8bbfd29cad4c28bb45abd676a440cd2b8ba81dfbae247e50`,
generated 2026-12-31T06:16:32.107Z, 5,598 repos, pagination_cap_hit false.
Slice membership: 5/6 named live crates present; inverse-pull absent.
constraint-vacuity-lint is also absent from this snapshot (known limitation
`atlas-snapshot-lag`). The prototype did not score the other 5,592 repos.

## Fail closed `[measured]`

- Lint harness: clean fixture exit 0 ACCEPT; D1 fixture exit 1, D1 named.
- Missing README → Unknown.
- Ledger assert 1 after run 2: 2 rows, grew. Pass.

## Reproduce

```
export TMPDIR=/home/proart/tmp
export CARGO_TARGET_DIR=/home/proart/tmp/honesty-lint-harness-target
cd honesty-oracle/lint-harness && cargo build --release --locked
cd .. && python3 oracle.py run
python3 oracle.py ledger
```

## Live observation after the freeze (not a kill re-tune)

crates.io `interval-core` moved to **0.1.3** at 2026-12-31T11:14:54Z, after
the kill fixtures were frozen and before run 2. `[verified-by-fetch]`
The live GitHub README now prints **0/14,277** containment beside
**5,352/99,277** not containment-checked. T1 on that live README returns
no flag. `[measured]` The kill still scores the frozen fixture
(`README.md` sha256 `2e558db8…`), which is the pre-0.1.3 text. The other
four scaffolding READMEs and e-process README were unchanged on this
re-fetch. The kill text was not edited.

## Limits

- Bounded slice of 6 named crates + 1 synthetic fixture.
- Adapter is lexical over README + companion ledgers.
- inverse-pull claim surface is the local unpublished tree; GitHub HTTP 404.
- mpc-certified 0.1.1 live README names `verify`; D2 was not a kill cell.
- polyglot-conformance resolved to 0.1.1 under the lint's 0.1.0 dependency
  (Cargo.lock pins the resolve).
- Kill fixtures are frozen; live interval-core 0.1.3 is a later observation.
- Not published. Root gates.
