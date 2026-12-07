import sys, pickle, numpy as np
sys.path.insert(0,'/tmp/g3m'); sys.path.insert(0,'/tmp/g2m')
from match3f import get
from trivial import is_trivial
nA, nB, res = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rest = sys.argv[4:]; k = rest.index('--'); fa, fb = rest[:k], rest[k+1:]
A = [c for f in fa for c in get(f, nA)]; B = A if fa == fb else [c for f in fb for c in get(f, nB)]
R = pickle.load(open(res,'rb')); nt=[]
for r,a,b,sw,M in R:
    if not is_trivial(A[a], B[b], M): nt.append((r,a,b,sw,M))
print('hits', len(R), 'nontrivial hits', len(nt), 'pairs', len(set((x[1],x[2]) for x in nt)), flush=True)
for x in nt[:20]: print('%.2e'%x[0], x[1], x[2], x[3])
pickle.dump(nt, open(res.replace('.pkl','_nt.pkl'),'wb'))
