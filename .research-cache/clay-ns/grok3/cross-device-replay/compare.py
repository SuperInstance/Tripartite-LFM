#!/usr/bin/env python3
"""Compare Rust, C, and GPU outputs. Prints two-number counts."""
import hashlib
import pathlib
import sys

root = pathlib.Path(sys.argv[1])

def read(name):
    return (root / name).read_bytes()

def cmp_pair(label, a, b):
    ba, bb = read(a), read(b)
    same = ba == bb
    print(f"{label} bytes_a={len(ba)} bytes_b={len(bb)} identical={int(same)}")
    return same

fails = []
# instrument: C vs Rust
for arm, rust, cpu in [
    ("L1", "rust_l1.bin", "cpu_l1.bin"),
    ("L2", "rust_l2.bin", "cpu_l2.bin"),
    ("L3", "rust_l3.bin", "cpu_l3.bin"),
    ("L4", "rust_l4.bin", "cpu_l4.bin"),
    ("L5draws", "rust_l5_draws.bin", "cpu_l5_draws.bin"),
    ("L5salts", "rust_l5_salts.bin", "cpu_l5_salts.bin"),
    ("L6", "rust_l6.bin", "cpu_l6.bin"),
]:
    if not cmp_pair(f"INSTRUMENT {arm} rust-vs-cpu", rust, cpu):
        fails.append(f"INSTRUMENT {arm}")

abc = hashlib.sha256(b"abc").digest()
chain = read("life-chain.bin")
chain_sha = hashlib.sha256(chain).digest()
print(f"sha256sum-equivalent chain {chain_sha.hex()} bytes={len(chain)}")
if read("cpu_l7_abc.bin") != abc:
    fails.append("INSTRUMENT L7 abc cpu")
    print("INSTRUMENT L7 abc cpu identical=0")
else:
    print("INSTRUMENT L7 abc cpu identical=1")
if read("cpu_l7_chain.bin") != chain_sha:
    fails.append("INSTRUMENT L7 chain cpu")
    print("INSTRUMENT L7 chain cpu identical=0")
else:
    print("INSTRUMENT L7 chain cpu identical=1")

gpu_pairs = [
    ("L1", "cpu_l1.bin", "gpu_l1.bin"),
    ("L2", "cpu_l2.bin", "gpu_l2.bin"),
    ("L3", "cpu_l3.bin", "gpu_l3.bin"),
    ("L4", "cpu_l4.bin", "gpu_l4.bin"),
    ("L5draws", "cpu_l5_draws.bin", "gpu_l5_draws.bin"),
    ("L5salts", "cpu_l5_salts.bin", "gpu_l5_salts.bin"),
    ("L6", "cpu_l6.bin", "gpu_l6.bin"),
    ("L7abc", "cpu_l7_abc.bin", "gpu_l7_abc.bin"),
    ("L7chain", "cpu_l7_chain.bin", "gpu_l7_chain.bin"),
]
agree = 0
for arm, cpu, gpu in gpu_pairs:
    if cmp_pair(f"GPU {arm} cpu-vs-gpu", cpu, gpu):
        agree += 1
    else:
        fails.append(f"KILL {arm}")
print(f"GPU_ARMS_AGREE={agree}/{len(gpu_pairs)}")
recorded = "6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48"
print(f"CHAIN_SHA_MATCHES_RECORDED={int(chain_sha.hex() == recorded)}")
if chain_sha.hex() != recorded:
    fails.append("K-ANCHOR chain sha")
if fails:
    print("VERDICT FAIL " + ",".join(fails))
    sys.exit(1)
print("VERDICT integer arms agree with both oracles")
