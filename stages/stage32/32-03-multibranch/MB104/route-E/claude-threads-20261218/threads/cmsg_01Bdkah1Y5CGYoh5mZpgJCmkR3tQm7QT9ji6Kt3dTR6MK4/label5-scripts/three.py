"""Nets touching exactly three C''-types (S3-images {id, g1, g2}): is there a free S4-type set (D' = 23/3, no gain)?
Search Theta subset of K4 u g1K4 u g2K4, id in Theta, |Theta| = 3..5, stop at the first free one."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import octa as g
from dualS import solve
from verify import free
from cosets import axisperm, K4, reps, coset
S3 = sorted(reps.items())          # (axis permutation, representative)
def s3(i): return axisperm(i)
idk = (0, 1, 2)
others = [k for k, _ in S3 if k != idk]
def name(k):
    fx = [j for j in range(3) if k[j] == j]
    return 'id' if len(fx) == 3 else ('tau%d' % fx[0] if len(fx) == 1 else 'c' + ''.join(map(str, k)))
for k1, k2 in itertools.combinations(others, 2):
    pool = sorted(set(K4) | set(coset(reps[k1])) | set(coset(reps[k2])))
    hit = None; worst = 0
    for r in (3, 4, 5):
        for rest in itertools.combinations([p for p in pool if p != g.ID], r - 1):
            T = (g.ID,) + rest
            if len({s3(t) for t in T}) < 3: continue
            if free(T): hit = T; break
        if hit: break
    print("C''-types {id, %s, %s}: free S4-type set %s" % (name(k1), name(k2),
          ("found, |Theta| = %d, orders %s" % (len(hit), [g.order(t) for t in hit])) if hit else "none with |Theta| <= 5"), flush=True)
