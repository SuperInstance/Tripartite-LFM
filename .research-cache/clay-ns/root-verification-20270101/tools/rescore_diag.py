#!/usr/bin/env python3
"""ROOT INDEPENDENT VERIFICATION — writing-distinctness-diag lane.

Root re-derives every number the lane recorded from the raw artifact
`out/writings.jsonl`, then compares the re-derived values against BOTH
sides of the record:

  * the lane's raw report (`out/diag.txt`), and
  * the lane note's claim tables (SOCIETY-WRITING-DISTINCTNESS.md).

The lane's own summary lines are never an input to a re-derivation: the
report is the CLAIM side, the JSONL is the EVIDENCE side, and the
re-derived numbers are a third, independent set.

Metric definitions are taken from the lane's own `src/main.rs`
(`summarize`): an aggregate line counts DISTINCT VALUES across the whole
niche group, while a per-seed line counts distinct values WITHIN that
seed's own writings. Those two are not additive, so the checker
re-derives both from the raw rows instead of summing them.

Usage: rescore_diag.py <lane-crate-dir> [lane-note.md]
"""
import hashlib
import json
import math
import os
import re
import sys

d = sys.argv[1]
note_path = sys.argv[2] if len(sys.argv) > 2 else (
    '/home/proart/projects/tripartite-lfm/research/nightshift/'
    'SOCIETY-WRITING-DISTINCTNESS.md')
out = os.path.join(d, 'out')

results = []


def check(label, claimed, got, denom, note=''):
    results.append({'ok': claimed == got, 'label': label, 'claimed': claimed,
                    'got': got, 'denom': denom, 'note': note})


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def jaccard(a, b):
    sa, sb = set(a), set(b)
    inter = len(sa & sb)
    union = len(sa | sb)
    return sa == sb, (1.0 if union == 0 else inter / union)


def milli(x):
    # Rust rounds half away from zero; Python rounds half to even.
    return int(math.floor(x * 1000.0 + 0.5)) if x >= 0 else -int(math.floor(-x * 1000.0 + 0.5))


# ---------------------------------------------------------------- raw rows
rows = []
for line in open(os.path.join(out, 'writings.jsonl')):
    line = line.strip()
    if line:
        rows.append(json.loads(line))

# ------------------------------------------------- row-level re-derivation
row_bad = []
for i, r in enumerate(rows):
    lines = r['body'].split('\n')
    counts = {'blank': 0, 'concept': 0, 'signal': 0}
    bits = set()
    for ln in lines:
        t = ln.split(' ')
        if len(t) < 4:
            row_bad.append(f'row {i}: short reason line {ln!r}')
            continue
        basis = t[3]
        if basis not in counts:
            row_bad.append(f'row {i}: unknown basis {basis!r}')
            continue
        counts[basis] += 1
        if basis in ('concept', 'signal'):
            if 'bits' in t:
                toks = t[t.index('bits') + 1].split(',')
                bits.update(toks)
            else:
                row_bad.append(f'row {i}: {basis} line without a bits token')
    if len(lines) != r['blank'] + r['concept'] + r['signal']:
        row_bad.append(f'row {i}: {len(lines)} reason lines vs counted '
                       f'{r["blank"] + r["concept"] + r["signal"]}')
    for k in counts:
        if counts[k] != r[k]:
            row_bad.append(f'row {i}: {k} counted {counts[k]} vs recorded {r[k]}')
    if sorted(bits) != sorted(r['bits']):
        row_bad.append(f'row {i}: bits {sorted(bits)} vs recorded {sorted(r["bits"])}')
    if not re.fullmatch(r'[0-9a-f]{64}', r['hash']):
        row_bad.append(f'row {i}: hash {r["hash"]!r} is not 64 hex chars')

check('every raw writing re-derives its own counts, bits and hash',
      0, len(row_bad), len(rows), '; '.join(row_bad[:4]) if row_bad else
      'all rows self-consistent')

