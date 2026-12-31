# THE DETERMINISM ISLAND ACROSS SUBSTRATES

2026-12-30 AKST, nightshift experiment-design worker. Companion to
`GPU-EXPERIMENT-DESIGNS.md` (E1-E4, GPU bridge DOWN) and to
`.research-cache/rnd/polyglot-conformance/` (the PCON1 contract + corpus).

Labels: **[measured]** = run this session on this box. **[inferred]** = reasoning
from something measured. **[design]** = specified, not run. **[unverified]** =
asserted somewhere in the program, not checked.

---

## 0. The claim, restated so it can be falsified

The program claims a subject's identity hash agrees across substrates only on
integer paths. Tonight's measurements force a sharper statement, and the
sharper statement is the one worth pre-registering against:

> The island is not a property of integers. It is a property of the pair
> **(op class, value domain)**: a path is on the island iff every operation in it
> is *exactly specified* (integer ops; IEEE-754 +,-,*,/,sqrt at a fixed order
> without contraction) **and** every value it produces has exactly one legal
> byte representation.

**[measured]** Every divergence producible tonight came from one of four named
sources — summation **order**, **contraction** (FMA), **libm** implementations,
or a **value domain with more than one representation** — and none came from an
integer operation, and none from IEEE-754 basic arithmetic at a fixed order.

