# like run2d.py but, if a .keep file exists, only the chosen positive terms are kept (dropping positive terms is sound)
import sys, time, pickle, os
from exact2d import *
from pre2 import prep
fn=sys.argv[1]; t0=time.time()
out,reg=prep(fn,keep_S_eq=True); T=terms_from_prep(out); cons=reg_to_cons(reg); n=4
T=[(mu,rows if rows_good(rows) else normalize_rows(rows)) for mu,rows in T]
T=[(mu,r) for mu,r in T if r is not None]
kf=fn.replace('.pkl','.keep'); tag=''
if os.path.exists(kf) and not os.environ.get('FULL'):
    keep=set(pickle.load(open(kf,'rb'))); T=[t for i,t in enumerate(T) if t[0]<0 or i in keep]; tag='subset'
T=[(mu,2,r) for mu,r in T]
ck=fn.replace('.pkl','.ckpt'+('s' if tag else '')); state=None
if os.path.exists(ck): state=pickle.load(open(ck,'rb'))[0]
nodes,leaves,fails,stack=solve_any(T,cons,n,log=sys.stderr if len(sys.argv)>2 else None,state=state,ckpt=ck)
print(os.path.basename(fn)[:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),tag,'resumed' if state else '',flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail'+tag),'wb'))
if not stack and os.path.exists(ck): os.remove(ck)
