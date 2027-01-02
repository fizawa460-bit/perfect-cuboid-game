# Test: is the simple-point set S (2m+4 pts) Mobius-equivalent to {inf,2,-2} U {mu^k+mu^-k : k odd, 1<=k<=4m+1}?
import numpy as np, itertools, pickle, sys
def score(S,m):
    S=np.array(S,complex); n=len(S); assert n==2*m+4
    ks=list(range(3,4*m+2,2))
    best=np.inf; bestinfo=None
    for a in range(n):
        for b,c in itertools.combinations([i for i in range(n) if i!=a],2):
            za,zb,zc=S[a],S[b],S[c]
            al=2*(zb+zc-2*za)/(zb-zc); be=2*(zb-za)-al*zb
            rest=np.array([S[i] for i in range(n) if i not in (a,b,c)])
            Y=(al*rest+be)/(rest-za)          # 2m+1 values
            sc=np.maximum(1,np.abs(Y))
            for j in range(len(Y)):
                c1=Y[j]
                D=[2,c1]
                for k in range(2,4*m+2): D.append(c1*D[-1]-D[-2])
                pred=np.array([D[k] for k in ks])
                others=np.delete(Y,j); so=np.delete(sc,j)
                with np.errstate(all='ignore'):
                    dist=np.abs(pred[:,None]-others[None,:])/so[None,:]
                nn=np.argmin(dist,1)
                if len(set(nn.tolist()))<len(nn): continue      # must be injective
                sepo=np.abs(others[:,None]-others[None,:]); np.fill_diagonal(sepo,np.inf)
                sepo=np.minimum(sepo.min(1),np.abs(others-2)); sepo=np.minimum(sepo,np.abs(others+2))
                sepo=np.minimum(sepo,np.abs(others-c1))
                e=np.max(np.abs(pred-others[nn])/sepo[nn])
                if not np.isfinite(e): continue
                if e<best: best=e; bestinfo=(a,b,c,j,c1)
    return best,bestinfo
if __name__=='__main__':
    m=int(sys.argv[1])
    if m==0:   # positive control
        rng=np.random.default_rng(7)
        for mm in (3,4,5):
            for trial in range(3):
                mu=complex(*rng.normal(size=2))*1.1
                pts=[np.inf,2,-2]+[mu**k+mu**-k for k in range(1,4*mm+2,2)]
                M=rng.normal(size=4)+1j*rng.normal(size=4)
                def h(z): return M[0]/M[2] if z==np.inf else (M[0]*z+M[1])/(M[2]*z+M[3])
                S=[h(z) for z in pts]; rng.shuffle(S)
                s,info=score(S,mm)
                # perturbed: move one point slightly
                S2=list(S); S2[5]+=1e-3
                s2,_=score(S2,mm)
                print('control m',mm,'|mu|',round(abs(mu),3),'score',s,'perturbed',s2)
        sys.exit()
    d=pickle.load(open(f'covers{m}.pkl','rb'))
    allsc=[]
    for tt,lst in d['covers'].items():
        for P,Q,simple in lst:
            s,info=score(simple,m); allsc.append(s)
            if s<1e-2: print('CANDIDATE',tt,s,info,flush=True)
    allsc=np.array(allsc)
    print('m',m,'covers tested',len(allsc),'min score',allsc.min(),'#<1e-2',(allsc<1e-2).sum(),'#<1e-1',(allsc<1e-1).sum())
    np.save(f'scores2_{m}.npy',allsc)
