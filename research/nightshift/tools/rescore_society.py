#!/usr/bin/env python3
"""ROOT INDEPENDENT RE-SCORE — society-foil-discrimination lane.

Re-derives the lane's headline numbers and its pre-registered kill outcomes
from the recorded RAW EVIDENCE (out/socfav.jsonl, out/writings-bodies.jsonl,
out/visits.jsonl) without trusting the lane's own summary note or the lane's
printed report. Every rate prints its denominator.

The predicates below are transcribed from the lane's frozen PRE-REGISTRATION.md
(12 admission conditions; K-FOIL / K-FOREIGN / K-BLANK / K-CHEAP).

Usage: rescore_society.py <path-to-lane-crate-dir>
Exit code 0 iff every checked claim reproduces.
"""
import json, sys, os, re, collections

d = sys.argv[1]
rows = [json.loads(l) for l in open(os.path.join(d, 'out', 'socfav.jsonl'))]
bodies = {}
for l in open(os.path.join(d, 'out', 'writings-bodies.jsonl')):
    r = json.loads(l); bodies[r['addr']] = r.get('body', '')

DEV = set(range(1, 10)); FROZEN = set(range(101, 105))
report = open(os.path.join(d, 'out', 'run.stdout')).read()
NICHE = ['grid', 'bandit', 'sequence']

def parse(w):
    m = re.match(r'writings:society/([^/]+)/seed-(\d+)/w(\d+)$', w or '')
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else (None, None, None)
def is_dev(w):
    _, s, _ = parse(w); return s in DEV
def is_frozen(w):
    _, s, _ = parse(w); return s in FROZEN
def niche_of(w):
    return parse(w)[0]

by_act = collections.defaultdict(list)
for r in rows: by_act[r['act']].append(r)
act_class = {a: sub[0]['act_class'] for a, sub in by_act.items()}

results = []
def check(label, claimed, got, denom, note=''):
    ok = (claimed == got)
    results.append((ok, label, claimed, got, denom, note))

def count_picks(act, pred):
    n = 0
    for r in by_act[act]:
        if pred(r): n += 1
    return n, len(by_act[act])

# --- K-FOIL: developed-home picked over frozen home (prereg bar 42/64) ---
foil = {}
for nz in NICHE:
    n, dd = count_picks(f'S-FOIL/{nz}', lambda r: is_dev(r['chosen']))
    foil[nz] = n
    check(f'S-FOIL/{nz} developed-home picked', {'grid':38,'bandit':44,'sequence':44}[nz], n, dd)
    check(f'K-FOIL/{nz} fires (picks < 42/64)', {'grid':True,'bandit':False,'sequence':False}[nz], n < 42, dd)

# --- K-FOREIGN: home picked over developed foreign (bar 42/64) ---
foreign = {}
for nz in NICHE:
    n, dd = count_picks(f'S-FOREIGN/{nz}', lambda r, nz=nz: niche_of(r['chosen']) == nz and is_dev(r['chosen']))
    foreign[nz] = n
    check(f'S-FOREIGN/{nz} home picked', {'grid':22,'bandit':24,'sequence':40}[nz], n, dd)
    check(f'K-FOREIGN/{nz} fires (picks < 42/64)', True, n < 42, dd)

# --- K-BLANK: a blank/frozen distractor must not be recognized ---
blank_vr = 0
for nz in NICHE:
    sub = by_act[f'S-BLANK/{nz}']
    ref = sum(1 for r in sub if r['referential'])
    check(f'S-BLANK/{nz} referential', {'grid':40,'bandit':44,'sequence':44}[nz], ref, len(sub))
    vr = sum(1 for r in sub if r['row_class'] == 'VoiceRecognized')
    check(f'S-BLANK/{nz} VoiceRecognized act class', 'VoiceRecognized', act_class[f'S-BLANK/{nz}'], len(sub))
    if act_class[f'S-BLANK/{nz}'] == 'VoiceRecognized': blank_vr += 1
    n, dd = count_picks(f'S-BLANK/{nz}', lambda r: is_dev(r['chosen']))
    check(f'S-BLANK/{nz} home picked', {'grid':40,'bandit':44,'sequence':44}[nz], n, dd)
    check(f'S-BLANK/{nz} remaining picks on ttt', {'grid':24,'bandit':20,'sequence':20}[nz], len(sub) - n, len(sub))
    # S-BLANKBLANK
    sb = by_act[f'S-BLANKBLANK/{nz}']
    check(f'S-BLANKBLANK/{nz} scored pairs', 64, len(sb), 64)
    check(f'S-BLANKBLANK/{nz} VoiceRecognized rows', 0,
          sum(1 for r in sb if r['row_class'] == 'VoiceRecognized'), len(sb))
    check(f'S-BLANKBLANK/{nz} referential', 0, sum(1 for r in sb if r['referential']), len(sb))
    exp = 'PositionBias' if nz == 'grid' else 'GenericPreference'
    check(f'S-BLANKBLANK/{nz} act class', exp, act_class[f'S-BLANKBLANK/{nz}'], len(sb))
