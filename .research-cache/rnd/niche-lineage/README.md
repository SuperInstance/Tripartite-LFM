# niche-lineage

Bounded prototype of the rooms v2 N3/N4 spine: a niche is a receipt-chain context; recognition density is a fold over recognition receipts; sedimentation is a policy-chain-gated compression triggered when density crosses a pre-registered threshold.

This crate is unpublished. Root gates and publishes.

## Frozen kill

- A voice recognized by **1** seed must **not** sediment.
- A voice recognized by **5** distinct seeds in **3** niches **must** sediment.

See `PRE-REGISTRATION.md` (sha256 `850953ea8e40986305df84743aeea4f09ae8b7ad819cf49fd622e9f0af4d5560`).

## Composition (pinned)

- `receipt-ledger` `=0.1.0`
- `origin-receipt` `=0.1.0`
- `relay-receipt` `=0.1.1`
- `policy-chain` `=0.1.0`
- `budget-meter` `=0.1.0`

Zero third-party dependencies. `#![forbid(unsafe_code)]`. MSRV 1.70.

## Run

```
TMPDIR=/home/proart/tmp cargo test
TMPDIR=/home/proart/tmp cargo +1.70.0 test
```
