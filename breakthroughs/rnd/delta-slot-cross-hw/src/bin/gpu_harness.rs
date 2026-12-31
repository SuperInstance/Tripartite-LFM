//! gpu_harness -- the CPU<->GPU bit-identity driver for spike P0.3.
//!
//! This binary is the HARNESS side of the experiment (std is allowed here; the
//! core math lives in the no_std library and stays zero-dependency).
//!
//! It
//!   1. builds the test vector suite (published goldens, 10^5 random trit
//!      vectors across widths 32/64/256/1024, K-boundary adversarial cases),
//!   2. computes the CPU reference receipts with the library,
//!   3. runs the CUDA binary (cuda/gpu_receipts) over the same vectors,
//!   4. compares the 16-byte receipts BYTE FOR BYTE and reports PASS/FAIL,
//!   5. repeats a batch 100 times to test run-to-run determinism.
//!
//! The CUDA binary computes the DELTA_SLOT and its FNV-1a128 receipt ON THE
//! GPU, so this is a genuine two-device comparison of a 16-byte digest --
//! not the host hashing the GPU's payload.

use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

use delta_slot_cross_hw::{
    canonical_slot, fnv1a128, project_k, project_k_exact, splitmix32, Vector,
};

/// Base constant of the recorded suite-seed derivation (see seeds.json).
const SUITE_BASE: u32 = 0xC0FF_EE00;
/// The four suite widths.
const WIDTHS: [u32; 4] = [32, 64, 256, 1024];
/// Random vectors per width (4 x 25_000 = 100_000).
const PER_WIDTH: usize = 25_000;
/// K-boundary adversarial cases: the audit's K=133,144 +/- 1, the exact
/// boundary, and the two 16-aligned tile boundaries around it.
const KBOUND: [u32; 5] = [133_136, 133_143, 133_144, 133_145, 133_152];
/// Seeds used for the K-boundary cases.
const KBOUND_SEEDS: [u32; 4] = [0xDE03, 0x1234_5678, 0xABCD_EF01, 0x0BAD_C0DE];
/// Repeats per determinism batch.
const REPEATS: usize = 100;
/// Vectors in the determinism batch.
const DET_VECTORS: usize = 32;

/// The recorded deterministic seed of suite vector (width index, index).
pub fn suite_seed(width_idx: u32, i: u32) -> u32 {
    splitmix32(SUITE_BASE ^ width_idx.wrapping_mul(0x9E37_79B9).wrapping_add(i))
}

/// One CUDA output record (48 bytes on disk).
#[derive(Clone)]
struct GpuRec {
    a: u64,
    b: u64,
    rcpt: [u8; 16],
}

fn hex(b: &[u8]) -> String {
    let mut s = String::with_capacity(b.len() * 2);
    for x in b {
        s.push_str(&format!("{:02x}", x));
    }
    s
}

/// The CPU reference receipt for a vector.
fn cpu_receipt(v: &Vector, words: &mut Vec<u32>) -> ([u8; 48], [u8; 16]) {
    words.clear();
    words.resize(v.words_for(), 0);
    v.fill_words(words);
    let p = project_k(words, v.k, v.t);
    let slot = canonical_slot(v, p.dot.to_bits(), p.dot2.to_bits());
    let rcpt = fnv1a128(&slot);
    (slot, rcpt)
}

fn write_jobs(path: &Path, mode: u32, vectors: &[Vector]) -> std::io::Result<()> {
    let mut buf: Vec<u8> = Vec::with_capacity(16 + 16 * vectors.len());
    buf.extend_from_slice(&0x4853_4344u32.to_le_bytes());
    buf.extend_from_slice(&mode.to_le_bytes());
    buf.extend_from_slice(&(vectors.len() as u32).to_le_bytes());
    buf.extend_from_slice(&0u32.to_le_bytes());
    for v in vectors {
        buf.extend_from_slice(&v.seed.to_le_bytes());
        buf.extend_from_slice(&v.k.to_le_bytes());
        buf.extend_from_slice(&v.t.to_le_bytes());
        buf.extend_from_slice(&0u32.to_le_bytes());
    }
    fs::write(path, buf)
}

