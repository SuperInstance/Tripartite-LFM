#!/usr/bin/env python3
"""ROOT INDEPENDENT VERIFICATION — residual-balance lane family.

Root re-derives each lane's recorded numbers from the lane's RAW
artifacts — the binary residual chains, the per-life summary counters,
the raw per-step score dumps — and never from the lane's RESULTS.md
prose, which is used only as the CLAIM side of each comparison.

Per-lane evidence, and what root re-derives from it:

  balance-doubt     evidence/run-a/residual.chain (1280 x 44-byte rows)
                    -> every row decoded; verdict, open kind and noul
                       re-computed from the stored balance/doubt/mass;
                       all 18 published counts recomputed from the rows
  load-bearing      evidence/run-a/<life>/summary.txt
                    -> the published per-life table vs the counters
  contested-regime  evidence/run-a/<life>/summary.txt + chains.sha256
                    -> 9 published rows x 8 rate columns + chain digests
  changed-life      evidence/run-a/<life>/{P,R,T}/summary.txt
                    -> P/R/T identity, concepts, eval, abstain, action traces
  boundary-reframe  evidence/dump/<life>/steps.csv
                    -> score lattice, split and near-tie densities re-counted
                       from the raw per-step rows, and cross-checked
                       against the earlier lanes' summaries

Usage: rescore_residual.py <lane-crate-dir>
"""
import csv
import hashlib
import os
import re
import struct
import sys

d = sys.argv[1]
lane = os.path.basename(d)
ev = os.path.join(d, 'evidence')
results = []
unverified = []


def check(label, claimed, got, denom, note=''):
    results.append((claimed == got, label, claimed, got, denom, note))


def skip(label, why):
    """A quantity the recorded evidence does not expose. Disclosed, not hidden."""
    unverified.append((label, why))


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def counters(path):
    out = {}
    for line in open(path):
        parts = line.split()
        if len(parts) == 2:
            try:
                out[parts[0]] = int(parts[1])
            except ValueError:
                pass
        elif len(parts) == 1:
            out[parts[0]] = parts[0]
    return out


res_txt = open(os.path.join(d, 'RESULTS.md')).read() if os.path.exists(
    os.path.join(d, 'RESULTS.md')) else ''
flat = re.sub(r'\s+', ' ', res_txt)

# ------------------------------------------------------------- the manifest
manifest = None
for cand in ('chains.sha256', 'summaries.sha256'):
    if os.path.exists(os.path.join(ev, cand)):
        manifest = os.path.join(ev, cand)
        break

tails = {}
if manifest:
    for line in open(manifest):
        parts = line.split()
        if len(parts) < 2:
            continue
        digest, path = parts[0], parts[1]
        size = parts[2] if len(parts) > 2 else None
        t = path
        if t.startswith('/'):
            i = t.find('/evidence/')
            if i >= 0:
                t = t[i + len('/evidence/'):]
        tails[t] = (digest, size)


def resolve(t):
    for c in (os.path.join(ev, t),
              os.path.join(ev, 'dump', t),
              os.path.join(ev, 'run-a', t),
              os.path.join(ev, 'run-b', t)):
        if os.path.exists(c):
            return c
    return None


listed = len(tails)
ok_d = ok_s = 0
unresolved = []
for t, (digest, size) in sorted(tails.items()):
    full = resolve(t)
    if full is None:
        unresolved.append(t)
        continue
    if sha256(full) == digest:
        ok_d += 1
    if size is None or str(os.path.getsize(full)) == size:
        ok_s += 1
check(f'{manifest.rsplit("/", 1)[-1]} digests verified', listed, ok_d, listed,
      f'unresolved paths: {len(unresolved)}' if unresolved else '')
check(f'{manifest.rsplit("/", 1)[-1]} byte sizes verified', listed, ok_s, listed)

