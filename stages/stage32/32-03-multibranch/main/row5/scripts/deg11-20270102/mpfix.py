import sys,pickle,time,numpy as np
names=sys.argv[1:]
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
sys.path.insert(0,'/tmp/fill/mp'); import mpnewton as M
D_='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/gen11_015554/'
out={}
for nm in names:
    D=pickle.load(open(D_+nm,'rb')); n=D['n']; S=sysfor(n,D['prof']); ys_=list(S.ys)
    u=[M.fromstr(a,b) for a,b in D['uq']]
    fixed=[M.fromc(z) for z in S.fixed]; L=[M.fromc(z) for z in S.L]
    B0=homB(); W=[(M.fromc(complex(B0[y,0])),M.fromc(complex(B0[y,1]))) for y in range(6)]
    t=time.time(); u2,nd=M.newton(u,n,ys_,fixed,L,W); print(nm,'mp newton last step %.1e'%float(nd),'%.0fs'%(time.time()-t),flush=True)
    odd=M.oddpoints(u2,n,ys_,fixed,W,[2,3,4,5])
    oddq={y:([tuple(z.s(36).split()) for z in odd[y]],0) for y in [2,3,4,5]}
    uq=[tuple(z.s(36).split()) for z in u2]
    res,mins=judge_leg(None,None,n,D['prof'],uq=uq,odd=oddq)
    ok=[z for z in res if z and z[3][0]<1e-3]; ts=[canon_tau(z[1]) for z in ok]
    dt=max(abs(a-b) for a in ts for b in ts) if len(ts)>1 else float('nan')
    e=max(z[3][0] for z in ok) if ok else None
    d=cm_dist(ts[0],2890) if ts else None
    print(nm,'nbase',len(ok),'lattice err',e,'dtau %.1e'%dt,ts[0] if ts else None,'cm',d,flush=True)
    out[nm]=dict(nbase=len(ok),err=e,dtau=dt,tau=ts[0] if ts else None,cm=d,minsep=mins)
pickle.dump(out,open('/tmp/fill/mpfix_%d.pkl'%abs(hash(tuple(names))%10000),'wb'))
