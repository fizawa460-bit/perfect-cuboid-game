#!/usr/bin/env python3
"""Build a Singular script: GB of the one-sided system, then number of distinct points of V(I)
and of its projection to the shared variables (C', W'_rest, W''), via min. polynomials of random linear forms (FGLM).
usage: mkinj.py file.ms out.sing"""
import sys,re,random
f,out=sys.argv[1:3]
L=open(f).read().strip().split("\n")
V=L[0].split(","); P=L[1]; polys=" ".join(L[2:])
shared=[v for v in V if re.match(r"^(c|wp|wq)\d",v)]
random.seed(1)
Ls="+".join(f"{random.randint(1,int(P)-1)}*{v}" for v in shared)
La="+".join(f"{random.randint(1,int(P)-1)}*{v}" for v in V)
s=f"""system("--ticks-per-sec",1000);
ring S=({P}),({",".join(V)},z),dp;
option(redSB);
ideal I={polys};
int t0=rtimer;
proc cnt(poly Lf, ideal I)
{{
  ideal J=std(I+ideal(z-Lf));
  def R0=basering;
  ring T=({P}),({",".join(V)},z),lp;
  ideal K=fglm(R0,J);
  poly u=K[1];
  poly su=u/gcd(u,diff(u,z));
  list r=deg(u),deg(su);
  setring R0;
  return(r);
}}
ideal G=std(I);
print("vdim="+string(vdim(G))+" dim="+string(dim(G))+" t_std_ms="+string(rtimer-t0));
list a=cnt({La},I);
print("all vars: minpoly deg="+string(a[1])+" distinct="+string(a[2]));
list b=cnt({Ls},I);
print("shared:   minpoly deg="+string(b[1])+" distinct="+string(b[2])+" t_total_ms="+string(rtimer-t0));
quit;
"""
open(out,"w").write(s)