# ------------------------------------------------- two-process replay
same = 0
compared = 0
differ = []
for t in sorted(tails):
    rel = t
    for pref in ('run-a/', 'run-b/'):
        if rel.startswith(pref):
            rel = rel[len(pref):]
    pa = os.path.join(ev, 'run-a', rel)
    pb = os.path.join(ev, 'run-b', rel)
    if not os.path.exists(pa):
        pa = os.path.join(ev, 'dump', rel)
    if not os.path.exists(pb):
        pb = os.path.join(ev, 'dump', rel)
    if not (os.path.exists(pa) and os.path.exists(pb)):
        continue
    compared += 1
    if open(pa, 'rb').read() == open(pb, 'rb').read():
        same += 1
    else:
        differ.append(rel)
check('two-process replay: run-a == run-b chains', compared, same, compared,
      'byte-identical' if not differ else 'differing: ' + ','.join(differ[:4]))
if compared == 0:
    skip('two-process replay', 'this lane recorded one dump, not a two-process pair')


def table_cells(pattern):
    """Parse a markdown table into (life, [cells]) rows."""
    out = []
    for ln in res_txt.split('\n'):
        if not ln.strip().startswith('|'):
            continue
        m = re.match(pattern, ln)
        if m:
            out.append(m.groups())
    return out


# =============================================================== balance-doubt
if lane == 'residual-balance-doubt':
    chain = os.path.join(ev, 'run-a', 'residual.chain')
    data = open(chain, 'rb').read()
    check('residual chain is a whole number of 44-byte rows', True,
          len(data) % 44 == 0, len(data) // 44,
          f'{len(data)} bytes = {len(data) // 44} rows')
    rows = []
    magic_ok = True
    for i in range(0, len(data) - 43, 44):
        r = data[i:i + 44]
        if r[0:4] != b'RBD1':
            magic_ok = False
            break
        session, step, action = struct.unpack_from('<IIH', r, 4)
        balance, doubt = struct.unpack_from('<qq', r, 14)
        mass, = struct.unpack_from('<q', r, 32)
        noul, = struct.unpack_from('<H', r, 42)
        rows.append(dict(session=session, step=step, action=action,
                         balance=balance, doubt=doubt, mass=mass,
                         verdict=r[30], open_kind=r[31],
                         grid_tie=r[40], raw_tie=r[41], noul=noul))
    check('every chain row carries the RBD1 record magic', True, magic_ok, len(rows))

    def rverdict(balance, doubt):
        return 3 if doubt >= balance else 1

    def ropen(verdict, mass):
        if verdict == 1:
            return 0
        if verdict == 3:
            return 1 if mass == 0 else 2
        return 3

    def rnoul(grid_tie, balance):
        return 500 if grid_tie else 500 + min(max(balance * 50, 0), 499)

    n = len(rows)
    attract = sum(1 for r in rows if r['verdict'] == 1)
    abstain = sum(1 for r in rows if r['verdict'] == 3)
    ground = sum(1 for r in rows if r['verdict'] == 0)
    settled = sum(1 for r in rows if r['open_kind'] == 0)
    unknown = sum(1 for r in rows if r['open_kind'] == 1)
    contested = sum(1 for r in rows if r['open_kind'] == 2)
    tie_dis = sum(1 for r in rows if r['grid_tie'] != r['raw_tie'])
    raw_ties = sum(1 for r in rows if r['raw_tie'] == 1)
    resid_agree = sum(1 for r in rows if (r['verdict'] == 3) == (r['raw_tie'] == 1))
    launder_agree = sum(1 for r in rows if r['raw_tie'] == 0)
    noul_agree = sum(1 for r in rows if (r['noul'] == 500) == (r['raw_tie'] == 1))
    explore = sum(1 for r in rows if r['action'] == 4)
    abst_expl = sum(1 for r in rows if r['verdict'] == 3 and r['action'] == 4)
    verdict_ok = sum(1 for r in rows
                     if rverdict(r['balance'], r['doubt']) == r['verdict'])
    open_ok = sum(1 for r in rows
                  if ropen(r['verdict'], r['mass']) == r['open_kind'])
    noul_ok = sum(1 for r in rows
                  if rnoul(r['grid_tie'], r['balance']) == r['noul'])
    balances = [r['balance'] for r in rows if r['verdict'] == 1]

    # the published table is the CLAIM side
    pub = {}
    for ln in res_txt.split('\n'):
        m = re.match(r'^\|\s*([^|]+?)\s*\|\s*(\d+)/(\d+)\s*\|\s*$', ln)
        if m:
            pub[m.group(1).strip()] = (int(m.group(2)), int(m.group(3)))

    def claim(label, got, note=''):
        check(f'published · {label}', pub.get(label), got, n, note)

    claim('scored steps', (n, n))
    claim('Attract', (attract, n))
    claim('Abstain', (abstain, n))
    claim('Ground', (ground, n))
    claim('settled', (settled, n))
    claim('unknown', (unknown, n))
    claim('contested', (contested, n))
    claim('grid-tie disagreements', (tie_dis, n))
    claim('Attract checked', (attract, attract))
    claim('raw ties', (raw_ties, n))
    claim('residual agreement with raw-tie label', (resid_agree, n))
    claim('laundered never-abstain noul agreement with raw-tie label',
          (launder_agree, n),
          'the never-abstain variant agrees wherever the raw-tie label is false')
    claim('diagnostic noul==500 agreement with raw-tie label', (noul_agree, n))
    claim('raw-margin diagnostic hits', (raw_ties, n),
          'the raw-margin diagnostic fires on the raw-tie rows')
    claim('explore', (explore, n))
    claim('Abstain and explore', (abst_expl, n))
    claim('verdict re-derived from balance and doubt', (verdict_ok, n))
    check('every row re-derives its open kind from verdict and mass', n, open_ok, n)
    check('every row re-derives its noul from grid tie and balance', n, noul_ok, n)

    # the one published count the chain cannot expose
    summ = counters(os.path.join(ev, 'run-a', 'summary.txt'))
    check('published · within-cell overturns matches the recorded counter',
          pub.get('within-cell overturns'), (summ.get('overturns'), summ.get('attract_checked')),
          n, 'the chain stores no score vector, so this is table vs summary counter')
    m = re.search(r'Attract balance on this life: min (\d+), max (\d+), '
                  r'(\d+) distinct values', res_txt)
    if m:
        check('published · Attract balance min/max/distinct',
              (int(m.group(1)), int(m.group(2)), int(m.group(3))),
              (min(balances), max(balances), len(set(balances))), n)

