"""Retry failed loops (fails.pkl from rt_run) at higher precision with smaller steps. usage: python retry_fails.py <workers> <bits>"""
import pickle, sys, random, os
import multiprocessing as mp_
import rt, gen_loop as G
def job(a):
    s,seed,bits=a
    rt.ctx.prec=bits
    v=rt.deser(s); rr=random.Random(seed); segs=G.make_word(rr,segments=True)
    r=v
    for zf in segs:
        r,it=rt.track(r,zf,maxit=20000,hmin=1e-25,ctol=1e-3,hmax=0.03)
        if r is None: return None
    r,ok,_=rt.newton(r,rt.ZB,it=12,tol=1e-60)
    return rt.ser(r) if ok else None
if __name__=='__main__':
    import rt_run
    nw=int(sys.argv[1]); bits=int(sys.argv[2])
    fl=pickle.load(open('fails.pkl','rb')); sols=pickle.load(open('rt_all.pkl','rb'))
    print('retrying',len(fl),flush=True); new=0; ok=0
    with mp_.Pool(nw) as pool:
        for r in pool.imap_unordered(job,[(s,seed,bits) for s,seed in fl]):
            if r is None: continue
            ok+=1; k=rt.key(rt.deser(r))
            if k not in sols:
                sols[k]=r; new+=1; print('  NEW',len(sols),flush=True)
                w=rt_run.sig(rt.deser(r))
                if w is not None and rt.key(w) not in sols: sols[rt.key(w)]=rt.ser(w); print('  NEW sigma',len(sols),flush=True)
    pickle.dump(sols,open('rt_all.pkl','wb')); os.remove('fails.pkl')
    print('done ok',ok,'new',new,'legs',len(sols))
