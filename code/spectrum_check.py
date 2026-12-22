#!/usr/bin/env python3
"""Finite checks behind Sections 3 and 4 of the paper.  CP-SAT 9.15 (ortools) for the tiny moment models.

Index form (Section 2): a class of parameter x is an integer function k on the 729 points with
   (S1) sum_{P in l} k_P in {0,9} for every line,   (S2) sum_P k_P = 9x ;
hence (M1) k_P in [klo,khi] = [-(x//10), (91-x)//10] with u_P = x + 10 k_P (Lemma 2.3);
      (M2) sum_P k_P^2 = 9x(91-x)/10 (Lemma 2.4);
      (M3) every plane s has sum_{P in s}k_P = 9 j_s, j_s in [0,9], sum_{P in s}k_P^2 = 9 j_s(10-j_s)
           (Lemmas 2.5 and 2.7), and the nine j's of a parallel class satisfy
           sum j = x, sum j^2 = x(x+9)/10 (Lemma 2.8).

(A1) k multiset: non-negative integer counts of the values in [klo, khi] over 729 points with the two moments
     of (S2),(M2).  CP-SAT is exact on these integer models, but a CP-SAT status UNKNOWN is NOT an exclusion:
     `k_status` records the status ('yes', 'no', 'unknown', or 'early' for an arithmetic rejection) for every
     parameter 0..91, `k_witness` holds a multiplicity witness for each feasible parameter, and while any
     status is UNKNOWN the theorem fields are left null and the script exits non-zero.
     For x = 36 this moment filter is a separate observation in the paper; Theorem 3.1 is proved from
     Lemma 2.8.
(A2) plane types J(x): local moment filter — j in [0,9] such that 81 integers in [klo,khi] have sum 9j and
     sum of squares 9j(10-j).
(A3) class level: nine j's from J(x) with sum x and sum of squares x(x+9)/10.
(A4) projective filter: the cited list of [AG39B, section 9] (y or 82-y in {26,30,32,36,37,40,41}), applied
     to x and to the affine complement's parameter 81-x, leaves the eight values of Theorem 3.1.
(B)  profiles of x = 36 (sum 36, sum of squares 162) and their entry range.
"""
import json
import sys
from itertools import combinations_with_replacement
from ortools.sat.python import cp_model


