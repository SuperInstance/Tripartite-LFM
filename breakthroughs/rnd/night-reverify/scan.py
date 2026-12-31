#!/usr/bin/env python3
import os, re, json, sys

BASE = "/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify"
CRATES = os.path.join(BASE, "crates")
hits = []
stats = {"rs_files": 0, "rs_lines": 0, "py_files": 0, "py_lines": 0, "crates": 0}

RE_SUM_TURBO = re.compile(r"\.sum::<(f32|f64)>")
RE_SUM_PLAIN = re.compile(r"\.sum\(\)")
RE_F2I = re.compile(r"\.(round|floor|ceil|trunc)\(\)\s*as\s+(i|u)(8|16|32|64|128|size)|\bas\s+(i|u)(8|16|32|64|128|size)\b")
RE_MOD2 = re.compile(r"%\s*2\b")
RE_ACC = re.compile(r"\b(\w+)\s*\+=\s*")
RE_PROD = re.compile(r"\.product\(\)|\b(\w+)\s*\*=\s*")
RE_FEQ = re.compile(r"(==|!=)\s*-?(?:\d+\.\d*|\.\d+)(?:f32|f64)?\b|(?:f32|f64)\s*(?:==|!=)")
RE_FDECL = re.compile(r"\bf(32|64)\b")
RE_EXACTWORD = re.compile(r"(?i)exact|certif")
RE_WIRE = re.compile(r"(?i)fn\s+(encode|decode|serialize|to_bytes|from_bytes|pack|unpack)|to_le_bytes|from_le_bytes|Wire|wire|serial|bitpack")
RE_INTW = re.compile(r"\b(isize|usize)\b")
RE_ASSERT_EQ = re.compile(r"assert_eq!|assert_ne!")

def scan_rs(root, crate, ver):
    for dirpath, dirnames, filenames in os.walk(root):
        # only src/ trees per task; also include top-level *.rs (lib.rs at root is rare)
        rel = os.path.relpath(dirpath, root)
        parts = rel.split(os.sep)
        if parts[0] not in ("src", ".") and not parts[0].startswith("src"):
            continue
        for fn in filenames:
            if not fn.endswith(".rs"):
                continue
            p = os.path.join(dirpath, fn)
            relp = os.path.relpath(p, root)
            try:
                text = open(p, encoding="utf-8", errors="replace").read()
            except Exception as e:
                print("READFAIL", p, e); continue
            lines = text.splitlines()
            stats["rs_files"] += 1
            stats["rs_lines"] += len(lines)
            has_f = bool(RE_FDECL.search(text))
            has_wire = bool(RE_WIRE.search(text))
            has_exact = bool(RE_EXACTWORD.search(text))
            for i, line in enumerate(lines, 1):
                if RE_SUM_TURBO.search(line):
                    hits.append((crate, ver, relp, i, "C1-sum-turbofish", line.strip()[:200]))
                elif RE_SUM_PLAIN.search(line):
                    hits.append((crate, ver, relp, i, "C1-sum-plain", line.strip()[:200]))
                if has_f and RE_F2I.search(line):
                    hits.append((crate, ver, relp, i, "C1-float2int-cast", line.strip()[:200]))
                if has_f and RE_MOD2.search(line):
                    hits.append((crate, ver, relp, i, "C1-mod2", line.strip()[:200]))
                if has_f and RE_ACC.search(line):
                    hits.append((crate, ver, relp, i, "C1-accum-loop", line.strip()[:200]))
                if has_f and RE_PROD.search(line):
                    hits.append((crate, ver, relp, i, "C5-product", line.strip()[:200]))
                if RE_FEQ.search(line):
                    hits.append((crate, ver, relp, i, "C2-float-equality", line.strip()[:200]))
                if has_f and has_exact and RE_INTW.search(line) is None:
                    pass  # crate-level handled below
                if has_wire and RE_INTW.search(line):
                    hits.append((crate, ver, relp, i, "C4-intwire", line.strip()[:200]))

def scan_py(root, crate, ver):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ("__pycache__", ".git", "build", "dist", "*.egg-info")]
        for fn in filenames:
            if not fn.endswith(".py"):
                continue
            p = os.path.join(dirpath, fn)
            relp = os.path.relpath(p, root)
            try:
                text = open(p, encoding="utf-8", errors="replace").read()
            except Exception as e:
                print("READFAIL", p, e); continue
            lines = text.splitlines()
            stats["py_files"] += 1
            stats["py_lines"] += len(lines)
            for i, line in enumerate(lines, 1):
                if re.search(r"(?<!f)sum\s*\(", line):
                    hits.append((crate, ver, relp, i, "PY-sum", line.strip()[:200]))
                if "math.fsum" in line:
                    hits.append((crate, ver, relp, i, "PY-fsum", line.strip()[:200]))
                if re.search(r"%\s*2\b", line):
                    hits.append((crate, ver, relp, i, "PY-mod2", line.strip()[:200]))
                if re.search(r"(==|!=)\s*(0|1|0\.0|1\.0|-1)\b", line):
                    hits.append((crate, ver, relp, i, "PY-exact-equality", line.strip()[:200]))

for d in sorted(os.listdir(CRATES)):
    root = os.path.join(CRATES, d)
    if not os.path.isdir(root):
        continue
    stats["crates"] += 1
    # crate name + version: dir is name-ver; find Cargo.toml or setup.py for exact version
    ver = ""
    ct = os.path.join(root, "Cargo.toml")
    if os.path.exists(ct):
        m = re.search(r'^version\s*=\s*"([^"]+)"', open(ct).read(), re.M)
        ver = m.group(1) if m else "?"
    else:
        for sp in os.listdir(root):
            if sp.endswith("setup.py") or sp.endswith("pyproject.toml"):
                pp = os.path.join(root, sp)
                try:
                    m = re.search(r'version\s*=\s*["\']([^"\']+)["\']', open(pp).read())
                    if m: ver = m.group(1)
                except Exception: pass
        if not ver:
            m2 = re.match(r"(.+?)-(\d+\.\d+\.\d+)$", d)
            ver = m2.group(2) if m2 else "?"
    if os.path.exists(os.path.join(root, "src")) or any(f.endswith(".rs") for _,_,fs in os.walk(root) for f in fs):
        scan_rs(root, d, ver)
    scan_py(root, d, ver)

# crate-level: f64 + exact/cert words in same crate
crate_flags = []
for d in sorted(os.listdir(CRATES)):
    root = os.path.join(CRATES, d)
    if not os.path.isdir(root): continue
    txt = ""
    for dirpath, _, filenames in os.walk(os.path.join(root, "src") if os.path.exists(os.path.join(root,"src")) else root):
        for fn in filenames:
            if fn.endswith((".rs", ".py")):
                try: txt += open(os.path.join(dirpath, fn), encoding="utf-8", errors="replace").read()
                except Exception: pass
    if re.search(r"\bf64\b", txt) and re.search(r"(?i)\bexact\b|certif", txt):
        crate_flags.append((d, "f64-present + exact/certif-vocabulary"))

out = {"stats": stats, "crate_level_flags": crate_flags, "hits": hits}
with open(os.path.join(BASE, "scan-hits.json"), "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(stats))
print("crate-level f64+exact flags:", len(crate_flags))
from collections import Counter
c = Counter(h[4] for h in hits)
for k, v in sorted(c.items()):
    print(k, v)
print("total hits:", len(hits))
