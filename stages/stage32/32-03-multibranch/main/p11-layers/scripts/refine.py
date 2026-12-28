"""Refine every leg to D digits (Newton with doubling precision). Resumable: refined_<D>.pkl.
Usage: python refine.py <digits> <workers>"""
import pickle, sys, os, math
import multiprocessing as mp_
import rt
from rt import ctx, arb, acb
def work(a):
    k,s,digits=a
    ctx.prec=500; v=rt.deser(s); bits=450
    target=int(digits*3.33)+64
    sc=[arb(x) for x in rt.scales(v)]   # local scales (only need rough size)
    while True:
        bits=min(2*bits,target); ctx.prec=bits+64
        tol=arb(2)**(-bits+40); ok=False
        for n in range(6):
            F,J=rt.eqs_J(v,rt.ZB)
            dv=J.solve(rt.acb_mat([[-f] for f in F])); dv=[dv[i,0].mid() for i in range(len(v))]
            v=[(x+d).mid() for x,d in zip(v,dv)]
            e=max(abs(d).mid()/c for d,c in zip(dv,sc))
            if e<tol: ok=True; break
        if not ok: return k,None
        if bits>=target: break
    return k,[(x.real.mid().str(digits,radius=False),x.imag.mid().str(digits,radius=False)) for x in v]
if __name__=='__main__':
    digits=int(sys.argv[1]); nw=int(sys.argv[2]); fn=f'refined_{digits}.pkl'
    src=pickle.load(open('rt_all.pkl','rb'))
    done=pickle.load(open(fn,'rb')) if os.path.exists(fn) else {}
    todo=[(k,s,digits) for k,s in src.items() if k not in done]
    print('todo',len(todo),'done',len(done),flush=True)
    with mp_.Pool(nw) as pool:
        for n,(k,r) in enumerate(pool.imap_unordered(work,todo)):
            if r is None: print('FAIL',flush=True); continue
            done[k]=r
            if n%50==0:
                pickle.dump(done,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); print('refined',len(done),flush=True)
    pickle.dump(done,open(fn+'.tmp','wb')); os.replace(fn+'.tmp',fn); print('final',len(done))