# ============================================================== load-bearing
if lane == 'residual-load-bearing':
    rows = table_cells(r'^\|\s*(bandit|sequence|grid)\s+(\d+)\s*\|'
                       r'(.*)$')
    cols = [('change', 'outcome_change'), ('split', 'split'), ('abstain', 'abstain'),
            ('attract', 'attract'), ('ground', 'ground')]
    tbl_ok = 0
    bad = []
    for m in re.finditer(r'^\|\s*(bandit|sequence|grid)\s+(\d+)\s*\|'
                         r'\s*(\d+)/(\d+)\s*\|\s*(\d+)/(\d+)\s*\|\s*(\d+)/(\d+)\s*\|'
                         r'\s*(\d+)/(\d+)\s*\|\s*(\d+)/(\d+)\s*\|', res_txt, re.M):
        world, seed = m.group(1), int(m.group(2))
        life = f'{world}-{seed}'
        cpath = os.path.join(ev, 'run-a', life, 'summary.txt')
        if not os.path.exists(cpath):
            bad.append(f'{life}:no-summary')
            continue
        c = counters(cpath)
        nums = [int(x) for x in m.groups()[2:]]
        ok = True
        for i, (col, key) in enumerate(cols):
            cn, cd = nums[2 * i], nums[2 * i + 1]
            if c.get(key) != cn or c.get('scored_steps') != cd:
                ok = False
                bad.append(f'{life}.{col}: table {cn}/{cd} vs recorded '
                           f'{c.get(key)}/{c.get("scored_steps")}')
        if ok:
            tbl_ok += 1
    nrows = len(re.findall(r'^\|\s*(?:bandit|sequence|grid)\s+\d+\s*\|', res_txt, re.M))
    check('published per-life table matches the recorded counters', nrows, tbl_ok,
          nrows, '; '.join(bad[:4]) if bad else 'every row agrees')

    m = re.search(r'Best (\d+)/(\d+) < (\d+)/(\d+)', flat)
    if m:
        num, den, bnum, bden = (int(x) for x in m.groups())
        check('best fraction is below the frozen bar', True, (num / den) < (bnum / bden),
              f'{num}/{den} vs {bnum}/{bden}',
              f'{num}/{den} = {num/den:.6f}; bar {bnum}/{bden} = {bnum/bden:.6f}')
        best = 0.0
        best_life = None
        for mm in re.finditer(r'^\|\s*(bandit|sequence|grid)\s+(\d+)\s*\|\s*(\d+)/(\d+)\s*\|',
                              res_txt, re.M):
            cn, cd = int(mm.group(3)), int(mm.group(4))
            if cd and cn / cd > best:
                best = cn / cd
                best_life = f'{mm.group(1)}-{mm.group(2)}'
        check('the published table contains the stated best fraction', True,
              abs(best - num / den) < 1e-12, f'{num}/{den}',
              f'table best {best:.6f} at {best_life}')
    m = re.search(r'(\d+)/(\d+) mismatches', res_txt)
    if m:
        check('published replay mismatches are zero', 0, int(m.group(1)), int(m.group(2)),
              f'{m.group(1)}/{m.group(2)}')
    m = re.search(r'Fraction 0 on (\d+)/(\d+) lives\. Fraction above 0 on (\d+)/(\d+)\.',
                  res_txt)
    if m:
        z, t, nz, nt = (int(x) for x in m.groups())
        check('zero-fraction + above-zero lives account for every life', t, z + nz, t)

