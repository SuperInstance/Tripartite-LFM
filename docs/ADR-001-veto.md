# ADR-001: the veto is external

Date: 2026-12-30
Status: accepted for the reference harness

## Context

`synesis` puts the veto in Ethos. `sunset-ecosystem` puts it in Logos. Vision §7
already says the Synthesizer may not override the veto, and §9 says veto
enforcement stays external. The open question was which mind holds it.

## Decision

No mind holds the veto. The veto is an external input to arbitration. Ethos can
refuse on hardware feasibility. Logos can fail a declared check. Neither refusal
is the veto.

## Consequences

A mind cannot veto the other two from inside the system being judged. The
operator, or a later deterministic policy document, is the only veto holder.