**[measured]** Corollary the program has not stated anywhere: the *identity path*
of PCON1 contains **no arithmetic at all** (serialisation + SHA-256). So the
island claim for identity cannot be falsified by arithmetic, and the arithmetic
risk lives entirely in **state derivation** — exactly the piece DISCOVERY.md §2
deferred (the state as a fold over receipt-ledger's chain). See §5.

---

## 1. What was measured tonight (no GPU, no crate modified)

Probe (gitignored scratch): `.research-cache/rnd/sediment-scratch/island-probe/`

* `js-leg/pcon.mjs` — an **independent JavaScript leg written from
  `docs/CONFORMANCE-CONTRACT.md`**, not from the Rust source. Strict
  source-preserving JSON subset reader, PCON1 encoder, strict decoder, corpus
  root, plus a re-implementation of the frozen `cpu_oracle.c` dataset (splitmix64,
  `KSEED=0x5EED0000C0FFEE01`, N=2^20).
* `rust-probe/` — a path-dependency probe crate (the PCON crate itself untouched)
  built twice: native x86_64 and `wasm32-unknown-unknown`, the latter executed
  inside Node 24 / V8. `run-wasm.mjs` instantiates it and reads its transcripts
  out of linear memory.
* `battery.txt` — a 16-case non-canonical-byte battery, generated once by the JS
  leg and `include_str!`-embedded in the Rust probe, so both sides decode
  *identical bytes*.

### 1.1 Identity: three substrates, byte-identical **[measured]**

| leg | corpus file sha256 | 7 vectors | root |
|---|---|---|---|
| Rust native x86_64 | `316c9391…f339b3f6` | 7/7 byte-exact | `8b7bd38c…486a33cce` |
| Rust → wasm32 → V8 | identical | 7/7 byte-exact | identical |
| JavaScript (independent) | identical | 7/7 byte-exact | identical |

The corpus-file digest and root are the values pinned in `tests/golden.rs`, so
the legs read the shipped artifact, not a rebuild.

Two consequences:

* `RESULTS.md` lists **cross-language parity** under `[unverified]`. It is now
  **[measured]** for Rust ↔ JavaScript (V8, double + BigInt numeric model) and
  for Rust ↔ WebAssembly (same source, 32-bit pointers, different VM, different
  allocator).
* **[measured]** `WebAssembly.Module.imports()` on the wasm leg is `[]` — the
  module imports **nothing**. A wasm leg of the identity path cannot read the
  clock, the environment, the filesystem or a random source, so no-host-
  nondeterminism is a structural property there, not a promise.

### 1.2 The float control, on four substrates **[measured]**

The frozen GPU-lane dataset (`breakthroughs/rnd/gpu-mma-roofline/cpu_oracle.c`,
compiled unmodified into the scratch dir) was re-derived and reduced on four
substrates: C (gcc 15.2), Rust native, Rust wasm32-in-V8, JavaScript.

| quantity | value | C | Rust native | Rust wasm32 | JS |
|---|---|---|---|---|---|
| `int_digest` (fnv1a64) | `3725e3c1c402a365` | ✓ | ✓ | ✓ | ✓ |
| `int_fixed_bits` | `ffdb763b` (= -2394565) | ✓ | ✓ | ✓ | ✓ |
| `float_digest` (fnv1a64) | `a96c05b9a39bbed3` | ✓ | ✓ | ✓ | ✓ |
| `float_fixed_bits` (strided order) | `c412e99c` | ✓ | ✓ | ✓ | ✓ |
| `float_chunked_bits` (chunk order) | `c412e998` | ✓ | ✓ | ✓ | ✓ |
| `order_bits_differ` | 1 | ✓ | ✓ | ✓ | ✓ |
| `float_ref_bits` (f64 reference) | `c0825d3267d4d000` | ✓ | ✓ | ✓ | ✓ |

Read this carefully, because it cuts both ways:

* The E4 pre-registration's CPU-side prediction is confirmed on four independent
  substrates: **order** changes float bits (`c412e99c` vs `c412e998`),
  everywhere, identically.
* But **fixed-order IEEE-754 basic arithmetic does not diverge across substrates
  at all** here. Same data, same documented order, four implementations, one bit
  pattern. The naive reading float-equals-non-island is too coarse: the
  divergence is in the *op class*, not in the *type*.

### 1.3 Where float actually diverges **[measured]**

| source | measurement |
|---|---|
| **order** | `c412e99c` vs `c412e998` on all four substrates (relative error 9.09e-07 vs 4.94e-07 against the f64 reference) |
| **explicit FMA** | same dot product: `dot_plain=41bb4a3c`, `dot_fma=41bb4a40`, differ=1 — **and identical on native and wasm32** |
| **libm** | 6 fixed inputs × {exp, ln, sin, cos, atan2, sqrt} across three libm implementations (glibc, compiler-builtins via wasm32, V8). `exp`,`ln`,`sin`,`sqrt` agree everywhere. **`cos(0.1)`: V8 `3fefd712f9a817c0` vs glibc/wasm `3fefd712f9a817c1` (1 ULP). `atan2(pi,1)`: glibc `3ff433b8a322ddd3` vs wasm/V8 `3ff433b8a322ddd2` (1 ULP).** |
| **`-ffast-math`** | one flag, same machine, same source: `ORACLE_FLOAT_FIXED` `c412e99c` → `c412e99b`, `ORACLE_FLOAT_CHUNKED` `c412e998` → `c412e991`, while `INT_DIGEST`, `INT_FIXED` and `MMA_INT_REF_DIGEST` are **unchanged**. |
| **`-ffp-contract=fast`** | honest negative: at `-O2 -std=gnu11 -march=native` and at `-O3 -std=gnu11 -march=native -ffp-contract=fast` (AMD Ryzen AI 9 HX 370, FMA present) **nothing moved**; the float MMA reference digest stayed `08107201256ce0a3`. Contraction is a real risk (the explicit-FMA row proves the mechanism) but gcc did not silently contract *this* program. |
| **codegen** | the Rust probe rebuilt with `-C target-cpu=native` (FMA/AVX2 enabled) produced a **byte-identical** transcript to the baseline build — identity path, integer reduction, float reduction, libm bits, refusals. |

### 1.4 Refusal identity **[measured]**

16 battery cases (1 positive control + 15 non-canonical shapes) decoded by Rust
native, Rust wasm32 and the JS leg. **All three agree on every case, on both the
accept/refuse verdict and the fault name**: `BadMagic`, `UnsupportedVersion`,
`LengthOverflow`, `TrailingBytes`, `EmptySubject`, `EmptyName`,
`UnorderedNames` (×2), `UnorderedSetElements` (×2), `UnorderedMapKeys`,
`BadTag(2)`, `NonAsciiText`, `BadTag(238)`, `LengthOverflow`.

Two notes worth keeping:

* The case labelled truncated is refused as **`LengthOverflow`, not `Truncated`**,
  on all three legs — dropping the last byte of a text value makes its length
  prefix overrun the buffer. Agreement here is a property of three
  implementations, **not** of the contract: §3.5 lists what must be rejected but
  never says *which named fault* each shape must produce. See §6.
* The corpus contains **zero refusal vectors**. DISCOVERY §3.4 argues the strict
  reader is the real guarantee; nothing in the shipped corpus tests it.

### 1.5 Second CPU arch: blocked, with the exact error **[measured]**

`cargo build --target aarch64-unknown-linux-gnu` compiles every crate and fails
at link: `rust-lld: error: --fix-cortex-a53-843419 is only supported on AArch64`
— cargo routed the link through the host x86_64 gcc-ld wrapper because there is
no aarch64 C toolchain or libc on this box. No `qemu-aarch64`, no
`aarch64-linux-gnu-gcc`. X3 therefore needs infra (§3).

---

## 2. The cross-substrate matrix

Substrates: **S1** Rust native x86_64 (reference) · **S2** Rust→wasm32 in V8 ·
**S3** JavaScript/V8 (independent leg) · **S4** C/gcc x86_64 (frozen oracle) ·
**S5** Rust x86_64 `-C target-cpu=native` · **S6** gcc flag variants · **S7**
aarch64 · **S8** RTX 4050 / sm_89 · **S9** a second GPU arch · **S10** a second
wasm engine (wasmtime/wasmer/JSC) · **S11** bare-metal thumbv7em (target
installed, no emulator).

| pair | what the pair isolates | status |
|---|---|---|
| S1↔S2 | pointer width 64→32, VM vs native codegen, allocator, host imports | **[measured]** identical |
| S1↔S3 | language + numeric model (i64 vs double/BigInt), and *contract sufficiency* (no shared code) | **[measured]** conforms |
| S2↔S3 | same engine, different code — separates engine from implementation | **[measured]** identical on identity; **differ on libm** (different libm per leg) |
| S1↔S4 | language + compiler for the arithmetic control | **[measured]** identical bits |
| S1↔S5, S1↔S6 | codegen / compiler flags as substrate | **[measured]** identical; `-ffast-math` moves float only |
| S1↔S7 | a genuinely different microarchitecture + its libm | **[measured]** blocked (no cross libc) |
| S1↔S2 on S10 | wasm-engine dependence of the wasm leg | **[design]**, needs an engine |
| S1↔S8 | the integer island where it bites (E3) and the float control (E4) | **[design]**, needs the bridge |
| S8↔S9 | cross-arch MMA accumulation microarchitecture (arXiv 2612.26952) | **[design]**, needs a second card |

The matrix's shape is the point: the pairs measurable now already cover **pointer
width, numeric model, language, compiler and VM**. The two axes they cannot cover
are **microarchitecture** (S7) and **tensor-core accumulation** (S8/S9) — and
those are precisely the two the GPU lane exists for.

---

## 3. Pre-registered experiments

**Honesty note on ordering.** X1, X2 and X4 were *measured* during this session,
before the thresholds below were written. They are findings, not
pre-registrations; the kills are stated so a future re-run on new infra is
pre-armed, and they must not be re-tuned after the fact. X3, X5, X6, X7, X8, X9
are unrun and are genuinely pre-registered.

### X1 — a WASM leg reproduces the PCON1 corpus byte-exactly *(measured)*

*Method.* Same source → `wasm32-unknown-unknown` → V8; emit `canonical` +
`state_hash` for all 7 vectors, the root, and the corpus-file digest; diff
against the native transcript. *Kill.* any vector byte or hash differs, or the
root differs. *A negative means* the identity path depends on the host (pointer
width, allocator, accidental endianness) and the contract needs a stated size
bound or the crate has a host dependency. *Status.* **[measured]** island holds;
zero wasm imports.

### X2 — the float control, decomposed *(measured)*

*Method.* The frozen E3/E4 dataset on ≥2 substrates, four arms: (a) fixed vs
chunked order, (b) plain vs explicit FMA, (c) libm bits over a fixed input grid,
(d) fixed-order basic IEEE ops. *Kill (refined claim).* the float non-island is
order + contraction + libm, not +,-,*,/,sqrt is falsified if arm (d) diverges
anywhere, **or** if (a), (b) and (c) all show no divergence — in which case the
island's *necessity* is not demonstrated on CPU and E4's control rule is the only
remaining evidence. *Status.* **[measured]** (d) never diverged; (a), (b), (c)
all diverged; the refined claim stands on four substrates.

### X3 — the same integer reduction across CPU arches *(needs infra)*

*Method.* Build the probe for aarch64 (qemu-user + cross libc, or a real aarch64
host) and diff the whole transcript against x86_64. *Kill.* any integer line, any
identity vector, or any refusal verdict differs. *A negative means*
microarchitecture-dependence in the identity path or in the integer reduction —
the one negative that would actually damage the receipt standard, because it is
the only axis where integer-is-exact could fail for a reason that is not a bug.
*Status.* **[measured]** blocked at link (§1.5). Surrogates already measured:
wasm32 (32-bit pointers), `-C target-cpu=native`, four language/compiler
combinations — all identical. *Smallest unblock:* an aarch64 sysroot plus
`qemu-aarch64-static`, or a Graviton/Pi runner.

### X4 — canonical-encoding strictness is identical everywhere *(measured)*

*Method.* One shared battery of non-canonical byte strings; every leg reports
accept/refuse **and the fault name**. *Kill.* any leg accepts a non-canonical
string (a real hole: two byte strings, one subject), or two legs disagree on
accept/refuse. *A negative means* the tamper guarantee is leg-local. *Status.*
**[measured]** 16/16 identical across three legs. **Gap found:** the contract does
not pin fault *names*, so today's agreement is unforced — §6 asks for a
refusal-vector class with expected fault names.

### X5 — encoding or arithmetic? *(design; measurable now, no GPU)* — see §4.

### X6 — a float-derived integer field forks a subject *(design; measurable now)*

*Method.* A state whose identity field is `int(round(fsum))` over a dataset
engineered so the two documented reduction orders straddle a rounding boundary.
Encode on two substrates with the two documented orders; show two different state
hashes for what the program calls the same subject. *Kill.* if no such dataset
exists, the integer-only door is sufficient and the fork risk is not real. *A
positive means* PCON1's no-floats-in-the-identity rule does **not** protect
identity, because the refusal is at the value door, not the derivation door.
*Precondition already **[measured]***: order moves float bits by ~1e-7 relative on
the frozen dataset (`c412e99c` / `c412e998`); only the straddling witness is
missing.

### X7 — differential fuzzing across legs *(design; measurable now)*

*Method.* A seeded generator over the contract's value algebra (inside the JSON
subset), N = 10^5 states, encoded by Rust native / Rust wasm32 / JS; require
byte-identical `canonical` and `state_hash` on all three; then mutate the bytes
and require identical accept/refuse verdicts. *Kill.* any divergence. *A negative
means* the island is narrow somewhere the 7-vector corpus does not reach — the
known corpus gaps are i128, unsigned integers, non-ASCII text, context fields and
scale (RESULTS.md `[unverified]`). *This is the strongest available scaling test
of the contract and it needs no GPU.*