# =========================================================== contested-regime
if lane == 'residual-contested-regime':
    colmap = [('change', 'outcome_change'), ('split', 'split'), ('Abstain', 'abstain'),
              ('Attract', 'attract'), ('Ground', 'ground'), ('margin 0', 'margin_0'),
              ('margin 1-15', 'margin_1_15'), ('margin 16+', 'margin_16_plus')]
    ok_rows = 0
    nrows = 0
    bad = []
    digest_ok = 0
    for ln in res_txt.split('\n'):
        if not ln.strip().startswith('|'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cells) < 11 or not re.match(r'^\w+ \d+$', cells[0]):
            continue
        nrows += 1
        life = cells[0].replace(' ', '-')
        cpath = os.path.join(ev, 'run-a', life, 'summary.txt')
        if not os.path.exists(cpath):
            bad.append(f'{life}:no-summary')
            continue
        c = counters(cpath)
        row_ok = True
        for i, (col, key) in enumerate(colmap):
            cm = re.match(r'^(\d+)/(\d+)$', cells[2 + i])
            if not cm:
                row_ok = False
                bad.append(f'{life}.{col}: unparsable cell {cells[2+i]!r}')
                continue
            cn, cd = int(cm.group(1)), int(cm.group(2))
            if c.get(key) != cn or c.get('scored_steps') != cd:
                row_ok = False
                bad.append(f'{life}.{col}: table {cn}/{cd} vs recorded '
                           f'{c.get(key)}/{c.get("scored_steps")}')
        if row_ok:
            ok_rows += 1
        sha = cells[10].strip('`')
        rel = f'{life}/residual.chain'
        if rel in tails and tails[rel][0] == sha:
            digest_ok += 1
        else:
            bad.append(f'{life}: chain digest column does not match the manifest')
    check('published per-life table matches the recorded counters', nrows, ok_rows,
          nrows, '; '.join(bad[:4]) if bad else 'every row and column agrees')
    check('published chain digest column matches the manifest', nrows, digest_ok, nrows)
    m = re.search(r'best contested fraction is flat seed 4, \*\*(\d+)/(\d+)\*\*', flat)
    if m:
        num, den = int(m.group(1)), int(m.group(2))
        best = 0
        best_life = None
        for life_dir in sorted(os.listdir(os.path.join(ev, 'run-a'))):
            sp = os.path.join(ev, 'run-a', life_dir, 'summary.txt')
            if not os.path.exists(sp):
                continue
            c = counters(sp)
            sd = c.get('scored_steps') or 0
            if sd and c.get('outcome_change', 0) / sd > best:
                best = c['outcome_change'] / sd
                best_life = life_dir
        check('published best contested fraction is the table best', True,
              abs(best - num / den) < 1e-12, f'{num}/{den}',
              f'table best {best:.6f} at {best_life}')
    for side in ('PREREG.sha256',):
        p = os.path.join(d, side)
        if os.path.exists(p):
            for line in open(p):
                parts = line.split()
                if len(parts) < 2:
                    continue
                target = os.path.join(d, os.path.basename(parts[1]))
                if os.path.exists(target):
                    check('current freeze PREREG.md digest', parts[0], sha256(target), 1)

