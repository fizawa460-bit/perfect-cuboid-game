"""E36: share of covers with no (anti)symmetry, random sample of spread covers. usage: python3 -I cover_syms_sample.py all_n.pkl N seed"""
import sys, pickle, collections, numpy as np
N, seed = int(sys.argv[2]), int(sys.argv[3]); sys.argv = sys.argv[:2] + ['x']
src = open(__file__.replace('cover_syms_sample.py', 'near_cover_syms.py')).read()
exec(src.split('bir = []')[0].replace("files = sys.argv[2:]", "").replace("__file__", repr(__file__.replace('cover_syms_sample.py', 'near_cover_syms.py'))))
rng = np.random.default_rng(seed); idx = rng.choice(len(D['all']), N, replace=False); c = collections.Counter()
for i in idx:
    an = D['all'][i][2]; m = mind(an); h = HA(an); c[('clustered' if m < 1e-2 else 'spread', 'asym' if h == (0, 0) else 'sym' if h != 'skip' else 'skip')] += 1
print('sample', N, dict(c))
