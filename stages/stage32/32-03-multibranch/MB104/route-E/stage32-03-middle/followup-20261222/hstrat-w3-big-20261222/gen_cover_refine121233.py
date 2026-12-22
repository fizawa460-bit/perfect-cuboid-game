#!/usr/bin/env python3
"""Cover-coordinate Newton refinement shards for 121233 bad legs.

Adapted from gen_cover_refine112233.py: branch values per crit point for
type 121233 are ys=[0,1,1,2,3,3,4,4,4,5,5,5] over B=[0,inf,1,-1,i,-i],
i.e. vals=[0,None,None,1,-1,-1,I,I,I,-I,-I,-I].
Reads needed_idx_121233.txt (positions in covers121233_order.npy).
Output shards refine_cover_121233_<shard>.gp writing
refined_cover_121233_<shard>.txt with same format as leg refinement:
idx a2 a1 a0 b2 b1 b0 (re im pairs) log10residual.
NOTE: PARI write() appends; delete old refined_cover_121233_*.txt first.
"""
import sympy as sp, numpy as np, re

needed = [int(x) for x in open('needed_idx_121233.txt').read().split()]
U = np.load('covers121233_sols.npy')
rng = np.random.default_rng(1)
L = rng.normal(size=16) + 1j * rng.normal(size=16)
np.save('L121233.npy', L)
v = sp.symbols('v1:26'); p = v[:8]; q = v[8:16]
fixed = [sp.Rational(31,100)+sp.Rational(17,100)*sp.I,
         sp.Rational(-52,100)+sp.Rational(44,100)*sp.I,
         sp.Rational(13,100)-sp.Rational(61,100)*sp.I]
crit = fixed + list(v[16:25])
vals = [0, None, None, 1, -1, -1, sp.I, sp.I, sp.I, -sp.I, -sp.I, -sp.I]
def poly(co, c): return sum(co[m]*c**m for m in range(8))
def dpoly(co, c): return sum(m*co[m]*c**(m-1) for m in range(1, 8))
eqs = []
for c, val in zip(crit, vals):
    if val is None:
        eqs += [sp.expand(poly(q, c)), sp.expand(dpoly(q, c))]
    else:
        eqs += [sp.expand(poly(p, c)-val*poly(q, c)),
                sp.expand(dpoly(p, c)-val*dpoly(q, c))]
Lr = [sp.nsimplify(complex(z), [sp.I], rational=True, tolerance=1e-15) for z in L]
eqs.append(sp.expand(sum(Lr[m]*v[m] for m in range(16)) - 1))
assert len(eqs) == 25
def gp_expr(e):
    s = str(sp.expand(e))
    for i in range(25, 0, -1):
        s = re.sub(r'\bv' + str(i) + r'\b', f'v[{i}]', s)
    return s.replace('**', '^')
fbody = '; '.join(f'F[{i+1}]={gp_expr(e)}' for i, e in enumerate(eqs))
jbody = '; '.join(f'J[{i+1},{j+1}]={gp_expr(sp.diff(e, v[j]))}'
                  for i, e in enumerate(eqs) for j in range(25))
nshard = 12
for shard in range(nshard):
    idxs = needed[shard::nshard]
    init = ';\n'.join(
        f'init[{k+1}]=[{",".join(f"({z.real:.17g}+{z.imag:.17g}*I)" for z in U[i])}]~'
        for k, i in enumerate(idxs))
    gp = f"""allocatemem(2000000000);
default(realprecision,30);
n=25;
Ffun(v)={{my(F=vector(n)~); {fbody}; F}};
Jfun(v)={{my(J=matrix(n,n)); {jbody}; J}};
init=vector({len(idxs)});
{init};
idxs=[{','.join(str(i) for i in idxs)}];
out=Str("refined_cover_121233_",{shard},".txt");
precs=[30,45,60,90,120,180,240,360,480,720,960,1440,1920,2880,3840,6000];
for(k=1,#idxs, v=init[k]; for(pi=1,#precs, default(realprecision,precs[pi]); v=vector(n,j,precision(v[j],precs[pi]))~; for(it=1,3, F0=Ffun(v); v=v-Jfun(v)^-1*F0)); Fres=Ffun(v); mm=vecmax(abs(Fres)); res=if(mm==0,-9999,log(mm)/log(10)); crit=concat([(0.31+0.17*I),(-0.52+0.44*I),(0.13-0.61*I)]~,v[17..25]); p=v[1..8]; q=v[9..16]; ci=crit[7..9]; cmi=crit[10..12]; s0=-(p[7]-I*q[7])/(p[8]-I*q[8])-2*(ci[1]+ci[2]+ci[3]); s1=-(p[7]+I*q[7])/(p[8]+I*q[8])-2*(cmi[1]+cmi[2]+cmi[3]); Pv=sum(m=1,8,p[m]*s0^(m-1)); Qv=sum(m=1,8,q[m]*s0^(m-1)); Pd=sum(m=2,8,(m-1)*p[m]*s0^(m-2)); Qd=sum(m=2,8,(m-1)*q[m]*s0^(m-2)); dw=(Pd*Qv-Pv*Qd)/Qv^2; r0=prod(j=1,3,(ci[j]-s0)/(ci[j]-s1))/prod(j=1,3,(cmi[j]-s0)/(cmi[j]-s1)); kk=(s0-s1)*(-I/2)*dw/r0^2; xr=vector(3,j,kk*(ci[j]-s0)/(ci[j]-s1)); yr=vector(3,j,kk*(cmi[j]-s0)/(cmi[j]-s1)); a2=-(xr[1]+xr[2]+xr[3]); a1=xr[1]*xr[2]+xr[1]*xr[3]+xr[2]*xr[3]; a0=-xr[1]*xr[2]*xr[3]; b2=-(yr[1]+yr[2]+yr[3]); b1=yr[1]*yr[2]+yr[1]*yr[3]+yr[2]*yr[3]; b0=-yr[1]*yr[2]*yr[3]; write(out, idxs[k], " ", real(a2), " ", imag(a2), " ", real(a1), " ", imag(a1), " ", real(a0), " ", imag(a0), " ", real(b2), " ", imag(b2), " ", real(b1), " ", imag(b1), " ", real(b0), " ", imag(b0), " ", res); print("leg ",idxs[k]," res ",res));
print("shard done");
"""
    open(f'refine_cover_121233_{shard}.gp', 'w').write(gp)
print('needed', len(needed), 'shards written')
