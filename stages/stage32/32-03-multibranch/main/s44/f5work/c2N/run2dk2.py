# corner 2D with integrality fix; optional .keep2 subset (dropping positive terms is sound)
import sys, time, pickle, os
from buildT import *
fn=sys.argv[1]; t0=time.time(); n=4
T,cons=build_T(fn)
kf=fn.replace('.pkl','.keep2'); tag=''
if os.path.exists(kf) and not os.environ.get('FULL'):
    keep=set(pickle.load(open(kf,'rb'))); T=[t for i,t in enumerate(T) if t[0]<0 or i in keep]; tag='subset'
T=[(mu,2,r) for mu,r in T]
ck=fn.replace('.pkl','.ck2'+('s' if tag else '')); state=None
if os.path.exists(ck): state=pickle.load(open(ck,'rb'))[0]
nodes,leaves,fails,stack=solve_any(T,cons,n,log=sys.stderr if len(sys.argv)>2 else None,state=state,ckpt=ck)
print(os.path.basename(fn)[:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),tag,'resumed' if state else '',flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail2'+tag),'wb'))
if not stack and os.path.exists(ck): os.remove(ck)