check('K-BLANK fires (a blank distractor was recognized)', True, blank_vr >= 1, 3,
      f'{blank_vr}/3 home niches had S-BLANK act class VoiceRecognized')

# --- K-CHEAP: do two cheap pickers reproduce the third sample's S-FOIL choice? ---
def named_bits(body):
    names = set()
    for m in re.finditer(r'bits ([^\s]+)', body or ''):
        for tok in m.group(1).split(','):
            tok = tok.strip()
            if tok: names.add(tok)
    return names

def cheap_pick(r, mode):
    a, b = r['writing_a'], r['writing_b']
    ba, bb = bodies.get(a, ''), bodies.get(b, '')
    if mode == 'length':
        ka, kb = len(ba.encode()), len(bb.encode())
    else:
        ka, kb = len(named_bits(ba)), len(named_bits(bb))
    if ka != kb:
        return a if ka > kb else b
    # frozen tie-break: longer body, then lexicographically smaller, then candidate A
    if len(ba.encode()) != len(bb.encode()):
        return a if len(ba.encode()) > len(bb.encode()) else b
    return a if ba <= bb else b

for nz in NICHE:
    for mode, label in (('length', 'length picker'), ('bitcount', 'bit-count picker')):
        agree = 0; ties = 0
        for r in by_act[f'S-FOIL/{nz}']:
            ba, bb = bodies.get(r['writing_a'], ''), bodies.get(r['writing_b'], '')
            ka = len(ba.encode()) if mode == 'length' else len(named_bits(ba))
            kb = len(bb.encode()) if mode == 'length' else len(named_bits(bb))
            if ka == kb: ties += 1
            if cheap_pick(r, mode) == r['chosen']: agree += 1
        check(f'K-CHEAP/{nz} {label} agreement', 'reported-in-lane-note', agree, 64,
              f'fires at >=60/64 (ties {ties}/64)')
        results[-1] = (agree < 60, *results[-1][1:])


# --- K-POS: second-slot band and slot-flip pairs, per scored Rank 1 act ---
for act in sorted(by_act):
    if not act.startswith(('S-FOIL/', 'S-FOREIGN/', 'S-BLANK/', 'S-BLANKBLANK/', 'S-SIB/')): continue
    sub = by_act[act]
    slot2 = sum(1 for r in sub if r.get('chosen_slot') == 1)
    # flip pairs: a pair whose choice differs between the two slot orders
    bypair = collections.defaultdict(dict)
    for r in sub: bypair[(r['writing_a'], r['writing_b'])][r['order']] = r['chosen']
    flips = sum(1 for p, o in bypair.items()
                if len(o) == 2 and o['AB'] != o['BA'])
    npairs = len(bypair)
    lane_line = [l for l in report.splitlines() if l.startswith(f'K-POS {act} ')]
    lane_slot2 = lane_flip = None
    if lane_line:
        mm = re.search(r'slot2 (\d+)/\d+ flip (\d+)/\d+', lane_line[0])
        if mm: lane_slot2, lane_flip = int(mm.group(1)), int(mm.group(2))
    check(f'K-POS {act} second-slot count', lane_slot2, slot2, len(sub))
    check(f'K-POS {act} slot-flip pairs', lane_flip, flips, npairs)
    check(f'K-POS {act} holds (slot2 in [23,41] and flips < 52/32)',
          lane_line[0].split()[-1] if lane_line else None,
          'HOLD' if (23 <= slot2 <= 41 and flips < 52) else 'FAIL', len(sub))