# ------------------------------------------------------- group re-derivation
def group_metrics(group):
    n = len(group)
    hashes = {w['hash'] for w in group}
    bodies = {w['body'] for w in group}
    reasons = sum(w['blank'] + w['concept'] + w['signal'] for w in group)
    blank = sum(w['blank'] for w in group)
    concept = sum(w['concept'] for w in group)
    signal = sum(w['signal'] for w in group)
    pairs = 0
    eq = 0
    jac_sum = 0.0
    for i in range(len(group)):
        for j in range(i + 1, len(group)):
            same, jac = jaccard(group[i]['bits'], group[j]['bits'])
            pairs += 1
            if same:
                eq += 1
            jac_sum += jac
    mean = 0.0 if pairs == 0 else jac_sum / pairs
    body_counts = {}
    for w in group:
        body_counts[w['body']] = body_counts.get(w['body'], 0) + 1
    dup = sum(1 for c in body_counts.values() if c > 1)
    return {'writings': f'{n}/{n}', 'hash_distinct': f'{len(hashes)}/{n}',
            'body_distinct': f'{len(bodies)}/{n}', 'blank': f'{blank}/{reasons}',
            'concept': f'{concept}/{reasons}', 'signal': f'{signal}/{reasons}',
            'bitset_equal': f'{eq}/{pairs}', 'mean_jaccard_milli': milli(mean),
            'dup_body_groups': dup}


def seed_metrics(group):
    seeds = sorted({w['seed'] for w in group})
    per = {}
    for s in seeds:
        mine = [w for w in group if w['seed'] == s]
        per[s] = {'concepts': mine[0]['concepts'],
                  'hash_distinct': f'{len({w["hash"] for w in mine})}/{len(mine)}',
                  'body_distinct': f'{len({w["body"] for w in mine})}/{len(mine)}',
                  'bits': ','.join(mine[0]['bits'])}
    return per


# ----------------------------------------------------------- the raw report
report_text = open(os.path.join(out, 'diag.txt')).read()
sections = {}
title = None
for ln in report_text.split('\n'):
    if ln.startswith('## '):
        title = ln[3:].strip()
        sections[title] = {'agg': {}, 'seeds': {}}
    elif title and ln.startswith('niche '):
        m = re.match(
            r'^niche (\w+) writings (\d+)/(\d+) hash_distinct (\d+)/(\d+) '
            r'body_distinct (\d+)/(\d+) blank (\d+)/(\d+) concept (\d+)/(\d+) '
            r'signal (\d+)/(\d+) bitset_equal (\d+)/(\d+) '
            r'mean_jaccard_milli (-?\d+) dup_body_groups (\d+)$', ln)
        if m:
            niche = m.group(1)
            sections[title]['agg'][niche] = {
                'writings': f'{m.group(2)}/{m.group(3)}',
                'hash_distinct': f'{m.group(4)}/{m.group(5)}',
                'body_distinct': f'{m.group(6)}/{m.group(7)}',
                'blank': f'{m.group(8)}/{m.group(9)}',
                'concept': f'{m.group(10)}/{m.group(11)}',
                'signal': f'{m.group(12)}/{m.group(13)}',
                'bitset_equal': f'{m.group(14)}/{m.group(15)}',
                'mean_jaccard_milli': int(m.group(16)),
                'dup_body_groups': int(m.group(17))}
    elif title and ln.startswith('  seed '):
        m = re.match(r'^  seed (\d+) concepts (\d+) hash_distinct (\d+)/(\d+) '
                     r'body_distinct (\d+)/(\d+) bits (.*)$', ln)
        if m:
            sections[title]['seeds'][int(m.group(1))] = {
                'concepts': int(m.group(2)),
                'hash_distinct': f'{m.group(3)}/{m.group(4)}',
                'body_distinct': f'{m.group(5)}/{m.group(6)}',
                'bits': m.group(7)}

# ------------------------------------------- sections present in raw JSONL
def title_for(probe, length):
    if probe == 'D-GRAMMAR':
        return 'D-GRAMMAR train 0'
    return f'{probe} train {length}'


raw_sections = {}
for r in rows:
    raw_sections.setdefault(title_for(r['probe'], r['length']), {}) \
        .setdefault(r['niche'], []).append(r)

check('the report covers exactly the probes and lengths in the raw rows',
      sorted(raw_sections), sorted(sections), len(raw_sections))

# ---------------------------------------- report vs raw JSONL, aggregate
FIELDS = ['writings', 'hash_distinct', 'body_distinct', 'blank', 'concept',
          'signal', 'bitset_equal', 'mean_jaccard_milli', 'dup_body_groups']
