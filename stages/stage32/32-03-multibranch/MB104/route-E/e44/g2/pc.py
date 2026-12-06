import sys, numpy as np, pickle
sys.path.insert(0,'/tmp/g2m'); from match_g2 import *
d = pickle.load(open('/tmp/g2/ckpt_keep.pkl','rb')); n=9
sols = np.asarray(d['sols']); ys=np.asarray(d['ys'])
covs=[(u[:n+1],u[n+1:2*n+2],np.concatenate([d['fixed'],u[2*n+2:]]),ys) for u in sols]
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
c2=[(comp(p),comp(q),np.array([inv(x) for x in c]),y) for p,q,c,y in covs[:20]]
hits,best = run(covs[:40], c2, 15)
print(sorted(set((h[0],h[1],h[2]) for h in hits))[:25])
