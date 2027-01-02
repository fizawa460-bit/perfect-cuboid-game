import itertools,subprocess,pickle,cmath
B=[0,None,1,-1,1j,-1j]   # positions c=0..5 as in cert.py (None = infinity)
def mob(g,z):
    a,b,c,d=g
    if z is None: return None if c==0 else a/c
    den=c*z+d
    return None if abs(den)<1e-12 else (a*z+b)/den
def perm_of(g):
    out=[]
    for z in B:
        w=mob(g,z); j=[k for k,v in enumerate(B) if (v is None and w is None) or (v is not None and w is not None and abs(v-w)<1e-9)]
        out.append(j[0])
    return tuple(out)
gens=[perm_of((1j,0,0,1)),perm_of((1,1,-1,1))]
G={tuple(range(6))}; fr=[tuple(range(6))]
while fr:
    nf=[]
    for p in fr:
        for g in gens:
            q=tuple(g[p[i]] for i in range(6))
            if q not in G: G.add(q); nf.append(q)
    fr=nf
conj=(0,1,2,3,5,4)
G2=set(G)|{tuple(conj[p[i]] for i in range(6)) for p in G}
print('rotation group',len(G),'with conjugation',len(G2))
hur=pickle.load(open('hur.pkl','rb'))
for m in (3,4,5):
    types=[t for t in itertools.product(range(3),repeat=6) if sum(t)==2*m-2 and all(2*k<=m for k in t)]
    H={}
    for t in types:
        out=subprocess.run(['./hurm',str(m)]+[str(k) for k in t],capture_output=True,text=True).stdout.split()
        H[t]=(int(out[1]),int(out[2]))
    # orbits: a type assigns k to position c; group element p maps position c -> p[c]
    seen=set(); reps=[]
    for t in types:
        if t in seen: continue
        orb={tuple(t[p.index(c)] for c in range(6)) for p in G2}
        seen|=orb; reps.append((t,orb))
    tot_all=sum(H[t][1] for t in types); tot_w=sum(H[t][0] for t in types)
    # compare with their hur.pkl (keys are partition tuples)
    def part(k): return tuple([2]*k+[1]*(m-2*k))
    theirs=hur[m]
    mism=[t for t in types if theirs.get(tuple(part(k) for k in t))!=H[t][1] and H[t][1]>0]
    repsum=sum(H[t][1] for t,_ in reps)
    # orbit-invariance of H
    inv_ok=all(len({H[x] for x in orb})==1 for _,orb in reps)
    print('m',m,'ordered types',len(types),'total classes',tot_all,'weighted',tot_w,'orbits',len(reps),'sum over reps (classes)',repsum,'H constant on orbits',inv_ok,'mismatch with hur.pkl',len(mism))
    cov=pickle.load(open('covers%d.pkl'%m,'rb'))['covers']
    theirreps=list(cov.keys())
    # check their reps hit each orbit exactly once
    def toK(tt): return tuple(sum(1 for x in p if x==2) for p in tt)
    hits=[sum(1 for tt in theirreps if toK(tt) in orb) for _,orb in reps]
    print('   their reps',len(theirreps),'orbits hit once each:',all(h==1 for h in hits), 'their covers',sum(len(v) for v in cov.values()))