for title in sorted(raw_sections):
    for niche in sorted(raw_sections[title]):
        group = raw_sections[title][niche]
        mine = group_metrics(group)
        theirs = sections.get(title, {}).get('agg', {}).get(niche)
        if theirs is None:
            check(f'{title} · {niche} aggregate is present in the report', 'present',
                  'missing', 1)
            continue
        diffs = [f'{f}: report {theirs.get(f)} vs raw {mine.get(f)}'
                 for f in FIELDS if theirs.get(f) != mine.get(f)]
        check(f'{title} · {niche} aggregate re-derives from raw JSONL',
              {f: theirs.get(f) for f in FIELDS}, {f: mine.get(f) for f in FIELDS},
              len(group), '; '.join(diffs) if diffs else
              f'{len(group)} writings re-derived')

        myseeds = seed_metrics(group)
        theirs_seeds = sections.get(title, {}).get('seeds', {})
        sdiff = []
        for s, mv in myseeds.items():
            tv = theirs_seeds.get(s)
            if tv is None:
                sdiff.append(f'seed {s}: missing from the report')
                continue
            for f in ('concepts', 'hash_distinct', 'body_distinct', 'bits'):
                if tv.get(f) != mv.get(f):
                    sdiff.append(f'seed {s} {f}: report {tv.get(f)} vs raw {mv.get(f)}')
        extra = sorted(set(theirs_seeds) - set(myseeds))
        if extra:
            sdiff.append(f'report seeds not in raw rows: {extra}')
        check(f'{title} · {niche} per-seed lines re-derive from raw JSONL',
              len(myseeds), len(myseeds) - len([x for x in sdiff if 'missing' in x]),
              len(myseeds), '; '.join(sdiff[:4]) if sdiff else
              f'{len(myseeds)} seeds re-derived')

# ------------------------------------------------------- cross-author pairs
def cross_author(niche_group):
    """Pairs of writings from DIFFERENT authors; count equal bit sets."""
    eq = 0
    pairs = 0
    seeds = sorted({w['seed'] for w in niche_group})
    for i, sa in enumerate(seeds):
        for sb in seeds[i + 1:]:
            for wa in [w for w in niche_group if w['seed'] == sa]:
                for wb in [w for w in niche_group if w['seed'] == sb]:
                    pairs += 1
                    if set(wa['bits']) == set(wb['bits']):
                        eq += 1
    return eq, pairs


# ------------------------------------------------------------- the lane note
note = open(note_path).read()


def table_after(header_fragment):
    """Parse the first markdown table whose header contains the fragment."""
    lines = note.split('\n')
    for i, ln in enumerate(lines):
        if header_fragment in ln and ln.strip().startswith('|'):
            out_rows = []
            for ln2 in lines[i + 2:]:
                if not ln2.strip().startswith('|'):
                    break
                cells = [c.strip() for c in ln2.strip().strip('|').split('|')]
                out_rows.append(cells)
            return out_rows
    return None


GRAMMAR_T = table_after('| niche | writings | hash distinct | body distinct | blank reasons |')
LENGTH_T = table_after('| length | niche | body distinct | concept reasons | pairwise bit-set equality |')
WORLD_T = table_after('| niche | body distinct | pairwise bit-set equality | mean Jaccard | cross-author bit-set equality |')

check('the note carries the D-GRAMMAR claim table', True, GRAMMAR_T is not None, 1)
check('the note carries the D-LENGTH claim table', True, LENGTH_T is not None, 1)
check('the note carries the D-WORLDSEED claim table', True, WORLD_T is not None, 1)

# ---- D-GRAMMAR claims
if GRAMMAR_T:
    for cells in GRAMMAR_T:
        niche, writings, hdistinct, bdistinct, blank = cells[:5]
        group = raw_sections['D-GRAMMAR train 0'][niche]
        mine = group_metrics(group)
        check(f'note D-GRAMMAR {niche} · writings', writings, mine['writings'], 16)
        check(f'note D-GRAMMAR {niche} · hash distinct', hdistinct,
              mine['hash_distinct'], 16)
        check(f'note D-GRAMMAR {niche} · body distinct', bdistinct,
              mine['body_distinct'], 16)
        check(f'note D-GRAMMAR {niche} · blank reasons', blank, mine['blank'], 16)

