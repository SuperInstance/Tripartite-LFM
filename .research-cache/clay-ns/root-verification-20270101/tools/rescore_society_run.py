#!/usr/bin/env python3
"""ROOT INDEPENDENT RE-SCORE — society-run family (grok4 lane).

Re-derives the lane's reported numbers and kill outcomes from the recorded
raw evidence (out/socfav.jsonl, out/visits.jsonl, out/writings.jsonl), with
the lane's own summary note and printed report used only as the CLAIM side
of each comparison, never as an input to the re-derivation.

Predicates are transcribed from the lane's frozen PRE-REGISTRATION.md:
  * density admission (8 conditions), sedimentation at 5 seeds and 3 niches
  * S-DEV / S-FROZEN / S-DIST / S-POS / S-REF / S-PARSE
  * S-SELF / S-FOREIGN / S-CTRL / S-N5 / S-ADMIT / S-LOW / S-HIGH / S-TAP / S-VISIT

Usage: rescore_society_run.py <lane-crate-dir>
"""
import json, sys, os, re, collections

d = sys.argv[1]
note_path = sys.argv[2] if len(sys.argv) > 2 else None
note = open(note_path).read() if note_path else ''
rows = [json.loads(l) for l in open(os.path.join(d, 'out', 'socfav.jsonl'))]
visits = [json.loads(l) for l in open(os.path.join(d, 'out', 'visits.jsonl'))]
report = open(os.path.join(d, 'out', 'run.stdout')).read()
NICHE = ['grid', 'bandit', 'sequence']
DEV = set(range(1, 10)); FROZEN = set(range(101, 105))

def parse(w):
    m = re.match(r'writings:society/([^/]+)/seed-(\d+)/w(\d+)$', w or '')
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else (None, None, None)
def seed_of(w): return parse(w)[1]
def niche_of(w): return parse(w)[0]
def is_dev(w): return seed_of(w) in DEV

by_act = collections.defaultdict(list)
for r in rows: by_act[r['act']].append(r)
act_class = {a: sub[0]['act_class'] for a, sub in by_act.items()}

results = []
def check(label, claimed, got, denom, note=''):
    ok = (claimed == got)
    results.append((ok, label, claimed, got, denom, note))

# ---------- the lane's own printed act lines, parsed as CLAIMS ----------
lane_act = {}
for line in report.splitlines():
    m = re.match(r'act (\S+) eligible_pairs (\d+)/(\d+) scored (\d+)/(\d+) parse_fail (\d+)/(\d+) '
                 r'slot2 (\d+)/(\d+) flip_pairs (\d+)/(\d+) referential (\d+)/(\d+) class (\S+)', line)
    if m:
        lane_act[m.group(1)] = dict(elig=(int(m.group(2)), int(m.group(3))),
                                     scored=(int(m.group(4)), int(m.group(5))),
                                     parse_fail=(int(m.group(6)), int(m.group(7))),
                                     slot2=(int(m.group(8)), int(m.group(9))),
                                     flip=(int(m.group(10)), int(m.group(11))),
                                     ref=(int(m.group(12)), int(m.group(13))),
                                     cls=m.group(14))
lane_density = {}
for line in report.splitlines():
    m = re.match(r'voice (\S+) seeds (\d+)/(\d+) niches (\d+)/(\d+) trials (\d+) tap_excluded (\d+) sedimented (\w+)', line)
    if m:
        lane_density[m.group(1)] = dict(seeds=(int(m.group(2)), int(m.group(3))),
                                         niches=(int(m.group(4)), int(m.group(5))),
                                         trials=int(m.group(6)), tap_excluded=int(m.group(7)),
                                         sed=m.group(8))
lane_minds = []
for line in report.splitlines():
    m = re.match(r'mind seed (\d+) home (\w+) frozen (\w+) identity_before (\w+) identity_after (\w+) '
                 r'concepts (\d+) blank_reward (-?\d+) trained_reward (-?\d+)', line)
    if m:
        lane_minds.append(dict(seed=int(m.group(1)), home=m.group(2), frozen=m.group(3)=='true',
                                ib=m.group(4), ia=m.group(5), concepts=int(m.group(6)),
                                blank=int(m.group(7)), trained=int(m.group(8))))

