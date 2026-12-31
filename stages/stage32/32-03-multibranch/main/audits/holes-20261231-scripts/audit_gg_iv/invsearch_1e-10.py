# Find all Mobius involutions b (not in V4std) with #{x in O: b x in O} >= |O|-slack, O = q^{-1}(P1), via full fibres.
import numpy as np, itertools
TOL=1e-10
def nrm(V): return V/np.linalg.norm(V,axis=-1,keepdims=True)
def mob3(p0,p1,p2):  # batch: p* (K,2) -> (K,2,2) sending [1,0]->p0,[0,1]->p1,[1,1]->p2 (projectively)
    A=np.stack([p0,p1],axis=-1)
    ab=np.linalg.solve(A,p2[...,None])[...,0]
    return np.stack([ab[:,0,None]*p0,ab[:,1,None]*p1],axis=-1)
def mobmap(xs,ys):
    X=mob3(*xs); Y=mob3(*ys)
    return Y@np.linalg.inv(X)
def hits(Ms,pts,O):  # Ms (K,2,2), pts (P,2) -> (K,P) bool: image in O
    img=nrm(np.einsum('kab,pb->kpa',Ms,pts))
    d=np.abs(img[:,:,0,None]*O[None,None,:,1]-img[:,:,1,None]*O[None,None,:,0])
    return d.min(axis=2)<TOL
def normM(M):
    M=M/np.sqrt(np.linalg.det(M)+0j)
    i=np.argmax(np.abs(M.ravel()))
    if M.ravel()[i].real<0 or (abs(M.ravel()[i].real)<1e-12 and M.ravel()[i].imag<0): M=-M
    return M
def same(M,N):
    a=normM(M);b=normM(N); return min(np.abs(a-b).max(),np.abs(a+b).max())<1e-6
V4=[np.array([[-1,0],[0,1]],dtype=complex),np.array([[0,1],[1,0]],dtype=complex),np.array([[0,-1],[1,0]],dtype=complex)]
g1=np.array([[1j,0],[0,1]]); g2=np.array([[1,1],[-1,1]],dtype=complex)
OCT=[np.eye(2,dtype=complex)]
ch=True
while ch:
    ch=False
    for A in list(OCT):
        for g in (g1,g2):
            Bm=g@A
            if not any(same(Bm,X) for X in OCT): OCT.append(Bm); ch=True
assert len(OCT)==24
def search(O,slack=4,nfib=None):
    """O: (N,2) normalized, consecutive blocks of 4 = q-fibres."""
    N=len(O); nf=N//4
    if nfib is None: nfib=min(nf,slack+1)
    found=[]
    for f in range(nfib):
        x=O[4*f:4*f+4]
        Ms=[]
        Y1,Y2=np.meshgrid(np.arange(N),np.arange(N),indexing='ij'); Y1=Y1.ravel(); Y2=Y2.ravel()
        i1,i2=4*f,4*f+1
        # general: y1 != x1, y1 != x2 ; y2 != y1, y2 != x1
        msk=(Y1!=i1)&(Y1!=i2)&(Y2!=Y1)&(Y2!=i1)
        a,b=Y1[msk],Y2[msk]; K=len(a)
        X1=np.repeat(x[0][None],K,0); X2=np.repeat(x[1][None],K,0)
        Ms.append(mobmap((X1,O[a],X2),(O[a],X1,O[b])))
        # y1 = x1 (fixed), y2 != x2, y2 != x1
        b=np.array([j for j in range(N) if j not in (i1,i2)]); K=len(b)
        X1=np.repeat(x[0][None],K,0); X2=np.repeat(x[1][None],K,0)
        Ms.append(mobmap((X2,O[b],X1),(O[b],X2,X1)))
        # both fixed: fixed points x1,x2
        A=mob3(x[0][None],x[1][None],x[2][None])
        Ms.append(A@np.diag([-1,1]).astype(complex)@np.linalg.inv(A))
        # swap x1<->x2, b(x3)=y3
        c=np.array([j for j in range(N) if j not in (i1,i2,4*f+2)]); K=len(c)
        X1=np.repeat(x[0][None],K,0); X2=np.repeat(x[1][None],K,0); X3=np.repeat(x[2][None],K,0)
        Ms.append(mobmap((X1,X2,X3),(X2,X1,O[c])))
        # also swap x1<->x2 with x3 fixed
        Ms.append(mobmap((x[0][None],x[1][None],x[2][None]),(x[1][None],x[0][None],x[2][None])))
        Ms=np.concatenate(Ms)
        ok=np.all(np.isfinite(Ms.reshape(len(Ms),-1)),axis=1); Ms=Ms[ok]
        dt=np.abs(np.linalg.det(Ms)); nm=np.max(np.abs(Ms.reshape(len(Ms),-1)),axis=1)**2
        Ms=Ms[dt>1e-6*nm]
        h=hits(Ms,x[2:],O).all(axis=1)
        Ms=Ms[h]
        if len(Ms)==0: continue
        cnt=hits(Ms,O,O).sum(axis=1)
        for M in Ms[cnt>=N-slack]:
            img=nrm((M@O.T).T)
            d=np.abs(img[:,0,None]*O[None,:,1]-img[:,1,None]*O[None,:,0])
            tg=d.argmin(axis=1)[d.min(axis=1)<TOL]
            if len(set(tg.tolist()))<N-slack: continue
            M2=M@M; s=np.abs(M2).max()
            if abs(M2[0,1])+abs(M2[1,0])>1e-6*s or abs(M2[0,0]-M2[1,1])>1e-6*s: continue
            if any(same(M,V) for V in V4) or any(same(M,F) for F in found): continue
            found.append(M)
    return found
def inoct(M): return any(same(M,X) for X in OCT)
