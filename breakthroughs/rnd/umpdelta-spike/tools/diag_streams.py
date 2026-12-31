#!/usr/bin/env python3
"""Diagnostic: list the first N streams in the PDF with sizes and previews."""
import re, sys, zlib

path = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 40
data = open(path, 'rb').read()
print(f"FILE {len(data)} bytes")
pos = 0
count = 0
while pos < len(data) and count < limit:
    m = re.search(rb'stream\r?\n', data, pos)
    if not m:
        break
    start = m.end()
    end = data.find(b'endstream', start)
    if end == -1:
        break
    chunk = data[start:end]
    pos = end + 9
    count += 1
    try:
        dec = zlib.decompress(chunk)
        tag = "FLATE"
    except zlib.error:
        try:
            dec = zlib.decompressobj().decompress(chunk)
            tag = "FLATE-PARTIAL"
        except zlib.error:
            dec = chunk
            tag = "RAW"
    prev = dec[:100].decode('latin-1', 'replace').replace('\n', '|').replace('\r', '')
    print(f"[{count}] {tag} comp={len(chunk)} dec={len(dec)} :: {prev}")
