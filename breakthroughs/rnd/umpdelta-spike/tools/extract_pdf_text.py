#!/usr/bin/env python3
"""Minimal stdlib PDF text extractor (spike tool, zero-dep, single-pass).

Decompresses Flate streams, pulls text-show operators with C-level regex.
Used only to cite M2-104-UM constants; not part of the protocol under test.
"""
import re, sys, zlib

def iter_streams(data):
    pos = 0
    n = len(data)
    while pos < n:
        m = re.search(rb'stream\r?\n', data, pos)
        if not m:
            return
        start = m.end()
        end = data.find(b'endstream', start)
        if end == -1:
            return
        chunk = data[start:end]
        pos = end + 9
        try:
            yield zlib.decompress(chunk)
        except zlib.error:
            try:
                yield zlib.decompressobj().decompress(chunk)
            except zlib.error:
                continue

LIT = re.compile(rb'\(((?:[^()\\]|\\.)*)\)', re.S)
TJ  = re.compile(rb'\[((?:[^\[\]])*)\]\s*TJ', re.S)
TJs = re.compile(rb'\(((?:[^()\\]|\\.)*)\)\s*Tj', re.S)
HEX = re.compile(rb'<([0-9A-Fa-f\s]*)>\s*Tj', re.S)

def unescape(s):
    out = bytearray()
    i = 0
    while i < len(s):
        c = s[i]
        if c == 0x5C and i + 1 < len(s):  # backslash
            n = s[i+1]
            mp = {0x6E: 10, 0x72: 13, 0x74: 9, 0x62: 8, 0x66: 12, 0x28: 40, 0x29: 41, 0x5C: 92}
            if n in mp:
                out.append(mp[n]); i += 2; continue
            if 0x30 <= n <= 0x37:
                k = 1
                while k < 3 and i + 1 + k < len(s) and 0x30 <= s[i+1+k] <= 0x37:
                    k += 1
                out.append(int(s[i+1:i+1+k], 8)); i += 1 + k; continue
            out.append(n); i += 2; continue
        out.append(c); i += 1
    return bytes(out)

def decode_bytes(p):
    if len(p) >= 2 and len(p) % 2 == 0:
        try:
            t = p.decode('utf-16-be')
            printable = sum(1 for ch in t if 32 <= ord(ch) < 0x2100 or ch in '\n\r\t')
            if printable > 0.9 * len(t):
                return t
        except Exception:
            pass
    for enc in ('cp1252', 'latin-1'):
        try:
            return p.decode(enc)
        except Exception:
            continue
    return p.decode('latin-1', 'replace')

def stream_text(dec):
    parts = []
    for m in TJs.finditer(dec):
        parts.append(decode_bytes(unescape(m.group(1))))
    for m in HEX.finditer(dec):
        h = re.sub(rb'[^0-9A-Fa-f]', b'', m.group(1))
        if len(h) % 2: h += b'0'
        parts.append(decode_bytes(bytes.fromhex(h.decode())))
    for m in TJ.finditer(dec):
        arr = m.group(1)
        for sm in LIT.finditer(arr):
            parts.append(decode_bytes(unescape(sm.group(1))))
        for hm in re.finditer(rb'<([0-9A-Fa-f\s]*)>', arr):
            h = re.sub(rb'[^0-9A-Fa-f]', b'', hm.group(1))
            if len(h) % 2: h += b'0'
            parts.append(decode_bytes(bytes.fromhex(h.decode())))
    return ''.join(parts)

def main(path):
    data = open(path, 'rb').read()
    out = []
    for dec in iter_streams(data):
        if b'Tj' in dec or b'TJ' in dec:
            t = stream_text(dec)
            if t.strip():
                out.append(t)
    sys.stdout.write('\n\n'.join(out))

if __name__ == '__main__':
    main(sys.argv[1])
