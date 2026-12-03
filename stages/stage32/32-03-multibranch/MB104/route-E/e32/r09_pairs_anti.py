import pickle, mpmath as mp, itertools
mp.mp.dps=2480
d=pickle.load(open('/tmp/claude-0/K5hp_anti.pkl','rb'))
K={i:mp.mpc(mp.mpf(v[1]),mp.mpf(v[2])) for i,v in d.items()}
def rat(v):
    if abs(v)<mp.mpf(10)**-240: return 0
    rel=mp.pslq([v,1],maxcoeff=10**1200,maxsteps=10**6)
    return None if not rel or rel[0]==0 else (len(str(rel[0])),len(str(rel[1])))
for a,b in itertools.combinations(sorted(K),2):
    s=K[a]+K[b]; p=K[a]*K[b]
    r=[rat(s.real),rat(s.imag),rat(p.real),rat(p.imag)]
    print(a,b,d[a][0],d[b][0],r,flush=True)
