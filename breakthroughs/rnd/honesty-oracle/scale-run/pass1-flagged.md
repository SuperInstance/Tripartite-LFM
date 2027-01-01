# Pass 1 crates.io HTML

flagged 12/92; clean 79/92; unknown 1/92

## Flagged

### continuity-cert 0.1.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: // THE KILL: the same successor, but no evidence presented.
- citation: `README.md:100: <code>Severed(NoEvidence)</code> -&gt; <code>Refuse(UncertifiedClaim)</code>;`

### origin-receipt 0.1.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: <h1 id="user-content-origin-receipt">origin-receipt<a href="#user-content-origin-receipt" aria-label="Link to heading 'origin-receipt'" rel="nofollow noopener n
- citation: `README.md:39: <code>Refuse(UncertifiedClaim)</code>.</li>`

### relay-receipt 0.2.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: <h1 id="user-content-relay-receipt">relay-receipt<a href="#user-content-relay-receipt" aria-label="Link to heading 'relay-receipt'" rel="nofollow noopener noref
- citation: `README.md:38: <code>ViewFromNowhere</code> is <code>REFUSE-UNCERTIFIED-CLAIM</code> (a claim that rests on no`

### polis-tick0 0.1.2 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1
- scored surface head: `<h1 id="user-content-polis-tick0--a-small-society-that-keeps-its-own-books">polis-tick0 — a small society that keeps its own books<a href="#user-content-polis-t`

### splat-lattice 0.2.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: let masses: Vec&lt;f64&gt; = splats.iter().map(|s| splat_mass(s.opacity, s.scale_xy)).collect();
- citation: `README.md:17: G(ℤ²) = 1/12 ≈ 0.083333 — 3.77% lower MSE (0.167 dB) at <em>identical density</em>,`

### lean-export-shard 0.1.3 — G2
lint: Clean
- G2: README prints a success rate; companion skipped=18 is absent from the README
- citation: `README.md:58: <strong>1,598,150 of 2,314,919 declarations = 69.0%</strong> and declined at`

### camel-guard 0.1.1 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1
- scored surface head: `<h1 id="user-content-camel-guard">camel-guard<a href="#user-content-camel-guard" aria-label="Link to heading 'camel-guard'" rel="nofollow noopener noreferrer"><`

### weight-journal 0.1.2 — T5
lint: Clean
- T5: README attaches exact-record-index detection to 18,413/18,413; companion ledger puts exact-index on 64/64 and 17/17; the 18,413 row is decode/verify rejection
- citation: `README.md:3: encoding is detected by verification at the exact record index — measured: 18,413 of`

### determinism-harness 0.1.1 — T2,G2
lint: Clean
- T2: README cites whole-log mutation reliability; companion ledger splits localized 2,779 / decode-rejected 3,192 / machine-refused 29; README omits those companions
- G2: README prints a success rate; companion refused=10000 is absent from the README
- citation: `README.md:4: anywhere in that log is caught and blamed on the exact step that owns it —`
- citation: `README.md:4: anywhere in that log is caught and blamed on the exact step that owns it —`

### polis-tick1 0.1.0 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1
- scored surface head: `<h1 id="user-content-polis-tick1--a-small-society-that-can-quarrel-again">polis-tick1 — a small society that can quarrel again<a href="#user-content-polis-tick1`

### niche-lineage 0.1.0 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1
- scored surface head: `<h1 id="user-content-niche-lineage">niche-lineage<a href="#user-content-niche-lineage" aria-label="Link to heading 'niche-lineage'" rel="nofollow noopener noref`

### packaging-hygiene-lint 0.1.3 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1
- scored surface head: `<h1 id="user-content-packaging-hygiene-lint">packaging-hygiene-lint<a href="#user-content-packaging-hygiene-lint" aria-label="Link to heading 'packaging-hygiene`

## Unknown

- adoption-gate: crates.io API HTTP 404
