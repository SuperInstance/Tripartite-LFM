# SPIKE-RESULTS — L6 `umpdelta` (runner motion-L6-umpdelta)

Date 2026-12-30 AKST. Spike verdict artifact — **not a crate**, `publish = false`, no git.
Scope: this directory only. Stdlib Python first (`umpdelta.py` + `test_umpdelta.py`),
then the 1-file Rust translation (`rust/src/lib.rs`, zero-dep, `cargo test` only gate).

## Verdict: **HOLD** — arithmetic survives all three pre-registered kills; keep the option
alive, do **not** commit a crate. The numbers fold into pose-band-cert's wire annex as a
UMP column (the pre-registered fold path, PHASE2.md §2.5). Reasoning in the strategic note.

## The spike question

Can a pose-band-cert-style tolerance-band stream be carried as MIDI 2.0 UMP such that
(a) JR 32 µs stamp wrap arithmetic is correct over windows >> 2.097 s, (b) a 3-packet pose
update round-trips losslessly with bands preserved as data, (c) the DIN-restricted ledger
matches MIDI-BUDGET.md's pre-registered regime? **Yes to all three — measured below.**

Pre-registered kills (PHASE2.md §2.5, frozen from IDEATION-GROK idea 4):
- K1: JR wrap yields a negative t-minus deadline without unwrap
- K2: 64-bit CV + JR round-trip loses the delta
- K3: ledger accepts > 3,125 B/s under the restrict flag

## Results table

| # | kill | tests | result |
|---|------|-------|--------|
| (a) | K1 negative deadline from JR 16-bit wrap (~2.097 s) | a1 modular delta exact over 60 s / 28.6 wraps (600 stamps, 0 errors); a2 naive signed-16 counterexample reproduced: **-18,661** for a message 1.5 s in the future, **600/600 false-overdue** at scale; a3 absolute-tick reconstruction exact with the spec-mandated ≤250 ms JR Clock heartbeat (600 stamps); a4 scheduler delivers **600/600 on time** across wraps | **PASS — kill disproved.** Unwrap (u16 modular arithmetic + JR Clock epoch tracking) removes the negative deadline entirely; the naive variant reproduces the exact failure the kill names |
| (b) | K2 round-trip loses the delta | b1/b2: **13,460 cases** (boundary battery × 2 carriers) — carrier A = JR Timestamp + MT 0x4 CC, carrier B = JR Timestamp + MT 0x3 8-byte data message — **0 losses**, band ε_q recovered exactly every time; b3 packet structure matches the cited crate test vectors, malformed inputs refused; b4 ticks 65535 → 0 preserved, delta across wrap = 1 | **PASS — kill disproved.** 3 packets = 12 wire bytes per pose update, bit-exact round-trip, bands as data |
| (c) | K3 ledger accepts > 3,125 B/s under restrict | c1 regime match exact: 31,250/10 = 3,125 B/s; 8 B/msg → **390 CV/s** (390×8 = 3,120 ≤ 3,125 < 391×8 = 3,128); all-in 3-packet accounting (12 B) → **260 updates/s** (260×12 = 3,120 < 3,132); c2 390 FIT / 391 OVER / **500 refused** (4,000 B/s); c3 deadband column: busy regime all OVER (max 5.7× reduction), calm regime **3 of 4 bands FIT** (1,908 / 972 / 360 B/s) | **PASS — kill disproved.** Ledger refuses every stream over 3,125 B/s; the ~390 CV/s ceiling matches MIDI-BUDGET.md's regime exactly |

Validation actually run: `python3 umpdelta.py` (self-check OK) · `python3 test_umpdelta.py`
(**11/11 passed**) · `cd rust && cargo test` (**7 passed; 0 failed**, zero deps, `no_std`).

## Six findings

1. **JR is spec-real and exactly as pre-registered.** M2-104-UM v1.1.2 §7.2.2.1/.2 (pp.
   43-44): JR Clock and JR Timestamp carry "a 16-bit time value in clock ticks of 1/31250
   of one second (32 µsec)"; the value is "expected to wrap around every 2.09712 seconds";
   the Sender "shall send a JR Clock message at least once every 250 milliseconds"; time is
   "monotonically increasing except when it wraps". The kill condition is a real property of
   the spec — and the spec's own answer to it is the fix: the ≤250 ms heartbeat bounds the
   ambiguity window, which is what the epoch tracking in this spike implements.

2. **The spec's own wrap number is a typo.** §7.2.2.1 says "2.09712 seconds"; the exact
   value is 65,536 × 32 µs = **2.097152 s** (digit transposition in M2-104-UM v1.1.2). The
   pre-registered "~2.097 s" is right. Any future doc must cite 2.097152 s, not the spec's
   prose number. [measured: refs/M2-104-UM-text.txt line ~21762 region]

