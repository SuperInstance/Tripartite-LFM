//! CPU dianoia oracle for whole-life GPU replay v2.
//! Runs the bandit life and the grid life through first-life and the crate
//! session loop. Prints chain roots, eval rewards, and the concept-referential
//! tally. Grid sessions also print the last-step reward, which is the
//! apply_terminal credit when it is nonzero.

use std::fs::File;
use std::io::Write;
use std::path::Path;

use dianoia::dianoia_core::session::run_session;
use dianoia::dianoia_host::world_by_name;
use dianoia::{Mind, SessionConfig};
use first_life::{run_life, LifeConfig};

fn hex(bytes: &[u8]) -> String {
    let mut s = String::new();
    for b in bytes {
        s.push_str(&format!("{b:02x}"));
    }
    s
}

fn write_bin(path: &Path, bytes: &[u8]) {
    let mut f = File::create(path).expect("create");
    f.write_all(bytes).unwrap();
}

fn sha256_hex(data: &[u8]) -> String {
    hex(&sha256_impl(data))
}

fn sha256_impl(data: &[u8]) -> [u8; 32] {
    const K: [u32; 64] = [
        0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
        0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
        0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
        0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
        0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
        0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
        0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
        0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
    ];
    let mut h: [u32; 8] = [
        0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19,
    ];
    let bit_len = (data.len() as u64) * 8;
    let mut msg = data.to_vec();
    msg.push(0x80);
    while (msg.len() % 64) != 56 {
        msg.push(0);
    }
    msg.extend_from_slice(&bit_len.to_be_bytes());
    for chunk in msg.chunks_exact(64) {
        let mut w = [0u32; 64];
        for i in 0..16 {
            w[i] = u32::from_be_bytes(chunk[i * 4..i * 4 + 4].try_into().unwrap());
        }
        for i in 16..64 {
            let s0 = w[i - 15].rotate_right(7) ^ w[i - 15].rotate_right(18) ^ (w[i - 15] >> 3);
            let s1 = w[i - 2].rotate_right(17) ^ w[i - 2].rotate_right(19) ^ (w[i - 2] >> 10);
            w[i] = w[i - 16]
                .wrapping_add(s0)
                .wrapping_add(w[i - 7])
                .wrapping_add(s1);
        }
        let mut a = h[0];
        let mut b = h[1];
        let mut c = h[2];
        let mut d = h[3];
        let mut e = h[4];
        let mut f = h[5];
        let mut g = h[6];
        let mut hh = h[7];
        for i in 0..64 {
            let s1 = e.rotate_right(6) ^ e.rotate_right(11) ^ e.rotate_right(25);
            let ch = (e & f) ^ ((!e) & g);
            let t1 = hh
                .wrapping_add(s1)
                .wrapping_add(ch)
                .wrapping_add(K[i])
                .wrapping_add(w[i]);
            let s0 = a.rotate_right(2) ^ a.rotate_right(13) ^ a.rotate_right(22);
            let maj = (a & b) ^ (a & c) ^ (b & c);
            let t2 = s0.wrapping_add(maj);
            hh = g;
            g = f;
            f = e;
            e = d.wrapping_add(t1);
            d = c;
            c = b;
            b = a;
            a = t1.wrapping_add(t2);
        }
        h[0] = h[0].wrapping_add(a);
        h[1] = h[1].wrapping_add(b);
        h[2] = h[2].wrapping_add(c);
        h[3] = h[3].wrapping_add(d);
        h[4] = h[4].wrapping_add(e);
        h[5] = h[5].wrapping_add(f);
        h[6] = h[6].wrapping_add(g);
        h[7] = h[7].wrapping_add(hh);
    }
    let mut out = [0u8; 32];
    for i in 0..8 {
        out[i * 4..i * 4 + 4].copy_from_slice(&h[i].to_be_bytes());
    }
    out
}

fn decode_hex(s: &str) -> Vec<u8> {
    let b = s.as_bytes();
    let mut out = Vec::with_capacity(32);
    for i in 0..32 {
        let hi = hex_val(b[i * 2]);
        let lo = hex_val(b[i * 2 + 1]);
        out.push((hi << 4) | lo);
    }
    out
}

fn hex_val(c: u8) -> u8 {
    match c {
        b'0'..=b'9' => c - b'0',
        b'a'..=b'f' => c - b'a' + 10,
        _ => 0,
    }
}

