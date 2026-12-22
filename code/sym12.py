#!/usr/bin/env python3
"""The twelve prime-order classes of AΓL(3,9) as point permutations of AG(3,9), for the orbit quotient.

Table (paper on the q = 9 case, Appendix A, Lemma 11.1):

  neg      v -> -v                       order 2   365 / 3731 / 455
  homology diag(-1,-1,1)                 order 2   369 / 3731 / 419
  line2    diag(-1,1,1)                  order 2   405 / 3771 / 455
  baer     v -> v^3                      order 2   378 / 3744 / 429
  trans    v -> v + e1                   order 3   243 / 2511 / 333
  tv       v -> v + v3 e1                order 3   297 / 2565 / 333
  tvb2     v -> v + v3 e1 + e2           order 3   243 / 2511 / 279
  tvb3     v -> v + v3 e1 + e3           order 3   243 / 2457 / 279
  j3       v -> J3 v                     order 3   249 / 2463 / 279
  ord5     B (+) 1,  B in GL(2,9)        order 5   153 / 1475 / 171
  ord7     v -> w^104 v                  order 7   105 / 1053 / 117
  ord13    v -> w^56 v                   order 13   57 /  567 /  63

(orbits on points / lines / planes).  Run this file: it prints, for each class, the order, the number of
fixed points and the orbit counts, and exits non-zero if any of them disagrees with the table.

Note on the labels: the runbook's Table 1 prints 405 / 3771 / 455 on the row labelled "homology" and
369 / 3731 / 419 on the row labelled "line2"; with the maps of its own legend (diag(-1,-1,1) for homology,
diag(-1,1,1) for line2) the counts are the other way round, as here and in Appendix A of the q = 9 paper.
The counts and the maps are what matter; the labels of those two rows are exchanged in the runbook.
"""
import sys
import acl_cnf as A
import sym as S

M_, Ad_ = A.MUL, A.ADD


def _neg(c): return M_[2][c]


def _frob(c):
    """a + 3b -> a - 3b : the Frobenius a -> a^3 on GF(9) = F3[i]/(i^2+1)"""
    return c % 3 + 3 * ((2 * (c // 3)) % 3)


# ---------------------------------------------------------------- order-5 matrix B in GL(2,9)
def _det2(m):
    a, b, c, d = m
    return Ad_[M_[a][d]][M_[2][M_[b][c]]]


def _mul2(m, n):
    a, b, c, d = m
    e, f, g, h = n
    return (Ad_[M_[a][e]][M_[b][g]], Ad_[M_[a][f]][M_[b][h]],
            Ad_[M_[c][e]][M_[d][g]], Ad_[M_[c][f]][M_[d][h]])


def _pow2(m, k):
    r = (1, 0, 0, 1)
    for _ in range(k):
        r = _mul2(r, m)
    return r


def find_B(order=5):
    """first 2x2 matrix over GF(9) (scan order) of the given order, not scalar"""
    for a in range(9):
        for b in range(9):
            for c in range(9):
                for d in range(9):
                    m = (a, b, c, d)
                    if _det2(m) == 0:
                        continue
                    if _pow2(m, order) == (1, 0, 0, 1) and all(_pow2(m, k) != (1, 0, 0, 1) for k in range(1, order)):
                        return m
    raise RuntimeError('no matrix of the required order')


B5 = find_B(5)


def _B5(v):
    x, y, z = v
    a, b, c, d = B5
    return (Ad_[M_[a][x]][M_[b][y]], Ad_[M_[c][x]][M_[d][y]], z)


def _singer_powers():
    g = S.singer()
    return S.power(g, 104), S.power(g, 56)          # orders 7 and 13


P7, P13 = _singer_powers()


def _m7(v): return S.matvec(P7, v)
def _m13(v): return S.matvec(P13, v)


def _j3(v):
    x, y, z = v
    return (Ad_[x][y], Ad_[y][z], z)


MAPS = {
    'neg':      lambda v: (_neg(v[0]), _neg(v[1]), _neg(v[2])),
    'homology': lambda v: (_neg(v[0]), _neg(v[1]), v[2]),
    'line2':    lambda v: (_neg(v[0]), v[1], v[2]),
    'baer':     lambda v: (_frob(v[0]), _frob(v[1]), _frob(v[2])),
    'trans':    lambda v: (Ad_[v[0]][1], v[1], v[2]),
    'tv':       lambda v: (Ad_[v[0]][v[2]], v[1], v[2]),
    'tvb2':     lambda v: (Ad_[v[0]][v[2]], Ad_[v[1]][1], v[2]),
    'tvb3':     lambda v: (Ad_[v[0]][v[2]], v[1], Ad_[v[2]][1]),
    'j3':       _j3,
    'ord5':     _B5,
    'ord7':     _m7,
    'ord13':    _m13,
}

EXPECTED = {          # points / lines / planes
    'neg':      (2,  365, 3731, 455),
    'homology': (2,  369, 3731, 419),
    'line2':    (2,  405, 3771, 455),
    'baer':     (2,  378, 3744, 429),
    'trans':    (3,  243, 2511, 333),
    'tv':       (3,  297, 2565, 333),
    'tvb2':     (3,  243, 2511, 279),
    'tvb3':     (3,  243, 2457, 279),
    'j3':       (3,  249, 2463, 279),
    'ord5':     (5,  153, 1475, 171),
    'ord7':     (7,  105, 1053, 117),
    'ord13':    (13,  57,  567,  63),
}

EXPECTED_FIXED = {   # fixed points on the 729 affine points
    'neg': 1, 'homology': 9, 'line2': 81, 'baer': 27, 'trans': 0, 'tv': 81,
    'tvb2': 0, 'tvb3': 0, 'j3': 9, 'ord5': 9, 'ord7': 1, 'ord13': 1,
}

_pm = {}


def point_map(name):
    if name not in _pm:
        f = MAPS[name]
        _pm[name] = [A.PID[f(p)] for p in A.PTS]
    return _pm[name]


def orbit_counts(name):
    perm = point_map(name)
    lperm, sperm = S.induced(perm)
    def norb(p):
        seen = set(); n = 0
        for i in range(len(p)):
            if i in seen:
                continue
            n += 1; j = i
            while j not in seen:
                seen.add(j); j = p[j]
        return n
    return norb(perm), norb(lperm), norb(sperm), sum(1 for i in range(729) if perm[i] == i)


def check(verbose=True):
    bad = []
    for name, (o, np_, nl, ns) in EXPECTED.items():
        perm = point_map(name)
        got_o = S.order(perm)
        a, b, c, fix = orbit_counts(name)
        ok = (got_o == o, a == np_, b == nl, c == ns, fix == EXPECTED_FIXED[name])
        if verbose:
            print(f'{name:9s} order {got_o:2d} (exp {o:2d})  fixed {fix:3d} (exp {EXPECTED_FIXED[name]:2d})  orbits {a:4d}/{b:5d}/{c:4d} '
                  f'(exp {np_}/{nl}/{ns})  {"ok" if all(ok) else "MISMATCH"}', flush=True)
        if not all(ok):
            bad.append(name)
    return bad


if __name__ == '__main__':
    bad = check()
    print('B5 =', B5, 'order', 5)
    if bad:
        print('MISMATCHED CLASSES:', bad)
        sys.exit(1)
    print('all twelve classes match the table')
