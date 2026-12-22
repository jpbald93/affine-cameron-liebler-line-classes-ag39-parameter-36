#!/usr/bin/env python3
"""Affine collineations of AG(3,9) for symmetric sub-problems: an element g gives equalities between the variables of
P and g(P), of l and g(l), of s and g(s).  Elements:
  trans : v -> v + (1,0,0)                         (order 3)
  m7    : v -> w^104 v,  m13 : v -> w^56 v           (orders 7, 13; w a Singer element of GL(3,9), order 728)
  m4    : v -> w^182 v   (order 4),  m2 : v -> -v    (order 2, point reflection)"""
import random
import acl_cnf as A
M, Ad = A.MUL, A.ADD
def matvec(g, v): return tuple(Ad[Ad[M[g[r][0]][v[0]]][M[g[r][1]][v[1]]]][M[g[r][2]][v[2]]] for r in range(3))
def matmul(g, h): return [[Ad[Ad[M[g[r][0]][h[0][c]]][M[g[r][1]][h[1][c]]]][M[g[r][2]][h[2][c]]] for c in range(3)] for r in range(3)]
def singer():
    rng = random.Random(5)
    e = (1, 0, 0)
    while True:
        g = [[rng.randrange(9) for _ in range(3)] for _ in range(3)]
        v, n = e, 0
        while True:
            v = matvec(g, v); n += 1
            if v == e or not any(v) or n > 728: break
        if v == e and n == 728: return g
def power(g, k):
    r = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    for _ in range(k): r = matmul(r, g)
    return r
def point_map(name):
    if name == 'trans': f = lambda v: (Ad[v[0]][1], v[1], v[2])
    elif name == 'm2': f = lambda v: tuple(M[2][c] for c in v)
    else:
        k = {'m7': 104, 'm13': 56, 'm4': 182}[name]; g = power(singer(), k)
        f = lambda v: matvec(g, v)
    return [A.PID[f(p)] for p in A.PTS]
def induced(perm):
    """permutations of lines and planes induced by a point permutation of AG(3,9)"""
    lid = {tuple(pts): i for i, (d, pts) in enumerate(A.LINES)}
    lperm = [lid[tuple(sorted(perm[p] for p in pts))] for (d, pts) in A.LINES]
    sid = {tuple(sorted(P)): s for s, P in enumerate(A.PLANE_PTS)}
    sperm = [sid[tuple(sorted(perm[p] for p in P))] for P in A.PLANE_PTS]
    return lperm, sperm
def order(perm):
    n, cur = 1, perm[:]
    while cur != list(range(len(perm))): cur = [perm[c] for c in cur]; n += 1
    return n
def extra_general(name):
    perm = point_map(name); lperm, sperm = induced(perm)
    def add(cnf, y, J, K):
        for l in range(7371):
            if lperm[l] != l: cnf.add([-y[l], y[lperm[l]]]); cnf.add([y[l], -y[lperm[l]]])
        for p in range(729):
            q = perm[p]
            if q != p:
                for t, v in K[p].v.items(): w = K[q].v[t]; cnf.add([-v, w]); cnf.add([v, -w])
        for s in range(819):
            r = sperm[s]
            if r != s:
                for t, v in J[s].v.items(): w = J[r].v[t]; cnf.add([-v, w]); cnf.add([v, -w])
    return add, order(perm), sum(1 for p in range(729) if perm[p] == p)
