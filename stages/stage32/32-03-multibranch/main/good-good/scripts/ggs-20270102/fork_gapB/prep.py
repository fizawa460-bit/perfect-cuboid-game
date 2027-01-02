# Certified special points (disks) of all representative covers, reusing fork_cert/cert.py (Krawczyk).
import sys, pickle, numpy as np
m=int(sys.argv[1])
src=open('/tmp/gg2/fork_cert/cert.py').read().split('# ---- main loop ----')[0]
sys.argv=['cert.py',str(m)]
g={}; exec(compile(src,'cert_part','exec'),g)
D=g['D']; stack=g['stack']; disjoint=g['disjoint']
out=[]
for tt,lst in g['d']['covers'].items():
    for idx,(P,Q,simple) in enumerate(lst):
        pts=g['normalize'](g['config'](P,Q,tt)); S=g['Sys'](pts); x=g['newton'](S,g['initial'](S))
        ok=False
        for rr in (1e-14,3e-14,1e-13,1e-12,1e-11,1e-10):
            rho=np.full(S.n,rr); ok,q=g['krawczyk'](S,x,rho)
            if ok: break
        assert ok
        Pd,lam=S.unpack(D(x,rho)); Pd=stack(Pd)
        ii,jj=np.triu_indices(len(pts),1); assert np.all(disjoint(Pd[ii],Pd[jj]))
        out.append(dict(tt=tt,idx=idx,lab=[c for c,k,_ in pts],mult=[k for c,k,_ in pts],c=Pd.c.copy(),r=Pd.r.copy(),
                        keyd=g['keydisk'](Pd,[c if k==1 else 6+c for c,k,_ in pts]),P=P,Q=Q))
    print(tt,len(lst),flush=True)
pickle.dump(out,open(f'/tmp/gg2/fork_gapB/spts{m}.pkl','wb'))
# binary for C: per cover: ns simple points (c.re,c.im,r)
with open(f'/tmp/gg2/fork_gapB/simple{m}.bin','wb') as f:
    for o in out:
        s=[i for i,k in enumerate(o['mult']) if k==1]; assert len(s)==2*m+4
        a=np.array([[o['c'][i].real,o['c'][i].imag,o['r'][i]] for i in s],float); f.write(a.tobytes())
print('covers',len(out),'max r',max(o['r'].max() for o in out))
