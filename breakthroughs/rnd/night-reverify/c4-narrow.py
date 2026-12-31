#!/usr/bin/env python3
import os, re, json
from collections import defaultdict

BASE = "/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify"
CRATES = os.path.join(BASE, "crates")

# binary-wire evidence per file
RE_BINWIRE = re.compile(r"to_le_bytes|from_le_bytes|to_be_bytes|from_be_bytes|write_u(8|16|32|64)|read_u(8|16|32|64)|put_u(8|16|32|64)|get_u(8|16|32|64)|bitpack|pack_bits|encode_bits|WireError|DecodeError|fn decode\b|fn encode\b|from_bytes|to_bytes")
RE_STRUCT = re.compile(r"(?:pub\s+)?struct\s+(\w+)")
RE_FIELD_INT = re.compile(r"^\s*(?:pub\s+)?(\w+)\s*:\s*(?:Option<\s*)?(isize|usize)(?:\s*>)?\s*[,;]")

report = defaultdict(list)  # crate -> entries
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
            text = open(p, encoding="utf-8", errors="replace").read()
            lines = text.splitlines()
            if not RE_BINWIRE.search(text): continue
            # find struct blocks with usize/isize fields
            cur_struct = None
            cur_start = 0
            depth = 0
            for i, line in enumerate(lines, 1):
                ms = RE_STRUCT.search(line)
                if ms and cur_struct is None:
                    cur_struct = ms.group(1); cur_start = i; depth = 0
                if cur_struct is not None:
                    depth += line.count("{") - line.count("}")
                    mf = RE_FIELD_INT.match(line)
                    if mf:
                        report[d].append((relp, cur_start, cur_struct, i, mf.group(1), mf.group(2), line.strip()[:120]))
                    if depth <= 0 and ("{" in "".join(lines[cur_start-1:i]) ):
                        # crude block end
                        if i > cur_start and depth <= 0:
                            cur_struct = None

print("=== CRATES WITH usize/isize FIELDS IN FILES CONTAINING BINARY-WIRE VOCAB ===")
for crate in sorted(report):
    entries = report[crate]
    structs = sorted(set((e[1], e[2]) for e in entries))
    print(f"\n## {crate} — {len(entries)} int-field lines, structs: {structs}")
    seen = set()
    for relp, sline, sname, fline, fname, ftype, txt in entries:
        key = (relp, sname)
        if key in seen: continue
        seen.add(key)
        print(f"   {relp} struct {sname} (line {sline}): field {fname}: {ftype} @ {fline}")
