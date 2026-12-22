#!/usr/bin/env python3
"""E2 in HiGHS: the index model of an affine class of AG(3,9) with parameter x, over the orbits of a group.

Variables: k per point orbit (integer), y per line orbit (0/1), j per plane orbit (integer), and one profile
selector per parallel class.  Rows (Lemma 2.1 of the note, and the plane structure):
  sum_{P in l} k_P = 9 y_l                for every line-orbit representative
  sum_{P in s} k_P = 9 j_s                for every plane
  sum_{l in s, direction d} y_l = j_s     for every plane and direction of it
  sum over a parallel class of j = x      (through the profile selectors)
  the nine j's of a parallel class are one of the 12 admissible profiles of x
  sum_{P} k_P = 9 x
The moment row 10 sum k^2 = 9x(91-x) is a consequence of the line rows and sum k = 9x (Lemma 2.3) and is not
imposed; any feasible solution is re-checked from the definition before it is reported.

usage: python3 orbit_mip.py SYM X SECONDS [threads]
"""
import sys
import time
import json
import numpy as np
import highspy
import acl_cnf as A
import sym
import sym12

name, x, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
threads = int(sys.argv[4]) if len(sys.argv) > 4 else 4
perm = sym12.point_map(name) if name in sym12.EXPECTED else list(range(729))
lperm, sperm = sym.induced(perm)
pw = [(list(range(729)), list(range(7371)), list(range(819)))]
while True:
    a, b, c = pw[-1]
    n = ([perm[i] for i in a], [lperm[i] for i in b], [sperm[i] for i in c])
    if n[0] == list(range(729)):
        break
    pw.append(n)
prep = [min(P[0][i] for P in pw) for i in range(729)]
lrep = [min(P[1][i] for P in pw) for i in range(7371)]
srep = [min(P[2][i] for P in pw) for i in range(819)]

profs = A.profiles(x)
jlo = min(min(t) for t in profs); jhi = max(max(t) for t in profs)
klo, khi = -(x // 10), (91 - x) // 10

pids = sorted(set(prep)); lids = sorted(set(lrep)); sids = sorted(set(srep))
K = {r: i for i, r in enumerate(pids)}
Y = {r: len(K) + i for i, r in enumerate(lids)}
J = {r: len(K) + len(Y) + i for i, r in enumerate(sids)}
S0 = len(K) + len(Y) + len(J)
sel = {}                                # (parallel class, profile index) -> variable
idx = S0
for ni in range(91):
    for pi in range(len(profs)):
        sel[(ni, pi)] = idx
        idx += 1
nvar = idx
lb = np.zeros(nvar); ub = np.zeros(nvar)
for r, i in K.items():
    lb[i], ub[i] = klo, khi
for r, i in Y.items():
    lb[i], ub[i] = 0, 1
for r, i in J.items():
    lb[i], ub[i] = jlo, jhi
for i in range(S0, nvar):
    lb[i], ub[i] = 0, 1

rows = []      # (lo, hi, [(idx, coef), ...])


def add(lo, hi, terms):
    rows.append((lo, hi, terms))


k = lambda p: K[prep[p]]
y = lambda l: Y[lrep[l]]
j = lambda s: J[srep[s]]

for l in lids:
    add(0, 0, [(k(p), 1) for p in A.LINES[l][1]] + [(y(l), -9)])
for s in sids:
    add(0, 0, [(k(p), 1) for p in A.PLANE_PTS[s]] + [(j(s), -9)])
    for di in A.DIRS_IN[s // 9]:
        add(0, 0, [(y(l), 1) for l in {A.LINE_OF[p][di] for p in A.PLANE_PTS[s]}] + [(j(s), -1)])
for ni in range(91):
    planes = [ni * 9 + h for h in range(9)]
    add(1, 1, [(sel[(ni, pi)], 1) for pi in range(len(profs))])
    for h in range(9):
        add(0, 0, [(j(planes[h]), 1)] + [(sel[(ni, pi)], -profs[pi][h]) for pi in range(len(profs))])
add(9 * x, 9 * x, [(k(p), 1) for p in range(729)])

h = highspy.Highs()
h.setOptionValue('output_flag', False)
h.setOptionValue('time_limit', secs)
h.setOptionValue('threads', threads)
h.setOptionValue('mip_rel_gap', 0.0)
h.addVars(nvar, lb, ub)
h.changeColsIntegrality(nvar, np.array(list(range(nvar)), dtype=np.int32),
                        np.array([highspy.HighsVarType.kInteger] * S0 + [highspy.HighsVarType.kInteger] * (nvar - S0)))
starts = np.zeros(len(rows) + 1, dtype=np.int32)
indices = []
values = []
lower = np.zeros(len(rows)); upper = np.zeros(len(rows))
for i, (lo, hi, terms) in enumerate(rows):
    lower[i], upper[i] = lo, hi
    for (v, c) in terms:
        indices.append(v); values.append(c)
    starts[i + 1] = len(indices)
h.addRows(len(rows), lower, upper, len(indices), np.array(starts, dtype=np.int32),
          np.array(indices, dtype=np.int32), np.array(values, dtype=np.float64))
t0 = time.time()
h.run()
st = h.getModelStatus()
out = h.modelStatusToString(st)
kv = None
if st in (highspy.HighsModelStatus.kOptimal, highspy.HighsModelStatus.kFeasible):
    sol = h.getSolution().col_value
    kv = [int(round(sol[K[prep[p]]])) for p in range(729)]
    L = [l for l in range(7371) if sum(kv[p] for p in A.LINES[l][1]) == 9]
    ok = all(sum(kv[p] for p in A.LINES[l][1]) in (0, 9) for l in range(7371)) and \
        sum(kv) == 9 * x and len(L) == 91 * x and \
        10 * sum(v * v for v in kv) == 9 * x * (91 - x)
    out += f': class found, re-checked from the definition: {ok}; index values {sorted(set(kv))}'
    json.dump({'sym': name, 'x': x, 'k': kv}, open(f'found_mip_{name}_x{x}.json', 'w'))
print(f'{name} x={x}: {len(K)} point orbits, {len(Y)} line orbits, {len(J)} plane orbits, {nvar} variables, '
      f'{len(rows)} rows: {out} ({time.time() - t0:.0f}s)', flush=True)
