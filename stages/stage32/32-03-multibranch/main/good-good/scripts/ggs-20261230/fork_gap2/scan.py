# Exact max overlap |O ∩ bO| over ALL involutions b outside the octahedral group, per V4-leg.
# An involution M=[[a,b],[c,-a]] maps x->y iff (a,b,c).v(x,y)=0, v=(x0y1+x1y0, x1y1, -x0y0).
# Overlap = 2*#(good unordered pairs) + #(fixed points in O).  Candidates: M ⟂ two pair-vectors.
import numpy as np, itertools, sys, collections, pickle
exec(open('legs.py').read().split("if __name__==")[0])
TOL=1e-8
DETMIN=1e-4
def direct(C,O):
    a,b,c=C; M=np.array([[a,b],[c,-a]]); M=M/np.sqrt(np.linalg.det(M)+0j)
    im=(M@O.T).T; im/=np.linalg.norm(im,axis=1,keepdims=True)
    dd=np.abs(im[:,0,None]*O[None,:,1]-im[:,1,None]*O[None,:,0]).min(axis=1)
    return int((dd<1e-7).sum())
def pairvecs(O):
    N=len(O); idx=[(i,j) for i in range(N) for j in range(i,N)]
    I=np.array([p[0] for p in idx]); J=np.array([p[1] for p in idx])
    x0,x1=O[I,0],O[I,1]; y0,y1=O[J,0],O[J,1]
    V=np.stack([x0*y1+x1*y0, x1*y1, -x0*y0],axis=1)
    V/=np.linalg.norm(V,axis=1,keepdims=True)
    return V,(I==J)
# octahedral involutions as (a,b,c) for M=[[a,b],[c,-a]]
def octinv():
    g1=np.array([[1j,0],[0,1]]); g2=np.array([[1,1],[-1,1]],dtype=complex)
    G=[np.eye(2,dtype=complex)]
    def same(A,Bm):
        a=A.ravel()/np.linalg.norm(A); b=Bm.ravel()/np.linalg.norm(Bm); return abs(abs(np.vdot(a,b))-1)<1e-9
    ch=True
    while ch:
        ch=False
        for A in list(G):
            for g in (g1,g2):
                Bm=g@A
                if not any(same(Bm,X) for X in G): G.append(Bm); ch=True
    out=[]
    for A in G:
        if abs(A[0,0]+A[1,1])<1e-9*np.abs(A).max():
            v=np.array([A[0,0],A[0,1],A[1,0]]); out.append(v/np.linalg.norm(v))
    return np.array(out)
OCT=octinv(); assert len(OCT)==9
def scan(O,thr=0):
    V,diag=pairvecs(O); P=len(V)
    best=0; cnt=collections.Counter(); hiM=[]
    for i in range(P):
        C=np.cross(V[i][None,:],V[i+1:])   # (P-i-1,3)
        nr=np.linalg.norm(C,axis=1); ok=nr>1e-9; C=C[ok]/nr[ok,None]
        if len(C)==0: continue
        # det(M) = -a^2 - b c  (nondegenerate)
        det=np.abs(-C[:,0]**2 - C[:,1]*C[:,2]); C=C[det>DETMIN]
        if len(C)==0: continue
        # exclude octahedral
        isoct=(np.abs(np.abs(C.conj()@OCT.T)-1)<1e-7).any(axis=1)
        C=C[~isoct]
        if len(C)==0: continue
        D=np.abs(C@V.T)<TOL
        ov=2*D[:,~diag].sum(axis=1)+D[:,diag].sum(axis=1)
        for kk in np.nonzero(ov>max(best,3))[0]:
            v=min(int(ov[kk]),direct(C[kk],O))
            if v>best: best=v
        if thr and ov.max()>=thr:
            for k in np.nonzero(ov>=thr)[0]: hiM.append((int(ov[k]),C[k]))
    return best,hiM
if __name__=='__main__':
    m=int(sys.argv[1]); step=int(sys.argv[2]) if len(sys.argv)>2 else 1; thr=int(sys.argv[3]) if len(sys.argv)>3 else 0
    L=legs(m); hist=collections.Counter(); highs=[]
    for k in range(0,len(L),step):
        desc,O,lab=L[k]; b,h=scan(O,thr); hist[b]+=1
        if h: highs.append((k,h))
    N=len(L[0][1])
    print('m',m,'n',4*m,'|O|',N,'legs scanned',sum(hist.values()),'max overlap outside oct, hist:',sorted(hist.items()),'overall max',max(hist))
    if thr: pickle.dump(highs,open('highs_m%d.pkl'%m,'wb'))