### X8 — the GPU row of the same matrix *(needs the bridge)*

E3/E4 as already pre-registered in `GPU-EXPERIMENT-DESIGNS.md`, unchanged. The
only addition this document makes: run X1/X4-style transcripts **on the device**
too, so the GPU is compared against the same corpus and the same refusal battery
rather than against a bespoke oracle.

### X9 — the corpus as a substrate-qualification gate *(design)*

*Method.* Declare: *a substrate is on the island for identity iff it reproduces
the corpus byte-exactly **and** the refusal battery.* Make continuity-cert refuse
to migrate a subject onto an unqualified substrate. *Kill.* if a substrate can pass
the corpus and still diverge on a state outside the corpus, the gate is unsound —
and then X7 becomes a precondition for trusting it, not an optional extra.
*Status.* **[design]**; the gate is cheap because the corpus is 7 vectors and one
digest.

---

## 4. The deep question: encoding or arithmetic?

PCON1 fuses three independent properties, so no measurement on PCON1 alone can
say which one is load-bearing. Name them:

* **A — arithmetic.** The same op sequence on the same inputs gives different
  *values* on different substrates. Sources, all **[measured]** tonight: order, FMA,
  libm, `-ffast-math`; plus (unmeasured here) x87 excess precision and
  tensor-core accumulation microarchitecture.
