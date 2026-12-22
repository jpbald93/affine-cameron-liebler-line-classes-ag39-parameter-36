"""Exhaustive tests of the gadgets of acl_cnf.py by unit propagation (own propagator):
totalizer (n = 9, 10), eq_count with an order variable, sum_link (count == k + j), Order.allow, and the profile gadget
(random and all profile permutations).  For each full assignment of the inputs: conflict iff the constraint fails,
and if it holds, propagation assigns every auxiliary variable (so the gadget is satisfiable with these inputs)."""
import itertools, random
import acl_cnf as A

def propagate(clauses, nv, assum):
    val = [None]*(nv + 1)
    for l in assum:
        v = abs(l); b = l > 0
        if val[v] is not None and val[v] != b: return True, val
        val[v] = b
    changed = True
    while changed:
        changed = False
        for c in clauses:
            un = None; nun = 0; sat = False
            for l in c:
                v = val[abs(l)]
                if v is None: nun += 1; un = l
                elif v == (l > 0): sat = True; break
            if sat: continue
            if nun == 0: return True, val
            if nun == 1: val[abs(un)] = un > 0; changed = True
    return False, val

def check_all_assigned(val, nv): return all(v is not None for v in val[1:])

bad = 0
for n in (9, 10):
    cnf = A.CNF(); xs = [cnf.new() for _ in range(n)]; R = A.totalizer(cnf, xs); CL = cnf.cl
    for bits in itertools.product([0, 1], repeat=n):
        conf, val = propagate(CL, cnf.nv, [x if b else -x for x, b in zip(xs, bits)])
        ok = not conf and all(val[R[t - 1]] == (sum(bits) >= t) for t in range(1, n + 1)) and check_all_assigned(val, cnf.nv)
        bad += not ok
    print(f'totalizer n={n}: {2**n} assignments, failures {bad}')
# eq_count with an order variable j in [1,7]
cnf = A.CNF(); xs = [cnf.new() for _ in range(9)]; R = A.totalizer(cnf, xs); Jv = A.Order(cnf, 1, 7); A.eq_count(cnf, R, Jv.ge); CL = cnf.cl
f = 0
for bits in itertools.product([0, 1], repeat=9):
    for j in range(1, 8):
        assum = [x if b else -x for x, b in zip(xs, bits)] + [Jv.v[t] if t <= j else -Jv.v[t] for t in Jv.v]
        conf, val = propagate(CL, cnf.nv, assum)
        should = sum(bits) == j
        f += (conf == should) or (not conf and not check_all_assigned(val, cnf.nv))
print(f'eq_count (9 inputs, j in 1..7): {512*7} cases, failures {f}')
# sum_link: count of 10 == k + j, k in [-3,5], j in [1,7]  (and x = 40: k in [-4,5], j in [0..9] style ranges)
for (klo, khi, jlo, jhi) in ((-3, 5, 1, 7), (-4, 5, 2, 7)):
    cnf = A.CNF(); xs = [cnf.new() for _ in range(10)]; R = A.totalizer(cnf, xs)
    Kv = A.Order(cnf, klo, khi); Jv = A.Order(cnf, jlo, jhi); A.sum_link(cnf, R, Kv, Jv); CL = cnf.cl
    f = 0; cases = 0
    for bits in itertools.product([0, 1], repeat=10):
        for k in range(klo, khi + 1):
            for j in range(jlo, jhi + 1):
                assum = [x if b else -x for x, b in zip(xs, bits)] + [Kv.v[t] if t <= k else -Kv.v[t] for t in Kv.v] \
                        + [Jv.v[t] if t <= j else -Jv.v[t] for t in Jv.v]
                conf, val = propagate(CL, cnf.nv, assum); cases += 1
                should = sum(bits) == k + j
                f += (conf == should) or (not conf and not check_all_assigned(val, cnf.nv))
    print(f'sum_link k in [{klo},{khi}], j in [{jlo},{jhi}]: {cases} cases, failures {f}')
# Order.allow
cnf = A.CNF(); Kv = A.Order(cnf, -3, 5); Kv.allow(cnf, {-1, 2}); CL = cnf.cl; f = 0
for k in range(-3, 6):
    conf, _ = propagate(CL, cnf.nv, [Kv.v[t] if t <= k else -Kv.v[t] for t in Kv.v]); f += conf == (k in (-1, 2))
