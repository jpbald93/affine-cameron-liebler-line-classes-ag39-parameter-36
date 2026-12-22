"""Units for the x = 40 search control: the known class found_affmul_4_x40_nu0 in acl_cnf coordinates (as in
controls.py); writes x40_full.json (all lines) and x40_Bcube.json (only the vertical class lines and the vertical
plane types, i.e. the analogue of a B-set cube)."""
import json, itertools
import acl_cnf as A
M_, A_ = A.MUL, A.ADD
def dot4(u, v):
    s = 0
    for a, b in zip(u, v): s = A_[s][M_[a][b]]
    return s
Ls = json.load(open('/home/user/acl/pg39_found_classes.json'))['found_affmul_4_x40_nu0.json']
P4 = sorted({tuple(M_[A.INV[next(c for c in v if c)]][c] for c in v) for v in itertools.product(range(9), repeat=4) if any(v)})
lineset = [frozenset(map(tuple, l)) for l in Ls]
H = next(h for h in P4 if not any(l <= {p for p in P4 if dot4(h, p) == 0} for l in lineset))
r = next(i for i in range(4) if H[i])
rows = [H] + [tuple(1 if c == i else 0 for c in range(4)) for i in range(4) if i != r]
def img(p):
    w = [dot4(row, p) for row in rows]; s = A.INV[w[0]]
    return A.PID[(M_[s][w[1]], M_[s][w[2]], M_[s][w[3]])]
L = set()
for l in lineset:
    aff = sorted(img(p) for p in l if dot4(H, p) != 0)
    d = A.normv(tuple(A_[b][M_[2][a]] for a, b in zip(A.PTS[aff[0]], A.PTS[aff[1]])))
    L.add(A.LINE_OF[aff[0]][A.DIRS.index(d)])
json.dump({'y': {str(l): (1 if l in L else 0) for l in range(7371)}}, open('x40_full.json', 'w'))
dv = A.DIRS.index((0, 0, 1))
u = {'y': {}, 'k': {}, 'j': {}}
for a in range(9):
    for b in range(9):
        l = A.LINE_OF[A.PID[(a, b, 0)]][dv]; u['y'][str(l)] = 1 if l in L else 0
for ni in A.VERTICAL:
    for h in range(9):
        s = ni*9 + h
        u['j'][str(s)] = sum(1 for l in {A.LINE_OF[p][dv] for p in A.PLANE_PTS[s]} if l in L)
json.dump(u, open('x40_Bcube.json', 'w'))
print('x40 class mapped:', len(L), 'lines; vertical quotient size', sum(u['y'].values()), '; vertical plane types', sorted(set(u['j'].values())))
