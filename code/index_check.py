#!/usr/bin/env python3
"""C4: re-check the index form (Lemmas 2.3, 2.4, 2.5, 2.7, 2.8; flag bounds of Lemma 2.6) on a known class
of parameter 40 (cubes/x40_full.json.gz).

Solves the line-sum system for k by least squares (the 7371x729 incidence matrix has trivial kernel by
Lemma 2.2, and the least-squares solution is checked back exactly against the system).  Then verifies,
with exact integers, and fails (non-zero exit) unless every check holds:
  |L| = 91*40 and u_P = 40 + 10 k_P for all 729 points (Lemma 2.3);
  sum k = 360 and sum k^2 = 9*40*51/10 (Lemma 2.4);
  every plane: sum_{P in s} k = 9 j_s with j_s integer, and sum_{P in s} k^2 = 9 j_s (10-j_s) (Lemmas 2.5, 2.7);
  every parallel class: sum j = 40 and 10 sum j^2 = 40*49 (Lemma 2.8);
  every point and plane: 0 <= k_P + j_s <= 10 (the flag bounds of Lemma 2.6; the flag identity itself —
  the number of class lines of s through P equals k_P + j_s — is not re-counted here).
"""
import json
import gzip
import os
import sys
import numpy as np
import acl_cnf as A

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, '..', 'cubes', 'x40_full.json.gz')
d = json.load(gzip.open(src))
Inc = np.zeros((7371, 729))
for l, (di, pts) in enumerate(A.LINES):
    for p in pts:
        Inc[l, p] = 1
y = np.array([d['y'][str(l)] for l in range(7371)], float)
k, *_ = np.linalg.lstsq(Inc, 9 * y, rcond=None)
res = float(np.abs(Inc @ k - 9 * y).max())
k = np.round(k).astype(int)
out = dict(source=os.path.basename(src), lines=int(y.sum()), kmin=int(k.min()), kmax=int(k.max()),
           lstsq_residual=res, line_sums_exact=bool(np.all(np.abs(Inc @ k - 9 * y) == 0)),
           sum_k=int(k.sum()), sum_k2=int((k * k).sum()), expected_sum_k=9 * 40,
           expected_sum_k2=9 * 40 * 51 // 10, degrees_ok=bool(np.all((40 + 10 * k) >= 0) and np.all((40 + 10 * k) <= 91)))
# degrees
deg = Inc.T @ y
out['degrees_match'] = bool(np.all(deg == 40 + 10 * k))
# planes
js = []
ok_plane = True
for s, P in enumerate(A.PLANE_PTS):
    tot = int(k[P].sum()); tot2 = int((k[P] ** 2).sum())
    if tot % 9:
        ok_plane = False
        continue
    j = tot // 9
    js.append(j)
    if tot2 != 9 * j * (10 - j):
        ok_plane = False
out['plane_types_ok'] = ok_plane
out['plane_types'] = sorted(set(js))
# parallel classes
ok_prof = True
profs = set()
for ni in range(91):
    cls = js[ni * 9:(ni + 1) * 9]
    if sum(cls) != 40 or 10 * sum(v * v for v in cls) != 40 * 49:
        ok_prof = False
    profs.add(tuple(sorted(cls)))
out['profile_ok'] = ok_prof
out['profiles'] = [list(t) for t in sorted(profs)]
# flags
ok_flag = True
for s, P in enumerate(A.PLANE_PTS):
    j = js[s]
    for p in P:
        if not (0 <= k[p] + j <= 10):
            ok_flag = False
out['flag_bounds_ok'] = ok_flag
out['binary_y'] = bool(np.all((y == 0) | (y == 1)))
out['lines_ok'] = bool(int(y.sum()) == 91 * 40)
out['sum_k_ok'] = bool(out['sum_k'] == 9 * 40)
out['sum_k2_ok'] = bool(out['sum_k2'] == 9 * 40 * 51 // 10)
out['residual_ok'] = bool(res < 1e-6)
json.dump(out, open(os.path.join(here, 'index_check.json'), 'w'), indent=1)
print(json.dumps({kk: vv for kk, vv in out.items() if kk != 'profiles'}))
print('profiles', out['profiles'])
bad = [kk for kk in ('line_sums_exact', 'degrees_ok', 'degrees_match', 'plane_types_ok', 'profile_ok',
                     'flag_bounds_ok', 'binary_y', 'lines_ok', 'sum_k_ok', 'sum_k2_ok', 'residual_ok') if not out[kk]]
if bad:
    raise SystemExit('index_check FAILED: ' + ', '.join(bad))
