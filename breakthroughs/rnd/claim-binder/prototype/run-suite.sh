#!/bin/bash
# claim-binder reproduction handle: run a published crate's OWN suite from its
# registry tarball (not a wrapper). Pins the tarball sha256, extracts, cargo test.
# usage: run-suite.sh <name> <version> [expected_tarball_sha256]
set -u
name="$1"; ver="$2"; want="${3:-}"
ROOT="${CB_REPRO_ROOT:-/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro}"
UA='claim-binder-reverify/0.0 (fleet self-audit research)'
mkdir -p "$ROOT/logs"; cd "$ROOT"
d="$name-$ver"; mkdir -p "$d"; cd "$d"
if [ ! -f "$name-$ver.crate" ]; then
  curl -sL -A "$UA" -o "$name-$ver.crate" "https://static.crates.io/crates/$name/$name-$ver.crate" || { echo "FETCH-FAILED"; exit 3; }
fi
got=$(sha256sum "$name-$ver.crate" | cut -d' ' -f1)
echo "tarball sha256: $got"
if [ -n "$want" ] && [ "$got" != "$want" ]; then echo "TARBALL-DIGEST-DRIFT want=$want got=$got"; exit 4; fi
[ -d "$name-$ver" ] || tar xzf "$name-$ver.crate" || { echo "EXTRACT-FAILED"; exit 3; }
cd "$name-$ver"
cargo test --quiet -- --nocapture 2>&1
echo "SUITE_EXIT:$?"
