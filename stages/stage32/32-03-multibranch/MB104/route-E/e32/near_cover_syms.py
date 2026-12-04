"""E36 W02: are the covers that occur in near-candidates individually symmetric? (H Mobius, A anti-Mobius maps
preserving the cone set). usage: python3 -I near_cover_syms.py all_n.pkl near_shard.pkl ..."""
import sys, pickle, collections, itertools, numpy as np
files = sys.argv[2:]
exec(open(__file__.replace('near_cover_syms.py', 's1_structure.py')).read().split('stat = collections.Counter()')[0].replace("bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))", "D = pickle.load(open(sys.argv[1], 'rb'))"))
def HA(an):
    if any(z is None for y in range(6) for k in (0, 1) for z in an[y][k]): return 'skip'
    O, _ = pts(an); s = syms([O], O); H = sum(1 for x, _ in s if not x); return (H, len(s) - H)
def mind(an):
    P = []
    for y in range(6):
        for k in (0, 1):
            for z in an[y][k]:
                w = np.array((1, 0) if z is None else (z, 1), complex); P.append(w / np.linalg.norm(w))
    P = np.array(P); d = np.abs(P[:, None, 0] * P[None, :, 1] - P[:, None, 1] * P[None, :, 0]) + 9 * np.eye(len(P)); return d.min()
bir = []
for f in files: bir += pickle.load(open(f, 'rb'))
cq = {}; ct = {}
for b in bir:
    fi, qi, j = b[0], b[1], b[4]
    if fi not in cq: cq[fi] = HA(D['reps'][fi][2])
    if qi not in ct: ct[qi] = HA(D['all'][qi][2])
mq = {k: mind(D['reps'][k][2]) for k in cq}; mt = {k: mind(D['all'][k][2]) for k in ct}
byj = collections.defaultdict(collections.Counter)
for b in bir:
    asym = (cq[b[0]] == (0, 0)) or (ct[b[1]] == (0, 0)); clus = min(mq[b[0]], mt[b[1]]) < 1e-2
    byj[b[4]][(asym, clus)] += 1
print('pairs', len(bir), 'distinct query covers', len(cq), 'table covers', len(ct))
print('query covers (H,A):', collections.Counter(cq.values()))
print('table covers (H,A):', collections.Counter(ct.values()))
print('key (asymmetric side?, clustered (min chordal < 1e-2)?)')
for j in sorted(byj): print(' j =', j, dict(byj[j]))
