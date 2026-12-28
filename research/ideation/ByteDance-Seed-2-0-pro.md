# Ideation panel — not run

**Status:** blocked on account balance, 2026-12-28.

The deepinfra key in `~/.minimax/config.yaml` (provider `provider-0c280f`) **authenticates
successfully**: `GET /v1/models` returns 167 models, including both `ByteDance/Seed-2.0-pro` and
`tencent/Hy4.1-flash`. A deliberately invalid key returns `401 invalid_api_key`, while the configured
key returns `402` — so the failure is balance, not credentials.

Both models answered a one-word probe immediately after the key was refreshed, then every subsequent
call — including the identical minimal probe — returned:

```
HTTP 402  {"error":{"message":"You need positive balance to do inference.
           Please add balance manually or setup top-up"}}
```

A sweep across prompt sizes (300–4000 chars) and output sizes (16–9000 tokens) failed at every point,
so this is not a request-size or pre-authorisation ceiling.

**To run the panel:** add balance to the account behind that key, then re-run against
`research/ideation/prompt-v2.md`. No code change is required. No substitute model was used.