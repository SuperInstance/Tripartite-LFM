# ADR-002: unverified answers ship as OPEN

Date: 2026-12-30
Status: accepted for the reference harness

## Context

The estate's engines ship the Logos output when a mind does not reach a verdict.
Only a veto blocks. The open question was whether the compiled model should
reproduce that, or do something stricter.

## Decision

An answer whose goal was not checked ships with verdict OPEN. It is not labeled
PASS. OPEN means no priors or no check, and it is distinct from low confidence.
A caller that requires PASS must treat OPEN as not yet accepted.

## Consequences

The harness can still be useful before Logos has a checker for every prompt.
It cannot report a verification it did not perform.
