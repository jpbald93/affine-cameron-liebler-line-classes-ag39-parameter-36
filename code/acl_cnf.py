#!/usr/bin/env python3
"""CNF for an affine Cameron-Liebler line class of AG(3,9) with parameter x (default 36).  Own code.

Variables
  y[l]       l in L                            (7371 affine lines)
  J[s][t]    [j_s >= t], order encoding        (plane type, s one of 819 affine planes)
  K[P][t]    [k_P >= t], order encoding        (point index, P one of 729 affine points)
Constraints (note, Section 2)
  C1  every plane s and each of its 10 directions: exactly j_s of the 9 lines of s in that direction are in L
  C2  flags (P in s): the number of lines of L through P inside s equals k_P + j_s
      FLAGS=all: every flag;  FLAGS=vertical: only planes containing the direction (0,0,1) -- this already implies
      all line sums sum_{P in l} k_P = 9 y_l, hence the class property, because every affine line lies in a vertical
      plane and C1 holds there
  C3  every parallel class: the multiset of the nine types is one of the admissible profiles for x
      (sum j = x and sum j^2 = x(x+9)/10); this fixes the parameter
Options (environment): X=36, FLAGS=all|vertical, C3=1, RESTRICT=two (j in {3,6}, k in {-1,2}: the AG39 case),
  UNITS=file.json  ({"y": {line_id: 0/1}, "k": {point: value}, "j": {plane: value}})
usage: python3 acl_cnf.py OUT.cnf      (writes OUT.cnf and OUT.cnf.map.json with the variable numbering)"""
import os, sys, json, itertools

# ---------------------------------------------------------------- GF(9) = F3[i]/(i^2+1), element a + 3b
def _mul(x, y):
    a, b, c, d = x % 3, x // 3, y % 3, y // 3
    return (a*c - b*d) % 3 + 3*((a*d + b*c) % 3)