* **E — encoding.** The same *value* has more than one legal byte string:
  non-minimal varints, padded lengths, unsorted collections, big-endian writes.
* **S — representation.** The *value domain itself* has more than one
  representation of one value, so the value is not well defined before encoding:
  floats (±0.0, 2^52-2 NaN payloads), text (Unicode NFC/NFD/NFKC), and any
  decimal form where `1.0` and `1.00` both parse.

PCON1 kills all three at once: integer-only (no A, no S), explicit little-endian
+ sorted + length-prefixed (no E), printable ASCII (no S). That is *why* it is
safe, and *why* it cannot tell you which mattered.

### The separating experiment (X5)

Build four probe encodings — as separate legs, **not** as changes to the crate —
and give each one a state whose identity field is (i) a bit-exact literal and (ii)
the output of a documented computation:

| arm | A | E | S | predicted cross-substrate verdict |
|---|---|---|---|---|
| **PCON1** (shipped) | none | canonical | none | agree — **[measured]** agree |
| **PCON1-V** — integers, but lengths and ints as non-minimal LEB128 varints | none | **non-canonical** | none | values agree, **bytes diverge** → the island dies from encoding alone |
| **PCON1-F** — tag `0x08`, IEEE-754 binary64 LE, canonical *given the bits* | **present** when computed | canonical | **present** (±0, NaN payloads) | bit-exact arm agrees; computed arm diverges → the island dies from arithmetic alone |
| **PCON1-S** — integer-only, but a fixed-point tag where one rational has two legal encodings | none | canonical *per arm* | **present** | two legs picking different representatives produce different bytes |

