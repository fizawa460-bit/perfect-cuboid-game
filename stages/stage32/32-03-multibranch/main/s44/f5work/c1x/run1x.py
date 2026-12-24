import sys, time, pickle, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','c2N'))
from exact2d import *
fn=sys.argv[1]; t0=time.time()
terms,reg=pickle.load(open(fn,'rb'))
T=gterms_to_q(terms,drop=()); cons=reg_to_cons(reg,drop=()); n=5
ck=fn.replace('.pkl','.ckpt'); state=None
if os.path.exists(ck): state=pickle.load(open(ck,'rb'))[0]
nodes,leaves,fails,stack=solve_any(T,cons,n,log=sys.stderr if len(sys.argv)>2 else None,state=state,ckpt=ck)
print(os.path.basename(fn)[:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),'resumed' if state else '',flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail'),'wb'))
if not stack and os.path.exists(ck): os.remove(ck)