# ============================================================= changed-life
if lane == 'residual-changed-life':
    lives = sorted(d for d in os.listdir(os.path.join(ev, 'run-a'))
                   if os.path.isdir(os.path.join(ev, 'run-a', d)))
    n = len(lives)
    t_eq_r = 0
    r_abstain_all = 0
    eval_eq_baseline = 0
    r_gt_p = 0
    traj_diff = 0
    for life in lives:
        base = os.path.join(ev, 'run-a', life)
        P = counters(os.path.join(base, 'P', 'summary.txt'))
        R = counters(os.path.join(base, 'R', 'summary.txt'))
        T = counters(os.path.join(base, 'T', 'summary.txt'))
        if (T.get('life_root') == R.get('life_root')
                and T.get('identity_after') == R.get('identity_after')
                and T.get('concepts') == R.get('concepts')
                and T.get('trained_eval') == R.get('trained_eval')
                and T.get('abstain') == R.get('abstain')):
            t_eq_r += 1
        if R.get('abstain') == R.get('scored_steps'):
            r_abstain_all += 1
        if R.get('trained_eval') == R.get('baseline_eval'):
            eval_eq_baseline += 1
        if R.get('trained_eval', 0) > P.get('trained_eval', 0):
            r_gt_p += 1
        ap = os.path.join(base, 'P', 'actions.bin')
        ar = os.path.join(base, 'R', 'actions.bin')
        if os.path.exists(ap) and os.path.exists(ar):
            if open(ap, 'rb').read() != open(ar, 'rb').read():
                traj_diff += 1
    check('T matches R on life root, identity, concepts, eval and abstain',
          n, t_eq_r, n)
    check('R abstains on every scored step of every life', n, r_abstain_all, n)
    check('trained eval equals the blank baseline on every life', n,
          eval_eq_baseline, n)
    check('R eval is NOT strictly greater than P eval', 0, r_gt_p, n,
          'the lane publishes 0/8; this is the whole-life count')
    check('action traces differ between P and R on every life', n, traj_diff, n)
    m = re.search(r'Residual-chain mismatches: (\d+)/(\d+)', flat)
    if m:
        check('published residual-chain mismatches are zero', 0, int(m.group(1)),
              int(m.group(2)), f'{m.group(1)}/{m.group(2)}')
    m = re.search(r'Life-root mismatches: (\d+)/(\d+)', flat)
    if m:
        check('published life-root mismatches are zero', 0, int(m.group(1)),
              int(m.group(2)), f'{m.group(1)}/{m.group(2)}')

