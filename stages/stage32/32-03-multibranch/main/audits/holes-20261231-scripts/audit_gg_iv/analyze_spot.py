import pickle,numpy as np,sys
out=pickle.load(open('/tmp/hole/audit_gg_iv/spot_out.pkl','rb'))
print(len(out))
def nrm(V): return V/np.linalg.norm(V,axis=-1,keepdims=True)
seen=0
for tt,ci,tri,M,O in out[::60]:
    img=nrm((M@O.T).T)
    d=np.abs(img[:,0,None]*O[None,:,1]-img[:,1,None]*O[None,:,0])
    dm=np.sort(d.min(axis=1))
    D=np.abs(O[:,0,None]*O[None,:,1]-O[:,1,None]*O[None,:,0]); np.fill_diagonal(D,9)
    tg=d.argmin(axis=1)
    print(tt,tri,'minsp %.1e'%D.min(),'distinct targets',len(set(tg[d.min(axis=1)<1e-4].tolist())),'dists',' '.join('%.0e'%x for x in dm[[0,10,20,30,31,32,33,35]]))