def kbox(x):
    # u_P = x + 10 k_P in [0,91]  =>  -x/10 <= k_P <= (91-x)/10
    lo = -(x // 10)
    hi = (91 - x) // 10
    return lo, hi


def counts_feasible(n, vals, S, Q):
    """status of non-negative integer counts of the values in vals with total n, sum S, sum of squares Q.
    Returns ('yes', witness), ('no', None) when CP-SAT proves the model infeasible, or ('unknown', None)
    when it times out — an UNKNOWN is never treated as an exclusion."""
    m = cp_model.CpModel()
    c = [m.NewIntVar(0, n, f'c{i}') for i in range(len(vals))]
    m.Add(sum(c) == n)
    m.Add(sum(vals[i] * c[i] for i in range(len(vals))) == S)
    m.Add(sum(vals[i] * vals[i] * c[i] for i in range(len(vals))) == Q)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 20
    s.parameters.num_workers = 4
    st = s.Solve(m)
    if st == cp_model.INFEASIBLE:
        return 'no', None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'yes', {vals[i]: s.Value(c[i]) for i in range(len(vals)) if s.Value(c[i])}
    return 'unknown', None


def plane_types(x):
    """local moment filter: j in [0,9] for which 81 values in the box have sum 9j and sum of squares
    9j(10-j).  Returns (J, unknowns)."""
    lo, hi = kbox(x)
    vals = list(range(lo, hi + 1))
    J, unk = [], []
    for j in range(0, 10):
        st, _ = counts_feasible(81, vals, 9 * j, 9 * j * (10 - j))
        if st == 'yes':
            J.append(j)
        elif st == 'unknown':
            unk.append(j)
    return J, unk


def profiles(x):
    """the distinct multisets of nine non-negative integers with sum x and sum of squares x(x+9)/10"""
    Q = x * (x + 9) // 10
    out = set()

    def rec(remaining, parts, maxpart, acc):
        if parts == 1:
            if remaining <= maxpart:
                t = tuple(sorted(acc + [remaining], reverse=True))
                if sum(v * v for v in t) == Q:
                    out.add(t)
            return
        for v in range(min(remaining, maxpart), -1, -1):
            rec(remaining - v, parts - 1, v, acc + [v])
    rec(x, 9, x, [])
    return sorted(out)


if __name__ == '__main__':
    res = {'k_multi': [], 'k_status': {}, 'k_witness': {}, 'spectrum': [], 'J': {}, 'J_status': {},
           'box': {}, 'profiles36': [], 'unknown': [], 'projective_filter': None, 'spectrum_theorem': None}
    for x in range(0, 92):
        lo, hi = kbox(x)
        res['box'][x] = [lo, hi]
        if 91 * x > 7371 or (9 * x * (91 - x)) % 10:
            res.setdefault('rejected_early', []).append(x)
            res['k_status'][str(x)] = 'early'
            continue
        st, wit = counts_feasible(729, list(range(lo, hi + 1)), 9 * x, 9 * x * (91 - x) // 10)
        res['k_status'][str(x)] = st
        if st == 'yes':
            res['k_multi'].append(x)
            res['k_witness'][str(x)] = {str(kv): c for kv, c in wit.items()}
        elif st == 'unknown':
            res['unknown'].append(['k_multi', x])
    for x in res['k_multi']:
        J, unk = plane_types(x)
        res['J'][x] = J
        res['J_status'][str(x)] = {'yes': J, 'unknown': unk}
        for j in unk:
            res['unknown'].append(['J', x, j])
        if not J:
            continue
        Q = x * (x + 9) // 10
        hits = [t for t in combinations_with_replacement(J, 9) if sum(t) == x and sum(v * v for v in t) == Q]
        if hits:
            res['spectrum'].append(x)
    for xx in (36, 40, 41, 45, 46):
        res.setdefault('profile_counts', {})[xx] = len(profiles(xx))
    P = profiles(36)
    res['profiles36'] = [list(t) for t in P]
    # A4: the cited projective list of [AG39B, section 9]: y or 82-y in the list; both x and 81-x must be
    # parameters of projective classes that are not among the trivial ones; the trivial parameters
    # 0, 1, 80, 81 are realised by trivial classes.
    TRIV = {0, 1, 80, 81}
    PLIST = {26, 30, 32, 36, 37, 40, 41}

    def proj_ok(y):
        return y in TRIV or y in PLIST or (82 - y) in PLIST

    res['provisional'] = bool(res['unknown'])
    if res['unknown']:
        print('UNRESOLVED cases: ' + repr(res['unknown']) + ' — theorem fields left null')
    else:
        res['projective_filter'] = sorted(y for y in res['spectrum'] if proj_ok(y) and proj_ok(81 - y))
        res['spectrum_theorem'] = sorted(set(TRIV) | (set(res['projective_filter']) - TRIV))
    print('k-multiset feasible x :', res['k_multi'])
    print('k status counts       :', {s: list(res['k_status'].values()).count(s) for s in set(res['k_status'].values())})
    print('after plane types     :', res['spectrum'])
    print('projective filter     :', res['projective_filter'])
    print('Theorem 3.1 spectrum :', res['spectrum_theorem'])
    print('UNKNOWN statuses      :', res['unknown'])
    print('J(x) for those        :', {x: res['J'][x] for x in res['k_multi']})
    print('profile counts', res.get('profile_counts'))
    print(f'profiles of 36: {len(P)}; entries [{min(min(t) for t in P)}, {max(max(t) for t in P)}]')
    for t in P:
        print('   ', t)
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'spectrum_check.json', 'w'), indent=1)
    if res['unknown']:
        raise SystemExit('UNRESOLVED cases: ' + repr(res['unknown']))
