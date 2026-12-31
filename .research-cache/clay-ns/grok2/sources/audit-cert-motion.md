# Certificate-family audit — motion / weight / verdict crates

Access window: **2026-12-31T04:15Z–04:21Z** (host local 2026-12-30 AKST).  
Lane: grok2 certificate-family auditor. One-lens file evidence. Tests were not re-run.

Method: live `gh api repos/SuperInstance/<name>` metadata, `git/ref/heads/main` SHA, root contents, `Cargo.toml`, README, RESULTS (when present), selected `src/` vocabulary files; live `https://crates.io/api/v1/crates/<name>`; crates.io tarballs from `https://static.crates.io/crates/<name>/<name>-<version>.crate`. Local `Cargo.toml` read only at the two named trees. No clones. No git commands.

Labels: **[measured]** live fetch this window · **[quoted]** file:line from fetched GitHub HEAD unless noted · **[inferred]** comparison of fetched versions.

GitHub owner is user `SuperInstance`. All nine named repos returned HTTP 200 and are public. [measured]

GitHub HEAD RESULTS and README bytes matched the crates.io tarball of the **GitHub** version for every crate that has a RESULTS file. The one GitHub-vs-crates.io version split is `deadband-link`. [measured]

---

## Compact table

| crate | HEAD sha | GitHub ver | crates.io ver | RESULTS | verdict vocabulary | published count that matters |
|---|---|---|---|---|---|---|
| pose-band-cert | `2a51b398a9f9fcfa8899cc5dd432ef4e5691dc11` | 0.1.0 | 0.1.0 | `RESULTS-L2.md` | `ACCEPT`, `REFUSE-DELTA`, `COULD-NOT-LOOK`, `REFUSE-MALFORMED`, `REFUSE-INCONSISTENT`, `REFUSE-INFEASIBLE` | 46,261 violators, 0 accepted — `RESULTS-L2.md:10-11` |
| clipspan | `f21776aaed65053443eae2bf39912649798af09f` | 0.1.1 | 0.1.1 | `RESULTS-L5.md` | honest-core `Accept` / `CouldNotLook`; errors map to `REFUSE-MALFORMED` / `REFUSE-INCONSISTENT` / `REFUSE-INFEASIBLE` / `REFUSE-UNCERTIFIED-CLAIM`; stamp `exercised` / `decorative` / `unknown` | 125 of 182 cells exclude nothing — `RESULTS-L5.md:119` |
| fidelity-cert | `54db05dab04f083074bba7ce4cf9285de78a2877` | 0.1.1 | 0.1.1 | `RESULTS.md` (header still 0.1.0) | typed `CertError` (no honest-core verdict) | 3,200,000 elements, 0 enclosure violations — `RESULTS.md:29` |
| bvh-canon | `7364cf188ba6e0465a8c59bed42ff872921d7bc9` | 0.1.0 | 0.1.0 | `RESULTS-L1.md` | closed `E_*` codes (`E_ENCODING` … `E_EOF`) | 110,000 mutations, 0 disagreements — `RESULTS-L1.md:12-13` |
| motion-replay-cert | `4a0ab18f17e5bfeece97e16561ced1921f39befb` | 0.1.0 | 0.1.0 | `RESULTS-L3.md` | `ACCEPT`, `REFUSE-INCONSISTENT`, `REFUSE-UNCERTIFIED-CLAIM`, `REFUSE-BUDGET`, `REFUSE-MALFORMED`; claims `bit-identical` / `bounded-agreement` | 100,000 readings, 0 violations — `RESULTS-L3.md:50` |
| deadband-link | `acf2ac2f2608f216e65624c5489b7c4ecd9dbda9` | **0.1.3** | **0.1.4** | **absent** (tree and both tarballs) | `Refusal::{ByteBudget, PacketBudget, RecordTooLarge}`; `OfferOutcome::{Suppressed, Queued}`; `FrameError::{TooShort, BadCrc, BadRecord, TooManyRecords}` | 359 packets vs naive 520 — GitHub `README.md:105` |
| weight-journal | `d89dc1e3bd9b0f9d89028c096fd4559e849ad850` | 0.1.2 | 0.1.2 | `RESULTS.md` (header still 0.1.0) | `VerifyError::{DigestMismatch, ChainBreak, SeqBreak, HeadMismatch}`; `DecodeError::InvalidRecord` | 18,413 of 18,413 caught — `RESULTS.md:24` |
| verdict-weight | `0e37bd05df13d26e4c640ee955447b276fa12aea` | 0.1.1 | 0.1.1 | `RESULTS.md` (header still 0.1.0) | `Outcome::{Accepted, Rejected, NoVerdict}` → status `pass` / `reject` / `no_verdict` | 10 of 10 golden fixtures — `RESULTS.md:24` |
| verdict-log | `294508375be03b21350830be6a2577e73be2084c` | 0.1.4 | 0.1.4 | `RESULTS.md` (Stage-3 prototype; CLI text still 0.1.0) | status `pass`/`reject`/`no_verdict`/`pending`/`not_run`; aggregate `passed`/`rejected`/`incomplete` | 8 checks: 5 pass / 1 pending / 2 no-verdict / 0 rejected — `RESULTS.md:58` |

