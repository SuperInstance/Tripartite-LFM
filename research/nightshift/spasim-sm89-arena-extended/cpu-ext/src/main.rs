//! CPU reference for the arena extension.
//!
//! full SEED MODE N U TICKS
//!   pinned-order final and tape digest per universe.
//! tick1 SEED MODE N U
//!   pinned and rewind tick-1 D_1 per universe.
//!   rewind resets the stream to the post-seed state after init.

use spasim_gpu::rng::Rng;
use spasim_gpu::sha::hex;
use spasim_gpu::sim::{run, Universe};

fn usage() -> ! {
    eprintln!("usage: spasim-cpu-ext full SEED MODE N U TICKS | tick1 SEED MODE N U");
    std::process::exit(2);
}

fn parse_u64(s: &str) -> u64 {
    s.parse().unwrap_or_else(|_| usage())
}

fn parse_usize(s: &str) -> usize {
    s.parse().unwrap_or_else(|_| usage())
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() < 2 {
        usage();
    }
    match args[1].as_str() {
        "full" if args.len() == 7 => {
            let seed = parse_u64(&args[2]);
            let mode = parse_u64(&args[3]) as u8;
            let n = parse_usize(&args[4]);
            let u = parse_usize(&args[5]);
            let ticks = parse_u64(&args[6]) as u32;
            for i in 0..u {
                let (_d, final_d, tape_d) = run(seed, i as u64, mode, n, ticks);
                println!(
                    "cpu u{i} final={} tape={}",
                    hex(&final_d),
                    hex(&tape_d)
                );
            }
            println!("RESULT ok=1 u={u}");
        }
        "tick1" if args.len() == 6 => {
            let seed = parse_u64(&args[2]);
            let mode = parse_u64(&args[3]) as u8;
            let n = parse_usize(&args[4]);
            let u = parse_usize(&args[5]);
            let mut diverged = 0usize;
            for i in 0..u {
                let mut pinned = Universe::new(seed, i as u64, mode, n);
                pinned.step();
                let pinned_d = pinned.state_digest();

                let mut rewind = Universe::new(seed, i as u64, mode, n);
                rewind.rng = Rng::for_universe(seed, i as u64);
                rewind.step();
                let rewind_d = rewind.state_digest();

                let differ = pinned_d != rewind_d;
                if differ {
                    diverged += 1;
                }
                println!(
                    "cpu u{i} pinned={} rewind={} diverged={}",
                    hex(&pinned_d),
                    hex(&rewind_d),
                    if differ { 1 } else { 0 }
                );
            }
            println!("RESULT diverged={diverged} scored={u}");
        }
        _ => usage(),
    }
}
