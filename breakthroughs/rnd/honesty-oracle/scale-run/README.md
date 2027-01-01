# Scale-run receipts

These files are the live-estate scale run for honesty-oracle 0.1.0.
The oracle was not retuned after the scores.

- `universe-ledger-names.txt` — 91 unique crates.io names from
  `docs/PUBLICATIONS.md` at freeze. `e-process` was absent and was added,
  for 92 scored crates.
- `pass1-cratesio-html-SUMMARY.json` — crates.io README HTML, frozen
  `--scale` rules. Flagged 12/92, clean 79/92, unknown 1/92.
- `pass2-github-markdown-SUMMARY.json` — GitHub markdown READMEs, same
  frozen rules. Flagged 35/92, clean 54/92, unknown 3/92.
- `pass2-github-retry-SUMMARY.json` — disclosed retry of witness-receipt
  and relay-receipt after crates.io `repository` was empty. Both Flagged
  G1. Pass-2 headline numbers stay 35/92, 54/92, 3/92.
- `pass1-flagged.md` / `pass2-flagged.md` — exact citations.

Fetched README bodies stay in `/home/proart/tmp/honesty-oracle-scale-20270101/`
and `/home/proart/tmp/honesty-oracle-scale-github-20270101/`. This
directory is excluded from the crates.io package.
