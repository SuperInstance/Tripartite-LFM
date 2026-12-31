# honesty-oracle (bounded prototype)

Continuous conformance oracle for published crate claims. gitpp-oracle
pattern: append-only ledger, fails closed, ledger must grow.

Walks a frozen quilt-atlas snapshot, compiles each crate's README into
CVL1, runs `constraint-vacuity-lint` 0.1.0, runs the two-number companion
check against RESULTS.md / REGIME-TABLE.md, writes one receipt per crate.

See `DESIGN.md`, `PRE-REGISTRATION.md`, `RESULTS.md`.

```
export TMPDIR=/home/proart/tmp
export CARGO_TARGET_DIR=/home/proart/tmp/honesty-lint-harness-target
(cd lint-harness && cargo build --release --locked)
python3 oracle.py run
python3 oracle.py ledger
python3 oracle.py assert 0
```

Not published. Root gates.