fn read_out(path: &Path, expect: usize) -> std::io::Result<Vec<GpuRec>> {
    let buf = fs::read(path)?;
    if buf.len() < 16 {
        return Err(std::io::Error::new(
            std::io::ErrorKind::InvalidData,
            "output file too short",
        ));
    }
    let n = u32::from_le_bytes(buf[4..8].try_into().unwrap()) as usize;
    if n != expect {
        return Err(std::io::Error::new(
            std::io::ErrorKind::InvalidData,
            format!("output count {} != expected {}", n, expect),
        ));
    }
    let mut out = Vec::with_capacity(n);
    for i in 0..n {
        let o = 16 + i * 48;
        let mut rc = [0u8; 16];
        rc.copy_from_slice(&buf[o + 16..o + 32]);
        out.push(GpuRec {
            a: u64::from_le_bytes(buf[o..o + 8].try_into().unwrap()),
            b: u64::from_le_bytes(buf[o + 8..o + 16].try_into().unwrap()),
            rcpt: rc,
        });
    }
    Ok(out)
}

/// Run the CUDA binary over the vectors and read back its receipts.
fn run_gpu(bin: &Path, mode: u32, vectors: &[Vector], work: &Path) -> Result<Vec<GpuRec>, String> {
    let jobs = work.join(format!("jobs-m{}.bin", mode));
    let out = work.join(format!("out-m{}.bin", mode));
    write_jobs(&jobs, mode, vectors).map_err(|e| format!("write jobs: {}", e))?;
    let st = Command::new(bin)
        .arg(mode.to_string())
        .arg(&jobs)
        .arg(&out)
        .output()
        .map_err(|e| format!("spawn {:?}: {}", bin, e))?;
    if !st.status.success() {
        return Err(format!(
            "gpu binary failed ({}): {}",
            st.status,
            String::from_utf8_lossy(&st.stderr)
        ));
    }
    read_out(&out, vectors.len()).map_err(|e| format!("read out: {}", e))
}

/// The CPU half of the comparison, shared by every mode.
struct CpuSide {
    slots: Vec<[u8; 48]>,
    rcpts: Vec<[u8; 16]>,
    dots: Vec<u64>,
    dot2s: Vec<u64>,
}

fn cpu_side(vectors: &[Vector]) -> CpuSide {
    let mut words: Vec<u32> = Vec::new();
    let mut slots = Vec::with_capacity(vectors.len());
    let mut rcpts = Vec::with_capacity(vectors.len());
    let mut dots = Vec::with_capacity(vectors.len());
    let mut dot2s = Vec::with_capacity(vectors.len());
    for v in vectors {
        let (slot, rcpt) = cpu_receipt(v, &mut words);
        slots.push(slot);
        rcpts.push(rcpt);
        let p = project_k(&words, v.k, v.t);
        // Third implementation: the checked i64 oracle must agree with the
        // wrapping two-limb path bit for bit (it never overflows at these K).
        let pe = project_k_exact(&words, v.k, v.t).expect("i64 oracle overflow");
        assert_eq!(
            pe.dot.to_bits(),
            p.dot.to_bits(),
            "wrapping vs exact mismatch at seed {:#010x} k={}",
            v.seed,
            v.k
        );
        assert_eq!(pe.dot2.to_bits(), p.dot2.to_bits());
        dots.push(p.dot.to_bits());
        dot2s.push(p.dot2.to_bits());
    }
    CpuSide {
        slots,
        rcpts,
        dots,
        dot2s,
    }
}

