#!/usr/bin/env python3
"""Compare CPU crate and GPU life images for bandit and grid. Rates carry denominators."""
import hashlib
import sys
from pathlib import Path

out = Path(sys.argv[1])

ANCHORS = {
    "bandit": {
        "root": "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e",
        "sha": "6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48",
        "baseline": -142,
        "trained": 230,
        "referential": (1240, 1280),
        "apply": 0,
        "blank": [-16, -12, -24, -18, -26, -16, -20, -10],
        "trained_eps": [42, 30, 22, 22, 22, 36, 20, 36],
    },
    "grid": {
        "root": "e6eb34103b89dc9f4fb7b5360f33462fcc8a4eb58a385c24a76d6bdbff321e9b",
        "sha": "7e02ddca366ad2e7ba01e4f891ed1d7bb75e991dd610ba34cf06d81b88bb15bb",
        "baseline": -55,
        "trained": 254,
        "referential": (74, 153),
        "apply": 19,
        "blank": [-14, -3, -3, -14, -3, -12, -3, -3],
        "trained_eps": [38, 38, 38, 38, 38, 38, -12, 38],
    },
}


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


def field(text: str, key: str) -> str:
    for line in text.splitlines():
        if line.startswith(key + " "):
            return line.split(" ", 1)[1]
    raise SystemExit(f"missing {key}")


gpu_log = (out.parent / "logs" / "gpu.txt").read_text()
failed = 0

for world, anc in ANCHORS.items():
    cpu = (out / f"rust_{world}_chain.bin").read_bytes()
    gpu = (out / f"gpu_{world}_chain.bin").read_bytes()
    cpu_sha = hashlib.sha256(cpu).hexdigest()
    gpu_sha = hashlib.sha256(gpu).hexdigest()
    print(f"{world}-cpu-bytes {len(cpu)} sha {cpu_sha}")
    print(f"{world}-gpu-bytes {len(gpu)} sha {gpu_sha}")
    print(f"{world}-to_bytes {'EQUAL' if cpu == gpu else 'DIFF'} {agree_bytes(cpu, gpu)} bytes")
    cpu_count, cpu_root, cpu_recs = parse(cpu)
    gpu_count, gpu_root, gpu_recs = parse(gpu)
    print(f"{world}-cpu-root {cpu_root.hex()}")
    print(f"{world}-gpu-root {gpu_root.hex()}")
    print(
        f"{world}-root {'EQUAL' if cpu_root == gpu_root else 'DIFF'} {agree_bytes(cpu_root, gpu_root)} bytes"
    )
    print(f"{world}-recorded-root {'EQUAL' if gpu_root.hex() == anc['root'] else 'DIFF'}")
    print(
        f"{world}-recorded-sha {'EQUAL' if gpu_sha == anc['sha'] and cpu_sha == anc['sha'] else 'DIFF'}"
    )
    matched = 0
    n = max(cpu_count, gpu_count)
    for i in range(n):
        if i >= len(cpu_recs) or i >= len(gpu_recs):
            print(f"{world}-receipt {i} MISSING")
            continue
        crow, chead = cpu_recs[i]
        grow, ghead = gpu_recs[i]
        if crow == grow and chead == ghead:
            matched += 1
            status = "GPU-CERTIFIED"
        else:
            status = "DISAGREE"
        print(
            f"{world}-receipt {i} {status} row {agree_bytes(crow, grow)} head {agree_bytes(chead, ghead)}"
        )
    print(f"{world}-receipts matched {matched}/{n}")

    base = int(field(gpu_log, f"{world}-baseline"))
    trained = int(field(gpu_log, f"{world}-trained"))
    ref = field(gpu_log, f"{world}-concept-referential")
    apply = int(field(gpu_log, f"{world}-apply-terminal"))
    blank_ok = 0
    trained_ok = 0
    for i in range(8):
        gb = int(field(gpu_log, f"{world}-eval-blank {i}").split()[-1])
        gt = int(field(gpu_log, f"{world}-eval-trained {i}").split()[-1])
        if gb == anc["blank"][i]:
            blank_ok += 1
        if gt == anc["trained_eps"][i]:
            trained_ok += 1
        print(f"{world}-eval-blank {i} gpu {gb} anchor {anc['blank'][i]} {'EQUAL' if gb == anc['blank'][i] else 'DIFF'}")
        print(
            f"{world}-eval-trained {i} gpu {gt} anchor {anc['trained_eps'][i]} {'EQUAL' if gt == anc['trained_eps'][i] else 'DIFF'}"
        )
    print(f"{world}-eval-blank-episodes {blank_ok}/8")
    print(f"{world}-eval-trained-episodes {trained_ok}/8")
    print(f"{world}-baseline gpu {base} anchor {anc['baseline']} {'EQUAL' if base == anc['baseline'] else 'DIFF'}")
    print(f"{world}-trained gpu {trained} anchor {anc['trained']} {'EQUAL' if trained == anc['trained'] else 'DIFF'}")
    print(f"{world}-concept-referential gpu {ref} anchor {anc['referential'][0]}/{anc['referential'][1]}")
    print(f"{world}-apply-terminal gpu {apply} expected {anc['apply']}")

    world_ok = (
        cpu == gpu
        and cpu_root.hex() == gpu_root.hex() == anc["root"]
        and cpu_sha == gpu_sha == anc["sha"]
        and matched == 20
        and cpu_count == 20
        and gpu_count == 20
        and len(cpu) == 2445
        and len(gpu) == 2445
        and base == anc["baseline"]
        and trained == anc["trained"]
        and blank_ok == 8
        and trained_ok == 8
        and ref == f"{anc['referential'][0]}/{anc['referential'][1]}"
        and apply == anc["apply"]
    )
    print(f"{world}-arm {'HOLD' if world_ok else 'FIRE'}")
    if not world_ok:
        failed += 1

div = field(gpu_log, "divergent")
agr = field(gpu_log, "agreeing")
print(f"divergent {div}")
print(f"agreeing {agr}")
if div != "0/100" or agr != "100/100":
    failed += 1
    print("K-BITIDENT FIRES launch divergence")

if failed:
    print("K-V2 FIRES")
    sys.exit(9)
print("K-BITIDENT does not fire")
print("K-EVAL holds")
print("K-TALLY holds")
print("K-TERMINAL holds")
print("K-OTHER-WORLD holds")
print("K-V2 holds")
sys.exit(0)