---

## Local-tree version drift

Read only local `Cargo.toml`. Drift is local version versus GitHub HEAD `Cargo.toml`. [measured]

| crate | local path | local ver | GitHub ver | drift |
|---|---|---|---|---|
| pose-band-cert | `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/pose-band-cert/Cargo.toml:3` | 0.1.0 | 0.1.0 | none |
| clipspan | `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/clipspan/Cargo.toml:3` | 0.1.0 | 0.1.1 | local lags |
| fidelity-cert | `/home/proart/repofix2/sync/repos/fidelity-cert/Cargo.toml:16` | 0.1.0 | 0.1.1 | local lags |
| bvh-canon | `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/bvh-canon/Cargo.toml:3` | 0.1.0 | 0.1.0 | none |
| motion-replay-cert | `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/Cargo.toml:3` | 0.1.0 | 0.1.0 | none |
| deadband-link | `/home/proart/repofix2/sync/repos/deadband-link/Cargo.toml:3` | 0.1.0 | 0.1.3 | local lags GitHub; GitHub lags crates.io 0.1.4 |
| weight-journal | `/home/proart/repofix2/sync/repos/weight-journal/Cargo.toml:16` | 0.1.0 | 0.1.2 | local lags |
| verdict-weight | `/home/proart/repofix2/sync/repos/verdict-weight/Cargo.toml:16` | 0.1.0 | 0.1.1 | local lags |
| verdict-log | `/home/proart/repofix2/sync/repos/verdict-log/Cargo.toml:16` | 0.1.3 | 0.1.4 | local lags |

The other named tree was absent for every crate (rnd vs sync split as in the table). [measured]

---

## 1. pose-band-cert

- Repo: https://github.com/SuperInstance/pose-band-cert [measured]
- HEAD: `2a51b398a9f9fcfa8899cc5dd432ef4e5691dc11` (`main`, committer 2026-12-30T19:34:58Z, message `CI: fleet template`). [measured]
- GitHub `Cargo.toml:16` `version = "0.1.0"`. crates.io `max_version` 0.1.0, updated 2026-12-30T19:34:48Z. Versions match. [measured]
- RESULTS present: `RESULTS-L2.md`. GitHub bytes identical to crates.io 0.1.0 tarball. [measured]
- Verdict vocabulary, README table [quoted] `README.md:80-85`:

