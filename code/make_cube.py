#!/usr/bin/env python3
"""Build an AG39-type normal-form cube in the coordinates of acl_cnf.py.
  B   : a 36-set of type (3,6) of the quotient AG(2,9) by d_inf = (0,0,1) (from ../t36_sets.txt, a given line),
        so the vertical line over (a,b) is in L iff (a,b) in B;
  P   : (a0, b0, 0) with (a0, b0) in B and k_P = -1 (P not in K);
  S   : the directions of the class lines through P: 26 points of pi_inf = PG(2,9) meeting every line in 2 or 5 points,
        containing d_inf, with |S n m| = 5 exactly for the lines m through d_inf whose quotient line through (a0,b0)
        meets B in 6 points (found by a local search);
  types: planes through P from S (j = |S n m| + 1, i.e. 6 or 3), vertical planes from B (j = |B n quotient line|).
usage: python3 make_cube.py SETLINE SEED OUT.json [B-file]"""
import sys, json, random
import acl_cnf as A
setline, seed, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
bfile = sys.argv[4] if len(sys.argv) > 4 else '/home/user/acl/t36_sets.txt'
row = open(bfile).read().split('\n')[setline]
B = {(p // 9, p % 9) for p in map(int, row.split())}
assert len(B) == 36
a0, b0 = sorted(B)[0]
P = A.PID[(a0, b0, 0)]
dinf = A.DIRS.index((0, 0, 1))
lines_inf = [[d for d in range(91) if A.dot(A.DIRS[ni], A.DIRS[d]) == 0] for ni in range(91)]   # line m_n of pi_inf
def quot_count(ni, a, b):
    n = A.DIRS[ni]; h = A.dot(n, (a, b, 0))
    return sum(1 for (u, v) in B if A.dot(n, (u, v, 0)) == h)
want = {}
for ni in A.VERTICAL:
    c = quot_count(ni, a0, b0); assert c in (3, 6)
    want[ni] = 5 if c == 6 else 2
kind = 'two' if all(quot_count(ni, a, b) in (3, 6) for ni in A.VERTICAL for a in range(9) for b in range(9)) else 'B'
rng = random.Random(seed)
M, Ad = A.MUL, A.ADD
def matvec(g, v):
    return A.normv(tuple(Ad[Ad[M[g[r][0]][v[0]]][M[g[r][1]][v[1]]]][M[g[r][2]][v[2]]] for r in range(3)))
def det3(g):
    def m(a, b): return M[a][b]
    def sub(a, b): return Ad[a][M[2][b]]
    t1 = m(g[0][0], sub(m(g[1][1], g[2][2]), m(g[1][2], g[2][1])))
    t2 = m(g[0][1], sub(m(g[1][0], g[2][2]), m(g[1][2], g[2][0])))
    t3 = m(g[0][2], sub(m(g[1][0], g[2][1]), m(g[1][1], g[2][0])))
    return Ad[sub(t1, t2)][t3]
def rand_g():
    while True:
        g = [[rng.randrange(9) for _ in range(3)] for _ in range(3)]
        if det3(g): return g
DI = {d: i for i, d in enumerate(A.DIRS)}
# a Singer cycle: a projectivity acting as one 91-cycle on the points
while True:
    g = rand_g(); perm = [DI[matvec(g, d)] for d in A.DIRS]
    seen, cur = 0, 0
    while True:
        cur = perm[cur]; seen += 1
        if cur == 0: break
    if seen == 91: break
cyc = [0]
for _ in range(90): cyc.append(perm[cyc[-1]])
baer = [{cyc[(i + 7*t) % 91] for t in range(13)} for i in range(7)]       # orbits of the 7th power
import os
S0 = baer[0] | baer[int(os.environ.get("BAER2", "1"))]
assert all(sum(1 for d in lines_inf[ni] if d in S0) in (2, 5) for ni in range(91)), 'not a (2,5)-set'
best = None
for tries in range(1, 200001):
    g = rand_g(); S = {DI[matvec(g, A.DIRS[d])] for d in S0}
    if dinf not in S: continue
    if all(sum(1 for d in lines_inf[ni] if d in S) == want[ni] for ni in A.VERTICAL):
        best = S; restart = tries; break
assert best is not None, 'no S found'
assert all(sum(1 for d in lines_inf[ni] if d in best) in (2, 5) for ni in range(91))
S = best
units = {'y': {}, 'k': {str(P): -1}, 'j': {}}
dv = A.DIRS.index((0, 0, 1))
for a in range(9):
    for b in range(9):
        units['y'][str(A.LINE_OF[A.PID[(a, b, 0)]][dv])] = 1 if (a, b) in B else 0
for d in range(91):
    l = A.LINE_OF[P][d]
    if str(l) in units['y']: assert units['y'][str(l)] == (1 if d in S else 0)
    units['y'][str(l)] = 1 if d in S else 0
for ni in range(91):
    s = A.PLANE_OF[P][ni]
    units['j'][str(s)] = sum(1 for d in lines_inf[ni] if d in S) + 1          # n = k + j with k = -1
for ni in A.VERTICAL:
    for h in range(9):
        s = ni*9 + h
        a, b = next((a, b) for a in range(9) for b in range(9) if A.dot(A.DIRS[ni], (a, b, 0)) == h)
        j = quot_count(ni, a, b)
        if str(s) in units['j']: assert units['j'][str(s)] == j, (s, units['j'][str(s)], j)
        units['j'][str(s)] = j
units['meta'] = dict(B=sorted(B), p0=[a0, b0], S=sorted(S), restart=restart, source=f'{bfile}:{setline}', kind=kind)
json.dump(units, open(out, 'w'))
print(f'{out}: B from line {setline} ({kind}), p0 = {(a0, b0)}, |S| = {len(S)}, found after {restart + 1} restarts; '
      f'{len(units["y"])} line units, {len(units["j"])} plane units')