*Kills, pre-registered:* PCON1-V agreeing byte-for-byte falsifies canonical-encoding-
is-necessary. PCON1-F diverging on the **bit-exact** arm falsifies a-canonical-
encoding-of-floats-suffices. PCON1-F agreeing on the computed arm falsifies
arithmetic-is-the-load-bearing-half.

*Expected answer:* **both, as a conjunction — and the third axis is the one the
program has not named.** The island holds iff every op in the path is exactly
specified **and** the value domain has exactly one byte representation per value.
PCON1's integer-only rule buys both with one stroke, which is elegant and also
unfalsifiable-by-arithmetic (§0). The measurement that would actually surprise the
program is the PCON1-S row: an encoding can be canonical *by its own rules* and
still fork a subject, because the fork is in the value domain, not in the bytes.

*Measurable now:* entirely — CPU, wasm32 and JS are enough for all four arms. No
GPU needed.

---

## 5. What this means for identity and continuity

If the state hash *is* the subject's identity, tonight's measurements say something
precise and slightly uncomfortable.

**(a) The identity half of continuity is real and now measured.** Three substrates
— native x86_64 Rust, Rust-in-wasm32-on-V8, and an independent JavaScript leg —
produce the same 7 canonical byte strings, the same 32-byte hashes, the same
corpus root, and the same 16 refusal verdicts. A subject migrating between them
keeps its identity. That is **[measured]** where the program previously had
**[unverified]**.

**(b) The derivation half is unprotected, and this is the silent fork.** The identity
path has no arithmetic, so it cannot diverge. But a state is *derived* — DISCOVERY
§2 defers exactly this. A state derived by float accumulation can differ across
substrates *before* it is ever encoded, and PCON1 will happily encode both results
as two perfectly valid, perfectly different subjects. Nothing in the hash
distinguishes a subject that forked from two subjects that were always two. **The
integer-only door does not close this**, because a float-derived *integer* (a
rounded score, a thresholded counter) enters the identity completely legally — X6
is the witness. Continuity is only as strong as the weakest op class in the
derivation path, and the identity hash cannot see the path.

**(c) So a hash mismatch is ambiguous, and the corpus is the discriminator.** A
mismatch across substrates does not mean different subject. It means at least one
leg is off-island, or the derivation forked. The only way to tell those apart is to
run the *corpus* on both legs: the leg that fails the corpus is the off-island one;
two legs that both pass the corpus and still disagree have forked in derivation.
This is the strongest operational argument for X9: **the corpus is not a
conformance artifact, it is the substrate-qualification gate** — and it is cheap (7
vectors, one digest, one battery).

**(d) Continuity today means same identity, not same subject-state.** Context fields
are outside the bytes entirely (DISCOVERY §3.7). A migration can therefore change
every field the hash does not cover, and the hash will report continuity. A
continuity cert must either (i) state that its scope is the identity only, or (ii)
carry a second, separately-scoped context digest defined by a v2 contract. Silently
implying (ii) while shipping (i) is the failure mode to avoid.

