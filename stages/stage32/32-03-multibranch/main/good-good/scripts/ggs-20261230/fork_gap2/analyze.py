import numpy as np, sys, pickle, collections
exec(open('scan.py').read().split("if __name__=='__main__':")[0])
m=int(sys.argv[1]); thr=int(sys.argv[2]); step=int(sys.argv[3]); lim=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
L=legs(m)
V4=[np.array([[1,0],[0,1]],complex),np.array([[-1,0],[0,1]],complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1],[1,0]],complex)]
Bv=[hom(z) for z in B]
def lab(v):
    # index of B point
    d=[abs(v[0]*w[1]-v[1]*w[0]) for w in Bv]; return int(np.argmin(d))
def fval(desc_lab,i): return desc_lab[i]
stats=collections.Counter(); ex=[]
cnt=0
for k in range(0,len(L),step):
    desc,O,labs=L[k]
    best,h=scan(O,thr)
    if not h: continue
    for ov,C in h:
        a,b,c=C; M=np.array([[a,b],[c,-a]])
        # dedupe per leg by key
        comm=[]
        for t in V4[1:]:
            X=M@t@M; Y=t
            # does M t M equal an element of V4?
            comm.append(any(abs(abs(np.vdot((M@t@M).ravel()/np.linalg.norm(M@t@M),T.ravel()/np.linalg.norm(T)))-1)<1e-8 for T in V4))
        # orders of M*t
        ords=[]
        for t in V4[1:]:
            P=M@t; tr=np.trace(P)**2/np.linalg.det(P)
            ords.append(np.round(tr,6))
        # overlap points and value pairs
        im=(M@O.T).T; im/=np.linalg.norm(im,axis=1,keepdims=True)
        dd=np.abs(im[:,0,None]*O[None,:,1]-im[:,1,None]*O[None,:,0])
        j=dd.argmin(axis=1); good=dd.min(axis=1)<1e-7
        pairs=collections.Counter((labs[i],labs[j[i]]) for i in range(len(O)) if good[i])
        key=None
        stats[(ov,tuple(comm))]+=1
        if len(ex)<lim: ex.append((k,ov,comm,ords,dict(pairs)))
    cnt+=1
print('legs with hits',cnt)
for kk,v in sorted(stats.items()): print(kk,v)
for e in ex[:12]: print(e)