```
| every governed sample is inside its band | `ACCEPT` |
| a sample is outside | `REFUSE-DELTA`, naming the channel and frame |
| a sample has no band | `COULD-NOT-LOOK` |
| a declaration breaks a rule | `REFUSE-MALFORMED` |
| two bands claim the same sample | `REFUSE-INCONSISTENT` |
| the arithmetic leaves `i128` | `REFUSE-INFEASIBLE` |
```

  Campaign also records `COULD-NOT-LOOK` and `INCONCLUSIVE` counts (`RESULTS-L2.md:58-59`). `src/error.rs:105-111` maps `BandError` onto honest-core `Inconsistent` / `Infeasible` / `UncertifiedClaim` / `Malformed`. README verdict table does not list `REFUSE-UNCERTIFIED-CLAIM`; RESULTS-L2.md:191 names that code for an uncertifiable measurement. [quoted]
- Published count [quoted] `RESULTS-L2.md:10-11`:

```
adversarial edit. It did not: 100,000 seeded cases, 46,261 out-of-band
violators, **0 accepted**.
```

  Companion incompleteness count, same file `RESULTS-L2.md:76`: `15,588 of the 53,739 in-band cases (29 %) were refused`.

---

## 2. clipspan

- Repo: https://github.com/SuperInstance/clipspan [measured]
- HEAD: `f21776aaed65053443eae2bf39912649798af09f` (`main`, committer 2026-12-31T00:07:37Z, message starts `clipspan 0.1.1: per-cell exercised/decorative/unknown stamp`). [measured]
- GitHub `Cargo.toml:16` `version = "0.1.1"`; `Cargo.toml.orig:16-17` `version = "0.1.1"` and `publish = true`. crates.io `max_version` 0.1.1, updated 2026-12-31T00:07:05Z. Versions match. [measured]
- RESULTS present: `RESULTS-L5.md`. GitHub bytes identical to crates.io 0.1.1 tarball. [measured]
- RESULTS still records the earlier publish flag [quoted] `RESULTS-L5.md:300`: `| publish | \`publish = false\` in \`Cargo.toml\`; nothing published |`. Live GitHub and crates.io contradict that line. [measured]
- CHANGELOG on GitHub HEAD and on the 0.1.1 tarball both open [quoted] `CHANGELOG.md:3`: `## 0.1.1 — staged, not published`. crates.io lists 0.1.1 as published. [measured]
- Verdict vocabulary: report field is `honest_core::Verdict` (`src/report.rs:36`). Uncovered column returns `Verdict::CouldNotLook` (`src/report.rs:256`); successful certify sets `Verdict::Accept` (`src/report.rs:316`). `ClipError::refusal` (`src/error.rs:64-76`) maps onto `UncertifiedClaim`, `Inconsistent`, `Infeasible`, `Malformed`. RESULTS-L5.md:227-229: clipspan maps onto `REFUSE-MALFORMED`/`REFUSE-INFEASIBLE`/`REFUSE-UNCERTIFIED-CLAIM`/`COULD-NOT-LOOK`. Stamp labels in 0.1.1: `exercised`, `decorative`, `unknown` (`src/stamp.rs:18-20`, README.md:24-25). [quoted]
- Published count [quoted] `RESULTS-L5.md:119`:

```
**W2, loudly:** 125 of 182 cells exclude *nothing* under the +10° probe:
```

  Containment companion, `RESULTS-L5.md:7-8`: `Zero misses in 262,704 frame checks.`

---

## 3. fidelity-cert

- Repo: https://github.com/SuperInstance/fidelity-cert [measured]
- HEAD: `54db05dab04f083074bba7ce4cf9285de78a2877` (`main`, committer 2026-12-30T16:42:39Z, message `CI: add GitHub Actions workflow (test + clippy + fmt)`). [measured]
- GitHub `Cargo.toml:4` `version = "0.1.1"`. crates.io `max_version` 0.1.1, updated 2026-12-30T15:00:27Z. Versions match. [measured]
- RESULTS present: `RESULTS.md`. Header still [quoted] `RESULTS.md:1`: `# RESULTS - fidelity-cert 0.1.0 (task wlt-04)`. GitHub bytes identical to crates.io 0.1.1 tarball, including that 0.1.0 header. [measured]
- Verdict vocabulary: typed `CertError` in `src/error.rs:14-57`: `BadBlockLength`, `BadValueCount`, `Overflow`, `DivByZero`, `NotFinite`, `F16OutOfRange`, `KindMismatch`, `DigestMismatch`, `ScaleMismatch`, `BoundMismatch`, `MaxBoundMismatch`, `MaxBoundTextMismatch`. No honest-core `ACCEPT`/`REFUSE-*` table in README or RESULTS. Campaign language is enclosure violations (`RESULTS.md:27-30`). [quoted]
- Published count [quoted] `RESULTS.md:29`:

