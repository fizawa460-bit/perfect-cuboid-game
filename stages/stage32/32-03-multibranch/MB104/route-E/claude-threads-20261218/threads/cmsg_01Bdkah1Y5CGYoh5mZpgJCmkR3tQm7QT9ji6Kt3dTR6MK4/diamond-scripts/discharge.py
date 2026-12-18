"""Diamond discharge: outer P-cones y (x5=n4_7) and y' (x7=n4_5) send part of their cluster's surplus to the diamond.
Outputs g_D(s) = max g such that every cluster (after paying transfers) and every diamond (after receiving) average >= g.
Receipts: min over two resolutions, x0.995 (lower bounds)."""
import math, itertools, json, sys, clusters, cases, ctypes_tab
pi=math.pi
def lb(f):  # lower bound from two resolutions
    return 0.995*min(f(1<<14), f(1<<16))
def data(s):
    T={}
    for name,(us,links) in clusters.TYPES.items():
        if name=='diamond': continue
        m=len(links); d={}
        for k in range(1,m+1):
            for S in itertools.combinations(range(m),k):
                d[S]=lb(lambda N: len(S)*clusters.receipt(us,links,S,s,N))
        T[name]=d
    pats={}
    for y in 'CS':
        for zx in 'CS':
            for yp in 'CS':
                for zn in 'CS':
                    for k in range(1,5):
                        for S in itertools.combinations(range(4),k):
                            pats[(y,zx,yp,zn,S)]=lb(lambda N: len(S)*cases.RD(s,y,zx,yp,zn,S,N))
    return T,pats
def nout(name,S):
    if name=='chain1': return 2 if 0 in S else 0
    if name=='triangle': return 1 if S else 0
    m=int(name[5:]); return (0 in S)+((m-1) in S)
def tau(T,name,g):
    v=[(R-len(S)*g)/nout(name,S) for S,R in T[name].items() if nout(name,S)>0]
    return min(v)
def feasible(T,pats,g):
    # clusters: R(S) - |S| g - nout*tau >= 0 holds by def of tau iff tau>=0 and clusters with nout=0 fine
    for name,d in T.items():
        for S,R in d.items():
            if R-len(S)*g < -1e-12: return False, 'cluster '+name
    ta={name:tau(T,name,g) for name in T}
    if min(ta.values())<0: return False,'tau<0'
    # outer-cone options: list of (label for y-slot, allowed (zx,zn) for that side, transfer)
    worst=(math.inf,None)
    tend=min(ta['chain%d'%m] for m in range(2,7))
    # enumerate (y-status, y'-status)
    st=['P1','Pm','Pt','N','Ncone']   # N = smooth, Ncone = non-P cone
    for a in st:
        for b in st:
            cones=[q for q in (a,b) if q!='N']
            # zx,zn allowed sets
            if a!='N' and b!='N':
                if not (a in('P1','Ncone') and b in('P1','Ncone')): continue   # both cones -> both isolated
                Z=[('S','S')]
            else:
                one=[q for q in (a,b) if q!='N']
                if not one: Z=[(u,v) for u in 'CS' for v in 'CS']
                else:
                    q=one[0]
                    if q in('P1',): Z=[('S','S')]
                    elif q=='Ncone': Z=[(u,v) for u in 'CS' for v in 'CS']   # non-P cone in any cluster
                    elif q=='Pm': Z=[('C','S'),('S','C')]
                    else: Z=[('C','C')]
            tr={'P1':ta['chain1'],'Pm':tend,'Pt':ta['triangle'],'N':0.0,'Ncone':0.0}
            lab=lambda q: 'C' if q in('P1','Pm','Pt') else 'S'
            for zx,zn in Z:
                for k in range(1,5):
                    for S in itertools.combinations(range(4),k):
                        val=(pats[(lab(a),zx,lab(b),zn,S)]+tr[a]+tr[b])/len(S)
                        if val<worst[0]: worst=(val,(a,zx,b,zn,S))
    return worst[0]>=g, worst
def gD(T,pats):
    lo,hi=0.5,3.5
    for _ in range(50):
        m=0.5*(lo+hi)
        if feasible(T,pats,m)[0]: lo=m
        else: hi=m
    return lo, feasible(T,pats,lo)[1]
if __name__=='__main__':
    c=1/math.sqrt(1+(pi/clusters.geo.L)**2); r1=math.asinh(c)
    grid=[float(x) for x in sys.argv[1:]] if len(sys.argv)>1 else [1.2+0.05*i for i in range(13)]
    out={}
    for s in grid:
        T,pats=data(s); g,w=gD(T,pats)
        nd=min(R/len(S) for d in T.values() for S,R in d.items())
        out["%.4f"%s]=g
        print("s=%.4f g_D=%.5f  F=%.4f  binding-diamond=%s  min-nondiamond=%.4f"%(s,g,(1-g/pi)*math.exp(c*(s-r1)),w,nd),flush=True)
    json.dump(out,open('gD_%s.json'%('grid' if len(sys.argv)==1 else 'custom'),'w'),indent=0)