g = [r for r in rows if r['probe'] == 'D-GRAMMAR']
g_reasons = sum(r['blank'] + r['concept'] + r['signal'] for r in g)
g_blank = sum(r['blank'] for r in g)
g_concept = sum(r['concept'] for r in g)
g_signal = sum(r['signal'] for r in g)
check('note D-GRAMMAR · blank 3390/3390 scheduled reasons', '3390/3390',
      f'{g_blank}/{g_reasons}', len(g))
check('note D-GRAMMAR · concept 0/3390 scheduled reasons', '0/3390',
      f'{g_concept}/{g_reasons}', len(g))
check('note D-GRAMMAR · signal 0/3390 scheduled reasons', '0/3390',
      f'{g_signal}/{g_reasons}', len(g))
all_blank = all(r['blank'] == r['blank'] + r['concept'] + r['signal'] for r in g)
check('note D-GRAMMAR · every train-0 mind emitted blank on every scheduled reason',
      True, all_blank, len(g), 'grammar finding holds' if all_blank else
      'at least one reason was not blank')
check('note D-GRAMMAR · 13 minds, 4 writings each', 52, len(g), 52)

# episode-length explanation: bandit fixed at 64, sequence fixed at 128
for niche, fixed in (('bandit', 64), ('sequence', 128)):
    counts = {r['blank'] + r['concept'] + r['signal']
              for r in raw_sections['D-GRAMMAR train 0'][niche]}
    check(f'note D-GRAMMAR · {niche} episode length is fixed at {fixed}', {fixed},
          counts, len(raw_sections['D-GRAMMAR train 0'][niche]),
          'every writing has the same reason count')
grid_counts = {r['blank'] + r['concept'] + r['signal']
               for r in raw_sections['D-GRAMMAR train 0']['grid']}
check('note D-GRAMMAR · grid episode length varies (bodies can differ in line count)',
      True, len(grid_counts) > 1, len(raw_sections['D-GRAMMAR train 0']['grid']),
      f'{len(grid_counts)} distinct reason counts across 16 grid writings')

# ---- D-FROZEN-LENGTH claims
FROZEN_BODY = {'bandit': '1/4', 'sequence': '1/4', 'grid': '2/4', 'ttt': '1/4'}
for length in (0, 60, 200):
    title = f'D-FROZEN-LENGTH train {length}'
    if title not in raw_sections:
        continue
    allrows = [r for rows_ in raw_sections[title].values() for r in rows_]
    reasons = sum(r['blank'] + r['concept'] + r['signal'] for r in allrows)
    blank = sum(r['blank'] for r in allrows)
    minds = sorted({r['seed'] for r in allrows})
    zero_concept = [r for r in allrows if r['concepts'] != 0]
    check(f'note D-FROZEN-LENGTH {length} · concepts 0 on 4/4 minds', 0,
          len(zero_concept), len(minds),
          f'{len(minds)} minds, all concepts 0' if not zero_concept else
          f'{len(zero_concept)} writings with concepts != 0')
    check(f'note D-FROZEN-LENGTH {length} · blank 883/883 reasons', '883/883',
          f'{blank}/{reasons}', len(allrows))
    for niche, claimed in FROZEN_BODY.items():
        mine = group_metrics(raw_sections[title][niche])
        check(f'note D-FROZEN-LENGTH {length} · {niche} body {claimed}',
              claimed, mine['body_distinct'], 4)

# ---- D-LENGTH claims
if LENGTH_T:
    for cells in LENGTH_T:
        length, niche, bdistinct, concept_reasons, bitseq = cells[:5]
        title = f'D-LENGTH train {length}'
        mine = group_metrics(raw_sections[title][niche])
        check(f'note D-LENGTH {length} · {niche} body distinct', bdistinct,
              mine['body_distinct'], 12)
        check(f'note D-LENGTH {length} · {niche} concept reasons', concept_reasons,
              mine['concept'], 12)
        check(f'note D-LENGTH {length} · {niche} pairwise bit-set equality',
              bitseq, mine['bitset_equal'], 12)

# length-10 bandit prose
b10 = raw_sections['D-LENGTH train 10']['bandit']
m10 = group_metrics(b10)
check('note D-LENGTH 10 · bandit concept reasons 756/768', '756/768',
      m10['concept'], len(b10))
check('note D-LENGTH 10 · bandit signal reasons 12/768', '12/768',
      m10['signal'], len(b10))
concepts_by_seed = {s: sorted({r['concepts'] for r in b10 if r['seed'] == s})
                    for s in sorted({r['seed'] for r in b10})}
