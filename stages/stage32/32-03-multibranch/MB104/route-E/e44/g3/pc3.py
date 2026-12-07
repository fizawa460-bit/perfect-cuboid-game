import sys, numpy as np, pickle
sys.path.insert(0,'/tmp/g3m'); from match3 import *
A,_=covers('/tmp/g2/w9',9,False); n=9
a,b,g,dd = 0.7+0.2j, -0.3+0.1j, 0.25-0.4j, 1.1+0.05j
def comp(coef):
    P=np.zeros(n+1,complex)
    for k,ck in enumerate(coef):
        t=np.array([1+0j])
        for _ in range(k): t=np.polymul(t,[a,b])
        for _ in range(n-k): t=np.polymul(t,[g,dd])
        P=P+complex(ck)*np.concatenate([np.zeros(n+1-len(t)),t])
    return P[::-1]
inv = lambda z: (dd*z-b)/(-g*z+a)
B=[(comp(p),comp(q),np.array([inv(x) for x in c]),y) for p,q,c,y in A[:30]]
out=run(A,B,6,15)
print(len(set((o[1],o[2]) for o in out if o[1]==o[2])), max(min(o[0] for o in out if o[1]==o[2]==k) for k in range(30)))
print('hits(res<1e-3)', len(out), 'pairs', sorted(set((o[1],o[2]) for o in out if o[0]<1e-8))[:5], 'n distinct pairs <1e-8', len(set((o[1],o[2]) for o in out if o[0]<1e-8)))
