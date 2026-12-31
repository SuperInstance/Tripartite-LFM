# Changelog

## 0.1.0 (2026-12-31)

First extraction of the cert-telemetry cert-row convention.

- Typed telemetry rows: `index`, `value`, `status`, `pad`, 12-byte wire form.
- Typed certificate rows for the six spike layouts, with the closed verdict vocabulary.
- Canonical JSON export with sorted keys.
- SHA-256 seal of the canonical JSON.
- Verifier that re-derives the seal and refuses malformed rows and digest mismatches.
- `publish = false`. Root gates and publishes.
