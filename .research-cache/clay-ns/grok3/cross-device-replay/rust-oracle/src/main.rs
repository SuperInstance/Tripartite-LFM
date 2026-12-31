//! Rust oracle for the cross-device replay. Uses dianoia-core 0.2.0, the
//! crate first-life calls. Writes the corpora and the expected outputs.
//! No GPU code lives here.

use std::fs::{self, File};
use std::io::Write;
use std::path::Path;

use dianoia::dianoia_core::facet::{bit_weight_from_counts, clamp_weight};
use dianoia::dianoia_core::learn::candidate_llr;
use dianoia::dianoia_core::log2::{log2_fp, log2_fp_u32};
use dianoia::dianoia_core::policy::SCORE_QUANTUM;
use dianoia::dianoia_core::session::{derive_salt, run_session};
use dianoia::dianoia_core::splitmix::SplitMix64;
use dianoia::dianoia_core::Mind;
use dianoia::dianoia_core::world::World;
use dianoia::dianoia_host::world_by_name;
use dianoia::SessionConfig;
use first_life::{run_life, LifeConfig};

const COUNT_CAP: u32 = u32::MAX / 4;
const RECORDED_ROOT: &str = "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e";

fn hex(bytes: &[u8]) -> String {
    let mut s = String::new();
    for b in bytes {
        s.push_str(&format!("{b:02x}"));
    }
    s
}

fn write_u32(path: &Path, vals: &[u32]) {
    let mut f = File::create(path).expect("create");
    for v in vals {
        f.write_all(&v.to_le_bytes()).unwrap();
    }
}

fn write_u64(path: &Path, vals: &[u64]) {
    let mut f = File::create(path).expect("create");
    for v in vals {
        f.write_all(&v.to_le_bytes()).unwrap();
    }
}

fn write_i32(path: &Path, vals: &[i32]) {
    let mut f = File::create(path).expect("create");
    for v in vals {
        f.write_all(&v.to_le_bytes()).unwrap();
    }
}

fn write_i64(path: &Path, vals: &[i64]) {
    let mut f = File::create(path).expect("create");
    for v in vals {
        f.write_all(&v.to_le_bytes()).unwrap();
    }
}

