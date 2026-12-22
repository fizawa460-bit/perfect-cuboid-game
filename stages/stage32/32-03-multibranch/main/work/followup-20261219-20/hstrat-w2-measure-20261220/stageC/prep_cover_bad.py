#!/usr/bin/env python3
"""Cover-coordinate refinement shards for bad legs (res > -4000) in
refined_all674, using our system (fixed crit, recovered L, standard ys)."""
import glob
import numpy as np
import sympy as sp
from twist_hunt import load_system, Bvals
from mono_own import theta_of, to_system

S,U,L=load_system('mono_sols_111333_polished.npy')
found=np.load('regroup_new_sols.npy')
sols=[]; thetas=[]
for UU in [U,found]:
    for u in UU:
        th=theta_of(S,u)
        if th is not None:
            sols.append(u); thetas.append(th[1])
keep=[]
for i,v in enumerate(thetas):
    if all(abs(v-thetas[k])>1e-6 for k in keep): keep.append(i)
sols=[sols[i] for i in keep]
print('representatives',len(sols))
rows={}
for f in sorted(glob.glob('refined_all674_*.txt')):
    for ln in open(f):
        t=ln.split(); rows[int(t[0])]=t[1:]
bad=[i for i in rows if float(rows[i][-1][:20])>-4000]
bad.sort()
print('bad',len(bad),bad)
# convert bad sols to standard assignment
conv={}
for i in bad:
    u=sols[i]
    p,q,c=S.unpack(u[None]); p,q,c=p[0],q[0],c[0]
    vals=np.polyval(p[::-1],c)/np.polyval(q[::-1],c)
    assign=[]
    for v in vals:
        d=[abs(v-b) if np.isfinite(b) else 1/max(abs(v),1e-30) for b in Bvals]
        assign.append(int(np.argmin(d)))
    uu=to_system(u,np.array(assign),c,S)
    print(i,'assign',assign,'converted',uu is not None)
    conv[i]=uu if uu is not None else u
# equations
v=sp.symbols('v1:26')
p=list(v[:8]); q=list(v[8:16])
crit=[sp.nsimplify(z, rational=False) for z in S.fixed]+list(v[16:25])
# use decimal strings for fixed to avoid nsimplify issues: rebuild with Float
crit=[complex(z) for z in S.fixed]+list(v[16:25])
def poly(co,x):
    return sum(co[k]*x**k for k in range(8))
def dpoly(co,x):
    return sum(k*co[k]*x**(k-1) for k in range(1,8))
BP=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
eqs=[]
for k,y in enumerate(S.ys):
    y0,y1=BP[y]
    eqs.append(y1*poly(p,crit[k])-y0*poly(q,crit[k]))
    eqs.append(y1*dpoly(p,crit[k])-y0*dpoly(q,crit[k]))
eqs.append(sum(complex(L[k])*v[k] for k in range(16))-1)
assert len(eqs)==25
def gp_expr(e):
    s=str(sp.expand(e))
    import re
    for i,var in sorted(enumerate(v),key=lambda t:-len(str(t[1]))):
        s=re.sub(r'\b'+re.escape(str(var))+r'\b',f'v[{i+1}]',s)
    return s.replace('**','^')
fbody='; '.join(f'F[{i+1}]={gp_expr(e)}' for i,e in enumerate(eqs))
jbody='; '.join(f'J[{i+1},{j+1}]={gp_expr(sp.diff(e,v[j]))}'
                for i,e in enumerate(eqs) for j in range(25))
NSHARD=10
for shard in range(NSHARD):
    idxs=bad[shard::NSHARD]
    init=';\n'.join(
        f'init[{k+1}]=['+','.join(f'({z.real:.17g}+{z.imag:.17g}*I)' for z in conv[i])+']~'
        for k,i in enumerate(idxs))
    fixed_str=','.join(f'({z.real:.17g}+{z.imag:.17g}*I)' for z in S.fixed)
    gp=f"""allocatemem(2000000000);
default(realprecision,30);
n=25;
Ffun(v)={{my(F=vector(n)~); {fbody}; F}};
Jfun(v)={{my(J=matrix(n,n)); {jbody}; J}};
init=vector({len(idxs)});
{init};
idxs=[{",".join(str(i) for i in idxs)}];
out=Str("refined_cover_all674_",{shard},".txt");
precs=[30,45,60,90,120,180,240,360,480,720,960,1440,1920,2880,3840,4500];
for(k=1,#idxs, v=init[k]; for(pi=1,#precs, default(realprecision,precs[pi]); v=vector(n,j,precision(v[j],precs[pi]))~; for(it=1,3, F0=Ffun(v); v=v-Jfun(v)^-1*F0)); Fres=Ffun(v); mm=vecmax(abs(Fres)); res=if(mm==0,-9999,log(mm)/log(10)); crit=concat([{fixed_str}]~,v[17..25]); p=v[1..8]; q=v[9..16]; ci=crit[7..9]; cmi=crit[10..12]; s0=-(p[7]-I*q[7])/(p[8]-I*q[8])-2*(ci[1]+ci[2]+ci[3]); s1=-(p[7]+I*q[7])/(p[8]+I*q[8])-2*(cmi[1]+cmi[2]+cmi[3]); Pv=sum(m=1,8,p[m]*s0^(m-1)); Qv=sum(m=1,8,q[m]*s0^(m-1)); Pd=sum(m=2,8,(m-1)*p[m]*s0^(m-2)); Qd=sum(m=2,8,(m-1)*q[m]*s0^(m-2)); dw=(Pd*Qv-Pv*Qd)/Qv^2; kk=(s0-s1)*(-I/2)*dw; xr=vector(3,j,kk*(ci[j]-s0)/(ci[j]-s1)); yr=vector(3,j,kk*(cmi[j]-s0)/(cmi[j]-s1)); a2=-(xr[1]+xr[2]+xr[3]); a1=xr[1]*xr[2]+xr[1]*xr[3]+xr[2]*xr[3]; a0=-xr[1]*xr[2]*xr[3]; b0=-yr[1]*yr[2]*yr[3]; write(out, idxs[k], " ", real(a2), " ", imag(a2), " ", real(a1), " ", imag(a1), " ", real(a0), " ", imag(a0), " ", real(b0), " ", imag(b0), " ", res); print("leg ",idxs[k]," res ",res));
print("shard {shard} done");
"""
    open(f'refine_cover_all674_{shard}.gp','w').write(gp)
print('shards written')