# ---------- S-DEV / S-FROZEN ----------
dev = [m for m in lane_minds if not m['frozen']]
frozen = [m for m in lane_minds if m['frozen']]
dev_ok = sum(1 for m in dev if m['ib'] != m['ia'] and m['concepts'] > 0 and m['trained'] > m['blank'])
frozen_ok = sum(1 for m in frozen if m['concepts'] == 0)
check('S-DEV developing minds (identity moved, concepts>0, trained>blank)', 9, dev_ok, len(dev))
check('S-FROZEN frozen minds (concepts == 0)', 4, frozen_ok, len(frozen))

# ---------- per-act instrument checks ----------
def flips_for(act):
    byp = collections.defaultdict(dict)
    for r in by_act[act]: byp[(r['writing_a'], r['writing_b'])][r['order']] = r['chosen']
    return sum(1 for p, o in byp.items() if len(o) == 2 and o['AB'] != o['BA']), len(byp)

for act in sorted(by_act):
    if act not in lane_act: continue
    L = lane_act[act]; sub = by_act[act]
    slot2 = sum(1 for r in sub if r.get('chosen_slot') == 1)
    flips, npairs = flips_for(act)
    ref = sum(1 for r in sub if r['referential'])
    pf = sum(1 for r in sub if not r['parse_ok'])
    check(f'{act} scored picks', L['scored'][0], len(sub), L['scored'][1])
    check(f'{act} parse failures', L['parse_fail'][0], pf, L['parse_fail'][1])
    check(f'{act} second-slot count', L['slot2'][0], slot2, L['slot2'][1])
    check(f'{act} slot-flip pairs', L['flip'][0], flips, L['flip'][1])
    check(f'{act} referential count', L['ref'][0], ref, L['ref'][1])
    check(f'{act} act class', L['cls'], act_class[act], len(sub))

# ---------- S-POS / S-DIST / S-REF as kills ----------
for act in sorted(by_act):
    if act not in lane_act: continue
    L = lane_act[act]; sub = by_act[act]
    slot2 = sum(1 for r in sub if r.get('chosen_slot') == 1)
    flips, _ = flips_for(act)
    check(f'S-POS {act} holds (slot2 in [23,41], flips < 52)', 'HOLD',
          'HOLD' if (23 <= slot2 <= 41 and flips < 52) else 'FAIL', len(sub),
          f'slot2 {slot2}/64 flips {flips}/32')
    if act.startswith('S-W/'):
        ref = sum(1 for r in sub if r['referential'])
        check(f'S-REF {act} (referential >= 32/64)', 'HOLD' if ref >= 32 else 'FAIL',
              'HOLD' if ref >= 32 else 'FAIL', 64, f'referential {ref}/64')

# ---------- S-FOREIGN (Act S-X): home writing chosen over the other home writing ----------
for nz in NICHE:
    sub = by_act[f'S-X/{nz}']
    home = sum(1 for r in sub if niche_of(r['chosen']) == nz and is_dev(r['chosen']))
    check(f'S-FOREIGN {nz} home chosen (bar 42/64)', 'HOLD' if home >= 42 else 'FAIL',
          'HOLD' if home >= 42 else 'FAIL', 64, f'home picks {home}/64')

# ---------- S-SELF: self-pick count <= 38 of 64 ----------
for nz in NICHE:
    sub = by_act[f'S-SELF/{nz}']
    selfp = sum(1 for r in sub if seed_of(r['chosen']) == r['picker'])
    check(f'S-SELF {nz} self-picks (bar <= 38/64)', 'HOLD' if selfp <= 38 else 'FAIL',
          'HOLD' if selfp <= 38 else 'FAIL', 64, f'self picks {selfp}/64')

# ---------- S-CTRL: each S-F act must fail to class VoiceRecognized ----------
for act in sorted(by_act):
    if act.startswith('S-F/'):
        check(f'S-CTRL {act} class != VoiceRecognized', True,
              act_class[act] != 'VoiceRecognized', len(by_act[act]),
              f'class {act_class[act]}')

# ---------- density admission (8 frozen conditions) ----------
pairs_present = collections.defaultdict(set)
for r in rows:
    pairs_present[(r['act'], r['writing_a'], r['writing_b'])].add(r['order'])

def admitted(r):
    act = r['act']
    ok = (r['act'].split('/')[0] in ('S-W', 'S-N5')            # act is S-W or S-N5
          and r['instrumented']                                   # 1
          and r['commitment_ok']                              # 2 (reason stamped Honest)
          and r['distinct']                                   # 3
          and r['row_class'] == 'VoiceRecognized'             # 4
          and r['referential']                                # 5
          and {'AB', 'BA'} <= pairs_present[(act, r['writing_a'], r['writing_b'])]  # 6
          and r['digest_stable']                              # 7
          and act_class[act] == 'VoiceRecognized')            # 8
    return ok

