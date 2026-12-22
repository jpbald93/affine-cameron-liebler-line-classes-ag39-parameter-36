#!/usr/bin/env python3
"""Affine classes of AG(3,9) with parameter x that are invariant under a collineation g, as an integer model over the
orbits (the index form of the note, Lemma 2.2: an integer function k on the affine points whose sum on every affine
line is 0 or 9, with sum 9x).  CP-SAT.
  k_o in [klo, khi] for each point orbit, y_o in {0,1} for each line orbit:  sum_{P in l} k_P = 9 y_l  (line reps)
  redundant: plane types j (sum over a plane = 9j, each direction of the plane has j class lines), profiles of the
  parallel classes (sum j = x, sum j^2 = x(x+9)/10), sum k = 9x, sum k^2 = 9x(91-x)/10.
usage: python3 orbit_ip.py SYM X SECONDS [two]      ('two' restricts k to {-1, 2}: the AG39 case)"""
import sys, time, json
from ortools.sat.python import cp_model
import acl_cnf as A, sym, sym12
name, x, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); two = len(sys.argv) > 4 and sys.argv[4] == 'two'
if name == 'none':
    perm, lperm, sperm = list(range(729)), list(range(7371)), list(range(819))
else:
    perm = sym12.point_map(name) if name in sym12.EXPECTED else sym.point_map(name)
    lperm, sperm = sym.induced(perm)
import os
cube = json.load(open(os.environ['UNITS'])) if os.environ.get('UNITS') else None
pw = [(list(range(729)), list(range(7371)), list(range(819)))]
while True:
    a, b, c = pw[-1]; n = ([perm[i] for i in a], [lperm[i] for i in b], [sperm[i] for i in c])
    if n[0] == list(range(729)): break
    pw.append(n)
prep = [min(P[0][i] for P in pw) for i in range(729)]; lrep = [min(P[1][i] for P in pw) for i in range(7371)]
srep = [min(P[2][i] for P in pw) for i in range(819)]
klo, khi = -(x // 10), (91 - x) // 10
profs = A.profiles(x); jlo = min(min(t) for t in profs); jhi = max(max(t) for t in profs)
m = cp_model.CpModel()
K = {r: m.NewIntVar(klo, khi, f'k{r}') for r in sorted(set(prep))}
if two:
    for v in K.values(): m.AddAllowedAssignments([v], [(-1,), (2,)])
Y = {r: m.NewBoolVar(f'y{r}') for r in sorted(set(lrep))}
Jv = {r: m.NewIntVar(jlo, jhi, f'j{r}') for r in sorted(set(srep))}
k = lambda p: K[prep[p]]; y = lambda l: Y[lrep[l]]; j = lambda s: Jv[srep[s]]
for l in sorted(set(lrep)):
    m.Add(sum(k(p) for p in A.LINES[l][1]) == 9 * y(l))
for s in sorted(set(srep)):
    m.Add(sum(k(p) for p in A.PLANE_PTS[s]) == 9 * j(s))
    for di in A.DIRS_IN[s // 9]:
        m.Add(sum(y(l) for l in {A.LINE_OF[p][di] for p in A.PLANE_PTS[s]}) == j(s))
sq = {}
for s in sorted(set(srep)):
    sq[s] = m.NewIntVar(0, 81, f'q{s}'); m.AddMultiplicationEquality(sq[s], [Jv[s], Jv[s]])
for ni in range(91):
    planes = [ni*9 + h for h in range(9)]
    m.Add(sum(j(s) for s in planes) == x)
    m.Add(10 * sum(sq[srep[s]] for s in planes) == x * (x + 9))
cnt = {}
for p in range(729): cnt[prep[p]] = cnt.get(prep[p], 0) + 1
m.Add(sum(cnt[r] * K[r] for r in K) == 9 * x)
ksq = {r: m.NewIntVar(0, max(klo*klo, khi*khi), f's{r}') for r in K}
for r in K: m.AddMultiplicationEquality(ksq[r], [K[r], K[r]])
m.Add(10 * sum(cnt[r] * ksq[r] for r in K) == 9 * x * (91 - x))
if cube:
    for l, v in cube.get('y', {}).items(): m.Add(y(int(l)) == v)
    for p, v in cube.get('k', {}).items(): m.Add(k(int(p)) == v)
    for s_, v in cube.get('j', {}).items(): m.Add(j(int(s_)) == v)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = int(os.environ.get('WORKERS', '1'))
t0 = time.time(); st = sv.Solve(m)
out = sv.StatusName(st)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    kv = [sv.Value(k(p)) for p in range(729)]
    L = {l for l in range(7371) if sum(kv[p] for p in A.LINES[l][1]) == 9}
    ok = all(sum(kv[p] for p in A.LINES[l][1]) in (0, 9) for l in range(7371)) and sum(kv) == 9*x and len(L) == 91*x
    out += f': class found, re-checked from the definition: {ok}; index values {sorted(set(kv))}'
    json.dump({'sym': name, 'x': x, 'k': kv}, open(f'found_orbit_{name}_x{x}{"_two" if two else ""}.json', 'w'))
print(f'{name} x={x}{" two-weight" if two else ""}{" cube " + os.environ["UNITS"] if cube else ""}: {len(K)} point orbits, {len(Y)} line orbits, {len(Jv)} plane orbits: '
      f'{out} ({time.time() - t0:.0f}s, {sv.NumBranches()} branches, {sv.NumConflicts()} conflicts)', flush=True)