```
| All five kinds, binary32 destination | 100,000 | 3,200,000 | **0** |
```

  README.md:4-5 states the same 0 escapes over 100,000 blocks (3,200,000 elements).

---

## 4. bvh-canon

- Repo: https://github.com/SuperInstance/bvh-canon [measured]
- HEAD: `7364cf188ba6e0465a8c59bed42ff872921d7bc9` (`main`, committer 2026-12-30T19:14:04Z, message `CI: fleet template (fmt/test/clippy -D warnings, stable)`). [measured]
- GitHub `Cargo.toml:16` `version = "0.1.0"`. crates.io `max_version` 0.1.0, updated 2026-12-30T19:12:36Z. Versions match. [measured]
- RESULTS present: `RESULTS-L1.md`. GitHub bytes identical to crates.io 0.1.0 tarball. [measured]
- RESULTS-L1.md:211 still records crates.io 404 for the name at gate time. Live crates.io now returns 0.1.0. [measured]
- Verdict vocabulary: closed reader codes, `src/error.rs:80-97`: `E_ENCODING`, `E_CONTROL`, `E_NUMBER`, `E_NUMBER_RANGE`, `E_KEYWORD`, `E_NAME`, `E_STRUCTURE`, `E_DEPTH`, `E_CHANNEL_TYPE`, `E_CHANNEL_COUNT`, `E_FRAMES`, `E_FRAME_TIME`, `E_DATA_COUNT`, `E_TRAILING`, `E_EOF`. RESULTS campaign language is agree / reject / kill / crash (`RESULTS-L1.md:112-122`). [quoted]
- Published count [quoted] `RESULTS-L1.md:12-13`:

```
0 disagreements; 110,000 seeded mutations, 21,469 agreements, 88,531 joint
refusals, 0 disagreements, 0 crashes, and 0 cases where the two readers
```

  README.md:7-8 repeats `110,000 mutations, 0 disagreements, 0 crashes`.

---

## 5. motion-replay-cert

- Repo: https://github.com/SuperInstance/motion-replay-cert [measured]
- HEAD: `4a0ab18f17e5bfeece97e16561ced1921f39befb` (`main`, committer 2026-12-30T18:56:02Z, message `CI: fleet template (fmt/test/clippy -D warnings, stable)`). [measured]
- GitHub `Cargo.toml:16` `version = "0.1.0"`. crates.io `max_version` 0.1.0, updated 2026-12-30T18:55:08Z. Versions match. [measured]
- RESULTS present: `RESULTS-L3.md`. GitHub bytes identical to crates.io 0.1.0 tarball. [measured]
- RESULTS-L3.md:3 still says `publish = false` and `nothing published`. Live crates.io has 0.1.0. [measured]
- Verdict vocabulary, README table [quoted] `README.md:136-140`:

```
| an offset in the solved set explains both logs, and the programs agree within the declared band | `ACCEPT` |
| no offset explains both logs | `REFUSE-INCONSISTENT` |
| the programs differ and no bound was declared | `REFUSE-UNCERTIFIED-CLAIM` |
| the deviation exceeds the declared band | `REFUSE-BUDGET` |
| an input breaks a declared format rule | `REFUSE-MALFORMED` |
```

  Claim classes `bit-identical` and `bounded-agreement` (`src/agreement.rs:156-157`). `MotionError` maps `Overflow` to `Infeasible` and the rest to `Malformed` (`src/error.rs:67-71`). README table omits `REFUSE-INFEASIBLE`. [quoted]
- Published count [quoted] `RESULTS-L3.md:50`:

