import sys, time, pickle, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','c2N'))
from exact2d import *
fn=sys.argv[1]; t0=time.time()
terms,reg=pickle.load(open(fn,'rb'))
T=gterms_to_q(terms,drop=()); cons=reg_to_cons(reg,drop=()); n=5
tag=''
kf=fn.replace('.pkl','.keep')
if os.path.exists(kf) and not os.environ.get('FULL'):
    T2=[]
    for mu,nf,rows in T:
        if nf==2:
            nr=rows if rows_good(rows) else normalize_rows(rows)
            if nr is None:
                if mu<0: raise ValueError('neg term not normalizable')
                continue
            rows=nr
        T2.append((mu,nf,rows))
    keep=set(pickle.load(open(kf,'rb'))); T=[t for i,t in enumerate(T2) if t[0]<0 or i in keep]; tag='subset'
ck=fn.replace('.pkl','.ckpt'+('s' if tag else '')); state=None; fails0=[]; counts0=(0,0)
if os.path.exists(ck):
    _d=pickle.load(open(ck,'rb')); state=_d[0]; counts0=(_d[1],_d[2]); fails0=_d[3]
resumed=state is not None
nodes,leaves,fails,stack=solve_any(T,cons,n,log=sys.stderr if len(sys.argv)>2 else None,state=state,ckpt=ck,fails0=fails0,counts0=counts0)
extra=''
if tag and fails and not stack:
    # re-solve only the failing leaf regions with all terms (the leaves partition the region, so this is sound)
    Tf=gterms_to_q(terms,drop=())
    nf_,lf_,fails2,st2=solve_any(Tf,cons,n,state=[(c,{}) for c,F in fails])
    extra=f'refull leaves {lf_} fail {len(fails2)} left {len(st2)}'
    if not st2: fails=fails2
print(os.path.basename(fn)[:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),tag,'resumed' if resumed else '',extra,flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail'+tag),'wb'))
if not stack and os.path.exists(ck): os.remove(ck)
