#!/usr/bin/env python3
"""Cover-coordinate refinement shards for bad legs, no sympy."""
import glob
import numpy as np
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
bad=sorted(i for i in rows if float(rows[i][-1][:20])>-4000)
print('bad',len(bad),bad)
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

def cs(z):
    return f'({z.real:.17g}+{z.imag:.17g}*I)'
BP=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
# F and J entries as strings, 25x25
F=[None]*25
J=[[ '0']*25 for _ in range(25)]
row=0
for k,y in enumerate(S.ys):
    y0,y1=BP[y]
    if k<3:
        c=S.fixed[k]
        # value eq
        terms=[]
        for m in range(8):
            coef=y1*c**m
            if coef!=0: terms.append(f'{cs(coef)}*v[{m+1}]')
            coef=-y0*c**m
            if coef!=0: terms.append(f'{cs(coef)}*v[{m+9}]')
        F[row]='+'.join(terms)
        for m in range(8):
            J[row][m]=cs(y1*c**m); J[row][m+8]=cs(-y0*c**m)
        row+=1
        terms=[]
        for m in range(1,8):
            coef=y1*m*c**(m-1)
            if coef!=0: terms.append(f'{cs(coef)}*v[{m+1}]')
            coef=-y0*m*c**(m-1)
            if coef!=0: terms.append(f'{cs(coef)}*v[{m+9}]')
        F[row]='+'.join(terms)
        for m in range(1,8):
            J[row][m]=cs(y1*m*c**(m-1)); J[row][m+8]=cs(-y0*m*c**(m-1))
        row+=1
    else:
        x=f'v[{14+k}]'  # k=3 -> v17 (1-based index 17, python col 16)
        xi=13+k  # 0-based col
        def Pexpr(coef_p,coef_q,deriv):
            terms=[]
            for m in range(deriv,8):
                mult=1
                for t in range(deriv): mult*=m-t
                pw=m-deriv
                xp=x if pw==1 else (f'{x}^{pw}' if pw>1 else '1')
                if coef_p!=0: terms.append(f'{cs(coef_p*mult)}*v[{m+1}]*{xp}')
                if coef_q!=0: terms.append(f'{cs(coef_q*mult)}*v[{m+9}]*{xp}')
            return '+'.join(terms)
        F[row]=Pexpr(y1,-y0,0)
        for m in range(8):
            xp=x if m==1 else (f'{x}^{m}' if m>1 else '1')
            J[row][m]=f'{cs(y1)}*{xp}'; J[row][m+8]=f'{cs(-y0)}*{xp}'
        J[row][xi]=Pexpr(y1,-y0,1)
        row+=1
        F[row]=Pexpr(y1,-y0,1)
        for m in range(1,8):
            pw=m-1
            xp=x if pw==1 else (f'{x}^{pw}' if pw>1 else '1')
            J[row][m]=f'{cs(y1*m)}*{xp}'; J[row][m+8]=f'{cs(-y0*m)}*{xp}'
        J[row][xi]=Pexpr(y1,-y0,2)
        row+=1
F[row]='+'.join(f'{cs(L[k])}*v[{k+1}]' for k in range(16))+'-1'
for k in range(16): J[row][k]=cs(L[k])
assert row==24 and all(f is not None for f in F)
fbody='; '.join(f'F[{i+1}]={F[i]}' for i in range(25))
jbody='; '.join(f'J[{i+1},{j+1}]={J[i][j]}' for i in range(25) for j in range(25))
NSHARD=10
for shard in range(NSHARD):
    idxs=bad[shard::NSHARD]
    init=';\n'.join(
        f'init[{k+1}]=['+','.join(cs(z) for z in conv[i])+']~'
        for k,i in enumerate(idxs))
    fixed_str=','.join(cs(z) for z in S.fixed)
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
