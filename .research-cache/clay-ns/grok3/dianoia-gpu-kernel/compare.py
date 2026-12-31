#!/usr/bin/env python3
"""Compare Rust, C, and GPU life outputs. Rates carry numerator and denominator."""
import sys
from pathlib import Path

out = Path(sys.argv[1])

def read(name):
    p = out / name
    return p.read_bytes() if p.exists() else None

def cmp_pair(label, a, b):
    if a is None or b is None:
        print(f"{label} MISSING")
        return False
    n = min(len(a), len(b))
    same = sum(1 for i in range(n) if a[i] == b[i])
    ok = a == b
    print(f"{label} {'EQUAL' if ok else 'DIFF'} {same}/{max(len(a), len(b))} bytes lens {len(a)}/{len(b)}")
    return ok

rust_chain = read("rust_chain.bin")
cpu_chain = read("cpu_chain.bin")
gpu_chain = read("gpu_chain.bin")
checks = []
checks.append(cmp_pair("rust-vs-cpu chain", rust_chain, cpu_chain))
checks.append(cmp_pair("rust-vs-cpu root", read("rust_root.bin"), read("cpu_root.bin")))
checks.append(cmp_pair("rust-vs-cpu id-before", read("rust_id_before.bin"), read("cpu_id_before.bin")))
checks.append(cmp_pair("rust-vs-cpu id-after", read("rust_id_after.bin"), read("cpu_id_after.bin")))
host_ok = all(checks)
print(f"host-oracle agreement {sum(checks)}/{len(checks)}")
if not host_ok:
    print("INSTRUMENT FAILURE host oracles disagree")
    sys.exit(8)

gpu_checks = []
gpu_checks.append(cmp_pair("gpu-vs-cpu chain", gpu_chain, cpu_chain))
gpu_checks.append(cmp_pair("gpu-vs-cpu root", read("gpu_root.bin"), read("cpu_root.bin")))
gpu_checks.append(cmp_pair("gpu-vs-cpu id-before", read("gpu_id_before.bin"), read("cpu_id_before.bin")))
gpu_checks.append(cmp_pair("gpu-vs-cpu id-after", read("gpu_id_after.bin"), read("cpu_id_after.bin")))
gpu_checks.append(cmp_pair("gpu-vs-rust chain", gpu_chain, rust_chain))
gpu_checks.append(cmp_pair("gpu-vs-rust root", read("gpu_root.bin"), read("rust_root.bin")))
print(f"gpu agreement {sum(gpu_checks)}/{len(gpu_checks)}")
recorded = bytes.fromhex("a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e")
gpu_root = read("gpu_root.bin")
if gpu_root == recorded:
    print("GPU chain root equals recorded a07e1d71")
else:
    print("GPU chain root differs from recorded a07e1d71")
if all(gpu_checks) and gpu_root == recorded and gpu_chain is not None and len(gpu_chain) == 2445:
    print("K-BITIDENT does not fire")
    print("K-LIFE-REPLAY holds")
    sys.exit(0)
print("K-BITIDENT FIRES or K-LIFE-REPLAY stays open")
sys.exit(9)
