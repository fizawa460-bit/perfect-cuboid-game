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

def refl(c1,c2,c3):
    # anti-Mobius reflection in circle through c1,c2,c3: z -> M(conj(z)) with M sending conj(c_k) -> c_k
    def mm(z1,z2,z3): return np.array([[z2-z3,-z1*(z2-z3)],[z2-z1,-z3*(z2-z1)]])
    M=np.linalg.inv(mm(c1,c2,c3))@mm(np.conj(c1),np.conj(c2),np.conj(c3))
    return lambda z:(M[0,0]*np.conj(z)+M[0,1])/(M[1,0]*np.conj(z)+M[1,1])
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
            r=refl(*O[list(src)])
            for i in range(len(tg)):
                if (tg[i]==np.array(src)).all(): continue
                Mi=M[i]/np.sqrt(np.linalg.det(M[i])); ap=lambda z,Mi=Mi:(Mi[0,0]*z+Mi[0,1])/(Mi[1,0]*z+Mi[1,1])
                img=ap(O); D=np.abs(img[:,None]-O[None,:]); hit=D.min(1)<1e-7; j=D.argmin(1)
                key=tuple(np.round(img,6))
                if key in seen or hit.all(): seen.add(key); continue
                dmu=np.abs(1/(Mi[1,0]*O+Mi[1,1])**2); ls=np.abs(np.log(Nn[j]*dmu/Nn))
                if ls[hit].max()>1e-8: continue
                seen.add(key)
                iota=lambda z: ap(r(z))
                io=iota(O); antisym=(np.abs(io[:,None]-O[None,:]).min(1)<1e-6).all()
                oncircle=(np.abs(r(O[hit])-O[hit])<1e-6).all()
                st=(n,int(hit.sum()),bool(antisym),bool(oncircle))
                stat[st]=stat.get(st,0)+1
for k in sorted(stat): print('n=%d hits=%d  iota=mu∘(reflection) is an anti-holomorphic symmetry of O: %s ; hits on the circle: %s : %d maps'%(k+(stat[k],)))
