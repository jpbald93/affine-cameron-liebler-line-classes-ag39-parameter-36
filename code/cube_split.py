#!/usr/bin/env python3
"""Split one orbit's index into its nine values and solve the nine cubes.

If a class invariant under g exists, the index of the orbit of the point p0 is one of the nine values in
[-x/10, (91-x)/10]; the nine instances with that value fixed exhaust the possibilities, so unsatisfiability
of all nine implies unsatisfiability of the instance without the split.  Each instance is the general-mode
CNF under the group, with one unit.

usage: python3 cube_split.py SYM X P0 [jobs]
"""
import json
import os
import subprocess
import sys
import time
import hashlib
import acl_cnf as A
import sym
import sym12

name, x, p0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
jobs = int(sys.argv[4]) if len(sys.argv) > 4 else 9
WORK = os.environ.get('WORK') or os.path.expanduser('~/acl36/work')
KISSAT = os.environ.get('SAT_SOLVER') or os.path.expanduser('~/ag39/tools/kissat/build/kissat')
os.environ['LSUM'] = '1'
perm = sym12.point_map(name)
lp, sp = sym.induced(perm)
lo, hi = -(x // 10), (91 - x) // 10
os.makedirs(f'{WORK}/cnf', exist_ok=True)
os.makedirs(f'{WORK}/proofs', exist_ok=True)
os.makedirs(f'{WORK}/logs', exist_ok=True)
procs = []
out = []
for v in range(lo, hi + 1):
    tag = f'{name}_k{v}'
    fn = f'{WORK}/cnf/split_{tag}.cnf'
    cnf, meta = A.build(x=x, flags='vertical', c3=True, restrict=None, units={'k': {str(p0): v}, 'y': {}, 'j': {}},
                        extra=None, group=(perm, lp, sp))
    A.write(cnf, fn, f'acl36 split {tag} x={x} sym={name} k{p0}={v}')
    drat = f'{WORK}/proofs/split_{tag}.drat'
    log = open(f'{WORK}/logs/split_{tag}.log', 'w')
    p = subprocess.Popen([KISSAT, '-q', '--unsat', fn, drat], stdout=log, stderr=subprocess.STDOUT)
    procs.append((tag, p, log, fn, drat, time.time()))
    print(f'started {tag}', flush=True)
    while len([q for q in procs if q[1].poll() is None]) >= jobs:
        time.sleep(2)
res = []
for tag, p, log, fn, drat, t0 in procs:
    p.wait()
    log.close()
    lines = open(f'{WORK}/logs/split_{tag}.log').read().splitlines()
    st = next((l.strip() for l in lines if l.strip().startswith('s ')), '')
    rec = dict(kind='split', cls=name, x=x, p0=p0, cube=tag, result=st, secs=round(time.time() - t0, 1),
               cnf_sha256=hashlib.sha256(open(fn, 'rb').read()).hexdigest(),
               proof_bytes=os.path.getsize(drat) if os.path.exists(drat) else 0)
    print(json.dumps(rec), flush=True)
    with open(f'{WORK}/results.jsonl', 'a') as f:
        f.write(json.dumps(rec, sort_keys=True) + '\n')
    res.append(rec)
print('all cubes unsat:', all(r['result'] == 's UNSATISFIABLE' for r in res))