**(e) The certification rule this implies.** A continuity cert should refuse to
certify a migration unless: the destination substrate has passed the corpus (X9);
the derivation path's op classes are declared and all are exactly specified (no
order-dependent float reduction, no libm, no contraction); and the identity hash
matches. Under those three conditions migration is identity-preserving
**[inferred from (a)+(b)]**. Drop any one and the cert is certifying something
weaker than it says.

---

## 6. Contract defects found while building the JS leg **[measured]**

All three are in `docs/CONFORMANCE-CONTRACT.md` §5.1, which tells a
TypeScript/JavaScript leg that a plain `JSON.parse` is enough to read the corpus.
It is not, three times over:

1. **`v1/extremes` cannot survive `JSON.parse`.** `i64::MAX` = 9223372036854775807
   is not a safe double; `JSON.parse` yields 9223372036854776000, and a lenient leg
   writing `BigInt.asIntN(64, …)` emits the LE bytes `0000000000000080` where the
   golden vector says `ffffffffffffff7f`. A strict leg refuses instead — either way
   **the vector fails**. §5.1's claim that the corpus keeps its integers inside the
   double-exact range is false for this one vector.
2. **`JSON.parse` cannot refuse a duplicate key.** `JSON.parse('{"a":1,"a":2}')`
   returns `{"a":2}` with no error, so a `JSON.parse` leg cannot implement §4.1's
   requirement that an object must not repeat a key.
3. **`JSON.parse` cannot refuse `1.0`.** §3.3 requires `1.0` to be refused rather
   than coerced; after `JSON.parse` it is indistinguishable from `1`
   (`Number.isInteger` is true), so the refusal is unrepresentable.

*Amendments to propose (v1.1; no crate change needed for 1-3):* replace the §5.1
TypeScript note with a requirement that a leg read number literals **from source
text** (`BigInt(literal)`), reject duplicate keys itself, and reject any literal
containing `.`, `e` or `E`; and state that the corpus is deliberately readable
only by a source-preserving reader, which is a *property of the corpus* worth
pinning in a test.

*Two further gaps noticed, **[design]**:* the contract states no maximum state
size, so every-target-substrate-holds-it-exactly is false for canonical byte
strings ≥ 4 GiB on wasm32 (32-bit `usize` in the reader's length conversion —
checked and cleared: both substrates still refuse with `LengthOverflow`, so it is a
capacity limit, not a determinism hole); and the corpus has **no refusal
vectors**, so a leg's reader strictness — the thing DISCOVERY §3.4 calls the real
guarantee — is untested by the contract that claims it.

---

## 7. Reproduce

```bash
cd .research-cache/rnd/sediment-scratch/island-probe
node js-leg/pcon.mjs ../../polyglot-conformance/corpus/polyglot-conformance-v1.json rust-probe/battery.txt
cd rust-probe && cargo build --release --offline && ./target/release/island-probe > ../native.txt
cargo build --release --offline --target wasm32-unknown-unknown
cd .. && node run-wasm.mjs rust-probe/target/wasm32-unknown-unknown/release/island_probe.wasm > wasm.txt
diff native.txt wasm.txt   # expected: only the runner header, blank lines, and libm i=3 atan2
```

The probe is gitignored scratch. If the program wants to keep it, promote it to a
tracked crate (e.g. `breakthroughs/rnd/island-probe/`). The numbers in this document
are **[measured]** against exactly the sources described above, and nothing in
`polyglot-conformance` was modified.

---

## 8. Status in one paragraph

The integer-determinism island **holds** for the identity path across three
substrates measured tonight (native Rust, Rust-in-wasm32, independent JavaScript):
7/7 vectors, root, corpus digest and 16/16 refusal verdicts identical, with a
zero-import wasm module. The float control **fires** on all four substrates
measured, but not where the program's phrasing puts it: fixed-order IEEE-754 basic
arithmetic agrees everywhere, and the divergence is confined to order, contraction,
libm and value-domain representation — with `-ffast-math` moving every float bit and
no integer bit. The island is therefore a property of the (op class, value domain)
pair, not of integers. The identity path contains no arithmetic, so the live risk is
**derivation**, not serialisation: a float-derived integer field can fork a subject
silently (X6), and no hash can distinguish a fork from two subjects. The corpus
should become the substrate-qualification gate (X9), and X5/X6/X7 — all measurable
now, none needing the GPU — are the next three experiments.
