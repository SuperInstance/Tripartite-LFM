//! Print the record of the standard run, so a reader can see the society
//! without writing any code.
//!
//! ```text
//! cargo run --example probe
//! ```

use polis_tick0::sim::{run, DEFAULT_SEED, DEFAULT_TICKS};
use polis_tick0::world::trust_asymmetry;

fn hex(bytes: &[u8]) -> String {
    let mut s = String::new();
    for b in bytes {
        s.push_str(&format!("{b:02x}"));
    }
    s
}

fn main() {
    let r = run(DEFAULT_SEED, DEFAULT_TICKS);
    let w = r.world().expect("the standard run folds");

    println!("receipts       {}", r.ledger.len());
    println!("chain root    {}", hex(&r.ledger.root()));
    println!("commons       {}", w.commons);
    println!("rule          {:?}  adopted {:?}", w.rule, w.adopted);
    println!(
        "disputes      {}  first at tick {:?}",
        w.disputes, w.first_dispute_tick
    );
    println!(
        "taken         {}  accepted {}  refusals {} (under rule {}, infeasible {})",
        w.total_taken_units,
        w.accepted_takes,
        w.total_refusals,
        w.refusals_under_rule,
        w.infeasible_refusals
    );
    println!(
        "excluded      {:?}",
        (0..w.excluded.len())
            .filter(|i| w.excluded[*i])
            .map(|i| polis_tick0::AGENTS[i].name)
            .collect::<Vec<_>>()
    );

    let a = trust_asymmetry(&w);
    let (up_sum, up_n) = a.mean_up();
    let (down_sum, down_n) = a.mean_down();
    println!(
        "trust         {} build steps ({} units), {} break steps ({} units)",
        a.build_steps, up_sum, a.break_steps, down_sum
    );
    println!(
        "mean up       {}/{},  mean down {}/{}",
        up_sum, up_n, down_sum, down_n
    );

    println!("\naction kinds:");
    let mut hist = std::collections::BTreeMap::new();
    for e in r.ledger.iter() {
        *hist
            .entry(e.receipt.action_kind.to_string())
            .or_insert(0u64) += 1;
    }
    for (kind, n) in &hist {
        println!("  {kind:<20} {n}");
    }
}