3. **The K1 counterexample is real, and the fix is one line.** A naive signed-16 reading of
   the stamp difference reports a negative deadline for *any* lookahead past the half-wrap
   (32,767 ticks = 1.048576 s) — measured -18,661 for a 1.5 s future message, and 100% of
   600 scheduled messages falsely "overdue" at scale. Unsigned wrapping subtraction
   (`later.wrapping_sub(earlier)` in Rust; `(a - b) & 0xFFFF` in Python) plus epoch tracking
   is exact over 28+ wraps. Crate-feasibility proven twice: Python 11/11, Rust 7/7, zero-dep.

4. **The 3-packet pose update is real and round-trips bit-exact with bands as data.** Wire
   form: JR Timestamp packet (MT 0x0 Utility, opcode 0b0010, `0x0020_0000 | tick16`) + a
   2-packet message. Carrier A uses MT 0x4 MIDI 2.0 Control Change — the "32-bit CC":
   joint = channel nibble, band-ladder index = control u7, 32-bit `control_change_data` =
   [16-bit normalized Q16 value][16-bit seq]. The declared band ladder {0, 1/8, 1/4, 1/2}
   → ε_q {0, 8192, 16384, 32768} (pose-band-cert SPEC §5: ε_q = eps × 2^16) is recovered
   **exactly** — "bands are data" survives the wire (SPEC §3). Carrier B (MT 0x3 8-byte data
   message, the "SysEx8-style framing" of PHASE2 item iv) also round-trips; its payload bit
   placement is a spike convention [design], header fields code-verified. 13,460 cases,
   0 losses, both carriers.

