# Per sorted type: total leg classes, small-leg classes (Mon not >= A_n).
# small = imprimitive (legs.c) + primitive with |Mon| < n!/2 (Schreier-Sims on the dumped tuples).
# usage: python3 smalltypes.py n   (reads lineA/logs or ../gg1-check/logs). Output: logs/small_n.tsv
import sys, os, re, glob
from fractions import Fraction
from math import factorial
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(D,'..','gg1-check'))
from ss import schreier_sims
n=int(sys.argv[1])
for L in (os.path.join(D,'logs'),os.path.join(D,'..','gg1-check','logs')):
    if os.path.exists(f'{L}/legs_{n}.log'): break
half=factorial(n)//2
out=[]
cache={}
for line in open(f'{L}/legs_{n}.log'):
    k=re.search(r'k=(\d+)',line).group(1)
    d={m.group(1):Fraction(m.group(2)) for m in re.finditer(r'(\w+)=([\d.]+)',line)}
    cl=d['classes']; imp=d['imprim']; ps=Fraction(0); pf=Fraction(0); orders=set()
    fn=f'{L}/prim_{n}_{k}.txt'
    if os.path.exists(fn):
        for l in open(fn):
            w=l.split(); s12=int(w[1]); cz=int(w[2]); key=tuple(w[3:])
            if key not in cache:
                g=[tuple(int(c,16) for c in x) for x in w[3:]]
                cache[key]=schreier_sims(g,n)[0]
            o=cache[key]
            if o<half: ps+=Fraction(cz,s12); orders.add(o)
            else: pf+=Fraction(cz,s12)
    small=imp+ps
    out.append((k,round(float(cl)),round(float(small)),round(float(imp)),round(float(ps)),sorted(orders)))
with open(os.path.join(D,'logs',f'small_{n}.tsv'),'w') as f:
    f.write('type\tclasses\tsmall\timprim\tprimsmall\tprim_small_orders\n')
    for r in out: f.write('\t'.join(map(str,r))+'\n')
for r in out:
    if r[2]>0: print(n,*r, 'ALL' if r[1]==r[2] else 'some')
