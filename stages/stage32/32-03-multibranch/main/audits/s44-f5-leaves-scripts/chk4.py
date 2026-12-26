# independent checker for aud4 captures (no exact2d code)
import sys,pickle,math,subprocess,re
from fractions import Fraction as Fr
REC,EMP,ROUND=pickle.load(open(sys.argv[1],'rb')); n=int(sys.argv[2]) if len(sys.argv)>2 else 5
def lin(a):
    d={():Fr(a[n])}
    for i in range(n):
        if a[i]!=0: d[(i,)]=Fr(a[i])
    return d
def mul(a,b):
    R={}
    for i in range(n+1):
        for j in range(n+1):
            if a[i]==0 or b[j]==0: continue
            k=tuple(sorted(x for x in (i,j) if x<n)); R[k]=R.get(k,0)+Fr(a[i])*Fr(b[j])
    return R
bad=0; negm=0
for P,cs,sol in REC:
    R={}
    for k,x in sol.items():
        if x<0: negm+=1
        t={():Fr(1)} if k[0]=='1' else (lin(cs[k[1]]) if k[0]=='s' else mul(cs[k[1]],cs[k[2]]))
        for m,v in t.items(): R[m]=R.get(m,0)+x*v
    Q={}
    for (i,j),v in P.items():
        k=tuple(sorted(x for x in (i,j) if x>=0)); Q[k]=Q.get(k,0)+Fr(v)
    if any(R.get(m,0)!=Q.get(m,0) for m in set(R)|set(Q)): bad+=1
# rounding: each rounded row = some original row scaled to primitive integers with floored constant
rbad=0
for orig,rd in ROUND:
    allowed=set()
    for g in orig:
        den=1
        for x in g: den=den*Fr(x).denominator//math.gcd(den,Fr(x).denominator)
        a=[int(Fr(x)*den) for x in g[:n]]; b=Fr(g[n])*den; gg=0
        for v in a: gg=math.gcd(gg,abs(v))
        if gg: allowed.add(tuple(v//gg for v in a)+(math.floor(b/gg),))
    for r in rd:
        if tuple(int(x) for x in r) not in allowed: rbad+=1
# empty leaves: integer infeasible per lp_solve (independent code, floating point; cross-check only)
ebad=0
for cs in EMP:
    L=["max: 0;"]+[f"R{a}: "+" + ".join(f"{float(Fr(r[i])):.15g} q{i}" for i in range(n))+f" >= {float(-Fr(r[n])):.15g};" for a,r in enumerate(cs)]
    L+=[f"q{i} >= -1e6;" for i in range(n)]+["int "+",".join(f"q{i}" for i in range(n))+";"]
    o=subprocess.run(['lp_solve','-S1'],input="\n".join(L)+"\n",capture_output=True,text=True,timeout=120)
    if o.returncode!=2: ebad+=1   # 2 = INFEASIBLE
print(sys.argv[1],'certificates',len(REC),'identity mismatches',bad,'negative multipliers',negm,'| rounded rows not derivable',rbad,'| empty leaves',len(EMP),'with integer points per lp_solve',ebad)
