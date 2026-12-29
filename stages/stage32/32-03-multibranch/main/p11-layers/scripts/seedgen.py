"""Seeds for any p=11 type: start from the 12 CM legs of type (0,0,5,5) (values: 5 at i, 5 at -i)
and move critical values one at a time, along random polygonal paths, to the target values.
usage: python seedgen.py <type e.g. 0415> <n_jobs> <workers>   -> layers/T<type>/rt_all.pkl (root coordinates)"""
import pickle, sys, time, random, os
BASE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(BASE,"layers","T"+os.environ["P11T"]))
import multiprocessing as mp_
import fslide
from fslide import acb, arb, acb_poly
import slide_var as SV
ZETA=[1,-1,1j,-1j]
def plan(T):
    # moves: list of (critical index position among the i-group / -i-group, destination zeta index)
    need=list(T); have={2:5,3:5}; keep={2:min(5,need[2]),3:min(5,need[3])}
    dest=[]
    for j in range(4):
        extra=need[j]-(keep[j] if j in keep else 0)
        dest+=[j]*extra
    src=[2]*(5-keep[2])+[3]*(5-keep[3])
    assert len(src)==len(dest)
    return list(zip(src,dest))
def A(z): return acb(arb(repr(z.real)),arb(repr(z.imag)))
def conv(w,T):
    """y-system (N,D coeffs, 10 crit pts y, values known) -> root coordinates of rt (ACT order)."""
    import rt
    old=fslide.ctx.prec; fslide.ctx.prec=1600
    X=acb_poly([0,1]); M=5
    N=acb_poly(list(w[:M])+[acb(1)]); D=acb_poly(list(w[M:2*M])+[acb(1)]); y=w[2*M:]
    vals=[(y[i]*N(y[i])**2/D(y[i])**2) for i in range(10)]
    grp={j:[] for j in range(4)}
    for i,c in enumerate(vals):
        j=min(range(4),key=lambda j:float(abs(c-A(ZETA[j])).mid())); grp[j].append(i)
    if [len(grp[j]) for j in range(4)]!=list(T): fslide.ctx.prec=old; return None
    r=N.roots(tol=arb(2)**-1200); s=D.roots(tol=arb(2)**-1200); v=list(r)+list(s)
    for j in rt.ACT:
        Aa=acb_poly([1])
        for i in grp[j]: Aa=Aa*(X-y[i])
        L=X*N*N-A(ZETA[j])*D*D
        B,rem=divmod(L,Aa*Aa)
        beta=B.roots(tol=arb(2)**-1200) if B.degree()>1 else [-B[0]/B[1]]
        v+=[y[i] for i in grp[j]]+list(beta)
    fslide.ctx.prec=old
    return [x.mid() for x in v]
def job(a):
    wser,sg,T,seed=a
    import rt
    fslide.ctx.prec=800; rng=random.Random(seed)
    w=SV.rt.deser(wser)
    cur=[fslide.I if s==1 else -fslide.I for s in sg]
    gi={2:[i for i in range(10) if sg[i]==1],3:[i for i in range(10) if sg[i]==-1]}
    for g in gi.values(): rng.shuffle(g)
    mv=plan(T); rng.shuffle(mv)
    for src,dst in mv:
        idx=gi[src].pop()
        pts=[cur[idx]]+[A(rng.choice(SV.WP)) for _ in range(rng.randrange(0,3))]+[A(ZETA[dst])]
        for q in pts[1:]:
            nxt=list(cur); nxt[idx]=q
            w=fslide.track(w,cur,nxt,5,10,maxit=3000)
            if w is None: return None
            cur=nxt
    w,_=fslide.newton(w,cur,5,10,it=12,tol=1e-200)
    try: v=conv(w,T)
    except Exception: return None
    if v is None: return None
    rt.ctx.prec=500
    v,ok,_=rt.newton(v,rt.ZB,it=12,tol=1e-60)
    return rt.ser(v) if ok else None
if __name__=='__main__':
    T=[int(c) for c in sys.argv[1]]; n=int(sys.argv[2]); nw=int(sys.argv[3])
    import rt
    assert rt.KS==T and os.environ['P11T']==sys.argv[1], rt.KS
    base=SV.prep(); os.chdir(f'layers/T{sys.argv[1]}')
    out=pickle.load(open('rt_all.pkl','rb')) if os.path.exists('rt_all.pkl') else {}
    rng=random.Random(int(time.time()))
    tasks=[(b[0],b[2],T,rng.randrange(10**9)) for b in [rng.choice(base) for _ in range(n)]]
    fail=0
    with mp_.Pool(nw) as pool:
        for r in pool.imap_unordered(job,tasks):
            if r is None: fail+=1; continue
            k=rt.key(rt.deser(r))
            if k not in out: out[k]=r
    pickle.dump(out,open('rt_all.pkl','wb')); print('seeds',len(out),'fail',fail)
