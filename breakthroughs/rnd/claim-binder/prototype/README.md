# claim-binder prototype (stdlib only)

A grammar + checker, **not a crate**. Judges support, not truth. See `../DESIGN.md`.

## Files
- `binder_check.py` — load-time kill + canonical-encoding + artifact-digest checker.
- `reverify.py` — re-verification driver; four-way ClaimVerdict; emits verdict-log/run/v1 rows.
- `run-suite.sh` — handle: fetch a published crate tarball, pin its sha256, run its OWN suite.
- `run-drift.sh` — handle: re-derive the REAL engine-drift verdicts from frozen inputs.
- `census.py` — handle: sweep ledger names against crates.io (re-runnable).
- `bindings.jsonl` — 14-record binder corpus (canonical `claim-binder/bind/v1`).

## Run
```sh
# load + kill rule (a handle-less binding fails to load, exit 1)
python3 binder_check.py load bindings.jsonl
python3 binder_check.py digests bindings.jsonl
# negative control: kill fires
printf '%s\n' '{"schema":"claim-binder/bind/v1","id":"x","record":"binding","claim":{"text":"x","ref":"f:1","class":"citation","provenance":"DRAWN"},"handle":{"kind":"none"},"expiry":{"policy":"manual","max_age_days":0,"epoch":"2026-12-30T00:00:00Z"}}' > /tmp/bad.jsonl
python3 binder_check.py load /tmp/bad.jsonl            # exit 1 REFUSE-MALFORMED
python3 binder_check.py load /tmp/bad.jsonl --allow-unsupported  # exit 0, Unsupported
# re-verify (runs real handles; writes ../runs/verdicts.jsonl + run-log.jsonl)
python3 reverify.py bindings.jsonl
python3 reverify.py bindings.jsonl --only pose-band-46261   # single binding
```

Heavy cargo work caches under gitignored `.scratch/claim-binder/repro/`. Requires rustc/cargo
(for crate suites + the pose-band campaign + drift-harness) and network for first tarball fetch.
mpmath is needed only for the clipspan handle (absent here → honest could-not-look).
