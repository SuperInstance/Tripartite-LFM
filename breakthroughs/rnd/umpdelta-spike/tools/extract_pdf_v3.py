#!/usr/bin/env python3
"""PDF text extractor v3: object-walker + content-stream-only + TJ reconstruction.

Reads genuine 'N M obj ... stream' payloads, keeps only BT/ET content streams,
reconstructs text from TJ arrays / Tj strings (kerning numbers dropped), one
line per BT/ET block. For citing M2-104-UM constants; spike tool, zero-dep.
"""
import re, sys, zlib

LIT = re.compile(rb'\(((?:[^()\\]|\\.)*)\)', re.S)
TJARR = re.compile(rb'\[((?:[^\[\]])*)\]\s*TJ', re.S)
TJS = re.compile(rb'\(((?:[^()\\]|\\.)*)\)\s*Tj', re.S)
HEXTJ = re.compile(rb'<([0-9A-Fa-f\s]*)>\s*Tj', re.S)
BTET = re.compile(rb'BT(.*?)ET', re.S)

def unescape(s):
    out = bytearray()
    i = 0
    mp = {0x6E: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12, 0x28: 40, 0x29: 41, 0x5C: 92}
    while i < len(s):
        c = s[i]
        if c == 0x5C and i + 1 < len(s):
            n = s[i + 1]
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                k = 1
                while k < 3 and i + 1 + k < len(s) and 0x30 <= s[i + 1 + k] <= 0x37:
                    k += 1
                out.append(int(s[i + 1:i + 1 + k], 8)); i += 1 + k; continue
            out.append(n); i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def dec_str(p):
    if len(p) >= 2 and len(p) % 2 == 0:
        try:
            t = p.decode('utf-16-be')
            if sum(1 for ch in t if 32 <= ord(ch) < 0x2200) > 0.9 * len(t):
                return t
        except Exception:
            pass
    return p.decode('cp1252', 'replace')

def arr_text(arr):
    parts = []
    i = 0
    while i < len(arr):
        m = TJARR.search(arr, i) if False else None
        sm = LIT.search(arr, i)
        hm = re.compile(rb'<([0-9A-Fa-f\s]*)>').search(arr, i)
        cands = []
        if sm: cands.append(('lit', sm))
        if hm: cands.append(('hex', hm))
        if not cands:
            break
        cands.sort(key=lambda c: c[1].start())
        kind, mm = cands[0]
        if kind == 'lit':
            parts.append(dec_str(unescape(mm.group(1))))
        else:
            h = re.sub(rb'[^0-9A-Fa-f]', b'', mm.group(1))
            if len(h) % 2: h += b'0'
            parts.append(dec_str(bytes.fromhex(h.decode())))
        i = mm.end()
    return ''.join(parts)

def block_text(block):
    parts = []
    pos = 0
    # walk TJ arrays, Tj strings and hex Tj in order of appearance
    ops = []
    for m in TJARR.finditer(block):
        ops.append((m.start(), arr_text(m.group(1))))
    for m in TJS.finditer(block):
        ops.append((m.start(), dec_str(unescape(m.group(1)))))
    for m in HEXTJ.finditer(block):
        h = re.sub(rb'[^0-9A-Fa-f]', b'', m.group(1))
        if len(h) % 2: h += b'0'
        ops.append((m.start(), dec_str(bytes.fromhex(h.decode()))))
    ops.sort()
    for _, t in ops:
        parts.append(t)
    return ''.join(parts)

def main(path):
    data = open(path, 'rb').read()
    objpat = re.compile(rb'(\d+)\s+\d+\s+obj\b')
    streampat = re.compile(rb'stream\r?\n')
    pages = []
    for m in objpat.finditer(data):
        o = m.start()
        sm = streampat.search(data, o, o + 600)
        if not sm:
            continue
        end = data.find(b'endstream', sm.end())
        if end == -1:
            continue
        try:
            dec = zlib.decompress(data[sm.end():end])
        except zlib.error:
            continue
        if b'BT' not in dec or b'ET' not in dec:
            continue
        lines = []
        for bm in BTET.finditer(dec):
            t = block_text(bm.group(1))
            if t.strip():
                lines.append(t)
        if lines:
            pages.append((int(m.group(1)), '\n'.join(lines)))
    # sort by object number as a proxy order; emit with markers
    pages.sort(key=lambda p: p[0])
    for num, text in pages:
        sys.stdout.write(f"\n@@@OBJ {num}\n{text}\n")

if __name__ == '__main__':
    main(sys.argv[1])
