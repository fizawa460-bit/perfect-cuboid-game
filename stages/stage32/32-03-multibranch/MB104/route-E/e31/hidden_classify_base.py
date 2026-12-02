import sys, pickle, itertools, numpy as np
exec(open('e31/scale_gap.py').read().split("if __name__")[0])
# octahedral group
gens=[np.array([[1j,0],[0,1]]),np.array([[1,1],[-1,1]])]
def nz(M): M=M/np.sqrt(np.linalg.det(M)); i=np.argmax(np.abs(M.ravel())); return M*np.exp(-1j*np.angle(M.ravel()[i]))
G=[nz(np.eye(2,dtype=complex))]
ch=True
while ch:
    ch=False
    for A in list(G):
        for g in gens:
            B=nz(A@g)
            tp=np.array([0.3+0.1j,-0.2+0.7j,1.3-0.4j]); f=lambda M:(M[0,0]*tp+M[0,1])/(M[1,0]*tp+M[1,1])
            if min(np.abs(f(B)-f(C)).max() for C in G)>1e-9: G.append(B); ch=True
assert len(G)==24, len(G)
Bpts=np.array([0,np.inf,1,-1,1j,-1j],dtype=complex)
def gapply(g,w):
    if w==np.inf: return np.inf if abs(g[1,0])<1e-12 else g[0,0]/g[1,0]
    den=g[1,0]*w+g[1,1]
    return np.inf if abs(den)<1e-12 else (g[0,0]*w+g[0,1])/den
def bidx(w):
    if w==np.inf or abs(w)>1e9: return 1
    return int(np.argmin(np.abs(Bpts[[0,2,3,4,5]]-w))*1+ (0 if np.argmin(np.abs(Bpts[[0,2,3,4,5]]-w))==0 else 1))
def fval(p,q,t):
    v=v_of_t(t); return np.polyval(p[::-1],v)/np.polyval(q[::-1],v)
stat={}
for f in sys.argv[2:]:
    d=pickle.load(open(f,'rb')); n=d['n']
    for ci,(x,aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p,q=np.array(x[:n+1],dtype=complex),np.array(x[n+1:],dtype=complex)
        O,K=cone(p,q,n)
        if len(O)!=2*n+4: continue
        Nn=np.array([normder(p,q,t,k) for t,k in zip(O,K)])
        m=len(O); tg=np.array(list(itertools.permutations(range(m),3))); seen=set()
        for src in itertools.combinations(range(5),3):
            M=mob_many(O[list(src)],O[tg])
            for i in range(len(tg)):
                if (tg[i]==np.array(src)).all(): continue
                Mi=M[i]/np.sqrt(np.linalg.det(M[i])); ap=lambda z:(Mi[0,0]*z+Mi[0,1])/(Mi[1,0]*z+Mi[1,1])
                img=ap(O); D=np.abs(img[:,None]-O[None,:]); hit=D.min(1)<1e-7; j=D.argmin(1)
                key=tuple(np.round(img,6))
                if key in seen or hit.all(): seen.add(key); continue
                dmu=np.abs(1/(Mi[1,0]*O+Mi[1,1])**2); ls=np.abs(np.log(Nn[j]*dmu/Nn))
                if ls[hit].max()>1e-8: continue
                seen.add(key)
                hits=np.where(hit)[0]
                # octahedral g with g(B[K[h]])=B[K[j[h]]] for all hits
                okg=[g for g in G if all(abs((gapply(g,Bpts[K[h]]) if True else 0) - Bpts[K[j[h]]])<1e-9 or (gapply(g,Bpts[K[h]])==np.inf and K[j[h]]==1) for h in hits)]
                # test full functional agreement p(mu z) = g(p(z)) at random points
                zs=np.array([0.123+0.456j,-0.77+0.31j])
                zz=np.array([0.11+0.2j,-0.5+0.3j,0.7-0.6j,0.2+0.9j,-0.9-0.1j])
                P0=np.array([fval(p,q,z) for z in zz]); P1=np.array([fval(p,q,ap(z)) for z in zz])
                def mob3(a,b):
                    def mm(z1,z2,z3): return np.array([[z2-z3,-z1*(z2-z3)],[z2-z1,-z3*(z2-z1)]])
                    return np.linalg.inv(mm(*b))@mm(*a)
                T=mob3(P0[:3],P1[:3]); pred=(T[0,0]*P0[3:]+T[0,1])/(T[1,0]*P0[3:]+T[1,1])
                anytau=np.allclose(pred,P1[3:],rtol=1e-6)
                full=anytau or any(np.allclose([fval(p,q,ap(z)) for z in zs],[gapply(g,fval(p,q,z)) for z in zs],rtol=1e-6) for g in okg)
                labs=tuple(sorted(set(int(LAB_[K[h]]) for h in hits))) if False else tuple(sorted(set(int([0,0,1,1,2,2][K[h]]) for h in hits)))
                st=(n,len(hits),len(okg)>0,full,labs)
                stat[st]=stat.get(st,0)+1
for k in sorted(stat): print(k,stat[k])
