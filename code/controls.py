"""Positive/negative controls for acl_cnf.py.  Each known affine class (x = 40, 41; from pg39_found_classes.json, given
by projective coordinates) is moved by a collineation that sends its plane without class lines to x0 = 0, written in
the affine coordinates of acl_cnf, and fixed by units in the CNF for its x.  Expected: SAT.  Then one line is flipped:
expected UNSAT.  Solver: CaDiCaL 2.1.2 as shipped in the Lean 4.25 toolchain."""
import json, gzip, os, sys, subprocess, time
import acl_cnf as A
CAD = os.path.expanduser('~/.elan/toolchains/leanprover--lean4---v4.25.0/bin/cadical')
data = json.load(open('/home/user/acl/pg39_found_classes.json'))
M_, A_ = A.MUL, A.ADD
def dot4(u, v):
    s = 0
    for a, b in zip(u, v): s = A_[s][M_[a][b]]
    return s
def solve(cnf, tag, limit=600):
    fn = f'inst/ctl_{tag}.cnf'; A.write(cnf, fn, tag)
    t0 = time.time(); r = subprocess.run([CAD, '-q', '-t', str(limit), fn], capture_output=True, text=True)
    os.remove(fn)
    st = next((l for l in r.stdout.splitlines() if l.startswith('s ')), 's UNKNOWN')
    return st, time.time() - t0
res = []
for name, Ls in data.items():
    if 'x41_nu0' in name or 'singer' in name: continue           # these have no plane without class lines
    x = len(Ls) // 91
    allpts = {tuple(p) for l in Ls for p in l}
    # all 820 points: rebuild from pggeom-style normalisation
    import itertools
    pts = sorted({A.normv(v) + () for v in []})
    P4 = []
    for v in itertools.product(range(9), repeat=4):
        if any(v):
            nz = next(c for c in v if c); s = A.INV[nz]; P4.append(tuple(M_[s][c] for c in v))
    P4 = sorted(set(P4))
    lineset = {frozenset(map(tuple, l)) for l in Ls}
    # find a plane (dual vector h) containing no class line
    H = None
    for h in P4:
        Hp = {p for p in P4 if dot4(h, p) == 0}
        if not any(l <= Hp for l in lineset): H = h; break
    assert H is not None
    r = next(i for i in range(4) if H[i])
    rows = [H] + [tuple(1 if c == i else 0 for c in range(4)) for i in range(4) if i != r]
    def img(p):
        w = [dot4(row, p) for row in rows]
        s = A.INV[w[0]]; return A.PID[(M_[s][w[1]], M_[s][w[2]], M_[s][w[3]])]
    ys = {}
    for l in lineset:
        aff = sorted(img(p) for p in l if dot4(H, p) != 0); assert len(aff) == 9
        p, q = aff[0], aff[1]
        d = A.normv(tuple(A_[b][M_[2][a]] for a, b in zip(A.PTS[p], A.PTS[q])))   # q - p
        lid = A.LINE_OF[p][A.DIRS.index(d)]; assert A.LINES[lid][1] == aff
        ys[lid] = 1
    units = {'y': {str(l): (1 if l in ys else 0) for l in range(7371)}}
    for flags in (('vertical', 'all') if not res else ('vertical',)):
        cnf, meta = A.build(x, flags, True, None, units)
        st, t = solve(cnf, f'{x}_{flags}_pos')
        flip = next(iter(ys)); u2 = {'y': dict(units['y'])}; u2['y'][str(flip)] = 0
        cnf2, _ = A.build(x, flags, True, None, u2)
        st2, t2 = solve(cnf2, f'{x}_{flags}_neg')
        line = f'{name}: x = {x}, flags {flags}: known class -> {st} ({t:.0f}s); one line removed -> {st2} ({t2:.0f}s)'
        print(line, flush=True); res.append(line)
