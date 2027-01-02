# Verifying our results without any of our machines

Every headline number this project reports was produced by a script that re-runs on a stock
laptop. Nothing here needs a GPU, an API key, network access beyond `cargo`/`pip` fetching the
published packages, or any of our hardware. If a command below disagrees with a published number,
that is a bug in this file or in us, and we want to hear about it.

## Rust crates (live list in docs/PUBLICATIONS.md; all MIT OR Apache-2.0)

The loop below is a subset of the published crates, kept because each name in it has a pinned suite.

Each crate's own test suite *is* the claim-check. From any empty directory:

```bash
for c in bvh-canon pose-band-cert motion-replay-cert camel camel-exact camel-cam-core camel-codec \
         camel-guard weight-journal tensor-region-merge fidelity-cert verdict-weight \
         determinism-harness weight-lattice manifest-audit-verifier weight-audit-kit \
         interval-core exact-units continued-fractions bare-lattice deadband-link \
         deterministic-transcendental lexer-conformance-corpus plato-room-core ternary-engine-q32; do
  v=$(curl -s "https://crates.io/api/v1/crates/$c" | python3 -c 'import json,sys;print(json.load(sys.stdin)["crate"]["newest_version"])')
  curl -sL "https://static.crates.io/crates/$c/$c-$v.crate" | tar xz
  (cd "$c-$v" && cargo test --release 2>&1 | grep -E 'test result' | tail -8)
done
```

*A correction from 2026-12-30:* an earlier version of this file used
`cargo new + cargo add + cargo test`. That loop does NOT run the dependency's
tests — it runs the new wrapper's single `it_works` and passes no matter what.
It was a buildability check masquerading as a claim-check, and a reader caught
it. The tarball procedure above is the real handle: the published `.crate`
file ships its own `tests/`, and those suites are the claims.

Key suites and what each one proves (expected pass counts are pinned in each repo's CI):

| crate | test suite proves |
|---|---|
| `weight-journal` | 18,413 of 18,413 deliberate tamper edits are localized to the first wrong line |
| `determinism-harness` | 180,000 seeded replays with zero digest drift; 30,000/30,000 injected faults localized |
| `fidelity-cert` | every interval enclosure over 3.2M quantized elements contains the true value |
| `tensor-region-merge` | the 10,000-law scenario sweep has zero silent-conflict violations |
| `camel` (+`-guard`, `-codec`) | conformance corpus: 720+240 fixtures, zero oracle disagreements; the guard crate's exhaustive 252-interleaving proof finds zero torn snapshots |
| `bvh-canon` | canonical-form digests stable across parse/encode/parse; the independent Python oracle (in `tools/`) agrees on every fixture |
| `pose-band-cert` | 100,000-case adversarial campaign: 46,261 out-of-band edits, zero accepted certificates |
| `ternary-engine-q32` | every op reproduces the ARMv8-M (Cortex-M33) reference semantics it mirrors |

For the exact pinned digests, each repo publishes MAV2 manifests where applicable
(`manifest-audit-verifier` verifies them offline; the corpus tree digest for the camel fixtures
starts `6acd9277`).

## Python packages (2 published on PyPI)

```bash
python3 -m venv v && . v/bin/activate && pip install adoption-gate determinism-cert pytest
pytest --pyargs adoption-gate determinism_cert   # suites ship inside the wheels
adoption-gate demo --negative-control            # must exit nonzero: the gate must FAIL a bad change
```

## Reference harness (this repository, stdlib only)

```bash
python3 -m tripartite doctor --idle
python3 -m unittest tests.test_harness -v
python3 -m pytest -q tests/test_harness.py
python3 -m unittest tests.test_ablation -v
python3 -m tripartite probe
python3 -m tripartite verify
python3 -m tripartite ablate --out /tmp/ablation-receipt-skeleton.json
```

The unit tests check the witness chain, the fuel debit, the forecast scores, the
arbitration order, and the rule that Pathos cannot change content. They do not
call a model. `python3 -m tripartite doctor --idle` is the read-only preflight:
it does not bind 8791 or 8792 and it does not generate. A live request needs the
trunk in [RUN.md](RUN.md). The sealed private-state ablation has not been run.
`python3 -m tripartite ablate` reads the pre-registration, writes a receipt
skeleton, and exits because trained private state is absent. A harness play-test
receipt cannot be loaded as an ablation arm.

## Harness scripts (repo-tracked, stdlib only)

The camel study harnesses live in this repository and re-run end to end:

- `camel/tools/gen_pairs.py` + `gen_d1_fixtures.py` — regenerate the fixture corpus from the
  pinned seeds; tree digests must match `camel/fixtures/*/manifest.tsv`.
- `camel/tools/fuzz_diff.py` — the differential campaign between the Rust kernel and the Python
  oracle that found the convex fast-path bug (100/50,000 disagreements at the old guard; write-up
  in `research/nightshift/camel-fuzz-bug.md`). Re-run it against `camel` 0.1.3 from crates.io: 0.
- `camel/tools/eval_harness.py` (`freeze` / `run` / `check`) — the P7 frozen-protocol harness.
  Its headline result is a negative: the T3 latency gate FAILS (median 76.2 us vs the 50 us
  threshold, p99 125.1 vs 100) and the threshold was never re-tuned. Re-running it on your machine
  should reproduce the verdict, not the microseconds.

## Reading the evidence labels

Every claim in our READMEs and result files carries one of:
`[proved]` (checked by a script in this repo or a proof inside a test), `[measured]` (a number from
a re-runnable run), `[design]` (specified, not yet built), `[inferred]` (reasoned from the above),
`[unverified]` (stated so nobody mistakes silence for safety). A claim that cannot be traced to a
label + artifact is a defect: open an issue on the crate's repository and we will fix the claim,
not the label.

## What we deliberately do not claim

No live-engine animation determinism (pose-band-cert certifies agreement *within a declared
band*); no compression victory (camel-codec publishes its negative: median 0.923x vs the 5x
reference); no security model against a digest-recomputing adversary; no hardware-in-the-loop
results — the UNO Q / Cortex-M lane will be reported separately from that machine when it runs.

## Needing our environment?

If a check fails on your machine, include: OS, `rustc --version`, `python3 --version`, and the
exact command. Known environment-dependent items are listed in `docs/OPEN-QUESTIONS.md` (one
example: rustc 1.99.1 miscompiles a signed saturating_sub clamp we avoided and documented).

## Fleet-wide bug-class sweep (2026-12-30): a loud zero

After fixing a genuine soundness bug in `root-lattices` 0.1.2 (lattice membership decided
from a float running sum, silent above 2^53), we swept **every published crate** for siblings
of that bug class: float accumulation/sum feeding an integer-exact decision, float equality
after arithmetic, f64 in a certified surface, usize in a wire struct, running products.

Result [measured]: **58 packages, 405 Rust files / 125,795 lines + 52 Python files, 1,619 raw
hits, ~60 decision sites reviewed individually — ZERO unsound siblings.** The class is
contained to root-lattices 0.1.2, whose 0.1.3 fix is verified in the published tarball. Eight
crates carry no f64 in src at all. The full reproducible scan (scripts + per-crate table + a
runnable boundary probe) is in `breakthroughs/rnd/night-reverify/`. Two bounded BORDERLINE
findings are documented there (phi-lattice window-boundary doc claim, eisenstein snap ulp
margin); neither corrupts an integer-exact decision. A negative result is a result: re-run the
scripts against the published tarballs to reproduce the zero.
