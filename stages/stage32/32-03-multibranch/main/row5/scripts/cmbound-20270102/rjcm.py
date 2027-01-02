import sys,pickle,glob,os,numpy as np
job=sys.argv[1]; part=int(sys.argv[2]); nparts=int(sys.argv[3])
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
T='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/'
legs=[]  # (name, n, prof, x, an, uq, odd, N)
if job=='67':
    for f in [T+'nprime6/covers6/c6_%s.pkl'%p for p in ('011233','011323','011332','012223')]+[T+'genus2/covers7/c6_012333.pkl']:
        d=pickle.load(open(f,'rb'))
        if sum(1 for pr in PAIRS if d['prof'][pr[0]]+d['prof'][pr[1]]==1)==0: continue
        N=len(d['covers'])
        for ci,(x,an,au) in enumerate(d['covers']): legs.append((os.path.basename(f)+':%d'%ci,d['n'],d['prof'],x,an,None,None,N))
else:
    sys.path.insert(0,'/tmp/fill'); from orb import orbit
    for p in ['015435','015444','015453','015543']:
        prof=tuple(int(c) for c in p); N=540 if p=='015444' else 80
        tp=pickle.load(open('/tmp/fill/tup_c6_%s.pkl'%p,'rb'))
        cache={}
        for cf,lst in tp.items():
            if cf is None: continue
            f,k=lst[0]
            if f not in cache: cache[f]=pickle.load(open(f,'rb'))
            x,an,au=cache[f]['covers'][k]; legs.append(('run:%s:%s:%d'%(p,f.split('/')[-2],k),10,prof,x,an,None,None,N))
        for g in pickle.load(open('/tmp/fill/qlist_%s.pkl'%p,'rb'))+([T+'genus2/fill10/q_c6_015444_%04d.pkl'%k for k in (124,125)] if p=='015444' else []):
            D=pickle.load(open(g,'rb')); legs.append(('new:'+os.path.basename(g),10,prof,None,None,D['uq'],D['odd'],N))
        for g in pickle.load(open('/tmp/fill/nlist_%s.pkl'%p,'rb')):
            D=pickle.load(open(g,'rb')); p_,q_,cc=None,None,None
            legs.append(('newd:'+os.path.basename(g),10,prof,('u',D['u']),None,None,None,N))
legs=legs[part::nparts]
out=[]
for name,n,prof,x,an,uq,odd,N in legs:
    try:
        if isinstance(x,tuple) and x[0]=='u':
            S=sysfor(n,prof); r=qrun(S,list(S.ys),[x[1]],[homB()],n=n)[0]
            res=judge_leg(None,None,n,prof,uq=r[3],odd=r[4]) if r[0] else None
        else: res=judge_leg(x,an,n,prof,uq=uq,odd=odd)
    except Exception as e: res=None; print('ERR',name,repr(e)[:100],flush=True)
    if res is None: out.append((name,None)); print(name,'FAILED',flush=True); continue
    rr,mins=res; ok=[z for z in rr if z and z[3][0]<1e-3]
    if not ok: out.append((name,None)); print(name,'no valid base',flush=True); continue
    ts=[canon_tau(z[1]) for z in ok]; dt=max(abs(a-b) for a in ts for b in ts) if len(ts)>1 else np.nan
    fmax={30:65,80:205,540:1360}.get(N)
    if fmax is None:
        from fractions import Fraction
        def chi(p): return 0 if p==2 else (1 if p%4==1 else -1)
        def pf(m):
            s=set();dd=2
            while dd*dd<=m:
                while m%dd==0: s.add(dd); m//=dd
                dd+=1
            if m>1: s.add(m)
            return s
        def h(f):
            if f==1: return 1
            v=Fraction(f,2)
            for pp in pf(f): v*=Fraction(pp-chi(pp),pp)
            return v
        fmax=max(f for f in range(1,20000) if h(f)<=N)
    d,form=cm_dist(ts[0],fmax)
    out.append((name,dict(N=N,fmax=fmax,tau=ts[0],dtau=dt,nbase=len(ok),cmdist=d,form=form,minsep=mins)))
    print(name,'N %d fmax %d nbase %d dtau %.1e cmdist %.2e ratio %.1e minsep %.1e'%(N,fmax,len(ok),dt,d,d/max(dt,1e-16) if dt==dt else np.nan,mins),flush=True)
pickle.dump(out,open('/tmp/fill/rjcm_%s_%d.pkl'%(job,part),'wb'))
