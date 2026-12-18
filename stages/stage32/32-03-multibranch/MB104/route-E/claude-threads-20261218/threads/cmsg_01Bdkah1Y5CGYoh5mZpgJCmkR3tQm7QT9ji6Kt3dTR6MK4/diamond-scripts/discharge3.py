"""Diamond discharge v3 (see sub-diamond.md §2).  Facts used (a>=3):
 (F1) a smooth vertex is a bigon endpoint of <=1 diamond; diamond members are adjacent only to their own endpoints.
 (F3) if y is P and y' is not a cone, y's cluster is chain1 or chain2 {y,zx} / {y,zn} (x's link: y,zx,y' with y' smooth).
 (F2) every cone in an endpoint's outer slots {5,6,7} is a chain END (chain_m, m=1..6; chain1 = isolated cone);
      y=x5=n4_7, y'=x7=n4_5 both cones => both isolated, zx=x6, zn=n4_6 smooth;  y cone, y' not => zn (resp. zx) smooth
      unless it is y's chain neighbour; zx, zn never both cones with y.
 Rule: each endpoint u of D asks every cluster T with a P-member in u's outer slots for tau_T(S) = (R_T(S)-|S|g)/4;
 T has <=4 smooth neighbours (<=2 that can be endpoints if T=chain_m, m>=4), so it is asked <=NREQ times and keeps average >= g."""
import math, itertools, json, sys, clusters
from discharge import data
pi=math.pi
NREQ={1:4,2:4,3:4,4:2,5:2,6:2}   # (F4) a sandwich vertex v,w of chain_m has m+1 chain-side faces, so it is no bigon endpoint if m>=4
def tau_end(T,g):
    v=[]
    for m in range(1,7):
        for S,R in T['chain%d'%m].items():
            if 0 in S or (m-1) in S: v.append((R-len(S)*g)/NREQ[m])
    return min(v)
def tau_1(T,g): return (T['chain1'][(0,)]-g)/4
def tau_2(T,g): return min((R-len(S)*g)/4 for S,R in T['chain2'].items())   # Bm: y's chain is exactly chain2 (F3)
def configs(T,g):
    t1=tau_1(T,g); te=tau_end(T,g); t2=tau_2(T,g)
    yield ('C','S','C','S'), 4*t1, 'A: y,yp isolated P'
    yield ('C','S','S','S'), 2*t1, 'B1: y isolated P, yp not P'
    yield ('C','C','S','S'), 2*t2, 'Bm: y P end of chain2, nbr zx'
    yield ('C','S','S','C'), 2*t2, 'Bm: y P end of chain2, nbr zn'
    for zx in 'CS':
        for zn in 'CS':
            yield ('S',zx,'S',zn), te*((zx=='C')+(zn=='C')), 'C: y,yp not P'
def mirror(p): y,zx,yp,zn=p; return (yp,zn,y,zx)
def feasible(T,pats,g):
    for d in T.values():
        for S,R in d.items():
            if R-len(S)*g<-1e-12: return False,'cluster'
    if min(tau_1(T,g),tau_end(T,g),tau_2(T,g))<0: return False,'tau<0'
    worst=(math.inf,None)
    for p,pay,lab in configs(T,g):
        for q in (p,mirror(p)):
            for k in range(1,5):
                for S in itertools.combinations(range(4),k):
                    v=(pats[q+(S,)]+pay)/len(S)
                    if v<worst[0]: worst=(v,(lab,q,S))
    return worst[0]>=g,worst
def gD(T,pats):
    lo,hi=0.5,3.5
    for _ in range(50):
        m=0.5*(lo+hi)
        if feasible(T,pats,m)[0]: lo=m
        else: hi=m
    return lo,feasible(T,pats,lo)[1]
if __name__=='__main__':
    c=1/math.sqrt(1+(pi/clusters.geo.L)**2); r1=math.asinh(c)
    grid=[float(x) for x in sys.argv[2:]]; out={}
    for s in grid:
        T,pats=data(s); g,w=gD(T,pats)
        nd=min(R/len(S) for d in T.values() for S,R in d.items())
        out["%.4f"%s]=g
        print("s=%.4f g=%.5f F=%.4f | binding %.5f %s | min nondiamond avg %.4f | tau1 %.4f tau_end %.4f"%(
            s,g,(1-g/pi)*math.exp(c*(s-r1)),w[0],w[1],nd,tau_1(T,g),tau_end(T,g)),flush=True)
    json.dump(out,open(sys.argv[1],'w'),indent=0)
