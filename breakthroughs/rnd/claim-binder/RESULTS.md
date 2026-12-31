# claim-binder — RESULTS (asked vs made)

Lane: `claim-binder` DESIGN + PROTOTYPE · Date: 2026-12-30 AKST · rustc/cargo 1.99.1, Python 3.14.4.
Labels: `[measured]` run this session · `[proved:file]` read in a cited file · `[design]` not built.

## Asked vs made

| asked | made | evidence |
|---|---|---|
| Read SUBSTRATE-M4 §3; re-verify `claim-binder` free via crates.io API | **Done.** `claim-binder` → HTTP **404** (free); `claim-ledger` 0.3.0 not-ours | `[measured]` curl with UA |
| Read honest-core 0.1.1 / verdict-log 0.1.4 / claim-surface 0.1.6 / evidence-graph brief; decide reuse-vs-extend WITH reasons | **Done.** Reuse refusal vocab + provenance ladder + Cert-as-band; extend via ClaimVerdict mapped to honest-core 0.2 (U3). Two strains registered (evidence-on-Supported; drift≠CouldNotLook) | DESIGN §5.1; `scout-a/repos/honest-core/src/{cert,verdict}.rs`, `verdict-log/src/model.rs`, `claim-surface/README.md` `[proved:file]` |
| §1 algebra: support not-truth, decidable conditions, monotonicity, Bounded vs Supported vs Unsupported | **Done.** 6 decidable conditions; support defeasible (monotone only on consistent extensions); 3 Unsupported causes kept distinct | DESIGN §1 |
| 6 worked examples from our own ledger (tamper number, enclosure census + vacuity, engine-drift REAL verdict, [from-memory] Farouki, REFUSE-INCONSISTENT, a demotion candidate) | **Done.** All six bound to real refs; the demotion is measured, not hypothetical | DESIGN §1.5; bindings.jsonl |
| §2 wire format: claim ref, class enum, reproduction command, artifact digests, verifier pins, expiry; canonical encoding + digest verifiable by claim-surface-style tooling | **Done.** `claim-binder/bind/v1` JSONL, recursive key-sort canonical, SHA-256 surface; checker verifies its own encoding (0 non-canonical) + 7/7 artifact pins | DESIGN §2; binder_check.py `[measured]` |
| §3 prototype: stdlib binder-checker + load-time kill (no-handle → refuse) + re-verify driver running up to 5 REAL reproduction commands | **Done.** 6 real re-derivations + census + 2 bonus suites; kill verified by negative control (exit 1) | DESIGN §3; runs/ `[measured]` |
| §3 re-verification table: claim, command, expected, ACTUAL, verdict | **Done.** 12-row table; any failure-to-re-derive reported as headline | DESIGN §3.1 |
| Demotion candidate(s) found in our own docs | **Done.** VERIFY.md "46"→55; PUBLICATIONS "53/55"→55/57; "45 authoritative" superseded; PHASE2 "REAL=0" stale | DESIGN §4 `[measured]` |
| Crate-vs-grammar decision memo: what NOT to bake in | **Done.** Grammar+checker first; crate after U1+U3; five premature-unification traps named | DESIGN §5 |
| Return path set + re-verification table + 8 findings | **Done.** Below | this file |

## Re-verification summary `[measured]`

Final driver run (`reverify.py bindings.jsonl`, 14 records): **Supported 8 · Bounded 1 · Refused 1 · Unsupported 4.**

Re-derived exactly from published bytes / frozen inputs:
1. weight-journal **18,413/18,413** tamper, fixture `8bc9e6b8…` (tarball `82378ca8…`).
2. interval-core **2,634** conformance ops / **5,000** property rounds, **0** violations (tarball `a79aca16…`).
3. udg-verifier **G418 byte-identical** (87,153→2,072 pairs) + **100,000/100,000** mutation rejection, 0 false accepts (tarball `0b3c51d2…`).
4. camel dev tree **`6acd927778a1…aa6ea0d`** (481-file sha256sum-line fold).
5. pose-band **46,261** violators / **0** accepted / **15,588** conservative refusals (29.0%), clean:true, exit 0 (seed `0x504f534542414e44`).
6. engine-drift **REAL ACCEPT** bounded-agreement band 128 / max 88 / clock2 [-1,1]; unbounded REFUSE-UNCERTIFIED-CLAIM; design REFUSE-BUDGET (BVH `a6d71b2b…`).
Bonus suites: motion-replay-cert 40 tests (REFUSE-INCONSISTENT + forged-verdict reverify), bvh-canon 33 tests (fixed point).

Not re-derived here (honest): clipspan containment campaign → **Unsupported(could-not-look)** (mpmath absent); bvh-canon licensed-corpus/110k-mutant campaign needs network fetch.
Demotions (handle ran, value drifted): VERIFY.md 46→**55**; PUBLICATIONS 53→**55** crates (57 artifacts w/ PyPI).
No-handle: Farouki s-t-inversion → **Unsupported(no-handle)**.

