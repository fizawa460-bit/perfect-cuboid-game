# general 4-point degree-p cover counter: types at inf,0,1,lam; writes msolve file
import sys
from collections import Counter
def parse(s): return [int(t) for t in s.split(',')]
p=int(sys.argv[1]); Ti=parse(sys.argv[2]); T0=parse(sys.argv[3]); T1=parse(sys.argv[4]); TL=parse(sys.argv[5]); ch=sys.argv[6]; lam=sys.argv[7]; out=sys.argv[8]
for T in (Ti,T0,T1,TL): assert sum(T)==p
emax=max(Ti); Ti2=list(Ti); Ti2.remove(emax)
vars_=[]; 
def classes(T,name):
    cnt=Counter(T); polys=[]
    for e,n in sorted(cnt.items()):
        cs=[f"{name}{e}_{j}" for j in range(n)]; vars_.extend(cs)
        polys.append((f"(x^{n}+"+"+".join(f"{c}*x^{j}" for j,c in enumerate(cs))+")",e,cs))
    return polys
def prodstr(polys): return "*".join(f"{P}^{e}" for P,e,_ in polys) if polys else "1"
Pi=classes(Ti2,"q"); P0=classes(T0,"a"); P1=classes(T1,"b"); PL=classes(TL,"d")
vars_.append("k")
Q=prodstr(Pi); P="k*"+prodstr(P0); F1="k*"+prodstr(P1); FL="k*"+prodstr(PL)
# translation normalization: the x^(n-1) coeff of the first class poly of the 0-fiber = 0
tr=P0[0][2][-1]
disc=[]
for polys in (Pi,P0,P1,PL):
    for P_,e,cs in polys:
        if len(cs)>=2: disc.append(f"resultant({P_},diff({P_},x),x)")
    for i in range(len(polys)):
        for j in range(i+1,len(polys)): disc.append(f"resultant({polys[i][0]},{polys[j][0]},x)")
zs=[f"z{i}" for i in range(len(disc)+1)]
allv=",".join(vars_+zs)
scr=f'''ring R=({ch}),(x,{allv}),dp; poly Q={Q}; poly P={P};
ideal Eq; matrix Cc; int i;
Cc=coeffs(P-Q-({F1}),x); for(i=1;i<=nrows(Cc);i++){{Eq=Eq+Cc[i,1];}}
Cc=coeffs(P-({lam})*Q-({FL}),x); for(i=1;i<=nrows(Cc);i++){{Eq=Eq+Cc[i,1];}}
Eq=Eq+({tr});
Eq=Eq+({zs[0]}*k-1);
'''
for i,d in enumerate(disc): scr+=f"Eq=Eq+({zs[i+1]}*{d}-1);\n"
scr+=f'''ring S=({ch}),({allv}),dp; ideal Eq=imap(R,Eq); Eq=simplify(Eq,2);
link l=":w {out}"; write(l,"{allv}"); write(l,"{ch}");
for(i=1;i<=size(Eq);i++){{ if(i<size(Eq)){{write(l,string(Eq[i])+",");}} else {{write(l,string(Eq[i]));}} }}
close(l); quit;'''
open('g4.sing','w').write(scr)
import subprocess; subprocess.run(['Singular','-q','g4.sing'],check=True)
print("emax",emax,"nvars",len(vars_)+len(zs))
