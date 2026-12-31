#!/usr/bin/env python3
"""Proper PDF object walker: decompress only genuine 'N M obj ... stream' payloads."""
import re, sys, zlib

data = open(sys.argv[1], 'rb').read()
objpat = re.compile(rb'(\d+)\s+(\d+)\s+obj\b')
streampat = re.compile(rb'stream\r?\n')

specs = []
cmaps = []
other = []
hits_spec_text = 0
hits_trace = 0
total_dec = 0
for m in objpat.finditer(data):
    o = m.start()
    sm = streampat.search(data, o, o + 600)
    if not sm:
        continue
    end = data.find(b'endstream', sm.end())
    if end == -1 or end - sm.end() > 30_000_000:
        continue
    chunk = data[sm.end():end]
    try:
        dec = zlib.decompress(chunk)
    except zlib.error:
        try:
            dec = zlib.decompressobj().decompress(chunk)
        except zlib.error:
            continue
    total_dec += len(dec)
    if b'beginbfchar' in dec or b'begincmap' in dec or b'CIDInit' in dec:
        cmaps.append((int(m.group(1)), len(dec)))
    elif b'BT' in dec and (b'Tf' in dec or b'Tj' in dec or b'TJ' in dec):
        specs.append((int(m.group(1)), len(dec)))
        if b'Jitter Reduction' in dec or b'Universal MIDI Packet' in dec or b'Message Type' in dec:
            hits_spec_text += 1
        if b'LITERAL 115' in dec:
            hits_trace += 1
    else:
        other.append((int(m.group(1)), len(dec)))

print(f"objects with streams: {len(specs) + len(cmaps) + len(other)}")
print(f"  content-stream-like (BT+Tf/Tj): {len(specs)}")
print(f"  CMap-like: {len(cmaps)}")
print(f"  other: {len(other)}")
print(f"  total decompressed bytes: {total_dec}")
print(f"  content streams containing spec text (Jitter Reduction/UMP/Message Type): {hits_spec_text}")
print(f"  content streams containing 'LITERAL 115' trace: {hits_trace}")
print("first 15 content streams (obj, decsize):", specs[:15])
print("first 10 CMaps:", cmaps[:10])
print("first 10 other:", other[:10])