fn main() {
    let out = std::env::args().nth(1).expect("usage: life-arith-oracle OUTDIR");
    let out = Path::new(&out);
    fs::create_dir_all(out).expect("outdir");

    let cfg = LifeConfig::bandit();
    let life = run_life(&cfg).expect("life");
    let root = hex(&life.ledger.root());
    let chain = life.ledger.to_bytes();
    fs::write(out.join("life-chain.bin"), &chain).expect("chain");
    let anchor_ok = root == RECORDED_ROOT && chain.len() == 2445;
    let mut anchor = File::create(out.join("anchor.txt")).unwrap();
    writeln!(anchor, "chain-root {root}").unwrap();
    writeln!(anchor, "chain-bytes {}", chain.len()).unwrap();
    writeln!(anchor, "identity-before {}", life.identity_before).unwrap();
    writeln!(anchor, "identity-after {}", life.identity_after).unwrap();
    writeln!(anchor, "baseline-reward {}", life.baseline_reward).unwrap();
    writeln!(anchor, "trained-reward {}", life.trained_reward).unwrap();
    writeln!(anchor, "steps {}", life.steps).unwrap();
    writeln!(anchor, "concepts {}", life.concepts).unwrap();
    writeln!(
        anchor,
        "concept-referential {}/{}",
        life.concept_referential_steps, life.total_steps
    )
    .unwrap();
    writeln!(anchor, "anchor-root-match {anchor_ok}").unwrap();

    // Reconstruct the trained mind the same way first-life trains it.
    let mut mind = Mind::blank(cfg.seed);
    let train = SessionConfig {
        learn: true,
        ..SessionConfig::default()
    };
    let mut world_digest = None;
    for session in 0..cfg.sessions {
        let mut world = world_by_name(&cfg.world, cfg.seed).expect("world");
        if world_digest.is_none() {
            world_digest = Some(world.id());
        }
        world.begin_episode(u64::from(session));
        let _ = run_session(world.as_mut(), &mut mind, &train);
    }
    let world_digest = world_digest.expect("digest");
    let identity = mind.identity_hex();
    writeln!(anchor, "reconstructed-identity {identity}").unwrap();
    writeln!(
        anchor,
        "reconstructed-matches-life {}",
        identity == life.identity_after
    )
    .unwrap();
    if identity != life.identity_after {
        eprintln!("INSTRUMENT reconstructed mind identity differs from first-life");
        std::process::exit(2);
    }
    let facet = mind.facet_of(&world_digest).expect("facet");
    writeln!(anchor, "world-digest {}", hex(world_digest.as_bytes())).unwrap();
    writeln!(anchor, "facet-steps {}", facet.steps).unwrap();
    writeln!(anchor, "pos-total {}", facet.pos_total).unwrap();
    writeln!(anchor, "neg-total {}", facet.neg_total).unwrap();
    writeln!(anchor, "concepts {}", facet.concepts.len()).unwrap();

    // L1 corpus
    let mut l1: Vec<u32> = (0..=1_048_575).collect();
    for e in 20..=31u32 {
        for m in 0..64u32 {
            let v = (1u32 << e).wrapping_add(m.wrapping_mul(1u32 << (e - 6)));
            l1.push(v);
        }
    }
    l1.push(COUNT_CAP);
    l1.push(COUNT_CAP + 1);
    l1.push(u32::MAX);
    write_u32(&out.join("l1_in.bin"), &l1);
    let l1_out: Vec<i32> = l1.iter().map(|&n| log2_fp_u32(n)).collect();
    write_i32(&out.join("rust_l1.bin"), &l1_out);

    // L3 pairs: life bits, life concepts, boundaries
    let mut pairs: Vec<(u32, u32)> = Vec::new();
    for i in 0..512 {
        pairs.push((facet.bit_pos[i], facet.bit_neg[i]));
    }
    for c in &facet.concepts {
        pairs.push((c.pos, c.neg));
    }
    for p in [
        (0, 0),
        (COUNT_CAP, 0),
        (0, COUNT_CAP),
        (COUNT_CAP, COUNT_CAP),
        (u32::MAX, 0),
        (0, u32::MAX),
        (u32::MAX, u32::MAX),
    ] {
        pairs.push(p);
    }
    let mut pair_bytes = Vec::new();
    for (p, n) in &pairs {
        pair_bytes.extend_from_slice(&p.to_le_bytes());
        pair_bytes.extend_from_slice(&n.to_le_bytes());
    }
    fs::write(out.join("l3_in.bin"), &pair_bytes).unwrap();
    let l3: Vec<i32> = pairs
        .iter()
        .map(|&(p, n)| clamp_weight(bit_weight_from_counts(p, n)))
        .collect();
    write_i32(&out.join("rust_l3.bin"), &l3);
    // Life weights must match the facet cache for the 512 bits.
    let mut weight_mismatch = 0usize;
    for i in 0..512 {
        if l3[i] != facet.bit_w[i] {
            weight_mismatch += 1;
        }
    }
    writeln!(anchor, "life-weight-cache-mismatches {weight_mismatch}/512").unwrap();

    // L4
    let life_w: Vec<i32> = facet.bit_w.to_vec();
    write_i32(&out.join("l4_life_w.bin"), &life_w);
    let mut life_sum: i64 = 0;
    for w in &life_w {
        life_sum += i64::from(*w);
    }
    let mut synth = Vec::with_capacity(4096);
    let mut rng = SplitMix64::new(1);
    for _ in 0..4096 {
        let w = (rng.next_u64() % 131071) as i32 - 65535;
        synth.push(w);
    }
    write_i32(&out.join("l4_synth_w.bin"), &synth);
    let mut synth_sum: i64 = 0;
    for w in &synth {
        synth_sum += i64::from(*w);
    }
    write_i64(
        &out.join("rust_l4.bin"),
        &[
            life_sum,
            life_sum.div_euclid(SCORE_QUANTUM),
            synth_sum,
            synth_sum.div_euclid(SCORE_QUANTUM),
        ],
    );

    // L5
    let mut rng = SplitMix64::new(1);
    let draws: Vec<u64> = (0..4096).map(|_| rng.next_u64()).collect();
    write_u64(&out.join("rust_l5_draws.bin"), &draws);
    let mut salts = Vec::new();
    for step in 0..1280u32 {
        salts.extend_from_slice(&derive_salt(1, &world_digest, step));
    }
    fs::write(out.join("rust_l5_salts.bin"), &salts).unwrap();
    fs::write(out.join("world_digest.bin"), world_digest.as_bytes()).unwrap();

    // L6 + L2 products
    let gp = facet.base_positive();
    let gn = facet.base_negative();
    let mut l6_in: Vec<u32> = Vec::new();
    let mut l6_out: Vec<i64> = Vec::new();
    let mut l2: Vec<u64> = vec![
        0,
        1,
        2,
        3,
        (1u64 << 32) - 1,
        1u64 << 32,
        (1u64 << 32) + 1,
        (1u64 << 63) - 1,
        1u64 << 63,
        u64::MAX,
    ];
    let mut seen_cands = 0usize;
    for cand in &facet.cands {
        if cand.seen == 0 {
            continue;
        }
        seen_cands += 1;
        l6_in.push(cand.pos);
        l6_in.push(cand.neg);
        l6_out.push(candidate_llr(facet, cand));
        let p = u64::from(cand.pos + 1);
        let n = u64::from(cand.neg + 1);
        let s = p + n;
        let g = u64::from(gp) + u64::from(gn);
        l2.push(p.saturating_mul(g));
        l2.push(s.saturating_mul(u64::from(gp)));
        l2.push(n.saturating_mul(g));
        l2.push(s.saturating_mul(u64::from(gn)));
    }
    writeln!(anchor, "candidates-seen {seen_cands}").unwrap();
    if seen_cands == 0 {
        // Fixed synthetic table from the pre-registration's empty-dump clause.
        for (pos, neg) in [(8u32, 1u32), (1, 8), (20, 20), (0, 0)] {
            l6_in.push(pos);
            l6_in.push(neg);
            let p = u64::from(pos + 1);
            let n = u64::from(neg + 1);
            let s = p + n;
            let g = u64::from(gp) + u64::from(gn);
            let tp = i64::from(log2_fp(p.saturating_mul(g)) - log2_fp(s.saturating_mul(u64::from(gp))));
            let tn = i64::from(log2_fp(n.saturating_mul(g)) - log2_fp(s.saturating_mul(u64::from(gn))));
            l6_out.push((p as i64) * tp + (n as i64) * tn);
        }
    }
    write_u32(&out.join("l6_in.bin"), &l6_in);
    // facet base totals travel with the corpus: gp and gn are base_positive/negative
    write_u32(&out.join("l6_base.bin"), &[gp, gn]);
    write_i64(&out.join("rust_l6.bin"), &l6_out);
    write_u64(&out.join("l2_in.bin"), &l2);
    let l2_out: Vec<i32> = l2.iter().map(|&n| log2_fp(n)).collect();
    write_i32(&out.join("rust_l2.bin"), &l2_out);

    writeln!(anchor, "l1-count {}", l1.len()).unwrap();
    writeln!(anchor, "l2-count {}", l2.len()).unwrap();
    writeln!(anchor, "l3-count {}", pairs.len()).unwrap();
    writeln!(anchor, "l6-count {}", l6_out.len()).unwrap();
    println!("rust oracle wrote {}", out.display());
    println!("chain-root {root}");
    println!("anchor-root-match {anchor_ok}");
}
