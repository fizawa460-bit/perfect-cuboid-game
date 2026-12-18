"""S4 = rotation group of the octahedron acting on the 26 special points (6 vertices, 12 edge midpoints, 8 face centres).
Integer model: points are integer vectors (1,0,0)-type, (1,1,0)-type, (1,1,1)-type; rotations = signed permutation matrices, det 1.
INF = vertex (0,0,-1) (as in label4-scripts/bulk.py: tosph(inf) = (0,0,-1))."""
import itertools
import numpy as np
def rots():
    G = []
    for p in itertools.permutations(range(3)):
        for sg in itertools.product([1, -1], repeat=3):
            M = np.zeros((3, 3), dtype=int)
            for i in range(3): M[i, p[i]] = sg[i]
            if round(np.linalg.det(M)) == 1: G.append(M)
    return G
G = rots(); assert len(G) == 24
ID = 0
for i, M in enumerate(G):
    if (M == np.eye(3, dtype=int)).all(): ID = i
pts = []
for v in itertools.product([-1, 0, 1], repeat=3):
    if v != (0, 0, 0): pts.append(v)
KIND = {p: 'vef'[sum(map(abs, p)) - 1] for p in pts}
PIDX = {p: i for i, p in enumerate(pts)}
INF = PIDX[(0, 0, -1)]
def key(M): return tuple(M.flatten())
GI = {key(M): i for i, M in enumerate(G)}
def mul(i, j): return GI[key(G[i] @ G[j])]
def inv(i): return GI[key(G[i].T)]
def fix(i):
    if i == ID: return None
    return [PIDX[p] for p in pts if tuple(G[i] @ np.array(p)) == p]
FIX = {i: fix(i) for i in range(24) if i != ID}
assert all(len(v) == 2 for v in FIX.values())
def act(i, x): return PIDX[tuple(G[i] @ np.array(pts[x]))]
# multiplicity c_x = #{pi != id fixing x}: 3 at vertices, 1 at edge midpoints, 2 at face centres
CX = [sum(1 for i in FIX if x in FIX[i]) for x in range(26)]
assert all(CX[x] == {'v': 3, 'e': 1, 'f': 2}[KIND[pts[x]]] for x in range(26))
def order(i):
    k, j = 1, i
    while j != ID: j = mul(j, i); k += 1
    return k
