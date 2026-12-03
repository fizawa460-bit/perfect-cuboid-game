"""E32 S1: how many covers have a nontrivial (anti)symmetry of their cone set. usage: python3 -I cover_syms.py all_n.pkl [max]"""
import sys, pickle, collections, itertools, numpy as np
sys.argv += []; exec(open(__file__.replace('cover_syms.py', 's1_structure.py')).read().split('stat = collections.Counter()')[0].replace("bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))", "D = pickle.load(open(sys.argv[1], 'rb'))"))
c = collections.Counter(); N = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
for t, cov in enumerate(D['all'][:N]):
    an = cov[2]
    if any(z is None for y in range(6) for k in (0, 1) for z in an[y][k]): c['skip'] += 1; continue
    O, _ = pts(an); s = syms([O], O); H = sum(1 for x, _ in s if not x)
    c[(H, len(s) - H)] += 1
print('(H nontrivial Mobius, A anti-Mobius) preserving the cone set : count'); [print('  ', k, c[k]) for k in sorted(c, key=str)]
