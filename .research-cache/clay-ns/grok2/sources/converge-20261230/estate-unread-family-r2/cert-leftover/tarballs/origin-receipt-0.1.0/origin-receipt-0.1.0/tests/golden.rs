mod common;

use common::seed_chain;
use origin_receipt::{digest_hex, LatenessVerdict};
use receipt_ledger::Outcome;

const GOLDEN_ROOT: &str = "c324f9486519db97e4749fa5cf7bcb5856795fb0932f705282061f8a663b8990";

const GOLDEN_TEXT: &str = r#"origin-receipt cognition chain
genesis: sha256 737878ab7c715b9e99017659aa725b7699211a0e8e8b4817dae85f5e5f3b9b76
#0 scout origin: fired cell=motor-a tick=42 executor=reflex; state digest 7808e2ac2f438f9cd4cfe78f5262f51c28d01087fd2bad20edacc927acf6ee7d; at logical-time 1700000000000:0; chain head e19d8e93e7df0243f5214856ed78d307d2effbee9d12473dfcba3605e417a94c
#1 scout ownership: claims origin #0; at logical-time 1700000000000:1; chain head ba7cd137301133b73ee38a884cfea2d2736ddbac2d19a5ebe3b1e5cc2f4eaf47
#2 scout justification: narrates origin #0 (post-hoc); lateness LATENESS-HONEST; at logical-time 1700000000000:2; chain head 4f1927292677b8798501323a180242c3c702e8e28b6593ad86eceee219088ec7
#3 scout surprise: expected 5dc27af287fa554aa10fec9de8d724a7964572f1ffd24c2b00e1a3a860ce7679 differs from inferred 971fa55cfccf2558e609043f98b71f502380ca99eb35406b289153eed43eba7f; at logical-time 1700000000000:3; chain head c324f9486519db97e4749fa5cf7bcb5856795fb0932f705282061f8a663b8990; locus frame=3
root c324f9486519db97e4749fa5cf7bcb5856795fb0932f705282061f8a663b8990 (4 records)
"#;

#[test]
fn golden_chain_root() {
    let chain = seed_chain();
    assert_eq!(digest_hex(&chain.root()), GOLDEN_ROOT);
    let anchor = chain.anchor();
    assert_eq!(anchor.records, 4);
    assert_eq!(
        chain.verify(Some(&anchor)),
        Ok(Outcome::Anchored { records: 4 })
    );
}

#[test]
fn golden_rendering() {
    assert_eq!(seed_chain().to_text(), GOLDEN_TEXT);
}

#[test]
fn golden_lateness_verdicts() {
    let chain = seed_chain();
    assert_eq!(chain.query_lateness(2), Some(LatenessVerdict::Honest));
    assert_eq!(chain.query_lateness(0), None);
    assert_eq!(chain.query_lateness(1), None);
    assert_eq!(chain.query_lateness(3), None);
    assert_eq!(chain.verify_invariants(), Ok(()));
}

#[test]
fn two_run_determinism() {
    let a = seed_chain();
    let b = seed_chain();
    assert_eq!(a.root(), b.root());
    assert_eq!(a.to_bytes(), b.to_bytes());
    assert_eq!(a.to_text(), b.to_text());
    assert_eq!(a.anchor().genesis_sha256, b.anchor().genesis_sha256);
    assert_eq!(a.anchor().records, b.anchor().records);
}