fn eval_rewards(cfg: &LifeConfig, mind: &Mind) -> (i64, Vec<i64>) {
    let frozen = SessionConfig {
        learn: false,
        ..SessionConfig::default()
    };
    let mut total = 0i64;
    let mut each = Vec::new();
    for i in 0..u64::from(cfg.evals) {
        let mut probe = mind.clone();
        let wseed = if cfg.world == "grid" {
            cfg.seed + 1_000_000 + i * 13
        } else {
            cfg.seed
        };
        let mut world = world_by_name(&cfg.world, wseed).expect("world");
        world.begin_episode(100_000 + i);
        let report = run_session(world.as_mut(), &mut probe, &frozen);
        total += report.total_reward;
        each.push(report.total_reward);
    }
    (total, each)
}

fn run_world(out: &Path, cfg: &LifeConfig, tag: &str) {
    let life = run_life(cfg).expect("life");
    let chain = life.ledger.to_bytes();
    let root = life.ledger.root();
    let sha = sha256_hex(&chain);
    write_bin(&out.join(format!("rust_{tag}_chain.bin")), &chain);
    write_bin(&out.join(format!("rust_{tag}_root.bin")), root.as_slice());
    write_bin(
        &out.join(format!("rust_{tag}_id_before.bin")),
        &decode_hex(&life.identity_before),
    );
    write_bin(
        &out.join(format!("rust_{tag}_id_after.bin")),
        &decode_hex(&life.identity_after),
    );

    println!("world {tag}");
    println!("{tag}-chain-root {}", hex(root.as_slice()));
    println!("{tag}-chain-sha {sha}");
    println!("{tag}-chain-len {}", chain.len());
    println!("{tag}-identity-before {}", life.identity_before);
    println!("{tag}-identity-after {}", life.identity_after);
    println!("{tag}-steps {}", life.steps);
    println!("{tag}-concepts {}", life.concepts);
    println!("{tag}-baseline {}", life.baseline_reward);
    println!("{tag}-trained {}", life.trained_reward);
    println!(
        "{tag}-concept-referential {}/{}",
        life.concept_referential_steps, life.total_steps
    );

    let blank = Mind::blank(cfg.seed);
    let (base_sum, base_each) = eval_rewards(cfg, &blank);
    println!("{tag}-eval-blank-sum {base_sum}");
    for (i, r) in base_each.iter().enumerate() {
        println!("{tag}-eval-blank {i} {r}");
    }

    let train = SessionConfig {
        learn: true,
        ..SessionConfig::default()
    };
    let mut mind = Mind::blank(cfg.seed);
    let mut terminal_credits = 0u32;
    let mut referential = 0usize;
    let mut steps = 0usize;
    for session in 0..cfg.sessions {
        let mut world = world_by_name(&cfg.world, cfg.seed).expect("world");
        world.begin_episode(u64::from(session));
        let report = run_session(world.as_mut(), &mut mind, &train);
        let last = report.records.last().map(|r| r.reward).unwrap_or(0);
        let terminal = report.records.last().map(|r| r.terminal).unwrap_or(false);
        if terminal && last != 0 && cfg.world == "grid" {
            terminal_credits += 1;
        }
        for r in &report.records {
            steps += 1;
            if r.reason.contains("concept") {
                referential += 1;
            }
        }
        println!(
            "{tag}-session {session} reward {} concepts {} steps {} last {last} terminal {terminal} id {} tr {}",
            report.total_reward,
            report.concepts_after,
            report.steps,
            hex(report.identity_after.as_bytes()),
            hex(report.transcript.as_bytes())
        );
        if session == 0 {
            if let Some(r) = report.records.first() {
                println!("{tag}-session0-reason0 {}", r.reason);
            }
        }
    }
    let (trained_sum, trained_each) = eval_rewards(cfg, &mind);
    println!("{tag}-eval-trained-sum {trained_sum}");
    for (i, r) in trained_each.iter().enumerate() {
        println!("{tag}-eval-trained {i} {r}");
    }
    println!("{tag}-trace-referential {referential}/{steps}");
    println!("{tag}-apply-terminal-sessions {terminal_credits}/{}", cfg.sessions);
    if base_sum != life.baseline_reward || trained_sum != life.trained_reward {
        eprintln!("{tag} eval replay disagrees with run_life");
        std::process::exit(6);
    }
}

fn main() {
    let outdir = std::env::args().nth(1).expect("outdir");
    let out = Path::new(&outdir);
    let bandit = LifeConfig::bandit();
    run_world(out, &bandit, "bandit");
    let grid = LifeConfig {
        world: "grid".into(),
        seed: 1,
        sessions: 20,
        evals: 8,
    };
    run_world(out, &grid, "grid");
}