5. **The DIN-restrict ledger matches the pre-registered numbers exactly — with one honest
   caveat.** 31,250 bit/s ÷ 10 bit/byte = 3,125 B/s; 8 B/msg → floor 390 CV/s;
   391×8 = 3,128 > 3,125 refuses; the ledger rejects a 500 CV/s stream (K3 holds). The
   "Restrict bandwidth to 31.25Kbps" declaration is spec-real: Function Block Info "MIDI
   1.0" field 0x02 [spec §7.1.8, p. 40]. Caveat 1: **state which accounting the annex uses**
   — CV-only (8 B/msg → 390/s) vs all-in 3-packet (12 B/update → 260/s) differ by 33%.
   Caveat 2: the restrict ledger is a *budget model* (the SYNTHESIS addendum's "worst-case
   sanity bound"), not a claim that UMP packets physically ride a 31.25 kbps DIN wire.

6. **Deadband feasibility on the UMP wire reproduces MIDI-BUDGET §2's shape.** Synthetic
   16-joint 100 Hz streams [design]: busy regime — reduction only 1.0-5.7×, every band OVER
   (even eps = 1/2 stays at 3,348 B/s); calm regime — 10.0× / 19.6× / 52.1× reduction, 3 of
   4 bands FIT. Feasibility = f(band, motion energy), not f(rig size) — L2's measured finding
   transposed onto the MIDI 2.0 wire, and the UMP column is ready to fold into pose-band-cert's
   wire annex (which owns the real-corpus measurements; this spike ran no ACCAD fixtures).

## Strategic note — is UMP carriage worth a real crate now?

**No. Hold; fold, don't fork.**
- **No named consumer.** PHASE2 P2-B already froze this: WebMIDI still speaks MIDI 1.0 bytes
  [scout-b]; the estate has no MIDI transport at all [scout-a]; MIDI-BUDGET §3 concluded "the
  certificate layer remains the product either way". A crate with no consumer is the
  consumerless-museum pattern PHASE2 §4 Risk 3 names.
- **The ecosystem already exists.** TRENDING-WAVE-1 bucket 4: libremidi, ni-midi2, bl-midi2-rs
  (`midi2` crate), uapmd, sauloverissimo/midi2, AirMidi. If a consumer ever appears, the move
  is to **wrap bl-midi2-rs** (no_std, code-verified UMP constants — this spike cited its test
  vectors directly), not to own a codec. Grok's original idea 4 said exactly "wrap
  midi2/zmidi-ump".
- **The only novel code here is ~20 lines** of wrap-safe deadline arithmetic — an annex
  section, not a crate. Everything else is existing spec + existing crates.
- **Consistency:** SYNTHESIS killed the standalone MIDI *encoder* (MIDI 1.0 arithmetic, 0/3
  lenses); this spike tested the MIDI 2.0 *variant* — it survives arithmetically (all three
  kills disproved) but dies strategically for the same root cause (no consumer). The verdict
  is coherent across both.
- **Reconsider trigger:** a named consumer (e.g., a Windows MIDI Services device wanting
  certified pose edits over UMP) → ship a thin carriage module wrapping bl-midi2-rs with this
  spike's arithmetic + format. Until then: the UMP column goes into pose-band-cert's wire
  annex, per the pre-registered fold.

## Evidence and tooling inventory (all under this directory)

| path | what |
|---|---|
| `refs/M2-104-UM_v1-1-2.pdf` | primary spec, 4.94 MB, fetched 2026-12-30 from the AMEI mirror (the URL grok cited in IDEATION-GROK) |
| `refs/M2-104-UM-text.txt` | 552 KB text extract (tools/extract_pdf_v3.py — object-walker + TJ reconstruction; the PDF's fonts kern-split every word, so naive ASCII grep finds nothing) |
| `refs/M2-104-UM-extract-front.txt` | 100 KB front-section extract from the page reader (Table 4, §4 JR prose) |
| `tools/extract_pdf_v3.py`, `tools/walk_pdf_objects.py`, `tools/preview_obj.py` | spec-extraction tooling (v3 is the one that works; `extract_pdf_text.py` and `diag_streams.py` are superseded first attempts, kept for the record) |
| `umpdelta.py` | the protocol packer: JR arithmetic, JrEpoch, both carriers, restrict ledger, deadband gate — spec/crate citations inline |
| `test_umpdelta.py` | 11 tests (a1-a4, b1-b4, c1-c3), seed 0x504F534542414E44 (pose-band-cert's campaign seed) |
| `rust/Cargo.toml`, `rust/src/lib.rs` | 1-file Rust translation, `#![no_std]`, zero deps, `publish = false`; `cargo test` 7/7 |

Rerun: `python3 umpdelta.py && python3 test_umpdelta.py` · `cd rust && cargo test`.

## Sources cited

- M2-104-UM v1.1.2 (MMA/AMEI), §7.2.2.1/.2 pp. 43-44 (JR), Table 4 p. 22 (MT allocation),
  §7.1.8 p. 40 (restrict declaration), §7.2.2.2 p. 44 (JR Timestamp is a complete message):
  https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf
- midi2-dev/bl-midi2-rs @HEAD (fetched 2026-12-30): `utility.rs` (opcodes 0b0000/0b0001/0b0010,
  Timestamp vector `0x0020_1234`), `channel_voice2/control_change.rs` (status 0b1011, vector
  `[0x43B9_3000, 0x2468_1012]`), `channel_voice1.rs` (vector `0x2FD6_0900`), `sysex7/packet.rs`
  (MT 0x3 header), `sysex7.rs`/`sysex8.rs` (MT 0x3 / MT 0x5): https://github.com/midi2-dev/bl-midi2-rs
- `.research-cache/camel/motion/MIDI-BUDGET.md` (3,125 B/s regime), `PHASE2.md` §2.5 (P2-B brief,
  frozen kills, fold path), `SYNTHESIS.md` (L6 registration), `IDEATION-GROK.md` idea 4.
- `breakthroughs/rnd/pose-band-cert/` SPEC.md §2/§3/§5/§7 (band vocabulary), src/annex.rs
  (deadband-gate semantics, 3,125 B/s verdict rule).
- TRENDING-WAVE-1 bucket 4 (ecosystem): /home/proart/grok-desk/TRENDING-WAVE-1.md.

## Assumptions and limitations

- Carrier B's 48-bit payload placement inside the MT 0x3 message is a spike convention [design];
  the canonical layout is spec Table 29 / Figure (pp. 112-113). Carrier A is fully
  code-verified and is the recommended form.
- The band ladder stops at eps = 1/2 because a 16-bit Q16 field carries ε_q exactly up to
  32768; wider bands need a wider field or an MT 0x3/0x5 declaration blob (not built).
- JR Clock/Timestamp bit layout beyond the 16-bit time field follows bl-midi2-rs test vectors;
  spec Figures 29/31 are images and were not pixel-read — the prose (16-bit, 32 µs, wrap,
  250 ms heartbeat) is text-verified and is what the arithmetic depends on.
- The task brief's "JR 32 ticks/µs" is read as the spec's "32 µs per tick" (1/31250 s); the
  pre-registered 2.097 s wrap arithmetic only closes under that reading.
- Synthetic streams only [design]; real-corpus FIT/OVER measurement stays with L2's wire annex.
- The restrict ledger models the budget declaration; it does not claim UMP-over-DIN carriage.
