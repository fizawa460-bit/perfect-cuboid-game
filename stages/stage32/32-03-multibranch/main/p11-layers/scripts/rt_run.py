"""Collect all legs of a p=11 type (rt.KS) by monodromy loops in root coordinates. Resumable (rt_all.pkl).
Usage: python rt_run.py <hours> <workers> <layer size>"""
import pickle, sys, time, os, random
import multiprocessing as mp_
import rt, rt_prof_loop as L, gen_loop as G
from rt import ZB
def job(a):
    s,seed,amp,nh=a; v=rt.deser(s)
    rr=random.Random(seed)
    use_g=True
    if use_g: segs=G.make_word(rr,segments=True)
    else: lp=L.make_loop(rr,amp,nh)
    for attempt in range(2):
        kw=dict(maxit=1500) if attempt==0 else dict(maxit=2500,hmin=1e-13,ctol=1e-3,hmax=0.05)
        if use_g:
            r=v
            for zf in segs:
                r,it=(rt.track_fast(r,zf) if attempt==0 else rt.track_fast(r,zf,maxit=8000,hmax=0.05,ctol=1e-3,hmin=1e-12))
                if r is None: break
        else:
            r,it=rt.track(v,lp,**kw)
        if r is not None: break
    if r is None: return ('F',s,seed)
    r,ok,_=rt.newton(r,ZB,it=10,tol=1e-60)
    if not ok or min(rt.scales(r))<1e-250: return ('F',s,seed)
    return rt.ser(r)
def sig(v):
    M=rt.M; r=v[:M]; sd=v[M:2*M]; C=1
    for x in sd: C*=x*x
    for x in r: C/=x*x
    C=C.conjugate()
    w=[(C/x.conjugate()).mid() for x in list(sd)+list(r)+list(v[2*M:])]
    w,ok,_=rt.newton(w,ZB,it=10,tol=1e-60)
    return w if ok else None
if __name__=='__main__':
    hours=float(sys.argv[1]); nw=int(sys.argv[2]); TARGET=int(sys.argv[3]) if len(sys.argv)>3 else 1100; t0=time.time(); fn='rt_all.pkl'
    sols=pickle.load(open(fn if os.path.exists(fn) else 'rt_sols.pkl','rb'))
    print('start',len(sols),flush=True)
    rng=random.Random(int(time.time())); tot=0; fails=0; stall=0
    faillist=pickle.load(open('fails.pkl','rb')) if os.path.exists('fails.pkl') else []
    def task():
        keys=list(sols)
        return (sols[rng.choice(keys)],rng.randrange(10**9),rng.choice([0.3,0.7,1.2,2.0,3.0]),rng.choice([1,2,3]))
    # continuous queue: always nw*2 loops in flight, so one slow loop never blocks the rest
    with mp_.Pool(nw) as pool:
        pend=[pool.apply_async(job,(task(),)) for _ in range(nw*2)]
        lastsave=time.time(); lastn=len(sols)
        while time.time()-t0<hours*3600 and len(sols)<TARGET:
            done=[p for p in pend if p.ready()]
            if not done: time.sleep(0.2); continue
            for p in done:
                pend.remove(p); tot+=1
                r=p.get()
                if isinstance(r,tuple):
                    fails+=1; faillist.append(r[1:])
                    pickle.dump(faillist,open('fails.pkl','wb'))
                else:
                    k=rt.key(rt.deser(r))
                    if k in sols: stall+=1
                    else:
                        sols[k]=r; stall=0
                        w=sig(rt.deser(r))
                        if w is not None:
                            kk=rt.key(w)
                            if kk not in sols: sols[kk]=rt.ser(w)
                pend.append(pool.apply_async(job,(task(),)))
            if time.time()-lastsave>120 or len(sols)>=TARGET:
                pickle.dump(sols,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); lastsave=time.time()
                print(f'{int(time.time()-t0)}s legs {len(sols)} loops {tot} fails {fails} stall {stall}',flush=True)
        pool.terminate()
    pickle.dump(sols,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn)
    print('final',len(sols),flush=True)