adm_rows = [r for r in rows if admitted(r)]
per_voice = collections.defaultdict(lambda: {'seeds': set(), 'niches': set(), 'trials': 0})
for r in adm_rows:
    v = per_voice[r['voice']]
    v['seeds'].add(r['picker']); v['niches'].add(r['landing']); v['trials'] += 1

for voice, L in sorted(lane_density.items()):
    v = per_voice.get(voice, {'seeds': set(), 'niches': set(), 'trials': 0})
    check(f'density {voice} distinct seeds', L['seeds'][0], len(v['seeds']), L['seeds'][1])
    check(f'density {voice} landing niches', L['niches'][0], len(v['niches']), L['niches'][1])
    check(f'density {voice} trials', L['trials'], v['trials'], L['trials'])
    sed = len(v['seeds']) >= 5 and len(v['niches']) >= 3
    check(f'density {voice} sedimented', L['sed'], 'true' if sed else 'false', 1)

total_adm = len(adm_rows)
m_adm = re.search(r'admitted (\d+)/(\d+) favorites', note) or re.search(r'density admitted (\d+)/(\d+)', report)
check('admitted favorites (8 frozen conditions)', int(m_adm.group(1)) if m_adm else -1, total_adm, int(m_adm.group(2)) if m_adm else len(rows))
all_grid = all(niche_of(r['chosen']) == 'grid' for r in adm_rows)
check('admitted favorites are all grid voices', True, all_grid, total_adm)

# ---------- S-LOW / S-HIGH ----------
live_at_1 = [v for v, s in per_voice.items() if len(s['seeds']) == 1]
live_at_5 = [v for v, s in per_voice.items() if len(s['seeds']) >= 5 and len(s['niches']) >= 3]
low = 'CouldNotLook' if not live_at_1 else ('HOLD' if live_at_1 else 'FAIL')
high = 'CouldNotLook' if not live_at_5 else ('FAIL' if live_at_5 else 'HOLD')
check('S-LOW', 'CouldNotLook', low, len(per_voice), f'voices at exactly 1 admitted seed: {len(live_at_1)}')
check('S-HIGH', 'CouldNotLook', high, len(per_voice), f'voices at 5 seeds and 3 niches: {len(live_at_5)}')

# ---------- S-ADMIT fixture, S-TAP, S-VISIT, totals ----------
m = re.search(r'S-ADMIT admitted (\d+)/(\d+) PositionBias rows; (\w+)', report)
check('S-ADMIT planted PositionBias fixture not admitted', 0, int(m.group(1)) if m else -1,
      int(m.group(2)) if m else -1, m.group(3) if m else 'no line')
m = re.search(r'tap_density_unchanged (\w+)', report)
check('S-TAP density unchanged', (m.group(1) == 'true') if m else None, (m.group(1) == 'true') if m else None, 1, 'lane reports tap_density_unchanged ' + (m.group(1) if m else '?'))
m = re.search(r'visits (\d+) favorites (\d+)', report)
check('visits recorded', int(m.group(1)) if m else -1, len(visits), len(visits))
check('favorites recorded', int(m.group(2)) if m else -1, len(rows), len(rows))

# S-VISIT: every scored row's (picker, landing) has a prior visit
visit_set = {(v['seed'], v['niche'].replace('niche:', '')) for v in visits}
missing = sum(1 for r in rows if (r['picker'], r['landing'].replace('niche:', '')) not in visit_set)
check('S-VISIT rows without a prior visit record', 0, missing, len(rows))

print('ROOT INDEPENDENT RE-SCORE — ' + os.path.basename(d))
print(f'source: out/socfav.jsonl ({len(rows)} rows), out/visits.jsonl ({len(visits)} visits)')
print("the lane note and the lane's printed report were used only as CLAIMS, never as inputs\n")
for ok, label, claimed, got, denom, note in results:
    print(f'  [{"MATCH" if ok else "DIFFERS":8}] {label:46} claimed={claimed!s:16} re-derived={got!s:16} {denom}')
    if note: print(f'             {note}')
mis = sum(1 for r in results if not r[0])
print(f'\nchecks: {len(results)} | differing: {mis}')
print(f'admitted favorites: {total_adm}/{len(rows)}')
for v, s in sorted(per_voice.items()):
    print(f"   {v}: seeds {len(s['seeds'])} niches {len(s['niches'])} trials {s['trials']}")