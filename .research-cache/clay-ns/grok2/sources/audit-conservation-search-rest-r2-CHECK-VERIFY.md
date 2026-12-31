# audit-conservation-search-rest-r2-CHECK-VERIFY

Access UTC: 2026-12-31T05:56Z. Parent re-read of `audit-conservation-search-rest-r2-CHECK.md` against `conservation-search-rest/` and `conservation-search-remain/census.json`. The r2 note and the check were left unchanged. The r2 note sha256 is still `fa233c6b5e2cd7c08353f9decd4c1fdc925131ac1c19d22f1ca5ffc495db335b`. No git, clone, cargo test, or new HTTP fetch. Claim-binder design files were not read. One-lens evidence, not a Clay verdict.

## Matched `[measured]`

- `census.json` records `live_item_count` 205, `live_unique_count` 205, `remaining_count` 125, `covered` length 80, and `saved_204_list_existed` false. The check's 204-versus-205 and remaining-124-versus-125 disagreements stay unsmoothed.
- `conservation-law` `src/law.rs:97-98` is `residual` returning `self.total - self.component_sum()`. Lines 92-93 are the `check` tolerance test.
- `si-conservation-wasm` `src/conservation.rs:22-24` `check` returns `true` with the construction comment.
- `conservation-tension` `gradient.py:73` is the Stokes' theorem analog comment.
- `conservation-composer` `README.md:194` is the heat-spectral parabolic-PDE pointer.
- The check's conservation-cli cite disagreement holds: lines 260-270 open `conservation_identity` and compute `H(x)`; gamma, eta, and C are assigned at lines 289-297.

## Disagreement left unsmoothed

The check line 21 says landed `.status` files are 715 HTTP 200 and 146 HTTP 404. A recount of every `*.status` file under `conservation-search-rest/` at this verify finds **864** files: **718** contain `200` and **146** contain `404`. No status file has an mtime after the check clock `2026-12-31T05:52:05Z`. The 146 figure matches. The 715 figure does not match the current tree, and it also does not match 718.

The earlier committed recount `CONSERVATION-REST-SOURCE-RECOUNT.md` used the 864 = 718 + 146 census. This verify does not edit that recount or the r2 check.

## Commit-safe

**no** for treating the check's status-file census as matched. The r2 note itself was not re-opened line by line in this verify beyond the sha256 and the cites named above. The 204/205 disagreement stays on the check. The 715-versus-718 status disagreement stays on this verify.
