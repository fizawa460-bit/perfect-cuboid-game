import sys, time, pickle, numpy as np
sys.path.insert(0,'/tmp/g3m'); sys.path.insert(0,'/tmp/g2m')
from match3 import run
from match_g2 import load, image, D4
from ckload import load_ckpt
def get(path, n):
    return load(path, n) if '/full_' in path else load_ckpt(path, n)
# usage: drv.py nA nB jc0 out filesA... -- filesB...
nA, nB, jc0, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rest = sys.argv[5:]; k = rest.index('--'); fa, fb = rest[:k], rest[k+1:]
t=time.time(); A=[]; B=[]
for f in fa: A += get(f, nA)
for f in fb:
    base = get(f, nB)
    for g in D4: B += [image(c, g) for c in base]
print('A',len(A),'B',len(B),'load',time.time()-t, flush=True)
res = run(A, B, 8, jc0)
print('hits<1e-3', len(res), 'time', time.time()-t, flush=True)
for r in res[:30]: print(r[0], r[1], r[2])
pickle.dump([(r[0],r[1],r[2],r[3]) for r in res], open(out,'wb'))