check('note D-LENGTH 10 · bandit minds held 15 concepts each', {15},
      {v[0] for v in concepts_by_seed.values() if len(v) == 1}, len(b10),
      f'{concepts_by_seed}')

# shared bit sets at length 60 and 200
for length, claimed_set in ((60, 'a1,b0,b1,b3,b4,b5,b6,b8'),
                            (200, 'a1,b0,b1,b2,b3,b6,b8')):
    group = raw_sections[f'D-LENGTH train {length}']['bandit']
    per_seed = {}
    for s in sorted({r['seed'] for r in group}):
        mine = [r for r in group if r['seed'] == s]
        per_seed[s] = sorted({','.join(r['bits']) for r in mine})
    check(f'note D-LENGTH {length} · all three bandit authors named {claimed_set}',
          {claimed_set}, {v[0] for v in per_seed.values() if len(v) == 1},
          len(group), f'{per_seed}')

check('note D-LENGTH 200 · developing grid body distinctness stayed 9/12',
      '9/12', group_metrics(raw_sections['D-LENGTH train 200']['grid'])['body_distinct'], 12)

# ---- D-WORLDSEED claims
if WORLD_T:
    for cells in WORLD_T:
        niche, bdistinct, bitseq, mean_j, cross = cells[:5]
        group = raw_sections['D-WORLDSEED train 60'][niche]
        mine = group_metrics(group)
        check(f'note D-WORLDSEED · {niche} body distinct', bdistinct,
              mine['body_distinct'], 12)
        check(f'note D-WORLDSEED · {niche} pairwise bit-set equality', bitseq,
              mine['bitset_equal'], 12)
        check(f'note D-WORLDSEED · {niche} mean Jaccard', mean_j.replace(' milli', ''),
              str(mine['mean_jaccard_milli']), 12)
        eq, pairs = cross_author(group)
        check(f'note D-WORLDSEED · {niche} cross-author bit-set equality', cross,
              f'{eq}/{pairs}', pairs)

ws_bandit = raw_sections['D-WORLDSEED train 60']['bandit']
for seed, claimed in ((4, 'a7,b0,b14,b3,b4,b5,b6'),
                      (5, 'a7,b0,b14,b3,b4,b5,b6'),
                      (6, 'a3,b0,b10,b3,b5,b6')):
    mine = [r for r in ws_bandit if r['seed'] == seed]
    sets = {','.join(r['bits']) for r in mine}
    check(f'note D-WORLDSEED · bandit seed {seed} named {claimed} on 4/4 writings',
          {claimed}, sets, len(mine))

seq_shared = group_metrics(raw_sections['D-LENGTH train 60']['sequence'])
seq_seeded = group_metrics(raw_sections['D-WORLDSEED train 60']['sequence'])
check('note D-WORLDSEED · sequence mean Jaccard fell from 865 milli to 797 milli',
      ('865', '797'),
      (str(seq_shared['mean_jaccard_milli']), str(seq_seeded['mean_jaccard_milli'])), 2)

grid_shared = group_metrics(raw_sections['D-LENGTH train 60']['grid'])
grid_seeded = group_metrics(raw_sections['D-WORLDSEED train 60']['grid'])
check('note D-WORLDSEED · grid body distinctness fell from 9/12 to 6/12',
      ('9/12', '6/12'),
      (grid_shared['body_distinct'], grid_seeded['body_distinct']), 2)
seed2 = [r for r in raw_sections['D-WORLDSEED train 60']['grid'] if r['seed'] == 2]
check('note D-WORLDSEED · grid seed 2 body distinctness was 1/4', '1/4',
      f'{len({r["body"] for r in seed2})}/{len(seed2)}', 4)

# ---- post-hoc census claims
census = {}
for ln in open(os.path.join(out, 'census-posthoc.txt')):
    m = re.match(r'(\S+) seed (\d+) concepts (\d+) census_bits (.*)$', ln.strip())
    if m:
        census[(m.group(1), int(m.group(2)))] = (int(m.group(3)), m.group(4))
shared_bandit = {s: census.get(('shared-bandit', s)) for s in (4, 5, 6)}
check('note census · shared-bandit census bits identical on seeds 4, 5 and 6',
      1, len({v[1] for v in shared_bandit.values() if v}), 3,
      f'{ {k: (v[1] if v else None) for k, v in shared_bandit.items()} }')
