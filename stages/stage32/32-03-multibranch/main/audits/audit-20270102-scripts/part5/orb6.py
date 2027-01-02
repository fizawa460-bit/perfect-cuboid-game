import itertools, pickle, numpy as np
ref=pickle.load(open('/tmp/gg2/fork_gap624/hurcls_js6.pkl','rb'))
Bval=[0,None,1,-1,1j,-1j]
def act(f):
    out=[]
    for z in Bval:
        w=f(z); 
        for k,b in enumerate(Bval):
            if (w is None and b is None) or (w is not None and b is not None and abs(w-b)<1e-9): out.append(k)
    assert len(out)==6; return tuple(out)
def I(z): return None if z is None else 1j*z
def R(z):  # rotation fixing +-i? use z->(z+1)/(-z+1)  (order 4 about axis +-i)
    if z is None: return -1
    if abs(1-z)<1e-12: return None
    return (z+1)/(1-z)
def Cj(z): return None if z is None else z.conjugate() if isinstance(z,complex) else z
gens=[act(I),act(R),act(lambda z: None if z is None else complex(z).conjugate())]
G={tuple(range(6))}; fr=[tuple(range(6))]
while fr:
    nf=[]
    for g in fr:
        for h in gens:
            k=tuple(h[g[i]] for i in range(6))
            if k not in G: G.add(k); nf.append(k)
    fr=nf
print('group order',len(G))
seen=set(); orbs=[]
for js in sorted(ref):
    if not ref[js] or js in seen: continue
    orb=set()
    for g in G:
        t=[0]*6
        for i in range(6): t[g[i]]=js[i]
        orb.add(tuple(t))
    seen|=orb; orbs.append((js,len(orb),ref[js]))
print('orbits',len(orbs),'sum classes over reps',sum(o[2] for o in orbs))
print(sorted(o[2] for o in orbs))