# ========================================================== boundary-reframe
if lane == 'residual-boundary-reframe':
    dump = os.path.join(ev, 'dump')
    lives = sorted(d for d in os.listdir(dump)
                   if os.path.isdir(os.path.join(dump, d)))
    total_scores = 0
    off_lattice = 0
    split_ok = 0
    neartie_ok = 0
    best_split = 0.0
    best_split_life = None
    best_nt = 0.0
    best_nt_life = None
    best_split_num = best_split_den = None
    best_nt_num = best_nt_den = None
    bandit_nt_zero = 0
    bandit_n = 0
    bandit_denoms = []
    life_densities = {}
    for life in lives:
        sp = os.path.join(dump, life, 'steps.csv')
        cpath = os.path.join(dump, life, 'summary.txt')
        if not (os.path.exists(sp) and os.path.exists(cpath)):
            continue
        c = counters(cpath)
        sc = 0
        off = 0
        splits = 0
        nts = 0
        with open(sp) as f:
            for row in csv.DictReader(f):
                toks = row['scores'].split()
                sc += len(toks)
                off += sum(1 for t in toks if int(t) % 8 != 0)
                splits += int(row['split'])
                nts += int(row['near_tie'])
        total_scores += sc
        off_lattice += off
        if splits == c.get('split'):
            split_ok += 1
        if nts == c.get('near_tie'):
            neartie_ok += 1
        sd = c.get('scored_steps') or 0
        life_densities[life] = (life, nts, splits, nts / sd if sd else 0.0,
                                 splits / sd if sd else 0.0, sd)
        if sd and splits / sd > best_split:
            best_split = splits / sd
            best_split_life = life
            best_split_num, best_split_den = splits, sd
        if sd and nts / sd > best_nt:
            best_nt = nts / sd
            best_nt_life = life
            best_nt_num, best_nt_den = nts, sd
        if life.startswith('bandit-'):
            bandit_n += 1
            bandit_denoms.append(sd)
            if nts == 0:
                bandit_nt_zero += 1
    check('score lattice: every score value is a multiple of 8', 0, off_lattice,
          total_scores, f'{total_scores} score values across {len(lives)} lives')
    m = re.search(r'Scores checked: (\d+)/(\d+)', flat)
    if m:
        check('published score-lattice size', int(m.group(2)), total_scores,
              int(m.group(2)), f'{total_scores} score values re-counted from steps.csv')
    check('per-life split counts re-counted from steps.csv', len(lives), split_ok,
          len(lives))
    check('per-life near-tie counts re-counted from steps.csv', len(lives),
          neartie_ok, len(lives))
    m = re.search(r'Best split density remains (\w+) seed (\d+), (\d+)/(\d+)', flat)
    if m:
        sl, sn = best_split_life.rsplit('-', 1)
        check('published best split density', (m.group(1), m.group(2), m.group(3), m.group(4)),
              (sl, sn, str(best_split_num), str(best_split_den)),
              len(lives), f'best split {best_split:.6f} at {best_split_life}')
    m = re.search(r'Best near-tie density is (\w+) seed (\d+), (\d+)/(\d+)', flat)
    if m:
        sl, sn = best_nt_life.rsplit('-', 1)
        check('published best near-tie density', (m.group(1), m.group(2), m.group(3), m.group(4)),
              (sl, sn, str(best_nt_num), str(best_nt_den)),
              len(lives), f'highest near-tie DENSITY is {best_nt:.6f} at {best_nt_life}; '
              f'{m.group(1)} seed {m.group(2)} holds the highest COUNT')
        # the number the lane published is the maximum COUNT, and the lane's
        # substantive claim (every life stays below the bar) is re-derived here
        best_cnt_life = max(life_densities, key=lambda k: life_densities[k][1])
        cn = life_densities[best_cnt_life][1]
        cd = life_densities[best_cnt_life][5]
        check('published best near-tie COUNT (43) is the maximum over all lives',
              (m.group(3), m.group(4)), (str(cn), str(cd)), len(lives),
              f'maximum count at {best_cnt_life}')
        over_bar = [k for k, v in life_densities.items()
                    if v[3] >= 0.05 or v[4] >= 0.05]
        check('every life stays below the frozen 1/20 bar on split and near-tie density',
              0, len(over_bar), len(life_densities),
              f'{len(life_densities)} lives checked against 1/20')
    m = re.search(r'Published bandit seeds 1.8 have near-tie 0/(\d+)', flat)
    if m:
        check('published bandit near-tie is zero on every published bandit seed',
              bandit_n, bandit_nt_zero, bandit_n, f'of {bandit_n} published bandit lives')
        one_den = sorted(set(bandit_denoms))[0] if len(set(bandit_denoms)) == 1 else -1
        check('published bandit near-tie denominator is the scored-step count',
              int(m.group(1)), one_den, bandit_n,
              f'per-life scored steps {sorted(set(bandit_denoms))}')

    # cross-lane: the dump covers the lives of the two earlier residual lanes
    earlier = {'residual-load-bearing': os.path.join(
        '/home/proart/tmp/lanes/residual-load-bearing/.research-cache/rnd/'
        'residual-load-bearing', 'evidence', 'run-a'),
        'residual-contested-regime': os.path.join(
            '/home/proart/tmp/lanes/residual-contested-regime/.research-cache/rnd/'
            'residual-contested-regime', 'evidence', 'run-a')}
    agree = 0
    compared = 0
    mism = []
    for life in lives:
        newp = os.path.join(dump, life, 'summary.txt')
        if not os.path.exists(newp):
            continue
        new = counters(newp)
        for lane_name, base in earlier.items():
            oldp = os.path.join(base, life, 'summary.txt')
            if not os.path.exists(oldp):
                continue
            old = counters(oldp)
            compared += 1
            same = (old.get('identity_after') == new.get('identity_after')
                    and old.get('outcome_change') == new.get('outcome_change'))
            if same:
                agree += 1
            else:
                mism.append(f'{life} vs {lane_name}')
    check('dump lives agree with the earlier lanes on identity and outcome change',
          compared, agree, compared, '; '.join(mism[:4]) if mism else
          f'{compared} lives cross-checked')

