# like genr but inf-fiber via unknown classes: Q = classes(Tinf minus one point of max mult e at x=inf), k=1, translation: first class poly of 0-fiber subleading=0
import sys,subprocess
from collections import Counter
p=int(sys.argv[1]); ch=sys.argv[2]; Ti=[int(t) for t in sys.argv[3].split(',')]
T0=[int(t) for t in sys.argv[4].split(',')]; extra=[e.split(':') for e in sys.argv[5].split(';')]; out=sys.argv[6]; mp=sys.argv[7] if len(sys.argv)>7 else None
V=[]
def classes(T,name):
    res=[]
    for e,n in sorted(Counter(T).items()):
        cs=[f"{name}{e}{j}" for j in range(n)]; V.extend(cs)
        res.append(("(x^%d+"%n+"+".join(f"{c}*x^{j}" for j,c in enumerate(cs))+")",e,n,cs))
    return res
pr=lambda C:"*".join(f"{c[0]}^{c[1]}" for c in C) if C else "1"
def nd(C,withQ=True):
    t=[]
    for c in C:
        if c[2]>=2: t.append(f"resultant({c[0]},diff({c[0]},x),x)")
        if withQ: t.append(f"resultant({c[0]},Q,x)")
    for i in range(len(C)):
        for j in range(i+1,len(C)): t.append(f"resultant({C[i][0]},{C[j][0]},x)")
    return "*".join(t) if t else "1"
e=max(Ti); Ti2=list(Ti); Ti2.remove(e)
CQ=classes(Ti2,"q"); C0=classes(T0,"a")
tr=C0[0][3][-1]  # subleading coeff of first class poly
body=[]; zs=[nd(CQ,False), nd(C0)]; ys=[]
for idx,(lam,typ) in enumerate(extra):
    if typ=='S':
        y=f"y{idx}"; V.append(y); ys.append(y)
        body.append(f"F=P-({lam})*Q; Eq=Eq+subst(F,x,{y})+subst(diff(F,x),x,{y});")
    else:
        C=classes([int(t) for t in typ.split(',')],f"d{idx}_")
        body.append(f"Cc=coeffs(P-({lam})*Q-{pr(C)},x); for(i=1;i<=nrows(Cc);i++){{Eq=Eq+Cc[i,1];}}")
        zs.append(nd(C))
if ys: zs.append("*".join(f"subst(Q,x,{y})" for y in ys))
if mp: V.append('a')
Z=[f"z{i}" for i in range(len(zs))]; allv=V+Z
s=f'''ring R=({ch}),(x,{",".join(allv)}),dp; poly Q={pr(CQ)}; poly P={pr(C0)}; poly F;
ideal Eq; matrix Cc; int i;
'''+"\n".join(body)+"\n"+"\n".join(f"Eq=Eq+({z}*{ex}-1);" for z,ex in zip(Z,zs))+f"\nEq=Eq+({tr});"+(f"\nEq=Eq+({mp});" if mp else "")+f'''
ring S=({ch}),({",".join(allv)}),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w {out}"; write(l,"{",".join(allv)}"); write(l,"{ch}");
for(i=1;i<=size(Eq);i++){{ if(i<size(Eq)){{write(l,string(Eq[i])+",");}} else {{write(l,string(Eq[i]));}} }}
close(l); quit;'''
open(out+'.sing','w').write(s); subprocess.run(['Singular','-q',out+'.sing'],check=True)
print("mult",e)
