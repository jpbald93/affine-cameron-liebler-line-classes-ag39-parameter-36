"""GF(3)-rank of the line-point incidence matrix of AG(3,9) (7371 x 729), and of AG(2,9) (90 x 81), by elimination
mod 3 in numpy.  k mod 3 lies in the dual code (functions with every line sum = 0 mod 3)."""
import numpy as np
import acl_cnf as A
def rank_mod3(M):
    M = M.copy() % 3; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        p = r + piv[0]
        if p != r: M[[r, p]] = M[[p, r]]
        if M[r, c] == 2: M[r] = (2 * M[r]) % 3
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % 3
        r += 1
        if r == rows: break
    return r
N = np.zeros((7371, 729), dtype=np.int8)
for l, (d, pts) in enumerate(A.LINES): N[l, pts] = 1
r3 = rank_mod3(N.astype(np.int16))
pts2 = [(a, b) for a in range(9) for b in range(9)]
L2 = set()
for d in A.DIRS:
    if d[2] != 0: continue
    for (a, b) in pts2:
        L2.add(frozenset(9*A.ADD[a][A.MUL[t][d[0]]] + A.ADD[b][A.MUL[t][d[1]]] for t in range(9)))
N2 = np.zeros((len(L2), 81), dtype=np.int16)
for i, L in enumerate(L2): N2[i, list(L)] = 1
r2 = rank_mod3(N2)
print(f'AG(2,9): {len(L2)} lines, GF(3)-rank {r2}, dual dimension {81 - r2}')
print(f'AG(3,9): 7371 lines, GF(3)-rank {r3}, dual dimension {729 - r3} (k mod 3 lies in a space of size 3^{729 - r3})')
