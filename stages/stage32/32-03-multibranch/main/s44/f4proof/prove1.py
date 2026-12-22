import pickle, sys, itertools
from fractions import Fraction as Fr
from lp import lp_min
D=pickle.load(open('disj.pkl','rb'))
# x=(sig,tau,c1,c2); P=(2sig,2tau); START evaluated at P+(1,1)
def comp(f,shift):
    # f over (s,t,c1,c2,1) -> over (sig,tau,c1,c2,1)
    return (f[0]*2,f[1]*2,f[2],f[3],f[4]+(f[0]+f[1])*shift)
terms=[]; skipped=0
def mk(o):
    sh=0 if o['kind']=='END' else 1
    conds=[]
    for c in o['cons']:
        g=comp(c,sh)
        if any(Fr(x).denominator!=1 for x in g): return None
        g=tuple(int(x) for x in g)
        conds.append(g[:4]+(g[4]+1,)); conds.append(tuple(-x for x in g[:4])+(-g[4]+1,))
    if not o['free']:
        for e,f,cf in o['ys']:
            g=comp(f,sh)
            if any(Fr(x).denominator!=1 for x in g): return None
            need=2 if e in o['ge2'] else 1
            conds.append(tuple(int(x) for x in g[:4])+(int(g[4])-(need-1),))
        return conds
    kv=o['free'][0]; nk=2 if kv in o['ge2'] else 1
    L=[(0,0,0,0,nk)]; U=[]; U2=[]
    for e,f,cf in o['ys']:
        g=comp(f,sh); a=cf[0]
        if any(Fr(x).denominator!=1 for x in g): return None
        g=tuple(int(x) for x in g); n=2 if e in o['ge2'] else 1
        if a==0: conds.append(g[:4]+(g[4]-(n-1),))
        elif a==1: U.append(g[:4]+(g[4]-n,))          # k <= g-n
        elif a==-1: L.append(tuple(-x for x in g[:4])+(n-g[4],))   # k >= n-g
        elif a==2: U2.append(g[:4]+(g[4]-n,))         # 2k <= g-n
        else: raise Exception(a)
    sub=lambda p,q,mp=1,mq=1: tuple(mq*y-mp*x for x,y in zip(p,q))  # mq*q - mp*p
    for l in L:
        for u in U:
            d=sub(l,u); conds.append(d[:4]+(d[4]+1,))       # u-l>=0
        for u in U2:
            d=sub(l,u,2,1); conds.append(d[:4]+(d[4]+1,))   # u2-2l>=0
    return conds
for k,o in enumerate(D):
    conds=mk(o)
    if conds is None: skipped+=1; continue
    if o['kind']=='END':
        w=-o['w'] if not o['free'] else -10**9
    else: w=o['w']
    terms.append((k,w,conds))
print("terms",len(terms),"skipped(non-integral)",skipped,file=sys.stderr)
# check ge2 on fixed vars? ge2 edges are pivot vars here (no free) - handled above
def lp_g(node,g,sense):
    # min (sense=+1) or max of g over node; node list of (a,b): a.x<=b
    A=[a for a,b in node]; b=[bb for a,bb in node]
    c=[sense*x for x in g[:4]]
    st,v=lp_min(c,A,b)
    if st=='opt': return sense*v+g[4]
    return st
def feasible(node):
    st,v=lp_min([0,0,0,0],[a for a,b in node],[b for a,b in node]); return st!='inf'
def ge1(g): return (tuple(-x for x in g[:4]), g[4]-1)     # g>=1  <=> -g_lin <= g0-1
def le0(g): return (tuple(g[:4]), -g[4])                 # g<=0  <=> g_lin <= -g0
stats={'leaves':0,'nodes':0}
bad=[]
def solve(node, active, undecided):
    stats['nodes']+=1
    # active: sum of decided weights ; undecided: list of (w,conds)
    newund=[]
    for (w,conds) in undecided:
        # feasibility of term
        if not feasible(node+[ge1(g) for g in conds]): continue
        notimpl=[g for g in conds if not (lambda r: r!='unb' and r!='inf' and r>=1)(lp_g(node,g,1))]
        if not notimpl: active+=w; continue
        newund.append((w,conds,notimpl))
    lower=active+sum(w for w,_,_ in newund if w<0)
    if lower>=0: stats['leaves']+=1; return
    if not newund:
        bad.append((node,active)); return
    # branch on a condition from the heaviest negative undecided term, else any
    newund.sort(key=lambda z:z[0])
    g=newund[0][2][0]
    und=[(w,c) for w,c,_ in newund]
    for cons in (ge1(g),le0(g)):
        n2=node+[cons]
        if feasible(n2): solve(n2,active,und)
dom=[((-1,0,0,0),0),((0,-1,0,0),0),((0,0,-1,0),-1),((0,0,0,-1),-1)]
walls=[(1,1,1,-1,1),(1,1,-1,1,1),(1,1,-1,-1,1)]   # sig+tau -(c2-c1-1) etc as forms h (h==0 on wall)
regions=[]
regions.append(dom+[((1,0,0,0),0)])          # sig=0 (with sig>=0)
regions.append(dom+[((0,1,0,0),0)])          # tau=0
for signs in itertools.product((1,-1),repeat=3):
    R=dom+[((-1,0,0,0),-1),((0,-1,0,0),-1)]
    for h,sg in zip(walls,signs):
        R.append(ge1(h) if sg>0 else le0(h[:4]+(h[4]+1,)))
    regions.append(R)
U=[(w,c) for k,w,c in terms]
for i,R in enumerate(regions):
    if not feasible(R): continue
    solve(R,0,U)
    print("region",i,"nodes",stats['nodes'],"leaves",stats['leaves'],"bad",len(bad),flush=True)
print("BAD leaves:",len(bad))
for node,a in bad[:10]: print(a,node)
