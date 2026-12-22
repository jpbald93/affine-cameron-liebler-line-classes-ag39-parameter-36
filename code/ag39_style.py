#!/usr/bin/env python3
"""The two-weight problem (a set K of type (3,6) in AG(3,9)) in the plane-channel form of the AG39 paper, written here
from its Theorem 5 description with the totalizers of acl_cnf.py, so that a cube can be timed in both encodings.
  x_P (P in K), y_l = [|l n K| = 6], z_s = [|s n K| = 45]
  (L) every line: |l n K| in {3,6}, y_l <-> 6     (C) every plane and direction: 3 or 6 lines with y, 6 iff z
  (P) every parallel class: exactly three z     (D) every line: 2 or 5 planes with z through it, 5 iff y
Units from a cube file of make_cube.py: B (vertical y), x_P = 0, y on the lines through P, z on the planes through P and
on the vertical planes (z = [j = 6]).   usage: python3 ag39_style.py CUBE.json OUT.cnf"""
import sys, json
import acl_cnf as A
cube = json.load(open(sys.argv[1])) if sys.argv[1] != 'none' else {'y': {}, 'k': {}, 'j': {}}; out = sys.argv[2]
cnf = A.CNF()
import os
if os.environ.get('SYM'):
    import sym
    perm = sym.point_map(os.environ['SYM']); lperm, sperm = sym.induced(perm)
    pw = [(list(range(729)), list(range(7371)), list(range(819)))]
    while True:
        p0, l0, s0 = pw[-1]; nxt = ([perm[i] for i in p0], [lperm[i] for i in l0], [sperm[i] for i in s0])
        if nxt[0] == list(range(729)): break
        pw.append(nxt)
    prep = [min(P[0][i] for P in pw) for i in range(729)]; lrep = [min(P[1][i] for P in pw) for i in range(7371)]
    srep = [min(P[2][i] for P in pw) for i in range(819)]; crep = [min(P[2][ni*9] // 9 for P in pw) for ni in range(91)]
else:
    prep, lrep, srep, crep = list(range(729)), list(range(7371)), list(range(819)), list(range(91))
xv = {r: cnf.new() for r in sorted(set(prep))}; x = [xv[prep[p]] for p in range(729)]
yv = {r: cnf.new() for r in sorted(set(lrep))}; y = [yv[lrep[l]] for l in range(7371)]
zv = {r: cnf.new() for r in sorted(set(srep))}; z = [zv[srep[s]] for s in range(819)]
def two_values(lits, lo, hi, ind):
    """count(lits) in {lo, hi}, ind <-> count == hi  (hi = lo + 3)"""
    R = A.totalizer(cnf, lits)
    cnf.add([R[lo - 1]])
    if hi < len(R): cnf.add([-R[hi]])
    for t in range(lo + 1, hi): cnf.add([-R[t - 1], R[hi - 1]]); cnf.add([R[t - 1], -R[hi - 1]])
    cnf.add([-ind, R[hi - 1]]); cnf.add([ind, -R[hi - 1]])
for lid, (di, pts) in enumerate(A.LINES):
    if lrep[lid] == lid: two_values([x[p] for p in pts], 3, 6, y[lid])
for s in range(819):
    if srep[s] != s: continue
    ni = s // 9
    for di in A.DIRS_IN[ni]:
        ls = sorted({A.LINE_OF[p][di] for p in A.PLANE_PTS[s]})
        two_values([y[l] for l in ls], 3, 6, z[s])
for ni in range(91):
    if crep[ni] != ni: continue
    R = A.totalizer(cnf, [z[ni*9 + h] for h in range(9)]); cnf.add([R[2]]); cnf.add([-R[3]])
for lid, (di, pts) in enumerate(A.LINES):
    if lrep[lid] != lid: continue
    planes = [A.PLANE_OF[pts[0]][ni] for ni in range(91) if di in A.DIRS_IN[ni]]; assert len(planes) == 10
    two_values([z[s] for s in planes], 2, 5, y[lid])
for l, v in cube['y'].items(): cnf.add([y[int(l)] if v else -y[int(l)]])
for p, v in cube['k'].items():
    assert v in (-1, 2); cnf.add([x[int(p)] if v == 2 else -x[int(p)]])
for s, v in cube['j'].items():
    assert v in (3, 6); cnf.add([z[int(s)] if v == 6 else -z[int(s)]])
A.write(cnf, out, f'AG39-style two-weight encoding, cube {sys.argv[1]}')
print(f'{out}: {cnf.nv} variables, {cnf.n} clauses')
