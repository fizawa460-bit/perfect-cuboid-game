"""Seeds for a target type by moving ONE critical value of legs of an existing layer (layers/T<src>/rt_all.pkl).
usage: P11T=<target> python seed_from.py <src type> <target type> <from zeta index> <to zeta index> <n_jobs> <workers>
zeta index: 0:1 1:-1 2:i 3:-i"""
import pickle, sys, time, random, os
BASE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(BASE,"layers","T"+os.environ["P11T"]))
import multiprocessing as mp_
import fslide
from fslide import acb, arb, acb_poly
import seedgen as SG, slide_var as SV
ZETA=[1,-1,1j,-1j]
def to_y(vs,src):
    """root coordinates of a src-type leg -> y-system vector and the 10 critical values"""
    v=[acb(arb(a),arb(b)) for a,b in vs]
    r=v[:5]; s=v[5:10]; N=acb_poly.from_roots(r); D=acb_poly.from_roots(s)
    act=[j for j in range(4) if src[j]>0]; o=10; y=[]; c=[]
    for j in act:
        k=src[j]; y+=v[o:o+k]; c+=[SG.A(ZETA[j])]*k; o+=11-k
    return [N[i] for i in range(5)]+[D[i] for i in range(5)]+y, c
def job(a):
    vs,src,tgt,fz,tz,seed=a
    import rt
    fslide.ctx.prec=800; rng=random.Random(seed)
    w,cur=to_y(vs,src)
    cand=[i for i in range(10) if abs(complex(float(cur[i].real.mid()),float(cur[i].imag.mid()))-ZETA[fz])<1e-9]
    idx=rng.choice(cand)
    pts=[SG.A(rng.choice(SV.WP)) for _ in range(rng.randrange(0,3))]+[SG.A(ZETA[tz])]
    w=[x.mid() for x in w]
    w,ok=fslide.newton(w,cur,5,10,it=8,tol=1e-100)
    if not ok: return None
    for q in pts:
        nxt=list(cur); nxt[idx]=q
        w=fslide.track(w,cur,nxt,5,10,maxit=3000)
        if w is None: return None
        cur=nxt
    w,_=fslide.newton(w,cur,5,10,it=12,tol=1e-200)
    try: v=SG.conv(w,tgt)
    except Exception: return None
    if v is None: return None
    rt.ctx.prec=500
    v,ok,_=rt.newton(v,rt.ZB,it=12,tol=1e-60)
    return rt.ser(v) if ok else None
if __name__=='__main__':
    src=[int(c) for c in sys.argv[1]]; tgt=[int(c) for c in sys.argv[2]]; fz=int(sys.argv[3]); tz=int(sys.argv[4]); n=int(sys.argv[5]); nw=int(sys.argv[6])
    import rt; assert rt.KS==tgt
    legs=list(pickle.load(open(os.path.join(BASE,'layers','T'+sys.argv[1],'rt_all.pkl'),'rb')).values())
    os.chdir(os.path.join(BASE,'layers','T'+sys.argv[2]))
    out=pickle.load(open('rt_all.pkl','rb')) if os.path.exists('rt_all.pkl') else {}
    rng=random.Random(int(time.time()))
    tasks=[(rng.choice(legs),src,tgt,fz,tz,rng.randrange(10**9)) for _ in range(n)]
    fail=0
    with mp_.Pool(nw) as pool:
        for r in pool.imap_unordered(job,tasks):
            if r is None: fail+=1; continue
            k=rt.key(rt.deser(r))
            if k not in out: out[k]=r
    pickle.dump(out,open('rt_all.pkl','wb')); print('seeds',len(out),'fail',fail)
