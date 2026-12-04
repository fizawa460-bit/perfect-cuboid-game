"""E32 S3: upper bound for the Galois orbit (over Q(i)) of each degree-n cover:
#{covers with the same branch profile t (double points over each of the 6 points of B) and the same number H of
nontrivial Mobius maps preserving the cone set}.  Both are invariant under Gal(Qbar/Q(i)) (which fixes B pointwise).
usage: python3 -I s3_orbitbound.py all_n.pkl near.pkl"""
import sys, pickle, collections, itertools, numpy as np
src = open(__file__.replace('s3_orbitbound.py', 's1_structure.py')).read().split('stat = collections.Counter()')[0]
src = src.replace("bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))", "D = pickle.load(open(sys.argv[1], 'rb'))")
exec(src)
bir = pickle.load(open(sys.argv[2], 'rb')); near = set(x[1] for x in bir)
key = {}
for i, (p, q, an, aut) in enumerate(D['all']):
    t = tuple(len(an[y][1]) for y in range(6))
    if any(z is None for y in range(6) for k in (0, 1) for z in an[y][k]): key[i] = (t, None); continue
    O, _ = pts(an); s = syms([O], O); H = sum(1 for c, _ in s if not c); key[i] = (t, H)
cls = collections.Counter(key.values())
bnd = {i: cls[key[i]] for i in key}
def summ(S, name):
    v = sorted(bnd[i] for i in S if key[i][1] is not None)
    print(name, 'covers', len(v), 'orbit bound: min', v[0], 'median', v[len(v) // 2], 'max', v[-1])
summ(near, 'near-candidate (table side)')
summ([i for i in key if key[i][1] == 0], 'asymmetric (H=0)')
summ([i for i in key if key[i][1] not in (None, 0)], 'H>=1')
summ(list(key), 'all')
print('near covers by (H, bound):', collections.Counter((key[i][1], bnd[i]) for i in near))
