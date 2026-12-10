# r-point degree-p cover counter. usage: genr.py p ch Q knorm T0 "T1" "lam:type;lam:type..." out
#  Q: polynomial string (finite part of inf-fiber; x=inf carries the rest), knorm=1 adds k=1
#  T0 at 0 (P=k*classes), T1 at 1 (P-Q=k*classes); extra fibers: type 'S' = (2,1^{p-2}) via double point, else classes
import sys,subprocess
from collections import Counter
p=int(sys.argv[1]); ch=sys.argv[2]; Qs=sys.argv[3]; knorm=sys.argv[4]=='1'
T0=[int(t) for t in sys.argv[5].split(',')]; T1=[int(t) for t in sys.argv[6].split(',')]
extra=[e.split(':') for e in sys.argv[7].split(';')] if sys.argv[7] else []
out=sys.argv[8]; mp=sys.argv[9] if len(sys.argv)>9 else None
V=[]; cnt=[0]
def classes(T,name):
    res=[]
    for e,n in sorted(Counter(T).items()):
        cs=[f"{name}{e}{j}" for j in range(n)]; V.extend(cs)
        res.append(("(x^%d+"%n+"+".join(f"{c}*x^{j}" for j,c in enumerate(cs))+")",e,n))
    return res
pr=lambda C:"*".join(f"{P}^{e}" for P,e,_ in C)
def nd(C):
    t=[]
    for P,e,n in C:
        if n>=2: t.append(f"resultant({P},diff({P},x),x)")
        t.append(f"resultant({P},Q,x)")
    for i in range(len(C)):
        for j in range(i+1,len(C)): t.append(f"resultant({C[i][0]},{C[j][0]},x)")
    return "*".join(t) if t else "1"
C0=classes(T0,"a"); C1=classes(T1,"b")
body=[]; zs=[]
body.append(f"Cc=coeffs(P-Q-k*{pr(C1)},x); for(i=1;i<=nrows(Cc);i++){{Eq=Eq+Cc[i,1];}}")
zs.append(f"k*{nd(C0)}"); zs.append(nd(C1))
ys=[]
for idx,(lam,typ) in enumerate(extra):
    if typ=='S':
        y=f"y{idx}"; V.append(y); ys.append(y)
        body.append(f"F=P-({lam})*Q; Eq=Eq+subst(F,x,{y})+subst(diff(F,x),x,{y});")
    else:
        C=classes([int(t) for t in typ.split(',')],f"d{idx}_")
        body.append(f"Cc=coeffs(P-({lam})*Q-k*{pr(C)},x); for(i=1;i<=nrows(Cc);i++){{Eq=Eq+Cc[i,1];}}")
        zs.append(nd(C))
if ys: zs.append("*".join(f"subst(Q,x,{y})" for y in ys))
V.append("k")
if mp: V.append('a')
Z=[f"z{i}" for i in range(len(zs))]
allv=V+Z
s=f'''ring R=({ch}),(x,{",".join(allv)}),dp; poly Q={Qs}; poly P=k*{pr(C0)}; poly F;
ideal Eq; matrix Cc; int i;
'''+"\n".join(body)+"\n"+"\n".join(f"Eq=Eq+({z}*{e}-1);" for z,e in zip(Z,zs))+("\nEq=Eq+(k-1);" if knorm else "")+(f"\nEq=Eq+({mp});" if mp else "")+f'''
ring S=({ch}),({",".join(allv)}),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w {out}"; write(l,"{",".join(allv)}"); write(l,"{ch}");
for(i=1;i<=size(Eq);i++){{ if(i<size(Eq)){{write(l,string(Eq[i])+",");}} else {{write(l,string(Eq[i]));}} }}
close(l); quit;'''
open(out+'.sing','w').write(s); subprocess.run(['Singular','-q',out+'.sing'],check=True)