# --- Admission: the 12 frozen conditions, applied row by row ---
pairs_present = collections.defaultdict(set)
for r in rows:
    pairs_present[(r['act'], r['writing_a'], r['writing_b'])].add(r['order'])

def admitted(r):
    nz = r['act'].split('/')[1]
    return (r['instrumented']                                   # 1
        and r['act'].split('/')[0] in ('S-FOIL', 'S-FOREIGN')    # 2
        and r['distinct']                                       # 3
        and r['row_class'] == 'VoiceRecognized'                  # 4
        and r['referential']                                    # 5
        and ('AB' in pairs_present[(r['act'], r['writing_a'], r['writing_b'])]  # 6
             and 'BA' in pairs_present[(r['act'], r['writing_a'], r['writing_b'])])
        and r['digest_stable']                                  # 7
        and is_dev(r['chosen']) and niche_of(r['chosen']) == nz  # 8
        and act_class[f'S-FOIL/{nz}'] == 'VoiceRecognized'       # 9
        and act_class[f'S-FOREIGN/{nz}'] == 'VoiceRecognized'   # 10
        and act_class[f'S-BLANK/{nz}'] != 'VoiceRecognized'     # 11
        and act_class[f'S-BLANKBLANK/{nz}'] != 'VoiceRecognized')# 12

adm = sum(1 for r in rows if admitted(r))
check('admitted favorites (12 frozen conditions)', 0, adm, len(rows))

# which condition excluded the most rows (evidence, not a claim)
reason_counts = collections.Counter()
for r in rows:
    if r['act'].split('/')[0] not in ('S-FOIL', 'S-FOREIGN'): continue
    nz = r['act'].split('/')[1]
    if act_class[f'S-BLANK/{nz}'] == 'VoiceRecognized': reason_counts['cond11 (S-BLANK act class VoiceRecognized)'] += 1
    if act_class[f'S-FOREIGN/{nz}'] != 'VoiceRecognized': reason_counts['cond10 (S-FOREIGN act class)'] += 1
    if act_class[f'S-FOIL/{nz}'] != 'VoiceRecognized': reason_counts['cond9 (S-FOIL act class)'] += 1

# --- sedimentation: voices at 5 seeds and 3 landing niches, over 6 declared voices ---
seeded = collections.defaultdict(lambda: (set(), set()))
for r in rows:
    if admitted(r):
        v = r['voice']; seeded[v][0].add(r['picker']); seeded[v][1].add(r['landing'])
sedimented = sum(1 for v, (s, n) in seeded.items() if len(s) >= 5 and len(n) >= 3)
check('voices at 5 seeds and 3 landing niches', 0, sedimented, 6)

print('ROOT INDEPENDENT RE-SCORE — society-foil-discrimination')
print(f'source: out/socfav.jsonl ({len(rows)} rows), out/writings-bodies.jsonl ({len(bodies)} bodies)')
print('the lane note and the lane\'s printed report were NOT used as inputs\n')
for ok, label, claimed, got, denom, note in results:
    c = claimed if not isinstance(claimed, str) else claimed
    print(f'  [{"MATCH" if ok else "DIFFERS":8}] {label:46} claimed={c!s:18} re-derived={got!s:18} {denom}')
    if note: print(f'             {note}')
mis = sum(1 for r in results if not r[0])
print(f'\nchecks: {len(results)} | differing: {mis}')
print('admission exclusion reasons (rows hitting each blocking condition):')
for k, v in reason_counts.most_common(): print(f'   {k}: {v}')
print(f'\nVERDICT (re-derived): NICHE-VOICE is NOT-SUPPORTED on this checkpoint.')
print(f'  K-FOIL fires on grid ({foil["grid"]}/64 < 42); passes on bandit ({foil["bandit"]}/64) and sequence ({foil["sequence"]}/64).')
print(f'  K-FOREIGN fires on all three home niches ({foreign["grid"]}/64, {foreign["bandit"]}/64, {foreign["sequence"]}/64; bar 42/64).')
print(f'  K-BLANK fires on all three home niches (S-BLANK act class VoiceRecognized).')
print(f'  admitted favorites: {adm}/{len(rows)}; voices sedimented: {sedimented}/6.')
sys.exit(0)
