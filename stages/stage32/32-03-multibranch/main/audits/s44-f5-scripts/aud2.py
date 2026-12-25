# audit 2: capture leaf certificates (P, leaf constraints, multipliers) from a run of the exact checker;
# then (i) check each identity independently (exported for Wolfram), (ii) check P(q) at integer points of the leaf
# against an independent pointwise count (count at the point, and fev2 for corner/(b)).
import sys, os, pickle, random, json, subprocess, re
sys.path.insert(0,'/home/user/s44/c2N'); sys.path.insert(0,'/home/user/s44/audit')
from fractions import Fraction as Fr
import exact2d
from exact2d import *
from buildT import build_T
fn=sys.argv[1]; NS=int(sys.argv[2]); random.seed(7)
REC=[]
orig_feas_std=exact2d.feas_std
def handel2(P, cons, n):
    keys=[(-1,-1)]+[(-1,i) for i in range(n)]+[(i,j) for i in range(n) for j in range(i,n)]
    cols=[{(-1,-1):Fr(1)}]; lab=[('1',)]
    for a,c in enumerate(cons): cols.append(pform(c)); lab.append(('s',a))
    for i in range(len(cons)):
        for j in range(i,len(cons)): cols.append(pmul_aff(cons[i],cons[j])); lab.append(('ss',i,j))
    C=[[col.get(k,Fr(0)) for k in keys] for col in cols]; rhs=[P.get(k,Fr(0)) for k in keys]
    ok,sol=orig_feas_std(C,rhs)
    if ok: REC.append((P,list(cons),{lab[k]:x for k,x in sol.items()}))
    return ok
T,cons=build_T(fn); n=4
exact2d.handelman=handel2
nodes,leaves,fails,stack=solve_any([(mu,2,r) for mu,r in T],cons,n)
print('leaves',leaves,'fails',len(fails),'records',len(REC))
samp=random.sample(REC,min(NS,len(REC)))
pickle.dump(samp,open(fn.split('/')[-1]+'.cert.pkl','wb'))
# Wolfram export: variables q0..q3
def aff(g): return '+'.join(f'({Fr(g[i])})*q{i}' for i in range(n))+f'+({Fr(g[n])})'
def poly(P):
    t=[]
    for (i,j),v in P.items():
        m='1' if i<0 and j<0 else (f'q{j}' if i<0 else f'q{i}*q{j}')
        t.append(f'({Fr(v)})*{m}')
    return '+'.join(t) if t else '0'
lines=[]
for P,cs,sol in samp:
    terms=[]
    for k,x in sol.items():
        if k[0]=='1': terms.append(f'({x})')
        elif k[0]=='s': terms.append(f'({x})*({aff(cs[k[1]])})')
        else: terms.append(f'({x})*({aff(cs[k[1]])})*({aff(cs[k[2]])})')
    neg=any(x<0 for x in sol.values())
    lines.append(f'Expand[({poly(P)})-({"+".join(terms) if terms else "0"})]==0 && {str(not neg)}')
open(fn.split('/')[-1]+'.wl','w').write('{'+',\n'.join(lines)+'}')
print('exported',len(lines))
