import sys, time, pickle, os
from exact2d import *
from pre2 import prep
fn=sys.argv[1]
t0=time.time()
out,reg=prep(fn,keep_S_eq=True)
T=[(mu,2,rows) for mu,rows in terms_from_prep(out)]; cons=reg_to_cons(reg); n=4
ck=fn.replace('.pkl','.ckpt'); state=None
if os.path.exists(ck): state=pickle.load(open(ck,'rb'))[0]
nodes,leaves,fails,stack=solve_any(T,cons,n,log=sys.stderr if len(sys.argv)>2 else None,state=state,ckpt=ck)
print(os.path.basename(fn)[:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),'resumed' if state else '',flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail'),'wb'))
if not stack and os.path.exists(ck): os.remove(ck)