/// Compare one mode's GPU receipts against the CPU receipts.
fn compare(label: &str, vectors: &[Vector], cpu: &CpuSide, gpu: &[GpuRec]) -> (usize, usize) {
    let mut pass = 0usize;
    let mut fail = 0usize;
    for (i, v) in vectors.iter().enumerate() {
        if gpu[i].rcpt == cpu.rcpts[i] {
            pass += 1;
        } else {
            fail += 1;
            if fail <= 5 {
                println!(
                    "MISMATCH [{}] seed={:#010x} k={} t={} | cpu dot={:#018x} dot2={:#018x} rcpt={} | gpu dot={:#018x} dot2={:#018x} rcpt={}",
                    label,
                    v.seed,
                    v.k,
                    v.t,
                    cpu.dots[i],
                    cpu.dot2s[i],
                    hex(&cpu.rcpts[i]),
                    gpu[i].a,
                    gpu[i].b,
                    hex(&gpu[i].rcpt)
                );
            }
        }
    }
    (pass, fail)
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let bin: PathBuf = args
        .get(1)
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from("cuda/gpu_receipts"));
    let work: PathBuf = args
        .get(2)
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from("scratch"));
    let _ = fs::create_dir_all(&work);

    // ---- the suite -------------------------------------------------------
    let mut vectors: Vec<Vector> = Vec::new();
    let mut labels: Vec<&str> = Vec::new();

    // (a) the published golden: seed 0xDE03, 1024 trits, step 0.
    vectors.push(Vector::new(0xDE03, 1024, 0));
    labels.push("golden");

    // (b) 10^5 random trit vectors across the four widths.
    for (wi, w) in WIDTHS.iter().enumerate() {
        for i in 0..PER_WIDTH {
            vectors.push(Vector::new(suite_seed(wi as u32, i as u32), *w, 0));
            labels.push("random");
        }
    }

    // (c) K-boundary adversarial cases.
    for k in KBOUND {
        for s in KBOUND_SEEDS {
            vectors.push(Vector::new(s, k, 0));
            labels.push("kbound");
        }
    }

    // (d) a second chirp step (t != 0) to cover the t-dependence.
    for i in 0..64u32 {
        vectors.push(Vector::new(suite_seed(3, i), 256, 1 + i % 7));
        labels.push("tstep");
    }

    let cpu = cpu_side(&vectors);

    // The published golden slot must be reproduced byte for byte.
    let golden_file = PathBuf::from("goldens/delta_slot_48_ternary.bin");
    match fs::read(&golden_file) {
        Ok(g) => {
            let same = g.len() == 48 && g[..] == cpu.slots[0][..];
            println!(
                "GOLDEN slot vs published golden file: {}",
                if same { "IDENTICAL" } else { "MISMATCH" }
            );
            println!("GOLDEN receipt: {}", hex(&cpu.rcpts[0]));
        }
        Err(e) => println!("GOLDEN file unreadable ({}): {}", golden_file.display(), e),
    }

    println!("SUITE vectors: {}", vectors.len());

    // ---- mode 1: two-limb Q32.32 kernel --------------------------------
    let mut gpu_limb: Option<Vec<GpuRec>> = None;
    match run_gpu(&bin, 1, &vectors, &work) {
        Ok(gpu) => {
            gpu_limb = Some(gpu.clone());
            let (p, f) = compare("limb", &vectors, &cpu, &gpu);
            println!(
                "MODE limb  (two-limb Q32.32, add.cc/addc): PASS {} FAIL {}",
                p, f
            );
            let mut by_label_pass = [0usize; 4];
            let mut by_label_fail = [0usize; 4];
            for (i, l) in labels.iter().enumerate() {
                let idx = match *l {
                    "golden" => 0,
                    "random" => 1,
                    "kbound" => 2,
                    _ => 3,
                };
                if gpu[i].rcpt == cpu.rcpts[i] {
                    by_label_pass[idx] += 1;
                } else {
                    by_label_fail[idx] += 1;
                }
            }
            println!(
                "  by group: golden {}/{}, random {}/{}, kbound {}/{}, tstep {}/{}",
                by_label_pass[0],
                by_label_fail[0],
                by_label_pass[1],
                by_label_fail[1],
                by_label_pass[2],
                by_label_fail[2],
                by_label_pass[3],
                by_label_fail[3]
            );
        }
        Err(e) => println!("MODE limb FAILED TO RUN: {}", e),
    }

    // ---- mode 2: byte-sliced INT8 mma kernel ----------------------------
    let mut gpu_wmma: Option<Vec<GpuRec>> = None;
    match run_gpu(&bin, 2, &vectors, &work) {
        Ok(gpu) => {
            gpu_wmma = Some(gpu.clone());
            let (p, f) = compare("wmma", &vectors, &cpu, &gpu);
            println!(
                "MODE wmma  (byte-sliced INT8 mma.m16n8k16): PASS {} FAIL {}",
                p, f
            );
        }
        Err(e) => println!("MODE wmma FAILED TO RUN: {}", e),
    }

    // ---- mode 3: mma accumulator overflow probe --------------------------
    let probe: Vec<Vector> = KBOUND
        .iter()
        .flat_map(|k| {
            [0xDE03u32, 0x1234_5678u32]
                .iter()
                .map(move |s| Vector::new(*s, *k, 0))
        })
        .collect();
    match run_gpu(&bin, 3, &probe, &work) {
        Ok(gpu) => {
            for (i, v) in probe.iter().enumerate() {
                // The probe accumulates 127*127 per element through the mma
                // s32 accumulator, in 16-element tiles.
                let tiles = (v.k + 15) / 16;
                let exact = (tiles as u64) * 16 * 127 * 127;
                let expect = (exact % (1u64 << 32)) as u32;
                println!(
                    "PROBE k={} tiles={} measured={:#010x} expected={:#010x} {}",
                    v.k,
                    tiles,
                    gpu[i].a as u32,
                    expect,
                    if gpu[i].a as u32 == expect {
                        "MATCH"
                    } else {
                        "MISMATCH"
                    }
                );
            }
        }
        Err(e) => println!("MODE probe FAILED TO RUN: {}", e),
    }

    // ---- determinism runtime: 100 repeats of one batch -------------------
    let det: Vec<Vector> = (0..DET_VECTORS)
        .map(|i| {
            let wi = (i % 4) as u32;
            Vector::new(suite_seed(wi, i as u32), WIDTHS[wi as usize], 0)
        })
        .collect();
    let mut first: Option<Vec<[u8; 16]>> = None;
    let mut identical = true;
    let mut runs = 0usize;
    for r in 0..REPEATS {
        match run_gpu(&bin, 1, &det, &work) {
            Ok(gpu) => {
                let cur: Vec<[u8; 16]> = gpu.iter().map(|g| g.rcpt).collect();
                match &first {
                    None => first = Some(cur),
                    Some(f) => {
                        if *f != cur {
                            identical = false;
                            println!("RUNTIME DIVERGENCE at repeat {}", r);
                        }
                    }
                }
                runs += 1;
            }
            Err(e) => {
                println!("RUNTIME repeat {} failed: {}", r, e);
                identical = false;
            }
        }
    }
    println!(
        "RUNTIME determinism: {} repeats x {} vectors, identical = {}",
        runs, DET_VECTORS, identical
    );

    // ---- the receipts table ---------------------------------------------
    println!();
    println!("RECEIPTS TABLE (16-byte FNV-1a128 receipt over the 48-byte DELTA_SLOT)");
    println!(
        "{:<10} {:>8} {:>4} | {:<32} {:<32} {:<32} verdict",
        "seed", "k", "t", "cpu receipt", "gpu limb receipt", "gpu wmma receipt"
    );
    let mut show: Vec<usize> = vec![0];
    for wi in 0..WIDTHS.len() {
        show.push(1 + wi * PER_WIDTH);
    }
    // the K-boundary block
    let kbound_start = 1 + WIDTHS.len() * PER_WIDTH;
    for i in 0..KBOUND.len() {
        show.push(kbound_start + i * KBOUND_SEEDS.len());
    }
    for &i in &show {
        let v = &vectors[i];
        let cpu_r = hex(&cpu.rcpts[i]);
        let l = gpu_limb
            .as_ref()
            .map(|g| hex(&g[i].rcpt))
            .unwrap_or_else(|| "-".to_string());
        let w = gpu_wmma
            .as_ref()
            .map(|g| hex(&g[i].rcpt))
            .unwrap_or_else(|| "-".to_string());
        let verdict = if cpu_r == l && cpu_r == w {
            "IDENTICAL"
        } else {
            "MISMATCH"
        };
        println!(
            "{:#010x} {:>8} {:>4} | {:<32} {:<32} {:<32} {}",
            v.seed, v.k, v.t, cpu_r, l, w, verdict
        );
    }
}