## The 8 findings

1. **Name free, re-verified.** `claim-binder` HTTP 404 this session; `claim-ledger` 0.3.0 is another owner's — do not use. `[measured]`
2. **The fleet's documented stranger-loop does not run the suite.** `docs/VERIFY.md`'s `cargo new --lib check-$c && cargo add $c && cargo test` runs only the *wrapper's* `it_works` (1 test), not the dependency's suite — `cargo test` never runs a dependency's tests. The real reproduction handle is the **registry tarball's own suite** (`static.crates.io/crates/<n>/<n>-<v>.crate` → extract → `cargo test`). Measured: the wrapper run printed `running 1 test … it_works`. This is a buildability check masquerading as a claim-check; the binder's handles use the tarball path. `[measured]`
3. **The digest path works — six published numbers re-derive.** weight-journal 18,413; interval-core 2,634/5,000; udg G418+100k; camel `6acd9277…`; pose-band 46,261/15,588; engine-drift REAL ACCEPT. The N3 kill ("reproduce a published digest from published bytes for ≥3 artifacts") is met twice over. `[measured]`
4. **Two tree-digest folds coexist; the published description under-determines the bytes.** camel P2 uses `"<sha256>  <relpath>\n"` line-sorted over 481 files (incl `manifest.tsv`); MAV2 uses `"<relpath>\n<sha256>\n"` path-sorted. Same corpus, different digests (`6acd9277…` vs `cb37dd52…`). The binder pins the fold **as data**. This is D3 ("digest shape unsettled") made concrete. `[measured]`
5. **Census drift is real and measurable.** VERIFY.md "46 published" → **55** crates.io live; PUBLICATIONS "53 crates / 55 artifacts" → its own table has **55 crate rows / 57 artifacts** (prose omits `lexer-conformance-corpus` + `packaging-hygiene-lint`); the "45 authoritative" note is superseded in-file. Every count claim needs a counting rule + as-of epoch + a re-runnable handle. `[measured]`
6. **The engine-drift spike landed; "REAL=0" is now stale.** `breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md` produced **12 REAL verdicts** (first `Provenance::REAL`), re-derived here from frozen inputs. PHASE2's "REAL agreement reports = 0" is an *upward* drift the binder also catches. One real handle exercises Supported (bounded-agreement), Bounded (bit-identical overclaim → band 128), and Refused (unbounded overclaim → REFUSE-UNCERTIFIED-CLAIM) at once. `[measured]`
7. **honest-core 0.1.1 cannot carry the binder's verdicts without strain.** `Accept` cannot carry evidence (Supported{artifacts,receipts}/Bounded{band} need it), and **drift ≠ CouldNotLook** has no code (CouldNotLook = "could not look"; drift = "looked and it differs"). Reuse the closed refusal vocab + provenance ladder + Cert-as-band; extend via a ClaimVerdict envelope mapped onto honest-core 0.2 (U3); register the two strains; **do not fork a private enum**. `[proved:file]` + `[design]`
8. **The kill works and the negative is exercised — verifier, not linker.** A handle-less `binding` FAILS TO LOAD (`REFUSE-MALFORMED`, exit 1); `--allow-unsupported` loads it as Unsupported. The corpus yields Supported 8 / Bounded 1 / Refused 1 / Unsupported 4, so the binder cannot "only ever say Supported". Farouki is Unsupported(no-handle); clipspan is Unsupported(could-not-look) — both honest, neither hidden. `[measured]`

## Honest limits / remaining risks

- **Support ≠ truth.** A well-supported claim can still be wrong about the world (a truncated-ODE certificate is not a PDE theorem). The binder promises only: *the agent cannot be wrong without saying so.*
- **Two campaigns not re-run here:** clipspan (mpmath absent) and bvh-canon's licensed-corpus/110k-mutant fetch. Reported as could-not-look / not-run, never as pass.
- **The 21/21 REFUSE-INCONSISTENT count** is ledger-grade (RESULTS-L3); the published suite re-derives the refusal *behavior* (incl. forged-verdict reverify), not the exact 21 count.
- **Prototype, not a crate.** No publish, no git push, no other lane's files edited. Heavy cargo work lives in gitignored `.scratch/claim-binder/`; evidence logs are copied into `runs/logs/`.
- **Crate promotion blocked on U1+U3** (band-algebra, honest-core 0.2). The design deliberately bakes in neither a single digest wire, nor one band semantics, nor a frozen class enum, nor a cargo-only execution model, nor truth judgment.

## Path set

- `.research-cache/vision/claim-binder/DESIGN.md`
- `.research-cache/vision/claim-binder/RESULTS.md`
- `.research-cache/vision/claim-binder/prototype/{binder_check.py, reverify.py, run-suite.sh, run-drift.sh, census.py, bindings.jsonl, README.md}`
- `.research-cache/vision/claim-binder/runs/{verdicts.jsonl, run-log.jsonl, logs/}`