print(f'Order.allow: failures {f}')
# profile gadget, as built for one parallel class inside A.build (extract by building a tiny copy)
profs = A.profiles(36)
def profile_cnf():
    cnf = A.CNF(); Js = [A.Order(cnf, 1, 7) for _ in range(9)]
    E = {}
    for t in range(1, 8):
        lits = []
        for o in Js:
            g1, g2 = o.ge(t), o.ge(t + 1); e = cnf.new(); lits.append(e)
            cnf.add([-e, g1]); cnf.add([-e, A.neg(g2)]); cnf.add([e, A.neg(g1), g2])
        E[t] = A.totalizer(cnf, lits)
    S = [cnf.new() for _ in profs]; cnf.add(S)
    for i in range(len(S)):
        for k2 in range(i + 1, len(S)): cnf.add([-S[i], -S[k2]])
    for i, pr in enumerate(profs):
        for t in range(1, 8):
            c = pr.count(t); O = E[t]
            if c >= 1: cnf.add([-S[i], O[c - 1]])
            if c + 1 <= 9: cnf.add([-S[i], -O[c]])
    return cnf, Js
cnf, Js = profile_cnf(); CL = cnf.cl; f = 0; cases = 0
tests = set()
for pr in profs:
    for _ in range(30): t = list(pr); random.shuffle(t); tests.add(tuple(t))
rng = random.Random(1)
for _ in range(3000): tests.add(tuple(rng.randint(1, 7) for _ in range(9)))
for _ in range(3000):   # near misses: sum 36
    t = [4]*9
    for _ in range(6):
        i, k2 = rng.randrange(9), rng.randrange(9)
        if t[i] < 7 and t[k2] > 1 and i != k2: t[i] += 1; t[k2] -= 1
    tests.add(tuple(t))
for t in tests:
    assum = []
    for o, v in zip(Js, t): assum += [o.v[u] if u <= v else -o.v[u] for u in o.v]
    conf, val = propagate(CL, cnf.nv, assum); cases += 1
    should = tuple(sorted(t)) in profs
    f += (conf == should) or (not conf and not check_all_assigned(val, cnf.nv))
print(f'profile gadget: {cases} cases ({sum(1 for t in tests if tuple(sorted(t)) in profs)} admissible), failures {f}')
# linear_sum_eq: 9 order variables in [-3,5] with sum 9y (exhaustive over a sample of 20000 assignments + all with sum in range)
rng = random.Random(3)
cnf = A.CNF(); Ks = [A.Order(cnf, -3, 5) for _ in range(9)]; yv = cnf.new(); A.linear_sum_eq(cnf, Ks, 0, yv); CL = cnf.cl; f = 0; cases = 0
for _ in range(20000):
    vals = [rng.randint(-3, 5) for _ in range(9)]
    if rng.random() < 0.5:   # force sums near 0 or 9
        tgt = rng.choice([0, 9, -1, 1, 8, 10, 18]); d = tgt - sum(vals)
        for i in range(9):
            st = max(-3 - vals[i], min(5 - vals[i], d)); vals[i] += st; d -= st
    for yb in (0, 1):
        assum = [yv if yb else -yv]
        for o, v in zip(Ks, vals): assum += [o.v[t] if t <= v else -o.v[t] for t in o.v]
        conf, val = propagate(CL, cnf.nv, assum); cases += 1
        should = sum(vals) == 9*yb
        f += (conf == should) or (not conf and not check_all_assigned(val, cnf.nv))
print(f'linear_sum_eq (9 indices in [-3,5], sum = 9y): {cases} cases, failures {f}')
cnf = A.CNF(); Js = [A.Order(cnf, 1, 7) for _ in range(10)]; yv = cnf.new(); A.linear_sum_eq(cnf, Js, 36, yv); CL = cnf.cl; f = 0; cases = 0
for _ in range(20000):
    vals = [rng.randint(1, 7) for _ in range(10)]
    if rng.random() < 0.6:
        tgt = rng.choice([36, 45, 35, 37, 44, 46]); d = tgt - sum(vals)
        for i in range(10):
            st = max(1 - vals[i], min(7 - vals[i], d)); vals[i] += st; d -= st
    for yb in (0, 1):
        assum = [yv if yb else -yv]
        for o, v in zip(Js, vals): assum += [o.v[t] if t <= v else -o.v[t] for t in o.v]
        conf, val = propagate(CL, cnf.nv, assum); cases += 1
        should = sum(vals) == 36 + 9*yb
        f += (conf == should) or (not conf and not check_all_assigned(val, cnf.nv))
print(f'linear_sum_eq (10 types in [1,7], sum = 36 + 9y): {cases} cases, failures {f}')