def _add(x, y): return (x % 3 + y % 3) % 3 + 3*((x//3 + y//3) % 3)
MUL = [[_mul(a, b) for b in range(9)] for a in range(9)]
ADD = [[_add(a, b) for b in range(9)] for a in range(9)]
INV = [None] + [next(b for b in range(1, 9) if MUL[a][b] == 1) for a in range(1, 9)]

# ---------------------------------------------------------------- AG(3,9)
PTS = [(a, b, c) for a in range(9) for b in range(9) for c in range(9)]
PID = {p: i for i, p in enumerate(PTS)}
def normv(v):
    nz = next(c for c in v if c); s = INV[nz]; return tuple(MUL[s][c] for c in v)
DIRS = sorted({normv(v) for v in itertools.product(range(9), repeat=3) if any(v)})
assert len(DIRS) == 91
def dot(n, v):
    s = 0
    for a, b in zip(n, v): s = ADD[s][MUL[a][b]]
    return s
LINES = []; LINE_OF = [[None]*91 for _ in range(729)]
for di, d in enumerate(DIRS):
    for p in PTS:
        if LINE_OF[PID[p]][di] is not None: continue
        L = [PID[tuple(ADD[a][MUL[t][e]] for a, e in zip(p, d))] for t in range(9)]
        lid = len(LINES); LINES.append((di, sorted(L)))
        for q in L: LINE_OF[q][di] = lid
assert len(LINES) == 7371
PLANE_OF = [[ni*9 + dot(n, PTS[p]) for ni, n in enumerate(DIRS)] for p in range(729)]
PLANE_PTS = [[] for _ in range(819)]
for p in range(729):
    for ni in range(91): PLANE_PTS[PLANE_OF[p][ni]].append(p)
DIRS_IN = [[di for di, d in enumerate(DIRS) if dot(DIRS[ni], d) == 0] for ni in range(91)]   # 10 directions
assert all(len(v) == 10 for v in DIRS_IN)
VERTICAL = [ni for ni, n in enumerate(DIRS) if n[2] == 0]                                    # normals of vertical planes
assert len(VERTICAL) == 10

def profiles(x):
    return sorted(t for t in itertools.combinations_with_replacement(range(10), 9)
                  if sum(t) == x and 10*sum(v*v for v in t) == x*(x + 9))

# ---------------------------------------------------------------- CNF with constants
TRUE, FALSE = 'T', 'F'
class CNF:
    """clauses are streamed to a body file (memory stays small); finish() writes the DIMACS file"""
    def __init__(self, body=None):
        import tempfile
        self.nv = 0; self.n = 0
        self.body = body or tempfile.mktemp(suffix='.body', dir=os.environ.get('TMPDIR', '/tmp'))
        self.f = open(self.body, 'w'); self.buf = []
    def new(self): self.nv += 1; return self.nv
    def add(self, lits):
        out = []
        for l in lits:
            if l is TRUE: return
            if l is FALSE: continue
            out.append(l)
        if not out: raise ValueError('empty clause from constants')
        self.buf.append(' '.join(map(str, out)) + ' 0\n'); self.n += 1
        if len(self.buf) >= 100000: self.f.write(''.join(self.buf)); self.buf = []
    def finish(self, fn, comment=''):
        self.f.write(''.join(self.buf)); self.buf = []; self.f.close()
        with open(fn, 'w') as g: g.write(f'c {comment}\np cnf {self.nv} {self.n}\n')
        os.system(f'cat {self.body} >> {fn}'); os.remove(self.body)
    @property
    def cl(self):
        """clauses as lists (small instances only: tests)"""
        self.f.write(''.join(self.buf)); self.buf = []; self.f.flush()
        return [list(map(int, line.split()[:-1])) for line in open(self.body)]
def neg(l): return FALSE if l is TRUE else TRUE if l is FALSE else -l

def totalizer(cnf, xs):
    """outputs R[1..n] with R[t] <-> (at least t of xs), bidirectional"""
    if len(xs) == 1: return [xs[0]]
    h = len(xs) // 2
    A = totalizer(cnf, xs[:h]); B = totalizer(cnf, xs[h:])
    a, b = len(A), len(B); R = [cnf.new() for _ in range(a + b)]
    def At(i): return TRUE if i == 0 else (FALSE if i > a else A[i - 1])
    def Bt(j): return TRUE if j == 0 else (FALSE if j > b else B[j - 1])
    for i in range(a + 1):
        for j in range(b + 1):
            if i + j >= 1: cnf.add([neg(At(i)), neg(Bt(j)), R[i + j - 1]])
            if i + j + 1 <= a + b: cnf.add([At(i + 1), Bt(j + 1), -R[i + j]])
    return R

class Order:
    """integer variable v in [lo, hi] as literals [v >= t]"""
    def __init__(self, cnf, lo, hi):
        self.lo, self.hi = lo, hi; self.v = {t: cnf.new() for t in range(lo + 1, hi + 1)}
        for t in range(lo + 2, hi + 1): cnf.add([-self.v[t], self.v[t - 1]])
    def ge(self, t):
        if t <= self.lo: return TRUE
        if t > self.hi: return FALSE
        return self.v[t]
    def fix(self, cnf, val):
        for t in range(self.lo + 1, self.hi + 1): cnf.add([self.v[t] if t <= val else -self.v[t]])
    def allow(self, cnf, vals):
        """restrict to a set of values: forbid every value not in vals"""
        for w in range(self.lo, self.hi + 1):
            if w not in vals: cnf.add([neg(self.ge(w)), self.ge(w + 1)])

def eq_count(cnf, R, lit_ge):
    """count (outputs R, n inputs) == value given by lit_ge(t) = [value >= t] for t = 1..n+1"""
    n = len(R)
    for t in range(1, n + 1):
        g = lit_ge(t)
        cnf.add([neg(g), R[t - 1]]); cnf.add([g, -R[t - 1]])
    cnf.add([neg(lit_ge(n + 1))])
    cnf.add([lit_ge(0)])

def sum_link(cnf, R, Kv, Jv):
    """count n (outputs R of 10 inputs) == k + j for order variables Kv, Jv"""
    n = len(R)
    def Rge(t): return TRUE if t <= 0 else (FALSE if t > n else R[t - 1])
    for a in range(Kv.lo, Kv.hi + 1):
        for b in range(Jv.lo, Jv.hi + 1):
            cnf.add([neg(Kv.ge(a)), neg(Jv.ge(b)), Rge(a + b)])                 # k>=a, j>=b -> n>=a+b
            cnf.add([Kv.ge(a + 1), Jv.ge(b + 1), neg(Rge(a + b + 1))])          # k<=a, j<=b -> n<=a+b


def merge_cap(cnf, A_, B_, cap):
    """bidirectional totalizer node over two sorted unary sequences, outputs truncated at cap (R[t-1] <-> sum >= t)"""
    a, b = len(A_), len(B_); m = min(a + b, cap); R = [cnf.new() for _ in range(m)]
    def At(i): return TRUE if i == 0 else (FALSE if i > a else A_[i - 1])
    def Bt(j): return TRUE if j == 0 else (FALSE if j > b else B_[j - 1])
    for i in range(0, min(a, cap) + 1):
        for j in range(0, min(b, cap) + 1):
            if 1 <= i + j <= m: cnf.add([neg(At(i)), neg(Bt(j)), R[i + j - 1]])
            if i + j + 1 <= m: cnf.add([At(i + 1), Bt(j + 1), -R[i + j]])
    return R

def sum_unary(cnf, seqs, cap):
    """sum of several sorted unary sequences (each already a valid unary number), outputs up to cap"""
    seqs = [list(q) for q in seqs]
    while len(seqs) > 1:
        seqs.sort(key=len); a = seqs.pop(0); b = seqs.pop(0); seqs.append(merge_cap(cnf, a, b, cap))
    return seqs[0][:cap]

def linear_sum_eq(cnf, orders, base, y):
    """sum of the order variables (each v in [lo, hi]) equals base + 9 y"""
    shift = sum(o.lo for o in orders)
    seqs = [[o.v[t] for t in range(o.lo + 1, o.hi + 1)] for o in orders]
    lo_t = base - shift; hi_t = base + 9 - shift              # the unary count must be lo_t or hi_t
    R = sum_unary(cnf, seqs, hi_t + 1)
    def Rge(t): return TRUE if t <= 0 else (FALSE if t > len(R) else R[t - 1])
    cnf.add([Rge(lo_t)]); cnf.add([neg(Rge(hi_t + 1))])
    for t in range(lo_t + 1, hi_t + 1): cnf.add([neg(Rge(t)), y]); cnf.add([Rge(t), -y])

def build(x=36, flags='all', c3=True, restrict=None, units=None, extra=None, group=None):
    """group = (perm, lperm, sperm): a collineation (points, lines, planes); the class is required to be invariant
    under it: one Boolean variable per orbit of line indicators (and order-encoded variables for the
    orbit-invariant values). Every required flag is represented by an equivalent retained flag: C1 keeps all
    ten directions of each representative plane and C2 deduplicates the vertical flags by the full group-orbit
    key, even where the group does not preserve the set of vertical planes; a literal repeated along an orbit
    keeps its incidence multiplicity."""
    if group:
        perm, lperm, sperm = group
        pw = [(list(range(729)), list(range(7371)), list(range(819)))]
        while True:
            a, b, c = pw[-1]; n = ([perm[i] for i in a], [lperm[i] for i in b], [sperm[i] for i in c])
            if n[0] == list(range(729)): break
            pw.append(n)
        prep = [min(P[0][i] for P in pw) for i in range(729)]
        lrep = [min(P[1][i] for P in pw) for i in range(7371)]
        srep = [min(P[2][i] for P in pw) for i in range(819)]
        def pair_key(p, s): return min((P[0][p], P[2][s]) for P in pw)
    else:
        prep = list(range(729)); lrep = list(range(7371)); srep = list(range(819))
        def pair_key(p, s): return (p, s)
    profs = profiles(x)
    jlo = min(min(t) for t in profs); jhi = max(max(t) for t in profs)
    klo = -(x // 10); khi = (91 - x) // 10                 # degree u = 10k + x in [0, 91]
    assert 10*klo + x >= 0 > 10*(klo - 1) + x and 10*khi + x <= 91 < 10*(khi + 1) + x
    cnf = CNF()
    yv = {r: cnf.new() for r in sorted(set(lrep))}; y = [yv[lrep[l]] for l in range(7371)]
    Jv = {r: Order(cnf, jlo, jhi) for r in sorted(set(srep))}; J = [Jv[srep[s]] for s in range(819)]
    Kv = {r: Order(cnf, klo, khi) for r in sorted(set(prep))}; K = [Kv[prep[p]] for p in range(729)]
    # C1
    for s in range(819):
        if srep[s] != s: continue
        ni = s // 9; pts = PLANE_PTS[s]
        for di in DIRS_IN[ni]:
            ls = sorted({LINE_OF[p][di] for p in pts}); assert len(ls) == 9
            R = totalizer(cnf, [y[l] for l in ls])
            eq_count(cnf, R, J[s].ge)
    # C2
    normals = range(91) if flags == 'all' else VERTICAL
    nflags = 0; done_pairs = set()
    for p in range(729):
        for ni in normals:
            s = PLANE_OF[p][ni]
            key = pair_key(p, s)
            if key in done_pairs: continue
            done_pairs.add(key)
            ls = [LINE_OF[p][di] for di in DIRS_IN[ni]]
            R = totalizer(cnf, [y[l] for l in ls])
            sum_link(cnf, R, K[p], J[s]); nflags += 1
    # C3
    if c3:
        for ni in range(91):
            planes = [ni*9 + h for h in range(9)]
            if group and min(P[2][ni*9] // 9 for P in pw) != ni: continue
            E = {}
            for t in range(jlo, jhi + 1):
                lits = []
                for s in planes:
                    g1, g2 = J[s].ge(t), J[s].ge(t + 1)
                    e = cnf.new(); lits.append(e)
                    cnf.add([-e, g1]); cnf.add([-e, neg(g2)]); cnf.add([e, neg(g1), g2])
                E[t] = totalizer(cnf, lits)
            S = [cnf.new() for _ in profs]
            cnf.add(S)
            for i in range(len(S)):
                for k2 in range(i + 1, len(S)): cnf.add([-S[i], -S[k2]])
            for i, pr in enumerate(profs):
                for t in range(jlo, jhi + 1):
                    c = pr.count(t); O = E[t]
                    if c >= 1: cnf.add([-S[i], O[c - 1]])
                    if c + 1 <= 9: cnf.add([-S[i], -O[c]])
    if os.environ.get('LSUM') == '1':                    # sum of k over the 9 points of a line = 9 y
        for l in range(7371):
            if lrep[l] != l: continue
            linear_sum_eq(cnf, [K[p] for p in LINES[l][1]], 0, y[l])
    if os.environ.get('DSUM') == '1':                    # sum of j over the 10 planes through a line = x + 9 y
        for l in range(7371):
            if lrep[l] != l: continue
            di, pts = LINES[l]
            planes = [PLANE_OF[pts[0]][ni] for ni in range(91) if di in DIRS_IN[ni]]; assert len(planes) == 10
            linear_sum_eq(cnf, [J[s] for s in planes], x, y[l])
    if restrict == 'two':
        for o in Jv.values(): o.allow(cnf, {3, 6})
        for o in Kv.values(): o.allow(cnf, {-1, 2})
    if units:
        for l, v in units.get('y', {}).items(): cnf.add([y[int(l)] if v else -y[int(l)]])
        for p, v in units.get('k', {}).items(): K[int(p)].fix(cnf, v)
        for s, v in units.get('j', {}).items(): J[int(s)].fix(cnf, v)
    if extra: extra(cnf, y, J, K)
    meta = dict(x=x, flags=flags, c3=c3, restrict=restrict, nv=cnf.nv, nflags=nflags,
                y=y, J=[{str(t): v for t, v in o.v.items()} for o in J], K=[{str(t): v for t, v in o.v.items()} for o in K], orbits=[len(set(prep)), len(set(lrep)), len(set(srep))],
                jrange=[jlo, jhi], krange=[klo, khi], nprofiles=len(profs))
    return cnf, meta

def write(cnf, fn, comment=''):
    cnf.finish(fn, comment)

if __name__ == '__main__':
    out = sys.argv[1]
    x = int(os.environ.get('X', '36')); flags = os.environ.get('FLAGS', 'all'); c3 = os.environ.get('C3', '1') == '1'
    restrict = os.environ.get('RESTRICT') or None
    units = json.load(open(os.environ['UNITS'])) if os.environ.get('UNITS') else None
    extra = None
    if os.environ.get('SYM'):
        import sym
        perm = sym.point_map(os.environ['SYM']); lp, sp = sym.induced(perm); grp = (perm, lp, sp)
        print(f"symmetry {os.environ['SYM']}: order {sym.order(perm)}, {sum(1 for i in range(729) if perm[i] == i)} fixed points (orbit variables)", flush=True)
    else: grp = None
    cnf, meta = build(x, flags, c3, restrict, units, extra, grp)
    n_cl = cnf.n
    write(cnf, out, f'affine CL class AG(3,9) x={x} flags={flags} c3={c3} restrict={restrict} units={os.environ.get("UNITS")} sym={os.environ.get("SYM")}')
    json.dump(meta, open(out + '.map.json', 'w'))
    print(f'{out}: {cnf.nv} variables, {cnf.n} clauses, flags {meta["nflags"]}, k in {meta["krange"]}, '
          f'j in {meta["jrange"]}, {meta["nprofiles"]} profiles', flush=True)