```
samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

---

## 6. deadband-link

- Repo: https://github.com/SuperInstance/deadband-link [measured]
- HEAD: `acf2ac2f2608f216e65624c5489b7c4ecd9dbda9` (`main`, committer 2026-12-30T15:13:29Z, message `deadband-link v0.1.3: keep the human Cargo.toml (metadata only)`). [measured]
- GitHub `Cargo.toml:3` `version = "0.1.3"`. crates.io `max_version` **0.1.4**, updated 2026-12-31T01:17:56Z. GitHub lags crates.io. [measured]
- crates.io 0.1.4 tarball `Cargo.toml:16` is `version = "0.1.4"`. GitHub `CHANGELOG.md` top section is `[0.1.2]`; 0.1.4 tarball CHANGELOG adds `[0.1.4]` README wording fixes. GitHub README matches crates.io **0.1.3** tarball and differs from **0.1.4**. [measured]
- RESULTS: absent at GitHub root; recursive tree search for `RESULTS`/`results` returned no path; crates.io 0.1.3 and 0.1.4 tarballs contain no RESULTS file. Simulation counts live in README. [measured]
- No GitHub tags returned. [measured]
- Verdict vocabulary: `CONTRACT.md:13-16` `OfferOutcome` (`Suppressed` | `Queued`), typed `Refusal` (`ByteBudget` | `PacketBudget` | `RecordTooLarge`), `FrameError` (`TooShort` | `BadCrc` | `BadRecord` | `TooManyRecords`). `src/ledger.rs:20-36` is the `Refusal` enum. No honest-core verdict. [quoted]
- Published count on GitHub HEAD [quoted] `README.md:105`:

```
| packets used | 520 | **359** (−31%) |
```

  crates.io 0.1.4 README keeps the same 359 / 520 row at line 105 and expands the suppression row to `3,009 of 4,506 samples (67%)` (`README.md:106` in the 0.1.4 tarball). GitHub HEAD `README.md:106` still reads `3,009 (67%)`.

---

## 7. weight-journal

- Repo: https://github.com/SuperInstance/weight-journal [measured]
- HEAD: `d89dc1e3bd9b0f9d89028c096fd4559e849ad850` (`main`, committer 2026-12-30T17:29:10Z, message `weight-journal v0.1.2: keep the human Cargo.toml (metadata only)`). [measured]
- GitHub `Cargo.toml:3` `version = "0.1.2"`. crates.io `max_version` 0.1.2, updated 2026-12-30T17:28:30Z. Versions match. [measured]
- RESULTS present: `RESULTS.md`. Header still [quoted] `RESULTS.md:1`: `# RESULTS — weight-journal 0.1.0 (task wlt-03)`. GitHub bytes identical to crates.io 0.1.2 tarball, including that 0.1.0 header. [measured]
- Verdict vocabulary: `VerifyError::{DigestMismatch, ChainBreak, SeqBreak, HeadMismatch}` (`src/journal.rs:48-65`); decode `InvalidRecord { index }` (`src/encoding.rs:52-55`). Adapter maps onto `verdict-log/run/v1` (`README.md:31`). RESULTS records `LaneDivergence` as a merge conflict name (`RESULTS.md:50`). No honest-core `ACCEPT`/`REFUSE-*` table. [quoted]
- Published count [quoted] `RESULTS.md:24`:

```
| 64-record encoding, **exhaustive** single-byte (every byte XOR 0x01) | 18,413 bytes | 18,413 | 0 | — (decode/verify rejection) |
```

  README.md:4-5 repeats `18,413 of 18,413`. RESULTS.md:25-26 separately records exact-index localization 64/64 `InvalidRecord` and 17/17 `DigestMismatch`. The exhaustive row itself does not claim exact-index localization.

---

## 8. verdict-weight

