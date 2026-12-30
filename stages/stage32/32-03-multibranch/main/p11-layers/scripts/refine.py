"""Refine every leg to D digits (Newton with doubling precision). Resumable: refined_<D>.pkl.
Usage: python refine.py <digits> <workers>"""
import pickle, sys, os, math
import multiprocessing as mp_
import rt
from rt import ctx, arb, acb
def work(a):
    """Newton with doubling precision: since each level starts from an approximation good to about half
    its precision, ONE step per level suffices (quadratic convergence); the correction size is checked,
    and the final answer is accepted only if the residual is small at full precision."""
    k,s,digits=a
    ctx.prec=500; v=rt.deser(s); bits=450
    target=int(digits*3.33)+64
    sc=[arb(x) for x in rt.scales(v)]
    first=True
    while True:
        bits=min(2*bits,target); ctx.prec=bits+64
        for n in range(3 if first else 1):
            F,J=rt.eqs_J(v,rt.ZB)
            dv=J.solve(rt.acb_mat([[-f] for f in F])); dv=[dv[i,0].mid() for i in range(len(v))]
            v=[(x+d).mid() for x,d in zip(v,dv)]
        e=max(abs(d).mid()/c for d,c in zip(dv,sc))
        # the step at this level must be about the accuracy of the previous level (or smaller)
        if e > arb(2)**(-(bits//2)+60): return k,None
        first=False
        if bits>=target: break
    F,_=rt.eqs_J(v,rt.ZB,needJ=False)
    if max(abs(f).mid() for f in F) > arb(2)**(-target+200): return k,None
    b=-sum(v[5:10])   # keep only b4 (full legs at high precision fill the disk: 33 coordinates x 7000 legs x D digits)
    return k,(b.real.mid().str(digits,radius=False),b.imag.mid().str(digits,radius=False))
if __name__=='__main__':
    digits=int(sys.argv[1]); nw=int(sys.argv[2]); fn=f'b4_{digits}.pkl'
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
