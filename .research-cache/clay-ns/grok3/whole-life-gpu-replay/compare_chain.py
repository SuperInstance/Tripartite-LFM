#!/usr/bin/env python3
"""Compare CPU crate and GPU receipt-chain images. Rates carry denominators."""
import hashlib
import sys
from pathlib import Path

out = Path(sys.argv[1])
RECORDED_ROOT = bytes.fromhex(
    "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e"
)
RECORDED_SHA = "6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48"


def parse(buf: bytes):
    if buf[:4] != b"RLDG" or buf[4] != 1:
        raise SystemExit(f"bad ledger magic/version: {buf[:5]!r}")
    count = int.from_bytes(buf[5:13], "little")
    root = buf[13:45]
    off = 45
    recs = []
    for i in range(count):
        if off + 8 > len(buf):
            raise SystemExit(f"truncated row length at receipt {i}")
        row_len = int.from_bytes(buf[off : off + 8], "little")
        off += 8
        row = buf[off : off + row_len]
        off += row_len
        head = buf[off : off + 32]
        off += 32
        if len(row) != row_len or len(head) != 32:
            raise SystemExit(f"truncated receipt {i}")
        recs.append((row, head))
    if off != len(buf):
        raise SystemExit(f"trailing bytes: parsed {off} of {len(buf)}")
    return count, root, recs


def agree_bytes(a: bytes, b: bytes) -> str:
    n = max(len(a), len(b))
    same = sum(1 for i in range(min(len(a), len(b))) if a[i] == b[i])
    if len(a) != len(b):
        same = min(same, min(len(a), len(b)))
    return f"{same}/{n}"


cpu = (out / "cpu_chain.bin").read_bytes()
gpu = (out / "gpu_chain.bin").read_bytes()
cpu_sha = hashlib.sha256(cpu).hexdigest()
gpu_sha = hashlib.sha256(gpu).hexdigest()
print(f"cpu-bytes {len(cpu)} sha {cpu_sha}")
print(f"gpu-bytes {len(gpu)} sha {gpu_sha}")
print(f"to_bytes {'EQUAL' if cpu == gpu else 'DIFF'} {agree_bytes(cpu, gpu)} bytes")

cpu_count, cpu_root, cpu_recs = parse(cpu)
gpu_count, gpu_root, gpu_recs = parse(gpu)
print(f"cpu-root {cpu_root.hex()}")
print(f"gpu-root {gpu_root.hex()}")
print(
    f"root {'EQUAL' if cpu_root == gpu_root else 'DIFF'} {agree_bytes(cpu_root, gpu_root)} bytes"
)
print(f"recorded-root {'EQUAL' if gpu_root == RECORDED_ROOT else 'DIFF'}")
print(f"recorded-sha {'EQUAL' if gpu_sha == RECORDED_SHA and cpu_sha == RECORDED_SHA else 'DIFF'}")
print(f"receipt-count cpu {cpu_count} gpu {gpu_count}")

matched = 0
n = max(cpu_count, gpu_count)
for i in range(n):
    if i >= len(cpu_recs) or i >= len(gpu_recs):
        print(f"receipt {i} MISSING")
        continue
    crow, chead = cpu_recs[i]
    grow, ghead = gpu_recs[i]
    row_ok = crow == grow
    head_ok = chead == ghead
    if row_ok and head_ok:
        matched += 1
        status = "GPU-CERTIFIED"
    else:
        status = "DISAGREE"
    print(
        f"receipt {i} {status} row {agree_bytes(crow, grow)} head {agree_bytes(chead, ghead)}"
    )

print(f"receipts matched {matched}/{n}")
chain_ok = (
    cpu == gpu
    and cpu_root == gpu_root == RECORDED_ROOT
    and cpu_sha == gpu_sha == RECORDED_SHA
    and matched == 20
    and cpu_count == 20
    and gpu_count == 20
    and len(cpu) == 2445
    and len(gpu) == 2445
)
if chain_ok:
    print("K-BITIDENT chain image does not fire")
    sys.exit(0)
print("K-BITIDENT FIRES")
sys.exit(9)
