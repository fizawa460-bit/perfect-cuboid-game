# Certified special points (disks) of all representative covers, reusing fork_cert/cert.py (Krawczyk).
import sys, pickle, numpy as np
m=int(sys.argv[1])
src=open('/tmp/gg2/fork_gap624/cert.py').read().split('# ---- main loop ----')[0]
sys.argv=['cert.py',str(m)]
g={}; exec(compile(src,'cert_part','exec'),g)
D=g['D']; stack=g['stack']; disjoint=g['disjoint']
out=[]
for tt,lst in g['d']['covers'].items():
    for idx,(P,Q,simple) in enumerate(lst):
        best=None
        for attempt in range(10):
            pts_=g['normalize'](g['config'](P,Q,tt)); S_=g['Sys'](pts_); x_=g['newton'](S_,g['initial'](S_))
            for rr in (1e-14,3e-14,1e-13,3e-13,1e-12,3e-12,1e-11,3e-11,1e-10):
                if best is not None and rr>=best[0]: break
                rho_=np.full(S_.n,rr); ok_,q_=g['krawczyk'](S_,x_,rho_)
                if ok_: best=(rr,pts_,S_,x_,rho_); break
            if best is not None and best[0]<=1e-13: break
        assert best is not None
        rr,pts,S,x,rho=best
        Pd,lam=S.unpack(D(x,rho)); Pd=stack(Pd)
        ii,jj=np.triu_indices(len(pts),1); assert np.all(disjoint(Pd[ii],Pd[jj]))
        out.append(dict(tt=tt,idx=idx,lab=[c for c,k,_ in pts],mult=[k for c,k,_ in pts],c=Pd.c.copy(),r=Pd.r.copy(),
                        keyd=g['keydisk'](Pd,[c if k==1 else 6+c for c,k,_ in pts]),P=P,Q=Q))
    print(tt,len(lst),flush=True)
pickle.dump(out,open(f'/tmp/gg2/fork_gap624/spts{m}.pkl','wb'))
# binary for C: per cover: ns simple points (c.re,c.im,r)
with open(f'/tmp/gg2/fork_gap624/simple{m}.bin','wb') as f:
    for o in out:
        s=[i for i,k in enumerate(o['mult']) if k==1]; assert len(s)==2*m+4
        a=np.array([[o['c'][i].real,o['c'][i].imag,o['r'][i]] for i in s],float); f.write(a.tobytes())
print('covers',len(out),'max r',max(o['r'].max() for o in out))
