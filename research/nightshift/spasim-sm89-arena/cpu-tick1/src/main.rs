//! kat01 tick-1 digests from the CPU reference.
//! pinned: stream left after the 6N init draws.
//! rewind: stream reset to the post-seed state before the tick (S2 hazard).

use spasim_gpu::rng::Rng;
use spasim_gpu::sha::hex;
use spasim_gpu::sim::Universe;

fn main() {
    let seed = 3237998081u64;
    let mode = 0u8;
    let n = 64usize;

    let mut pinned = Universe::new(seed, 0, mode, n);
    pinned.step();
    let pinned_d = pinned.state_digest();

    let mut rewind = Universe::new(seed, 0, mode, n);
    rewind.rng = Rng::for_universe(seed, 0);
    rewind.step();
    let rewind_d = rewind.state_digest();

    println!("CPU_PINNED_TICK1 {}", hex(&pinned_d));
    println!("CPU_REWIND_TICK1 {}", hex(&rewind_d));
    println!(
        "CPU_REWIND_DIFFERS {}",
        if pinned_d != rewind_d { 1 } else { 0 }
    );
}
