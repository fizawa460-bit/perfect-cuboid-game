import numpy as np, sys
sys.path.insert(0,'/tmp/gg2/fork_pingpong')
from kstar import kstar
from conj import min_c
rng=np.random.default_rng(3)
for T in [2.5, 3, 5, 10, 100]:
  for dl in [1e-2,1e-3,1e-4,1e-6]:
    cs=[]
    for _ in range(30):
      d=dl*np.exp(2j*np.pi*rng.random()); r=np.sqrt(4-d**2)
      th=rng.normal()*0.3+1j*np.arccosh(T/2) if T>2 else rng.normal()
      # 実部もずらす（軸の交わる位置）
      th=th+rng.uniform(0,2*np.pi)
      t=np.array([r*np.cos(th),d,r*np.sin(th)])
      cs.append(1 if kstar(t)[0] else min_c(t,kmax=5))
    vals=[c for c in cs if c is not None]
    print(f"T={T} |d|={dl}: none {sum(c is None for c in cs)}/30 dist {np.bincount(vals) if vals else []}", flush=True)
