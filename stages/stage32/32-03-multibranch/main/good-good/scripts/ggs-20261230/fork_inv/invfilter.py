# For each V4-leg (O = simple B-points, |O|=2n+4), find involutions b (not in V4std) with
# #{x in O : b x in O} >= |O| - 2.   (Needed if the other leg has a right Galois factor containing b, rows 3/4.)
import numpy as np, itertools, sys
exec(open('legs.py').read().split("if __name__==")[0])
TOL=1e-7
V4=[np.array([[-1,0],[0,1]],dtype=complex),np.array([[0,1],[1,0]],dtype=complex),np.array([[0,-1],[1,0]],dtype=complex)]
def normM(M):
    M=M/np.sqrt(np.linalg.det(M)+0j); 
    # sign fix
    i=np.argmax(np.abs(M.ravel())); 
    if M.ravel()[i].real<0 or (abs(M.ravel()[i].real)<1e-12 and M.ravel()[i].imag<0): M=-M
    return M
def same(M,N):
    a=normM(M);b=normM(N); return min(np.abs(a-b).max(),np.abs(a+b).max())<1e-7
def chord(U,V):  # U (...,2), V (k,2) normalized -> distances (...,k)
    return np.abs(U[...,0,None]*V[None,:,1]-U[...,1,None]*V[None,:,0]) if U.ndim==2 else None
def run(m,slack=2):
    L=legs(m); res=[]
    for idx,(desc,O,lab) in enumerate(L):
        N=len(O)
        cands=[]
        firsts=range(4)
        for xi,xj in itertools.combinations(firsts,2):
            x,xp=O[xi],O[xj]
            for yi in range(N):
                for yj in range(N):
                    if yi==xj or yj==xi: 
                        pass
                    try:
                        if yi==xi and yj==xj:
                            # involution with fixed points x, xp
                            A=mob_from3([x,xp,O[(xj+1)%N] if (xj+1)%N not in (xi,xj) else O[(xj+2)%N]])
                            M=A@np.diag([-1,1]).astype(complex)@np.linalg.inv(A)
                        elif yi==xi:
                            if yj in (xi,xj): continue
                            M=mob_from3([O[yi],O[yj],O[xj]])@np.linalg.inv(mob_from3([x,xp,O[yj]]))
                        else:
                            if len({xi,yi,xj})<3 or yj in (yi,xi): continue
                            M=mob_from3([O[yi],x,O[yj]])@np.linalg.inv(mob_from3([x,O[yi],xp]))
                    except np.linalg.LinAlgError: continue
                    cands.append(M)
        C=np.array(cands)                      # (K,2,2)
        # quick filter on first 10 points
        img=np.einsum('kab,nb->kna',C,O[:10]); img/=np.linalg.norm(img,axis=2,keepdims=True)
        d=np.abs(img[:,:,0,None]*O[None,None,:,1]-img[:,:,1,None]*O[None,None,:,0])  # (K,10,N)
        hit=(d.min(axis=2)<TOL).sum(axis=1)
        keep=np.where(hit>=10-slack)[0]
        found=[]
        for k in keep:
            M=C[k]
            # involution check
            M2=M@M
            if abs(M2[0,1])+abs(M2[1,0])>1e-6*np.abs(M2).max() or abs(M2[0,0]-M2[1,1])>1e-6*np.abs(M2).max(): continue
            im=(M@O.T).T; im/=np.linalg.norm(im,axis=1,keepdims=True)
            dd=np.abs(im[:,0,None]*O[None,:,1]-im[:,1,None]*O[None,:,0]).min(axis=1)
            cnt=(dd<TOL).sum()
            if cnt>=N-slack and not any(same(M,V) for V in V4) and not any(same(M,F) for F in found):
                found.append(M)
        if found: res.append((idx,desc,found))
    return L,res
if __name__=='__main__':
    m=int(sys.argv[1]); L,res=run(m)
    print('m',m,'legs',len(L),'legs with extra near-symmetric involution',len(res))
    import pickle; pickle.dump(res,open('inv_m%d.pkl'%m,'wb'))
    for idx,desc,found in res[:10]:
        print(idx,desc,[np.round(normM(M),4).tolist() for M in found])
