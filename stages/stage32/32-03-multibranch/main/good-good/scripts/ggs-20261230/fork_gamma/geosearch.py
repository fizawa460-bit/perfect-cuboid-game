# Pure-geometric search (no leg structure): finite set O1 = union of (2m+1) free H1-orbits (H1 = std V4),
# u in O1, w new point, O2 = O1 - u + w must be a union of free H2-orbits, H2 = g H1 g^-1, H1 ∩ H2 = 1.
# Find solutions numerically from random starts; classify Gamma = <H1,H2> (finite or not).
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
m=int(sys.argv[1]); TR=int(sys.argv[2])
A=[np.array([[1,0],[0,-1]],complex),np.array([[0,1],[1,0]],complex),np.array([[0,1],[-1,0]],complex)]
def ap(M,z):
    return (M[0,0]*z+M[0,1])/(M[1,0]*z+M[1,1])
def chord(z1,z2):
    return np.abs(z1-z2)/np.sqrt((1+np.abs(z1)**2)*(1+np.abs(z2)**2))
def unpack(p):
    c=p[0::2]+1j*p[1::2]
    g=np.array([[1,c[0]],[c[1],c[2]]]); ys=c[3:3+2*m+1]; w=c[-1]
    return g,ys,w
def sets(g,ys,w):
    O1=np.concatenate([ys,-ys,1/ys,-1/ys]); u=ys[0]
    O2=np.concatenate([O1[1:],[w]])
    gi=np.linalg.inv(g); B=[g@a@gi for a in A]
    return O1,O2,B
def resid(p,assign=None):
    g,ys,w=unpack(p); O1,O2,B=sets(g,ys,w)
    r=[]; asg=[]
    for j in range(2):
        img=ap(B[j],O2)
        D=chord(img[:,None],O2[None,:])
        if assign is None: k=D.argmin(1)
        else: k=assign[j]
        asg.append(k)
        r.append(chord(img,O2[k]))
    r=np.concatenate(r)
    # barrier: separation of points of O2 and of O1, and H2 far from H1
    allp=np.concatenate([O1,[w]])
    Dp=chord(allp[:,None],allp[None,:])+np.eye(len(allp))
    sep=Dp.min()
    return r,asg,sep
def solve(p):
    lam=1e-3; r,asg,sep=resid(p); f=(r**2).sum()
    for it in range(200):
        J=np.zeros((len(r),len(p))); h=1e-7
        for i in range(len(p)):
            q=p.copy(); q[i]+=h; J[:,i]=(resid(q,asg)[0]-r)/h
        H=J.T@J; gvec=J.T@r
        try: dp=-np.linalg.solve(H+lam*np.diag(np.diag(H)+1e-12),gvec)
        except np.linalg.LinAlgError: return p,f,sep
        q=p+dp; r2,asg2,sep2=resid(q); f2=(r2**2).sum()
        if f2<f and np.isfinite(f2): p,r,asg,sep,f=q,r2,asg2,sep2,f2; lam*=0.3
        else: lam*=10
        if f<1e-26 or lam>1e8: break
    return p,f,sep
def gclose(B,cap=130):
    G=[np.eye(2,dtype=complex)]
    def norm(M):
        M=M/np.sqrt(np.linalg.det(M)+0j)
        # canonical sign
        v=M.flatten(); k=np.argmax(np.abs(v)); return M*(np.abs(v[k])/v[k])
    G=[norm(G[0])]; gens=[norm(x) for x in A+B]
    i=0
    while i<len(G):
        for s in gens:
            M=norm(G[i]@s)
            if all(np.abs(M-X).max()>1e-6 for X in G):
                G.append(M)
                if len(G)>cap: return None
        i+=1
    return len(G)
found=[]
for t in range(TR):
    p=rng.normal(size=2*(3+2*m+1+1))*1.0
    p,f,sep=solve(p)
    if f<1e-20 and sep>1e-3:
        g,ys,w=unpack(p); O1,O2,B=sets(g,ys,w)
        # H1∩H2 = 1 ?
        inter=min(np.abs(B[j]/B[j][np.unravel_index(np.abs(B[j]).argmax(),(2,2))]-A[i]/A[i][np.unravel_index(np.abs(B[j]).argmax(),(2,2))]).max() if A[i][np.unravel_index(np.abs(B[j]).argmax(),(2,2))]!=0 else 9 for i in range(3) for j in range(3))
        wu=chord(w,ys[0])
        n=gclose(B)
        found.append((t,f,sep,inter,wu,n))
        print('sol',t,'f=%.1e sep=%.2e inter=%.2e |w-u|=%.2e |Gamma|='%(f,sep,inter,wu),n,flush=True)
print('m',m,'trials',TR,'solutions',len(found))
