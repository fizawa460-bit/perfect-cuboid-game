# corner 2D with integrality fix; optional .keep2 subset (dropping positive terms is sound)
import sys, time, pickle, os
from buildT import *
fn=sys.argv[1]; t0=time.time(); n=4
T,cons=build_T(fn)
kf=fn.replace('.pkl','.keep2'); tag=''
if os.path.exists(kf) and not os.environ.get('FULL'):
    keep=set(pickle.load(open(kf,'rb'))); T=[t for i,t in enumerate(T) if t[0]<0 or i in keep]; tag='subset'
T=[(mu,2,r) for mu,r in T]
ck=fn.replace('.pkl','.ck2'+('s' if tag else '')); state=None; fails0=[]; counts0=(0,0)
if os.path.exists(ck):
    _d=pickle.load(open(ck,'rb')); state=_d[0]; counts0=(_d[1],_d[2]); fails0=_d[3]
resumed=state is not None
nodes,leaves,fails,stack=solve_any(T,cons,n,log=sys.stderr if len(sys.argv)>2 else None,state=state,ckpt=ck,fails0=fails0,counts0=counts0)
print(os.path.basename(fn)[:-4],'terms',len(T),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'sec',round(time.time()-t0),tag,'resumed' if resumed else '',flush=True)
if fails: pickle.dump(fails,open(fn.replace('.pkl','.fail2'+tag),'wb'))
if not stack and os.path.exists(ck): os.remove(ck)
