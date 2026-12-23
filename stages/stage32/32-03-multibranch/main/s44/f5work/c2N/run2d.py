import sys, time, pickle
from exact2d import *
from pre2 import prep
fn=sys.argv[1]
t0=time.time()
out,reg=prep(fn,keep_S_eq=True); T=terms_from_prep(out); cons=reg_to_cons(reg); n=4
nodes,leaves,fails,stack=solve(T,cons,n,log=None if len(sys.argv)<3 else sys.stderr)
print(fn.split('/')[-1][:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail'),'wb'))
