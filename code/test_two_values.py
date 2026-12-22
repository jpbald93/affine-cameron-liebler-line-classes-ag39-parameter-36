"""Exhaustive test of the two_values gadget of ag39_style.py (n = 9: {3,6}; n = 10: {2,5}) by unit propagation."""
import itertools
import acl_cnf as A
from test_gadgets import propagate, check_all_assigned
def gadget(n, lo, hi):
    cnf = A.CNF(); xs = [cnf.new() for _ in range(n)]; ind = cnf.new(); R = A.totalizer(cnf, xs)
    cnf.add([R[lo - 1]])
    if hi < len(R): cnf.add([-R[hi]])
    for t in range(lo + 1, hi): cnf.add([-R[t - 1], R[hi - 1]]); cnf.add([R[t - 1], -R[hi - 1]])
    cnf.add([-ind, R[hi - 1]]); cnf.add([ind, -R[hi - 1]])
    return cnf, xs, ind
for n, lo, hi in ((9, 3, 6), (10, 2, 5)):
    cnf, xs, ind = gadget(n, lo, hi); CL = cnf.cl; f = 0
    for bits in itertools.product([0, 1], repeat=n):
        conf, val = propagate(CL, cnf.nv, [v if b else -v for v, b in zip(xs, bits)])
        ok = sum(bits) in (lo, hi)
        f += (conf == ok) or (not conf and (val[ind] != (sum(bits) == hi) or not check_all_assigned(val, cnf.nv)))
    print(f'two_values n={n} {{{lo},{hi}}}: {2**n} assignments, failures {f}')
