import sys,pickle,numpy as np
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
sys.path.insert(0,'/tmp/g2'); import refine as RF
fails=[]
for k in range(3):
    for name,r in pickle.load(open('/tmp/fill/rjcm_10_%d.pkl'%k,'rb')):
        if r is None: fails.append(name)
out=[]
for name in fails:
    _,p,runname,idx=name.split(':'); prof=tuple(int(c) for c in p); N=540 if p=='015444' else 80; fmax=1360 if N==540 else 205
    tp=pickle.load(open('/tmp/fill/tup_c6_%s.pkl'%p,'rb'))
    cf=[c for c,l in tp.items() if c and any(f.split('/')[-2]==runname and kk==int(idx) for f,kk in l)][0]
    S=sysfor(10,prof); done=False
    for f,kk in tp[cf][:6]:
        x,an,au=pickle.load(open(f,'rb'))['covers'][kk]
        crit=[];ysl=[]
        for y in range(6):
            for c in an[y][1]: crit.append(c); ysl.append(y)
        try:
            a_,b_,cr_,rs_=RF.refine(np.array(x),crit,ysl,10)
            us,ud=to_u_ld(S,10,a_,b_,cr_,ysl,np.random.default_rng(1))
            r=qrun(S,list(S.ys),[us],[homB()],n=10)[0]
            res=judge_leg(None,None,10,prof,uq=r[3],odd=r[4]) if r[0] else None
        except Exception as e: res=None
        if res is None: continue
        rr,mins=res; ok=[z for z in rr if z and z[3][0]<1e-3]
        if not ok: continue
        ts=[canon_tau(z[1]) for z in ok]; dt=max(abs(a-b) for a in ts for b in ts) if len(ts)>1 else np.nan
        d,form=cm_dist(ts[0],fmax)
        out.append((name,dict(N=N,fmax=fmax,tau=ts[0],dtau=dt,nbase=len(ok),cmdist=d,form=form,minsep=mins)))
        print(name,'ok via',f.split('/')[-2],kk,'nbase %d dtau %.1e cmdist %.2e minsep %.1e'%(len(ok),dt,d,mins),flush=True); done=True; break
    if not done: print(name,'STILL FAILED',flush=True); out.append((name,None))
pickle.dump(out,open('/tmp/fill/rjcm_retry2.pkl','wb'))
