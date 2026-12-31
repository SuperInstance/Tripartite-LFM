#!/usr/bin/env python3
import os, re
from collections import defaultdict

BASE = "/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify"
CRATES = os.path.join(BASE, "crates")

RE_FIELD_INT = re.compile(r"^\s*(?:pub(?:\([^)]+\))?\s+)?(\w+)\s*:\s*(?:Option<\s*)?(?:isize|usize)(?:\s*>)?\s*[,;]")
RE_STRUCT = re.compile(r"^(?:#\[[^\]]*\]\s*)*(?:pub\s+)?struct\s+(\w+)")
RE_SER = re.compile(r"(?s)impl\s+(?:\w+\s+for\s+)?STRUCTNAME\s*\{")

out = defaultdict(list)
for d in sorted(os.listdir(CRATES)):
    root = os.path.join(CRATES, d)
    if not os.path.isdir(root): continue
    srcroot = os.path.join(root, "src")
    if not os.path.isdir(srcroot): srcroot = root
    for dirpath, dirnames, filenames in os.walk(srcroot):
        dirnames[:] = [x for x in dirnames if x not in ("tests", "examples", "benches")]
        for fn in filenames:
            if not fn.endswith(".rs"): continue
            p = os.path.join(dirpath, fn)
            relp = os.path.relpath(p, root)
            lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
            text = "\n".join(lines)
            cur = None; depth = 0; start = 0
            for i, line in enumerate(lines, 1):
                ms = RE_STRUCT.match(line.strip())
                if ms and cur is None:
                    cur = ms.group(1); start = i; depth = 0
                if cur:
                    depth += line.count("{") - line.count("}")
                    mf = RE_FIELD_INT.match(line)
                    if mf:
                        out[d].append((relp, cur, start, i, mf.group(1)))
                    if i > start and depth <= 0:
                        cur = None
for crate in sorted(out):
    structs = sorted(set((s[0], s[1]) for s in out[crate]))
    print(f"{crate}: " + ", ".join(f"{s[1]}@{s[0]}" for s in structs))
