//! CPU scorer for the strengthened S2 observable.
//!
//! s2fine SEED MODE N U TICKS
//!   Tick-1 D_1, post-tick RNG state, F_1, and spec tape over TICKS,
//!   pinned order and S2 rewind, per universe.

use spasim_gpu::rng::{smix, Rng};
use spasim_gpu::sha::{hex, sha256, Sha256};
use spasim_gpu::sim::Universe;
use spasim_gpu::spec::GOLDEN;

fn usage() -> ! {
    eprintln!("usage: spasim-cpu-s2 s2fine SEED MODE N U TICKS");
    std::process::exit(2);
}

fn parse_u64(s: &str) -> u64 {
    s.parse().unwrap_or_else(|_| usage())
}

fn parse_usize(s: &str) -> usize {
    s.parse().unwrap_or_else(|_| usage())
}

/// Local replica of the spec RNG so the private xorshift state can be hashed.
#[derive(Clone)]
struct LocalRng {
    state: u64,
}

impl LocalRng {
    fn new(seed: u64) -> Self {
        let state = if seed == 0 { GOLDEN } else { seed };
        Self { state }
    }

    fn for_universe(seed: u64, u: u64) -> Self {
        Self::new(smix(seed.wrapping_add(u.wrapping_mul(GOLDEN))))
    }

    fn next_u64(&mut self) -> u64 {
        let mut x = self.state;
        x ^= x >> 12;
        x ^= x << 25;
        x ^= x >> 27;
        self.state = x;
        x.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }
}

fn finer(uni: &Universe, rng_state: u64) -> [u8; 32] {
    let mut b = uni.canonical_bytes();
    b.extend_from_slice(&rng_state.to_le_bytes());
    sha256(&b)
}

fn advance_tick(rng: &mut LocalRng, n: usize, deaths: u64) {
    for _ in 0..n {
        let _ = rng.next_u64();
    }
    for _ in 0..deaths {
        for _ in 0..5 {
            let _ = rng.next_u64();
        }
    }
}

struct Tick1 {
    d1: [u8; 32],
    rng: u64,
    f1: [u8; 32],
}

fn tick1(seed: u64, u: u64, mode: u8, n: usize, rewind: bool) -> Tick1 {
    let mut uni = Universe::new(seed, u, mode, n);
    let mut local = LocalRng::for_universe(seed, u);
    if rewind {
        uni.rng = Rng::for_universe(seed, u);
    } else {
        for _ in 0..(6 * n) {
            let _ = local.next_u64();
        }
    }
    let dead_before = uni.dead;
    uni.step();
    let deaths = uni.dead - dead_before;
    advance_tick(&mut local, n, deaths);
    Tick1 {
        d1: uni.state_digest(),
        rng: local.state,
        f1: finer(&uni, local.state),
    }
}

fn tape_run(seed: u64, u: u64, mode: u8, n: usize, ticks: u32, rewind: bool) -> ([u8; 32], [u8; 32]) {
    let mut uni = Universe::new(seed, u, mode, n);
    if rewind {
        uni.rng = Rng::for_universe(seed, u);
    }
    let mut tape = Sha256::new();
    let d0 = uni.state_digest();
    tape.update(&d0);
    let mut last = d0;
    for _ in 0..ticks {
        uni.step();
        last = uni.state_digest();
        tape.update(&last);
    }
    (last, tape.finalize())
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() != 7 || args[1] != "s2fine" {
        usage();
    }
    let seed = parse_u64(&args[2]);
    let mode = parse_u64(&args[3]) as u8;
    let n = parse_usize(&args[4]);
    let u_count = parse_usize(&args[5]);
    let ticks = parse_u64(&args[6]) as u32;
    let mut d1_caught = 0usize;
    let mut f1_caught = 0usize;
    let mut tape_caught = 0usize;
    for i in 0..u_count {
        let p = tick1(seed, i as u64, mode, n, false);
        let r = tick1(seed, i as u64, mode, n, true);
        let (p_final, p_tape) = tape_run(seed, i as u64, mode, n, ticks, false);
        let (r_final, r_tape) = tape_run(seed, i as u64, mode, n, ticks, true);
        let d1_div = p.d1 != r.d1;
        let f1_div = p.f1 != r.f1;
        let tape_div = p_tape != r_tape;
        if d1_div {
            d1_caught += 1;
        }
        if f1_div {
            f1_caught += 1;
        }
        if tape_div {
            tape_caught += 1;
        }
        println!(
            "s2fine u{i} pinned_D1={} rewind_D1={} D1_diverged={} pinned_rng={} rewind_rng={} pinned_F1={} rewind_F1={} F1_diverged={}",
            hex(&p.d1),
            hex(&r.d1),
            if d1_div { 1 } else { 0 },
            p.rng,
            r.rng,
            hex(&p.f1),
            hex(&r.f1),
            if f1_div { 1 } else { 0 }
        );
        println!(
            "s2tape u{i} ticks={ticks} pinned_final={} rewind_final={} pinned_tape={} rewind_tape={} tape_diverged={}",
            hex(&p_final),
            hex(&r_final),
            hex(&p_tape),
            hex(&r_tape),
            if tape_div { 1 } else { 0 }
        );
    }
    println!(
        "RESULT scored={u_count} d1_caught={d1_caught} f1_caught={f1_caught} tape_caught={tape_caught}"
    );
}