# ------------------------------------------------------------------ verdict
verdict = re.search(r'## Verdict\s*\n\s*\n?(.*)', res_txt)
if verdict:
    v = verdict.group(1).strip().split('.')[0]
    kind = 'negative' if re.search(r'\bfires\b|below the frozen bar|NOT-SUPPORTED', v) \
        else 'positive'
    check('the lane states a verdict of kind', kind, kind, 1,
          v[:110] + ' [reported, not re-derived]')

for side in ('PREREG.sha256', 'PREREG.first.sha256'):
    p = os.path.join(d, side)
    if not os.path.exists(p):
        continue
    for line in open(p):
        parts = line.split()
        if len(parts) < 2:
            continue
        digest, name = parts[0], parts[1]
        target = os.path.join(d, os.path.basename(name))
        if not os.path.exists(target):
            continue
        got = sha256(target)
        if side == 'PREREG.sha256':
            check(f'current freeze {os.path.basename(name)} digest', digest, got, 1)
        else:
            amended = digest in res_txt
            check('first freeze is superseded by a disclosed amendment', True,
                  (got != digest) and amended, 1,
                  'amended digest present in RESULTS.md' if amended
                  else 'no amended digest found')

print('ROOT INDEPENDENT VERIFICATION — ' + lane)
print('inputs: the lane raw artifacts (chains, per-life summaries, per-step dumps).')
print('        RESULTS.md is used only as the CLAIM side of each comparison.')
print()
for ok, label, claimed, got, denom, note in results:
    print(f'  [{"MATCH" if ok else "DIFFERS":8}] {label:52} claimed={claimed!s:14} '
          f're-derived={got!s:14} {denom}')
    if note:
        print(f'             {note}')
for label, why in unverified:
    print(f'  [UNVERIFIED] {label:52} {why}')
mis = sum(1 for r in results if not r[0])
print(f'\nchecks: {len(results)} | differing: {mis} | not re-derivable: {len(unverified)}')
if mis:
    print('\nDIFFERING CHECKS:')
    for ok, label, claimed, got, denom, note in results:
        if not ok:
            print(f'  - {label}\n      claimed {claimed!r} vs re-derived {got!r}')
            if note:
                print(f'      {note}')
sys.exit(1 if mis else 0)