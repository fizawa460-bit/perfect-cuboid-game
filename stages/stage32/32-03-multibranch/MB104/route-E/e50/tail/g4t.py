# inf type (4,2,1) fixed as Q=x^2(x-1) (4-fold pole at x=inf); T0 at 0, T1 at 1, (2,1^5) at lam via double point y
import sys,subprocess
from collections import Counter
p=7; T0=[int(t) for t in sys.argv[1].split(',')]; T1=[int(t) for t in sys.argv[2].split(',')]; ch=sys.argv[3]; lam=sys.argv[4]; out=sys.argv[5]
V=[]
def classes(T,name):
    res=[]
    for e,n in sorted(Counter(T).items()):
        cs=[f"{name}{e}{j}" for j in range(n)]; V.extend(cs)
        res.append(("(x^%d+"%n+"+".join(f"{c}*x^{j}" for j,c in enumerate(cs))+")",e,len(cs)))
    return res
C0=classes(T0,"a"); C1=classes(T1,"b"); V+=["k","y","z1","z2","z3"]
pr=lambda C:"*".join(f"{P}^{e}" for P,e,_ in C)
def nd(C,pts):
    t=[]
    for P,e,n in C:
        if n>=2: t.append(f"resultant({P},diff({P},x),x)")
        for q in pts: t.append(f"subst({P},x,{q})")
    for i in range(len(C)):
        for j in range(i+1,len(C)): t.append(f"resultant({C[i][0]},{C[j][0]},x)")
    return "*".join(t) if t else "1"
s=f'''ring R=({ch}),(x,{",".join(V)}),dp; poly Q=x^2*(x-1); poly P=k*{pr(C0)};
ideal Eq; matrix Cc=coeffs(P-Q-k*{pr(C1)},x); int i; for(i=1;i<=nrows(Cc);i++){{Eq=Eq+Cc[i,1];}}
poly F=P-({lam})*Q; Eq=Eq+subst(F,x,y)+subst(diff(F,x),x,y);
Eq=Eq+(z1*k*{nd(C0,['0','1'])}-1); Eq=Eq+(z2*{nd(C1,['0','1'])}-1); Eq=Eq+(z3*subst(Q,x,y)-1);
ring S=({ch}),({",".join(V)}),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w {out}"; write(l,"{",".join(V)}"); write(l,"{ch}");
for(i=1;i<=size(Eq);i++){{ if(i<size(Eq)){{write(l,string(Eq[i])+",");}} else {{write(l,string(Eq[i]));}} }}
close(l); quit;'''
open('g4t.sing','w').write(s); subprocess.run(['Singular','-q','g4t.sing'],check=True)
