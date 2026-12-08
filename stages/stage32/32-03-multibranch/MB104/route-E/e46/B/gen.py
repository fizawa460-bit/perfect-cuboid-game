#!/usr/bin/env python3
"""Generate the two-sided Pell-Abel system (formulation F1) as a Singular script
that writes an msolve input file.
usage: gen.py n g jp jpp [nontriv: 0/1/2] [prime] [out_prefix]
Normalisation: t=inf is a W' point with p_k(inf)=1 (N_k, D_k monic deg n);
t=0 is a C point with p_k(0)=0 (N_k = t*monic); scaling: D_1(0)=1.
Equations (identities in t):
  N_k D_k = t*C'*Om_k*V_k^2        (odd pts over {0,inf}: C + omega_k, double: V_k)
  N_k^2 - D_k^2 = a_k * Wp * Ap_k^2 (Wp monic deg jp-1: finite W' points)
  N_k^2 + D_k^2 = 2 * Wpp * App_k^2 (Wpp monic deg jpp)
nontriv=1: add y-variables sum_j y_j*(coef diff_j) = 1  (p1 != p2)
"""
import sys,os
SIDES=int(os.environ.get('SIDES','2'))
BEZ=int(os.environ.get('BEZ','1'))
NORM=int(os.environ.get('NORM','2'))
n,g,jp,jpp=map(int,sys.argv[1:5])
nontriv=int(sys.argv[5]) if len(sys.argv)>5 else 0
P=int(sys.argv[6]) if len(sys.argv)>6 else 65521
out=sys.argv[7] if len(sys.argv)>7 else f"/tmp/e46/B/sys/s{SIDES}{"b" if BEZ else ""}{"N2" if NORM==2 else ""}_{n}_{g}_{jp}_{jpp}_{nontriv}"
assert jp+jpp==2*g+2 and jp%2==0 and jpp%2==0 and jp>=2 and n>g
V=[]
def mono(name,deg,fixconst=None):
    # monic poly of degree deg in t, returns string
    terms=[f"t^{deg}"]
    for i in range(deg):
        if fixconst is not None and i==0:
            terms.append(str(fixconst)); continue
        v=f"{name}{i}"; V.append(v); terms.append(f"{v}*t^{i}")
    return "("+"+".join(terms)+")"
def gen(name,deg):
    terms=[]
    for i in range(deg+1):
        v=f"{name}{i}"; V.append(v); terms.append(f"{v}*t^{i}")
    return "("+"+".join(terms)+")"
polys={}
for k in range(1,SIDES+1):
    polys[f"N{k}"]="t*"+mono(f"na{k}_",n-1)
    polys[f"D{k}"]=mono(f"da{k}_",n, fixconst=1 if (k==1 and NORM==1) else None)
polys["C"]="t*"+mono("c",2*n-2*g-1)
polys["Wp"]=mono("wp",jp-1) if NORM==1 else "(t-1)*"+mono("wp",jp-2)
polys["Wpp"]=mono("wq",jpp)
for k in range(1,SIDES+1):
    polys[f"Om{k}"]=mono(f"om{k}_",2)
    polys[f"V{k}"]=mono(f"v{k}_",g-1)
    polys[f"Ap{k}"]=mono(f"ap{k}_",n-jp//2)
    polys[f"App{k}"]=mono(f"aq{k}_",n-jpp//2)
    V.append(f"sa{k}")
    if BEZ:
        polys[f"X{k}"]=gen(f"bx{k}_",n-1); polys[f"Y{k}"]=gen(f"by{k}_",n-1)
eqs=[]
for k in range(1,SIDES+1):
    eqs.append(f"N{k}*D{k}-C*Om{k}*V{k}^2")
    eqs.append(f"N{k}^2-D{k}^2-sa{k}*Wp*Ap{k}^2")
    eqs.append(f"N{k}^2+D{k}^2-2*Wpp*App{k}^2")
    if BEZ: eqs.append(f"X{k}*N{k}+Y{k}*D{k}-1")
ny=0
if nontriv==1:
    ny=2*n-1
    for j in range(ny): V.append(f"y{j}")
s=[]
s.append(f'ring R=({P}),(t,{",".join(V)}),dp;')
s.append('option(redSB);')
for kname,val in polys.items(): s.append(f"poly {kname}={val};")
s.append("ideal I;")
s.append("int i; matrix M;")
for e in eqs:
    s.append(f"M=coeffs({e},t); for(i=1;i<=nrows(M);i++){{ if(M[i,1]!=0){{I=I,M[i,1];}} }}")
if nontriv==1:
    # coefficient differences of N1-N2 and D1-D2 (t^1..t^{n-1} of N, t^0..t^{n-1} of D, D1(0)=1 fixed)
    s.append("matrix MN=coeffs(N1-N2,t); matrix MD=coeffs(D1-D2,t); poly L=0; int jj=0;")
    s.append(f"for(i=2;i<=nrows(MN);i++){{ L=L+var({len(V)-ny}+2+jj)*MN[i,1]; jj++; }}")
    s.append(f"for(i=1;i<=nrows(MD);i++){{ if(jj<{ny}){{L=L+var({len(V)-ny}+2+jj)*MD[i,1]; jj++;}} }}")
    s.append("I=I,L-1;")
s.append("I=simplify(I,2);")
s.append(f'ring S=({P}),({",".join(V)}),dp; ideal I=imap(R,I);')
s.append('print("nvars="+string(nvars(S))+" neqs="+string(ncols(I)));')
s.append(f'link l=":w {out}.ms"; write(l,"{",".join(V)}"); write(l,"{P}");')
s.append('for(i=1;i<ncols(I);i++){ write(l,string(I[i])+","); } write(l,string(I[ncols(I)])); close(l);')
s.append(f'write(":w {out}.sing.ideal", "ideal I="+string(I)+";");')
s.append("quit;")
open(out+".sing","w").write("\n".join(s)+"\n")
print(out)
