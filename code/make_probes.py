#!/usr/bin/env python3
"""Probe cubes for the general problem (x = 36, no restriction on indices or types), as unit files for acl_cnf.py.
  probe_ag39dom.json : the AG39 cube cube_c0.json, but in the general model (only its units)
  probe_B<i>.json    : the vertical class lines form the i-th sampled B-set (../b_sets.txt), with the implied
                       types of the vertical planes  (the cubes of a B_d normal form)
  probe_t1_<s>.json  : the horizontal plane z = 0 has type 1 with a random type-1 section (seed s); indices on it
  probe_k5_<s>.json  : the origin has index 5; the 5 directions missing from its star are random (seed s, not all
                       collinear); types of the 91 planes through it
  probe_prof.json    : the horizontal parallel class has profile 333333666 with the 6-planes at heights 0, 1, 2"""
import json, random, sys
import acl_cnf as A
lines_inf = [[d for d in range(91) if A.dot(A.DIRS[ni], A.DIRS[d]) == 0] for ni in range(91)]
dv = A.DIRS.index((0, 0, 1)); nz = A.DIRS.index((0, 0, 1))      # direction (0,0,1); normal of horizontal planes
def save(fn, u, meta):
    u['meta'] = meta; json.dump(u, open(fn, 'w')); print(fn, {k: len(v) for k, v in u.items() if k != 'meta'}, meta.get('note', ''))

# AG39 cube, general model
c = json.load(open('cube_c0.json')); save('probe_ag39dom.json', {k: c[k] for k in ('y', 'k', 'j')}, dict(note='AG39 cube c0 in the general model'))

# B-set cubes
rows = open('/home/user/acl/b_sets.txt').read().split('\n')
for i in (0, 1, 2, 3):
    B = {(p // 9, p % 9) for p in map(int, rows[i].split())}
    u = {'y': {}, 'k': {}, 'j': {}}
    for a in range(9):
        for b in range(9): u['y'][str(A.LINE_OF[A.PID[(a, b, 0)]][dv])] = 1 if (a, b) in B else 0
    for ni in A.VERTICAL:
        for h in range(9):
            u['j'][str(ni*9 + h)] = sum(1 for (a, b) in B if A.dot(A.DIRS[ni], (a, b, 0)) == h)
    assert all(1 <= v <= 7 for v in u['j'].values())
    save(f'probe_B{i}.json', u, dict(note=f'B-set {i} as vertical quotient', B=sorted(B)))

# type-1 plane z = 0
horiz_dirs = [d for d in range(91) if A.DIRS[d][2] == 0]
for seed in (1, 2):
    rng = random.Random(seed)
    while True:
        chosen = {}
        for d in horiz_dirs:
            ls = sorted({A.LINE_OF[A.PID[(a, b, 0)]][d] for a in range(9) for b in range(9)})
            chosen[d] = rng.choice(ls)
        deg = {p: 0 for p in range(729) if A.PTS[p][2] == 0}
        for l in chosen.values():
            for p in A.LINES[l][1]: deg[p] += 1
        if max(deg.values()) <= 6: break
    u = {'y': {}, 'k': {}, 'j': {str(nz*9 + 0): 1}}
    for d in horiz_dirs:
        for l in {A.LINE_OF[A.PID[(a, b, 0)]][d] for a in range(9) for b in range(9)}:
            u['y'][str(l)] = 1 if chosen[d] == l else 0
    for p, v in deg.items(): u['k'][str(p)] = v - 1
    save(f'probe_t1_{seed}.json', u, dict(note=f'type-1 plane z=0, seed {seed}', maxdeg=max(deg.values())))

# index-5 point at the origin
P = A.PID[(0, 0, 0)]
for seed in (1, 2):
    rng = random.Random(seed)
    while True:
        E = set(rng.sample(range(91), 5))
        if all(sum(1 for d in lines_inf[ni] if d in E) <= 4 for ni in range(91)): break
    u = {'y': {str(A.LINE_OF[P][d]): (0 if d in E else 1) for d in range(91)}, 'k': {str(P): 5}, 'j': {}}
    for ni in range(91):
        u['j'][str(A.PLANE_OF[P][ni])] = 5 - sum(1 for d in lines_inf[ni] if d in E)
    coll = max(sum(1 for d in lines_inf[ni] if d in E) for ni in range(91))
    save(f'probe_k5_{seed}.json', u, dict(note=f'index-5 point at the origin, seed {seed}', E=sorted(E), max_collinear=coll))

# profile 333333666 on the horizontal class, 6-planes at heights 0,1,2
u = {'y': {}, 'k': {}, 'j': {str(nz*9 + h): (6 if h in (0, 1, 2) else 3) for h in range(9)}}
save('probe_prof.json', u, dict(note='horizontal profile 333333666, heights {0,1,2}'))