- Repo: https://github.com/SuperInstance/verdict-weight [measured]
- HEAD: `0e37bd05df13d26e4c640ee955447b276fa12aea` (`main`, committer 2026-12-30T16:42:24Z, message `CI: add GitHub Actions workflow (test + clippy + fmt)`). [measured]
- GitHub `Cargo.toml:3` `version = "0.1.1"`. crates.io `max_version` 0.1.1, updated 2026-12-30T13:53:05Z. Versions match. [measured]
- RESULTS present: `RESULTS.md`. Header still [quoted] `RESULTS.md:1`: `# RESULTS — verdict-weight 0.1.0`. GitHub bytes identical to crates.io 0.1.1 tarball, including that 0.1.0 header. RESULTS.md:6 still names reference `verdict-log` 0.1.3; live verdict-log is 0.1.4. [measured]
- Verdict vocabulary: `Outcome::{Accepted, Rejected(Vec<u32>), NoVerdict(WhyNoVerdict)}` (`src/run.rs:112-118`). Emitted status `pass` / `reject` / `no_verdict` (`src/run.rs:247-249`). `WhyNoVerdict`: `CoverageTooSmall`, `EvidenceMissing`, `UnsupportedConstruct`, `ResourceLimit`, `OperatorAbort`; `CoverageTooSmall` maps to published cause `resource_limit` (`src/run.rs:128-160`, README.md:115-117). [quoted]
- Published count [quoted] `RESULTS.md:24`:

```
| The 14 required core keys are always present | `gln-crates/stage3/verdict-log/schema/verdict-log.run.v1.schema.json:49` | [measured] 10 of 10 golden fixtures |
```

  README.md:6-8 quotes golden digest `26c9f388efaf5528a61361d281981aa385e0bc8b600ee23b69c773caf1631fa5` and 43 of 43 tests.

---

## 9. verdict-log

- Repo: https://github.com/SuperInstance/verdict-log [measured]
- HEAD: `294508375be03b21350830be6a2577e73be2084c` (`main`, committer 2026-12-30T16:41:57Z, message `CI: add GitHub Actions workflow (test + clippy + fmt)`). [measured]
- GitHub `Cargo.toml:18` `version = "0.1.4"`. crates.io `max_version` 0.1.4, updated 2026-12-30T14:55:11Z. Versions match. [measured]
- RESULTS present: `RESULTS.md`. Header [quoted] `RESULTS.md:1`: `# RESULTS — verdict-log (Stage-3 prototype)`. RESULTS.md:155 still prints CLI `verdict-log 0.1.0`. RESULTS.md:64 records 56 tests; GitHub README.md:53-54 says `cargo test` 60 tests. GitHub RESULTS and README bytes identical to crates.io 0.1.4 tarball. [measured]
- Verdict vocabulary: `Status::{Pass, Reject, NoVerdict, Pending, NotRun}` (`src/model.rs:21-32`); `Cause::{Capacity, VersionSkew, UnsupportedConstruct, ResourceLimit, BrokenInput, NotRun, OperatorAbort}` (`src/model.rs:85-104`); aggregate `Outcome::{Passed, Rejected, Incomplete}` (`src/aggregate.rs:26-33`). README.md:120-126 and 130-138 document the same strings. [quoted]
- Published count [quoted] `RESULTS.md:58`:

```
| Real 8-check table -> 5 pass / 1 pending / 2 no-verdict / 0 rejected; aggregate Outcome = Incomplete | matches exactly | [measured + proved] | `fixtures/verdict-log.sutherland-8check.jsonl`, golden tests |
```

  README.md:29 repeats `incomplete` with pass 5, reject 0, no_verdict 2, pending 1.

---

## Fetch notes

- crates.io API HTTP 200 for all nine names at 2026-12-31T04:21:40Z. [measured]
- GitHub root listings used for RESULTS presence; deadband-link recursive tree used to confirm RESULTS absence. [measured]
- Line numbers above are from the fetched GitHub HEAD files saved for this pass, except deadband-link 0.1.4 README/CHANGELOG/Cargo.toml, which are from the crates.io tarball.
- This note is one-lens evidence for a later blind re-run. It does not re-execute campaigns.
