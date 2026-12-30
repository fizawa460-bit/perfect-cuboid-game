# Empirical gap: for each V4-leg, over involutions b determined by b(x)=y, b(x')=y' with x,x' among the first K points
# of O and y,y' in O, compute overlap |O ∩ bO|; report max over b outside the octahedral group, and histogram.
import numpy as np, itertools, sys, collections
exec(open('../fork_v4v4/legs.py').read().split("if __name__==")[0])
exec(open('../fork_v4v4/classify.py').read().split("print('|G|'")[0].split("exec(open('invfilter.py')")[1].split("\n",1)[1]) if False else None
def normM(M):
    M=M/np.sqrt(np.linalg.det(M)+0j); i=np.argmax(np.abs(M.ravel()))
    return M*(np.conj(M.ravel()[i])/abs(M.ravel()[i]))
def same(M,N):
    a=M.ravel()/np.linalg.norm(M); b=N.ravel()/np.linalg.norm(N)
    return abs(abs(np.vdot(a,b))-1)<1e-9
g1=np.array([[1j,0],[0,1]]); g2=np.array([[1,1],[-1,1]],dtype=complex)
G=[np.eye(2,dtype=complex)]; ch=True
while ch:
    ch=False
    for A in list(G):
        for g in (g1,g2):
            Bm=g@A
            if not any(same(Bm,X) for X in G): G.append(Bm); ch=True
assert len(G)==24
def invol(x,y,xp,yp):
    # involution with x<->y, xp<->yp : b = the unique Mobius with b(x)=y,b(y)=x,b(xp)=yp
    try: M=mob_from3([y,x,yp])@np.linalg.inv(mob_from3([x,y,xp]))
    except np.linalg.LinAlgError: return None
    M2=M@M
    s=np.abs(M2).max()
    if abs(M2[0,1])+abs(M2[1,0])>1e-7*s or abs(M2[0,0]-M2[1,1])>1e-7*s: return None
    return M
TOL=1e-7
def overlap(M,O):
    im=(M@O.T).T; im/=np.linalg.norm(im,axis=1,keepdims=True)
    dd=np.abs(im[:,0,None]*O[None,:,1]-im[:,1,None]*O[None,:,0]).min(axis=1)
    return int((dd<TOL).sum())
m=int(sys.argv[1]); K=int(sys.argv[2]); step=int(sys.argv[3]) if len(sys.argv)>3 else 1
L=legs(m)
hist=collections.Counter(); worst=[]
for idx in range(0,len(L),step):
    desc,O,lab=L[idx]; N=len(O); best=0
    for xi,xj in itertools.combinations(range(K),2):
        for yi in range(N):
            if yi==xi: continue
            for yj in range(N):
                if yj in (xj,) or yj==yi: continue
                M=invol(O[xi],O[yi],O[xj],O[yj])
                if M is None: continue
                if any(same(M,X) for X in G): continue
                c=overlap(M,O)
                if c>best: best=c
    hist[best]+=1; worst.append((best,idx))
print('m',m,'|O|',N,'legs',sum(hist.values()),'max overlap outside octahedral (hist):',sorted(hist.items()))