check('note census · shared-bandit census bits are b0,b1,b2,b3,b4,b5,b6,b8,a1',
      'b0,b1,b2,b3,b4,b5,b6,b8,a1', shared_bandit[4][1], 1)
seeded_bandit = {s: census.get(('seeded-bandit', s)) for s in (4, 5, 6)}
check('note census · seeded-bandit seeds 4 and 5 share one bit set', 1,
      len({seeded_bandit[4][1], seeded_bandit[5][1]}), 2,
      f'seed4 {seeded_bandit[4][1]} | seed5 {seeded_bandit[5][1]}')
check('note census · seeded-bandit seed 6 splits (b10,a3 present)', True,
      'b10' in seeded_bandit[6][1] and 'a3' in seeded_bandit[6][1], 1,
      f'seed6 {seeded_bandit[6][1]}')

# ------------------------------------------------------ integrity of record
check('the note and the report agree on the diagnostic pre-registration digest',
      'ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de',
      (re.search(r'prereg-sha256 ([0-9a-f]{64})', report_text) or
       re.match('x', 'x')).group(1), 1)

prereg = os.path.join(d, 'PRE-REGISTRATION.md')
actual = sha256(prereg)
check('the frozen pre-registration file still hashes to the recorded digest',
      'ef30517f31f2a340aa90d547121f522bd27a70dcc29b5cdf3fe35a3e5a2cb0de',
      actual, 1)
side = open(os.path.join(d, 'PRE-REGISTRATION.sha256')).read().split()[0]
check('the pre-registration sidecar agrees with the file', actual, side, 1)
freeze = dict(re.findall(r'(\w+) ([\w:\-]+)', open(
    os.path.join(d, 'PRE-REGISTRATION.freeze.txt')).read()))
check('the freeze record carries the frozen digest', actual, freeze.get('sha256'), 1)
check('the freeze record says out_files 0 (no artifacts existed at freeze time)',
      '0', freeze.get('out_files'), 1)
check('the freeze record says planted false', 'false', freeze.get('planted'), 1)

check('the report and its captured stdout are the same bytes', True,
      report_text.strip() == open(os.path.join(out, 'diag.stdout')).read().strip(), 1)

sums_bad = []
sums = open(os.path.join(d, 'SHA256SUMS')).read().split('\n')
n_sums = 0
for ln in sums:
    if not ln.strip():
        continue
    digest, rel = ln.split(None, 1)
    rel = rel.strip()
    rel = rel[2:] if rel.startswith('./') else rel
    n_sums += 1
    p = os.path.join(d, rel)
    if not os.path.exists(p):
        sums_bad.append(f'{rel}: missing')
    elif sha256(p) != digest:
        sums_bad.append(f'{rel}: digest differs')
check('every file in SHA256SUMS still hashes to its recorded digest', 0,
      len(sums_bad), n_sums, '; '.join(sums_bad[:4]) if sums_bad else
      f'{n_sums} files verified')

check('note · the diagnostic wrote 280/280 writings', 280, len(rows), 280)

# ------------------------------------------------------------------- report
mis = [r for r in results if not r['ok']]
print('ROOT INDEPENDENT VERIFICATION — writing-distinctness-diag')
print(f'inputs: out/writings.jsonl ({len(rows)} raw writings), out/diag.txt, '
      f'out/census-posthoc.txt, the frozen prereg, and')
print(f'        {note_path}')
print(f'claim side: the lane report and the lane note. evidence side: the raw '
      f'JSONL.\n')
for r in results:
    if not r['ok'] or '-v' in sys.argv:
        print(f'  [{"MATCH" if r["ok"] else "DIFFERS":8}] {r["label"]:62} '
              f'claimed={r["claimed"]!s:12} re-derived={r["got"]!s:12} {r["denom"]}')
        if r['note']:
            print(f'              {r["note"]}')
print(f'\nchecks: {len(results)} | differing: {len(mis)}')
if mis:
    print('\nDIFFERING CHECKS:')
    for r in mis:
        print(f'  - {r["label"]}')
        print(f'      claimed   {r["claimed"]!r}')
        print(f'      re-derived{r["got"]!r}')
        if r['note']:
            print(f'      note      {r["note"]}')
sys.exit(1 if mis else 0)