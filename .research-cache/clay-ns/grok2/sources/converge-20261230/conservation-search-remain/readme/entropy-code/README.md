# entropy-code

**Entropy coding fundamentals, with the theorems pinned by tests:**
Shannon entropy, cross-entropy and KL divergence, Kraft's inequality
and canonical prefix codes, Shannon / Huffman / length-limited
(package-merge) code lengths, and arithmetic coding with an explicit
shared model. Pure Rust, zero dependencies.

## Install

```toml
[dependencies]
entropy-code = "0.1.0"
```

## Quick start

```rust
use entropy_code::{arithmetic::FrequencyModel, entropy, kraft, optimal, probability};

let data = b"hello world, hello entropy";
let h = entropy::shannon_entropy(data);          // bits/symbol
let freq = probability::FrequencyDistribution::from_bytes(data);

// Huffman lengths are the optimal integer prefix lengths.
let lengths = optimal::huffman_code_lengths(&freq);
assert!(kraft::verify(&lengths.iter().map(|&(_, l)| l).collect::<Vec<_>>()));
let expected = optimal::expected_length(&freq, &lengths);
assert!(h <= expected && expected < h + 1.0);    // Shannon's bound

// Arithmetic coding needs the model on both sides — it is explicit.
let model = FrequencyModel::from_data_smoothed(data);
let bits = model.encode(data);
assert_eq!(model.decode(&bits, data.len()), data);
```

## The theory, exactly

**Entropy** `H = −Σ p log2 p` is the floor on expected code length for
any uniquely decodable code, and a prefix code exists with expected
length `< H + 1`. **Kraft's inequality** `Σ 2^(−l_i) ≤ 1` is exactly
the feasibility condition for prefix-code lengths — this crate checks
it without tolerance slack, because a sum of `1 + 5e-11` is a
violation, not rounding.

**Three length constructions, three different promises:**

| Function | Promise |
|---|---|
| `shannon_code_lengths` | `ceil(−log2 p_i)`; Kraft-valid, expected `< H+1`, **not optimal** |
| `huffman_code_lengths` | optimal integer prefix lengths (minimum expected length) |
| `length_limited_lengths` | optimal subject to `l_i ≤ max_len`, via package-merge; `None` if infeasible (`n > 2^max_len`) |

The sketch this was finished from called Shannon lengths "optimal"
and capped them with a heuristic labeled package-merge that could
return lengths past the cap violating Kraft. Both are fixed and
pinned against brute-force enumeration on small distributions.
`optimal_code_lengths` remains as a historical alias for the Shannon
lengths, documented as such.

**Cross-entropy / KL.** `H(p,q) ≥ H(p)` with equality iff `p = q`;
`D(p‖q) ≥ 0`. If `q` assigns 0 to an event `p` allows, both are
**+∞** — the sketch silently skipped those terms and returned a
finite lie. Invalid distributions (negative, >1, unnormalized,
length-mismatched) panic.

**Arithmetic coding** is Witten–Neal–Cleary with a 32-bit interval.
The frequency model is a value you share between encoder and decoder;
the bit stream does not carry it. `from_data_smoothed` (Laplace +1)
makes every byte encodable. The sketch's `simple_encode` derived the
model from the data, offered no decoder, and its "roundtrip" test
only checked determinism; short streams were also loaded into the
decoder right-aligned instead of left. Roundtrip is now tested on
empty, single-byte, all-bytes, and 2000-symbol skewed inputs.

## API

| Module | Contents |
|---|---|
| `entropy` | `shannon_entropy`, `entropy_of_distribution`, `information_content`, `cross_entropy`, `kl_divergence`, `joint_entropy`, `max_entropy` |
| `probability` | `FrequencyDistribution` (deterministic `sorted_counts`, tie-broken `mode`), `ProbabilityDistribution` (`uniform`, `from_counts` aggregating duplicates, `cdf`) |
| `kraft` | `verify`, `kraft_sum`, `verify_dary`, `is_complete`, `equal_length_codes`, `construct_canonical` |
| `optimal` | `shannon_code_lengths`, `huffman_code_lengths`, `length_limited_lengths`, `exact_code_lengths`, `expected_length`, `redundancy`, `is_near_optimal` |
| `arithmetic` | `FrequencyModel::{from_counts, from_data_smoothed, encode, decode}`, low-level encoder/decoder |

## When NOT to use this

- **Production compression**: no bit packing (bits are `Vec<u8>` of
  0/1), no adaptive model, no framing/checksum. Use a real codec;
  this crate is the textbook instrument for *why* codecs work and for
  checking length/entropy claims.
- **Estimating entropy of a source from a small sample**: plug-in
  entropy is biased downward; that estimator question is
  `entropy-estimators` in this estate. Close but not this:
  `entropy-codec` (coding choice by measured entropy),
  `ternary-entropy` (+1/0/−1 streams), `harmonic-entropy`.
- **Encryption**: entropy coding is not secrecy, ever.

## Refusals

Panics naming the violation: invalid distributions, `p ∉ [0,1]` for
self-information, joint-entropy length mismatch (no silent
truncation), duplicate/empty uniform symbols, zero-total counts,
`d < 2` for D-ary Kraft, missing/duplicate symbols in
`expected_length`, zero-count symbol encoding, non-0/1 bits.
`construct_canonical` returns `None` on Kraft violation, duplicates,
or length > 64. `length_limited_lengths` returns `None` when
infeasible. Degenerate case stated plainly: one symbol has
`equal_length_codes(1) == [0]` (zero bits) while Huffman/Shannon
lengths give it 1 by convention.

## License

MIT. Part of the [SuperInstance](https://github.com/SuperInstance) estate.
