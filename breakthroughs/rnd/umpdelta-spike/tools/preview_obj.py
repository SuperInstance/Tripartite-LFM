#!/usr/bin/env python3
"""Preview decompressed content of specific PDF objects."""
import re, sys, zlib
data = open(sys.argv[1], 'rb').read()
want = {int(x) for x in sys.argv[2:]}
objpat = re.compile(rb'(\d+)\s+(\d+)\s+obj\b')
streampat = re.compile(rb'stream\r?\n')
for m in objpat.finditer(data):
    num = int(m.group(1))
    if num not in want:
        continue
    o = m.start()
    sm = streampat.search(data, o, o + 600)
    if not sm:
        print(f"--- obj {num}: no stream ---")
        continue
    end = data.find(b'endstream', sm.end())
    chunk = data[sm.end():end]
    try:
        dec = zlib.decompress(chunk)
    except zlib.error:
        dec = b'<DECOMPRESS-FAIL>'
    print(f"--- obj {num}: dec={len(dec)} ---")
    print(repr(dec[:600]))
    print()
