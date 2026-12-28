# claim-1 cell re-run with capture: every successful leaf certificate (P, cons, multipliers) and every leaf passed as lattice-empty;
# then independent checks: identity with own arithmetic, multipliers >= 0, rounded rows derived correctly, empty leaves infeasible for lp_solve (integer).
import sys, os, pickle, math, subprocess, re, time
sys.path.insert(0,'/home/user/s44/c2N')
from fractions import Fraction as Fr
import exact2d
from exact2d import *
fn=sys.argv[1]; n=5; t0=time.time()
terms,reg=pickle.load(open(fn,'rb')); T=gterms_to_q(terms,drop=()); cons=reg_to_cons(reg,drop=())
REC=[]; EMP=[]; ROUND=[]
of=exact2d.feas_std; oe=exact2d.cg_empty; orr=exact2d.cg_round
def handel2(P, cs, n):
    keys=[(-1,-1)]+[(-1,i) for i in range(n)]+[(i,j) for i in range(n) for j in range(i,n)]
    cols=[{(-1,-1):Fr(1)}]; lab=[('1',)]
    for a,c in enumerate(cs): cols.append(pform(c)); lab.append(('s',a))
    for i in range(len(cs)):
        for j in range(i,len(cs)): cols.append(pmul_aff(cs[i],cs[j])); lab.append(('ss',i,j))
    C=[[col.get(k,Fr(0)) for k in keys] for col in cols]; rhs=[P.get(k,Fr(0)) for k in keys]
    ok,sol=of(C,rhs)
    if ok: REC.append((dict(P),[tuple(c) for c in cs],{lab[k]:x for k,x in sol.items()}))
    return ok
def emp2(cs,n):
    r=oe(cs,n)
    if r: EMP.append([tuple(c) for c in cs])
    return r
def round2(cs,n):
    r=orr(cs,n); ROUND.append(([tuple(c) for c in cs],[tuple(x) for x in r])); return r
exact2d.handelman=handel2; exact2d.cg_empty=emp2; exact2d.cg_round=round2
nodes,leaves,fails,stack=solve_any(T,cons,n)
print(os.path.basename(fn),'nodes',nodes,'leaves',leaves,'fail',len(fails),'left',len(stack),'certs',len(REC),'empty',len(EMP),'rounded',len(ROUND),'sec',round(time.time()-t0),flush=True)
pickle.dump((REC,EMP,ROUND),open(os.path.basename(fn)+'.cap.pkl','wb'))
