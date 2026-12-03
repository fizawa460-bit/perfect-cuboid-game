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

def Rm(w): return w*w+1/(w*w)
stat={}
for f in sys.argv[2:]:
    d=pickle.load(open(f,'rb')); n=d['n']
    for ci,(x,aut) in enumerate(d['covers'][:int(sys.argv[1])]):
        p,q=np.array(x[:n+1],dtype=complex),np.array(x[n+1:],dtype=complex)
        O,K=cone(p,q,n)
        if len(O)!=2*n+4: continue
        Nn=np.array([normder(p,q,t,k) for t,k in zip(O,K)])
        S_=np.abs(O[:,None]-O[None,:]); np.fill_diagonal(S_,9); sep=S_.min()
        m=len(O); tg=np.array(list(itertools.permutations(range(m),3))); seen=set()
        for src in itertools.combinations(range(5),3):
            M=mob_many(O[list(src)],O[tg])
            for i in range(len(tg)):
                if (tg[i]==np.array(src)).all(): continue
                Mi=M[i]/np.sqrt(np.linalg.det(M[i])); ap=lambda z,Mi=Mi:(Mi[0,0]*z+Mi[0,1])/(Mi[1,0]*z+Mi[1,1])
                img=ap(O); D=np.abs(img[:,None]-O[None,:]); hit=D.min(1)<1e-7; j=D.argmin(1)
                key=tuple(np.round(img,6))
                if key in seen or hit.all(): seen.add(key); continue
                dmu=np.abs(1/(Mi[1,0]*O+Mi[1,1])**2); ls=np.abs(np.log(Nn[j]*dmu/Nn))
                if ls[hit].max()>1e-8: continue
                seen.add(key)
                hits=np.where(hit)[0]
                best=None
                for g in G:
                    if not all((abs(gapply(g,Bpts[K[h]])-Bpts[K[j[h]]])<1e-9) or (gapply(g,Bpts[K[h]])==np.inf and K[j[h]]==1) for h in hits): continue
                    # F2 = R(g(p(mu z))) ; F = R(p(z)); coincidence multiplicity at each hit by winding
                    mults=[]
                    for h in hits:
                        r=1e-3*sep; th=np.exp(2j*np.pi*np.arange(400)/400); zz=O[h]+r*th
                        F=Rm(np.array([fval(p,q,z) for z in zz]))
                        F2=Rm(np.array([gapply(g,fval(p,q,ap(z))) for z in zz]))
                        if abs(Rm(fval(p,q,O[h]+1e-9)))>1e6:
                            Dv=1/F-1/F2
                        else:
                            Dv=F-F2
                        w=np.round(np.sum(np.diff(np.unwrap(np.angle(np.append(Dv,Dv[0])))))/(2*np.pi))
                        mults.append(int(w))
                    tot=sum(mults)
                    if best is None or tot>best[0]: best=(tot,mults)
                st=(n,len(hits),best[1] and tuple(sorted(best[1])) if best else None, 8*n)
                stat[st]=stat.get(st,0)+1
for k in sorted(stat,key=str): print('n=%d hits=%d contact multiplicities=%s budget 8n=%d : %d maps'%(k[0],k[1],k[2],k[3],stat[k]))
